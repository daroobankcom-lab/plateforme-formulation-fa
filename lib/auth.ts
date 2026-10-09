// lib/auth.ts — احراز هویت : توکن امضاشده HMAC + رمز عبور scrypt
import crypto from "node:crypto";

const DUREE_JOURS = 30;

function secret(): string {
  const s = process.env.AUTH_SECRET;
  if (!s || s.length < 32) {
    throw new Error("AUTH_SECRET missing or too short (32+ characters). Set it in .env");
  }
  return s;
}

function b64url(buf: Buffer): string {
  return buf.toString("base64").replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

function deB64url(s: string): Buffer {
  const p = s.replace(/-/g, "+").replace(/_/g, "/");
  return Buffer.from(p + "=".repeat((4 - (p.length % 4)) % 4), "base64");
}

/** توکن امضاشده برای ایمیل */
export function creerJeton(email: string, dureeJours: number = DUREE_JOURS): string {
  const corps = {
    email: email.trim().toLowerCase(),
    exp: Date.now() + dureeJours * 24 * 60 * 60 * 1000,
  };
  const charge = b64url(Buffer.from(JSON.stringify(corps), "utf8"));
  const signature = b64url(crypto.createHmac("sha256", secret()).update(charge).digest());
  return charge + "." + signature;
}

/** ایمیل را برمی‌گرداند اگر توکن معتبر و منقضی‌نشده باشد */
export function verifierJeton(jeton: string | undefined | null): string | null {
  if (!jeton) return null;
  const parts = jeton.split(".");
  if (parts.length !== 2) return null;
  const [charge, signature] = parts;
  const attendue = b64url(crypto.createHmac("sha256", secret()).update(charge).digest());
  const a = Buffer.from(signature);
  const b = Buffer.from(attendue);
  if (a.length !== b.length) return null;
  if (!crypto.timingSafeEqual(a, b)) return null;
  try {
    const corps = JSON.parse(deB64url(charge).toString("utf8")) as { email?: string; exp?: number };
    if (!corps.email || typeof corps.exp !== "number") return null;
    if (Date.now() > corps.exp) return null;
    return corps.email;
  } catch {
    return null;
  }
}

/* ------------------------------ رمز عبور : scrypt ------------------------------ */

export function hacherMotDePasse(motDePasse: string): string {
  const sel = crypto.randomBytes(16);
  const empreinte = crypto.scryptSync(motDePasse.normalize("NFKC"), sel, 64);
  return "scrypt$" + sel.toString("hex") + "$" + empreinte.toString("hex");
}

export function verifierMotDePasse(motDePasse: string, stocke: string | undefined | null): boolean {
  if (!motDePasse || !stocke) return false;
  const parts = stocke.split("$");
  if (parts.length !== 3 || parts[0] !== "scrypt") return false;
  try {
    const sel = Buffer.from(parts[1], "hex");
    const attendue = Buffer.from(parts[2], "hex");
    const calcule = crypto.scryptSync(motDePasse.normalize("NFKC"), sel, 64);
    return calcule.length === attendue.length && crypto.timingSafeEqual(calcule, attendue);
  } catch {
    return false;
  }
}

/* ------------------------------- نشست مدیریت ------------------------------- */

const COOKIE_ADM = "adm_session";
const DUREE_HEURES_ADM = 8;

function signatureAdm(charge: string): string {
  return b64url(crypto.createHmac("sha256", secret()).update("adm:" + charge).digest());
}

export function creerJetonAdmin(utilisateur: string): string {
  const charge = b64url(
    Buffer.from(JSON.stringify({ u: utilisateur, e: Date.now() + DUREE_HEURES_ADM * 3600 * 1000 }), "utf8")
  );
  return charge + "." + signatureAdm(charge);
}

export function verifierJetonAdmin(jeton: string | undefined | null): string | null {
  if (!jeton) return null;
  const parties = jeton.split(".");
  if (parties.length !== 2) return null;
  const [charge, sig] = parties;
  const attendue = signatureAdm(charge);
  if (attendue.length !== sig.length) return null;
  if (!crypto.timingSafeEqual(Buffer.from(attendue), Buffer.from(sig))) return null;
  try {
    const o = JSON.parse(deB64url(charge).toString("utf8")) as { u?: string; e?: number };
    if (!o.u || typeof o.e !== "number" || o.e < Date.now()) return null;
    return o.u;
  } catch {
    return null;
  }
}

export const NOM_COOKIE_ADMIN = COOKIE_ADM;
export const DUREE_COOKIE_ADMIN = DUREE_HEURES_ADM * 3600;

export function identifiantsAdminValides(utilisateur: string, motDePasse: string): boolean {
  const attendu = (process.env.ADMIN_USER || "admin").trim().toLowerCase();
  const clair = process.env.ADMIN_PASSWORD;
  if (utilisateur.trim().toLowerCase() !== attendu) return false;
  if (!clair) return false;
  const a = Buffer.from(motDePasse, "utf8");
  const b = Buffer.from(clair, "utf8");
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}
