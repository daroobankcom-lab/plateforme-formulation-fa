import { alternates } from "@/lib/seo";
export const metadata = {
  ...alternates("/privacy"),
  title: "سیاست حریم خصوصی — کاسمتیک‌پرو",
};

export default function PrivacyPage() {
  return (
    <main>
      <section className="section section--tight">
        <div className="container" style={{ maxWidth: 760 }}>
          <p className="eyebrow">حریم خصوصی</p>
          <h1 style={{ fontSize: "2.15rem" }}>سیاست حریم خصوصی</h1>
          <div style={{ fontSize: "1.02rem", lineHeight: 2.2 }}>
            <p>
              ما به حریم خصوصی شما احترام می‌گذاریم. این سیاست توضیح می‌دهد چه اطلاعاتی جمع‌آوری می‌کنیم
              و چگونه از آن‌ها محافظت می‌کنیم.
            </p>
            <h2 style={{ fontSize: "1.3rem", marginTop: 28 }}>اطلاعاتی که دریافت می‌کنیم</h2>
            <p>
              هنگام ثبت‌نام و خرید، نام، ایمیل و سوابق خرید شما ثبت می‌شود. رمز عبور شما به‌صورت رمزنگاری‌شده
              (scrypt) ذخیره می‌شود و برای هیچ‌کس قابل مشاهده نیست.
            </p>
            <h2 style={{ fontSize: "1.3rem", marginTop: 28 }}>کاربرد اطلاعات</h2>
            <p>
              اطلاعات شما صرفاً برای ارائه خدمات آموزشی، پشتیبانی و بهبود تجربه کاربری استفاده می‌شود و
              هرگز به اشخاص ثالث فروخته نمی‌شود.
            </p>
            <h2 style={{ fontSize: "1.3rem", marginTop: 28 }}>امنیت</h2>
            <p>
              داده‌های شما روی سرورهای امن نگهداری می‌شوند و دسترسی به آن‌ها محدود است. فایل‌های خریداری‌شده
              فقط از طریق حساب کاربری خودتان قابل دریافت‌اند.
            </p>
            <h2 style={{ fontSize: "1.3rem", marginTop: 28 }}>تماس</h2>
            <p>
              برای هر پرسشی درباره حریم خصوصی، از <a href="/contact">صفحه تماس</a> با ما در ارتباط باشید.
            </p>
          </div>
        </div>
      </section>
    </main>
  );
}
