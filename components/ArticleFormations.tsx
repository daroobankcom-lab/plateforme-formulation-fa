import Link from "next/link";
import { lireCours, urlSlugCours } from "@/lib/catalog";
import { FORMATIONS_EN_LIGNE, cheminFormation } from "@/lib/formations-en-ligne";
import { ATELIERS } from "@/lib/ateliers";
import { num, toman } from "@/lib/store";
import Icon from "@/components/Icon";

/**
 * Section « formations liées » de pied d'article.
 *
 * Trois formats coexistent sur le site — vidéo, distanciel, présentiel — et
 * renvoyer vers un seul d'entre eux laisse le lecteur à mi-chemin. La section
 * retient donc, pour chaque catégorie éditoriale, les formations réellement en
 * rapport avec le sujet de l'article :
 *   • la formation vidéo explicitement liée dans les données de l'article,
 *     complétée par une voisine du même pôle ;
 *   • deux formations en ligne choisies dans la même famille thématique ;
 *   • un ou deux ateliers présentiels du même domaine.
 *
 * Aucune offre n'est inventée : tout provient de `data/courses.json`,
 * `lib/formations-en-ligne` et `lib/ateliers`.
 */

const COURS_VIDEO_PAR_CATEGORIE: Record<string, { slugs: string[]; ateliers: string[] }> = {
  "امولسیون‌ها و گالنیک": {
    slugs: ["emulsions-fondamentales-hipe-texture", "epaississants-gommes-rheologie"],
    ateliers: ["فرمولاسیون کرم و امولسیون", "فرمولاسیون ژل و محصولات پلیمری"],
  },
  "پیش‌فرمولاسیون و مواد اولیه": {
    slugs: ["pre-formulation-design-strategie", "humectants-hydratation-cutanee"],
    ateliers: ["توسعه و بهینه‌سازی فرمولاسیون", "فرمولاسیون کرم و امولسیون"],
  },
  "درموکازمتیک و مواد فعال": {
    slugs: ["retinoides-bakuchiol-anti-age", "peaux-reactives-dermatite-apaisement"],
    ateliers: ["فرمولاسیون سرم و محصولات مراقبت صورت", "فرمولاسیون برای پوست حساس و محصولات کودکان"],
  },
  "علوم مو و سورفکتانت‌ها": {
    slugs: ["shampoings-liquides-tensioactifs-mousse", "conditionneurs-cationiques-apres-shampoings"],
    ateliers: ["فرمولاسیون شامپو و محصولات شوینده", "فرمولاسیون نرم‌کننده و ماسک مو"],
  },
  "کنترل کیفیت و ارزیابی بالینی": {
    slugs: ["evaluation-performance-soins-peau-humaine", "evaluation-performance-soins-capillaires"],
    ateliers: ["کنترل کیفیت و ارزیابی محصولات آرایشی و بهداشتی", "نگهداری و پایداری محصولات آرایشی و بهداشتی"],
  },
  "صابون‌سازی و شیمی قلیایی": {
    slugs: ["chimie-fondamentale-saponification-materiel", "savonnerie-a-froid-cold-process-cure"],
    ateliers: ["فرمولاسیون محصولات بهداشتی بدن", "کنترل کیفیت و ارزیابی محصولات آرایشی و بهداشتی"],
  },
};

const FORMATIONS_EN_LIGNE_PAR_CATEGORIE: Record<string, string[]> = {
  "امولسیون‌ها و گالنیک": [
    "online-cream-and-emulsion-formulation",
    "online-lotion-formulation",
    "online-gel-formulation",
  ],
  "پیش‌فرمولاسیون و مواد اولیه": [
    "online-innovative-actives-and-delivery-systems",
    "online-preservative-system-selection",
    "online-stability-and-formulation-optimization",
  ],
  "درموکازمتیک و مواد فعال": [
    "online-serum-formulation",
    "online-anti-aging-formulation",
    "online-sensitive-skin-formulation",
    "online-skin-brightening-formulation",
  ],
  "علوم مو و سورفکتانت‌ها": [
    "online-shampoo-formulation",
    "online-conditioner-and-hair-mask-formulation",
    "online-leave-in-hair-care-formulation",
  ],
  "کنترل کیفیت و ارزیابی بالینی": [
    "online-quality-control-and-performance-testing",
    "online-stability-and-formulation-optimization",
    "online-preservative-system-selection",
  ],
  "صابون‌سازی و شیمی قلیایی": [
    "online-quality-control-and-performance-testing",
    "online-cream-and-emulsion-formulation",
  ],
};

/** Affine la sélection en ligne avec des mots-clés propres au titre. */
function formationsEnLigne(categorie: string, titre: string) {
  const base = FORMATIONS_EN_LIGNE_PAR_CATEGORIE[categorie] ?? [];
  const mots = titre.toLocaleLowerCase("fa");
  const bonus: string[] = [];
  const ajouter = (slug: string, si: boolean) => {
    if (si && !base.includes(slug) && !bonus.includes(slug)) bonus.push(slug);
  };
  ajouter("online-sunscreen-spf-formulation", /آفتاب|SPF|UVA|UVB/.test(titre));
  ajouter("online-skin-brightening-formulation", /لک|روشن|ملانین/.test(titre));
  ajouter("online-exfoliating-peel-formulation", /پیلینگ|لایه‌برد|اسید/.test(titre));
  ajouter("online-facial-cleanser-formulation", /پاک‌کننده|شوینده|میسلار/.test(titre));
  ajouter("online-eye-contour-formulation", /دور چشم|چشم/.test(titre));
  ajouter("online-color-cosmetics-formulation", /میکاپ|رنگی|رژ/.test(titre));
  ajouter("online-deodorant-antiperspirant-formulation", /دئودورانت|ضدعرق|بهداشتی/.test(titre));
  return [...bonus, ...base]
    .map((slug) => FORMATIONS_EN_LIGNE.find((f) => f.slug === slug))
    .filter((f): f is NonNullable<typeof f> => Boolean(f))
    .slice(0, 2)
    .map((f) => ({ ...f, mots }));
}

