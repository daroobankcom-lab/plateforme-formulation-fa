## 43. Étude de cas complète : transfert d'une émulsion de 20 litres à 200 litres

Cette étude de cas reprend les notions des sections 4 à 18 et 25 à 42. Toutes les données sont fictives et pédagogiques. Elles ne représentent aucun produit réel.

**Contexte.** Une émulsion huile dans eau de référence est fabriquée à 20 litres sur un pilote : agitateur de diamètre D₁ = 0,15 m, vitesse N₁ = 500 tr/min. La production prévoit une cuve de 200 litres. Le volume est multiplié par 10 ; en géométrie semblable, le diamètre de l'agitateur est donc multiplié par 10^(1/3) ≈ 2,15, soit D₂ ≈ 0,32 m.

**Données du pilote (lot de référence).** D50 en volume de 2,0 µm ; viscosité de 12 000 mPa·s ; aucune séparation après quatre semaines à 40 °C.

**Question de transfert.** Quelle vitesse régler sur la cuve de 200 litres ? Deux règles sont candidates : vitesse en bout de pale constante, ou puissance par volume constante.

## 44. Calcul des deux points de départ

Règle de bout de pale constante : N₂ = N₁ × (D₁ ÷ D₂) = 500 × (0,15 ÷ 0,32) ≈ 234 tr/min. La valeur retenue, arrondie, est 232 tr/min avec D₂ = 0,323 m, qui donne exactement la même vitesse de pale qu'au pilote, soit environ 3,9 m/s (π × 0,15 × 8,33 ≈ π × 0,323 × 3,87).

Règle de puissance par volume constante : N₂ = N₁ × (D₁ ÷ D₂)^(2/3) = 500 × (0,464)^(2/3) ≈ 300 tr/min.

Pour comparer, calculez le rapport P/V obtenu avec la règle de bout de pale. Le rapport de puissance est (N₂/N₁)³ × (D₂/D₁)⁵ ; le rapport de volume est (D₂/D₁)³. Le rapport P/V vaut donc (N₂/N₁)³ × (D₂/D₁)². Avec N₂/N₁ ≈ 0,464 et D₂/D₁ ≈ 2,15, on obtient 0,100 × 4,64 ≈ 0,46. La cuve de 200 litres dissiperait donc, par unité de volume, environ 46 % de l'énergie du pilote. Avec la règle de puissance constante, ce rapport vaut 1 par construction.

## 45. Quelle règle choisir

Le choix dépend du mécanisme qui limite la qualité de l'émulsion. Deux situations sont à distinguer :

- si la taille de goutte est gouvernée par le cisaillement local près de l'agitateur, la règle de bout de pale est une bonne hypothèse de départ ;
- si la taille de goutte dépend de l'énergie moyenne dans la cuve, la règle de puissance par volume est plus sûre.

Dans cette étude, la séparation observée après transfert suggère que l'énergie moyenne est insuffisante (voir section 25). La règle de puissance par volume constante est donc le choix raisonnable pour un premier essai, à condition de vérifier la vitesse maximale admise par l'agitateur et la puissance installée.

## 46. Plan de confirmation sur l'échelle intermédiaire

Un essai de 60 litres, avec un agitateur de diamètre intermédiaire, permet de valider l'hypothèse avant la cuve de 200 litres. Le plan minimal est le suivant :

- deux conditions de vitesse : 232 tr/min (bout de pale) et 300 tr/min (P/V constant), en plus du lot de référence à 20 litres ;
- un lot par condition, avec les mêmes matières et le même ordre d'addition ;
- mesure de la taille de goutte (D50 et D90 en volume), de la viscosité et du comportement après une semaine à 40 °C, avec témoin.

Le critère d'acceptation est fixé avant l'essai : D50 entre 1,7 et 2,3 µm, aucune séparation visible après une semaine à 40 °C, viscosité comprise entre 10 000 et 14 000 mPa·s. Ces valeurs sont pédagogiques.

## 47. Résultats fictifs de l'essai intermédiaire

| Condition | N (tr/min) | D50 (µm) | D90 (µm) | Viscosité (mPa·s) | Séparation à 1 semaine, 40 °C |
|---|---|---|---|---|---|
| Référence 20 L | 500 | 2,0 | 3,6 | 12 000 | aucune |
| 60 L, bout de pale | 232 | 2,5 | 4,8 | 11 500 | faible crémage |
| 60 L, P/V constant | 300 | 2,1 | 3,8 | 11 900 | aucune |

Lecture : la condition à 232 tr/min reproduit l'effet observé en production. Le D50 augmente, le D90 augmente davantage, et un crémage apparaît. La condition à 300 tr/min reste dans les critères. Un seul essai par condition ne suffit pas pour une décision de production ; il faut au moins trois lots (section 34).

## 48. Décision et plan de production

Décision proposée : fixer la vitesse de la cuve de 200 litres à 300 tr/min, sous réserve de trois lots de validation consécutifs dans les critères. Mettre à jour le procédé maître (section 32) avec la vitesse, la durée et le point d'addition retenus. Enregistrer la puissance absorbée réelle pendant les trois lots.

