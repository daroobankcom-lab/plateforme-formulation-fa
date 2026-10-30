import Link from "next/link";
import type { ReactNode } from "react";

/**
 * Rend un sous-ensemble sûr de Markdown pour l'aperçu des livres.
 *
 * Pourquoi pas `dangerouslySetInnerHTML` : le contenu vient de fichiers `.md`
 * éditables (`content/livres/…`) ; on construit donc des éléments React, jamais
 * du HTML brut. Sous-ensemble couvert : titres, paragraphes, listes, citations,
 * filets, tableaux simples, liens, gras, italique et code.
 *
 * Les images Markdown sont ignorées : leurs chemins relatifs (`../images/…`)
 * ne sont pas servis depuis la fiche livre.
 */

function enLigne(texte: string, prefixe: string): ReactNode[] {
  const jetons = /(\*\*[^*]+\*\*|\*[^*\n]+\*|`[^`]+`|\[[^\]]+\]\([^)\s]+\))/g;
  const sortie: ReactNode[] = [];
  let dernier = 0;
  let i = 0;
  for (const m of texte.matchAll(jetons)) {
    const debut = m.index ?? 0;
    if (debut > dernier) sortie.push(texte.slice(dernier, debut));
    const jeton = m[0];
    const cle = `${prefixe}-${i++}`;
    if (jeton.startsWith("**")) {
      sortie.push(<strong key={cle}>{jeton.slice(2, -2)}</strong>);
    } else if (jeton.startsWith("`")) {
      sortie.push(
        <code key={cle} className="apercu-code">
          {jeton.slice(1, -1)}
        </code>,
      );
    } else if (jeton.startsWith("[")) {
      const r = /^\[([^\]]+)\]\(([^)\s]+)\)$/.exec(jeton);
      if (!r) sortie.push(jeton);
      else {
        const [, libelle, href] = r;
        sortie.push(
          href.startsWith("/") ? (
            <Link key={cle} href={href} className="apercu-lien">
              {libelle}
            </Link>
          ) : (
            <a key={cle} href={href} className="apercu-lien" rel="noopener noreferrer nofollow" target="_blank">
              {libelle}
            </a>
          ),
        );
      }
    } else {
      sortie.push(<em key={cle}>{jeton.slice(1, -1)}</em>);
    }
    dernier = debut + jeton.length;
  }
  if (dernier < texte.length) sortie.push(texte.slice(dernier));
  return sortie;
}

const cellule = (ligne: string) => ligne.replace(/^\s*\|/, "").replace(/\|\s*$/, "").split("|").map((c) => c.trim());
const estSeparateur = (ligne: string) => /^\s*\|?[\s:|-]+\|?\s*$/.test(ligne) && ligne.includes("-");

