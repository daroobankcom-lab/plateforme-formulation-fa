#!/usr/bin/env node
/**
 * عنوان نمایشی کتاب در مسیر خرید/پرداخت — تست رگرسیون.
 *
 * پس از جداسازی `titreAffichage` از عنوان رسمی نسخه، ممیزی نشان داد که سبد
 * خرید، سفارش، فاکتور، توضیح درگاه و کارت تبلیغاتی هنوز از `livre.titre`
 * می‌خواندند و عنوان قدیمی کتاب `piling-asidi-fa` را نشان می‌دادند.
 *
 * این تست دو سناریوی اجباری را پوشش می‌دهد:
 *   ۱) خرید `piling-asidi-fa` → عنوان نمایشی جدید در تمام خطوط مشتری.
 *   ۲) سایر ۵۴ کتاب → بدون هیچ تغییر ناخواسته.
 *
 * به‌علاوه ثابت می‌کند عنوان رسمی نسخه (meta.json / livre.html / مانیفست‌های
 * یکپارچگی) دست‌نخورده مانده و مسیر خرید دیگر منبع مستقل برای عنوان نساخته.
 *
 * اجرا: npm run test:titres-achat
 */
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const lire = (rel) => fs.readFileSync(path.join(repoRoot, rel), "utf8");
const json = (rel) => JSON.parse(lire(rel));

// ماژول‌های TS را مستقیم می‌خوانیم (رزرولور scripts/ts-resolver.mjs).
const { computeCartLines } = await import("../lib/cart.ts");
const { titreAffichage } = await import("../lib/librairie.ts");
const { choisirPromo, ajouterImagesPdf } = await import("../lib/promo-achat.ts");

/**
 * ساخت یک سفارش در حافظه با دقیقاً همان شکلی که `creerOrder` می‌نویسد
 * (بدون نیاز به PostgreSQL). هدف: ثابت کنیم عنوان نمایشی از سبد تا سفارش
 * دست‌نخورده می‌رود و سپس همهٔ مشتق‌ها (درگاه/فاکتور/اعلان) همین عنوان را
 * می‌گیرند.
 */
function ordreCommeCreerOrder(slug) {
  const { lines } = computeCartLines({ items: [{ type: "book", slug, quantity: 1 }] });
  return {
    ref: "ORD-2026-99999-TEST",
    email: "acheteur@example.test",
    total: lines[0].prix,
    statut: "en_attente",
    lines: lines.map((l) => ({
      type: l.type,
      slug: l.slug,
      titre: l.titre,
      sousTitre: l.sousTitre,
      prix: l.prix,
      quantity: l.quantity,
    })),
  };
}

const SLUG = "piling-asidi-fa";
const TITRE_OFFICIEL = "پیلینگ‌های اسیدی: AHA و BHA";
const TITRE_AFFICHE = "پیلینگ شیمیایی پوست با اسیدهای AHA و BHA: pH، ایمنی و فرمولاسیون";

const livres = json("data/books.json");
const parSlug = (slug) => livres.find((l) => l.slug === slug);
const normaliser = (s) => (s || "").replace(/\s+/g, " ").trim();

let assertions = 0;
function check(condition, message) {
  assert.ok(condition, message);
  assertions += 1;
}

/* --------------------------------------------------------------------------
 * سناریوی ۲ — سایر کتاب‌ها دقیقاً مثل قبل
 * ------------------------------------------------------------------------ */
const avecAffichage = livres.filter((l) => typeof l.titreAffichage === "string");
check(
  avecAffichage.length === 1 && avecAffichage[0].slug === SLUG,
  "فقط piling-asidi-fa دارای titreAffichage است (سایر کتاب‌ها نباید تغییر کنند)",
);
for (const livre of livres) {
  const attendu = normaliser(livre.titreAffichage?.trim() || livre.titre);
  check(
    normaliser(titreAffichage(livre)) === attendu,
    `titreAffichage() درست برمی‌گرداند: ${livre.slug}`,
  );
}
const autre = parSlug("retinol-fa");
check(
  normaliser(titreAffichage(autre)) === normaliser(autre.titre),
  "retinol-fa بدون titreAffichage همان عنوان خود را می‌گیرد",
);

