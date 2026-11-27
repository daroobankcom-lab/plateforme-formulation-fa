import type { MetadataRoute } from "next";

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL ?? "https://zibology.ir";

/**
 * robots.txt — راهنمای خزنده‌ها.
 *
 * ⚠️ قانون طلایی امنیت : مسیر ورود مخفی مدیر (CHEMIN_CONNEXION_ADMIN،
 * در lib/auth.ts) هرگز نباید اینجا ظاهر شود — robots.txt یک فایل «عمومی»
 * است و هر مسیری که در Disallow بنویسید، عملاً به همه — از جمله ربات‌های
 * بدخواه — اعلام می‌شود. آن صفحه با meta robots noindex در خود صفحه از
 * نتایج جستجو خارج شده است؛ نه لازم است و نه allowed در robots ذکر شود.
 * همین قضاوت برای هر مسیر «مخفی» دیگری در آینده.
 *
 * یادآوری: robots.txt فقط راهنمای خزش/ایندکس است — کنترل دسترسی واقعی
 * (auth/OTP/مالکیت) در خود routeها انجام می‌شود و به robots بی‌ربط است.
 * Disallowهای زیر صرفه‌جویی در بودجهٔ خزش و جلوگیری از ایندکس صفحات
 * بی‌ارزش جستجو (پروفایل، سبد، پرداخت، API) است.
 */
export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      {
        userAgent: "*",
        allow: "/",
        disallow: [
          "/api/", // خروجی JSON برای کاربر، نه برای ایندکس
          "/admin", // پنل مدیریت — بدون نشست 404 است؛ خزشش اتلاف بودجه است
          "/account", // ناحیهٔ کاربر (پشت auth)
          "/cart", // سبد — هر بازدید سفارشی است، ارزش ایندکس ندارد
          "/checkout", // مسیر پرداخت (پشت auth + دادهٔ سفارش در URL)
          "/books/confirmation", // صفحهٔ تأیید خرید (ارجاع سفارش در URL)
          "/video-cosmetic-formulation-courses/*/learn", // درس‌ها پشت auth هستند
        ],
      },
    ],
    sitemap: `${SITE_URL}/sitemap.xml`,
  };
}
