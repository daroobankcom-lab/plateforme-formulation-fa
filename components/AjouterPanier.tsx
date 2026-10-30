"use client";

/* دکمه افزودن به سبد خرید
 *
 * `formation` ajouté pour les vingt formations en ligne : même panier, même
 * API que les livres et les cours vidéo (le prix est résolu côté serveur).
 */

import { useState } from "react";
import Link from "next/link";
import Icon from "./Icon";

export default function AjouterPanier(props: {
  type: "book" | "course" | "formation";
  slug: string;
  titre: string;
  libelle?: string;
  /** Affiche un lien « voir le panier » après l'ajout. */
  lienPanier?: boolean;
  /** Classe du bouton (le style par défaut reste `btn--gold btn--block`). */
  classeBouton?: string;
  /** Message de confirmation personnalisé. */
  messageSucces?: string;
}) {
  const [enCours, setEnCours] = useState(false);
  const [ok, setOk] = useState(false);
  const [erreur, setErreur] = useState<string | null>(null);

  async function ajouter() {
    setEnCours(true);
    setErreur(null);
    try {
      const res = await fetch("/api/cart", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type: props.type, slug: props.slug }),
      });
      const data = await res.json().catch(() => ({}));
      if (!res.ok) throw new Error(data.error || "خطا در افزودن به سبد.");
      setOk(true);
      setTimeout(() => setOk(false), 2500);
    } catch (e: any) {
      setErreur(e.message || "خطایی رخ داد.");
    } finally {
      setEnCours(false);
    }
  }

  if (ok) {
    return (
      <div
        className="alert alert--ok"
        style={{ margin: 0, display: "flex", alignItems: "center", gap: 10, fontSize: "0.88rem", flexWrap: "wrap" }}
      >
        <span>{props.messageSucces || "✓ به سبد خرید افزوده شد"}</span>
        {props.lienPanier && (
          <Link href="/cart" style={{ fontWeight: 700, textDecoration: "underline" }}>
            مشاهدهٔ سبد خرید
          </Link>
        )}
      </div>
    );
  }

  return (
    <div>
      <button
        type="button"
        className={props.classeBouton || "btn btn--gold btn--block"}
        disabled={enCours}
        onClick={ajouter}
        style={{ display: "flex", alignItems: "center", justifyContent: "center", gap: 8 }}
      >
        <Icon name="cart" size={18} />
        {enCours ? "در حال افزودن…" : props.libelle || "افزودن به سبد خرید"}
      </button>
      {erreur && (
        <p role="alert" style={{ color: "var(--danger)", fontSize: "0.85rem", margin: "10px 0 0", fontWeight: 700 }}>
          {erreur}
        </p>
      )}
    </div>
  );
}
