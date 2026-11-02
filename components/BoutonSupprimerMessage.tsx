"use client";

/**
 * Bouton de suppression d'un message de contact.
 *
 * La suppression est définitive : on demande donc une confirmation native
 * avant d'envoyer le formulaire à la Server Action. Composant client minimal —
 * aucune donnée ne transite par le navigateur hormis l'identifiant.
 */

import { supprimerMessage } from "@/app/admin/actions";

export default function BoutonSupprimerMessage({ id, nom }: { id: string; nom: string }) {
  return (
    <form
      action={supprimerMessage}
      onSubmit={(event) => {
        const ok = window.confirm(`پیام «${nom}» برای همیشه حذف شود؟ این کار برگشت‌پذیر نیست.`);
        if (!ok) event.preventDefault();
      }}
    >
      <input type="hidden" name="id" value={id} />
      <button className="btn btn--danger btn--sm" type="submit">
        حذف
      </button>
    </form>
  );
}
