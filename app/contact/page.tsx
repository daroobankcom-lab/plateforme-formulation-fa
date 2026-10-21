import { envoyerMessage } from "./actions";
import JsonLd from "@/components/JsonLd";
import Icon from "@/components/Icon";
import { alternates, SITE_URL } from "@/lib/seo";

export const metadata = {
  ...alternates("/contact"),
  title: "تماس و مشاوره دوره فرمولاسیون | کاسمتیک‌پرو",
  description:
    "برای پرسش درباره دوره‌های فرمولاسیون آرایشی و بهداشتی، کتاب‌های دیجیتال یا همکاری آموزشی، پیام خود را از طریق فرم تماس ارسال کنید.",
};

export default function ContactPage() {
  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "ContactPage",
          name: "تماس و مشاوره کاسمتیک‌پرو",
          description: "برای پرسش درباره دوره‌ها، کتاب‌های دیجیتال یا همکاری آموزشی، از فرم تماس استفاده کنید.",
          url: new URL("/contact", SITE_URL).toString(),
          inLanguage: "fa-IR",
          publisher: { "@type": "Organization", name: "کاسمتیک‌پرو", url: SITE_URL },
        }}
      />
      <section className="page-hero">
        <div className="container" style={{ maxWidth: 760 }}>
          <p className="eyebrow">تماس با ما</p>
          <h1 style={{ marginBottom: 10 }}>مشاوره و تماس درباره دوره‌های فرمولاسیون</h1>
          <p className="lede">
            برای انتخاب دوره، پرسش درباره کتاب‌های آموزشی یا درخواست همکاری، موضوع و پیام خود را
            از طریق فرم زیر بفرستید.
          </p>
        </div>
      </section>

      <section className="section section--tight" style={{ paddingTop: "clamp(28px,4vw,44px)" }}>
        <div className="container" style={{ maxWidth: 760 }}>
          <form
            action={async (fd: FormData) => {
              "use server";
              await envoyerMessage(fd);
            }}
            className="panel panel--l"
          >
            <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16 }} className="contact-grid">
              <label className="field">
                <span>نام و نام خانوادگی *</span>
                <input type="text" name="name" required placeholder="مثال: سارا محمدی" />
              </label>
              <label className="field">
                <span>ایمیل *</span>
                <input type="email" name="email" required placeholder="you@example.com" dir="ltr" />
              </label>
            </div>
            <label className="field">
              <span>موضوع</span>
              <input type="text" name="sujet" placeholder="مثلاً: مشاوره انتخاب دوره" />
            </label>
            <label className="field">
              <span>پیام شما *</span>
              <textarea name="texte" required placeholder="پیام خود را بنویسید…" style={{ minHeight: 150 }} />
            </label>
            <button className="btn btn--primary btn--lg" type="submit">
              <Icon name="message-circle" size={18} />
              ارسال پیام
            </button>
            <p className="meta" style={{ margin: "12px 0 0", display: "flex", alignItems: "center", gap: 7 }}>
              <Icon name="lock" size={14} style={{ color: "var(--accent-text)", flex: "none" }} />
              اطلاعات شما محرمانه می‌ماند و فقط برای پاسخ‌گویی استفاده می‌شود.
            </p>
          </form>

          <div className="grid grid--3" style={{ marginTop: "clamp(24px,3vw,32px)" }}>
            {[
              { t: "مشاوره آموزشی", d: "برای انتخاب دوره یا کتاب، موضوع را در فرم بنویسید.", i: "book" as const },
              { t: "ثبت‌نام گروهی", d: "درخواست خود و تعداد افراد را در پیام ذکر کنید.", i: "users" as const },
              { t: "ارسال درخواست", d: "فرم برای ثبت پرسش شماست؛ زمان پاسخ‌گویی عمومی اعلام نشده است.", i: "message-circle" as const },
            ].map((x) => (
              <div key={x.t} className="feature-card" style={{ padding: 22 }}>
                <span className="feature-icon" aria-hidden="true" style={{ marginBlockEnd: 10 }}>
                  <Icon name={x.i} size={20} />
                </span>
                <strong style={{ display: "block", marginBottom: 3, fontSize: "0.98rem" }}>{x.t}</strong>
                <span className="meta">{x.d}</span>
              </div>
            ))}
          </div>
          <style>{`@media (max-width: 640px){ .contact-grid { grid-template-columns: 1fr !important } }`}</style>
        </div>
      </section>
    </main>
  );
}