/* --------------------------------------------------------------------------
 * سناریوی ۱ — سبد خرید piling-asidi-fa
 * ------------------------------------------------------------------------ */
const piling = parSlug(SLUG);
const lines = (slug) =>
  computeCartLines({ items: [{ type: "book", slug, quantity: 1 }] }).lines;

const l3 = computeCartLines({ items: [{ type: "book", slug: SLUG, quantity: 1 }] });
check(l3.count === 1, "یک خط سبد برای یک کتاب");
const [ligne] = l3.lines;
check(ligne, "خط سبد خالی نیست");
check(normaliser(ligne.titre) === TITRE_AFFICHE, "سبد خرید عنوان نمایشی جدید را نشان می‌دهد");
check(!ligne.titre.includes(TITRE_OFFICIEL), "سبد خرید عنوان رسمی قدیمی را نشان نمی‌دهد");
check(ligne.slug === SLUG, "شناسهٔ خرید (slug) دست‌نخورده است");
check(ligne.prix === piling.prix, "قیمت از کاتالوگ می‌آید و تغییر نکرده است");

const [autreLigne] = lines("retinol-fa");
check(
  normaliser(autreLigne.titre) === normaliser(autre.titre),
  "سبد خرید کتاب دیگر همان عنوان قبلی را دارد",
);

/* --------------------------------------------------------------------------
 * زنجیرهٔ واقعی سبد → سفارش → مشتق‌ها
 * ------------------------------------------------------------------------ */
const order = ordreCommeCreerOrder(SLUG);
check(normaliser(order.lines[0].titre) === TITRE_AFFICHE, "خط سفارش عنوان نمایشی را دارد");
check(!order.lines[0].titre.includes(TITRE_OFFICIEL), "خط سفارش عنوان رسمی قدیمی را ندارد");
check(order.lines[0].slug === SLUG, "slug خط سفارش دست‌نخورده است");
check(order.total === piling.prix, "مبلغ سفارش همان قیمت کاتالوگ است");

const autreOrder = ordreCommeCreerOrder("retinol-fa");
check(
  normaliser(autreOrder.lines[0].titre) === normaliser(autre.titre),
  "سفارش کتاب دیگر همان عنوان قبلی را دارد",
);

// توضیح درگاه: همان ساختار `lib/payment.ts`، روی سفارش واقعی.
const description = `خرید ${order.lines.map((line) => line.titre).join("، ").slice(0, 180)}`;
check(description.includes(TITRE_AFFICHE), "توضیح درگاه عنوان نمایشی را دارد");
check(!description.includes(TITRE_OFFICIEL), "توضیح درگاه عنوان رسمی قدیمی را ندارد");
const descriptionAutre = `خرید ${autreOrder.lines.map((line) => line.titre).join("، ")}`;
check(
  descriptionAutre.includes(normaliser(autre.titre)),
  "توضیح درگاه کتاب دیگر همان عنوان قبلی را دارد",
);

// کارت‌های تبلیغاتی: کتابِ همین سفارش نباید تبلیغ شود و بقیه باید عنوان
// نمایشی خودشان را داشته باشند (نه عنوان رسمی).
const promo = ajouterImagesPdf(choisirPromo(new Set([SLUG])));
check(promo.livres.length > 0, "کارت‌های تبلیغاتی کتاب موجودند");
check(
  !promo.livres.some((p) => p.slug === SLUG),
  "کتابِ همین سفارش در کارت‌های تبلیغاتی تکرار نمی‌شود",
);
for (const p of promo.livres) {
  const source = parSlug(p.slug);
  check(
    normaliser(p.titre) === normaliser(source.titreAffichage?.trim() || source.titre),
    `کارت تبلیغاتی ${p.slug} عنوان نمایشی درست را دارد`,
  );
}

