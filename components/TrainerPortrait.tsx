"use client";

/**
 * Portrait du formateur — Dr Aria Moradkhani.
 *
 * La photographie réelle n'est pas encore fournie : le composant tente de
 * charger `/public/images/trainer/dr-aria-moradkhani.jpg` et, tant que le
 * fichier est absent, affiche un cartouche typographique (initiales) qui
 * tient le rôle de la photo sans jamais utiliser l'image d'une autre personne.
 *
 * Dès que le fichier est déposé (jpg/jpeg/png/webp → convertir en .jpg),
 * l'image apparaît sans toucher au code : `onError` bascule simplement en
 * repli quand la requête échoue.
 */

import { useState } from "react";

const PHOTO = "/images/trainer/dr-aria-moradkhani.jpg";

export default function TrainerPortrait() {
  const [absente, setAbsente] = useState(false);

  return (
    <figure className="ip-portrait">
      <div className="ip-portrait__frame">
        {absente ? (
          <div
            className="ip-portrait__fallback"
            role="img"
            aria-label="جایگاه تصویر دکتر آریا مرادخانی"
          >
            <span className="ip-portrait__mono" aria-hidden="true">
              آ.م
            </span>
            <span className="ip-portrait__rule" aria-hidden="true" />
            <span className="ip-portrait__name" aria-hidden="true">
              دکتر آریا مرادخانی
            </span>
          </div>
        ) : (
          // eslint-disable-next-line @next/next/no-img-element
          <img
            src={PHOTO}
            alt="دکتر آریا مرادخانی، داروساز و مدرس کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی"
            width={720}
            height={900}
            loading="lazy"
            decoding="async"
            onError={() => setAbsente(true)}
          />
        )}
      </div>
      <figcaption className="ip-portrait__caption">
        دکتر آریا مرادخانی — داروساز، متخصص فرمولاسیون آرایشی و بهداشتی
      </figcaption>
    </figure>
  );
}
