// lib/boite-reception.ts — صندوق دریافت ایمیل برای پنل مدیریت (IMAP فقط-خواندنی).
//
// هدف : خواندن ایمیل‌های رساده برای حسابِ ایمیلِ سایت (EMAIL_USER — همان
// dr.aria@zibology.ir) مستقیم از میل‌سرور خودمان، بدون نیاز به هیچ کلاینت
// ایمیل جداگانه. مدیر در پنل ← «دریافت ایمیل» صندوق را می‌بیند.
//
// اصول :
//  • فقط-خواندنی — صندوق با readOnly باز می‌شود؛ هیچ پرچمی (\Seen و…)
//    تغییر نمی‌کند و پیامی حذف یا جابه‌جا نمی‌شود. خواندن = صفر اثر جانبی.
//  • اتصال کوتاه به‌ازای هر رفرش صفحه — بدون اتصال دائم؛ زمان‌بندهای
//    کوتاه تا پنل مدیریت هرگز روی سرور زنگ‌خورده معلق نماند.
//  • شناسه‌ها همان EMAIL_HOST/EMAIL_USER/EMAIL_PASS ارسال سایت‌اند (SMTP و
//    IMAP یک حساب‌اند) — رمز هرگز از سرور خارج نمی‌شود و به کلاینت نمی‌رسد.
//  • دیکد MIME (موضوع/متن فارسی، quoted-printable/base64) با mailparser —
//    استاندارد صنعتی. خروجی همیشه متن ساده است (HTML تگ‌زدایی می‌شود و
//    تصاویر/اسکریپت‌های خارجی هرگز اجرا نمی‌شوند).

import { ImapFlow } from "imapflow";
import { simpleParser } from "mailparser";
import type { AddressObject, ParsedMail } from "mailparser";

/* --------------------------------- انواع داده --------------------------------- */

export type ApercuCouriel = {
  /** شناسهٔ پایدار پیام در صندوق (برای لینک «مشاهدهٔ کامل»). */
  uid: number;
  sujet: string;
  /** «نام <آدرس>» — دیکدشده از MIME. */
  expediteur: string;
  date: Date | null;
  /** حجم بایت خام. */
  taille: number;
  /** آیا هنوز \Seen ندارد (در کلاینت‌های دیگر خوانده‌نشده). */
  nonLu: boolean;
  /** ~۱۸۰ نویسهٔ اول متن — بدون HTML. */
  extrait: string;
};

export type CourielComplet = ApercuCouriel & {
  destinataires: string;
  texte: string;
  /** کدهای عددی ۵-۸ رقمیِ یافت‌شده در متن (کد تأیید/OTP) — میان‌بُر مدیر. */
  codes: string[];
};

/* --------------------------------- شناسه‌ها --------------------------------- */

/* هویت IMAP مستقل از رلهٔ ارسال :
   وقتی ارسال سایت به رلهٔ SMTP بیرونی (مثل SendPulse) سوئیچ می‌شود،
   EMAIL_HOST/EMAIL_USER/EMAIL_PASS به رله اشاره می‌کنند — صندوق باید
   همچنان به میل‌سرور خودمان وصل بماند. پس اول متغیرهای اختصاصی IMAP
   را می‌خوانیم و اگر تعریف نشده باشند (راه‌اندازی تک‌سروریِ فعلی)
   به همان متغیرهای EMAIL_* برمی‌گردیم — سازگار با امروز، آمادهٔ رله. */
/** فقط نام متغیرها در پیام خطا — مقدار رمز هرگز ثبت/برگردانده نمی‌شود. */
function identifiants(): { host: string; port: number; user: string; pass: string } | null {
  const host = (process.env.EMAIL_IMAP_HOST || process.env.EMAIL_HOST || "").trim();
  const user = (process.env.EMAIL_IMAP_USER || process.env.EMAIL_USER || "").trim();
  const pass = (process.env.EMAIL_IMAP_PASS || process.env.EMAIL_PASS || "").trim();
  if (!host || !user || !pass) return null;
  return { host, user, pass, port: Number(process.env.EMAIL_IMAP_PORT) || 993 };
}

