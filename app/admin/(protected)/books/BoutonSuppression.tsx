"use client";

import type { FormEvent } from "react";

export default function BoutonSuppression(props: {
  action: (formData: FormData) => Promise<void>;
  slug: string;
  question: string;
  libelle?: string;
}) {
  function confirmer(e: FormEvent<HTMLButtonElement>) {
    if (!window.confirm(props.question)) e.preventDefault();
  }

  return (
    <form action={props.action}>
      <input type="hidden" name="slug" value={props.slug} />
      <button
        type="submit"
        onClick={confirmer}
        className="btn btn--danger btn--sm"
      >
        {props.libelle || "حذف"}
      </button>
    </form>
  );
}
