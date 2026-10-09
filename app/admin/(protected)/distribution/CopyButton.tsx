"use client";

import { useState } from "react";

export default function CopyButton({ texte }: { texte: string }) {
  const [copie, setCopie] = useState(false);
  async function copier() {
    await navigator.clipboard.writeText(texte);
    setCopie(true);
    window.setTimeout(() => setCopie(false), 1800);
  }
  return <button type="button" className="btn btn--light btn--sm" onClick={copier}>{copie ? "کپی شد ✓" : "کپی متن"}</button>;
}