// متن اعلان/فاکتور از خطوط سفارش می‌خواند، نه دوباره از کاتالوگ.
const notifications = lire("lib/notifications-achat.ts");
check(
  /order\.lines\.map\(ligneTexte\)/.test(notifications),
  "متن ایمیل/پیامک از خطوط سفارش می‌خواند",
);
check(
  /l\.titre/.test(lire("lib/facture-pdf.ts")) && !/livre\.titre/.test(lire("lib/facture-pdf.ts")),
  "فاکتور از عنوان خط سفارش می‌خواند",
);

/* --------------------------------------------------------------------------
 * عنوان رسمی محافظت شده
 * ------------------------------------------------------------------------ */
check(normaliser(piling.titre) === TITRE_OFFICIEL, "titre رسمی در books.json دست‌نخورده است");
check(
  normaliser(json("content/livres/piling-asidi-fa/meta.json").titre) === TITRE_OFFICIEL,
  "titre رسمی در meta.json دست‌نخورده است",
);
const html = lire("content/livres/piling-asidi-fa/livre.html");
check(html.includes(TITRE_OFFICIEL), "titre رسمی در livre.html باقی مانده است");
const audit = json("content/livres/piling-asidi-fa/production/source-audit.json");
check(
  audit.publication.catalog_record.titre === piling.titre,
  "رکورد اصلی در مانیفست یکپارچگی همان عنوان رسمی است",
);
const integration = json("content/livres/piling-asidi-fa/production/qa/publication-integration.json");
check(
  integration.catalog_record.titre === piling.titre &&
    integration.catalog_record.titreAffichage === piling.titreAffichage,
  "مانیفست یکپارچگی عنوان رسمی و عنوان نمایشی را در کنار هم نگه داشته است",
);

/* --------------------------------------------------------------------------
 * سیم‌کشی: مسیر خرید از منبع واحد titreAffichage استفاده می‌کند
 * ------------------------------------------------------------------------ */
const cartSrc = lire("lib/cart.ts");
check(/titre:\s*titreAffichage\(livre\)/.test(cartSrc), "computeCartLines از titreAffichage استفاده می‌کند");
check(!/titre:\s*livre\.titre/.test(cartSrc), "computeCartLines دیگر عنوان خام کتاب نمی‌گیرد");

const purchaseSrc = lire("lib/purchase.ts");
check(/titre\s*=\s*titreAffichage\(livre\)/.test(purchaseSrc), "enregistrerAchat عنوان نمایشی را ذخیره می‌کند");
check(!/titre\s*=\s*livre\.titre/.test(purchaseSrc), "enregistrerAchat دیگر عنوان خام کتاب نمی‌گیرد");

const promoSrc = lire("lib/promo-achat.ts");
check(/titreAffichage\(l\)/.test(promoSrc), "کارت تبلیغاتی خرید از عنوان نمایشی استفاده می‌کند");
check(!/titre:\s*l\.titre/.test(promoSrc), "کارت تبلیغاتی دیگر عنوان خام کتاب نمی‌گیرد");

// مشتق‌ها (سفارش، اعلان، فاکتور، درگاه) عنوان را از خط سفارش می‌گیرند — نباید
// دوباره به `livre.titre` برسند.
for (const rel of ["lib/orders.ts", "lib/notifications-achat.ts", "lib/facture-pdf.ts", "lib/payment.ts"]) {
  check(!/livre\.titre/.test(lire(rel)), `${rel} به عنوان خام کتاب نمی‌رسد`);
}
// درگاه توضیح را از خط سفارش می‌سازد (تا عنوان نمایشی خودکار بیاید).
check(
  /order\.lines\.map\(\(line\)\s*=>\s*line\.titre\)/.test(lire("lib/payment.ts")),
  "توضیح درگاه از عنوان خط سفارش (عناوین نمایشی) ساخته می‌شود",
);

/* ------------------------------------------------------------------------ */
console.log(`✔ tests-titres-achat: ${assertions} assertions passed`);
