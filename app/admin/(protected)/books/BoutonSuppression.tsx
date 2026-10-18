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
        style={{
          padding: "9px 18px",
          borderRadius: 999,
          border: "1px solid #d9a8a8",
          background: "var(--white)",
          color: "var(--danger)",
          fontWeight: 700,
          fontSize: "0.86rem",
          cursor: "pointer",
        }}
      >
        {props.libelle || "حذف"}
      </button>
    </form>
  );
}
