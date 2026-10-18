/**
 * Injection de données structurées (JSON-LD) pour les moteurs de recherche.
 * Usage : <JsonLd data={{ "@context": "https://schema.org", ... }} />
 *
 * SÉCURITÉ : le contenu est inséré tel quel dans un élément <script>, alors
 * que les titres et résumés proviennent de fichiers JSON éditables depuis
 * l'administration. La sérialisation passe donc par `jsonSur()` (lib/seo.ts),
 * qui échappe « < », « > » et « & » : sans cela, un titre contenant
 * « </script> » fermerait la balise et permettrait d'exécuter du JavaScript
 * chez tous les visiteurs de la page. Voir le skill « dompurify ».
 */
import { jsonSur } from "@/lib/seo";

export default function JsonLd({ data }: { data: Record<string, unknown> }) {
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: jsonSur(data) }}
    />
  );
}
