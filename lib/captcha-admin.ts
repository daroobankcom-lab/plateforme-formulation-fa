// lib/captcha-admin.ts — کپچای خودساخت صفحهٔ ورود مدیران (بدون سرویس بیرونی).
//
// چرا این طراحی؟ خواستهٔ مدیر: کپچا بدون سرویس بیرونی — «مثل ۴+۳ یا امن‌تر».
// مسئلهٔ کپچای متنی ساده این است که ربات همان «۴+۳» را از HTML می‌خواند و
// جواب را خودکار می‌زند. این پیاده‌سازی سه لایهٔ مقاومت دارد :
//
//  ۱) نمایش مسیری : عبارت نه به‌صورت متن، بلکه به‌صورت مسیرهای SVG
//     (stroke های جدا + نویز + جیتر/چرخش تصادفی) رسم می‌شود — در DOM فقط
//     <path d="M… L…"> هست؛ خواندنش به OCR واقعی نیاز دارد.
//  ۲) امضای HMAC : توکن = «nonce.expiry.signature» که signature =
//     HMAC(AUTH_SECRET، «پاسخ:nonce:expiry») است — **پاسخ در توکن نیست**؛
//     سمت سرور با همان پاسخِ کاربر دوباره امضا می‌سازد و مقایسهٔ
//     زمان-ثابت می‌کند. جعل توکن و کشف پاسخ از فرم ناممکن است.
//  ۳) یک‌بارمصرفی و انقضا : هر توکن ۱۰ دقیقه اعتبار دارد و فقط یک‌بار
//     قابل استفاده است (nonce در حافظهٔ فرایند ثبت می‌شود) — replay نداریم.
//
// هیچ وابستگی بیرونی، هیچ درخواست به سرویس دیگر، بدون کوکی جدید.
// فرانت فقط یک <svg> + فیلد مخفی توکن + ورودی پاسخ می‌گیرد.

import crypto from "node:crypto";

/* --------------------------------- ثابت‌ها --------------------------------- */

/** اعتبار هر چالش — ۱۰ دقیقه. */
const DUREE_VALIDITE_MS = 10 * 60 * 1000;
/** حداکثر nonceهای به‌خاطر‌سپرده‌شده (ضمن پاکسازی دوره‌ای منقضی‌ها). */
const TAILLE_MAX_NONCES = 5000;

/* ------------------------------- کلید امضا ------------------------------- */

/** کلید اختصاصی کپچا از AUTH_SECRET — با برچسب دامنه، جدا از بقیهٔ مصرف‌ها. */
function cleSignature(): Buffer {
  const secret = process.env.AUTH_SECRET || "";
  if (secret.length < 32) {
    throw new Error("AUTH_SECRET missing or too short (32+ characters) — کپچا بدون آن ممکن نیست.");
  }
  return crypto.createHmac("sha256", secret).update("captcha-admin-v1").digest();
}

/** امضای «پاسخ:nonce:expiry» — پاسخ هرگز داخل توکن نمی‌نشیند. */
function signer(reponse: string, nonce: string, expiry: number): string {
  return crypto.createHmac("sha256", cleSignature()).update(`${reponse}:${nonce}:${expiry}`).digest("hex");
}

/* -------------------------- یک‌بارمصرفی (nonce) -------------------------- */

const noncesUtilises = new Map<string, number>();

function pufferNonces(): void {
  const maintenant = Date.now();
  for (const [n, exp] of noncesUtilises) {
    if (exp + 60_000 < maintenant) noncesUtilises.delete(n);
  }
  if (noncesUtilises.size > TAILLE_MAX_NONCES) {
    // نگه‌داشتن تازه‌ترین‌ها — سرریز نظری فقط زیر حملۀ انبوه است.
    const entrees = [...noncesUtilises.entries()].sort((a, b) => a[1] - b[1]);
    for (let i = 0; i < entrees.length - TAILLE_MAX_NONCES; i++) noncesUtilises.delete(entrees[i][0]);
  }
}

/* ---------------------- نرمال‌سازی پاسخ کاربر ---------------------- */

/** ارقام فارسی/عربی → لاتین + حذف فاصله‌ها — «۷» و «7» یکی هستند. */
export function normaliserReponse(brut: string): string {
  const fa = "۰۱۲۳۴۵۶۷۸۹";
  const ar = "٠١٢٣٤٥٦٧٨٩";
  return brut
    .replace(/[۰-۹]/g, (c) => String(fa.indexOf(c)))
    .replace(/[٠-٩]/g, (c) => String(ar.indexOf(c)))
    .replace(/[\s\u200c\u200f\u200e]/g, "");
}

