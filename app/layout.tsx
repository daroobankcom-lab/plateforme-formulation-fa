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

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";

const TITRE_DEF = "آموزش فرمولاسیون آرایشی و بهداشتی | کاسمتیک‌پرو";
const DESC_DEF =
  "دوره‌های ویدیویی، کتاب‌های تخصصی و مقاله‌های فرمولاسیون آرایشی و بهداشتی؛ برای اطلاع از کلاس آنلاین و کارگاه حضوری، شرایط هر نوبت را بررسی کنید.";

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: TITRE_DEF,
  description: DESC_DEF,
  applicationName: "کاسمتیک‌پرو",
  // NB: pas de title/description explicites ici — ils héritent du
  // title/description de chaque page, sinon toutes les partages
  // (Facebook/Telegram) afficherait le même titre.
  openGraph: {
    type: "website",
    locale: "fa_IR",
    url: "/",
    siteName: "کاسمتیک‌پرو",
    images: [
      {
        url: "/images/hero-lab.jpg",
        width: 1200,
        height: 630,
        alt: "کاسمتیک‌پرو — آزمایشگاه فرمولاسیون آرایشی",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: TITRE_DEF,
    description: DESC_DEF,
    images: ["/images/hero-lab.jpg"],
  },
  icons: {
    icon: "/icon.svg",
  },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="fa" dir="rtl">
      <body>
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
