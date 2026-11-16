import type { Metadata } from "next";
import "@fontsource/vazirmatn/400.css";
import "@fontsource/vazirmatn/500.css";
import "@fontsource/vazirmatn/600.css";
import "@fontsource/vazirmatn/700.css";
import "@fontsource/vazirmatn/800.css";
import "@fontsource/vazirmatn/900.css";
import "./globals.css";
import Header from "@/components/Header";
import Footer from "@/components/Footer";

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL ?? "https://zibology.ir";

const TITRE_DEF = "آموزش فرمولاسیون آرایشی و بهداشتی | زیبولوژی";
const DESC_DEF =
  "دوره‌های ویدیویی، کتاب‌های تخصصی و مقاله‌های فرمولاسیون آرایشی و بهداشتی؛ برای اطلاع از کلاس آنلاین و کارگاه حضوری، شرایط هر نوبت را بررسی کنید.";

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: TITRE_DEF,
  description: DESC_DEF,
  applicationName: "زیبولوژی",
  // NB: pas de title/description explicites ici — ils héritent du
  // title/description de chaque page, sinon toutes les partages
  // (Facebook/Telegram) afficherait le même titre.
  openGraph: {
    type: "website",
    locale: "fa_IR",
    url: "/",
    siteName: "زیبولوژی",
    images: [
      {
        url: "/images/og/zibology-og.jpg",
        width: 1200,
        height: 630,
        alt: "Zibology — آموزش فرمولاسیون آرایشی و بهداشتی",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: TITRE_DEF,
    description: DESC_DEF,
    images: ["/images/og/zibology-og.jpg"],
  },
  icons: {
    icon: [
      { url: "/icon.svg", type: "image/svg+xml" },
      { url: "/favicon-16.png", sizes: "16x16", type: "image/png" },
      { url: "/favicon-32.png", sizes: "32x32", type: "image/png" },
      { url: "/icon-192.png", sizes: "192x192", type: "image/png" },
      { url: "/icon-512.png", sizes: "512x512", type: "image/png" },
    ],
    apple: [{ url: "/apple-touch-icon.png", sizes: "180x180", type: "image/png" }],
  },
};

/* Données structurées : identité de marque « زیبولوژی / Zibology » pour
   les moteurs de recherche (Organization + WebSite, schema.org). */
const JSON_LD = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": `${SITE_URL}/#organization`,
      name: "زیبولوژی",
      alternateName: "Zibology",
      url: SITE_URL,
      logo: `${SITE_URL}/icon-512.png`,
      description:
        "آموزش حرفه‌ای فرمولاسیون آرایشی و بهداشتی — دورهٔ ویدیویی، کارگاه حضوری و کتاب دیجیتال",
      telephone: "+982188486402",
      sameAs: ["https://zibology.com"],
    },
    {
      "@type": "WebSite",
      "@id": `${SITE_URL}/#website`,
      url: SITE_URL,
      name: "زیبولوژی",
      inLanguage: "fa-IR",
      publisher: { "@id": `${SITE_URL}/#organization` },
    },
  ],
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="fa" dir="rtl">
      <body>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(JSON_LD) }}
        />
        <a href="#main" className="skip-link">
          رفتن به محتوای اصلی
        </a>
        <Header />
        {/* tabIndex={-1} : le lien d'évitement déplace réellement le focus ici,
            au lieu de le laisser sur le lien (qui restait alors affiché). */}
        <div id="main" tabIndex={-1}>
          {children}
        </div>
        <Footer />
      </body>
    </html>
  );
}
