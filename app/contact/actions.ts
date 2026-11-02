"use server";

import { headers } from "next/headers";
import { modifierJson } from "@/lib/store";
import { ipClient, tentative } from "@/lib/rate-limit";
import {
  SUJETS_CONTACT,
  type EtatFormulaireContact,
  type MessageContact,
} from "@/lib/contact-info";

/**
 * Réception des messages du formulaire de contact.
 *
 * Chaîne complète : formulaire (client) → Server Action (ici) → écriture
 * atomique dans `data/messages.json` → consultation dans `/admin/messages`.
 * Aucune dépendance externe (pas de SMTP, pas de service tiers) : le message
 * est conservé sur le serveur et reste lisible depuis l'administration.
 */

const FICHIER = "messages.json";

/* Bornes strictes : sans elles, un formulaire automatisé pouvait écrire des
   mégaoctets de texte dans data/messages.json. */
const LIMITES = { name: 120, email: 254, phone: 24, sujet: 200, texte: 5000 };

/** Convertit les chiffres persans/arabes en chiffres latins. */
function chiffresLatins(valeur: string): string {
  return valeur
    .replace(/[۰-۹]/g, (c) => String("۰۱۲۳۴۵۶۷۸۹".indexOf(c)))
    .replace(/[٠-٩]/g, (c) => String("٠١٢٣٤٥٦٧٨٩".indexOf(c)));
}

/** Normalise un numéro iranien : +98…, 0098…, 0… → forme lisible. */
function normaliserTelephone(brut: string): string | null {
  const sansEspaces = chiffresLatins(brut).replace(/[\s\-().]/g, "");
  if (!sansEspaces) return "";
  let n = sansEspaces;
  if (n.startsWith("0098")) n = "0" + n.slice(4);
  else if (n.startsWith("+98")) n = "0" + n.slice(3);
  else if (n.startsWith("98") && n.length === 12) n = "0" + n.slice(2);
  if (!/^0\d{10}$/.test(n)) return null;
  return n;
}

export async function envoyerMessage(
  _etat: EtatFormulaireContact,
  formData: FormData
): Promise<EtatFormulaireContact> {
  /* Anti-spam n°1 : champ leurre invisible. Un robot le remplit, un humain
     ne le voit pas. On répond « envoyer » sans rien enregistrer, pour ne pas
     indiquer au robot que le piège a fonctionné. */
  if (String(formData.get("site") || "").trim() !== "") {
    return { ok: true };
  }

  // Anti-spam n°2 : 5 messages par tranche de 10 minutes et par adresse IP.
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
  const phoneBrut = String(formData.get("phone") || "").trim().slice(0, LIMITES.phone);
  const sujet = String(formData.get("sujet") || "").trim().slice(0, LIMITES.sujet);
  const texte = String(formData.get("texte") || "").trim().slice(0, LIMITES.texte);

  if (name.length < 2) {
    return { ok: false, erreur: "نام خود را بنویسید.", champ: "name" };
  }

  // Validation de l'e-mail : même motif strict que l'inscription.
  if (!/^[^\s@]+@[^\s@.]+(\.[^\s@.]+)+$/.test(email) || email.length > 254) {
    return { ok: false, erreur: "نشانی ایمیل معتبر نیست؛ نمونه: name@example.com", champ: "email" };
  }

  const phone = phoneBrut ? normaliserTelephone(phoneBrut) : "";
  if (phone === null) {
    return {
      ok: false,
      erreur: "شمارهٔ تماس را با ارقام و بدون حروف بنویسید؛ نمونه: ۰۹۳۷۱۳۷۷۵۳۱",
      champ: "phone",
    };
  }

  if (texte.length < 5) {
    return { ok: false, erreur: "متن پیام بسیار کوتاه است.", champ: "texte" };
  }

  const sujetFinal =
    (SUJETS_CONTACT as readonly string[]).includes(sujet) && sujet
      ? sujet
      : "موضوع دیگر";

  try {
    // Écriture ATOMIQUE (fichier temporaire + renommage) : deux messages
    // envoyés en même temps ne se perdent pas.
    modifierJson<MessageContact[]>(FICHIER, [], (liste) => [
      ...liste,
      {
        id: "msg_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6),
        name,
        email,
        phone: phone || "",
        sujet: sujetFinal,
        texte,
        createdAt: new Date().toISOString(),
        lu: false,
      },
    ]);
  } catch (e) {
    console.error("[contact] Échec de l'enregistrement du message", e);
    return {
      ok: false,
      erreur: "خطا در ثبت پیام؛ لطفاً کمی بعد دوباره تلاش کنید یا از تلگرام پیام بدهید.",
    };
  }

  return { ok: true };
}
