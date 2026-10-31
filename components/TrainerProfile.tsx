import TrainerPortrait from "@/components/TrainerPortrait";
import Icon from "@/components/Icon";

/**
 * Bloc « formateur » des formations en ligne.
 *
 * Rendu à l'identique en bas de la page programme **et** de chacune des vingt
 * pages de formation : un seul composant, donc un seul contenu à maintenir.
 * La photographie est celle du formateur (IMG_3172), recadrée en 4:5 et
 * optimisée dans `public/images/formations-en-ligne/`. Aucune autre personne
 * n'est représentée.
 */

const PHOTO = "/images/formations-en-ligne/dr-aria-moradkhani.jpg";

const CREDENTIALS = [
  { icone: "award" as const, texte: "دکترای حرفه‌ای داروسازی (PharmD)، دانشگاه تهران" },
  { icone: "flask" as const, texte: "تخصص در فرمولاسیون محصولات آرایشی و بهداشتی" },
  { icone: "infinity" as const, texte: "تجربه در توسعه و بهینه‌سازی فرمولاسیون پوست، مو و شوینده" },
  { icone: "broadcast" as const, texte: "طراحی و تدریس دوره‌های آنلاین فرمولاسیون و کنترل کیفیت" },
  { icone: "message-circle" as const, texte: "پاسخ به پرسش‌های فنی شرکت‌کنندگان در طول هر دوره" },
];

export default function TrainerProfile({
  variant = "page",
}: {
  /**
   * `page`      : bloc de la page programme (mise en page large, inchangée).
   * `formation` : bloc des pages de formation — portrait plus petit, encadré,
   *               texte à côté. Contenu identique, seule la présentation change.
   */
  variant?: "page" | "formation";
}) {
  const variante = variant === "formation" ? " ol-trainer--compact" : "";

  return (
    <section id="formateur" className="section section--cream ol-trainer-section" style={{ scrollMarginTop: 90 }}>
      <div className="container">
        <div className={`ol-trainer${variante}`}>
          <TrainerPortrait
            photo={PHOTO}
            alt="دکتر آریا مرادخانی، داروساز و مدرس دوره‌های آنلاین فرمولاسیون آرایشی و بهداشتی"
          />

          <div>
            <p className="eyebrow">مدرس دوره‌ها</p>
            <h2 style={{ marginBlockStart: 0 }}>دکتر آریا مرادخانی</h2>
            <p className="ol-trainer__role">
              داروساز، متخصص فرمولاسیون آرایشی و بهداشتی — مدرس تمام دوره‌های آنلاین این بخش
            </p>

            <div className="prose ol-trainer__bio">
              <p>
                تمام دوره‌های آنلاین فرمولاسیون آرایشی و بهداشتی این بخش توسط دکتر آریا مرادخانی
                تدریس می‌شود؛ داروسازی که مسیر حرفه‌ای خود را از داروسازی آغاز کرد و به فرمولاسیون
                محصولات مراقبتی رسید. همین پیشینه باعث می‌شود آموزش او بر پایهٔ داده، محاسبه و
                اندازه‌گیری بنا شود، نه بر توصیه‌های عمومی.
              </p>
              <p>
                تمرکز حرفه‌ای او طراحی، توسعه و بهینه‌سازی فرمولاسیون‌های آرایشی و بهداشتی است؛ از
                امولسیون‌ها و محصولات شوینده تا سرم‌ها، ضدآفتاب‌ها، محصولات مو و سامانه‌های
                نگهدارنده. در دوره‌ها، همین تجربه به شکل تصمیم‌های مشخص منتقل می‌شود: چرا یک
                امولسیفایر انتخاب می‌شود، pH چگونه تعیین می‌گردد و یک فرمول شکست‌خورده از کجا باید
                اصلاح شود.
              </p>
              <p>
                شیوهٔ تدریس بر حل مسئله استوار است: هر جلسه یک پرسش فرمولی واقعی را باز می‌کند و
                با محاسبه، انتخاب مواد و معیار ارزیابی به پاسخ می‌رسد. شرکت‌کننده در پایان دوره
                باید بتواند فرمول را بخواند، دربارهٔ اجزای آن استدلال کند و نتیجهٔ ساخت را با
                اندازه‌گیری بسنجد.
              </p>
            </div>

            <ul className="ol-credentials">
              {CREDENTIALS.map((item) => (
                <li key={item.texte}>
                  <Icon name={item.icone} size={17} />
                  <span>{item.texte}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>
    </section>
  );
}
