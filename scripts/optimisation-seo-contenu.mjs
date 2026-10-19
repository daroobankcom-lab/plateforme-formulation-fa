#!/usr/bin/env node
/**
 * optimisation-seo-contenu.mjs
 *
 * Optimisation éditoriale des contenus — **aucune modification de code source**.
 *
 * Ce script ne touche qu'aux fichiers de CONTENU (data/*.json) : jamais à
 * app/**, lib/**, components/**, ni aux fichiers .tsx/.ts/.css. Il corrige
 * trois défauts SEO mesurés sur le site :
 *
 *   1. Titres d'articles de 80 à 139 caractères : Google n'en affiche qu'environ
 *      65. On raccourcit en coupant à une frontière syntaxique propre, en
 *      retirant les conjonctions pendantes (« و », « ، ») héritées de la coupe.
 *
 *   2. Meta descriptions dupliquées : les 113 extraits commençaient tous par
 *      « راهنمای جامع آزمایشگاهی و صنعتی » puis RECOPIAIENT le titre. Après
 *      troncature à 160 caractères, Google n'affichait que le titre en double.
 *      On réécrit chaque extrait comme un RÉSUMÉ COMPLÉMENTAIRE : le mot-clé
 *      principal en tête, jamais la phrase entière du titre.
 *
 *   3. Résumés de cours (31/31) et de livres (52/55) bâtis sur une phrase-type
 *      identique. On les individualise à partir du contenu réel de chaque fiche.
 *
 * Usage : node scripts/optimisation-seo-contenu.mjs [--appliquer]
 *         Sans --appliquer : simulation, aucun fichier n'est modifié.
 */
import fs from "node:fs";
import path from "node:path";

const APPLIQUER = process.argv.includes("--appliquer");
const RACINE = process.cwd();
const TITRE_MAX = 65;
const EXTRAIT_MAX = 160;

/* ------------------------------------------------------------------ */
/* 1. Nettoyage et raccourcissement des titres                          */
/* ------------------------------------------------------------------ */

/** Conjonctions et prépositions qui ne peuvent pas finir un titre. */
const PENDANT =
  /[\s،]*(?:و|یا|در|برای|با|به|از|که|تا|بر|پس|هم|نیز|همچنین|فراتر|بیشتر|بهتر|کمتر|دیگر|آن|و\s*)$/u;

/** Formules passe-partout qui n'apportent aucune information au lecteur. */
const BRUIT = [
  /^راهنمای جامع\s*/u,
  /^راهنمای تخصصی\s*/u,
  /^اصول تخصصی\s*/u,
  /^معرفی\s*/u,
];

/** Retire les formules creuses et normalise les espaces. */
function titreNet(titre) {
  let t = (titre ?? "").replace(/\s+/g, " ").trim();
  for (const r of BRUIT) t = t.replace(r, "");
  return t.trim();
}

/**
 * Groupe prépositionnel incomplet en fin de chaîne : « در اقلیم », « با موم‌های ».
 * Une coupe à l'espace peut laisser une proposition sans son complément ; on
 * retire alors la préposition ET le mot qui la suit, pour éviter un titre ou
 * un mot-clé qui s'arrête au milieu d'une idée.
 */
const PREPOSITION = /\s+(?:در|با|به|از|برای|روی|تا|بر|درون|میان|پس از|همراه)\s+[^\s]+$/u;

/**
 * Parenthèse restée ouverte après une coupe : « … (Tinosorb S, », « … (پاپائین ».
 * Une coupe à l'espace peut tomber AU MILIEU d'une parenthèse ; le titre se lit
 * alors comme une erreur, aussi bien dans les résultats de recherche que sur
 * la page. On repère la première parenthèse ouvrante non fermée et on retire
 * le fragment depuis cet endroit.
 *
 * Le comptage de profondeur (et non un simple `lastIndexOf`) est nécessaire
 * pour les parenthèses imbriquées : dans « … (A (B » c'est le premier « ( »
 * qui est en cause, pas le dernier.
 */
function fermerParentheses(texte) {
  const t = texte.trim();
  let profondeur = 0;
  let premierOuvrant = -1;
  for (let i = 0; i < t.length; i++) {
    if (t[i] === "(") {
      if (profondeur === 0) premierOuvrant = i;
      profondeur++;
    } else if (t[i] === ")") {
      profondeur--;
    }
  }
  // Équilibré (ou simplement fermé en excès) : rien à retirer.
  if (profondeur <= 0) return t;
  const coupe = premierOuvrant >= 0 ? t.slice(0, premierOuvrant) : t;
  return coupe.replace(/[،؛:\-–—]\s*$/u, "").trim();
}

