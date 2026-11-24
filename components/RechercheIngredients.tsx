"use client";

/* جست‌وجوی زندهٔ مواد اولیۀ دانشنامه.
 *
 * تمام داده‌ها از سرور به‌صورت خلاصهٔ از پیش‌فیلترشده پاس داده می‌شود
 * (فقط فیلدهای عمومی — بدون متن کامل بخش‌ها) و فیلتر در مرورگر
 * انجام می‌شود : نام INCI، شمارۀ CAS، نام فارسی/مترادف‌ها و نقش‌ها،
 * هر دو با حروف بزرگ/کوچک و فارسی/لاتین.
 */

import { useMemo, useState } from "react";
import Link from "next/link";
import Icon from "@/components/Icon";

export type IngredientResume = {
  slug: string;
  titre: string;
  inci: string;
  cas: string;
  resume: string;
  fonctions: string[];
  categories: string[];
  champRecherche: string; // همهٔ فیلدهای قابل‌جست‌وجو، از پیش چسبیده (کوچک‌شده)
};

export default function RechercheIngredients({
  ingredients,
  categorieInitiale,
  categories,
}: {
  ingredients: IngredientResume[];
  categorieInitiale?: string;
  categories: { slug: string; titre: string }[];
}) {
  const [q, setQ] = useState("");
  const [categorie, setCategorie] = useState(categorieInitiale ?? "");

  const resultats = useMemo(() => {
    const terme = q.trim().toLowerCase();
    return ingredients.filter((i) => {
      if (categorie && !i.categories.includes(categorie)) return false;
      if (!terme) return true;
      return i.champRecherche.includes(terme);
    });
  }, [ingredients, q, categorie]);

  return (
    <div>
      {/* فیلد جست‌وجو + فیلتر دسته */}
      <div className="card" style={{ padding: 18, display: "flex", gap: 12, flexWrap: "wrap", alignItems: "flex-end" }}>
        <label className="field" style={{ flex: "1 1 260px", margin: 0 }}>
          <span>جست‌وجو (INCI، CAS، نام فارسی، مترادف یا نقش)</span>
          <input
            value={q}
            onChange={(e) => setQ(e.target.value)}
            placeholder="مثلاً : Avobenzone یا 122-99-6 یا گلیسیرین"
            dir="auto"
            aria-label="جست‌وجوی مواد اولیه"
          />
        </label>
        <label className="field" style={{ flex: "0 1 240px", margin: 0 }}>
          <span>دسته</span>
          <select value={categorie} onChange={(e) => setCategorie(e.target.value)} aria-label="فیلتر دستهٔ مواد">
            <option value="">همهٔ دسته‌ها</option>
            {categories.map((c) => (
              <option key={c.slug} value={c.slug}>
                {c.titre}
              </option>
            ))}
          </select>
        </label>
      </div>

      <p className="muted" style={{ margin: "14px 0 0", fontSize: "0.85rem" }}>
        {resultats.length.toLocaleString("fa-IR")} مادۀ مطابق
      </p>

      {/* نتایج */}
      {resultats.length === 0 ? (
        <div className="card" style={{ padding: 24, marginTop: 14 }}>
          <div className="center">
            <Icon name="search" size={28} />
            <p className="muted" style={{ margin: "10px 0 0" }}>
              ماده‌ای با این عبارت یافت نشد. نام INCI یا شمارۀ CAS را امتحان کنید؛ مادهٔ موردنظر
              شاید هنوز در صف انتشار است.
            </p>
          </div>
        </div>
      ) : (
        <div className="grid grid--3" style={{ marginTop: 14 }}>
          {resultats.map((i) => (
            <Link key={i.slug} href={`/knowledge-base/ingredients/${i.slug}`} className="card kgb-tile" style={{ padding: 18, display: "flex", flexDirection: "column", gap: 8 }}>
              <h3 style={{ fontSize: "0.98rem", margin: 0 }}>{i.titre}</h3>
              <p dir="ltr" style={{ margin: 0, fontSize: "0.8rem", textAlign: "left", fontWeight: 600 }}>
                {i.inci}
              </p>
              <p className="muted" dir="ltr" style={{ margin: 0, fontSize: "0.76rem", textAlign: "left" }}>
                CAS {i.cas}
              </p>
              <p className="muted" style={{ margin: 0, flex: 1, fontSize: "0.84rem" }}>{i.resume}</p>
              <span className="badge badge--line" style={{ alignSelf: "flex-start" }}>{i.fonctions[0]}</span>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
