import { envoyerMessage } from "./actions";
import JsonLd from "@/components/JsonLd";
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
      <section className="section section--tight">
        <div className="container" style={{ maxWidth: 720 }}>
          <p className="eyebrow">تماس با ما</p>
          <h1 style={{ fontSize: "2.25rem" }}>گفت‌وگو کنیم</h1>
          <p className="lede">
            برای مشاوره آموزشی، ثبت‌نام گروهی یا هر پرسشی، پیام خود را بفرستید؛
            در اولین فرصت پاسخ می‌دهیم.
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
              { t: "ایمیل", d: "info@cosmetique-pro.example", i: "✉️" },
              { t: "ساعات پاسخ‌گویی", d: "شنبه تا پنجشنبه، ۹ تا ۱۷", i: "🕘" },
              { t: "پشتیبانی آموزشی", d: "پاسخ در کمتر از ۲۴ ساعت", i: "💬" },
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