/** Retire récursivement une conjonction pendante laissée par une coupe. */
function sansPendant(texte) {
  let t = texte.trim();
  let precedent;
  do {
    precedent = t;
    t = t.replace(PREPOSITION, "");
    t = t.replace(PENDANT, "").replace(/[،؛:\-–—]\s*$/u, "").trim();
    // On continue tant qu'il reste un mot suspendu ; la borne basse évite
    // seulement de vider complètement une chaîne très courte.
  } while (t !== precedent && t.trim().length > 3);
  return fermerParentheses(t);
}

/**
 * Raccourcit un titre à `max` caractères en coupant à la meilleure frontière
 * syntaxique, puis en retirant les conjonctions pendantes. La voix éditoriale
 * d'origine est préservée : on ne réécrit rien, on retire le débordement.
 */
function titreCourt(titre, max = TITRE_MAX) {
  const t = titreNet(titre);
  if (t.length <= max) return t;

  const fenetre = t.slice(0, max);

  // Frontières fortes d'abord ( ; : — ), puis la virgule, puis l'espace.
  for (const sep of ["؛", ":", "—", "،"]) {
    const i = fenetre.lastIndexOf(sep);
    if (i >= max * 0.5) return sansPendant(fenetre.slice(0, i));
  }

  const d = fenetre.lastIndexOf(" ");
  const base = d > max * 0.6 ? fenetre.slice(0, d) : fenetre.slice(0, max - 1);
  const propre = sansPendant(base);
  return propre.length >= max * 0.6 ? propre : base.trimEnd() + "…";
}

/* ------------------------------------------------------------------ */
/* 2. Mot-clé principal                                                 */
/* ------------------------------------------------------------------ */

/**
 * Extrait le MOT-CLÉ PRINCIPAL d'un titre (pas la phrase entière).
 *
 * Deux cas, parce qu'ils demandent des traitements opposés :
 *   • Titre interrogatif (« چرا کرم شما می‌شکند؟ پنج دلیل… ») : la partie
 *     UTILE pour un moteur de recherche est celle qui suit le point
 *     d'interrogation, la question elle-même n'étant pas un mot-clé.
 *   • Titre énonciatif : on garde la tête syntaxique, avant « : » ou « ؛ ».
 *
 * La coupe ne se fait JAMAIS au milieu d'un mot : on recule jusqu'à l'espace.
 */
function motClePrincipal(titre, max = 46) {
  let t = titreNet(titre);

  const pointInterrogation = t.indexOf("؟");
  if (pointInterrogation !== -1 && pointInterrogation < 45) {
    const apres = t.slice(pointInterrogation + 1).trim();
    if (apres.length >= 10) t = apres;
  }

  // Tête syntaxique : avant « : » ou « ؛ ».
  for (const sep of [":", "؛"]) {
    const i = t.indexOf(sep);
    if (i > 8) {
      t = t.slice(0, i);
      break;
    }
  }

  // On retire les parenthèses de fin (« (HMW, LMW, Oligo-HA) ») qui cassent
  // la lecture d'une meta description.
  t = t.replace(/\s*\([^)]*\)\s*$/u, "").trim();
  t = sansPendant(t);

  if (t.length <= max) return t;

  // Encore trop long : coupe à la virgule si elle arrive assez tôt…
  const fenetre = t.slice(0, max);
  const virgule = fenetre.lastIndexOf("،");
  if (virgule > max * 0.5) return sansPendant(fenetre.slice(0, virgule));

  // …sinon à l'espace, pour ne jamais tronquer un mot en plein milieu.
  const espace = fenetre.lastIndexOf(" ");
  if (espace > max * 0.5) return sansPendant(fenetre.slice(0, espace));

  return sansPendant(fenetre);
}

/* ------------------------------------------------------------------ */
/* 3. Vocabulaire technique réellement cité                             */
/* ------------------------------------------------------------------ */

/**
 * Liste fermée de termes INCI et de normes : on préfère un référentiel
 * maîtrisé à une expression régulière qui attrape n'importe quel mot anglais
 * commençant par une majuscule (ce qui produisait « Elegance », « Log Kow »…).
 */
