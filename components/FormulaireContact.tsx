"use client";

/**
 * Formulaire de contact — composant client.
 *
 * Le composant ne contient aucune règle métier : il envoie les champs à la
 * Server Action `envoyerMessage` (validation, anti-spam et enregistrement
 * côté serveur) et affiche l'état renvoyé. Il n'importe volontairement rien
 * de `lib/catalog` : seuls des modules purs et l'action serveur.
 */

import { useActionState, useState } from "react";
import Icon from "@/components/Icon";
import { envoyerMessage } from "@/app/contact/actions";
import { SUJETS_CONTACT, type EtatFormulaireContact } from "@/lib/contact-info";

const ETAT_INITIAL: EtatFormulaireContact = { ok: false };

export default function FormulaireContact() {
  const [etat, action, enAttente] = useActionState(envoyerMessage, ETAT_INITIAL);
  /* Après un envoi réussi, le visiteur peut rédiger un nouveau message :
     on masque la confirmation et on remonte un formulaire vierge. */
  const [recommencer, setRecommencer] = useState(false);
  const [cle, setCle] = useState(0);

  const succes = etat.ok && !recommencer;

  if (succes) {
    return (
      <div className="ct-succes" role="status" aria-live="polite">
        <span className="ct-succes__icone" aria-hidden="true">
          <Icon name="check" size={22} />
        </span>
        <h3>پیام شما ثبت شد</h3>
        <p>
          پیام در صندوق ورودی مدیریت ثبت شد و برای پاسخ از همان ایمیل یا شماره‌ای که وارد کرده‌اید
          استفاده می‌شود. اگر موضوع فوری دارید، از تلگرام یا واتساپ پیام بدهید.
        </p>
        <button
          type="button"
          className="btn btn--ghost"
          onClick={() => {
            setRecommencer(true);
            setCle((n) => n + 1);
          }}
        >
          <Icon name="message-circle" size={17} />
          ارسال پیام دیگر
        </button>
      </div>
    );
  }

  return (
    <form
      key={cle}
      action={action}
      className="ct-form"
      onSubmit={() => setRecommencer(false)}
      aria-busy={enAttente}
    >
      {etat.erreur && (
        <p className="ct-alerte" role="alert">
          <Icon name="shield-check" size={17} />
          {etat.erreur}
        </p>
      )}

      <div className="ct-form__paire">
        <label className="field">
          <span>نام و نام خانوادگی *</span>
          <input
            type="text"
            name="name"
            required
            minLength={2}
            maxLength={120}
            autoComplete="name"
            placeholder="مثال: سارا محمدی"
            aria-invalid={etat.champ === "name" || undefined}
          />
        </label>

        <label className="field">
          <span>ایمیل *</span>
          <input
            type="email"
            name="email"
            required
            maxLength={254}
            autoComplete="email"
            dir="ltr"
            placeholder="name@example.com"
            aria-invalid={etat.champ === "email" || undefined}
          />
        </label>
      </div>

      <div className="ct-form__paire">
        <label className="field">
          <span>شمارهٔ تماس (اختیاری)</span>
          <input
            type="tel"
            name="phone"
            inputMode="tel"
            maxLength={24}
            autoComplete="tel"
            dir="ltr"
            placeholder="۰۹۳۷۱۳۷۷۵۳۱"
            aria-invalid={etat.champ === "phone" || undefined}
          />
        </label>

        <label className="field">
          <span>موضوع *</span>
          <select name="sujet" required defaultValue="" aria-invalid={etat.champ === "sujet" || undefined}>
            <option value="" disabled>
              موضوع را انتخاب کنید
            </option>
            {SUJETS_CONTACT.map((sujet) => (
              <option key={sujet} value={sujet}>
                {sujet}
              </option>
            ))}
          </select>
        </label>
      </div>

      <label className="field">
        <span>پیام شما *</span>
        <textarea
          name="texte"
          required
          minLength={5}
          maxLength={5000}
          rows={7}
          placeholder="سؤال یا درخواست خود را با جزئیات بنویسید: دوره یا کتاب موردنظر، سطح فعلی و هدفی که دنبال می‌کنید."
          aria-invalid={etat.champ === "texte" || undefined}
        />
        <small>هرچه موضوع دقیق‌تر باشد، پاسخ مفیدتر خواهد بود. حداکثر ۵٬۰۰۰ نویسه.</small>
      </label>

      {/* Champ leurre : invisible pour un humain, rempli par les robots. */}
      <div className="ct-piege" aria-hidden="true">
        <label>
          سایت
          <input type="text" name="site" tabIndex={-1} autoComplete="off" />
        </label>
      </div>

      <div className="ct-form__pied">
        <button className="btn btn--primary btn--lg" type="submit" disabled={enAttente}>
          <Icon name="message-circle" size={18} />
          {enAttente ? "در حال ارسال…" : "ارسال پیام"}
        </button>
        <p className="ct-form__note">
          <Icon name="lock" size={14} style={{ color: "var(--accent-text)" }} />
          اطلاعات شما محرمانه می‌ماند؛ پیام فقط در پنل مدیریت دیده می‌شود و برای پاسخ‌گویی استفاده
          می‌شود.
        </p>
      </div>
    </form>
  );
}
