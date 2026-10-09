"use server";

import { ecrireJson, lireJson } from "@/lib/store";

export type Message = {
  id: string;
  name: string;
  email: string;
  sujet: string;
  texte: string;
  createdAt: string;
  lu: boolean;
};

export async function envoyerMessage(formData: FormData): Promise<{ ok: boolean; erreur?: string }> {
  const name = String(formData.get("name") || "").trim();
  const email = String(formData.get("email") || "").trim().toLowerCase();
  const sujet = String(formData.get("sujet") || "").trim();
  const texte = String(formData.get("texte") || "").trim();

  if (!name || !email.includes("@") || texte.length < 5) {
    return { ok: false, erreur: "لطفاً همه فیلدها را به‌درستی پر کنید." };
  }

  const liste = lireJson<Message[]>("messages.json", []);
  liste.push({
    id: "msg_" + Date.now().toString(36),
    name,
    email,
    sujet: sujet || "(بدون موضوع)",
    texte,
    createdAt: new Date().toISOString(),
    lu: false,
  });
  ecrireJson("messages.json", liste);
  return { ok: true };
}
