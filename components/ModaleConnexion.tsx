"use client";

/* پنجرهٔ ورود/ثبت‌نام (مودال) — دقیقاً در مرکز ناحیهٔ قابل مشاهدهٔ صفحه.
 *
 * جایگذاری و رفتار (CSS در globals.css — کلاس‌های otp-modal*) :
 *  • پشتیبانِ مودال position: fixed + inset: 0 است → با اسکرول صفحه جابه‌جا
 *    نمی‌شود و همیشه روی مرکز viewport می‌نشیند (flex + margin:auto —
 *    سازگار با همهٔ مرورگرها؛ در صفحه‌های بسیار کوتاه، اسکرول داخل خود
 *    مودال انجام می‌شود و هیچ بخشی از فرم بیرون از دسترس نمی‌ماند).
 *  • بستن: کلیک/لمس روی فضای بیرونی (mousedown روی پشتیبان)، دکمهٔ ×،
 *    یا کلید Escape. کلیک داخل مودال هرگز نمی‌بندد.
 *  • هنگام باز بودن، اسکرول بدنهٔ صفحه قفل می‌شود و پس از بستن، وضعیت
 *    اسکرول به همان حالت قبلی برمی‌گردد (فقط overflow عوض می‌شود).
 *  • درخواستِ در حال پردازش هنگام بستن سمت کارگر لغو می‌شود (Abort)
 *    و باز شدن مجدد پنجره = فرم کاملاً تازه؛ هیچ وضعیت یتیمی باقی
 *    نمی‌ماند و درخواست تکراری ایجاد نمی‌شود.
 *
 * دسترس‌پذیری: role="dialog" + aria-modal، برچسب عنوان، فوکوس اولیه روی
 * فرم، و چرخهٔ Tab درون مودال محبوس می‌شود (focus trap). */

import { useEffect, useRef } from "react";
import Icon from "./Icon";
import FormulaireAuth from "./FormulaireAuth";

export default function ModaleConnexion(props: { ouvert: boolean; onFermer: () => void }) {
  const refDialogue = useRef<HTMLDivElement>(null);

  /* Esc = بستن؛ قفل اسکرول بدنه هنگام باز بودن پنجره؛ فوکوس اولیه. */
  useEffect(() => {
    if (!props.ouvert) return;

    const surTouche = (e: KeyboardEvent) => {
      if (e.key === "Escape") props.onFermer();
    };
    window.addEventListener("keydown", surTouche);

    const debitAvant = document.body.style.overflow;
    document.body.style.overflow = "hidden";

    /* فوکوس اولیه روی خودِ پنجرهٔ گفت‌وگو (فیلدها از اینجا با Tab در
       دسترس‌اند؛ فرم تازه هر بار از ابتدا پر می‌شود). */
    refDialogue.current?.focus();

    return () => {
      window.removeEventListener("keydown", surTouche);
      document.body.style.overflow = debitAvant;
    };
  }, [props.ouvert, props.onFermer]);

  /* محبوس کردن Tab درون مودال (آخرین عنصر → اولین عنصر و برعکس). */
  useEffect(() => {
    if (!props.ouvert) return;
    const surTab = (e: KeyboardEvent) => {
      if (e.key !== "Tab") return;
      const racine = refDialogue.current;
      if (!racine) return;
      const focusables = racine.querySelectorAll<HTMLElement>(
        'a[href], button:not([disabled]), input:not([disabled]), select, textarea, [tabindex]:not([tabindex="-1"])',
      );
      if (!focusables.length) return;
      const premier = focusables[0];
      const dernier = focusables[focusables.length - 1];
      const actif = document.activeElement;
      if (e.shiftKey && (actif === premier || actif === racine)) {
        e.preventDefault();
        dernier.focus();
      } else if (!e.shiftKey && actif === dernier) {
        e.preventDefault();
        premier.focus();
      }
    };
    window.addEventListener("keydown", surTab);
    return () => window.removeEventListener("keydown", surTab);
  }, [props.ouvert]);

  if (!props.ouvert) return null;

  return (
    <div
      className="otp-modal-backdrop"
      onMouseDown={(e) => {
        /* فقط کلیک روی خودِ پشتیبان می‌بندد — نه درگ/کلیکی که از داخل
           مودال شروع شده یا داخل آن رخ داده است. */
        if (e.target === e.currentTarget) props.onFermer();
      }}
      role="presentation"
    >
      <div
        className="otp-modal"
        role="dialog"
        aria-modal="true"
        aria-labelledby="otp-modal-titre"
        ref={refDialogue}
        tabIndex={-1}
        onMouseDown={(e) => e.stopPropagation()}
      >
        <button type="button" className="otp-modal__close" onClick={props.onFermer} aria-label="بستن">
          <Icon name="close" size={18} />
        </button>

        <h2 id="otp-modal-titre" style={{ margin: "0 0 6px", fontSize: "1.25rem" }}>
          ورود یا ثبت‌نام
        </h2>
        <p className="muted" style={{ margin: "0 0 18px", fontSize: "0.88rem" }}>
          با شمارهٔ موبایل خود وارد شوید — حساب ندارید؟ همین‌جا ساخته می‌شود.
        </p>

        <FormulaireAuth />
      </div>
    </div>
  );
}
