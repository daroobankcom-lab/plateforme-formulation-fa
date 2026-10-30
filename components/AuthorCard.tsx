import Link from "next/link";
import Icon from "@/components/Icon";

/**
 * Bloc « auteur / responsable pédagogique » réutilisé sur les fiches livres.
 *
 * La photographie est la photo personnelle fournie par l'auteur
 * (`/public/images/auteur/dr-aria-moradkhani.jpg`, recadrée 4:5). Aucune image
 * de substitution n'est utilisée : si le fichier manquait, l'attribut `alt`
 * resterait seul et le bloc garderait sa mise en page.
 *
 * Composant serveur : les styles sont déclarés ici avec les tokens du projet
 * (pas de hex brut), en propriétés logiques pour le RTL.
 */
export default function AuthorCard() {
  return (
    <section className="author-card" aria-labelledby="author-card-titre">
      <figure className="author-card__figure">
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img
          src="/images/auteur/dr-aria-moradkhani.jpg"
          alt="دکتر آریا مرادخانی، داروساز و متخصص فرمولاسیون آرایشی و بهداشتی، در داروخانه"
          width={960}
          height={1200}
          loading="lazy"
          decoding="async"
        />
        <figcaption>دکتر آریا مرادخانی — داروساز و مدرس فرمولاسیون</figcaption>
      </figure>

      <div className="author-card__contenu">
        <p className="eyebrow">نویسنده و مسئول آموزشی</p>
        <h2 id="author-card-titre">دکتر آریا مرادخانی</h2>
        <p className="author-card__role">
          داروساز، متخصص فرمولاسیون محصولات آرایشی و بهداشتی
        </p>
        <div className="author-card__bio">
          <p>
            دکتر آریا مرادخانی دارای دکترای حرفه‌ای داروسازی (PharmD) از دانشگاه تهران است. مسیر
            حرفه‌ای او از داروسازی آغاز شد و به فرمولاسیون محصولات آرایشی و بهداشتی رسید؛ حوزه‌ای که
            در آن، دقت علمی داروساز با تجربهٔ ساخت محصول در آزمایشگاه پیوند می‌خورد.
          </p>
          <p>
            کتاب‌های این مجموعه از همین تجربه شکل گرفته‌اند: هر عنوان با پرسش‌های مشخص آغاز می‌شود،
            مبانی علمی را به زبان کاربردی توضیح می‌دهد و با فرمول‌ها، جدول‌ها و آزمون‌های قابل اجرا
            ادامه پیدا می‌کند. هدف این است که خواننده پس از مطالعه بتواند دربارهٔ انتخاب مواد،
            پایداری و ایمنی محصول تصمیم مستدل بگیرد، نه اینکه فقط فهرستی از مواد را حفظ کند.
          </p>
        </div>
        <ul className="author-card__creds">
          <li>
            <Icon name="award" size={17} />
            <span>دکترای حرفه‌ای داروسازی (PharmD)، دانشگاه تهران</span>
          </li>
          <li>
            <Icon name="flask" size={17} />
            <span>تخصص در توسعه، طراحی و بهینه‌سازی فرمولاسیون آرایشی و بهداشتی</span>
          </li>
          <li>
            <Icon name="infinity" size={17} />
            <span>تجربهٔ فرمولاسیون محصولات مراقبت پوست، مو، شوینده و محصولات بهداشتی</span>
          </li>
          <li>
            <Icon name="message-circle" size={17} />
            <span>آموزش تکنیک‌های فرمولاسیون در دوره‌ها، کارگاه‌ها و کتاب‌های تخصصی</span>
          </li>
        </ul>
        <div className="author-card__liens">
          <Link href="/in-person-cosmetic-formulation-workshops" className="link-more">
            کارگاه‌های حضوری فرمولاسیون <span aria-hidden="true">←</span>
          </Link>
          <Link href="/about" className="author-card__lien-secondaire">
            دربارهٔ کاسمتیک‌پرو
          </Link>
        </div>
      </div>

      <style>{`
        .author-card {
          display: grid;
          grid-template-columns: minmax(0, 0.62fr) minmax(0, 1.38fr);
          gap: clamp(24px, 4vw, 48px);
          align-items: start;
          padding: clamp(24px, 3.4vw, 38px);
          background: var(--surface);
          border: 1px solid var(--border);
          border-radius: var(--radius-l);
          box-shadow: var(--shadow);
        }
        .author-card__figure { margin: 0; }
        .author-card__figure img {
          display: block;
          inline-size: 100%;
          block-size: auto;
          aspect-ratio: 4 / 5;
          object-fit: cover;
          border-radius: var(--radius);
          border: 1px solid var(--border-strong);
          box-shadow: var(--shadow-l);
        }
        .author-card__figure figcaption {
          margin-block-start: 10px;
          font-size: 0.82rem;
          line-height: 1.9;
          color: var(--text-muted);
          text-align: center;
        }
        .author-card__contenu h2 {
          margin: 0 0 6px;
          font-size: clamp(1.4rem, 1rem + 1.2vw, 1.75rem);
        }
        .author-card__role {
          margin: 0 0 16px;
          color: var(--accent-text);
          font-weight: 700;
          font-size: 0.95rem;
        }
        .author-card__bio p {
          margin: 0 0 12px;
          color: var(--text-muted);
          font-size: 0.97rem;
          line-height: 2.1;
        }
        .author-card__creds {
          list-style: none;
          margin: 18px 0 0;
          padding: 18px 0 0;
          border-block-start: 1px solid var(--border);
          display: grid;
          gap: 10px;
        }
        .author-card__creds li {
          display: flex;
          gap: 10px;
          align-items: flex-start;
          font-size: 0.9rem;
          line-height: 1.9;
          color: var(--text-muted);
        }
        .author-card__creds li :global(svg) {
          flex: none;
          margin-block-start: 4px;
          color: var(--forest-500);
        }
        .author-card__liens {
          display: flex;
          flex-wrap: wrap;
          align-items: center;
          gap: 10px 22px;
          margin-block-start: 20px;
        }
        .author-card__lien-secondaire {
          font-size: 0.88rem;
          font-weight: 700;
          color: var(--text-muted);
          text-decoration: underline;
          text-decoration-color: var(--border-strong);
          text-underline-offset: 3px;
        }
        .author-card__lien-secondaire:hover {
          color: var(--link);
          text-decoration-color: var(--accent);
        }
        @media (max-width: 860px) {
          .author-card { grid-template-columns: 1fr; }
          .author-card__figure { max-inline-size: 320px; }
        }
      `}</style>
    </section>
  );
}
