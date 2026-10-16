// scripts/generate-unique-post-images.mjs
// Selects 339 perceptually distinct (dHash verified), topic-matched authentic photographs
// (prioritizing AI-generated lab photos and humanized scientist/chemist/artisan/laboratory photos)
// and creates 3 unique mastered JPEGs per blog post (113 * 3 = 339 images):
//   - public/images/blog/posts/<slug>-cover.jpg
//   - public/images/blog/posts/<slug>-lab.jpg
//   - public/images/blog/posts/<slug>-process.jpg
// Guarantees ZERO reuse across all 113 blog posts (every image is used strictly ONCE).

import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { PART1 } from "./blog-data/part1.mjs";
import { PART2 } from "./blog-data/part2.mjs";
import { PART3 } from "./blog-data/part3.mjs";
import { PART4 } from "./blog-data/part4.mjs";
import { PART5 } from "./blog-data/part5.mjs";

const ROOT = process.cwd();
const POSTS_IMG_DIR = path.join(ROOT, "public", "images", "blog", "posts");
fs.mkdirSync(POSTS_IMG_DIR, { recursive: true });

const allItems = [...PART1, ...PART2, ...PART3, ...PART4, ...PART5];

const candidateDirs = [
  path.join(ROOT, "public", "images", "blog"),
  path.join(ROOT, "image-search")
];

const rawFiles = [];
for (const dir of candidateDirs) {
  if (!fs.existsSync(dir)) continue;
  for (const entry of fs.readdirSync(dir)) {
    const full = path.join(dir, entry);
    if (!fs.statSync(full).isFile()) continue;
    if (entry.endsWith(".svg")) continue;
    if (fs.statSync(full).size < 8500) continue;
    rawFiles.push(full);
  }
}

const HUMANIZED_BOOST_KEYS = [
  "gen-",
  "lab-",
  "chemist",
  "scientist",
  "researcher",
  "pharmacist",
  "artisan",
  "formulator",
  "dermatologist",
  "biotechnology",
  "technician",
  "compounding",
  "pipetting",
  "homogenizer",
  "viscometer",
  "ph-meter",
  "centrifuge",
  "microbiology",
  "microscope",
  "beaker",
  "stirrer",
  "mortar",
  "saffron",
  "pomegranate",
  "rose",
  "cream-swirl",
  "soap",
  "castile",
  "shaving",
  "hair-care"
];

function analyzeImage(filePath) {
  try {
    const out = execFileSync(
      "convert",
      [filePath, "-resize", "9x8!", "-colorspace", "Gray", "-depth", "8", "pgm:-"],
      { stdio: ["ignore", "pipe", "ignore"] }
    );
    const pixels = out.slice(out.length - 72);
    if (pixels.length < 72) return null;

    let bits = "";
    let whiteBorderCount = 0;
    for (let r = 0; r < 8; r++) {
      for (let c = 0; c < 8; c++) {
        const val = pixels[r * 9 + c];
        const next = pixels[r * 9 + c + 1];
        bits += val > next ? "1" : "0";
        if ((r === 0 || r === 7 || c === 0 || c === 7) && val > 246) {
          whiteBorderCount++;
        }
      }
    }

    const base = path.basename(filePath).toLowerCase();
    const isOrigGen = base.startsWith("gen-") || base.startsWith("lab-");
    const isHumanized = HUMANIZED_BOOST_KEYS.some((k) => base.includes(k));
    const naturalScore = (isOrigGen ? 70 : isHumanized ? 35 : 0) - whiteBorderCount * 1.5;

    return { filePath, base, bits, naturalScore };
  } catch {
    return null;
  }
}

function hamming(a, b) {
  let d = 0;
  for (let i = 0; i < 64; i++) {
    if (a[i] !== b[i]) d++;
  }
  return d;
}

console.log(`Analyzing ${rawFiles.length} candidate photographs for perceptual uniqueness...`);
const analyzed = [];
for (const f of rawFiles) {
  const info = analyzeImage(f);
  if (info) analyzed.push(info);
}

analyzed.sort((a, b) => b.naturalScore - a.naturalScore);

const uniquePool = [];
for (const item of analyzed) {
  if (!uniquePool.some((u) => hamming(u.bits, item.bits) <= 5)) {
    uniquePool.push(item);
  }
}

const needed = allItems.length * 3;
console.log(`Perceptually distinct photographs available: ${uniquePool.length} (needed: ${needed})`);

if (uniquePool.length < needed) {
  throw new Error(`Not enough unique images: have ${uniquePool.length}, need ${needed}`);
}