/** آیا صندوق پیکربندی شده؟ (برای پیام راهنمای پنل وقتی .env ناقص است) */
export function boiteConfiguree(): boolean {
  return identifiants() !== null;
}

/* --------------------------------- اتصال --------------------------------- */

async function avecBoite<T>(lecture: (client: ImapFlow) => Promise<T>): Promise<T> {
  const id = identifiants();
  if (!id) {
    throw new Error("ایمیل پیکربندی نشده است — EMAIL_HOST / EMAIL_USER / EMAIL_PASS در .env لازم است.");
  }
  const client = new ImapFlow({
    host: id.host,
    port: id.port,
    secure: true,
    auth: { user: id.user, pass: id.pass },
    logger: false,
    greetingTimeout: 10_000,
    socketTimeout: 15_000,
  });
  try {
    await client.connect();
    // فقط-خواندنی : هیچ پرچم/پیامی در صندوق تغییر نمی‌کند.
    const lock = await client.getMailboxLock("INBOX", { readOnly: true });
    try {
      return await lecture(client);
    } finally {
      lock.release();
    }
  } catch (e) {
    const detail = e instanceof Error ? e.message : String(e);
    throw new Error(`اتصال به ${id.host}:${id.port} ممکن نشد — ${detail}`);
  } finally {
    try {
      if (client.usable) await client.logout();
      else client.close();
    } catch {
      /* بستن اتصال بهترین‌حال ممکن است — خطایش بی‌اثر است */
    }
  }
}

/* ------------------------------ ابزارهای مشترک ------------------------------ */

/** پاسخ خام fetchOne — ساختار بر اساس مستندات imapflow. */
type BrutMessage = {
  uid?: number;
  size?: number;
  flags?: Set<string>;
  source?: Buffer | Uint8Array;
  internalDate?: Date;
  envelope?: {
    subject?: string;
    date?: Date;
    from?: { name?: string; address?: string }[];
  };
} | false | null | undefined;

/** «نام <آدرس>» از فهرست نشانی‌های imapflow. */
function adresseLisible(a?: { name?: string; address?: string }[]): string {
  const p = a?.[0];
  if (!p) return "";
  return p.name ? `${p.name} <${p.address}>` : p.address || "";
}

/** نشانی‌های mailparser (To/Cc) به یک رشتهٔ خوانا. */
function listeAdresses(a: AddressObject | AddressObject[] | undefined): string {
  if (!a) return "";
  const arr = Array.isArray(a) ? a : [a];
  return arr
    .flatMap((x) => x.value ?? [])
    .map((v) => v.address)
    .filter((x): x is string => Boolean(x))
    .join("، ");
}

/** متن ساده از پیام پارس‌شده — اول text، وگرنه HTML تگ‌زدایی‌شده. */
function texteSimple(parsed: ParsedMail): string {
  if (typeof parsed.text === "string" && parsed.text.trim()) return parsed.text;
  const html = typeof parsed.html === "string" ? parsed.html : "";
  if (!html) return "";
  return html
    .replace(/<style[\s\S]*?<\/style>/gi, " ")
    .replace(/<script[\s\S]*?<\/script>/gi, " ")
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;/g, " ")
    .replace(/\s{2,}/g, " ")
    .trim();
}

/** کدهای عددی ۵-۸ رقمیِ متمایز (کد تأیید/OTP) — حداکثر ۶ مورد یکتا. */
function extraireCodes(t: string): string[] {
  const vus = t.match(/(?<!\d)\d{5,8}(?!\d)/g) ?? [];
  return [...new Set(vus)].slice(0, 6);
}

