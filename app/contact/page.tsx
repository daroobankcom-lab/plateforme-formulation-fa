import { envoyerMessage } from "./actions";
import JsonLd from "@/components/JsonLd";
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
      <section className="section section--tight">
        <div className="container" style={{ maxWidth: 720 }}>
          <p className="eyebrow">تماس با ما</p>
          <h1 style={{ fontSize: "2.25rem" }}>مشاوره و تماس درباره دوره‌های فرمولاسیون</h1>
          <p className="lede">
            برای انتخاب دوره، پرسش درباره کتاب‌های آموزشی یا درخواست همکاری، موضوع و پیام خود را
            از طریق فرم زیر بفرستید.
          </p>

          <form
            action={async (fd: FormData) => {
              "use server";
              await envoyerMessage(fd);
            }}
            style={{
              marginTop: 28,
              background: "var(--white)",
              border: "1px solid var(--line)",
              borderRadius: 16,
              padding: "30px 32px",
            }}
          >
            <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16 }}>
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
            <button className="btn btn--primary" type="submit">
              ارسال پیام
            </button>
            <p className="meta" style={{ marginTop: 12 }}>
              اطلاعات شما محرمانه می‌ماند و فقط برای پاسخ‌گویی استفاده می‌شود.
            </p>
          </form>

          <div className="grid grid--3" style={{ marginTop: 36 }}>
            {[
              { t: "مشاوره آموزشی", d: "برای انتخاب دوره یا کتاب، موضوع را در فرم بنویسید.", i: "📚" },
              { t: "ثبت‌نام گروهی", d: "درخواست خود و تعداد افراد را در پیام ذکر کنید.", i: "👥" },
              { t: "ارسال درخواست", d: "فرم برای ثبت پرسش شماست؛ زمان پاسخ‌گویی عمومی اعلام نشده است.", i: "💬" },
            ].map((x) => (
              <div key={x.t} className="card" style={{ padding: 22 }}>
                <div style={{ fontSize: "1.5rem", marginBottom: 8 }}>{x.i}</div>
                <strong style={{ display: "block", marginBottom: 4 }}>{x.t}</strong>
                <span className="meta">{x.d}</span>
              </div>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
