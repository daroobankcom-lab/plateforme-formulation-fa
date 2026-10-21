import { lireFaq } from "@/lib/catalog";
import JsonLd from "@/components/JsonLd";
import { alternates } from "@/lib/seo";
import Link from "next/link";

export const dynamic = "force-dynamic";

export const metadata = {
  ...alternates("/faq"),
  title: "پرسش‌های متداول دوره و کتاب فرمولاسیون | کاسمتیک‌پرو",
  description: "پاسخ پرسش‌های رایج درباره دوره‌های فرمولاسیون آرایشی، کلاس آنلاین، کتاب‌های PDF، پیش‌نیازها، دسترسی و پشتیبانی آموزشی.",
};

export default function FaqPage() {
  const faq = lireFaq();

  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "FAQPage",
          mainEntity: faq.map(({ q, a }) => ({
            "@type": "Question",
            name: q,
            acceptedAnswer: { "@type": "Answer", text: a },
          })),
        }}
      />
      <section className="page-hero">
        <div className="container" style={{ maxWidth: 860 }}>
          <p className="eyebrow">راهنما</p>
          <h1 style={{ marginBottom: 10 }}>پرسش‌های متداول درباره دوره‌ها و کتاب‌ها</h1>
          <p className="lede">
            اگر پاسخ خود را اینجا پیدا نکردید، از <Link href="/contact">صفحه تماس</Link> با ما در میان بگذارید.
          </p>
        </div>
      </section>

      <section className="section" style={{ paddingTop: "clamp(28px,4vw,40px)" }}>
        <div className="container" style={{ maxWidth: 860 }}>
          <div className="faq-grid">
            {faq.map((f) => (
              <details key={f.q} className="faq-item">
                <summary>{f.q}</summary>
                <p>{f.a}</p>
              </details>
            ))}
          </div>

          <div className="notice" style={{ marginTop: 28, display: "flex", justifyContent: "space-between", alignItems: "center", gap: 16, flexWrap: "wrap" }}>
            <span>سؤال شما در این فهرست نبود؟ تیم آموزشی معمولاً در کمتر از یک روز کاری پاسخ می‌دهد.</span>
            <Link href="/contact" className="btn btn--primary btn--sm">ارسال پیام</Link>
          </div>
        </div>
      </section>
    </main>
  );
}
