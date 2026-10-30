"use client";

/**
 * Portrait du formateur — Dr Aria Moradkhani.
 *
 * Photographie réelle fournie par le formateur, recadrée en 4:5 (960 × 1200,
 * JPEG progressif optimisé) : `/public/images/trainer/dr-aria-moradkhani.jpg`.
 *
 * Le repli typographique (initiales) est conservé : si le fichier venait à
 * manquer ou à être remplacé par un format non pris en charge, `onError`
 * bascule dessus au lieu d'afficher une image cassée — et aucune photo
 * d'une autre personne n'est jamais utilisée.
 */

import { useState } from "react";

const PHOTO = "/images/trainer/dr-aria-moradkhani.jpg";

type Props = {
  /** Photo à afficher ; par défaut le portrait du formateur pour les ateliers. */
  photo?: string;
  /** Texte alternatif ; décrit toujours la même personne réelle. */
  alt?: string;
};

export default function TrainerPortrait({ photo = PHOTO, alt }: Props = {}) {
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
            src={photo}
            alt={alt ?? "دکتر آریا مرادخانی، داروساز و مدرس کارگاه‌های حضوری فرمولاسیون آرایشی و بهداشتی"}
            width={960}
            height={1200}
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