const TOPIC_KEYWORDS = [
  { match: ["soap", "saponification", "castile", "shaving", "soda-ash", "herbal-medicinal"], imgKeys: ["soap", "castile", "shaving", "artisan", "olive-oil", "shea-butter", "charcoal", "turmeric", "goat-milk", "glycerin"] },
  { match: ["shampoo", "hair", "conditioner", "curl", "purple-toning", "scalp", "dandruff", "bond-building", "leave-in", "hard-water"], imgKeys: ["shampoo", "hair", "conditioner", "rosemary", "foam", "surfactant", "syndet"] },
  { match: ["sunscreen", "spf", "tinted-sunscreen", "after-sun"], imgKeys: ["sunscreen", "spf", "uv", "aloe", "cream-swirl", "mineral", "formulator"] },
  { match: ["retinol", "retinoids", "bakuchiol", "night", "chrono"], imgKeys: ["retinol", "amber", "pipette", "pipetting", "golden-facial-oil", "jojoba"] },
  { match: ["vitamin-c", "glutathione", "antioxidant"], imgKeys: ["vitamin-c", "amber", "saffron", "pomegranate", "green-tea", "scientist"] },
  { match: ["aha", "bha", "pha", "peeling", "hydroxy-acids", "acne", "azelaic", "salicylic", "post-acne"], imgKeys: ["peel", "aha", "niacinamide", "pipette", "pipetting", "dropper", "green-tea", "centella"] },
  { match: ["clay", "mask", "powder", "waterless", "sensory-modifiers", "dry-shampoo"], imgKeys: ["clay", "powder", "balance", "mortar", "compounding", "petri", "flatlay"] },
  { match: ["wax", "balm", "lip", "oeleogels", "vegan-waxes", "hand-foot"], imgKeys: ["beeswax", "lip-balm", "shea-butter", "cream-swirl", "compounding"] },
  { match: ["botanical", "saffron", "rose", "pomegranate", "licorice", "hydrolat", "toner", "chamomile", "essential-oil", "fragrance"], imgKeys: ["saffron", "rose", "pomegranate", "licorice", "chamomile", "lavender", "mortar", "botanical", "green-tea", "aloe", "herbalist", "distillation"] },
  { match: ["peptide", "pdrn", "exosome", "nad", "spilanthol", "eye-contour", "neck", "stretch-marks"], imgKeys: ["copper-peptide", "biotechnology", "pipette", "pipetting", "serum", "dropper", "microscope"] },
  { match: ["ceramide", "barrier", "sensitive", "baby", "cica", "post-laser", "intimate", "urea", "humectant", "hyaluronic", "ectoin", "squalane", "lipid", "amino"], imgKeys: ["ceramide", "face-cream", "cream-swirl", "centella", "aloe", "hyaluronic", "pink-moisturizing", "formulator", "dermatologist"] },
  { match: ["emulsion", "hlb", "separates", "liquid-crystals", "water-in-oil", "hipe", "cold-process-emulsion", "pickering", "microemulsion", "biphasic", "silicone", "rheology", "gums"], imgKeys: ["emulsion", "homogenizer", "stirrer", "beaker", "xanthan", "water-bath", "biphasic", "microscope", "chemist", "technician"] },
  { match: ["clinical", "stability", "challenge-test", "hurdle", "packaging", "scale-up", "iso-22716", "ifda", "reverse-engineering", "brookfield", "sensory-evaluation", "cost-optimization", "brand-launch", "preservative", "water-quality", "chelating"], imgKeys: ["viscometer", "ph-meter", "centrifuge", "microbiology", "scientist", "dermatologist", "balance", "stainless-steel", "incubator", "airless", "chemist", "filling-machin", "flasks"] }
];

function scorePhotoForArticle(photo, article) {
  let score = photo.naturalScore;
  const slugAndCat = `${article.slug} ${article.categorie}`.toLowerCase();

  for (const group of TOPIC_KEYWORDS) {
    if (group.match.some((m) => slugAndCat.includes(m))) {
      if (group.imgKeys.some((k) => photo.base.includes(k))) {
        score += 45;
      }
    }
  }
  return score;
}

const usedPhotoPaths = new Set();

function pickBestUnusedPhoto(article, avoidBases = []) {
  let best = null;
  let bestScore = -Infinity;

  for (const p of uniquePool) {
    if (usedPhotoPaths.has(p.filePath)) continue;
    let s = scorePhotoForArticle(p, article);
    for (const prev of avoidBases) {
      if (prev.slice(0, 18) === p.base.slice(0, 18)) {
        s -= 30;
      }
    }
    if (s > bestScore) {
      bestScore = s;
      best = p;
    }
  }
  usedPhotoPaths.add(best.filePath);
  return best;
}

console.log(`Mastering ${needed} exclusive photographs (3 per article, 0 reuse)...`);

for (let i = 0; i < allItems.length; i++) {
  const item = allItems[i];
  const coverPhoto = pickBestUnusedPhoto(item, []);
  const labPhoto = pickBestUnusedPhoto(item, [coverPhoto.base]);
  const procPhoto = pickBestUnusedPhoto(item, [coverPhoto.base, labPhoto.base]);

  const outCover = path.join(POSTS_IMG_DIR, `${item.slug}-cover.jpg`);
  const outLab = path.join(POSTS_IMG_DIR, `${item.slug}-lab.jpg`);
  const outProc = path.join(POSTS_IMG_DIR, `${item.slug}-process.jpg`);

  execFileSync("convert", [
    coverPhoto.filePath,
    "-gravity", "center",
    "-crop", "90%x90%+0+0", "+repage",
    "-resize", "880x495^",
    "-gravity", "center",
    "-extent", "880x495",
    "-modulate", "102,106,100",
    "-quality", "80",
    outCover
  ]);

  execFileSync("convert", [
    labPhoto.filePath,
    "-gravity", "center",
    "-crop", "88%x88%+0+0", "+repage",
    "-resize", "880x495^",
    "-gravity", "center",
    "-extent", "880x495",
    "-modulate", "101,105,100",
    "-quality", "80",
    outLab
  ]);

  execFileSync("convert", [
    procPhoto.filePath,
    "-gravity", "center",
    "-crop", "88%x88%+0+0", "+repage",
    "-resize", "880x495^",
    "-gravity", "center",
    "-extent", "880x495",
    "-modulate", "101,104,100",
    "-quality", "80",
    outProc
  ]);

  if ((i + 1) % 25 === 0 || i === allItems.length - 1) {
    console.log(`  Processed ${i + 1}/${allItems.length} articles (${(i + 1) * 3} unique photos)...`);
  }
}

console.log(`Done! Total unique source photos used: ${usedPhotoPaths.size} for ${allItems.length} articles (strictly 1 use per photo).`);
