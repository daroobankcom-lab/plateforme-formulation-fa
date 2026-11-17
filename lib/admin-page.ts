import { cookies } from "next/headers";
import { notFound } from "next/navigation";
import { verifierJetonAdmin, NOM_COOKIE_ADMIN } from "@/lib/auth";

/**
 * Garde à appeler TOUT EN HAUT de chaque page d'administration.
 *
 * Le layout vérifie déjà la session, mais Next rend les pages enfants en
 * parallèle du layout : quand seul le layout coupe, le corps de la réponse
 * peut contenir la page admin déjà sérialisée (e-mails, références…).
 * Interrompre dans la page elle-même coupe le rendu avant toute donnée.
 *
 * Sans session valide : 404 (et non une redirection vers la connexion) —
 * l'URL de connexion discrète ne doit être révélée à personne.
 */
export async function exigerAdminPage(): Promise<void> {
  const jar = await cookies();
  if (!verifierJetonAdmin(jar.get(NOM_COOKIE_ADMIN)?.value)) {
    notFound();
  }
}