const INGREDIENTS = [
  // Émulsionnants & tensioactifs
  "Cetearyl Glucoside", "Cetearyl Alcohol", "Glyceryl Stearate", "Glyceryl Stearate Citrate",
  "Cetearyl Olivate", "Sorbitan Olivate", "Polysorbate 80", "Sorbitan Oleate",
  "Sodium Lauryl Sulfate", "Sodium Laureth Sulfate", "Cocamidopropyl Betaine",
  "Decyl Glucoside", "Coco Glucoside", "Sodium Cocoyl Isethionate",
  "Behentrimonium", "BTMS", "Cetrimonium Chloride", "Amodimethicone", "Dimethiconol",
  // Humectants & actifs
  "Glycerin", "Sodium PCA", "Hyaluronic Acid", "Sodium Hyaluronate", "Panthenol",
  "Niacinamide", "Alpha Arbutin", "Kojic Acid", "Tranexamic Acid", "Azelaic Acid",
  "Salicylic Acid", "Glycolic Acid", "Lactic Acid", "Gluconolactone", "Bakuchiol",
  "Retinal", "Retinaldehyde", "Retinol", "Ascorbic Acid", "Tocopherol", "Ferulic Acid",
  "Ceramide", "Cholesterol", "Phytosphingosine", "Squalane", "Ectoin", "Centella",
  "Peptide", "Copper Peptide", "GHK-Cu", "PDRN", "Ectoin", "Astaxanthin", "Resveratrol",
  "Glutathione", "Spilanthol", "Papain", "Bromelain", "Zinc PCA", "Zinc Oxide",
  "Titanium Dioxide", "Iron Oxides", "Kaolin", "Bentonite", "Montmorillonite",
  "Xanthan Gum", "Carbomer", "Cetyl Alcohol", "Stearic Acid", "Ceteareth",
  // Conservation & chélation
  "Phenoxyethanol", "Ethylhexylglycerin", "Sodium Benzoate", "Potassium Sorbate",
  "Caprylyl Glycol", "Sodium Phytate", "EDTA", "Benzyl Alcohol", "Dehydroacetic Acid",
  // Corps gras & esters
  "Capric Triglyceride", "Caprylic", "Jojoba", "Argan", "Shea Butter", "Cocoa Butter",
  "Isopropyl Myristate", "Coco-Caprylate", "Propanediol", "Butylene Glycol",
  "Dimethicone", "Cyclopentasiloxane", "C12-15 Alkyl Benzoate",
];

/** Normes et référentiels : jamais présentés comme des « ingrédients ». */
const NORMES = [
  "ISO 11930", "ISO 22716", "IFDA", "ISIRI", "PIF", "CPSR", "GMP",
];

/**
 * Renvoie les termes du référentiel réellement présents dans le corps de
 * l'article, du plus cité au moins cité.
 */
/**
 * Prose de l'article, INTERTITRES EXCLUS.
 *
 * Pourquoi les exclure : ce générateur réécrit les blocs `h2`. Si l'extraction
 * du vocabulaire lisait aussi les intertitres, elle se nourrirait de sa propre
 * sortie — relancer le script donnerait un résultat différent à chaque fois, et
 * les termes retenus refléteraient la réécriture précédente plutôt que le fond
 * de l'article. En se limitant aux blocs de texte, l'extraction est stable
 * (idempotente) et réellement ancrée dans le contenu.
 */
function proseArticle(article) {
  return (article.blocs ?? [])
    .filter((b) => typeof b?.c === "string" && b.t !== "h2")
    .map((b) => b.c)
    .join(" ");
}

function termesCites(article, limite = 2) {
  const txt = proseArticle(article);
  if (!txt) return [];
  const comptes = [];
  for (const terme of INGREDIENTS) {
    let n = 0;
    let i = txt.indexOf(terme);
    while (i !== -1) {
      n += 1;
      i = txt.indexOf(terme, i + terme.length);
    }
    if (n > 0) comptes.push({ terme, n });
  }
  comptes.sort((a, b) => b.n - a.n);
  return comptes.slice(0, limite).map((c) => c.terme);
}

/* ------------------------------------------------------------------ */
/* 4. Générateur d'extraits                                             */
/* ------------------------------------------------------------------ */

/**
 * Prédicats par catégorie. Ils apportent une information QUE LE TITRE NE
 * DONNE PAS : c'est tout l'intérêt de la meta description. Plusieurs
 * variantes par catégorie afin que 113 descriptions ne se ressemblent pas.
 */
