// lib/email.ts — سرویس ایمیل سرور (SMTP) : کد تأیید + ارسال مدیریت
//
// الگوی طراحی دقیقاً lib/sms.ts است :
//  • «live» → ارسال واقعی از SMTP (نیازمند EMAIL_HOST/USER/PASS) ;
//  • «dev»  → هیچ ایمیلی ارسال نمی‌شود و کد/متن فقط در لاگ سرور ثبت
//    می‌گردد — توسعه و تست بدون صندوق ایمیل و بدون هزینه ;
//  • خالی → «live» به‌محض وجود شناسه‌ها، وگرنه «dev».
//
// ⚠️ گارد production : در NODE_ENV=production بدون تنظیم، ارسال «موفق‌نمایی»
// نمی‌شود (503 EMAIL_NON_CONFIGURE از lib/otp.ts) — هرگز موفقیت دروغین.
//
// تحویل‌پذیری (نرفتن به Spam) — سه لایه :
//  ۱) DNS دامنه باید SPF + DKIM + DMARC داشته باشد (راهنمای تنظیم در
//     .env.example — در پنل میزبانی/ایمیل پارس‌پک فعال می‌شود) ;
//  ۲) فرستندهٔ ثابتِ احرازشده روی همان SMTP (dr.aria@zibology.ir) —
//     «From» با دامنهٔ میل‌سرور یکی است (alignment برای DMARC) ;
//  ۳) هر ایمیل متنِ ساده + HTML هم‌ارز، Message-ID خودکار، و
//     X-Mailer/Reply-To درست دارد — الگوی مورد انتظار فیلترهای ضداسپم.
//
// ایمیل OTP : کد ۵ رقمی در انتهای نسخهٔ متنی می‌آید تا کلاینت‌های ایمیل
// همانند مرورگرها بتوانند آن را برای تکمیل خودکار تشخیص دهند.

import nodemailer, { type Transporter } from "nodemailer";
import crypto from "node:crypto";

/* --------------------------------- پیکربندی --------------------------------- */

export type ModeEmail = "dev" | "live";

type IdentifiantsEmail = {
  host: string;
  port: number;
  secure: boolean;
  user: string;
  pass: string;
  from: string;
};

/** پیش‌فرض فرستنده — همان صندوقی که روی پارس‌پک ساخته می‌شود. */
const EMETTEUR_DEFAUT = '"دکتر آریا مردخانی" <dr.aria@zibology.ir>';

function identifiantsEmail(): IdentifiantsEmail {
  const port = Number(process.env.EMAIL_PORT || 465);
  return {
    host: (process.env.EMAIL_HOST || "").trim(),
    port: Number.isFinite(port) && port > 0 ? Math.floor(port) : 465,
    // 465 = SMTPS مستقیم (پیش‌فرض) ; 587/25 = STARTTLS.
    secure: port === 465,
    user: (process.env.EMAIL_USER || "").trim(),
    pass: (process.env.EMAIL_PASS || "").trim(),
    from: (process.env.EMAIL_FROM || "").trim() || EMETTEUR_DEFAUT,
  };
}

/**
 * حالت کاری ایمیل :
 *  • EMAIL_MODE=live → ارسال واقعی (نیازمند شناسه‌ها) ;
 *  • EMAIL_MODE=dev  → فقط ثبت در لاگ سرور ;
 *  • خالی → «live» به‌محض وجود host/user/pass، وگرنه «dev».
 */
export function modeEmail(): ModeEmail {
  const explicite = (process.env.EMAIL_MODE || "").trim().toLowerCase();
  if (explicite === "live") return "live";
  if (explicite === "dev") return "dev";
  const { host, user, pass } = identifiantsEmail();
  return host && user && pass ? "live" : "dev";
}

/* --------------------------------- انتقال‌دهنده --------------------------------- */

let transportCache: Transporter | null = null;

