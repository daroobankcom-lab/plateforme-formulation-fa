import { lireFaq } from "@/lib/catalog";
import JsonLd from "@/components/JsonLd";
import { alternates } from "@/lib/seo";

export const dynamic = "force-dynamic";

export const metadata = {
  ...alternates("/faq"),
  title: "پرسش‌های متداول — کاسمتیک‌پرو",
  description: "پاسخ پرسش‌های پرتکرار درباره دوره‌ها، کتاب‌ها، گواهی‌نامه و خرید.",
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
      <section className="section section--tight">
        <div className="container" style={{ maxWidth: 820 }}>
          <p className="eyebrow">راهنما</p>
          <h1 style={{ fontSize: "2.25rem" }}>پرسش‌های متداول</h1>
          <p className="lede">
            اگر پاسخ خود را اینجا پیدا نکردید، از <a href="/contact">صفحه تماس</a> با ما در میان بگذارید.
          </p>

          <div style={{ marginTop: 30, display: "grid", gap: 12 }}>
            {faq.map((f) => (
              <details
                key={f.q}
                style={{
                  background: "var(--white)",
                  border: "1px solid var(--line)",
                  borderRadius: 12,
                  padding: "18px 22px",
                }}
              >
                <summary style={{ cursor: "pointer", fontWeight: 800, fontSize: "1.02rem" }}>{f.q}</summary>
                <p style={{ margin: "12px 0 0", lineHeight: 2.1, color: "var(--mut)" }}>{f.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
