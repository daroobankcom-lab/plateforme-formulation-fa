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
      <section className="section section--tight">
        <div className="container" style={{ maxWidth: 820 }}>
          <p className="eyebrow">راهنما</p>
          <h1 style={{ fontSize: "2.25rem" }}>پرسش‌های متداول درباره دوره‌ها و کتاب‌ها</h1>
          <p className="lede">
            اگر پاسخ خود را اینجا پیدا نکردید، از <Link href="/contact">صفحه تماس</Link> با ما در میان بگذارید.
          </p>

          <div style={{ marginTop: 30, display: "grid", gap: 12 }}>
            {faq.map((f) => (
              <details key={f.q} className="faq-item">
                <summary>{f.q}</summary>
                <p>{f.a}</p>
              </details>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