function transport(): Transporter {
  if (transportCache) return transportCache;
  const { host, port, secure, user, pass } = identifiantsEmail();
  transportCache = nodemailer.createTransport({
    host,
    port,
    secure,
    auth: { user, pass },
    // کران‌دار بودن اتصال — همان فلسفهٔ TIMEOUT_MS پیامک.
    connectionTimeout: 10_000,
    greetingTimeout: 10_000,
    socketTimeout: 15_000,
    // شناسهٔ نشست پایدار برای میل‌سرور (تشخیص سریع‌تر فرستندهٔ سالم).
    name: "zibology.ir",
  });
  return transportCache;
}

/** بی‌اعتبار کردن انتقال‌دهندهٔ کش‌شده (تست‌ها / تغییر تنظیمات). */
export function reinitialiserTransport(): void {
  transportCache = null;
}

/* --------------------------------- ابزار مشترک --------------------------------- */

type ResultatEnvoi = { ok: true } | { ok: false; erreur: string };

/** قالب HTML مشترک — RTL، ساده، بدون تصویر خارجی (فیلترهای اسپم عالی). */
function corpsHtml(titre: string, lignes: string[], pied: string): string {
  const para = lignes
    .map((l) => `<p style="margin:0 0 14px;font-size:15px;line-height:1.9">${l}</p>`)
    .join("");
  return `<!DOCTYPE html>
<html lang="fa" dir="rtl"><body style="margin:0;padding:24px;background:#f7f5f2;font-family:Tahoma,Arial,sans-serif">
<div style="max-width:520px;margin:0 auto;background:#ffffff;border-radius:14px;padding:28px 26px;border:1px solid #e8e2da">
  <p style="margin:0 0 4px;font-weight:700;color:#8a5a2b">زیبولوژی</p>
  <h2 style="margin:0 0 18px;font-size:18px;color:#2d2a26">${titre}</h2>
  ${para}
  <hr style="border:none;border-top:1px solid #eee;margin:22px 0 14px">
  <p style="margin:0;font-size:12.5px;color:#8c867e">${pied}</p>
</div></body></html>`;
}

/** ارسال ایمیل خام — هر دو مسیر (OTP و مدیریت) از همین تابع رد می‌شوند. */
async function envoyer(o: {
  to: string;
  sujet: string;
  texte: string;
  html: string;
}): Promise<ResultatEnvoi> {
  if (modeEmail() === "dev") {
    // حالت توسعه : کد/متن فقط در لاگ سرور — نه ارسال، نه هزینه، نه جعل موفقیت.
    console.error(`[email-dev] به: ${o.to} | موضوع: ${o.sujet}\n${o.texte}`);
    return { ok: true };
  }
  const { from } = identifiantsEmail();
  try {
    const info = await transport().sendMail({
      from,
      to: o.to,
      subject: o.sujet,
      text: o.texte,
      html: o.html,
      headers: {
        "X-Mailer": "Zibology-Web",
        "Auto-Submitted": "auto-generated",
      },
    });
    if (info.rejected && info.rejected.length > 0) {
      return { ok: false, erreur: "نشانی گیرنده از سوی میل‌سرور پذیرفته نشد." };
    }
    return { ok: true };
  } catch (e) {
    const message = e instanceof Error ? e.message : String(e);
    console.error("[email] خطای ارسال :", message);
    // پیام کاربر عمومی می‌ماند؛ جزئیات فقط در لاگ سرور.
    return { ok: false, erreur: "ارسال ایمیل ممکن نشد؛ چند لحظه بعد دوباره تلاش کنید." };
  }
}

/* --------------------------------- کد تأیید (OTP) --------------------------------- */

/**
 * ارسال کد یک‌بارمصرف به یک نشانی ایمیل.
 * کد در انتهای نسخهٔ متنی می‌آید (تشخیص/تکمیل خودکار سمت کلاینت‌های ایمیل).
 */
