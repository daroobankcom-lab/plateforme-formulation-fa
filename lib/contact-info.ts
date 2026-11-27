/**
 * Coordnées de contact — source unique de la page « تماس با ما ».
 *
 * Tout ce qui est affiché sur la page de contact (téléphones, adresse,
 * messageries, carte) vient d'ici : modifier un numéro ou une adresse ne
 * demande qu'une seule édition, sans toucher au JSX ni aux styles.
 *
 * Les liens `tel:` sont en format international (E.164) pour fonctionner
 * depuis n'importe quel appareil ; l'affichage reste en chiffres persans.
 */

/**
 * Sujets proposés dans le formulaire. La valeur reçue par la Server Action est
 * validée contre cette liste : le champ ne peut pas servir de texte libre.
 */
export const SUJETS_CONTACT = [
  "مشاورهٔ انتخاب دوره",
  "خرید و دسترسی به کتاب",
  "کارگاه حضوری",
  "پیگیری سفارش",
  "همکاری و آموزش سازمانی",
  "موضوع دیگر",
] as const;

/** Message de contact tel qu'il est stocké dans PostgreSQL (table messages). */
export type MessageContact = {
  id: string;
  name: string;
  email: string;
  /** Numéro facultatif, chiffres latins normalisés (clic `tel:` en admin). */
  phone: string;
  sujet: string;
  texte: string;
  createdAt: string;
  lu: boolean;
};

/** État renvoyé à `useActionState` côté formulaire. */
export type EtatFormulaireContact = {
  ok: boolean;
  /** Message d'erreur global, affiché dans une alerte. */
  erreur?: string;
  /** Champ fautif, pour le mettre en évidence. */
  champ?: "name" | "email" | "phone" | "sujet" | "texte";
};

export const CONTACT = {
  /** Siège / accueil téléphonique. */
  bureau: {
    /** Numéro composable (E.164). */
    tel: "+982188486402",
    /** Numéro affiché. */
    affichage: "۰۲۱ ۸۸۴۸۶۴۰۲",
    etiquette: "دفتر",
  },

  /** Lignes mobiles / contact direct. */
  mobiles: [
    { tel: "+989371377531", affichage: "۰۹۳۷ ۱۳۷ ۷۵۳۱" },
    { tel: "+989900280301", affichage: "۰۹۹۰ ۰۲۸ ۰۳۰۱" },
  ],

  telegram: {
    url: "https://t.me/Dr_Aria_Moradkhani",
    handle: "@Dr_Aria_Moradkhani",
  },

  whatsapp: {
    /* Lien court officiel « click to chat » fourni par le compte WhatsApp. */
    url: "https://wa.me/message/UTGNRQ2BEQCVH1",
  },

  /**
   * Adresse affichée sous la carte.
   * ⚠️ Valeur reconstituée depuis la fiche Google Maps du lieu : à confirmer
   * par le propriétaire du site. C'est le SEUL endroit à modifier (deux lignes)
   * pour corriger l'adresse partout sur la page.
   */
  adresse: {
    ligne1: "تهران، خیابان پیروزی، مجتمع نیکان",
    ligne2: "داخل مرکز خرید ستارهٔ نصر",
    ville: "تهران",
    pays: "IR",
    /** Code de localisation Google (Plus Code) affiché sous la carte. */
    code: "P9MG+QQJ",
  },

  /** Coordonnées du point affiché sur la carte (fournies par le lien Maps). */
  geo: { lat: 35.7344585, lng: 51.3768872 },

  /** Lien partagé tel quel par le client (fiche Google Maps). */
  mapsUrl: "https://maps.app.goo.gl/vqtJaXyQz9BvU8mt8",

  /** Itinéraire direct vers le point. */
  itineraireUrl: "https://www.google.com/maps/dir/?api=1&destination=35.7344585,51.3768872",

  /**
   * Carte intégrée : embed public de Google Maps (sans clé API), centré sur
   * les coordonnées ci-dessus. Le cadre est autorisé par la CSP
   * (`frame-src`) dans `next.config.ts`.
   */
  mapEmbedUrl:
    "https://www.google.com/maps?q=35.7344585,51.3768872&hl=fa&z=16&output=embed",
} as const;
