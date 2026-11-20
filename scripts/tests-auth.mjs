#!/usr/bin/env node
/**
 * tests-auth.mjs — tests unitaires de la couche d'authentification.
 *
 * Compile `lib/auth.ts` et `lib/seo.ts` à la volée (TypeScript) puis exécute
 * des tests unitaires sur :
 *   • la vérification des identifiants administrateur (clair ET haché) ;
 *   • la création / vérification / falsification des jetons de session ;
 *   • la révocation des jetons (déconnexion) ;
 *   • le hachage scrypt des mots de passe ;
 *   • la sérialisation JSON-LD (échappement anti-XSS, skill « dompurify »).
 *
 * Usage : node scripts/tests-auth.mjs
 *
 * ⚠️  Les tests s'exécutent dans un répertoire temporaire : ils n'écrivent
 *     rien dans le vrai dossier data/.
 */
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { createRequire } from "node:module";

const racine = process.cwd();
const temporaire = fs.mkdtempSync(path.join(os.tmpdir(), "auth-test-"));
const require = createRequire(import.meta.url);

let ok = 0;
let ko = 0;

function t(nom, condition, extra = "") {
  if (condition) {
    ok += 1;
    console.log(`  ✔ ${nom}${extra ? "  — " + extra : ""}`);
  } else {
    ko += 1;
    console.log(`  ✘ ${nom}  — ${extra || "échec"}`);
  }
}

console.log("\n=== Tests unitaires — lib/auth.ts ===\n");

/* --------------------------- compilation TypeScript --------------------------- */

console.log("[0] Compilation de lib/auth.ts et lib/seo.ts");
let auth;
let seo;
try {
  execFileSync(
    process.execPath,
    [
      path.join(racine, "node_modules", "typescript", "bin", "tsc"),
      path.join(racine, "lib", "auth.ts"),
      path.join(racine, "lib", "seo.ts"),
      "--outDir", temporaire,
      "--module", "commonjs",
      "--target", "es2022",
      "--skipLibCheck",
      "--esModuleInterop",
    ],
    { stdio: "pipe" },
  );
  console.log("  ✔ compilé vers " + temporaire);
  auth = require(path.join(temporaire, "auth.js"));
  seo = require(path.join(temporaire, "seo.js"));
} catch (e) {
  console.error("  ✘ compilation impossible :", e.stdout?.toString() || e.message);
  process.exit(1);
}

/* ---------- isolation : on travaille dans un dossier temporaire ---------- */

fs.mkdirSync(path.join(temporaire, "data"), { recursive: true });
const cwdInitial = process.cwd();
process.chdir(temporaire);

// Environnement de test déterministe.
process.env.AUTH_SECRET = "0123456789012345678901234567890123456789";
process.env.ADMIN_USER = "admin";
process.env.ADMIN_PASSWORD = "adminpass";
delete process.env.ADMIN_PASSWORD_HASH;

