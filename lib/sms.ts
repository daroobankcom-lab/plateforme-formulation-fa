// lib/sms.ts — درگاه ملی پیامک (Melli Payamak) : کد تأیید + دفترچه تلفن
//
// بدون هیچ وابستگی خارجی : فقط fetch بومی Node (≥ 18) — مطابق فلسفهٔ پروژه.
//
// ارسال کد تأیید (OTP) — دو مسیر:
//
// ۱) وب‌سرویس خدماتی الگو (پترن) — مسیر توصیه‌شده:
//    اگر MELLI_PATTERN_ID (کد الگوی تأییدشدهٔ کد تأیید در پنل) تنظیم شده
//    باشد، کد با متد BaseServiceNumber از «خط خدماتی اشتراکی سامانه» ارسال
//    می‌شود. چرا مهم است؟ خطوط تبلیغاتی (مثل 500040…) سه محدودیت دارند:
//    شماره‌های مسدودکردهٔ پیامک تبلیغاتی (بلک‌لیست مخابرات) پیامک را
//    نمی‌گیرند، لینک نمی‌فرستند و فقط در بازهٔ ۸ صبح تا ۱۰ شب ارسال
//    می‌کنند — کدهای شب در پنل «سبز» دیده می‌شوند ولی به گوشی نمی‌رسند.
//    الگوی خدماتی این سه محدودیت را دور می‌زند (پیام ضروری/خدماتی است).
//    متن پیامک، همان الگوی پیش‌تأییدشدهٔ پنل است — فقط مقدار متغیر {0}
//    (خودِ کد) ارسال می‌شود؛ MELLI_FROM در این مسیر لازم نیست.
//
// ۲) خط اختصاصی متنی (متد SendSMS) — وقتی الگو تنظیم نشده باشد:
//    متن ثابت برند، دقیقاً به این شکل (دو خط) :
//      زیبولوژی
//      کد ورود : 12345
//    از خط MELLI_FROM ارسال می‌شود. کد در انتهای پیام می‌آید تا گوشی‌ها
//    (iOS/Android) بتوانند آن را تشخیص دهند (autocomplete one-time-code).
//
// دفترچه تلفن (Contacts.asmx با SOAP) : AddGroup / AddContact /
// CheckMobileExistInContact. پاکت SOAP دستی ساخته می‌شود — باز هم بدون وابستگی.
//
// حالت dev (SMS_MODE=dev یا نبود شناسه‌ها) : هیچ پیامکی ارسال نمی‌شود و کد فقط
// در لاگ سرور ثبت می‌گردد — امکان توسعه و تست بدون اعتبار و بدون اتصال.

/* --------------------------------- Points d'accès --------------------------------- */

const REST_ENVOI = "https://rest.payamak-panel.com/api/SendSMS";
const SOAP_ENVOI = "http://api.payamak-panel.com/post/Send.asmx";
const SOAP_CONTACTS = "http://api.payamak-panel.com/post/Contacts.asmx";
const TIMEOUT_MS = 10_000;

/* --------------------------------- Configuration --------------------------------- */

export type ModeSms = "dev" | "live";

type Identifiants = {
  username: string;
  password: string;
  from: string;
  /** کد الگوی (پترن) تأییدشدهٔ «کد تأیید» در پنل — مسیر خط خدماتی اشتراکی. */
  pattern: string;
  groupeLogin: string;
  groupeLeads: string;
};

/**شناسه‌های پنل از متغیرهای محیطی خوانده می‌شوند — هرگز در کد ذخیره نمی‌شوند. */
function identifiants(): Identifiants {
  return {
    username: (process.env.MELLI_USERNAME || "").trim(),
    password: (process.env.MELLI_PASSWORD || "").trim(),
    from: (process.env.MELLI_FROM || "").trim(),
    pattern: (process.env.MELLI_PATTERN_ID || "").trim(),
    groupeLogin: (process.env.MELLI_GROUP_LOGIN || "").trim(),
    groupeLeads: (process.env.MELLI_GROUP_LEADS || "").trim(),
  };
}

/**
 * حالت کاری پیامک :
 *  • SMS_MODE=live → ارسال واقعی (نیازمند شناسه‌ها) ;
 *  • SMS_MODE=dev  → فقط ثبت در لاگ سرور، بدون ارسال ;
 *  • خالی → «live» به‌محض وجود شناسه‌ها، وگرنه «dev».
 */
