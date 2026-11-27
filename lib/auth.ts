// lib/auth.ts — احراز هویت : توکن امضاشده HMAC + رمز عبور scrypt
//
// Renforcements apportés par l'audit de sécurité (2026-10) :
//  • Le mot de passe admin peut être fourni HACHÉ (ADMIN_PASSWORD_HASH) et
//    n'est plus obligatoirement en clair dans `.env`. Comparaison à temps
//    constant sur des empreintes de longueur fixe (plus de fuite de longueur).
//  • Chaque jeton porte un identifiant unique (`jti`) : la déconnexion
//    l'ajoute à une liste de révocation persistante. Un jeton volé cesse
//    donc d'être valide après « se déconnecter ».
//  • `AUTH_SECRET` faible ou laissé à sa valeur d'exemple est refusé en
//    production (fail-fast) au lieu de signer les sessions avec un secret
//    prévisible.
import crypto from "node:crypto";

/**
 * Chemin d'accès à la connexion administrateur — volontairement discret
 * (chaîne aléatoire, non devinable, non listée dans le pied de page ni dans
 * robots.txt). Cette mesure ne remplace AUCUN mécanisme de sécurité : elle
 * s'ajoute à l'authentification, au hachage scrypt, à la révocation de
 * jetons et à la limitation de débit (5 essais / 10 min puis blocage).
 */
export const CHEMIN_CONNEXION_ADMIN = "/flxvwkpduppl";

const DUREE_JOURS = 30;

const SECRETS_INTERDITS = ["change_me", "change-me", "changeme", "secret", "test"];

function secret(): string {
  const s = process.env.AUTH_SECRET;
  if (!s || s.length < 32) {
    throw new Error("AUTH_SECRET missing or too short (32+ characters). Set it in .env");
  }
  if (process.env.NODE_ENV === "production") {
    const minuscule = s.toLowerCase();
    if (SECRETS_INTERDITS.some((m) => minuscule.includes(m))) {
      throw new Error(
        "AUTH_SECRET contient une valeur d'exemple. Générez un secret aléatoire d'au moins 32 caractères.",
      );
    }
  }
  return s;
}