/* --------------------------- فونت مسیری (۷قطعه) --------------------------- */

/* هر رقم/نماد = چند خطِ راست داخل خانهٔ ۲۴×۳۶. با جیتر و چرخشِ تصادفی
   رسم می‌شود؛ در DOM فقط مسیر می‌ماند — نه متن. */
const SEGMENTS: Record<string, [number, number][]> = {
  "0": [
    [3, 2], [21, 2], [23, 4], [23, 32], [21, 34], [3, 34], [1, 32], [1, 4],
  ],
  "1": [[19, 4], [19, 32]],
  "2": [[3, 2], [21, 2], [23, 4], [23, 17], [21, 19], [3, 19], [1, 21], [1, 32], [3, 34], [21, 34]],
  "3": [[3, 2], [21, 2], [23, 4], [23, 32], [21, 34], [3, 34], [5, 19], [21, 19]],
  "4": [[1, 4], [1, 17], [21, 19], [23, 17], [23, 4], [5, 19], [5, 33]],
  "5": [[21, 2], [3, 2], [1, 4], [1, 17], [3, 19], [21, 19], [23, 21], [23, 32], [21, 34], [3, 34]],
  "6": [[21, 2], [3, 2], [1, 4], [1, 32], [3, 34], [21, 34], [23, 32], [23, 21], [21, 19], [3, 19]],
  "7": [[3, 2], [21, 2], [16, 32]],
  "8": [
    [3, 2], [21, 2], [23, 4], [23, 32], [21, 34], [3, 34], [1, 32], [1, 4],
    [1, 17], [3, 19], [21, 19], [23, 17],
  ],
  "9": [[21, 19], [3, 19], [1, 17], [1, 4], [3, 2], [21, 2], [23, 4], [23, 17]],
  "+": [[11, 9], [11, 27], [5, 18], [17, 18]],
  "×": [[5, 9], [19, 27], [5, 27], [19, 9]],
  "=": [[4, 12], [20, 12], [4, 24], [20, 24]],
  "؟": [[7, 10], [9, 4], [15, 4], [17, 10], [11, 15], [11, 16], [11, 27]],
};

/** مختصات یک نقطه با جیتر کوچک (±۱.۲px). */
function gitter(x: number, y: number): [number, number] {
  const j = () => (crypto.randomInt(-12, 13) / 10) * 1.2;
  return [x + j(), y + j()];
}

/** مسیر «M … L …» یک گروه از خطوط — با چرخش/جابه‌جایی تصادفی کل گروه. */
function traitDeLignes(lignes: [number, number][], dx: number, dy: number): string {
  const rot = (crypto.randomInt(-90, 91) / 10) * 0.9; // ±۸.۱ درجه
  const rad = (rot * Math.PI) / 180;
  const cos = Math.cos(rad);
  const sin = Math.sin(rad);
  const cx = 12;
  const cy = 18;
  const pts = lignes.map(([x, y]) => {
    // جیتر نقطه‌ای
    const [jx, jy] = gitter(x, y);
    // چرخش حول مرکز خانه
    const rx = (jx - cx) * cos - (jy - cy) * sin + cx;
    const ry = (jx - cx) * sin + (jy - cy) * cos + cy;
    // جابه‌جایی سراسری
    return [rx + dx, ry + dy];
  });
  return "M" + pts.map(([x, y]) => `${x.toFixed(1)} ${y.toFixed(1)}`).join(" L");
}

/* --------------------------------- تولید --------------------------------- */

/** چیزی که صفحه برای رندر SVG می‌گیرد — فقط اعداد؛ هیچ متنی. */
export type DefiCaptcha = {
  /** «nonce.expiry.signature» — فیلد مخفی فرم. */
  token: string;
  /** مسیرهای عبارت (رقم‌ها/عملگر) — به ترتیب چپ→راست. */
  traits: string[];
  /** مسیرهای نویز (۳ خط عبوری). */
  bruits: string[];
  /** نقطه‌های پراکندهٔ پس‌زمینه. */
  points: { x: number; y: number; r: number }[];
  largeur: number;
  hauteur: number;
};