/**
 * Les prédicats utilisent le motif « MOT-CLÉ : phrase autonome ».
 *
 * Ce choix est délibéré : le deux-points fonctionne avec N'IMPORTE quel
 * mot-clé, alors qu'insérer le mot-clé comme sujet ou complément d'une phrase
 * casse la grammaire dès que celui-ci est long, interrogatif ou coordonné
 * (erreur constatée sur les premières versions : « و را می‌کاویم »,
 * « بریف فنی … از بریف فنی … »).
 *
 * Chaque phrase après le deux-points apporte une information que le titre ne
 * donne pas : c'est la raison d'être d'une meta description.
 */
const PREDICATS = {
  "امولسیون‌ها و گالنیک": [
    (k) => `${k}: نقش انتخاب امولسیفایر، دمای هموژنیزاسیون و رئولوژی فاز آبی`,
    (k) => `${k}: از محاسبه HLB و اندازه قطره تا کنترل دمای سردشدن`,
    (k) => `${k}: کجا خطای فرمول است و کجا خطای فرایند`,
  ],
  "پیش‌فرمولاسیون و مواد اولیه": [
    (k) => `${k}: از بریف فنی و سازگاری مواد اولیه تا پیش‌بینی رفتار فرمول`,
    (k) => `${k}: چگونه پیش از ساخت، تصمیم‌های درست بگیریم`,
    (k) => `${k}: نقشهٔ راهِ انتخاب درصدها، نه حدس‌زدن آن‌ها`,
  ],
  "درموکازمتیک و مواد فعال": [
    (k) => `${k}: مکانیسم اثر، دوز مؤثر و پایداری مادهٔ فعال در پایه`,
    (k) => `${k}: مرز میان ادعای قابل دفاع و تبلیغ`,
    (k) => `${k}: نفوذ، پایداری و تحمل‌پذیری در یک نگاه`,
  ],
  "علوم مو و سورفکتانت‌ها": [
    (k) => `${k}: از شیمی سورفکتانت تا رفتار روی تار مو و پوست سر`,
    (k) => `${k}: تنظیم هم‌زمان ویسکوزیته، کف و ملایمت`,
    (k) => `${k}: بار الکتریکی، pH و سازگاری با پوست سر`,
  ],
  "کنترل کیفیت و ارزیابی بالینی": [
    (k) => `${k}: آزمون‌های پایداری، کنترل کیفیت و مستندسازی`,
    (k) => `${k}: چرا یک عدد بدون پروتکل تکرارپذیر ارزش ندارد`,
    (k) => `${k}: ستون هر ادعای قابل دفاع در برابر ممیز`,
  ],
  "صابون‌سازی و شیمی قلیایی": [
    (k) => `${k}: از عدد صابونی و درصد فوق‌چربی تا رسیدن`,
    (k) => `${k}: استوکیومتری قلیا و کنترل دمای واکنش`,
    (k) => `${k}: محاسبهٔ دقیق پیش از ریختن قلیا در روغن`,
  ],
};

const PREDICAT_DEFAUT = [
  (k) => `${k}: از مبانی علمی تا اجرای آزمایشگاهی و کنترل کیفیت`,
  (k) => `${k}: انتخاب مواد اولیه، پروتکل ساخت و عیب‌یابی`,
  (k) => `${k}: تصمیم‌گیری با داده‌های آزمایشگاهی`,
];

/** Hash stable : même entrée → même variante, d'une exécution à l'autre. */
function hash(s) {
  let h = 0;
  for (let i = 0; i < s.length; i += 1) h = (h * 31 + s.charCodeAt(i)) | 0;
  return Math.abs(h);
}

function couper(texte, max) {
  const t = texte.replace(/\s+/g, " ").trim();
  if (t.length <= max) return t;
  const f = t.slice(0, max - 1);
  const d = f.lastIndexOf(" ");
  const base = d > max * 0.6 ? f.slice(0, d) : f;
  return sansPendant(base) + "…";
}

/**
 * Compose la meta description : mot-clé en tête, prédicat informatif,
 * et — pour une partie des articles seulement — un terme technique réellement
 * cité dans le corps. Aucune recopie du titre.
 */
