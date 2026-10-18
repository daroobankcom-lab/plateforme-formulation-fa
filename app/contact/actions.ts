"use server";

import { headers } from "next/headers";
import { modifierJson } from "@/lib/store";
import { ipClient, tentative } from "@/lib/rate-limit";

export type Message = {
  id: string;
  name: string;
  email: string;
  sujet: string;
  texte: string;
  createdAt: string;
  lu: boolean;
};

const FICHIER = "messages.json";

/* Bornes strictes : sans elles, un formulaire automatisé pouvait écrire
   des mégaoctets de texte dans data/messages.json. */
const LIMITES = { name: 120, email: 254, sujet: 200, texte: 5000 };

export async function envoyerMessage(formData: FormData): Promise<{ ok: boolean; erreur?: string }> {
  // Anti-spam : 5 messages par tranche de 10 minutes et par adresse IP.
  const ip = ipClient(await headers());
  const limite = tentative("contact", ip);
  if (!limite.ok) {
    return {
      ok: false,
      erreur: `تلاش‌های زیادی انجام شد. لطفاً ${Math.ceil(limite.reessayerDans / 60)} دقیقه دیگر امتحان کنید.`,
    };
  }

  const name = String(formData.get("name") || "").trim().slice(0, LIMITES.name);
  const email = String(formData.get("email") || "").trim().toLowerCase().slice(0, LIMITES.email);
  const sujet = String(formData.get("sujet") || "").trim().slice(0, LIMITES.sujet);
  const texte = String(formData.get("texte") || "").trim().slice(0, LIMITES.texte);

  // Validation de l'e-mail : même motif strict que l'inscription.
  if (!name || !/^[^\s@]+@[^\s@.]+(\.[^\s@.]+)+$/.test(email) || email.length > 254) {
    return { ok: false, erreur: "لطفاً همه فیلدها را به‌درستی پر کنید." };
  }
  if (texte.length < 5) {
    return { ok: false, erreur: "متن پیام بسیار کوتاه است." };
  }

  try {
    // Écriture ATOMIQUE (fichier temporaire + renommage) : deux messages
    // envoyés en même temps ne se perdent plus.
    modifierJson<Message[]>(FICHIER, [], (liste) => [
      ...liste,
      {
        id: "msg_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6),
        name,
        email,
        sujet: sujet || "(بدون موضوع)",
        texte,
        createdAt: new Date().toISOString(),
        lu: false,
      },
    ]);
  } catch (e) {
    console.error("[contact] Échec de l'enregistrement du message", e);
    return { ok: false, erreur: "خطا در ارسال پیام؛ لطفاً دوباره تلاش کنید." };
  }

  return { ok: true };
}