export function modeSms(): ModeSms {
  const explicite = (process.env.SMS_MODE || "").trim().toLowerCase();
  if (explicite === "live") return "live";
  if (explicite === "dev") return "dev";
  const { username, password } = identifiants();
  return username && password ? "live" : "dev";
}

/**شناسهٔ گروه‌های دفترچه تلفن پنل (برای همگام‌سازی شماره‌های تأییدشده). */
export function groupesConfigures(): { login: string; leads: string } {
  const { groupeLogin, groupeLeads } = identifiants();
  return { login: groupeLogin, leads: groupeLeads };
}

/* --------------------------------- Codes d'erreur --------------------------------- */

/* جدول کدهای بازگشتی وب‌سرویس (از مستندات رسمی ملی پیامک) — پیام فارسی برای کاربر. */
const ERREURS: Record<string, string> = {
  "reseau": "ارتباط با سامانهٔ ملی پیامک برقرار نشد؛ چند لحظه بعد دوباره تلاش کنید.",
  "0": "نام کاربری یا رمز عبور وب‌سرویس صحیح نیست.",
  "2": "اعتبار پنل پیامک کافی نیست.",
  "3": "محدودیت ارسال روزانه؛ فردا دوباره تلاش کنید.",
  "4": "محدودیت در حجم ارسال.",
  "5": "شمارهٔ فرستنده معتبر نیست.",
  "6": "سامانهٔ ملی پیامک در حال به‌روزرسانی است؛ بعداً تلاش کنید.",
  "7": "متن پیامک حاوی کلمهٔ فیلترشده است.",
  "9": "ارسال از خطوط عمومی از طریق وب‌سرویس امکان‌پذیر نیست.",
  "10": "کاربر وب‌سرویس فعال نیست.",
  "11": "پیامک ارسال نشد؛ دوباره تلاش کنید.",
  "12": "مدارک کاربر در پنل ملی پیامک کامل نیست.",
  "14": "متن حاوی لینک است.",
  "16": "شمارهٔ گیرنده یافت نشد.",
  "17": "متن پیامک خالی است.",
  "18": "شمارهٔ گیرنده نامعتبر است.",
  "19": "از محدودیت ساعتی ارسال فراتر رفته‌اید.",
  "35": "شمارهٔ گیرنده در لیست سیاه مخابرات است.",
  "-1": "دسترسی وب‌سرویس غیرفعال است؛ با پشتیبانی ملی پیامک تماس بگیرید.",
  "-2": "محدودیت تعداد شماره‌ها در هر ارسال.",
  "-3": "خط ارسالی در سامانه تعریف نشده است؛ با پشتیبانی تماس بگیرید.",
  "-4": "کد الگوی پیامک (bodyId) صحیح نیست یا هنوز تأیید نشده است.",
  "-5": "متن ارسالی با متغیرهای الگو همخوانی ندارد.",
  "-6": "خطای داخلی سامانه؛ با پشتیبانی تماس بگیرید.",
  "-7": "خطای خط فرستنده؛ با پشتیبانی تماس بگیرید.",
  "-10": "متن حاوی لینک است و از طریق الگو مجاز نیست.",
  "-108": "آی‌پی سرور به دلیل تلاش‌های ناموفق مسدود شده است.",
  "-109": "باید آی‌پی مجاز برای وب‌سرویس در پنل تنظیم شود.",
  "-110": "پنل شما ملزم به استفاده از ApiKey به‌جای رمز عبور است.",
  "-111": "آی‌پی درخواست‌کننده مجاز نیست؛ در پنل آی‌پی سرور را ثبت کنید.",
};

function messageErreur(code: string | undefined): string {
  if (!code) return "ارسال پیامک با خطا روبه‌رو شد.";
  return ERREURS[code] || `خطای وب‌سرویس ملی پیامک (کد ${code}).`;
}

/* --------------------------------- Appels REST --------------------------------- */