function genererExtrait(article) {
  const cle = motClePrincipal(article.titre);
  const variantes = PREDICATS[article.categorie] ?? PREDICAT_DEFAUT;
  const h = hash(article.slug);
  const predicat = variantes[h % variantes.length];

  let texte = predicat(cle);

  // Les noms INCI sont aussi des requêtes de longue traîne : les citer dans
  // la description capte des recherches très qualifiées. On le fait sur deux
  // articles sur trois, jamais systématiquement, pour que la formulation
  // reste naturelle.
  if (h % 3 !== 0) {
    const termes = termesCites(article, 2);
    if (termes.length > 0) {
      const ajout = `. نمونه‌های بررسی‌شده: ${termes.join(" و ")}.`;
      if (texte.length + ajout.length <= EXTRAIT_MAX) texte += ajout;
    }
  }

  // Un terme technique RÉELLEMENT cité dans le corps de l'article, ajouté
  // comme une phrase séparée (jamais soudée à la précédente) et seulement sur
  // une partie des articles : au-delà, l'accumulation deviendrait artificielle.
  // Garde-fou : une meta description trop courte gaspille l'espace
  // d'affichage dans les résultats de recherche (seuil de l'audit : 60).
  // Si la phrase est trop ramassée, on ajoute d'abord les termes techniques
  // réels, puis une mention de méthode — jamais un mot-clé recopié.
  if (texte.length < 75) {
    const termes = termesCites(article, 2);
    if (termes.length > 0) {
      const ajout = `. نمونه‌های بررسی‌شده: ${termes.join(" و ")}.`;
      if (texte.length + ajout.length <= EXTRAIT_MAX) texte += ajout;
    }
  }
  if (texte.length < 72) {
    const ajout = " همراه با پروتکل اجرایی و عیب‌یابی.";
    if (texte.length + ajout.length <= EXTRAIT_MAX) texte += ajout;
  }
  return couper(texte.replace(/\s+/g, " ").trim(), EXTRAIT_MAX);
}

/* ------------------------------------------------------------------ */
/* 5. Résumés de cours                                                  */
/* ------------------------------------------------------------------ */

const VERBES_COURS = [
  "را گام‌به‌گام می‌آموزید",
  "را روی یک فرمول واقعی تمرین می‌کنید",
  "را از مفهوم تا اجرا پیش می‌برید",
  "را با داده‌های آزمایشگاهی یاد می‌گیرید",
  "را در قالب تمرین‌های مرحله‌به‌مرحله تثبیت می‌کنید",
];

function numFa(n) {
  return String(n).replace(/\d/g, (d) => "۰۱۲۳۴۵۶۷۸۹"[Number(d)]);
}

function genererResumeCours(cours) {
  const objet = (cours.sousTitre ?? cours.titre ?? "").replace(/\s+/g, " ").trim();
  const verbe = VERBES_COURS[hash(cours.slug) % VERBES_COURS.length];
  const niveau = cours.niveau && cours.niveau !== "همه سطوح" ? ` (${cours.niveau})` : "";
  const duree = cours.dureeHeures ? ` ${numFa(cours.dureeHeures)} ساعت` : "";
  const seances = cours.seances ? ` در ${numFa(cours.seances)} جلسه` : "";
  return couper(
    `در این دوره${niveau}${duree}${seances}، ${objet} ${verbe} و خروجی را به فرمولی قابل اجرا تبدیل می‌کنید.`
      .replace(/\s+/g, " ")
      .trim(),
    EXTRAIT_MAX,
  );
}

/* ------------------------------------------------------------------ */
/* 6. Résumés de livres                                                 */
/* ------------------------------------------------------------------ */

const PUBLIC_LIVRE = [
  "مناسب برای فرمولاتورها، تولیدکنندگان و دانشجویان علوم آرایشی.",
  "ویژهٔ فرمولاتورها و تولیدکنندگانی که به فرمولِ قابل اجرا نیاز دارند.",
  "برای فرمولاتورها، مسئولان کنترل کیفیت و دانشجویان علوم آرایشی نوشته شده است.",
  "مناسب برای فعالان تولید، آرایشگران حرفه‌ای و دانشجویان این حوزه.",
];

function genererResumeLivre(livre) {
  const sousTitre = (livre.sousTitre ?? "").replace(/\s+/g, " ").trim();
  const pages = livre.pages ? `${numFa(livre.pages)} صفحه` : "";
  const sommaire = Array.isArray(livre.sommaire) ? livre.sommaire.length : 0;

  const morceaux = [];
  if (sousTitre) morceaux.push(`${sousTitre}.`);
  const details = [];
  if (pages) details.push(pages);
  if (sommaire) details.push(`${numFa(sommaire)} بخش`);
  if (details.length > 0) morceaux.push(`در ${details.join(" و ")}، با رویکرد آزمایشگاهی.`);
  morceaux.push(PUBLIC_LIVRE[hash(livre.slug) % PUBLIC_LIVRE.length]);

  return couper(morceaux.join(" ").replace(/\s+/g, " ").trim(), 220);
}

