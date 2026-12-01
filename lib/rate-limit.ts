// lib/rate-limit.ts — limitation du débit (anti force brute / anti abus)
//
// Le site n'a pas de dépendance externe : le limiteur est donc en mémoire,
// dans le processus Node. Il protège :
//   • la connexion utilisateur  → empêche le force brute de mot de passe ;
//   • la connexion ADMIN        → la cible la plus sensible (durcie) ;
//   • le formulaire de contact  → anti-spam ;
//   • l'achat / le paiement     → anti-abus.
//
// Portée : un processus. Derrière plusieurs instances, compléter par un
// limiteur au niveau du reverse-proxy (nginx `limit_req`).

export type Regle = {
  /** Fenêtre glissante pendant laquelle on compte les tentatives. */
  fenetreMs: number;
  /** Nombre de tentatives autorisées dans la fenêtre. */
  max: number;
  /** Durée de blocage quand la fenêtre est dépassée (ms). 0 = pas de blocage. */
  blocageMs?: number;
};

export type Resultat = {
  ok: boolean;
  reste: number;
  /** Secondes à attendre avant de réessayer (0 si autorisé). */
  reessayerDans: number;
};

type Chrono = { instants: number[]; bloqueJusqua: number };

const horloges = new Map<string, Chrono>();

const REGLES: Record<string, Regle> = {
  // Connexion utilisateur : 8 essais / 10 min, puis blocage 15 min.
  login: { fenetreMs: 10 * 60_000, max: 8, blocageMs: 15 * 60_000 },
  // ADMIN : 5 essais / 10 min, puis blocage 30 min (cible prioritaire).
  "admin-login": { fenetreMs: 10 * 60_000, max: 5, blocageMs: 30 * 60_000 },
  // Contact : 5 messages / 10 min.
  contact: { fenetreMs: 10 * 60_000, max: 5, blocageMs: 10 * 60_000 },
  // Achat : 20 requêtes / 5 min.
  purchase: { fenetreMs: 5 * 60_000, max: 20, blocageMs: 5 * 60_000 },
  // Paiement : 10 commandes / 10 min.
  checkout: { fenetreMs: 10 * 60_000, max: 10, blocageMs: 10 * 60_000 },
  // Panier : 60 requêtes / min (protège l'écriture disque).
  cart: { fenetreMs: 60_000, max: 60, blocageMs: 60_000 },
  // Filet global toutes routes confondues : ralentit même un attaquant
  // qui falsifierait son adresse IP.
  global: { fenetreMs: 60_000, max: 300, blocageMs: 60_000 },
  // OTP : 10 envois / 10 min par IP, tous destinataires confondus.
  "otp-send-ip": { fenetreMs: 10 * 60_000, max: 10, blocageMs: 10 * 60_000 },
  // OTP : 20 vérifications / 10 min pour un même numéro (anti force-brute).
  "otp-verify": { fenetreMs: 10 * 60_000, max: 20, blocageMs: 10 * 60_000 },
  // Téléchargements de ressources protégées : 30 / 10 min par numéro vérifié.
  "free-download": { fenetreMs: 10 * 60_000, max: 30, blocageMs: 10 * 60_000 },
  // PDF de l'encyclopédie (/api/knowledge/download) : même garde que les
  // ressources gratuites — 30 / 10 min par numéro vérifié. Sans règle
  // dédiée, la clé tombait sur le repli générique (30/min, sans blocage),
  // c'est-à-dire 10x plus permissif que la règle documentée.
  "kgb-download": { fenetreMs: 10 * 60_000, max: 30, blocageMs: 10 * 60_000 },
  // ارسال ایمیل از پنل مدیریت — سقف مضاعف ضد سوءاستفادهٔ نشست مدیر.
  "admin-email": { fenetreMs: 10 * 60_000, max: 10, blocageMs: 10 * 60_000 },
};

/** Nettoyage périodique pour éviter que la Map ne grossisse sans fin. */
const NETTOYAGE_MS = 10 * 60_000;
let dernierNettoyage = Date.now();

