import { envoyerMessage } from "./actions";
import JsonLd from "@/components/JsonLd";
import Icon from "@/components/Icon";
import { alternates, SITE_URL } from "@/lib/seo";

export const metadata = {
  ...alternates("/contact"),
  title: "تماس با ما — کاسمتیک‌پرو",
  description:
    "سؤال، مشاوره یا پیشنهاد خود را با تیم کاسمتیک‌پرو در میان بگذارید؛ پاسخ ما معمولاً در کمتر از ۲۴ ساعت کاری ارسال می‌شود.",
};

export default function ContactPage() {
  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "ContactPage",
          name: "تماس با کاسمتیک‌پرو",
          description: "سؤال، مشاوره یا پیشنهاد خود را با تیم کاسمتیک‌پرو در میان بگذارید.",
          url: new URL("/contact", SITE_URL).toString(),
          inLanguage: "fa-IR",
          publisher: { "@type": "Organization", name: "کاسمتیک‌پرو", url: SITE_URL },
        }}
      />
      <section className="page-hero">
        <div className="container" style={{ maxWidth: 760 }}>
          <p className="eyebrow">تماس با ما</p>
          <h1 style={{ marginBottom: 10 }}>گفت‌وگو کنیم</h1>
          <p className="lede">
            برای مشاوره آموزشی، ثبت‌نام گروهی یا هر پرسشی، پیام خود را بفرستید؛
            در اولین فرصت پاسخ می‌دهیم.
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
              { t: "ایمیل", d: "info@cosmetique-pro.example", i: "mail" as const },
              { t: "ساعات پاسخ‌گویی", d: "شنبه تا پنجشنبه، ۹ تا ۱۷", i: "clock" as const },
              { t: "پشتیبانی آموزشی", d: "پاسخ در کمتر از ۲۴ ساعت", i: "shield-check" as const },
            ].map((x) => (
              <div key={x.t} className="feature-card" style={{ padding: 22 }}>
                <span className="feature-icon" aria-hidden="true" style={{ marginBlockEnd: 10 }}>
                  <Icon name={x.i} size={20} />
                </span>
                <strong style={{ display: "block", marginBottom: 3, fontSize: "0.98rem" }}>{x.t}</strong>
                <span className="meta" style={x.t === "ایمیل" ? { direction: "ltr", unicodeBidi: "plaintext" } : undefined}>{x.d}</span>
              </div>
            ))}
          </div>
          <style>{`@media (max-width: 640px){ .contact-grid { grid-template-columns: 1fr !important } }`}</style>
        </div>
      </section>
    </main>
  );
}