try {
  /* ------------------------------------------------------------------ */
  console.log("\n[1] Identifiants administrateur — mot de passe en clair (compatibilité)");
  t("identifiants corrects acceptés", auth.identifiantsAdminValides("admin", "adminpass") === true);
  t("mot de passe erroné refusé", auth.identifiantsAdminValides("admin", "mauvais") === false);
  t("utilisateur erroné refusé", auth.identifiantsAdminValides("autre", "adminpass") === false);
  t("casse de l'utilisateur ignorée", auth.identifiantsAdminValides("ADMIN", "adminpass") === true);
  t("mot de passe vide refusé", auth.identifiantsAdminValides("admin", "") === false);

  /* ------------------------------------------------------------------ */
  console.log("\n[2] Identifiants administrateur — mot de passe HACHÉ (recommandé)");
  const secret = "MonNouveauSecret2026";
  const hache = auth.hacherMotDePasse(secret);
  process.env.ADMIN_PASSWORD_HASH = hache;
  t("hash accepté", auth.identifiantsAdminValides("admin", secret) === true);
  t("le hash est prioritaire sur le mot de passe en clair", auth.identifiantsAdminValides("admin", "adminpass") === false);
  t("mauvais mot de passe refusé", auth.identifiantsAdminValides("admin", "autre") === false);
  delete process.env.ADMIN_PASSWORD_HASH;
  t("retour au mot de passe en clair après suppression du hash", auth.identifiantsAdminValides("admin", "adminpass") === true);

  /* ------------------------------------------------------------------ */
  console.log("\n[3] Jetons de session utilisateur");
  const jeton = auth.creerJeton("Test@Example.com");
  t("jeton valide → e-mail normalisé", auth.verifierJeton(jeton) === "test@example.com");
  t("jeton falsifié refusé", auth.verifierJeton(jeton.slice(0, -3) + "xyz") === null);
  t("jeton vide refusé", auth.verifierJeton("") === null);
  t("jeton malformé refusé", auth.verifierJeton("abc") === null);
  t("jeton non signé par notre secret refusé", auth.verifierJeton("xx.yy") === null);

  const jetonExpire = (() => {
    // Jeton signé mais expiré (durée négative).
    return auth.creerJeton("expire@test.com", -1);
  })();
  t("jeton expiré refusé", auth.verifierJeton(jetonExpire) === null);

  auth.revoquerJeton(jeton);
  t("jeton révoqué refusé", auth.verifierJeton(jeton) === null, "après revoquerJeton()");

  const autre = auth.creerJeton("autre@test.com");
  t("la révocation n'affecte pas les autres jetons", auth.verifierJeton(autre) === "autre@test.com");

  /* ------------------------------------------------------------------ */
  console.log("\n[4] Jetons de session administrateur");
  const ja = auth.creerJetonAdmin("admin");
  t("jeton admin valide", auth.verifierJetonAdmin(ja) === "admin");
  t("jeton admin falsifié refusé", auth.verifierJetonAdmin(ja + "x") === null);
  t("jeton admin vide refusé", auth.verifierJetonAdmin("") === null);
  auth.revoquerJetonAdmin(ja);
  t("jeton admin révoqué refusé", auth.verifierJetonAdmin(ja) === null);
  t("un jeton utilisateur n'est pas accepté comme jeton admin", auth.verifierJetonAdmin(autre) === null);

  /* ------------------------------------------------------------------ */
  console.log("\n[5] Hachage des mots de passe (scrypt)");
  const h1 = auth.hacherMotDePasse("CorrectHorseBattery");
  const h2 = auth.hacherMotDePasse("CorrectHorseBattery");
  t("sel aléatoire : deux hachages différents", h1 !== h2);
  t("format scrypt attendu", /^scrypt\$[a-f0-9]{32}\$[a-f0-9]{128}$/.test(h1), h1.slice(0, 24) + "…");
  t("vérification correcte", auth.verifierMotDePasse("CorrectHorseBattery", h1) === true);
  t("vérification incorrecte", auth.verifierMotDePasse("autre", h1) === false);
  t("hachage non-scrypt refusé", auth.verifierMotDePasse("x", "md5$abc$def") === false);
  t("hachage vide refusé", auth.verifierMotDePasse("x", "") === false);

  /* ------------------------------------------------------------------ */
  console.log("\n[6] Sérialisation JSON-LD (échappement anti-XSS)");
  const PAYLOAD = '</script><script>alert(document.cookie)</script>';
  const jsonProduit = seo.jsonSur({ titre: PAYLOAD, suite: "<img src=x onerror=alert(1)>" });

  t("aucun '<' littéral dans la sortie", !jsonProduit.includes("<"));
  t("aucun '>' littéral dans la sortie", !jsonProduit.includes(">"));
  t(
    "la chaîne '</script>' est neutralisée",
    !jsonProduit.includes("</script>"),
    "échappée en \\u003c/script\\u003e",
  );
  t(
    "le JSON reste valide après échappement",
    (() => {
      try {
        const obj = JSON.parse(jsonProduit);
        return obj.titre === PAYLOAD && obj.suite === "<img src=x onerror=alert(1)>";
      } catch {
        return false;
      }
    })(),
    "JSON.parse() restitue le texte d'origine",
  );
  t(
    "les séparateurs de ligne U+2028/U+2029 sont échappés",
    !seo.jsonSur({ t: "\u2028\u2029" }).includes("\u2028"),
  );
  t(
    "cas réel : un titre d'article malveillant ne rompt pas la balise",
    !seo.jsonSur({
      "@context": "https://schema.org",
      headline: 'Astuces </script><img src=x onerror="alert(1)">',
    }).includes("</script>"),
  );

  /* ------------------------------------------------------------------ */
  console.log("\n[7] Troncature des balises SEO");
  t("description longue ramenée à 160 caractères max", seo.descriptionSeo("الف ".repeat(200)).length <= 160);
  t("titre long ramené à 65 caractères max", seo.titreSeo("ب ".repeat(200)).length <= 65);
  t("texte court laissé intact", seo.descriptionSeo("متن کوتاه") === "متن کوتاه");
  t("valeur nulle gérée sans erreur", seo.descriptionSeo(null) === "" && seo.titreSeo(undefined) === "");
  t(
    "sauts de ligne et espaces multiples normalisés",
    seo.descriptionSeo("الف\n\n   ب") === "الف ب",
  );
  t(
    "la marque n'est ajoutée que si elle tient dans la limite",
    seo.titreSeoMarque("ت", "زیبولوژی").includes("زیبولوژی") &&
      seo.titreSeoMarque("ب ".repeat(200), "زیبولوژی").length <= 65,
  );

  /* ------------------------------------------------------------------ */
  console.log("\n[8] Persistance de la liste de révocation");
  // Depuis la migration PostgreSQL : la révocation vit en mémoire (Map) et,
  // en production, est répliquée dans la table jetons_revoques de façon
  // non bloquante. Sans DATABASE_URL (tests unitaires), seule la Map est
  // observable — on vérifie donc sa rétention et l'idempotence.
  t(
    "un jeton révoqué reste refusé (liste conservée en mémoire)",
    auth.verifierJeton(jeton) === null,
  );
  let doubleRevocation = false;
  try {
    auth.revoquerJeton(jeton); // idempotent : ne doit pas lever
    doubleRevocation = true;
  } catch {}
  t("révoquer deux fois le même jeton ne lève pas d'erreur", doubleRevocation);
} finally {
  process.chdir(cwdInitial);
  fs.rmSync(temporaire, { recursive: true, force: true });
}

console.log("\n" + "=".repeat(56));
console.log(`BILAN : ${ok}/${ok + ko} tests unitaires réussis`);
console.log("=".repeat(56));
if (ko) {
  console.log(`\n${ko} test(s) en échec.\n`);
  process.exit(1);
}
console.log("\nTous les tests d'authentification sont passés.\n");