function nettoyer(maintenant: number): void {
  if (maintenant - dernierNettoyage < NETTOYAGE_MS) return;
  dernierNettoyage = maintenant;
  for (const [cle, c] of horloges) {
    const fenetreMax = Math.max(...Object.values(REGLES).map((r) => r.fenetreMs));
    if (c.bloqueJusqua < maintenant && maintientRien(c, maintenant, fenetreMax)) {
      horloges.delete(cle);
    }
  }
}

function maintientRien(c: Chrono, maintenant: number, fenetre: number): boolean {
  return c.instants.every((t) => maintenant - t > fenetre);
}

function regle(nom: string): Regle {
  return REGLES[nom] ?? { fenetreMs: 60_000, max: 30 };
}

/**
 * Enregistre une tentative et indique si elle est autorisée.
 * @param nom  Nom de la règle (voir REGLES).
 * @param cle  Identifiant : adresse IP, éventuellement suffixée (ex. `IP|email`).
 */
export function tentative(nom: string, cle: string): Resultat {
  const maintenant = Date.now();
  nettoyer(maintenant);
  const r = regle(nom);
  const id = nom + ":" + cle;
  const c = horloges.get(id) ?? { instants: [], bloqueJusqua: 0 };

  if (c.bloqueJusqua > maintenant) {
    horloges.set(id, c);
    return {
      ok: false,
      reste: 0,
      reessayerDans: Math.ceil((c.bloqueJusqua - maintenant) / 1000),
    };
  }

  // Fenêtre glissante.
  c.instants = c.instants.filter((t) => maintenant - t < r.fenetreMs);

  if (c.instants.length >= r.max) {
    c.bloqueJusqua = r.blocageMs ? maintenant + r.blocageMs : 0;
    c.instants = [];
    horloges.set(id, c);
    return {
      ok: false,
      reste: 0,
      reessayerDans: r.blocageMs ? Math.ceil(r.blocageMs / 1000) : Math.ceil(r.fenetreMs / 1000),
    };
  }

  c.instants.push(maintenant);
  horloges.set(id, c);
  return { ok: true, reste: Math.max(0, r.max - c.instants.length), reessayerDans: 0 };
}

/** Remet le compteur à zéro (ex. : connexion réussie). */
export function reinitialiser(nom: string, cle: string): void {
  horloges.delete(nom + ":" + cle);
}

/**
 * Adresse IP du client.
 *
 * `x-forwarded-for` est un en-tête que N'IMPORTE QUI peut écrire : si le
 * serveur est exposé directement, l'utiliser permettrait à un attaquant de
 * changer de compartiment à chaque requête et de contourner la limitation.
 *
 * D'où cette règle :
 *   • `TRUST_PROXY=1` (serveur derrière un reverse-proxy de confiance qui
 *     réécrit l'en-tête) → on prend le premier saut, la vraie IP client ;
 *   • sinon → on NE fait PAS confiance à l'en-tête et on renvoie une
 *     valeur constante. Tous les clients directs partagent alors un même
 *     compartiment (volontairement large), et la protection réelle contre
 *     le force brute est apportée par les limiteurs « par compte »
 *     (login, admin-login), insensibles à l'adresse IP.
 */
export function ipClient(headers: Headers): string {
  if (process.env.TRUST_PROXY === "1") {
    const xff = headers.get("x-forwarded-for");
    if (xff) {
      const morceaux = xff.split(",").map((s) => s.trim()).filter(Boolean);
      if (morceaux.length > 0) return morceaux[0];
    }
    const reel = headers.get("x-real-ip")?.trim();
    if (reel) return reel;
  }
  return "direct";
}

/** Nombre de compteurs suivis — diagnostic / tests. */
export function compteursActifs(): number {
  return horloges.size;
}

/** Vide tous les compteurs (tests uniquement). */
export function reinitialiserTout(): void {
  horloges.clear();
}