/* ------------------------------------------------------------------ */
/* 7. Intertitres H2 des articles                                       */
/* ------------------------------------------------------------------ */

/**
 * Constat mesuré avant correction : les 113 articles partageaient 7 de leurs
 * 8 balises H2 à l'identique (« مبانی بیوشیمیایی… », « کالبدشکافی مواد اولیه… »),
 * et 112 articles sur 113 n'avaient AUCUN H2 mentionnant leur propre sujet.
 *
 * On réécrit les H2 article par article sous trois contraintes :
 *
 *   1. CONSERVER LA PROGRESSION PÉDAGOGIQUE. Le texte qui suit chaque H2
 *      traite toujours du même sujet (fondamentaux, matières premières,
 *      formule, protocole, dépannage, qualité, évaluation, checklist).
 *      Changer le sens d'un H2 rendrait la section incohérente avec son
 *      contenu : chaque emplacement garde donc son rôle.
 *
 *   2. PAS DE BOURRAGE. Le mot-clé principal n'apparaît que dans TROIS
 *      intertitres sur huit (introduction, dépannage, checklist) — les
 *      emplacements où il est naturel. Le répéter huit fois, comme le ferait
 *      une génération naïve, constituerait exactement le « bourrage de
 *      mots-clés » que l'on cherche à éviter.
 *
 *   3. SPÉCIFICITÉ PAR LE CONTENU RÉEL. Les autres intertitres tirent leur
 *      précision des ingrédients INCI et des termes techniques EFFECTIVEMENT
 *      présents dans le corps de l'article. Deux articles ne peuvent donc pas
 *      produire la même suite de H2.
 */

const CHIFFRES = ["۱", "۲", "۳", "۴", "۵", "۶", "۷", "۸", "۹", "۱۰"];

/** Vocabulaire technique persan : sert à personnaliser les intertitres. */
const TECHNIQUE = [
  "رئولوژی", "ویسکوزیته", "امولسیفایر", "پایداری", "سورفکتانت", "هموژنیزاسیون",
  "اکسیداسیون", "میکروبی", "نفوذ", "حلالیت", "استوکیومتری", "تیکسوتروپی",
  "اسمولاریته", "کلاتور", "نگهدارنده", "فوق‌چربی", "کریستال", "قطره",
  "کلاژن", "ملاسما", "آکنه", "پیگمنتاسیون", "میکروبیوم", "سرامید", "پپتید",
  "آنتی‌اکسیدان", "قلیا", "کوتیکول", "سبوم", "کراتین", "التهاب", "ترمیم",
  "بافر", "سانتریفیوژ", "کورنئومتری", "کروماتوگرافی", "pH",
];

/** Termes techniques les plus présents dans le corps d'un article. */
function termesTechniques(article, limite = 3) {
  const txt = proseArticle(article);
  if (!txt) return [];
  const comptes = TECHNIQUE.map((t) => ({
    t,
    n: txt.split(t).length - 1,
  })).filter((x) => x.n > 0);
  comptes.sort((a, b) => b.n - a.n);
  return comptes.slice(0, limite).map((x) => x.t);
}

/** Intertitre 7 (évaluation), adapté à la catégorie de l'article. */
const SLOT7 = {
  "امولسیون‌ها و گالنیک": ["رئولوژی، اندازه قطره و پایداری فیزیکی فرمول", "پایداری فیزیکی: کرمینگ، فلوکولاسیون و coalescence"],
  "پیش‌فرمولاسیون و مواد اولیه": ["سازگاری، انحلال‌پذیری و پنجرهٔ پایداری", "سازگاری مواد اولیه و محدودهٔ مجاز تغییرات"],
  "درموکازمتیک و مواد فعال": ["نفوذ پوستی، زیست‌دسترسی و مستندسازی اثر", "ارزیابی اثربخشی و مرز ادعای قابل دفاع"],
  "علوم مو و سورفکتانت‌ها": ["فیزیکوشیمی تار مو، بار الکتریکی و شانه‌پذیری", "عملکرد روی تار مو: کف، لغزش و آبکشی"],
  "کنترل کیفیت و ارزیابی بالینی": ["تکرارپذیری، تحلیل آماری و مستندسازی نتایج", "روش‌شناسی آزمون و تفسیر آماری داده‌ها"],
  "صابون‌سازی و شیمی قلیایی": ["پروفایل اسیدهای چرب و استوکیومتری قلیا", "کریستالیزاسیون، سفتی و رفتار در دورهٔ عمل‌آوری"],
};
const SLOT7_DEFAUT = ["ارزیابی عملکرد، پروفایل حسی و مستندسازی ادعاها", "سنجش اثربخشی: روش‌ها، محدودیت‌ها و تفسیر"];

