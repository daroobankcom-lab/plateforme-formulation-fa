// lib/notifications-achat.ts — اطلاع‌رسانی‌های پس از خرید موفق.
//
// سه خروجی (خواست مدیر — هر کدام کانال خودش) :
//  ۱) مشتریِ ایمیلی → «فاکتور کامل» با جزئیات اقلام + لینک دقیق دسترسی به
//     محصولات خریداری‌شده (محیط کاربری) — از میل‌سرور خودِ ما (کانال فاکتور،
//     جدا از رلۀ OTP).
//  ۲) مشتریِ پیامکی (حساب با موبایل — ایمیل داخلی @otp.local) → پیامک تأیید:
//     «خرید شما انجام شد؛ برای دسترسی به محصولات به محیط کاربری خود
//     مراجعه کنید» + شمارهٔ سفارش.
//  ۳) مدیر → گزارش فروش (همیشه، برای هر دو حالت) به صندوق ایمیل خود سرور.
//
// اصل طلایی : این ماژول هرگز استثنا نمی‌اندازد — شکست ایمیل/پیامک هرگز
// جریان خرید را نمی‌شکند؛ فقط در لاگ سرور ثبت می‌شود.

import { ordersDe, type Order, type OrderLine } from "./orders";
import { envoyerEmailFacturation, emailRapportVentes, corpsHtml } from "./email";
import { genererFacturePdf } from "./facture-pdf";
import { choisirPromo, ajouterImagesPdf, lignesPromoTexte, blocPromoEmail, blocPromoPdf } from "./promo-achat";
import { envoyerSmsTexte } from "./sms";
import { num } from "./store";

const SITE = process.env.NEXT_PUBLIC_SITE_URL ?? "https://zibology.ir";
const SUFFIXE_TELEPHONE = "@otp.local";
/** مسیر محیط کاربری (دسترسی به محصولات خریداری‌شده). */
const LIEN_ESPACE = `${SITE}/account`;

/* ------------------------------ ابزارهای عرض ------------------------------ */

function toman(n: number): string {
  return `${num(n)} تومان`;
}

function quandFa(iso?: string): string {
  if (!iso) return "—";
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return iso;
  return new Intl.DateTimeFormat("fa-IR", { dateStyle: "medium", timeStyle: "short" }).format(d);
}

function typeProduitFa(t: string): string {
  if (t === "book") return "کتاب";
  if (t === "course") return "دورهٔ ویدیویی";
  if (t === "formation") return "دورهٔ آنلاین";
  return t;
}

/** «• عنوان — زیرعنوان × ۲ = ۴۹۰٬۰۰۰ تومان» */
function ligneTexte(l: OrderLine): string {
  const titre = l.sousTitre ? `${l.titre} — ${l.sousTitre}` : l.titre;
  return `• ${titre} (${typeProduitFa(l.type)}) × ${num(l.quantity)} = ${toman(l.prix * l.quantity)}`;
}