Ne pas corriger la formule pour compenser le crémage observé en 232 tr/min. Le problème vient du procédé, et une formule modifiée serait un nouveau produit à évaluer séparément.

## 49. Ce que cette étude montre

- Une règle d'échelle est un point de départ, pas une garantie.
- Les deux règles produisent des résultats différents dont l'écart se calcule (ici un rapport P/V de 0,46 contre 1).
- La décision s'appuie sur un essai intermédiaire, puis sur des lots de validation, et non sur un calcul seul.
- Le dossier de transfert doit contenir les deux hypothèses, les résultats de chacune et la raison du choix.

## 50. Corrigé de l'exercice P1 : vitesse pour un volume triplé

Un pilote de 10 litres, de diamètre D₁ = 0,12 m, tourne à 400 tr/min. La cuve cible a un volume triple et le même rapport géométrique. Calculer la vitesse avec la règle de bout de pale constante.

Corrigé : le diamètre est multiplié par 3^(1/3) ≈ 1,44, donc D₂ ≈ 0,173 m. Vitesse : N₂ = 400 × (0,12 ÷ 0,173) ≈ 277 tr/min.

## 51. Corrigé de l'exercice P2 : rapport de puissance

Avec les données de la section 50, calculer le rapport de puissance absorbée P₂/P₁ si la vitesse est celle de la règle de bout de pale.

Corrigé : P₂/P₁ = (N₂/N₁)³ × (D₂/D₁)⁵ = (0,6925)³ × (1,44)⁵ ≈ 0,332 × 6,2 ≈ 2,06. La puissance absorbée est donc environ deux fois celle du pilote, alors que le volume a triplé.

## 52. Corrigé de l'exercice P3 : temps de mélange

Un traceur atteint 95 % de l'homogénéité finale en 40 secondes à 500 tr/min, sur le pilote. Estimer le temps à 300 tr/min, en supposant que le temps de mélange varie comme l'inverse de la vitesse.

Corrigé : t₂ = 40 × (500 ÷ 300) ≈ 67 secondes. Cette estimation est une règle de premier ordre. Elle doit être vérifiée par mesure sur l'équipement cible, car elle ignore la géométrie et la viscosité.

## 53. Corrigé de l'exercice P4 : lecture d'un écart

Un lot industriel présente une taille de goutte D90 deux fois plus grande que la référence, mais un D50 identique. Quelle hypothèse est la plus probable ?

Corrigé : une distribution élargie avec un D50 stable indique une population de grosses gouttes peu nombreuses. Cela peut venir d'un mélange inhomogène, d'un point d'addition mal placé, ou d'un prélèvement qui ne représente pas la cuve. Avant de conclure, comparer les prélèvements à deux positions (section 17) et vérifier la mesure (section 24).

## 54. QCM de la partie

**QCM 1.** Dans la règle de puissance par volume constante, la vitesse varie comme :
(a) D⁻¹ ; (b) D⁻²/³ ; (c) D⁻² ; (d) D⁰.
Réponse : (b). Voir section 5.

**QCM 2.** Un traceur atteint 95 % d'homogénéité en 40 s. Ce critère :
(a) est universel ; (b) doit être fixé avant l'essai ; (c) se déduit de la viscosité ; (d) n'est pas nécessaire.
Réponse : (b). Voir section 14.

**QCM 3.** Une mesure de viscosité à 25 °C est comparée à une référence à 20 °C. La conclusion immédiate est :
(a) le lot est meilleur ; (b) l'écart peut venir de la température ; (c) la formule a changé ; (d) le procédé est correct.
Réponse : (b). Voir section 26.

**QCM 4.** Une déviation constatée pendant un lot doit être :
(a) notée après la libération ; (b) enregistrée au moment où elle est constatée ; (c) ignorée si le lot passe ; (d) corrigée sans trace.
Réponse : (b). Voir section 37.

**QCM 5.** Trois lots de validation sont dans le critère. Cela permet de conclure :
(a) que le procédé est maîtrisé ; (b) que le procédé est probablement conforme, sous réserve de lots supplémentaires ; (c) que la variabilité est connue ; (d) que la revue après transfert est inutile.
Réponse : (b). Voir section 35.

## 55. Questions de réflexion, avec éléments de corrigé

**Q1.** Pourquoi la règle de bout de pale est-elle souvent préférée pour une première estimation ?
Éléments : elle conserve le cisaillement local de l'agitateur, elle est simple à calculer, et elle donne un point de départ facile à relier au pilote. Son défaut est qu'elle réduit l'énergie moyenne par volume.

**Q2.** Un lot de production est libéré avec un D90 légèrement au-dessus du critère, mais un D50 et une viscosité conformes. Que faites-vous ?
Éléments : la décision n'est pas automatique. Il faut évaluer si le D90 dépasse le seuil de la spécification, examiner la distribution, vérifier la mesure, et consigner la déviation. Une libération sans cette évaluation n'est pas acceptable.

**Q3.** Quelle information manquerait si le dossier de transfert ne contenait que les vitesses de consigne ?
Éléments : la vitesse réellement atteinte, la puissance absorbée, les températures effectives, l'ordre et le débit d'addition, et la position des prélèvements. Sans ces données, le lot ne peut pas être reproduit.
