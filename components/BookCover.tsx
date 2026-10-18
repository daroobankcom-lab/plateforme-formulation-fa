/* جلد کتاب طراحی‌شده با SVG — مثل کارت‌های دوره، هیچ‌وقت خاکستری خالی نمی‌ماند.
   اگر تصویر واقعی (کلید couverture) وجود داشته باشد، جایگزین طرح می‌شود. */

const TEINTES: Record<string, { clair: string; moyen: string; fonce: string; encre: string }> = {
  pin: { clair: "var(--mint-l)", moyen: "#2F6B4F", fonce: "#1E3D2F", encre: "var(--pine-dd)" },
  laiton: { clair: "var(--brass-l)", moyen: "var(--brass)", fonce: "#7A5620", encre: "#4A3312" },
  argile: { clair: "var(--blush-l)", moyen: "#B56A4A", fonce: "#8A4630", encre: "#54281A" },
  prune: { clair: "var(--orchid-l)", moyen: "#5B3B57", fonce: "#3D2639", encre: "#2A1827" },
  sauge: { clair: "var(--mint)", moyen: "#7D9B83", fonce: "#55705C", encre: "#33483A" },
  encre: { clair: "var(--mist)", moyen: "#24312C", fonce: "#16211D", encre: "#0E1614" },
};

function palette(nom: string) {
  return TEINTES[(nom || "").trim().toLowerCase()] || TEINTES.laiton;
}

function lignes(texte: string, max: number): string[] {
  const mots = String(texte || "").split(/\s+/).filter(Boolean);
  const out: string[] = [];
  let ligne = "";
  for (const mot of mots) {
    if (ligne.length + mot.length + 1 > max && ligne.length > 0) {
      out.push(ligne);
      ligne = mot;
    } else {
      ligne = ligne.length > 0 ? ligne + " " + mot : mot;
    }
  }
  if (ligne.length > 0) out.push(ligne);
  return out.slice(0, 5);
}

export type Props = {
  titre: string;
  auteur?: string;
  couleur?: string;
  image?: string | null;
  ratio?: "couverture" | "bandeau";
};

export default function BookCover(props: Props) {
  if (props.image && props.image.trim().length > 0) {
    return (
      <img
        src={props.image}
        alt={"جلد — " + props.titre}
        style={{
          display: "block",
          width: "100%",
          height: props.ratio === "bandeau" ? 170 : "100%",
          objectFit: "cover",
        }}
      />
    );
  }

  const t = palette(props.couleur || "laiton");
  const id = "bkc-" + (props.couleur || "laiton") + "-" + Math.abs(hashCode(props.titre)).toString(36);
  const titreLignes = lignes(props.titre, props.ratio === "bandeau" ? 22 : 16);
  const hauteur = props.ratio === "bandeau" ? 200 : 440;
  const yBase = props.ratio === "bandeau" ? hauteur * 0.3 : hauteur * 0.28;

  return (
    <svg
      viewBox={"0 0 320 " + hauteur}
      role="img"
      aria-label={"جلد — " + props.titre}
      style={{ display: "block", width: "100%", height: props.ratio === "bandeau" ? 170 : "100%", objectFit: "cover" }}
    >
      <defs>
        <linearGradient id={id + "-f"} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={t.clair} />
          <stop offset="100%" stopColor={t.moyen} stopOpacity="0.35" />
        </linearGradient>
      </defs>
      <rect x="0" y="0" width="320" height={hauteur} fill={t.fonce} />
      <rect x="0" y="0" width="310" height={hauteur} fill={`url(#${id}-f)`} />
      <rect x="310" y="0" width="10" height={hauteur} fill={t.moyen} opacity="0.9" />
      <rect x="44" y="26" width="236" height={hauteur - 52} fill="none" stroke="var(--brass)" strokeWidth="1.5" opacity="0.85" />
      <rect x="50" y="32" width="224" height={hauteur - 64} fill="none" stroke="var(--brass)" strokeWidth="0.6" opacity="0.5" />
      <g stroke="var(--brass)" strokeWidth="1.6" fill="none" opacity="0.9">
        <path d="M 148 66 L 172 66 M 160 56 L 160 76" />
        <circle cx="160" cy="66" r="9" />
      </g>
      <g fill={t.encre} fontWeight="800" fontFamily="Vazirmatn, sans-serif">
        {titreLignes.map((l, i) => (
          <text key={i} x="160" y={yBase + i * 34} textAnchor="middle" fontSize="22">
            {l}
          </text>
        ))}
      </g>
      <line
        x1="96"
        y1={yBase + titreLignes.length * 34 + 4}
        x2="224"
        y2={yBase + titreLignes.length * 34 + 4}
        stroke="var(--brass)"
        strokeWidth="1.2"
      />
      <rect x="44" y={hauteur - 118} width="236" height="66" fill={t.fonce} opacity="0.88" />
      <text x="162" y={hauteur - 78} textAnchor="middle" fill="#FAF7F3" fontFamily="Vazirmatn, sans-serif" fontSize="13">
        {(props.auteur || "کاسمتیک‌پرو").length > 30
          ? (props.auteur || "کاسمتیک‌پرو").slice(0, 29) + "…"
          : props.auteur || "کاسمتیک‌پرو"}
      </text>
      <text x="162" y={hauteur - 54} textAnchor="middle" fill="var(--brass)" fontFamily="Vazirmatn, sans-serif" fontSize="10" letterSpacing="1">
        COSMETIQUE PRO
      </text>
    </svg>
  );
}

function hashCode(s: string): number {
  let h = 0;
  for (let i = 0; i < s.length; i++) {
    h = (h << 5) - h + s.charCodeAt(i);
    h |= 0;
  }
  return h;
}
