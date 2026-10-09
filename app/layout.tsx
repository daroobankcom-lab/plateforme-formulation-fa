import type { Metadata } from "next";
import "@fontsource/vazirmatn/400.css";
import "@fontsource/vazirmatn/500.css";
import "@fontsource/vazirmatn/700.css";
import "@fontsource/vazirmatn/800.css";
import "./globals.css";
import Header from "@/components/Header";
import Footer from "@/components/Footer";

export const metadata: Metadata = {
  title: "کاسمتیک‌پرو — آموزش حرفه‌ای فرمولاسیون آرایشی و بهداشتی",
  description:
    "دوره‌های تخصصی فرمولاسیون آرایشی، کتاب‌های دیجیتال و آموزش کاربردی؛ از مبانی تا فرمولاسیون پیشرفته و پایداری.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="fa" dir="rtl">
      <body>
        <a href="#main" className="skip-link">
          رفتن به محتوای اصلی
        </a>
        <Header />
        <div id="main">{children}</div>
        <Footer />
      </body>
    </html>
  );
}