function b64url(buf: Buffer): string {
  return buf.toString("base64").replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

function deB64url(s: string): Buffer {
  const p = s.replace(/-/g, "+").replace(/_/g, "/");
  return Buffer.from(p + "=".repeat((4 - (p.length % 4)) % 4), "base64");
}

/* --------------------------- Révocation des jetons --------------------------- */

// مهاجرت 2026-11 : data/revoked.json → جدول jetons_revoques.
//
// طراحی : فهرست ابطال در حافظهٔ فرایند نگه داشته می‌شود تا بررسیِ هر درخواست
// بدون رفت‌وبرگشت دیتابیس و بدون async کردنِ «verifierJeton» (که در مسیر داغ
// تقریباً همهٔ صفحه‌هاست) بماند. پایداری بین راه‌اندازی مجدد با PostgreSQL
// تضمین می‌شود :
//  • در اولین استفاده، فهرست از دیتابیس در پس‌زمینه بار می‌شود ;
//  • هر ابطال، بلافاصله در دیتابیس هم درج می‌شود (غیرمسدودکننده).
// توضیح صادقانه : بین بوت فرایند و پایان بارگذاری پس‌زمینه (میلی‌ثانیه‌ها،
// دیتابیس محلی) پنجرهٔ بسیار کوتاهی هست که ابطال‌های قدیمی دیده نمی‌شوند؛
// امضای توکن و انقضای آن همیشه بررسی می‌شوند — ابطال لایهٔ دفاعی اضافه است.
type Revocation = { jti: string; exp: number };

const revocations = new Map<string, number>();
let hydratationLancee = false;

/** بارگذاری پس‌زمینهٔ ابطال‌های ذخیره‌شده — فقط با وجود DATABASE_URL. */
function hydraterDepuisPostgres(): void {
  if (hydratationLancee || !process.env.DATABASE_URL) return;
  hydratationLancee = true;
  void import("./db")
    .then(({ query }) =>
      query<{ jti: string; exp: string | number }>(
        "SELECT jti, exp FROM jetons_revoques WHERE exp > $1",
        [Date.now()],
      ),
    )
    .then((lignes) => {
      for (const r of lignes) {
        const exp = Number(r.exp);
        if (exp > Date.now() && !revocations.has(r.jti)) revocations.set(r.jti, exp);
      }
    })
    .catch((e) => {
      console.error(
        "[auth] بارگذاری فهرست ابطال از PostgreSQL نشد :",
        e instanceof Error ? e.message : e,
      );
    });
}

/** درج ابطال در دیتابیس — غیرمسدودکننده، خطایش فقط لاگ می‌شود. */
function enregistrerRevocation(jti: string, exp: number): void {
  if (!process.env.DATABASE_URL) return; // حالت تست/بدون دیتابیس : فقط حافظه.
  void import("./db")
    .then(async ({ query }) => {
      // Les entrées expirées sont purgées au passage : la table reste minuscule.
      await query("DELETE FROM jetons_revoques WHERE exp <= $1", [Date.now()]);
      await query(
        "INSERT INTO jetons_revoques (jti, exp) VALUES ($1, $2) ON CONFLICT (jti) DO NOTHING",
        [jti, exp],
      );
    })
    .catch((e) => {
      console.error(
        "[auth] ثبت ابطال در PostgreSQL نشد :",
        e instanceof Error ? e.message : e,
      );
    });
}

/** Invalide un jeton (déconnexion, compromission). */
export function revoquerJeton(jeton: string | undefined | null): void {
  if (!jeton) return;
  const jti = lireJti(jeton);
  if (!jti) return;
  // On conserve l'entrée jusqu'à l'expiration théorique du jeton (30 j).
  const exp = Date.now() + DUREE_JOURS * 24 * 60 * 60 * 1000;
  revocations.set(jti, exp);
  enregistrerRevocation(jti, exp);
}

function lireJti(jeton: string): string | null {
  const parts = jeton.split(".");
  if (parts.length !== 2) return null;
  try {
    const corps = JSON.parse(deB64url(parts[0]).toString("utf8")) as { jti?: string };
    return typeof corps.jti === "string" ? corps.jti : null;
  } catch {
    return null;
  }
}

function estRevoque(jti: string | null): boolean {
  hydraterDepuisPostgres();
  if (!jti) return false;
  nettoyerRevocations(Date.now());
  return revocations.has(jti);
}

/* Balayage périodique (au plus toutes les 10 min) : les entrées expirées ne
   s'accumulent plus indéfiniment en mémoire entre les redémarrages. */
let dernierNettoyageRevocations = 0;
function nettoyerRevocations(maintenant: number): void {
  if (maintenant - dernierNettoyageRevocations < 10 * 60_000) return;
  dernierNettoyageRevocations = maintenant;
  for (const [jti, exp] of revocations) {
    if (exp <= maintenant) revocations.delete(jti);
  }
}

/* --------------------------------- Jetons --------------------------------- */

/** توکن امضاشده برای ایمیل */
export function creerJeton(email: string, dureeJours: number = DUREE_JOURS): string {
  const corps = {
    email: email.trim().toLowerCase(),
    exp: Date.now() + dureeJours * 24 * 60 * 60 * 1000,
    jti: crypto.randomBytes(12).toString("base64url"),
  };
  const charge = b64url(Buffer.from(JSON.stringify(corps), "utf8"));
  const signature = b64url(crypto.createHmac("sha256", secret()).update(charge).digest());
  return charge + "." + signature;
}

/** ایمیل را برمی‌گرداند اگر توکن معتبر و منقضی‌نشده باشد */
export function verifierJeton(jeton: string | undefined | null): string | null {
  if (!jeton) return null;
  const parts = jeton.split(".");
  if (parts.length !== 2) return null;
  const [charge, signature] = parts;
  const attendue = b64url(crypto.createHmac("sha256", secret()).update(charge).digest());
  const a = Buffer.from(signature);
  const b = Buffer.from(attendue);
  if (a.length !== b.length) return null;
  if (!crypto.timingSafeEqual(a, b)) return null;
  try {
    const corps = JSON.parse(deB64url(charge).toString("utf8")) as {
      email?: string;
      exp?: number;
      jti?: string;
    };
    if (!corps.email || typeof corps.exp !== "number") return null;
    if (Date.now() > corps.exp) return null;
    if (estRevoque(typeof corps.jti === "string" ? corps.jti : null)) return null;
    return corps.email;
  } catch {
    return null;
  }
}

/* ------------------------------ رمز عبور : scrypt ------------------------------ */

export function hacherMotDePasse(motDePasse: string): string {
  const sel = crypto.randomBytes(16);
  const empreinte = crypto.scryptSync(motDePasse.normalize("NFKC"), sel, 64);
  return "scrypt$" + sel.toString("hex") + "$" + empreinte.toString("hex");
}

export function verifierMotDePasse(motDePasse: string, stocke: string | undefined | null): boolean {
  if (!motDePasse || !stocke) return false;
  const parts = stocke.split("$");
  if (parts.length !== 3 || parts[0] !== "scrypt") return false;
  try {
    const sel = Buffer.from(parts[1], "hex");
    const attendue = Buffer.from(parts[2], "hex");
    const calcule = crypto.scryptSync(motDePasse.normalize("NFKC"), sel, 64);
    return calcule.length === attendue.length && crypto.timingSafeEqual(calcule, attendue);
  } catch {
    return false;
  }
}

/* ------------------- Comparaison à temps constant (admin) ------------------- */

/**
 * Compare deux chaînes sans fuir leur longueur ni leur contenu :
 * on compare les empreintes SHA-256 (longueur fixe).
 */
function comparerConstant(gauche: string, droite: string): boolean {
  const g = crypto.createHash("sha256").update(gauche, "utf8").digest();
  const d = crypto.createHash("sha256").update(droite, "utf8").digest();
  return crypto.timingSafeEqual(g, d);
}

/* ------------------------------- نشست مدیریت ------------------------------- */

const COOKIE_ADM = "adm_session";
const DUREE_HEURES_ADM = 8;

function signatureAdm(charge: string): string {
  return b64url(crypto.createHmac("sha256", secret()).update("adm:" + charge).digest());
}

export function creerJetonAdmin(utilisateur: string): string {
  const charge = b64url(
    Buffer.from(
      JSON.stringify({
        u: utilisateur,
        e: Date.now() + DUREE_HEURES_ADM * 3600 * 1000,
        jti: crypto.randomBytes(12).toString("base64url"),
      }),
      "utf8",
    ),
  );
  return charge + "." + signatureAdm(charge);
}

export function verifierJetonAdmin(jeton: string | undefined | null): string | null {
  if (!jeton) return null;
  const parties = jeton.split(".");
  if (parties.length !== 2) return null;
  const [charge, sig] = parties;
  const attendue = signatureAdm(charge);
  if (attendue.length !== sig.length) return null;
  if (!crypto.timingSafeEqual(Buffer.from(attendue), Buffer.from(sig))) return null;
  try {
    const o = JSON.parse(deB64url(charge).toString("utf8")) as {
      u?: string;
      e?: number;
      jti?: string;
    };
    if (!o.u || typeof o.e !== "number" || o.e < Date.now()) return null;
    if (estRevoque(typeof o.jti === "string" ? o.jti : null)) return null;
    return o.u;
  } catch {
    return null;
  }
}

export const NOM_COOKIE_ADMIN = COOKIE_ADM;
export const DUREE_COOKIE_ADMIN = DUREE_HEURES_ADM * 3600;

/** Invalide la session admin en cours. */
export function revoquerJetonAdmin(jeton: string | undefined | null): void {
  revoquerJeton(jeton);
}

/**
 * Vérifie les identifiants administrateur.
 *
 * Deux formes acceptées pour le mot de passe, la hachée étant recommandée :
 *   ADMIN_PASSWORD_HASH  →  "scrypt$sel$empreinte" (générable avec
 *                           `node scripts/hasher-mot-de-passe-admin.mjs`)
 *   ADMIN_PASSWORD       →  en clair (conservé pour la compatibilité)
 *
 * L'identifiant attendu est toujours comparé, même quand le mot de passe est
 * faux, afin de ne pas raccourcir le temps de réponse de façon exploitable.
 */
export function identifiantsAdminValides(utilisateur: string, motDePasse: string): boolean {
  const attendu = (process.env.ADMIN_USER || "admin").trim().toLowerCase();
  const hache = process.env.ADMIN_PASSWORD_HASH?.trim();
  const clair = process.env.ADMIN_PASSWORD;

  let motDePasseOk = false;
  if (hache) {
    motDePasseOk = verifierMotDePasse(motDePasse, hache);
  } else if (clair) {
    motDePasseOk = comparerConstant(motDePasse, clair);
  }

  // Toujours évaluer les deux branches : évite une fuite par le timing.
  const utilisateurOk = comparerConstant(utilisateur.trim().toLowerCase(), attendu);
  return motDePasseOk && utilisateurOk;
}