/**پاسخ REST ملی پیامک : JSON با Value/StrRetStatus یا یک عدد خام. */
function interpreterReponseEnvoi(brut: string): { recId?: string; codeErreur?: string } {
  const t = (brut || "").trim();
  try {
    const j = JSON.parse(t) as { Value?: unknown; value?: unknown; StrRetStatus?: unknown };
    const valeur = j.Value !== undefined ? j.Value : j.value;
    if (valeur !== undefined) {
      const v = String(valeur);
      if (typeof j.StrRetStatus === "string" && j.StrRetStatus.toLowerCase() === "ok") {
        return { recId: v };
      }
      return classerNombre(v);
    }
    return { codeErreur: t.slice(0, 100) };
  } catch {
    return classerNombre(t);
  }
}

/** recId موفق عددی بلند است؛ کدهای خطا کوتاه‌اند. */
function classerNombre(t: string): { recId?: string; codeErreur?: string } {
  const v = t.replace(/["'\s]/g, "");
  if (/^-?\d+$/.test(v)) {
    if (v.length >= 10 && !v.startsWith("-")) return { recId: v };
    return { codeErreur: v };
  }
  return { codeErreur: v ? v.slice(0, 100) : "پاسخ خالی از سامانهٔ پیامک." };
}

async function restEnvoi(methode: string, params: Record<string, string>): Promise<{ recId?: string; codeErreur?: string }> {
  const controleur = new AbortController();
  const minuteur = setTimeout(() => controleur.abort(), TIMEOUT_MS);
  try {
    const rep = await fetch(`${REST_ENVOI}/${methode}`, {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded; charset=utf-8" },
      body: new URLSearchParams(params).toString(),
      signal: controleur.signal,
      cache: "no-store",
    });
    return interpreterReponseEnvoi(await rep.text());
  } catch (e) {
    console.error("[sms] خطای شبکه در فراخوانی REST", methode, ":", e instanceof Error ? e.message : e);
    return { codeErreur: "reseau" };
  } finally {
    clearTimeout(minuteur);
  }
}

/* --------------------------------- Appels SOAP --------------------------------- */

function echapperXml(v: string): string {
  return v
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&apos;");
}

function construireEnveloppe(action: string, params: Record<string, string>): string {
  const corps = Object.entries(params)
    .map(([nom, valeur]) => `<${nom}>${echapperXml(valeur)}</${nom}>`)
    .join("");
  return (
    `<?xml version="1.0" encoding="utf-8"?>` +
    `<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/" ` +
    `xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema">` +
    `<soap:Body><${action} xmlns="http://tempuri.org/">${corps}</${action}></soap:Body></soap:Envelope>`
  );
}

/**فراخوانی SOAP دستی — متن داخل <Action>Result را برمی‌گرداند (یا null در خطا). */
async function soap(url: string, action: string, params: Record<string, string>): Promise<string | null> {
  const controleur = new AbortController();
  const minuteur = setTimeout(() => controleur.abort(), TIMEOUT_MS);
  try {
    const rep = await fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "text/xml; charset=utf-8",
        SOAPAction: `http://tempuri.org/${action}`,
      },
      body: construireEnveloppe(action, params),
      signal: controleur.signal,
      cache: "no-store",
    });
    const texte = await rep.text();
    const m = texte.match(new RegExp(`<${action}Result>([\\s\\S]*?)</${action}Result>`));
    return m ? m[1].trim() : null;
  } catch (e) {
    console.error("[sms] خطای شبکه در فراخوانی SOAP", action, ":", e instanceof Error ? e.message : e);
    return null;
  } finally {
    clearTimeout(minuteur);
  }
}

/* --------------------------------- Envoi OTP --------------------------------- */

export type ResultatEnvoi = {
  ok: boolean;
  /** کدام مسیر ارسال استفاده شد. */
  via: "texte" | "pattern" | "dev";
  recId?: string;
  erreur?: string;
};

/**برند ثابت پیامک کد تأیید — خط اول پیام (مسیر متنی). */
const MARQUE_SMS = "زیبولوژی";

