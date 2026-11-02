import JsonLd from "@/components/JsonLd";
import Icon from "@/components/Icon";
import FormulaireContact from "@/components/FormulaireContact";
import { CONTACT } from "@/lib/contact-info";
import { alternates, SITE_URL } from "@/lib/seo";

export const metadata = {
  ...alternates("/contact"),
  title: "تماس و مشاوره دوره فرمولاسیون | کاسمتیک‌پرو",
  description:
    "شمارهٔ تماس دفتر و همراه، تلگرام و واتساپ کاسمتیک‌پرو، نشانی دفتر روی نقشه و فرم تماس برای پرسش دربارهٔ دوره‌ها، کتاب‌ها و کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی.",
};

export default function ContactPage() {
  const siteUrl = SITE_URL;
  const adresseTexte = `${CONTACT.adresse.ligne1}، ${CONTACT.adresse.ligne2}`;

  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@graph": [
            {
              "@type": "ContactPage",
              "@id": `${siteUrl}/contact#page`,
              name: "تماس و مشاوره کاسمتیک‌پرو",
              url: new URL("/contact", SITE_URL).toString(),
              inLanguage: "fa-IR",
              description:
                "راه‌های تماس با کاسمتیک‌پرو: تلفن دفتر، همراه، تلگرام، واتساپ، نشانی و فرم تماس.",
              about: { "@id": `${siteUrl}/#organization` },
            },
            {
              "@type": "Organization",
              "@id": `${siteUrl}/#organization`,
              name: "کاسمتیک‌پرو",
              url: siteUrl,
              telephone: CONTACT.bureau.tel,
              address: {
                "@type": "PostalAddress",
                streetAddress: adresseTexte,
                addressLocality: CONTACT.adresse.ville,
                addressCountry: CONTACT.adresse.pays,
              },
              geo: {
                "@type": "GeoCoordinates",
                latitude: CONTACT.geo.lat,
                longitude: CONTACT.geo.lng,
              },
              sameAs: [CONTACT.telegram.url, CONTACT.whatsapp.url],
              contactPoint: [
                {
                  "@type": "ContactPoint",
                  telephone: CONTACT.bureau.tel,
                  contactType: "پشتیبانی دفتر",
                  areaServed: "IR",
                  availableLanguage: ["fa"],
                },
                ...CONTACT.mobiles.map((m) => ({
                  "@type": "ContactPoint",
                  telephone: m.tel,
                  contactType: "پشتیبانی آموزشی",
                  areaServed: "IR",
                  availableLanguage: ["fa"],
                })),
              ],
            },
          ],
        }}
      />

      {/* ------------------------------------------------------------------ */}
      {/* سربرگ — سه دکمهٔ تماس فوری                                         */}
      {/* ------------------------------------------------------------------ */}
      <section className="page-hero ct-hero">
        <div className="container page-hero__row">
          <div>
            <p className="eyebrow">تماس با ما</p>
            <h1>مشاوره و تماس دربارهٔ دوره‌های فرمولاسیون</h1>
            <p className="lede">
              برای انتخاب دوره، خرید کتاب، هماهنگی کارگاه حضوری یا همکاری آموزشی، از هر کدام از
              راه‌های زیر پیام بدهید. فرم تماس هم پیام شما را مستقیم در پنل مدیریت ثبت می‌کند.
            </p>
          </div>

          <div className="ct-hero__actions">
            <a className="btn btn--primary" href={`tel:${CONTACT.bureau.tel}`}>
              <Icon name="phone" size={17} />
              {CONTACT.bureau.affichage}
            </a>
            <a
              className="btn btn--ghost"
              href={CONTACT.telegram.url}
              target="_blank"
              rel="noopener noreferrer"
            >
              <Icon name="telegram" size={17} />
              تلگرام
            </a>
            <a
              className="btn btn--ghost"
              href={CONTACT.whatsapp.url}
              target="_blank"
              rel="noopener noreferrer"
            >
              <Icon name="whatsapp" size={17} />
              واتساپ
            </a>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* ۰۱ — کانال‌های تماس                                                */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--tight ct-canaux-section" aria-labelledby="ct-canaux-titre">
        <div className="container">
          <div className="section-head ct-head">
            <div>
              <p className="eyebrow">۰۱ — راه‌های ارتباطی</p>
              <h2 id="ct-canaux-titre">سریع‌ترین راه تماس</h2>
            </div>
          </div>

          <div className="ct-canaux">
            {/* تلفن */}
            <article className="ct-canal">
              <span className="ct-canal__icone" aria-hidden="true">
                <Icon name="phone" size={20} />
              </span>
              <h3>تلفن</h3>
              <ul className="ct-canal__lignes">
                <li>
                  <span className="ct-canal__role">{CONTACT.bureau.etiquette}</span>
                  <a href={`tel:${CONTACT.bureau.tel}`} className="ct-num" dir="ltr">
                    {CONTACT.bureau.affichage}
                  </a>
                </li>
                {CONTACT.mobiles.map((m) => (
                  <li key={m.tel}>
                    <span className="ct-canal__role">همراه</span>
                    <a href={`tel:${m.tel}`} className="ct-num" dir="ltr">
                      {m.affichage}
                    </a>
                  </li>
                ))}
              </ul>
            </article>

            {/* تلگرام */}
            <article className="ct-canal ct-canal--messagerie">
              <span className="ct-canal__icone" aria-hidden="true">
                <Icon name="telegram" size={20} />
              </span>
              <h3>تلگرام</h3>
              <p className="ct-canal__texte">
                پرسش‌های کوتاه، هماهنگی زمان تماس و پیگیری سریع؛ با همان حساب تلگرام در دسترس است.
              </p>
              <span className="ct-canal__handle" dir="ltr">
                {CONTACT.telegram.handle}
              </span>
              <a
                className="btn btn--primary btn--block ct-canal__btn"
                href={CONTACT.telegram.url}
                target="_blank"
                rel="noopener noreferrer"
              >
                <Icon name="telegram" size={17} />
                گفت‌وگو در تلگرام
              </a>
            </article>

            {/* واتساپ */}
            <article className="ct-canal ct-canal--messagerie">
              <span className="ct-canal__icone" aria-hidden="true">
                <Icon name="whatsapp" size={20} />
              </span>
              <h3>واتساپ</h3>
              <p className="ct-canal__texte">
                ارسال پیام، عکس فرمول یا فایل؛ مناسب پرسش‌های فنی کوتاه و ارسال مستندات سفارش.
              </p>
              <span className="ct-canal__handle">بدون نیاز به ذخیرهٔ شماره</span>
              <a
                className="btn btn--gold btn--block ct-canal__btn"
                href={CONTACT.whatsapp.url}
                target="_blank"
                rel="noopener noreferrer"
              >
                <Icon name="whatsapp" size={17} />
                گفت‌وگو در واتساپ
              </a>
            </article>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* ۰۲ — فرم + نشانی و نقشه                                            */}
      {/* ------------------------------------------------------------------ */}
      <section className="section ct-echange" aria-labelledby="ct-echange-titre">
        <div className="container">
          <div className="section-head ct-head">
            <div>
              <p className="eyebrow">۰۲ — پیام یا حضور</p>
              <h2 id="ct-echange-titre">پیام بفرستید یا به دفتر بیایید</h2>
              <p className="lede">
                فرم را پر کنید تا پیام در پنل مدیریت ثبت شود، یا نشانی دفتر را برای مراجعهٔ حضوری
                ببینید.
              </p>
            </div>
          </div>

          <div className="ct-echange__grille">
            <div className="ct-formulaire">
              <h3 className="ct-sous-titre">
                <Icon name="message-circle" size={18} />
                فرم تماس
              </h3>
              <FormulaireContact />
            </div>

            <aside className="ct-adresse" aria-labelledby="ct-adresse-titre">
              <h3 className="ct-sous-titre" id="ct-adresse-titre">
                <Icon name="map-pin" size={18} />
                نشانی و نقشه
              </h3>

              <p className="ct-adresse__texte">
                {CONTACT.adresse.ligne1}
                <br />
                {CONTACT.adresse.ligne2}
              </p>

              <div className="ct-carte">
                <iframe
                  src={CONTACT.mapEmbedUrl}
                  title="نقشهٔ موقعیت دفتر کاسمتیک‌پرو روی گوگل مپ"
                  loading="lazy"
                  referrerPolicy="no-referrer-when-downgrade"
                  allowFullScreen
                />
              </div>

              <div className="ct-carte__pied">
                <span className="ct-carte__code" dir="ltr">
                  {CONTACT.adresse.code}
                </span>
                <a
                  className="btn btn--ghost btn--sm"
                  href={CONTACT.itineraireUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  <Icon name="navigation" size={15} />
                  مسیریابی
                </a>
              </div>

              <p className="ct-adresse__note">
                <Icon name="telegram" size={15} />
                اگر پیش از مراجعه می‌خواهید زمان حضور را هماهنگ کنید، در تلگرام یا واتساپ پیام
                بدهید.
              </p>
            </aside>
          </div>
        </div>
      </section>

      {/* ------------------------------------------------------------------ */}
      {/* ۰۳ — چه بنویسیم                                                    */}
      {/* ------------------------------------------------------------------ */}
      <section className="section section--cream ct-conseils" aria-labelledby="ct-conseils-titre">
        <div className="container">
          <div className="section-head ct-head">
            <div>
              <p className="eyebrow">۰۳ — پیش از ارسال</p>
              <h2 id="ct-conseils-titre">چه بنویسیم تا پاسخ دقیق بگیریم؟</h2>
            </div>
          </div>

          <ol className="ct-conseils__liste">
            {[
              {
                t: "دوره یا کتاب موردنظر",
                d: "نام دوره یا کتاب، سطح اعلام‌شده و هدفی که دنبال می‌کنید را بنویسید تا پیشنهاد دقیق‌تری بگیرید.",
              },
              {
                t: "وضعیت فعلی شما",
                d: "دانشجو، فرمولاتور تازه‌کار یا فعال در تولید؛ همین یک جمله مسیر پاسخ را مشخص می‌کند.",
              },
              {
                t: "پیگیری سفارش",
                d: "شمارهٔ سفارش یا نام محصول را ذکر کنید تا بررسی سریع‌تر انجام شود.",
              },
            ].map((item, index) => (
              <li key={item.t}>
                <span className="ct-conseils__n" aria-hidden="true">
                  {new Intl.NumberFormat("fa-IR").format(index + 1)}
                </span>
                <div>
                  <strong>{item.t}</strong>
                  <p>{item.d}</p>
                </div>
              </li>
            ))}
          </ol>
        </div>
      </section>
    </main>
  );
}
