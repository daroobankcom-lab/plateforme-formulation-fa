"use client";

/* دکمهٔ «دانلود PDF برنامهٔ کامل دوره» — روی صفحهٔ هر دورهٔ آنلاین.
 *
 * با کلیک، یک پنجرهٔ زمینه‌ای (مودال) باز می‌شود که همان زیرساخت OTP سایت
 * (components/PorteTelechargement → /api/otp/send + /api/otp/verify با
 * but="download") را به کار می‌گیرد: شمارهٔ موبایل → کد پیامکی → دانلود
 * خودکار PDF همان دوره + دکمهٔ دانلود مجدد. شمارهٔ تأییدشده و درخواست
 * دانلود در پنل مدیریت ثبت می‌شود. PDFها هرگز بدون تأیید شماره در دسترس
 * نیستند (مسیر /api/free/download/[slug]). */

import { useEffect, useState } from "react";
import Icon from "./Icon";
import PorteTelechargement from "./PorteTelechargement";

export default function BoutonDossierPedagogique(props: { slugRessource: string }) {
  const [ouvert, setOuvert] = useState(false);

  /* Esc = بستن؛ قفل اسکرول بدنه هنگام باز بودن پنجره */
  useEffect(() => {
    if (!ouvert) return;
    const surTouche = (e: KeyboardEvent) => {
      if (e.key === "Escape") setOuvert(false);
    };
    window.addEventListener("keydown", surTouche);
    const debitAvant = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      window.removeEventListener("keydown", surTouche);
      document.body.style.overflow = debitAvant;
    };
  }, [ouvert]);

  return (
    <>
      <button type="button" className="btn--outline-light" onClick={() => setOuvert(true)}>
        <Icon name="download" size={16} />
        دانلود PDF برنامهٔ کامل دوره
      </button>

      {ouvert && (
        <div className="otp-modal-backdrop" onClick={() => setOuvert(false)} role="presentation">
          <div
            className="otp-modal"
            role="dialog"
            aria-modal="true"
            aria-labelledby="dossier-titre"
            onClick={(e) => e.stopPropagation()}
          >
            <button type="button" className="otp-modal__close" onClick={() => setOuvert(false)} aria-label="بستن">
              <Icon name="close" size={18} />
            </button>

            <h2 id="dossier-titre" style={{ margin: "0 0 6px", fontSize: "1.2rem" }}>
              دریافت دفترچهٔ آموزشی دوره
            </h2>
            <p className="muted" style={{ margin: "0 0 16px", fontSize: "0.88rem" }}>
              برای دانلود PDF برنامهٔ کامل این دوره، لطفاً شمارهٔ موبایل خود را وارد کنید تا کد تأیید برایتان پیامک شود.
            </p>

            <PorteTelechargement
              slug={props.slugRessource}
              libelle="دریافت کد و دانلود دفترچه"
              intro="دفترچهٔ آموزشی شامل معرفی کامل دوره، اهداف، مبانی علمی، مواد اولیه، مسیر گام‌به‌گام ساخت، کنترل کیفیت، اطلاعات عملی و راه‌های تماس است."
            />
          </div>
        </div>
      )}
    </>
  );
}