/**
 * ارسال کد تأیید با پیامک — دو مسیر (به‌ترتیب اولویت) :
 *
 * ۱) الگو (MELLI_PATTERN_ID تنظیم شده) : متد BaseServiceNumber از خط خدماتی
 *    اشتراکی سامانه — متن، الگوی پیش‌تأییدشدهٔ پنل است و «text» فقط مقدار
 *    متغیر {0} (خودِ کد) است. عبور از بلک‌لیست و محدودیت بازهٔ ۸-۲۲ خط
 *    تبلیغاتی (توصیهٔ رسمی پشتیبانی ملی پیامک). MELLI_FROM لازم نیست.
 *
 * ۲) خط اختصاصی (MELLI_FROM) : متد SendSMS با متن ثابت برند، دو خط —
 *    «زیبولوژی / کد ورود : 12345». کد در انتهای پیام است تا گوشی‌ها
 *    بتوانند آن را خودکار تشخیص دهند.
 *
 * برچسب (libelle) فقط در مسیر متنی به کار می‌رود؛ در مسیر الگو، متن از
 * پنل می‌آید. در حالت dev هیچ درخواستی ارسال نمی‌شود.
 */
export async function envoyerOtpSms(
  to: string,
  code: string,
  libelle: string = "کد ورود",
): Promise<ResultatEnvoi> {
  const texte = `${MARQUE_SMS}\n${libelle} : ${code}`;
  if (modeSms() === "dev") {
    // حالت توسعه: کد هرگز به کلاینت برنمی‌گردد؛ فقط در لاگ سرور دیده می‌شود.
    console.info(
      `[sms:dev] پیامک برای ${to} ارسال نشد (SMS_MODE=dev — فقط لاگ) — متن: «${texte.replace(/\n/g, " | ")}»`,
    );
    return { ok: true, via: "dev" };
  }

  const { username, password, from, pattern } = identifiants();
  if (!username || !password) {
    return { ok: false, via: "texte", erreur: "پیکربندی پیامک ناقص است (MELLI_USERNAME / MELLI_PASSWORD)." };
  }

  // مسیر ۱ — وب‌سرویس خدماتی الگو (خط خدماتی اشتراکی).
  if (pattern) {
    const r = await restEnvoi("BaseServiceNumber", { username, password, to, bodyId: pattern, text: code });
    if (r.recId) return { ok: true, via: "pattern", recId: r.recId };
    return { ok: false, via: "pattern", erreur: messageErreur(r.codeErreur) };
  }

  // مسیر ۲ — خط اختصاصی متنی.
  if (!from) {
    return { ok: false, via: "texte", erreur: "شمارهٔ خط فرستنده تنظیم نشده است (MELLI_FROM)." };
  }

  // متون فارسی باید URL-encode شوند — URLSearchParams این کار را انجام می‌دهد.
  const r = await restEnvoi("SendSMS", { username, password, to, from, text: texte });
  if (r.recId) return { ok: true, via: "texte", recId: r.recId };
  return { ok: false, via: "texte", erreur: messageErreur(r.codeErreur) };
}

/* --------------------------------- دفترچه تلفن --------------------------------- */

/**اعتبار باقی‌ماندهٔ پنل (تومان) — از متد GetCredit وب‌سرویس ارسال. */
export async function creditPanel(): Promise<{ ok: boolean; credit?: number; erreur?: string }> {
  const { username, password } = identifiants();
  if (!username || !password) return { ok: false, erreur: "شناسه‌های پنل تنظیم نشده است." };
  if (modeSms() === "dev") {
    console.info("[sms:dev] بررسی اعتبار در حالت توسعه انجام نمی‌شود.");
    return { ok: true, credit: 0 };
  }
  const brut = await soap(SOAP_ENVOI, "GetCredit", { username, password });
  const credit = Number(brut);
  if (Number.isFinite(credit) && brut !== null && brut !== "") return { ok: true, credit };
  return { ok: false, erreur: messageErreur(brut === null ? "reseau" : brut) };
}

/**آیا شماره از قبل در دفترچه تلفن پنل ثبت شده است؟ (null = پاسخ نامشخص) */
export async function numeroExisteRepertoire(mobile: string): Promise<boolean | null> {
  const { username, password } = identifiants();
  const brut = await soap(SOAP_CONTACTS, "CheckMobileExistInContact", { username, password, mobileNumber: mobile });
  if (brut === null) return null;
  if (brut === "1") return true;
  if (brut === "0") return false;
  console.error("[sms] CheckMobileExistInContact →", brut);
  return null;
}

