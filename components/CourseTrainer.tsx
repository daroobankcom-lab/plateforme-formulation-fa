import Icon from "@/components/Icon";

/**
 * Bloc « formateur » des 31 formations vidéo.
 *
 * Même personne, même propos sur la page catalogue et sur chaque fiche : le
 * bloc est défini une seule fois et rendu aux deux endroits (`compact` pour le
 * bas de fiche, format large pour la page catalogue). La photographie est
 * celle fournie par le formateur, recadrée en 4:5 et optimisée.
 */

const PHOTO = "/images/courses/trainer-dr-aria-moradkhani.jpg";

const CREDENTIALS = [
  { icone: "award" as const, texte: "دکترای حرفه‌ای داروسازی (PharmD)، دانشگاه تهران" },
  { icone: "flask" as const, texte: "تخصص در فرمولاسیون محصولات آرایشی و بهداشتی" },
  { icone: "video" as const, texte: "طراحی و تدریس هر ۳۱ دورهٔ ویدیویی این کاتالوگ" },
  { icone: "infinity" as const, texte: "تجربهٔ توسعه و بهینه‌سازی فرمولاسیون پوست، مو و شوینده" },
  { icone: "message-circle" as const, texte: "پاسخ به پرسش‌های فنی شرکت‌کنندگان در طول هر دوره" },
];

export default function CourseTrainer({ variant = "page" }: { variant?: "page" | "compact" }) {
  return (
    <div className={`ct${variant === "compact" ? " ct--compact" : ""}`}>
      <figure className="ct-portrait">
        <div className="ct-portrait__frame">
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img
            src={PHOTO}
            alt="دکتر آریا مرادخانی، داروساز و مدرس ۳۱ دورهٔ ویدیویی فرمولاسیون آرایشی و بهداشتی"
            width={900}
            height={1125}
            loading="lazy"
            decoding="async"
          />
        </div>
        <figcaption>دکتر آریا مرادخانی — داروساز، متخصص فرمولاسیون آرایشی و بهداشتی</figcaption>
      </figure>

      <div className="ct-corps">
        <p className="eyebrow" style={{ marginBlockEnd: 6 }}>مدرس مسئول این دوره‌ها</p>
        <h2 className="ct-nom">دکتر آریا مرادخانی</h2>
        <p className="ct-role">
          داروساز، متخصص فرمولاسیون آرایشی و بهداشتی — مدرس هر ۳۱ دورهٔ ویدیویی این کاتالوگ
        </p>

        <div className="prose ct-bio">
          <p>
            تمام ۳۱ دورهٔ ویدیویی این بخش را یک نفر طراحی و تدریس کرده است: دکتر آریا مرادخانی،
            داروسازی که مسیر حرفه‌ای خود را از داروسازی آغاز کرد و به فرمولاسیون محصولات مراقبتی
            رسید. همین پیشینه باعث می‌شود آموزش بر پایهٔ داده، محاسبه و اندازه‌گیری بنا شود، نه بر
            توصیه‌های عمومی.
          </p>
          <p>
            تمرکز حرفه‌ای او طراحی، توسعه و بهینه‌سازی فرمولاسیون است؛ از امولسیون‌ها، ژل‌ها و
            محصولات شوینده تا سرم‌ها، ضدآفتاب‌ها، محصولات مو و سامانه‌های نگهدارنده. در هر دوره،
            همین تجربه به تصمیم‌های مشخص ترجمه می‌شود: چرا یک امولسیفایر انتخاب می‌شود، pH چگونه
            تعیین می‌گردد، نسبت فازها از کجا می‌آید و یک فرمول شکست‌خورده از کجا باید اصلاح شود.
          </p>
        </div>

        <ul className="ct-credentials">
          {CREDENTIALS.map((item) => (
            <li key={item.texte}>
              <Icon name={item.icone} size={17} />
              <span>{item.texte}</span>
            </li>
          ))}
        </ul>
      </div>

      <style>{`
        .ct {
          display: grid;
          grid-template-columns: minmax(0, 0.72fr) minmax(0, 1.28fr);
          gap: clamp(24px, 4vw, 52px);
          align-items: start;
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          padding: clamp(22px, 3.2vw, 38px);
          box-shadow: var(--shadow);
        }
        .ct-portrait { margin: 0; max-inline-size: 100%; }
        .ct-portrait__frame {
          position: relative;
          aspect-ratio: 4 / 5;
          border-radius: var(--radius);
          overflow: hidden;
          background: var(--forest-900);
          box-shadow: inset 0 0 0 1px oklch(0 0 0 / 0.1);
        }
        .ct-portrait__frame img {
          inline-size: 100%;
          block-size: 100%;
          object-fit: cover;
          object-position: 50% 22%;
          display: block;
        }
        .ct-portrait figcaption {
          margin-block-start: 10px;
          font-size: 0.74rem;
          line-height: 1.7;
          color: var(--text-muted);
          text-align: center;
        }
        .ct-nom { margin: 0 0 8px; font-size: clamp(1.25rem, 1rem + 0.8vw, 1.6rem); }
        .ct-role {
          color: var(--accent-text);
          font-weight: 700;
          font-size: 0.92rem;
          line-height: 1.85;
          margin: 0 0 16px;
        }
        .ct-bio { max-inline-size: none; font-size: 0.96rem; line-height: 2.05; }
        .ct-bio p { color: var(--text-muted); }
        .ct-bio p:last-child { margin-block-end: 0; }
        .ct-credentials {
          list-style: none;
          margin: 20px 0 0;
          padding: 18px 0 0;
          border-block-start: 1px solid var(--border);
          display: grid;
          gap: 10px;
        }
        .ct-credentials li {
          display: flex;
          gap: 10px;
          align-items: flex-start;
          font-size: 0.88rem;
          line-height: 1.85;
          color: var(--text-muted);
        }
        .ct-credentials svg { flex: none; margin-block-start: 4px; color: var(--forest-500); }

        .ct--compact {
          grid-template-columns: minmax(0, 190px) minmax(0, 1fr);
          gap: clamp(20px, 3vw, 34px);
          box-shadow: none;
          background: transparent;
          border: 0;
          border-block-start: 1px solid var(--border);
          border-radius: 0;
          padding: clamp(22px, 3vw, 34px) 0 0;
        }
        .ct--compact .ct-portrait { max-inline-size: 190px; }
        .ct--compact .ct-bio { font-size: 0.93rem; }
        .ct--compact .ct-credentials { margin-block-start: 14px; padding-block-start: 14px; gap: 8px; }
        .ct--compact .ct-credentials li { font-size: 0.83rem; }

        @media (max-width: 820px) {
          .ct,
          .ct--compact { grid-template-columns: 1fr; }
          .ct-portrait,
          .ct--compact .ct-portrait { max-inline-size: 200px; }
        }
      `}</style>
    </div>
  );
}
