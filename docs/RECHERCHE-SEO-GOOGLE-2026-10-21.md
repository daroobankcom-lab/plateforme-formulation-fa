# Recherche SEO Google et optimisation page par page — 21 octobre 2026

## Synthèse

Le site est en persan et porte sur la formulation cosmétique. Les requêtes ci-dessous sont donc des **cibles candidates en persan**, avec l’Iran comme marché de travail provisoire — à confirmer avec les données d’audience réelles. La recherche Google a servi à observer qualitativement les formulations et intentions de recherche; elle n’a pas fourni de mesure de positions, de clics ou de volumes.

Le périmètre du crawler SEO couvre **212 routes publiques éditoriales** (accueil, pages d’information, catalogues et fiches de cours, livres et articles; hors pages privées et parcours transactionnels dynamiques). Il comprend aussi `/login` et `/register`, explicitement `noindex` : au total, 201 routes indexables et 11 en `noindex` (neuf articles dont le corps est dupliqué, plus ces deux pages). La cartographie individuelle des routes, requêtes candidates, intentions et fondements du mapping est dans [`seo-page-map-fa-2026-10-21.csv`](seo-page-map-fa-2026-10-21.csv).

## Méthode et limites de mesure

- **Skills du dépôt :** inventaire des 320 fichiers `SKILL.md`, répartis dans 20 familles. L’examen approfondi a porté sur les consignes pertinentes pour le SEO Google, l’audit technique, la stratégie de contenu, le copywriting, la rédaction scientifique et l’expérience utilisateur. Les skills sans rapport direct avec ce travail n’ont pas été appliqués.
- **Google Search :** recherches qualitatives en persan, avec des paramètres de langue et de région `hl=fa&gl=ir`, sur notamment « آموزش فرمولاسیون آرایشی », « دوره فرمولاسیون آرایشی », « تولید محصولات آرایشی و بهداشتی », « فرمولاسیون کرم مرطوب کننده », « مواد اولیه آرایشی بهداشتی » et « فرمولاسیون شامپو ». Ces SERP servent à formuler des hypothèses d’intention et de vocabulaire, pas à affirmer un classement ou une demande chiffrée.
- **Google Trends :** quatre essais pour l’Iran et une fenêtre de cinq ans ont renvoyé HTTP 429. **Aucune courbe, tendance, saisonnalité ou valeur de volume Google Trends n’a donc été vérifiée.**
- Google Ads n’était pas configuré et aucun accès Search Console / analytics n’était disponible. Le ciblage Iran et les requêtes proposées devront être validés avec ces données lorsqu’elles seront accessibles.
- Les consignes Google consultées portent notamment sur le contenu utile, les titres et extraits descriptifs, ainsi que la lutte contre le bourrage et les contenus répétitifs : [Search Essentials](https://developers.google.com/search/docs/essentials), [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [title links](https://developers.google.com/search/docs/appearance/title-link), [snippets](https://developers.google.com/search/docs/appearance/snippet) et [spam policies](https://developers.google.com/search/docs/essentials/spam-policies).

Exemples de recherches Google consultées : [آموزش فرمولاسیون آرایشی](https://www.google.com/search?q=%D8%A2%D9%85%D9%88%D8%B2%D8%B4+%D9%81%D8%B1%D9%85%D9%88%D9%84%D8%A7%D8%B3%DB%8C%D9%88%D9%86+%D8%A2%D8%B1%D8%A7%DB%8C%D8%B4%DB%8C&hl=fa&gl=ir), [دوره فرمولاسیون آرایشی](https://www.google.com/search?q=%D8%AF%D9%88%D8%B1%D9%87+%D9%81%D8%B1%D9%85%D9%88%D9%84%D8%A7%D8%B3%DB%8C%D9%88%D9%86+%D8%A2%D8%B1%D8%A7%DB%8C%D8%B4%DB%8C&hl=fa&gl=ir), [فرمولاسیون کرم مرطوب کننده](https://www.google.com/search?q=%D9%81%D8%B1%D9%85%D9%88%D9%84%D8%A7%D8%B3%DB%8C%D9%88%D9%86+%DA%A9%D8%B1%D9%85+%D9%85%D8%B1%D8%B7%D9%88%D8%A8+%DA%A9%D9%86%D9%86%D8%AF%D9%87&hl=fa&gl=ir) et [فرمولاسیون شامپو](https://www.google.com/search?q=%D9%81%D8%B1%D9%85%D9%88%D9%84%D8%A7%D8%B3%DB%8C%D9%88%D9%86+%D8%B4%D8%A7%D9%85%D9%BE%D9%88&hl=fa&gl=ir). Google Trends [Explore — Iran, cinq ans](https://trends.google.com/trends/explore?date=today%205-y&geo=IR&q=%D8%A2%D9%85%D9%88%D8%B2%D8%B4%20%D9%81%D8%B1%D9%85%D9%88%D9%84%D8%A7%D8%B3%DB%8C%D9%88%D9%86%20%D8%A2%D8%B1%D8%A7%DB%8C%D8%B4%DB%8C) était inaccessible lors des contrôles.

## Requêtes candidates et intention par type de page

| Page / groupe | Requête principale candidate | Sujets secondaires possibles | Intention estimée |
|---|---|---|---|
| Accueil | آموزش فرمولاسیون آرایشی و بهداشتی | cours vidéo, informations sur classe en ligne et atelier présentiel, livres spécialisés | mixte / découverte |
| Catalogue des cours | دوره فرمولاسیون آرایشی و بهداشتی | cours vidéo, niveau, programme et durée | comparaison / commerciale |
| Fiche de cours | requête construite à partir du sujet propre à chaque cours | matières premières, niveau et programme affiché | comparaison / commerciale |
| Catalogue des livres | کتاب فرمولاسیون آرایشی و بهداشتی | PDF, soin peau et cheveux, matières premières, stabilité | comparaison / commerciale |
| Fiche de livre | requête construite à partir du titre et du sujet propre au livre | format et contenu décrits sur la fiche | transactionnelle |
| Classe en ligne | دوره آنلاین فرمولاسیون آرایشی | classe en ligne, cours vidéo | comparaison / commerciale; disponibilité à confirmer |
| Atelier présentiel | کارگاه حضوری فرمولاسیون آرایشی | crème, émulsion, shampooing et stabilité | information / prise de contact; disponibilité à confirmer |
| Blog et articles | une requête informationnelle spécifique à chaque sujet | formulation, matières premières, stabilité, contrôle qualité | informationnelle |
| Pages légales, connexion et inscription | pas de mot-clé commercial forcé | — | navigation / service |

Les requêtes candidates article par article, y compris les neuf articles en `noindex`, figurent dans le CSV. Il s’agit de **mapping sémantique** depuis les titres et extraits; ce ne sont pas des termes dont le volume ou la rentabilité a été démontré.

## Changements réalisés

- Relecture des métadonnées, titres et textes des pages principales, catalogues, fiches, blog, FAQ et contact; intégration de termes de formulation cosmétique aux endroits pertinents, sans ajouter de balise `meta keywords` ni répéter artificiellement les requêtes.
- Révision des articles pour retirer des blocs répétitifs ou des formulations génériques sans valeur propre au sujet. Le script rejouable [`clean-article-seo-boilerplate.py`](../scripts/clean-article-seo-boilerplate.py) documente les règles; son dry-run final ne trouvait plus de nettoyage supplémentaire.
- Les neuf articles dont le corps restait identique à celui de `why-cream-separates` restent accessibles mais passent en `noindex, follow`; ils sont retirés du sitemap, de l’index du blog et des recommandations d’articles liés. Ils ne doivent retrouver l’indexation qu’après rédaction et validation d’un contenu réellement distinct. `why-cream-separates` reste indexable.
- Le nom d’auteur répété et non étayé « équipe scientifique et laboratoire » a été remplacé sur les 113 articles par la mention neutre « تحریریه کاسمتیک‌پرو » (rédaction Kasmatic Pro).
- Les pages `/distance-learning` et `/in-person` présentent maintenant des sujets et des informations à demander, sans promettre de dates, de séances en direct, de replays, de certificats, de retours personnalisés, de capacités de laboratoire ou de tarifs non confirmés. Leur JSON-LD est de type `WebPage`, pas `Course`.
- La FAQ a été corrigée pour distinguer les 31 cours vidéo du catalogue d’une classe en direct non confirmée, préciser que les 55 livres sont référencés au format PDF, et ne pas garantir de certificat, de remise, de paiement échelonné ou de délai de support. La fiche de cours ne promet plus de certificat ni de support uniforme sans preuve publiée; la page de confidentialité n’affirme plus de réinitialisation de mot de passe par e-mail ni de délai de réponse non confirmé.
- Après retrait des blocs répétitifs, les articles comptent en moyenne 705,5 mots (médiane 689; minimum 565, maximum 911), contre 1 615 mots en moyenne dans la version initiale. Cette mesure décrit le corpus actuel; elle ne valide pas, à elle seule, la qualité scientifique ou l’exhaustivité de chaque article.
- Le sitemap et le rendu des articles respectent le statut `noindex`. Le générateur [`generate-seo-page-map.py`](../scripts/generate-seo-page-map.py) permet de régénérer le CSV de correspondance.

## Contrôles finaux

| Contrôle | Résultat |
|---|---:|
| Routes auditées / HTTP 200 | 212 / 212 |
| URL dans le sitemap | 201 |
| Problèmes SEO détectés par le crawler du dépôt | 0 |
| Titres `<title>` dupliqués | 0 |
| Liens internes morts | 0 |
| Canonical, OG title et OG image manquants | 0 |
| Images sans attribut `alt` | 0 |
| Pages sans JSON-LD | 2 (`/login` et `/register`, pages `noindex`) |
| `npm run typecheck` | réussi |
| `npm run build` | réussi |
| `npm run test:auth` | 41/41 réussis |
| `npm run test:security` | 37/37 réussis |
| `git diff --check` | réussi |

## À faire pour mesurer la performance réelle

1. Connecter Search Console et vérifier les impressions, clics, CTR et requêtes par page avant de modifier de nouveau le ciblage.
2. Refaire l’analyse Google Trends quand l’accès est disponible; comparer la région Iran à d’autres pays persanophones uniquement si les utilisateurs réels le justifient.
3. Rédiger et faire relire un contenu distinct pour chacun des neuf articles en `noindex` avant toute réindexation.
4. Confirmer les dates, villes, prix et modalités de tout atelier ou classe en direct, ainsi que les conditions de certificat et de support, puis ne publier que les éléments vérifiés.
5. Faire relire les affirmations techniques et réglementaires des articles et livres par une personne qualifiée. Le contrôle SEO ne constitue pas une validation scientifique, juridique, de sécurité ou de conformité.

**Conclusion :** le travail améliore la cohérence éditoriale et les signaux techniques observables localement; il ne permet pas de conclure à un volume de recherche, à une tendance Google Trends ou à un gain de classement.
