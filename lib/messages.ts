// lib/messages.ts — پیام‌های فرم تماس (PostgreSQL — جدول messages)
//
// مهاجرت 2026-11 : data/messages.json → جدول messages. چرخهٔ کامل :
// فرم (کلاینت) → Server Action «app/contact/actions.ts» → این لایه →
// خواندن/علامت‌گذاری/حذف در «/admin/messages». بدون وابستگی بیرونی :
// پیام روی سرور می‌ماند و از مدیریت قابل خواندن است.
import { query } from "./db";
import type { MessageContact } from "./contact-info";

function enMessage(ligne: { doc: unknown }): MessageContact | null {
  const m = ligne.doc;
  return m && typeof m === "object" && typeof (m as MessageContact).id === "string"
    ? (m as MessageContact)
    : null;
}

/** همهٔ پیام‌ها — جدیدترین اول (همان ترتیب نمایش پنل مدیریت). */
export async function lireMessages(): Promise<MessageContact[]> {
  const lignes = await query<{ doc: unknown }>(
    "SELECT doc FROM messages ORDER BY doc->>'createdAt' DESC",
  );
  return lignes.map(enMessage).filter((m): m is MessageContact => m !== null);
}

/** تعداد پیام‌های خوانده‌نشده — نشان سربرگ مدیریت. */
export async function compterNonLus(): Promise<number> {
  const lignes = await query<{ n: string }>(
    "SELECT COUNT(*)::text AS n FROM messages WHERE (doc->>'lu')::boolean IS NOT TRUE",
  );
  return Number(lignes[0]?.n || 0);
}

/** ثبت پیام تازه (INSERT — دو پیام هم‌زمان هرگز روی هم نمی‌نویسند). */
export async function ajouterMessage(message: MessageContact): Promise<void> {
  await query("INSERT INTO messages (id, doc) VALUES ($1, $2)", [message.id, message]);
}

/** علامت‌گذاری خوانده‌شده / خوانده‌نشده یک پیام. */
export async function marquerMessageLu(id: string, lu: boolean): Promise<void> {
  await query("UPDATE messages SET doc = jsonb_set(doc, '{lu}', $2::jsonb) WHERE id = $1", [
    id,
    JSON.stringify(lu),
  ]);
}

/** حذف قطعی یک پیام. */
export async function supprimerMessage(id: string): Promise<void> {
  await query("DELETE FROM messages WHERE id = $1", [id]);
}
