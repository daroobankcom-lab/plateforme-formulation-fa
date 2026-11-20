import type { Cours } from "./catalog";
import contenu from "../data/cours-contenu.json";

/**
 * Contenu détaillé d'une fiche de cours.
 * ---------------------------------------------------------------------------
 * Les fiches ne contenaient que le résumé, la description et la liste des
 * séances : 184 à 242 mots, dont 40 à 85 % de texte commun aux 31 pages.
 *
 * Le texte éditorial vit désormais dans `data/cours-contenu.json` : pour
 * chaque cours, un paragraphe « à qui s'adresse ce cours », cinq objectifs,
 * un paragraphe sur le travail pratique, un résultat attendu, un paragraphe
 * par module du programme, un paragraphe de dépannage et deux questions
 * fréquentes — rédigés pour ce cours précis (matières, pH, protocoles, essais),
 * pas un gabarit recopié. Ce module ne fait que composer la page à partir de
 * ces données et du programme officiel du cours.
 */

type ContenuCours = {
  /** Pourquoi le sujet compte professionnellement (propre à ce cours). */
  pourquoi: string;
  pourQui: string;
  points: string[];
  pratique: string;
  resultat: string;
  /** Intitulés de modules réécrits pour ce cours (sinon : programme officiel). */
  titres?: string[];
  /** Un paragraphe par module du programme officiel, dans l'ordre. */
  modules: string[];
  /** Matériel de laboratoire propre au cours (sinon : matériel du pôle). */
  equipement?: string;
  /** Complément de protocole, pour les cours à programme de 3 modules. */
  complement?: string;
  /** Erreurs fréquentes / dépannage propres à ce cours. */
  erreurs: string;
  faq: { q: string; a: string }[];
};

const CONTENUS = contenu as Record<string, ContenuCours>;

export type SousSection = { titre: string; texte?: string };
export type Question = { q: string; a: string };

export type SectionCours = {
  titre: string;
  intro?: string;
  paragraphes?: string[];
  sousSections?: SousSection[];
  listeTitre?: string;
  liste?: string[];
  faq?: Question[];
};

/** Équipement de laboratoire attendu, par pôle (6 pôles au catalogue). */
const EQUIPEMENT: Record<string, string> = {
  "قطب ۱":
    "ترازوی ۰٫۰۱ گرم، بشر و همزن مغناطیسی، pH متر کالیبره و دفتر ثبت آزمون‌ها",
  "قطب ۲":
    "همزن برشی یا هوموژنایزر آزمایشگاهی، ترازوی ۰٫۰۱ گرم، دماسنج و ظرف‌های جداگانهٔ فاز آبی و روغنی",
  "قطب ۳":
    "pH متر با دقت ۰٫۰۱، ترازوی ۰٫۰۰۱ گرم برای مواد فعال، حمام آب و پوشش محافظ برای مواد حساس به نور",
  "قطب ۴":
    "ویسکوزیمتر یا روش جایگزین سنجش ویسکوزیته، ترازوی ۰٫۰۱ گرم، pH متر، شانهٔ استاندارد و تار موی مرجع",
  "قطب ۵":
    "ترازوی ۰٫۱ گرم، دماسنج، قالب سیلیکونی، دستکش و عینک محافظ و pH متر برای آزمون محصول نهایی",
  "قطب ۶":
    "کرنئومتر یا پروتکل جایگزین سنجش رطوبت، ترازوی دقیق، فرم‌های ارزیابی حسی و پرسشنامهٔ مصرف‌کننده",
};

function equipement(cours: Cours): string {
  const cle = Object.keys(EQUIPEMENT).find((k) => cours.pole.startsWith(k));
  return cle ? EQUIPEMENT[cle] : "ترازوی آزمایشگاهی، بشر و همزن، pH متر کالیبره و دفتر ثبت آزمون‌ها";
}

export function sectionsCours(cours: Cours): SectionCours[] {
  const c = CONTENUS[cours.slug];
  if (!c) return [];

  // Certains programmes répètent un module (ex. « مطالعه موردی » deux fois) :
  // on n'affiche chaque intitulé qu'une seule fois.
  const modules = [...new Set(cours.programme)];

  return [
    {
      titre: "چرا این موضوع در فرمولاسیون اهمیت دارد؟",
      paragraphes: [c.pourquoi],
    },
    {
      titre: "این دوره برای چه کسی است؟",
      paragraphes: [c.pourQui],
    },
    {
      titre: "سرفصل‌های دوره",
      sousSections: modules.map((item, i) => ({
        titre: c.titres?.[i] ?? item,
        texte: c.modules[i],
      })),
    },
    {
      titre: "در پایان دوره چه کاری انجام می‌دهید",
      intro: c.resultat,
      liste: c.points,
    },
    {
      titre: "کار عملی و مواد اولیه",
      paragraphes: c.complement ? [c.pratique, c.complement] : [c.pratique],
      listeTitre: "مواد شاخص این دوره (با نام INCI):",
      liste: cours.matieres,
    },
    {
      titre: "تجهیزات آزمایشگاهی",
      paragraphes: [c.equipement ?? equipement(cours)],
    },
    {
      titre: "عیب‌یابی و خطاهای رایج",
      paragraphes: [c.erreurs],
    },
    {
      titre: "پرسش‌های متداول",
      faq: c.faq,
    },
  ];
}
