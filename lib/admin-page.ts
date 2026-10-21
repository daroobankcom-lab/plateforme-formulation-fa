import { cookies } from "next/headers";
import { redirect } from "next/navigation";
import { verifierJetonAdmin, NOM_COOKIE_ADMIN } from "@/lib/auth";

/**
 * Garde à appeler TOUT EN HAUT de chaque page d'administration.
 *
 * Le layout vérifie déjà la session, mais Next rend les pages enfants en
 * parallèle du layout : quand seul le layout redirige, le corps du 307 peut
 * contenir la page admin déjà sérialisée (e-mails, références…). Jeter le
 * redirect dans la page elle-même coupe le rendu avant toute donnée.
 */
export async function exigerAdminPage(): Promise<void> {
  const jar = await cookies();
  if (!verifierJetonAdmin(jar.get(NOM_COOKIE_ADMIN)?.value)) {
    redirect("/admin/login");
  }
}