/** نسخهٔ HTML امن همان خط (متن‌ها escape می‌شوند). */
function ligneHtml(l: OrderLine): string {
  return ligneTexte(l)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

/* --------------------------- تشخیص نوع مشتری --------------------------- */

/** آیا سفارش متعلق به کاربرِ پیامکی است (ایمیل داخلی @otp.local)؟ */
export function estCompteTelephone(email: string): boolean {
  return email.trim().toLowerCase().endsWith(SUFFIXE_TELEPHONE);
}

/** شمارهٔ موبایل از ایمیل داخلی (۰۹…@otp.local → ۰۹…). */
export function telephoneDepuisEmail(email: string): string {
  return email.trim().toLowerCase().slice(0, -SUFFIXE_TELEPHONE.length);
}

/* ------------------------------ اطلاع‌رسانی ------------------------------ */

/**
 * پس از «پرداخت موفق» صدا زده می‌شود (هم در بازگشت دروازهٔ پرداخت و هم در
 * حالت دمو). هرگز خطا نمی‌دهد؛ نتیجهٔ هر کانال فقط در لاگ سرور می‌آید.
 */
export async function notifierAchatReussi(order: Order): Promise<void> {
  try {
    const taches: Promise<void>[] = [];
    const parTelephone = estCompteTelephone(order.email);

    /* ── ۱+۲) اطلاع مشتری : ایمیل فاکتور یا پیامک تأیید ── */
    if (parTelephone) {
      const mobile = telephoneDepuisEmail(order.email);
      const texte =
        `زیبولوژی\n` +
        `خرید شما با موفقیت انجام شد.\n` +
        `برای دسترسی به محصولات خریداری‌شده، به حساب کاربری خود در zibology.ir مراجعه کنید.\n` +
        `شمارهٔ سفارش: ${order.ref}`;
      taches.push(
        envoyerSmsTexte(mobile, texte).then((r) => {
          if (!r.ok) console.error(`[notif-achat] پیامک تأیید خرید ${order.ref} به ${mobile} ارسال نشد : ${r.erreur}`);
        }),
      );
    } else {
      const sujet = `🧾 فاکتور خرید شما — ${order.ref}`;
      const texte =
        `سفارش ${order.ref} — ${quandFa(order.paidAt || order.createdAt)}\n\n` +
        `${order.lines.map(ligneTexte).join("\n")}\n\n` +
        `جمع کل: ${toman(order.total)}\n\n` +
        `دسترسی به محصولات خریداری‌شده:\n${LIEN_ESPACE}\n\n` +
        `فاکتور کامل این خرید به‌صورت PDF پیوست همین ایمیل است.\n` +
        `از اعتماد شما به زیبولوژی سپاسگزاریم.`;
      const html = corpsHtml(
        "فاکتور خرید شما",
        [
          `شمارهٔ سفارش: <strong>${order.ref}</strong> — ${quandFa(order.paidAt || order.createdAt)}`,
          ...order.lines.map((l) => ligneHtml(l)),
          `<strong>جمع کل: ${toman(order.total)}</strong>`,
          `دسترسی به محصولات خریداری‌شده: <a href="${LIEN_ESPACE}">${LIEN_ESPACE}</a>`,
          `🧾 <strong>فاکتور کامل خرید (PDF)</strong> — پیوست همین ایمیل است.`,
        ],
        "این فاکتور برای سفارش شما در زیبولوژی صادر شده است. zibology.ir",
      );
      // پیشنهادهای تبلیغاتی این خرید — ۳ دورهٔ تصادفی + ۲ کتاب تصادفی،
      // بدون آنچه مشتری همین الان یا قبلاً خریده است. شکست فقط لاگ می‌شود.
      const { texte: textePromo, htmlBrut: htmlPromo, htmlPdf: promoPdf } = await preparerPromo(order);

      // PDF فاکتور — اگر تولیدش شکست، ایمیل بدون پیوست می‌رود (خرید سالم می‌ماند).
      const pj = await genererFacturePdfSsure(order, promoPdf);
      taches.push(
        envoyerEmailFacturation({
          to: order.email,
          sujet,
          texte: texte + textePromo,
          html: html + htmlPromo,
          pjPdf: pj ? { nom: `zibology-facture-${order.ref}.pdf`, contenu: pj } : undefined,
        }).then((r) => {
          if (!r.ok) console.error(`[notif-achat] ایمیل فاکتور ${order.ref} به ${order.email} ارسال نشد : ${r.erreur}`);
        }),
      );
    }

    /* ── ۳) گزارش مدیر — همیشه، از میل‌سرور خودمان ── */
    const identite = parTelephone
      ? `مشتری (ورود با موبایل): ${telephoneDepuisEmail(order.email)}`
      : `مشتری: ${order.email}`;
    const sujetAdmin = `🛒 فروش جدید — ${order.ref} (${toman(order.total)})`;
    const texteAdmin =
      `${identite}\n` +
      `پرداخت: ${quandFa(order.paidAt || order.createdAt)}${order.paymentProvider ? ` — درگاه ${order.paymentProvider}` : ""}\n\n` +
      `${order.lines.map(ligneTexte).join("\n")}\n\n` +
      `جمع کل: ${toman(order.total)}\n` +
      `مشاهدهٔ سفارش: ${SITE}/admin/orders`;
    const htmlAdmin = corpsHtml(
      `فروش جدید — ${order.ref}`,
      [
        `${identite.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")}`,
        `پرداخت: ${quandFa(order.paidAt || order.createdAt)}${order.paymentProvider ? ` — درگاه ${order.paymentProvider}` : ""}`,
        ...order.lines.map(ligneHtml),
        `<strong>جمع کل: ${toman(order.total)}</strong>`,
      ],
      "گزارش خودکار فروش — زیبولوژی",
    );
    taches.push(
      envoyerEmailFacturation({ to: emailRapportVentes(), sujet: sujetAdmin, texte: texteAdmin, html: htmlAdmin }).then(
        (r) => {
          if (!r.ok) console.error(`[notif-achat] گزارش فروش ${order.ref} به مدیر ارسال نشد : ${r.erreur}`);
        },
      ),
    );

    await Promise.all(taches);
  } catch (e) {
    // تور ایمنی نهایی — هرگز نباید رخ دهد، ولی اگر رخ داد خرید سالم می‌ماند.
    console.error("[notif-achat] خطای غیرمنتظرهٔ اطلاع‌رسانی خرید :", e instanceof Error ? e.message : e);
  }
}

/** تولید PDF فاکتور بدون ریسک — خطا فقط لاگ می‌شود (ایمیل بدون پیوست می‌رود). */
async function genererFacturePdfSsure(order: Order, promoPdf?: string): Promise<Buffer | null> {
  try {
    const pdf = await genererFacturePdf(order, promoPdf);
    console.info(`[notif-achat] PDF فاکتور ${order.ref} ساخته شد (${pdf.length} بایت)`);
    return pdf;
  } catch (e) {
    console.error(
      `[notif-achat] تولید PDF فاکتور ${order.ref} شکست خورد (ایمیل بدون پیوست می‌رود) :`,
      e instanceof Error ? e.message : e,
    );
    return null;
  }
}

/* ------------------------- پیشنهادهای تبلیغاتی ------------------------- */

/** آماده‌سازی بخش «گام بعدی شما» — هرگز استثنا نمی‌اندازد. */
async function preparerPromo(order: Order): Promise<{ texte: string; htmlBrut: string; htmlPdf: string }> {
  try {
    const exclus = new Set(order.lines.map((l) => l.slug));
    // خریدهای قبلی همان مشتری — تا محصولِ داشته‌اش تبلیغ نشود.
    try {
      const anciens = await ordersDe(order.email);
      for (const o of anciens) for (const l of o.lines) exclus.add(l.slug);
    } catch {
      /* بدون حافظهٔ خرید — فقط همین سفارش حذف می‌شود */
    }
    const promo = ajouterImagesPdf(choisirPromo(exclus));
    return { texte: lignesPromoTexte(promo), htmlBrut: blocPromoEmail(promo), htmlPdf: blocPromoPdf(promo) };
  } catch (e) {
    console.error(
      "[notif-achat] ساخت پیشنهادهای تبلیغاتی شکست خورد (ایمیل بدون آن می‌رود) :",
      e instanceof Error ? e.message : e,
    );
    return { texte: "", htmlBrut: "", htmlPdf: "" };
  }
}