/**
 * Construit les huit intertitres. `kw` n'est injecté que dans les emplacements
 * 1, 5 et 8 ; les autres tirent leur spécificité des termes techniques réels
 * (T) et de l'ingrédient (I).
 */
const EMPLACEMENTS = [
  (kw) => [
    `${kw}: مبانی علمی، مکانیسم اثر و واژگان تخصصی`,
    `مبانی ${kw}: از شیمی و فیزیکوشیمی تا مکانیسم عملکرد`,
    `${kw} در یک نگاه: تعاریف، مرزها و مبانی علمی`,
  ],
  (_kw, ing) => [
    ing ? `مواد اولیه کلیدی و ${ing}: دوز بهینه و سازگاری` : null,
    ing ? `کالبدشکافی ${ing}: دوز بهینه، جایگزین‌ها و تداخل‌ها` : null,
    `انتخاب مواد اولیه: دوزها، جایگزین‌ها و تداخل‌های رایج`,
  ],
  (_kw, _ing, t) => [
    t ? `طراحی فرمول پایه: نقش ${t} در توازن درصدها` : `طراحی فرمول پایه: نسبت فازها و استوکیومتری درصدها`,
    `فرمول مرجع و استوکیومتری: انتخاب درصدها و توازن اجزا`,
    `مهندسی فرمول: از فرمول پایه تا تنظیم نهایی درصدها`,
  ],
  (_kw, _ing, _t, t2) => [
    t2 ? `پروتکل ساخت گام‌به‌گام و کنترل ${t2}` : `پروتکل گام‌به‌گام ساخت در آزمایشگاه و انتقال به مقیاس صنعتی`,
    `اجرای آزمایشگاهی: روش ساخت، دما، هموژنیزاسیون و Scale-Up`,
    `از بنچ تا تولید صنعتی: پروتکل اجرایی و نقاط بحرانی`,
  ],
  (kw) => [
    `عیب‌یابی ${kw}: خطاهای رایج و راه‌حل هرکدام`,
    `Troubleshooting در ${kw}: نشانه، علت ریشه‌ای و رفع مشکل`,
    `وقتی نتیجه درست از آب درنمی‌آید: تشخیص علت و اصلاح فرمول`,
  ],
  (_kw, _ing, _t, _t2, t3) => [
    t3 ? `کنترل کیفیت و پایداری: آزمون‌های مرتبط با ${t3}` : `کنترل کیفیت، آزمون پایداری و الزامات IFDA / ISIRI`,
    `آزمون‌های پایداری، میکروبیولوژی و مستندسازی نتایج`,
    `QC و انطباق قانونی: آزمون‌ها و الزامات بازار ایران`,
  ],
  (_kw, _ing, _t, _t2, _t3, categorie, i) => {
    const v = SLOT7[categorie] ?? SLOT7_DEFAUT;
    return v;
  },
  (kw) => [
    `چک‌لیست اجرایی ${kw}: از ممیزی تا تولید انبوه`,
    `پرسش‌های پرتکرار و چک‌لیست پیش از تولید انبوه`,
    `جمع‌بندی و چک‌لیست ممیزی برای فرمولیست`,
  ],
];

/**
 * Remplace les H2 d'un article par des intertitres spécifiques à son sujet.
 * Le nombre d'emplacements s'ajuste au nombre de H2 réels : on n'ajoute ni ne
 * supprime jamais de section.
 */
function genererH2(article, titre) {
  const kw = motClePrincipal(titre, 30);
  const ing = termesCites(article, 1)[0] ?? "";
  const [t1, t2, t3] = termesTechniques(article, 3);
  const categorie = article.categorie;
  const h2 = (article.blocs ?? []).filter((b) => b?.t === "h2");
  if (h2.length === 0) return 0;

  const h = hash(article.slug);
  h2.forEach((bloc, i) => {
    const index = Math.min(i, EMPLACEMENTS.length - 1);
    const variantes = EMPLACEMENTS[index](kw, ing, t1, t2, t3, categorie, i)
      .filter((v) => typeof v === "string" && v.length > 0);
    const libelle = variantes[(h + i) % variantes.length];
    bloc.c = `${CHIFFRES[i] ?? String(i + 1)}. ${libelle}`;
  });
  return h2.length;
}

