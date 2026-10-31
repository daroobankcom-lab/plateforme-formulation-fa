import Link from "next/link";
import Icon from "@/components/Icon";

/**
 * Bloc « responsable du site et des formations », en pied d'article.
 *
 * Une seule personne est présentée sur tout le site : Dr Aria Moradkhani,
 * pharmacien et responsable pédagogique. Sa photographie réelle est réutilisée
 * (`/public/images/auteur/dr-aria-moradkhani.jpg`), et le bloc rappelle les
 * trois formats d'enseignement proposés, avec un accès direct à chacun.
 */

const PHOTO = "/images/auteur/dr-aria-moradkhani.jpg";

const FORMATS = [
  {
    icone: "video" as const,
    titre: "دوره‌های ویدیویی",
    texte: "۳۱ دورهٔ پیش‌ضبط‌شده با برنامه، محاسبات و آزمون‌های پذیرش.",
    href: "/video-cosmetic-formulation-courses",
    cta: "دیدن کاتالوگ",
  },
  {
    icone: "broadcast" as const,
    titre: "دوره‌های آنلاین زنده",
    texte: "۲۰ دورهٔ تعاملی با پرسش و پاسخ مستقیم در همان جلسه.",
    href: "/online-cosmetic-formulation-courses",
    cta: "دیدن دوره‌ها",
  },
  {
    icone: "flask" as const,
    titre: "کارگاه‌های حضوری",
    texte: "ساخت محصول در آزمایشگاه، با تجهیزات و اصلاح فرمول کنار مدرس.",
    href: "/in-person-cosmetic-formulation-workshops",
    cta: "شرایط کارگاه",
  },
];

export default function ArticleOwner() {
  return (
    <section className="ao" aria-labelledby="ao-titre">
      <figure className="ao__photo">
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img
          src={PHOTO}
          alt="دکتر آریا مرادخانی، داروساز و مسئول آموزشی دوره‌های فرمولاسیون آرایشی و بهداشتی"
          width={960}
          height={1200}
          loading="lazy"
          decoding="async"
        />
        <figcaption>دکتر آریا مرادخانی — داروساز و مسئول آموزشی</figcaption>
      </figure>

      <div className="ao__corps">
        <p className="eyebrow">دربارهٔ مسئول سایت و دوره‌ها</p>
        <h2 id="ao-titre">دکتر آریا مرادخانی</h2>
        <p className="ao__role">داروساز، متخصص فرمولاسیون محصولات آرایشی و بهداشتی</p>

        <p className="ao__texte">
          این سایت و همهٔ آموزش‌های آن توسط دکتر آریا مرادخانی طراحی شده است؛ داروسازی که مسیر
          حرفه‌ای خود را از داروسازی آغاز کرد و به فرمولاسیون محصولات مراقبتی رسید. همین پیشینه
          باعث می‌شود آموزش بر پایهٔ محاسبه، اندازه‌گیری و آزمون بنا شود، نه بر توصیه‌های عمومی.
        </p>
        <p className="ao__texte">
          در این سایت سه نوع آموزش ارائه می‌شود: دوره‌های ویدیویی پیش‌ضبط‌شده، دوره‌های آنلاین زنده و
          کارگاه‌های حضوری. برنامهٔ هر دوره، سطح مورد نیاز و شرایط ثبت‌نام در صفحهٔ همان دوره آمده
          است و می‌توانید پیش از تصمیم‌گیری آن را ببینید.
        </p>

        <ul className="ao__formats">
          {FORMATS.map((f) => (
            <li key={f.titre}>
              <span className="ao__format-icone" aria-hidden="true">
                <Icon name={f.icone} size={17} />
              </span>
              <span className="ao__format-corps">
                <strong>{f.titre}</strong>
                <span>{f.texte}</span>
              </span>
              <Link href={f.href} className="ao__format-lien">
                {f.cta} ←
              </Link>
            </li>
          ))}
        </ul>

        <div className="ao__actions">
          <Link href="/contact" className="btn btn--primary btn--sm">
            پرسش پیش از ثبت‌نام
          </Link>
          <Link href="/about" className="btn btn--ghost btn--sm">
            دربارهٔ ما
          </Link>
        </div>
      </div>

      <style>{`
        .ao {
          margin-block-start: 44px;
          display: grid;
          grid-template-columns: minmax(0, 190px) minmax(0, 1fr);
          gap: clamp(20px, 3vw, 34px);
          align-items: start;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          padding: clamp(20px, 3vw, 32px);
          box-shadow: var(--shadow);
        }
        .ao__photo { margin: 0; }
        .ao__photo img {
          inline-size: 100%;
          block-size: auto;
          aspect-ratio: 4 / 5;
          object-fit: cover;
          object-position: 50% 20%;
          display: block;
          border-radius: var(--radius);
          outline: 1px solid oklch(0 0 0 / 0.1);
          outline-offset: -1px;
        }
        .ao__photo figcaption {
          margin-block-start: 8px;
          font-size: 0.72rem;
          line-height: 1.7;
          color: var(--text-muted);
          text-align: center;
        }
        .ao__corps h2 { margin-block: 4px 6px; font-size: clamp(1.2rem, 1rem + 0.7vw, 1.5rem); }
        .ao__role { margin: 0 0 14px; font-weight: 700; font-size: 0.9rem; color: var(--accent-text); }
        .ao__texte { margin: 0 0 12px; font-size: 0.94rem; line-height: 2.05; color: var(--text-muted); }
        .ao__formats {
          list-style: none;
          margin: 18px 0 0;
          padding: 16px 0 0;
          border-block-start: 1px solid var(--border);
          display: grid;
          gap: 10px;
        }
        .ao__formats li {
          display: flex;
          align-items: center;
          gap: 12px;
          flex-wrap: wrap;
        }
        .ao__format-icone {
          flex: none;
          inline-size: 34px;
          block-size: 34px;
          border-radius: 50%;
          display: grid;
          place-items: center;
          background: var(--forest-50);
          color: var(--forest-700);
        }
        .ao__format-corps { display: grid; gap: 2px; flex: 1 1 240px; min-inline-size: 0; }
        .ao__format-corps strong { font-size: 0.9rem; color: var(--heading); }
        .ao__format-corps span { font-size: 0.82rem; line-height: 1.8; color: var(--text-muted); }
        .ao__format-lien {
          font-size: 0.8rem;
          font-weight: 700;
          color: var(--link);
          white-space: nowrap;
        }
        .ao__format-lien:hover { color: var(--link-hover); }
        .ao__actions { display: flex; gap: 10px; flex-wrap: wrap; margin-block-start: 18px; }

        @media (max-width: 760px) {
          .ao { grid-template-columns: 1fr; }
          .ao__photo { max-inline-size: 190px; }
        }
      `}</style>
    </section>
  );
}
