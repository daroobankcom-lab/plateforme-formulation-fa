import JsonLd from "@/components/JsonLd";
import { alternates, SITE_URL } from "@/lib/seo";
export const metadata = {
  ...alternates("/terms"),
  title: "شرایط استفاده — کاسمتیک‌پرو",
};

export default function TermsPage() {
  return (
    <main>
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "WebPage",
          name: "شرایط استفاده از پلتفرم",
          description: "قوانین ثبت‌نام، خرید و استفاده از خدمات کاسمتیک‌پرو.",
          url: new URL("/terms", SITE_URL).toString(),
          inLanguage: "fa-IR",
          publisher: { "@type": "Organization", name: "کاسمتیک‌پرو", url: SITE_URL },
        }}
      />
      <section className="section section--tight">
        <div className="container" style={{ maxWidth: 760 }}>
          <p className="eyebrow">قوانین</p>
          <h1 style={{ fontSize: "2.15rem" }}>شرایط استفاده از پلتفرم</h1>
          <div style={{ fontSize: "1.02rem", lineHeight: 2.2 }}>
            <p>
              با ثبت‌نام و استفاده از خدمات کاسمتیک‌پرو، شما با شرایط زیر موافقت می‌کنید. لطفاً پیش از
              خرید یا ثبت‌نام، این متن را به‌دقت مطالعه فرمایید.
            </p>
            <h2 style={{ fontSize: "1.3rem", marginTop: 28 }}>۱. حساب کاربری</h2>
            <p>
              حفظ محرمانگی اطلاعات ورود به عهده کاربر است. هر فعالیتی که از طریق حساب کاربری انجام شود،
              به عهده صاحب حساب خواهد بود.
            </p>
            <h2 style={{ fontSize: "1.3rem", marginTop: 28 }}>۲. مالکیت محتوا</h2>
            <p>
              تمام محتوای آموزشی، ویدیوها، کتاب‌ها و متون، متعلق به کاسمتیک‌پرو است. بازنشر، تکثیر یا
              فروش مجدد آن‌ها بدون اجازه کتبی مجاز نیست.
            </p>
            <h2 style={{ fontSize: "1.3rem", marginTop: 28 }}>۳. خرید و دسترسی</h2>
            <p>
              پس از خرید هر دوره یا کتاب، دسترسی مادام‌العمر به محتوای خریداری‌شده از طریق حساب کاربری
              فراهم می‌شود. فایل‌های دیجیتال صرفاً برای استفاده شخصی خریدار هستند.
            </p>
            <h2 style={{ fontSize: "1.3rem", marginTop: 28 }}>۴. مسئولیت‌پذیری</h2>
            <p>
              محتوای آموزشی جنبه آموزشی دارد. مسئولیت ساخت، ایمنی و انطباق محصولات نهایی تولیدشده توسط
              کاربران، بر عهده خودشان است. توصیه می‌شود پیش از عرضه هر محصول، آزمون‌های ایمنی و قانونی
              لازم انجام شود.
            </p>
          </div>
        </div>
      </section>
    </main>
  );
}