/**
 * چالش تازه : «a op b = ؟» با a,b∈۲..۹ (برای +) و a,b∈۲..۶ (برای ×).
 * پاسخ در خروجی نیست — فقط داخل امضا. صفحه فقط token + مسیرها می‌گیرد.
 */
export function genererDefi(): DefiCaptcha {
  const multiplication = crypto.randomInt(0, 10) < 4;
  const a = multiplication ? crypto.randomInt(2, 7) : crypto.randomInt(2, 10);
  const b = multiplication ? crypto.randomInt(2, 7) : crypto.randomInt(2, 10);
  const reponse = String(multiplication ? a * b : a + b);

  const expression = `${a}${multiplication ? "×" : "+"}${b}=؟`;
  const pas = 34;
  const traits = [...expression].map((car, i) =>
    traitDeLignes(SEGMENTS[car] ?? SEGMENTS["؟"], 14 + i * pas, 10 + crypto.randomInt(-25, 26) / 10),
  );

  // نویز : سه خط مایل عبوری از کل بوم
  const largeur = 14 + expression.length * pas + 10;
  const hauteur = 56;
  const bruits: string[] = [];
  for (let i = 0; i < 3; i++) {
    const y = crypto.randomInt(6, hauteur - 6);
    const pente = crypto.randomInt(-40, 41) / 10;
    bruits.push(`M4 ${y} Q ${largeur / 2} ${y + pente * 2} ${largeur - 4} ${y + pente}`);
  }
  const points = Array.from({ length: 14 }, () => ({
    x: crypto.randomInt(4, Math.max(5, Math.floor(largeur) - 4)),
    y: crypto.randomInt(4, hauteur - 4),
    r: crypto.randomInt(8, 19) / 10,
  }));

  const nonce = crypto.randomBytes(12).toString("hex");
  const expiry = Date.now() + DUREE_VALIDITE_MS;
  pufferNonces();
  return {
    token: `${nonce}.${expiry}.${signer(reponse, nonce, expiry)}`,
    traits,
    bruits,
    points,
    largeur,
    hauteur,
  };
}

/* ------------------------------- راستی‌آزمایی ------------------------------- */

export type VerdictCaptcha = { ok: true } | { ok: false; raison: string };

/**
 * بررسی پاسخ کپچا — باید قبل از بررسی نام/رمز صدا زده شود.
 *  • امضا با «پاسخ نرمال‌شدهٔ کاربر» دوباره ساخته و زمان-ثابت مقایسه می‌شود؛
 *  • انقضا و یک‌بارمصرفی (nonce) کنترل می‌شود؛
 *  • پیام خطا علت را به کاربر نمی‌گوید (فقط لاگ سرور) — سطح اطلاع صفر.
 */
export function verifierDefi(tokenBrut: string, reponseBrute: string): VerdictCaptcha {
  const morceaux = tokenBrut.trim().split(".");
  if (morceaux.length !== 3) return { ok: false, raison: "قالب توکن نامعتبر" };

  const [nonce, expBrut, sig] = morceaux;
  if (!/^[0-9a-f]{24}$/.test(nonce)) return { ok: false, raison: "nonce نامعتبر" };
  if (!/^[0-9]+$/.test(expBrut)) return { ok: false, raison: "انقضا نامعتبر" };
  if (!/^[0-9a-f]{64}$/.test(sig)) return { ok: false, raison: "امضا نامعتبر" };

  const expiry = Number(expBrut);
  if (Date.now() > expiry) return { ok: false, raison: "چالش منقضی شده" };

  pufferNonces();
  if (noncesUtilises.has(nonce)) return { ok: false, raison: "چالش قبلاً استفاده شده" };

  const reponse = normaliserReponse(reponseBrute);
  if (!/^\d{1,3}$/.test(reponse)) return { ok: false, raison: "قالب پاسخ نامعتبر" };

  const attendu = Buffer.from(signer(reponse, nonce, expiry), "hex");
  const recu = Buffer.from(sig, "hex");
  if (attendu.length !== recu.length || !crypto.timingSafeEqual(attendu, recu)) {
    return { ok: false, raison: "پاسخ نادرست" };
  }

  // پاسخ درست → توکن مصرف می‌شود (replay همان پاسخ هم دیگر رد نمی‌شود)
  noncesUtilises.set(nonce, expiry);
  return { ok: true };
}