/**ساخت گروه جدید در دفترچه تلفن پنل (شناسهٔ گروه در خود پنل نمایش داده می‌شود). */
export async function creerGroupeRepertoire(nomGroupe: string, description = ""): Promise<{ ok: boolean; erreur?: string }> {
  const { username, password } = identifiants();
  if (!username || !password) return { ok: false, erreur: "شناسه‌های پنل تنظیم نشده است." };
  if (modeSms() === "dev") {
    console.info(`[sms:dev] ساخت گروه «${nomGroupe}» در حالت توسعه انجام نمی‌شود.`);
    return { ok: true };
  }
  const brut = await soap(SOAP_CONTACTS, "AddGroup", {
    Username: username,
    Password: password,
    GroupName: nomGroupe,
    Descriptions: description,
    Showtochilds: "false",
  });
  if (brut === "1") return { ok: true };
  return { ok: false, erreur: brut === "0" ? "نام کاربری یا رمز عبور صحیح نیست." : messageErreur(brut ?? "reseau") };
}

export type ResultatContact = { ok: boolean; dejaPresent?: boolean; erreur?: string };

/**
 * افزودن شمارهٔ تأییدشده به دفترچه تلفن پنل ملی پیامک.
 * اگر شماره از قبل موجود باشد کاری نمی‌کند (dejaPresent=true).
 */
export async function ajouterContactRepertoire(options: { mobile: string; nom?: string; groupId: string }): Promise<ResultatContact> {
  const { username, password } = identifiants();
  if (!username || !password) return { ok: false, erreur: "شناسه‌های پنل تنظیم نشده است." };
  if (modeSms() === "dev") {
    console.info(`[sms:dev] افزودن ${options.mobile} به گروه ${options.groupId} در حالت توسعه انجام نمی‌شود.`);
    return { ok: true };
  }

  const existe = await numeroExisteRepertoire(options.mobile);
  if (existe === true) return { ok: true, dejaPresent: true };

  // ساختار فیلدها دقیقاً مطابق مستند متد AddContact (Contacts.asmx).
  const brut = await soap(SOAP_CONTACTS, "AddContact", {
    username,
    password,
    groupIds: options.groupId,
    firstname: options.nom || "",
    lastname: "",
    nickname: "",
    corporation: "",
    mobilenumber: options.mobile,
    phone: "",
    fax: "",
    birthdate: "0001-01-01T00:00:00",
    email: "",
    gender: "0",
    province: "0",
    city: "0",
    address: "",
    postalCode: "",
    additionaldate: "0001-01-01T00:00:00",
    additionaltext: "",
    descriptions: "زیبولوژی — تأیید شمارهٔ موبایل با کد یک‌بارمصرف",
  });
  if (brut === "1") return { ok: true };
  return { ok: false, erreur: brut === "0" ? "ثبت مخاطب در دفترچه تلفن انجام نشد." : messageErreur(brut ?? "reseau") };
}

/**
 * ارسال پیامک متنی عمومی (بدون الگو) — اطلاع‌رسانی‌های تراکنشی مثل تأیید خرید.
 * الگوهای خدماتی فقط متغیر کد می‌پذیرند؛ متن آزاد تنها از خط اختصاصی
 * (MELLI_FROM) می‌رود. در حالت dev فقط لاگ — همان قاعدهٔ OTP.
 */
export async function envoyerSmsTexte(to: string, texte: string): Promise<ResultatEnvoi> {
  const corps = texte.trim();
  if (!corps) return { ok: false, via: "dev", erreur: "متن پیامک خالی است." };
  if (modeSms() === "dev") {
    console.info(
      `[sms:dev] پیامک متنی برای ${to} ارسال نشد (SMS_MODE=dev — فقط لاگ) — متن: «${corps.replace(/\n/g, " | ")}»`,
    );
    return { ok: true, via: "dev" };
  }
  const { username, password, from } = identifiants();
  if (!username || !password) {
    return { ok: false, via: "texte", erreur: "پیکربندی پیامک ناقص است (MELLI_USERNAME / MELLI_PASSWORD)." };
  }
  if (!from) {
    return { ok: false, via: "texte", erreur: "پیامک متنی به خط اختصاصی فرستنده نیاز دارد (MELLI_FROM)." };
  }
  const r = await restEnvoi("SendSMS", { username, password, to, from, text: corps });
  if (r.recId) return { ok: true, via: "texte", recId: r.recId };
  return { ok: false, via: "texte", erreur: messageErreur(r.codeErreur) };
}