export async function envoyerOtpEmail(
  email: string,
  code: string,
  libelle: string,
): Promise<ResultatEnvoi> {
  const texte =
    `زیبولوژی\n\n${libelle} شما :\n\n${code}\n\n` +
    `این کد ۱۰ دقیقه اعتبار دارد و یک‌بارمصرف است.\n` +
    `اگر شما این درخواست را نداده‌اید، این ایمیل را نادیده بگیرید.\n\nzibology.ir`;
  const html = corpsHtml(
    `${libelle} شما`,
    [
      `کد تأیید شما :`,
      `<div style="direction:ltr;text-align:center;font-size:26px;letter-spacing:8px;font-weight:700;color:#2d2a26;background:#f7f5f2;border-radius:10px;padding:14px 0;margin:18px 0">${code}</div>`,
      `این کد <strong>۱۰ دقیقه</strong> اعتبار دارد و یک‌بارمصرف است.`,
      `اگر شما این درخواست را نداده‌اید، این ایمیل را نادیده بگیرید.`,
    ],
    "این پیام به‌صورت خودکار ارسال شده است — به آن پاسخ ندهید. zibology.ir",
  );
  return envoyer({ to: email, sujet: `${libelle} — زیبولوژی`, texte, html });
}

/* --------------------------------- ارسال مدیریت --------------------------------- */

/** ایمیل آزاد از پنل مدیریت — محدودیت طول، محتوا فقط متن ساده + قالب HTML. */
export async function envoyerEmailLibre(
  destinataire: string,
  sujet: string,
  texte: string,
): Promise<ResultatEnvoi> {
  const sujetPropre = sujet.trim().slice(0, 150);
  const textePropre = texte.trim().slice(0, 20_000);
  if (!sujetPropre || !textePropre) return { ok: false, erreur: "موضوع و متن ایمیل نمی‌تواند خالی باشد." };
  const html = corpsHtml(
    sujetPropre,
    textePropre.split(/\n{2,}/).map((p) => p.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/\n/g, "<br>")),
    "این پیام از سوی تیم زیبولوژی ارسال شده است. zibology.ir",
  );
  return envoyer({ to: destinataire, sujet: sujetPropre, texte: textePropre, html });
}

/** شناسهٔ ایمیلِ ثبت‌شده در تاریخچه (کریپتویی، مثل بقیهٔ id های پروژه). */
export function nouvelIdEmail(): string {
  return "eml_" + crypto.randomBytes(9).toString("hex");
}

/* --------------------------------- تاریخچهٔ ارسال (پنل مدیریت) --------------------------------- */

import { query } from "./db";

export type EmailEnvoye = {
  id: string;
  destinataire: string;
  sujet: string;
  instant: number;
  /** "envoye" | "echec" — وضعیت نهایی ارسال. */
  statut: string;
  /** پیام خطا در صورت شکست (فقط لاگ/پنل، بدون متن کامل). */
  erreur?: string;
};

/** ثبت یک ارسال در تاریخچه — بعد از نتیجهٔ envoyerEmailLibre صدا زده می‌شود. */
export async function enregistrerEmailEnvoye(e: Omit<EmailEnvoye, "id"> & { id?: string }): Promise<void> {
  const entree: EmailEnvoye = { ...e, id: e.id || nouvelIdEmail() };
  await query(
    "INSERT INTO emails_envoyes (id, instant, destinataire, sujet, doc) VALUES ($1, $2, $3, $4, $5) " +
      "ON CONFLICT (id) DO NOTHING",
    [entree.id, entree.instant, entree.destinataire, entree.sujet, entree],
  );
}

/** آخرین ارسال‌ها — برای پنل مدیریت. */
export async function lireEmailsEnvoyes(limite = 50): Promise<EmailEnvoye[]> {
  const lignes = await query<{ doc: EmailEnvoye }>(
    "SELECT doc FROM emails_envoyes ORDER BY instant DESC LIMIT $1",
    [Math.min(Math.max(1, Math.floor(limite)), 200)],
  );
  return lignes
    .map((l) => l.doc)
    .filter((e) => e && typeof e === "object" && typeof e.destinataire === "string");
}