export default function ApercuMarkdown({ texte }: { texte: string }) {
  const lignes = texte.replace(/\r/g, "").split("\n");
  const blocs: ReactNode[] = [];
  let paragraphe: string[] = [];
  let liste: string[] = [];
  let listeOrdonnee = false;
  let tableau: string[][] = [];
  let n = 0;
  const cle = () => `b${n++}`;

  const viderParagraphe = () => {
    if (!paragraphe.length) return;
    const t = paragraphe.join(" ").trim();
    if (t) blocs.push(<p key={cle()}>{enLigne(t, cle())}</p>);
    paragraphe = [];
  };
  const viderListe = () => {
    if (!liste.length) return;
    const items = liste.map((item, i) => <li key={i}>{enLigne(item, `l${n}-${i}`)}</li>);
    blocs.push(
      listeOrdonnee ? (
        <ol key={cle()} className="apercu-liste">
          {items}
        </ol>
      ) : (
        <ul key={cle()} className="apercu-liste">
          {items}
        </ul>
      ),
    );
    liste = [];
  };
  const viderTableau = () => {
    if (!tableau.length) return;
    const [entete, ...corps] = tableau.filter((r) => !r.every((c) => /^:?-{2,}:?$/.test(c)));
    blocs.push(
      <div key={cle()} className="apercu-tableau">
        <table>
          {entete && (
            <thead>
              <tr>
                {entete.map((c, i) => (
                  <th key={i}>{enLigne(c, `t${n}-${i}`)}</th>
                ))}
              </tr>
            </thead>
          )}
          <tbody>
            {corps.map((ligne, i) => (
              <tr key={i}>
                {ligne.map((c, j) => (
                  <td key={j}>{enLigne(c, `d${i}-${j}`)}</td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>,
    );
    tableau = [];
  };
  const viderTout = () => {
    viderParagraphe();
    viderListe();
    viderTableau();
  };

  for (const brute of lignes) {
    const ligne = brute.trimEnd();
    const nue = ligne.trim();

    if (!nue) {
      viderParagraphe();
      viderListe();
      viderTableau();
      continue;
    }
    if (/^!\[[^\]]*\]\([^)]*\)/.test(nue)) {
      // image illustrant le chapitre : non servie dans l'aperçu
      viderTout();
      continue;
    }
    if (nue.startsWith("|")) {
      viderParagraphe();
      viderListe();
      tableau.push(cellule(nue));
      continue;
    }
    if (tableau.length) viderTableau();

    if (nue.startsWith("#")) {
      viderTout();
      const niveau = Math.min((nue.match(/^#+/) ?? ["#"])[0].length, 4);
      const contenu = nue.replace(/^#+\s*/, "");
      const Tag = (niveau === 1 ? "h3" : niveau === 2 ? "h4" : "h5") as "h3" | "h4" | "h5";
      blocs.push(
        <Tag key={cle()} className={`apercu-titre apercu-titre--${niveau}`}>
          {enLigne(contenu, cle())}
        </Tag>,
      );
      continue;
    }
    if (/^(-{3,}|\*{3,})$/.test(nue)) {
      viderTout();
      blocs.push(<hr key={cle()} className="hairline" style={{ margin: "24px 0" }} />);
      continue;
    }
    if (/^[-*+]\s+/.test(nue)) {
      viderParagraphe();
      if (liste.length && listeOrdonnee) viderListe();
      listeOrdonnee = false;
      liste.push(nue.replace(/^[-*+]\s+/, ""));
      continue;
    }
    // listes numérotées : « ۱. » (persan) ou « 1. »
    if (/^[0-9\u06F0-\u06F9]+[.)]\s+/.test(nue)) {
      viderParagraphe();
      if (liste.length && !listeOrdonnee) viderListe();
      listeOrdonnee = true;
      liste.push(nue.replace(/^[0-9\u06F0-\u06F9]+[.)]\s+/, ""));
      continue;
    }
    if (liste.length) viderListe();
    if (nue.startsWith(">")) {
      viderParagraphe();
      blocs.push(
        <blockquote key={cle()} className="apercu-citation">
          {enLigne(nue.replace(/^>\s?/, ""), cle())}
        </blockquote>,
      );
      continue;
    }
    paragraphe.push(nue);
  }
  viderTout();

  return (
    <div className="apercu-md">
      {blocs}
      <style>{`
        .apercu-md > *:first-child { margin-block-start: 0; }
        .apercu-md p { margin: 0 0 0.9em; }
        .apercu-titre { line-height: 1.7; margin: 1.4em 0 0.5em; color: var(--heading); }
        .apercu-titre--1 { font-size: 1.16rem; }
        .apercu-titre--2 { font-size: 1.06rem; }
        .apercu-titre--3 { font-size: 0.98rem; }
        .apercu-liste { margin: 0 0 1em; padding-inline-start: 1.2em; }
        .apercu-liste li { margin-block-end: 4px; line-height: 1.95; }
        .apercu-citation {
          margin: 0 0 1em;
          padding: 10px 16px;
          border-inline-start: 3px solid var(--accent);
          background: var(--surface);
          border-radius: var(--radius-s);
          color: var(--text-muted);
        }
        .apercu-code {
          font-size: 0.86em;
          padding: 1px 5px;
          border-radius: 5px;
          background: var(--surface);
          border: 1px solid var(--border);
          direction: ltr;
          display: inline-block;
        }
        .apercu-lien { color: var(--link); text-decoration: underline; text-underline-offset: 3px; }
        .apercu-tableau { overflow-x: auto; margin: 0 0 1.1em; }
        .apercu-tableau table { border-collapse: collapse; inline-size: 100%; font-size: 0.88rem; }
        .apercu-tableau th,
        .apercu-tableau td {
          border: 1px solid var(--border);
          padding: 7px 10px;
          text-align: start;
          line-height: 1.8;
        }
        .apercu-tableau th { background: var(--surface); font-weight: 800; }
      `}</style>
    </div>
  );
}