/** در فهرست، پیام‌های بزرگ‌تر از این پارس نمی‌شوند (فقط سرنخ سبک). */
const TAILLE_MAX_LISTE = 1024 * 1024;

/* --------------------------------- عملیات --------------------------------- */

/**
 * فهرست پیام‌های صندوق (جدید → قدیم) با صفحه‌بندی.
 * شماره‌های توالی (sequence) از انتهای صندوق شمرده می‌شوند؛ UID پایدار
 * برای لینک «مشاهدهٔ کامل» برمی‌گردد.
 */
export async function listerBoite(page = 1, limite = 20): Promise<{ messages: ApercuCouriel[]; total: number }> {
  return avecBoite(async (client) => {
    const boite = client.mailbox;
    const total = boite ? (boite.exists ?? 0) : 0;
    if (total === 0) return { messages: [], total: 0 };
    const fin = total - (page - 1) * limite;
    if (fin < 1) return { messages: [], total };
    const debut = Math.max(1, fin - limite + 1);

    const messages: ApercuCouriel[] = [];
    for (let seq = fin; seq >= debut; seq--) {
      const brut = (await client.fetchOne(String(seq), {
        uid: true,
        envelope: true,
        size: true,
        flags: true,
        source: true,
      })) as unknown as BrutMessage;
      if (!brut || !brut.uid) continue;

      let sujet = typeof brut.envelope?.subject === "string" ? brut.envelope.subject : "";
      let expediteur = adresseLisible(brut.envelope?.from);
      let extrait = "";
      let date: Date | null = brut.envelope?.date ?? null;

      // پارس کامل فقط برای پیام‌های معمولی (≤۱MB) — موضوع/متن فارسی درست دیکد شود.
      if (brut.source && (brut.size ?? 0) <= TAILLE_MAX_LISTE) {
        try {
          const parsed = await simpleParser(Buffer.from(brut.source));
          if (typeof parsed.subject === "string" && parsed.subject.trim()) sujet = parsed.subject;
          if (!expediteur) {
            const f = parsed.from?.value?.[0];
            expediteur = f ? (f.name ? `${f.name} <${f.address}>` : f.address || "") : "";
          }
          date = date ?? parsed.date ?? null;
          extrait = texteSimple(parsed).replace(/\s+/g, " ").trim().slice(0, 180);
        } catch {
          /* پارس ناموفق — سرنخ‌های سبکِ بالا باقی می‌مانند */
        }
      }

      messages.push({
        uid: brut.uid,
        sujet: sujet || "(بدون موضوع)",
        expediteur,
        date,
        taille: brut.size ?? 0,
        nonLu: brut.flags instanceof Set ? !brut.flags.has("\\Seen") : true,
        extrait,
      });
    }
    return { messages, total };
  });
}

/** نمایش کامل یک پیام با UID پایدار — فقط خواندن، بدون تغییر پرچم. */
export async function lireMessage(uid: number): Promise<CourielComplet | null> {
  return avecBoite(async (client) => {
    const brut = (await client.fetchOne(
      String(uid),
      { uid: true, size: true, flags: true, source: true, internalDate: true },
      { uid: true },
    )) as unknown as BrutMessage;
    if (!brut || !brut.source) return null;

    const parsed = await simpleParser(Buffer.from(brut.source));
    const texte = texteSimple(parsed);
    const f = parsed.from?.value?.[0];
    return {
      uid: brut.uid ?? uid,
      sujet: (typeof parsed.subject === "string" && parsed.subject.trim()) || "(بدون موضوع)",
      expediteur: f ? (f.name ? `${f.name} <${f.address}>` : f.address || "") : "",
      destinataires: listeAdresses(parsed.to),
      date: parsed.date ?? brut.internalDate ?? null,
      taille: brut.size ?? 0,
      nonLu: brut.flags instanceof Set ? !brut.flags.has("\\Seen") : true,
      extrait: "",
      texte,
      codes: extraireCodes(texte),
    };
  });
}
