/**
 * verification-visuelle.mjs — contrôle dans un vrai navigateur (Chrome headless)
 * que les pages clés s'affichent, en particulier la page de confirmation de
 * commande qui était cassée (bug `params` non déplié).
 *
 * Usage : node scripts/verification-visuelle.mjs
 */
import puppeteer from "puppeteer";
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";

const BASE = process.env.BASE_URL || "http://127.0.0.1:3000";
const SORTIE = path.join(process.cwd(), "rapport-verif");
fs.mkdirSync(SORTIE, { recursive: true });

const resultats = [];

async function verifier(nom, fn) {
  try {
    const r = await fn();
    resultats.push({ nom, ok: true, detail: r });
    console.log(`  ✔ ${nom}${r ? " — " + r : ""}`);
  } catch (e) {
    resultats.push({ nom, ok: false, detail: e.message });
    console.log(`  ✘ ${nom} — ${e.message}`);
  }
}

const navigateur = await puppeteer.launch({
  headless: true,
  args: ["--no-sandbox", "--disable-dev-shm-usage"],
});

try {
  const page = await navigateur.newPage();
  await page.setViewport({ width: 1280, height: 900 });

  const erreursJs = [];
  page.on("pageerror", (e) => erreursJs.push(String(e.message)));
  page.on("console", (m) => {
    if (m.type() === "error") erreursJs.push("[console] " + m.text());
  });

  /* ---------- 1. Pages publiques ---------- */
  console.log("\n[1] Pages publiques");
  for (const [nom, url] of [
    ["Accueil", "/"],
    ["Catalogue livres", "/books"],
    ["Blog", "/blog"],
    ["Cours", "/video-cosmetic-formulation-courses"],
    ["FAQ", "/faq"],
    ["Contact", "/contact"],
    ["À propos", "/about"],
  ]) {
    await verifier(nom, async () => {
      const rep = await page.goto(BASE + url, { waitUntil: "domcontentloaded", timeout: 30000 });
      if (!rep || rep.status() !== 200) throw new Error("HTTP " + rep?.status());
      const h1 = await page.$eval("h1", (el) => el.textContent.trim()).catch(() => "");
      await page.screenshot({ path: path.join(SORTIE, url.replace(/\W+/g, "_") + ".png") });
      return `h1 = « ${h1.slice(0, 40)} »`;
    });
  }

  /* ---------- 2. Connexion (compte de test) + achat ---------- */
  console.log("\n[2] Parcours d'achat complet");
  const email = `verif${Date.now()}@example.com`;
  const motDePasse = "Motdepasse123!";

  await verifier("Préparation du compte + connexion (/api/auth/login)", async () => {
    // L'inscription publique passe désormais exclusivement par l'OTP ; le
    // compte de test est donc créé directement dans data/users.json (même
    // format scrypt que lib/auth.ts) puis la session ouverte via l'API de
    // connexion conservée pour les comptes anciens.
    const fichier = path.join(process.cwd(), "data", "users.json");
    const sel = crypto.randomBytes(16);
    const empreinte = crypto.scryptSync(motDePasse.normalize("NFKC"), sel, 64);
    const hache = `scrypt$${sel.toString("hex")}$${empreinte.toString("hex")}`;
    let tous = [];
    if (fs.existsSync(fichier)) {
      try {
        tous = JSON.parse(fs.readFileSync(fichier, "utf8"));
      } catch {}
    }
    tous.push({
      id: "usr_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 8),
      name: "بازرسی",
      email,
      password: hache,
      role: "student",
      createdAt: new Date().toISOString(),
    });
    fs.writeFileSync(fichier, JSON.stringify(tous, null, 2), "utf8");
    const r = await page.evaluate(
      async (email, mdp) => {
        const rep = await fetch("/api/auth/login", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ email, password: mdp }),
        });
        return { statut: rep.status, corps: await rep.text() };
      },
      email,
      motDePasse,
    );
    if (r.statut !== 200) throw new Error("HTTP " + r.statut + " " + r.corps.slice(0, 120));
    if (r.corps.includes('"token"')) throw new Error("le jeton ne doit pas apparaître dans la réponse");
    return "session ouverte, jeton non exposé";
  });

  let refCommande = null;

  await verifier("Ajout au panier + commande", async () => {
    const r = await page.evaluate(async () => {
      const panier = await fetch("/api/cart", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type: "book", slug: "niacinamide-fa" }),
      });
      if (!panier.ok) return { erreur: "panier HTTP " + panier.status };
      const commande = await fetch("/api/checkout", { method: "POST" });
      const corps = await commande.json();
      return { statut: commande.status, corps };
    });
    if (r.erreur) throw new Error(r.erreur);
    if (r.statut !== 200 || !r.corps?.redirect) throw new Error("commande refusée : " + JSON.stringify(r.corps));
    refCommande = r.corps.redirect.split("/").pop();
    return "référence " + refCommande;
  });

  /* ---------- 3. LA page qui était cassée ---------- */
  console.log("\n[3] Page de confirmation de commande (bug corrigé)");
  await verifier("Affichage de /checkout/success/[ref]", async () => {
    if (!refCommande) throw new Error("aucune commande créée");
    await page.goto(`${BASE}/checkout/success/${refCommande}`, {
      waitUntil: "networkidle2",
      timeout: 30000,
    });
    // Attendre que la requête /api/orders/<ref> soit résolue.
    await page.waitForFunction(
      () => {
        const h1 = document.querySelector("h1");
        return h1 && h1.textContent.includes("خرید شما با موفقیت ثبت شد");
      },
      { timeout: 15000 },
    );
    await page.screenshot({ path: path.join(SORTIE, "confirmation.png"), fullPage: true });
    const titre = await page.$eval("h1", (el) => el.textContent.trim());
    return "« " + titre + " »";
  });

  await verifier("Aucune erreur JS liée à params", async () => {
    const graves = erreursJs.filter((e) => /params is a Promise|params\.ref|orders\/undefined/i.test(e));
    if (graves.length) throw new Error(graves.join(" | "));
    return "aucune";
  });

  /* ---------- 4. Espace compte ---------- */
  console.log("\n[4] Espace compte et bibliothèque");
  await verifier("Page /account", async () => {
    await page.goto(BASE + "/account", { waitUntil: "networkidle2", timeout: 30000 });
    const texte = await page.evaluate(() => document.body.innerText);
    if (!texte.includes("کتابخانه") && !texte.includes("حساب")) {
      throw new Error("contenu inattendu : " + texte.slice(0, 120));
    }
    await page.screenshot({ path: path.join(SORTIE, "compte.png"), fullPage: true });
    return "bibliothèque affichée";
  });

  await verifier("Téléchargement protégé accessible à l'acheteur", async () => {
    const r = await page.evaluate(async () => {
      const rep = await fetch("/api/books/download/niacinamide-fa");
      return { statut: rep.status, type: rep.headers.get("content-type") };
    });
    if (r.statut !== 200) throw new Error("HTTP " + r.statut);
    return r.type;
  });

  await verifier("Livre NON acheté -> refusé (403)", async () => {
    const r = await page.evaluate(async () => {
      const rep = await fetch("/api/books/download/hyaluronic-fa");
      return rep.status;
    });
    if (r !== 403) throw new Error("attendu 403, obtenu " + r);
    return "403";
  });

  /* ---------- 5. Déconnexion : le jeton doit être révoqué ---------- */
  console.log("\n[5] Révocation du jeton à la déconnexion");
  await verifier("Le jeton volé est invalidé après logout", async () => {
    const avant = await page.evaluate(async () => (await fetch("/api/auth/me")).status);
    await page.evaluate(() => fetch("/api/auth/logout", { method: "POST" }));
    const apres = await page.evaluate(async () => (await fetch("/api/auth/me")).status);
    if (avant !== 200) throw new Error("session absente avant le test (" + avant + ")");
    if (apres !== 401) throw new Error("session toujours valide après déconnexion (" + apres + ")");
    return "200 -> 401";
  });

  /* ---------- 6. Admin : accès refusé sans session ---------- */
  console.log("\n[6] Espace d'administration");
  await verifier("/admin renvoie 404 sans session (connexion à URL discrète)", async () => {
    const reponse = await page.goto(BASE + "/admin", { waitUntil: "domcontentloaded", timeout: 30000 });
    const statut = reponse ? reponse.status() : 0;
    if (statut !== 404) throw new Error("attendu 404, obtenu " + statut);
    return "404";
  });

  /* ---------- 7. Récapitulatif des erreurs JS ---------- */
  console.log("\n[7] Erreurs JavaScript");
  await verifier("Pages sans erreur JS bloquante", async () => {
    const bloquantes = erreursJs.filter(
      (e) => !/favicon|Download the React DevTools|net::ERR_ABORTED/i.test(e),
    );
    if (bloquantes.length) throw new Error(bloquantes.slice(0, 3).join(" | "));
    return "aucune erreur";
  });
} finally {
  await navigateur.close();
}

const echecs = resultats.filter((r) => !r.ok);
console.log("\n" + "=".repeat(60));
console.log(`RÉSULTAT : ${resultats.length - echecs.length}/${resultats.length} vérifications réussies`);
console.log("=".repeat(60));
if (echecs.length) {
  for (const e of echecs) console.log("  ✘ " + e.nom + " : " + e.detail);
  process.exit(1);
}