export default function ArticleFormations({
  categorie,
  coursLie,
  titre,
}: {
  categorie: string;
  coursLie?: string;
  titre: string;
}) {
  const plan = COURS_VIDEO_PAR_CATEGORIE[categorie] ?? COURS_VIDEO_PAR_CATEGORIE["امولسیون‌ها و گالنیک"];
  const tousLesCours = lireCours();
  const slugsVideo = [coursLie, ...plan.slugs].filter((s): s is string => Boolean(s));
  const vus = new Set<string>();
  const video = slugsVideo
    .map((slug) => tousLesCours.find((c) => c.slug === slug))
    .filter((c): c is NonNullable<typeof c> => Boolean(c))
    .filter((c) => (vus.has(c.slug) ? false : (vus.add(c.slug), true)))
    .slice(0, 2);

  const enLigne = formationsEnLigne(categorie, titre);
  const ateliers = plan.ateliers
    .map((t) => ATELIERS.find((a) => a.titre === t))
    .filter((a): a is NonNullable<typeof a> => Boolean(a));

  return (
    <section className="af" aria-labelledby="af-titre">
      <header className="af__entete">
        <p className="eyebrow">ادامهٔ مسیر یادگیری</p>
        <h2 id="af-titre">آموزش‌های مرتبط با این مقاله</h2>
        <p>
          موضوع این مقاله در سه قالب آموزشی سایت به‌صورت گام‌به‌گام دنبال می‌شود. هر قالب را ببینید و
          برنامه‌اش را با زمان و سطح خودتان مقایسه کنید.
        </p>
      </header>

      <div className="af__grille">
        {video.length > 0 && (
          <div className="af__colonne">
            <h3 className="af__format">
              <Icon name="video" size={16} /> دورهٔ ویدیویی
            </h3>
            <ul>
              {video.map((c) => (
                <li key={c.slug}>
                  <Link href={`/video-cosmetic-formulation-courses/${urlSlugCours(c)}`} className="af__carte">
                    <span className="af__titre">{c.titre}</span>
                    <span className="af__meta">
                      {num(c.seances)} بخش · {num(c.dureeHeures)} ساعت · {toman(c.prix)}
                    </span>
                    <span className="af__lien">مشاهدهٔ برنامه ←</span>
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        )}

        {enLigne.length > 0 && (
          <div className="af__colonne">
            <h3 className="af__format">
              <Icon name="broadcast" size={16} /> دورهٔ آنلاین زنده
            </h3>
            <ul>
              {enLigne.map((f) => (
                <li key={f.slug}>
                  <Link href={cheminFormation(f.slug)} className="af__carte">
                    <span className="af__titre">{f.titre}</span>
                    <span className="af__meta">
                      {f.famille} · {num(f.dureeHeures)} ساعت · {toman(f.prix)}
                    </span>
                    <span className="af__lien">مشاهدهٔ برنامه ←</span>
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        )}

        {ateliers.length > 0 && (
          <div className="af__colonne">
            <h3 className="af__format">
              <Icon name="flask" size={16} /> کارگاه حضوری
            </h3>
            <ul>
              {ateliers.map((a) => (
                <li key={a.titre}>
                  <Link href="/in-person-cosmetic-formulation-workshops#themes" className="af__carte">
                    <span className="af__titre">{a.titre}</span>
                    <span className="af__meta">{a.objectif}</span>
                    <span className="af__lien">شرایط کارگاه ←</span>
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>

      <style>{`
        .af {
          margin-block-start: 44px;
          padding: clamp(20px, 3vw, 32px);
          background: var(--cream);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
        }
        .af__entete { max-inline-size: 70ch; margin-block-end: 20px; }
        .af__entete h2 { margin-block: 6px 8px; font-size: 1.3rem; }
        .af__entete p { margin: 0; color: var(--text-muted); line-height: 1.95; font-size: 0.94rem; }
        .af__grille {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 16px;
        }
        .af__colonne ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; }
        .af__format {
          display: flex;
          align-items: center;
          gap: 7px;
          margin: 0 0 10px;
          font-size: 0.82rem;
          font-weight: 800;
          color: var(--accent-text);
          letter-spacing: 0.01em;
        }
        .af__carte {
          display: grid;
          gap: 5px;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-s);
          padding: 14px 16px;
          color: inherit;
          text-decoration: none;
          block-size: 100%;
          transition: border-color 0.18s var(--ease-standard), transform 0.18s var(--ease-out-quint),
            box-shadow 0.18s var(--ease-out-quint);
        }
        .af__carte:hover {
          border-color: var(--forest-300);
          transform: translateY(-2px);
          box-shadow: var(--shadow);
        }
        .af__carte:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: -2px; }
        .af__titre { font-size: 0.9rem; font-weight: 700; line-height: 1.75; color: var(--heading); }
        .af__meta { font-size: 0.76rem; line-height: 1.75; color: var(--text-muted); }
        .af__lien { font-size: 0.76rem; font-weight: 700; color: var(--link); }
        @media (max-width: 900px) { .af__grille { grid-template-columns: 1fr; } }
        @media (prefers-reduced-motion: reduce) {
          .af__carte { transition: none; }
          .af__carte:hover { transform: none; }
        }
      `}</style>
    </section>
  );
}