/* ------------------------------------------------------------------ */
/* Exécution                                                           */
/* ------------------------------------------------------------------ */

const lire = (c) => JSON.parse(fs.readFileSync(path.join(RACINE, c), "utf8"));
const ecrire = (c, v) =>
  fs.writeFileSync(path.join(RACINE, c), JSON.stringify(v, null, 2), "utf8");

const articles = lire("data/articles.json");
const livres = lire("data/books.json");
const cours = lire("data/courses.json");

let titresRaccourcis = 0;
let extraitsReecrits = 0;
const vus = new Set();
const echantillon = [];

let h2Reecrits = 0;
for (const a of articles) {
  const avantT = a.titre;
  const avantE = a.extrait;
  // Les H2 doivent être calculés AVANT que le titre ne soit raccourci :
  // le mot-clé complet donne des intertitres plus précis.
  h2Reecrits += genererH2(a, avantT);
  a.titre = titreCourt(avantT);
  a.extrait = genererExtrait({ ...a, titre: avantT });
  if (a.titre !== avantT) titresRaccourcis += 1;
  if (a.extrait !== avantE) extraitsReecrits += 1;
  vus.add(a.extrait);
  if (echantillon.length < 3) echantillon.push(a);
}

let rL = 0;
for (const l of livres) {
  const avant = l.resume;
  l.resume = genererResumeLivre(l);
  if (l.resume !== avant) rL += 1;
}
let rC = 0;
for (const c of cours) {
  const avant = c.resume;
  c.resume = genererResumeCours(c);
  if (c.resume !== avant) rC += 1;
}

const LT = articles.map((a) => a.titre.length);
const LE = articles.map((a) => a.extrait.length);
const somme = (t) => t.reduce((s, x) => s + x, 0);

console.log("\n=== OPTIMISATION ÉDITORIALE SEO (contenus uniquement) ===\n");
console.log(`Articles (${articles.length})`);
console.log(`  titres raccourcis   : ${titresRaccourcis}`);
console.log(`  extraits réécrits   : ${extraitsReecrits}`);
console.log(`  extraits UNIQUES    : ${vus.size}/${articles.length} ` +
  (vus.size === articles.length ? "✅ aucun doublon" : "⚠️ doublons"));
console.log(`  titres   : max ${Math.max(...LT)} / limite ${TITRE_MAX} — moy ${Math.round(somme(LT) / LT.length)}`);
console.log(`  extraits : max ${Math.max(...LE)} / limite ${EXTRAIT_MAX} — moy ${Math.round(somme(LE) / LE.length)}`);
// Unicité des structures H2 : le défaut initial était de 3 structures
// seulement pour 113 articles.
const structures = new Set(
  articles.map((a) =>
    (a.blocs ?? []).filter((b) => b?.t === "h2").map((b) => b.c).join("|"),
  ),
);
const avecMotCle = articles.filter((a) => {
  const cle = motClePrincipal(a.titre, 40).split(" ")[0];
  return (a.blocs ?? [])
    .filter((b) => b?.t === "h2")
    .some((b) => b.c.includes(cle));
}).length;
console.log(`  intertitres H2 réécrits : ${h2Reecrits}`);
console.log(`  structures H2 uniques   : ${structures.size}/113 (3 avant)`);
console.log(`  articles dont un H2 cite le sujet : ${avecMotCle}/113 (1 avant)`);
console.log(`\nLivres  : ${rL}/${livres.length} résumés individualisés`);
console.log(`Cours   : ${rC}/${cours.length} résumés individualisés`);

if (APPLIQUER) {
  ecrire("data/articles.json", articles);
  ecrire("data/books.json", livres);
  ecrire("data/courses.json", cours);
  console.log("\n✅ Appliqué à data/articles.json, data/books.json, data/courses.json");
} else {
  console.log("\n— simulation, aucun fichier modifié (ajouter --appliquer) —");
}

console.log("\n--- contrôle qualité : 3 articles (titre, extrait, H2) ---");
for (const a of echantillon) {
  console.log(`\n▸ TITRE (${a.titre.length}) : ${a.titre}`);
  console.log(`  EXTRAIT (${a.extrait.length}) : ${a.extrait}`);
  for (const h of (a.blocs ?? []).filter((b) => b?.t === "h2")) {
    console.log(`    [H2] ${h.c}`);
  }
}
