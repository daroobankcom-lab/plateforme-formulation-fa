# Tableau de formule, bilan massique, précision et mise à l'échelle

[@SCREEN: Feuille de formule vierge à cinq colonnes — matière, fonction, pourcentage, masse pour 500 g, tolérance — puis une balance de précision.]

## Ouverture : une formule doit se calculer, se peser et se refaire

Bienvenue dans la cinquième partie de la Formation 01. Nous avons jusqu'ici raisonné sur des fonctions et des interactions. Nous allons maintenant passer à la quantité, c'est-à-dire au document qui permet à une autre personne de refaire exactement le même produit.

Une formule n'est pas une liste de pourcentages. C'est un système de trois documents cohérents : le tableau de formule, qui décrit la composition et son bilan ; la feuille de pesée, qui traduit la composition en masses réelles pour une taille de lot donnée ; et le mode opératoire, qui décrit l'ordre et les conditions. Si l'un des trois manque, la reproductibilité n'est pas assurée.

Cette partie est la plus « arithmétique » du programme, et c'est volontaire. La majorité des écarts entre deux lots ne viennent pas d'une erreur de conception, mais d'un calcul de conversion, d'une pesée hors portée utile, ou d'un bilan qui ne ferme pas.

## 1. Quelle quantité exprime le pourcentage ?

### 1.1 La convention de base

En cosmétique, les pourcentages de formule sont massiques : ils expriment la masse d'un ingrédient pour cent unités de masse de produit fini. Un produit à 5 % de glycérine contient 5 g de glycérine pour 100 g de produit, et non 5 mL pour 100 mL.

Cette convention a une conséquence immédiate : les pourcentages ne s'additionnent en volumes que si les masses volumiques sont connues. Un tableau de formule en volumes n'est pas un tableau de formule, c'est une recette approximative.

### 1.2 Les quatre bases à distinguer

| Base | Définition | Usage |
|---|---|---|
| Produit fini | Masse totale du produit emballé | Formule, étiquetage, bilan |
| Phase | Masse de la phase avant mélange | Calcul de préparation |
| Matière livrée | Masse réellement pesée | Feuille de pesée |
| Matière active | Fraction fonctionnelle | Sécurité, allégations |

Une formule professionnelle comporte au minimum la colonne « matière livrée » et, pour les ingrédients concernés, une colonne « matière active ». Les deux colonnes ne se confondent jamais.

### 1.3 Le cas de l'eau ajoutée et de l'eau totale

L'eau peut provenir de plusieurs sources : eau ajoutée, eau contenue dans les matières premières, eau de constitution de certains hydrates. L'étiquetage déclare l'eau en tant qu'ingrédient, mais le bilan de fabrication doit tenir compte de toute l'eau introduite.

Un écart fréquent apparaît lorsque l'on ajuste la formule en ajoutant de l'eau pour compenser une perte : si l'on ne recalcule pas, le total dépasse 100 % et la concentration de tous les autres ingrédients baisse silencieusement.

## 2. Fermer le bilan massique sans changer une matière au hasard

### 2.1 La règle du bouclage

Le bilan massique exige que la somme des pourcentages soit exactement égale à 100,000. Lorsque ce n'est pas le cas, il existe trois causes possibles : une erreur d'arrondi, une ligne dupliquée ou oubliée, ou une conversion de base incorrecte.

La méthode de travail est la suivante. On calcule d'abord la somme des lignes « fixes », c'est-à-dire les ingrédients dont la quantité est dictée par la performance. On attribue ensuite la différence à la ligne d'ajustement, généralement l'eau. On vérifie enfin que la ligne d'ajustement reste dans une plage acceptable : si elle devient négative ou très faible, c'est la formule qui est mal équilibrée.

### 2.2 Exemple de bilan complet

| Matière | Fonction | % (livré) | % (actif) | Masse pour 500 g |
|---|---|---|---|---|
| Eau purifiée | Véhicule | 68,600 | — | 343,000 g |
| Glycérine | Humectant | 5,000 | 5,000 | 25,000 g |
| Propanediol | Humectant | 3,000 | 3,000 | 15,000 g |
| Polymère réticulé | Gélifiant | 0,600 | 0,600 | 3,000 g |
| Gomme xanthane | Épaississant | 0,300 | 0,300 | 1,500 g |
| EDTA disodique | Chélatant | 0,100 | 0,100 | 0,500 g |
| Glycérine (phase B) | Humectant | 2,000 | 2,000 | 10,000 g |
| Émulsifiant (68 % actif) | Émulsifiant | 5,882 | 4,000 | 29,410 g |
| Alcool gras | Co-émulsifiant | 2,500 | 2,500 | 12,500 g |
| Triglycéride | Émollient | 8,000 | 8,000 | 40,000 g |
| Diméthicone | Toucher | 2,000 | 2,000 | 10,000 g |
| Conservateur | Protection | 0,800 | 0,800 | 4,000 g |
| Ajusteur de pH | Réglage | 0,218 | 0,218 | 1,090 g |
| **Total** | | **100,000** | | **500,000 g** |

Vérification du total : 68,600 + 5,000 + 3,000 + 0,600 + 0,300 + 0,100 + 2,000 + 5,882 + 2,500 + 8,000 + 2,000 + 0,800 + 0,218 = 99,000. Il manque 1,000. La ligne d'eau doit donc être portée à 69,600 % pour fermer le bilan à 100,000 %. Cet exemple illustre exactement l'erreur décrite : le total a été posé à 100 % sans vérifier la somme, et un contrôle systématique l'a détecté.

### 2.3 Le contrôle en trois points

Trois contrôles suffisent à sécuriser un tableau. Le premier est la somme de la colonne livrée, qui doit valoir 100,000. Le second est la cohérence de la colonne actif : pour chaque ligne où une teneur est connue, la valeur affichée doit être inférieure ou égale à la valeur livrée. Le troisième est la cohérence de la feuille de pesée, dont la somme doit égaler la masse du lot.

## 3. Mise à l'échelle mathématique vers 500 grammes

### 3.1 Le principe

Pour passer d'une formule en pourcentages à une feuille de pesée, on multiplie chaque pourcentage par la masse du lot et on divise par cent : masse = (pourcentage × masse du lot) / 100. Pour un lot de 500 g, un ingrédient à 0,300 % donne 0,300 × 500 / 100 = 1,500 g.

Cette opération est exacte mathématiquement et insuffisante pratiquement, car elle suppose qu'aucune perte n'existe. Nous verrons au paragraphe 4 comment traiter les pertes.

### 3.2 Le tableau de mise à l'échelle

| Pourcentage | 100 g | 500 g | 2 000 g | 10 kg |
|---|---|---|---|---|
| 0,100 | 0,100 g | 0,500 g | 2,00 g | 10,0 g |
| 0,300 | 0,300 g | 1,500 g | 6,00 g | 30,0 g |
| 0,600 | 0,600 g | 3,000 g | 12,0 g | 60,0 g |
| 2,000 | 2,000 g | 10,00 g | 40,0 g | 200 g |
| 5,000 | 5,000 g | 25,00 g | 100 g | 500 g |
| 68,600 | 68,60 g | 343,0 g | 1 372 g | 6,86 kg |

### 3.3 La limite pratique de la mise à l'échelle

Multiplier les quantités ne multiplie pas les contraintes de l'équipement. Un lot de 100 g se prépare dans un bécher avec un agitateur magnétique ; un lot de 10 kg exige une cuve avec un mobile adapté, un contrôle thermique et un prélèvement représentatif. À partir d'une certaine taille, la géométrie de l'équipement change la structure du produit.

Le seuil n'est pas universel : il dépend de la rhéologie et de la finesse recherchée. Pour une émulsion fine, le passage de 1 kg à 10 kg modifie souvent la taille de goutte, donc la texture, même si les pourcentages sont identiques.

## 4. Pertes de procédé : pas de facteur universel de cinq pour cent

### 4.1 Différents types de pertes

Les pertes peuvent être classées en cinq familles. Les pertes de transfert, qui restent sur les parois et dans les tuyaux. Les pertes d'évaporation, pour les composés volatils et l'eau pendant les phases chaudes. Les pertes de filtration ou de tamisage. Les pertes d'échantillonnage, pour les prélèvements de contrôle. Enfin les pertes de rejet, lorsqu'une partie du lot est écartée.

### 4.2 Le calcul de la taille de lot

Plutôt que d'appliquer un facteur de perte arbitraire, on calcule la taille de lot nécessaire pour obtenir la quantité voulue de produit conforme : masse à préparer = masse cible / (1 − taux de perte). Si le taux de perte mesuré est de 3 % et que l'on veut 500 g de produit fini, il faut préparer 500 / 0,97 = 515,5 g.

Ce calcul ne change pas les pourcentages, il change la masse totale. Il doit donc être fait sur la feuille de pesée, pas sur le tableau de formule.

### 4.3 Le taux de perte se mesure, il ne se suppose pas

| Source de perte | Méthode de mesure | Ordre de grandeur indicatif |
|---|---|---|
| Transfert de cuve | Pesée avant et après | 1 – 3 % selon la rhéologie |
| Évaporation à chaud | Pesée en cours de procédé | Variable, mesurable |
| Échantillonnage | Masse des prélèvements | 0,5 – 1 % |
| Rétention dans les filtres | Pesée du filtre avant/après | Dépend du produit |
| Rejet de contrôle | Décision qualité | Variable |

Les ordres de grandeur indiqués sont des repères de pratique industrielle, pas des valeurs normatives. Chaque atelier doit mesurer ses propres pertes sur plusieurs lots avant d'inscrire un taux dans une procédure.

## 5. Quelle balance convient à une petite pesée ?

### 5.1 Trois grandeurs caractérisent une balance

La portée maximale, c'est-à-dire la masse la plus élevée mesurable. La résolution, ou échelon de lecture, notée d, qui est la plus petite variation affichable. Et la répétabilité, qui décrit la dispersion des résultats sur des pesées répétées de la même masse.

La portée utile, ou poids minimal, est la masse en dessous de laquelle l'incertitude relative devient incompatible avec l'usage. Une règle de pratique courante consiste à ne pas descendre sous vingt fois la résolution : pour une balance de résolution 1 mg, on évite de peser moins de 20 mg. Cette règle est une approximation ; les référentiels métrologiques proposent des critères plus fins, fondés sur la répétabilité mesurée et sur l'exigence d'incertitude relative.

### 5.2 Le calcul d'incertitude relative

Si la résolution est de 1 mg et que l'on pèse 50 mg, l'incertitude liée à l'affichage seule représente 1/50 = 2 %. Si l'on pèse 500 mg, elle représente 0,2 %. Si l'on pèse 5 g, elle représente 0,02 %.

Ce calcul ne prend pas en compte la dérive, l'excentration, la sensibilité à la température ou les vibrations, mais il fixe un ordre de grandeur. Il explique pourquoi une petite quantité d'actif ne se pèse pas directement sur une balance de portée 5 kg.

### 5.3 Le tableau de choix

| Masse à peser | Balance recommandée | Résolution | Incertitude indicative |
|---|---|---|---|
| > 100 g | Portée 5 kg | 0,1 g | 0,1 % |
| 10 – 100 g | Portée 2 kg | 0,01 g | 0,1 % |
| 1 – 10 g | Portée 200 g | 0,001 g | 0,1 % |
| 20 – 1 000 mg | Portée 50 g | 0,01 mg | 0,05 % |
| < 20 mg | Prédilution obligatoire | — | — |

### 5.4 Les erreurs de pesée les plus fréquentes

Peser dans un récipient non taré, ou tarer puis changer de récipient. Peser un produit chaud, ce qui crée des courants de convection et fait dériver la lecture. Négliger l'électricité statique pour les poudres fines. Utiliser une balance non nivelée. Poser le récipient en dehors du plateau. Oublier de fermer la porte d'une balance à carter.

Chacune de ces erreurs produit un écart qui peut dépasser la tolérance, sans que l'opérateur s'en aperçoive. La formation des opérateurs et la vérification périodique de la balance sont les deux seules protections efficaces.

## 6. Quand et comment utiliser une prédilution

### 6.1 Les trois situations

Une prédilution se justifie dans trois situations. Lorsque la quantité à peser est inférieure à la portée utile de la balance disponible. Lorsque la dispersion d'une petite quantité dans un grand volume ne peut pas être homogène. Lorsque la matière est très visqueuse ou très pulvérulente et difficile à répartir.

### 6.2 Le calcul complet, avec vérification du bilan

Objectif : introduire 0,050 % d'un actif dans un lot de 2 000 g, soit 1,000 g d'actif. La balance disponible a une portée utile de 20 mg.

Étape 1, choisir la concentration du prémélange. Un prémélange à 5 % permet de peser 20,00 g pour obtenir 1,000 g d'actif. Un prémélange à 10 % permet de peser 10,00 g. Le second est plus précis relativement, mais plus concentré à homogénéiser.

Étape 2, préparer le prémélange. Pour 100,00 g à 10 % : 10,00 g d'actif et 90,00 g de support. Le support doit être une matière déjà présente dans la formule, sinon le bilan change.

Étape 3, prélever 10,00 g du prémélange, qui contiennent 1,000 g d'actif.

Étape 4, corriger le bilan. Le prémélange apporte 9,000 g de support, qu'il faut déduire de la ligne correspondante. Si le support est l'eau, la ligne eau diminue de 9,000 g.

Étape 5, tracer. Le prémélange porte un identifiant, une date, une masse réelle, la teneur visée et la teneur calculée, l'opérateur et la balance utilisée.

| Élément | Valeur | Contrôle |
|---|---|---|
| Actif visé dans le lot | 1,000 g | 0,050 % de 2 000 g |
| Teneur du prémélange | 10,00 % | Pesée : 10,00 g + 90,00 g |
| Masse de prémélange prélevée | 10,00 g | Contient 1,000 g d'actif |
| Support apporté | 9,000 g | Déduit de la ligne eau |
| Masse totale du lot | 2 000 g | Inchangée |

### 6.3 Les erreurs de prédilution

Oublier de déduire le support du bilan, ce qui fait dépasser 100 %. Préparer le prémélange dans un support incompatible avec la suite. Ne pas homogénéiser suffisamment, ce qui rend la teneur réelle différente de la teneur visée. Ne pas tracer le prémélange, ce qui rend le lot inexploitable. Préparer un prémélange trop concentré pour être homogène.

## 7. Le sens des instructions de fabrication

### 7.1 Trois niveaux de lecture

Une instruction de fabrication se lit à trois niveaux. Le niveau de l'action : que fait-on ? Le niveau de la condition : à quelle température, à quelle vitesse, pendant combien de temps ? Le niveau du critère : comment sait-on que l'action est réussie ?

Une instruction qui ne comporte que le premier niveau n'est pas une instruction, c'est une intention. « Ajouter la phase huileuse » ne dit ni à quelle température, ni à quelle vitesse, ni comment reconnaître que l'émulsion est formée.

### 7.2 Exemple de réécriture

Version initiale : « chauffer les phases, émulsionner, refroidir, ajouter le reste ».

Version corrigée : « chauffer la phase aqueuse à 75 ± 2 °C sous agitation à 300 tr·min⁻¹ ; chauffer la phase huileuse à 75 ± 2 °C ; verser la phase huileuse dans la phase aqueuse en trois minutes sous agitation à 800 tr·min⁻¹ ; maintenir 10 minutes à 75 °C ; refroidir à 2 °C·min⁻¹ jusqu'à 40 °C sous agitation à 400 tr·min⁻¹ ; ajouter les matières thermosensibles à 40 °C ; refroidir à 25 °C ; laisser reposer 24 heures avant contrôle ».

La seconde version est vérifiable, transmissible et comparable. Elle permet aussi de reproduire un défaut, ce qui est la condition pour le corriger.

## 8. Trois notions de lot à ne pas mélanger

| Notion | Définition | Usage |
|---|---|---|
| Lot de fabrication | Quantité produite en une opération | Traçabilité, libération |
| Lot analytique | Échantillon homogène soumis à essai | Résultats |
| Lot pilote | Lot de taille intermédiaire | Transfert d'échelle |

Un lot analytique prélevé incorrectement ne représente pas le lot de fabrication, même s'il est homogène en apparence. Le plan de prélèvement fait donc partie de la méthode, pas de la logistique.

## 9. Atelier guidé : construire et vérifier la feuille d'un lot de 500 g

### 9.1 Déroulé

Chaque participant reçoit un tableau de formule de treize lignes et doit produire une feuille de pesée complète. Durée : vingt-cinq minutes. Trois pièges sont volontairement introduits : une teneur en matière active différente de 100 %, une quantité inférieure à la portée utile, et une somme qui ne fait pas 100,000.

### 9.2 Grille de correction

| Point de contrôle | Critère de réussite |
|---|---|
| Somme des pourcentages | 100,000 exactement |
| Conversion matière active | Colonne dédiée, calcul vérifié |
| Masse pour 500 g | Cohérente avec les pourcentages |
| Petite pesée | Prédilution prévue et calculée |
| Support du prémélange | Déduit du bilan |
| Balance | Résolution adaptée à chaque pesée |
| Tolérance | Exprimée en valeur absolue et relative |
| Traçabilité | Identifiant, date, opérateur, balance |

### 9.3 Ce que l'atelier révèle

Trois erreurs reviennent systématiquement. La conversion de matière active est faite dans le sens inverse, ce qui donne une quantité trop faible. La prédilution est calculée sans déduire le support, ce qui fait dépasser 100 %. La tolérance est exprimée en pourcentage relatif alors qu'elle devrait être exprimée en valeur absolue pour les petites pesées.

## 10. Tolérances de pesée : comment les exprimer

Une tolérance de pesée doit être exprimée de manière à être vérifiable. Trois formes coexistent : la tolérance absolue, par exemple ± 0,010 g ; la tolérance relative, par exemple ± 1 % ; et la tolérance combinée, par exemple « ± 1 % ou ± 0,010 g, la plus grande des deux ».

La forme combinée est la plus utile, car elle évite les tolérances impossibles sur les petites masses et les tolérances inutilement serrées sur les grandes. Pour une pesée de 10 g, ± 1 % vaut ± 0,100 g ; pour une pesée de 0,050 g, ± 1 % vaut ± 0,0005 g, ce qui est inférieur à la résolution de la plupart des balances. La forme combinée retient alors ± 0,010 g.

| Masse pesée | Tolérance relative 1 % | Tolérance combinée |
|---|---|---|
| 500 g | ± 5,0 g | ± 5,0 g |
| 50 g | ± 0,50 g | ± 0,50 g |
| 5 g | ± 0,050 g | ± 0,050 g |
| 0,5 g | ± 0,005 g | ± 0,010 g |
| 0,05 g | ± 0,0005 g | ± 0,010 g |

## 11. Neuf pièges fréquents

1. Écrire une formule dont la somme ne fait pas exactement 100,000.
2. Mélanger matière livrée et matière active dans une même colonne.
3. Calculer une mise à l'échelle sans vérifier la portée utile de la balance.
4. Appliquer un facteur de perte universel sans mesure.
5. Préparer une prédilution sans déduire le support du bilan.
6. Peser un produit chaud et attribuer la dérive à la matière.
7. Exprimer une tolérance relative sans plancher absolu.
8. Confondre lot de fabrication, lot analytique et lot pilote.
9. Rédiger une instruction sans condition ni critère.

## 12. Auto-évaluation

**1. Un pourcentage de formule est-il massique ou volumique ?** Massique.

**2. Combien pèse-t-on d'un ingrédient à 0,300 % pour un lot de 500 g ?** 1,500 g.

**3. Que faire si la somme des pourcentages vaut 99,000 ?** Identifier la cause avant d'ajuster : ligne manquante, conversion ou arrondi.

**4. Pourquoi éviter de peser 10 mg sur une balance de résolution 1 mg ?** Parce que l'incertitude d'affichage atteindrait 10 % de la masse pesée.

**5. Que signifie une tolérance « ± 1 % ou ± 0,010 g, la plus grande » ?** Elle évite une tolérance impossible sur les petites masses tout en restant stricte sur les grandes.

**6. Pourquoi un lot pilote est-il nécessaire ?** Parce que les phénomènes de mélange, de cisaillement et de transfert thermique changent avec la taille.

**7. Quelle est la différence entre masse à préparer et masse cible ?** La masse à préparer tient compte des pertes ; la masse cible est celle du produit fini.

**8. Que doit contenir une instruction de fabrication ?** L'action, la condition et le critère de réussite.

**9. Pourquoi tracer un prémélange ?** Parce que sans traçabilité, la teneur réelle du lot est indéterminée.

## 13. Glossaire

**Bilan massique** : vérification que la somme des masses introduites égale la masse produite.
**Portée utile** : masse minimale pesable avec une incertitude acceptable.
**Résolution** : plus petite variation affichable d'un instrument.
**Prémélange** : dilution intermédiaire destinée à faciliter une pesée ou une dispersion.
**Tolérance** : écart maximal accepté autour d'une valeur cible.
**Lot de fabrication** : ensemble produit en une opération, identifiable et traçable.

## Conclusion et transition

Nous savons maintenant transformer une composition en feuille de pesée vérifiable, fermer un bilan, choisir une balance, préparer une prédilution et exprimer une tolérance. Ces compétences paraissent techniques, mais elles portent la reproductibilité de tout le programme.

Dans la partie 06, nous passerons du tableau à l'opération : décrire les opérations unitaires, justifier les températures, comprendre la formation de l'émulsion et le refroidissement, introduire les matières sensibles au bon moment, et écrire un protocole qui permette une comparaison valide entre deux essais.

## Références vérifiées

1. Harris, G. L. NISTIR 6969: Selected Laboratory and Measurement Practices and Procedures to Support Basic Mass Calibrations, NIST, 2019. DOI : 10.6028/NIST.IR.6969-2019.
2. EURACHEM/CITAC. Quantifying Uncertainty in Analytical Measurement, Guide CG 4.
3. Barel, A. O.; Paye, M.; Maibach, H. I., eds. *Handbook of Cosmetic Science and Technology*, 4e éd., CRC Press, 2014.
4. ISO 22716:2007. Bonnes pratiques de fabrication des cosmétiques.
5. ISO/IEC 17025:2017. Exigences générales concernant la compétence des laboratoires d'étalonnage et d'essais.
6. Organisation internationale de métrologie légale. OIML R 76, instruments de pesage à fonctionnement non automatique.
7. Pharmacopée européenne, chapitre général sur le pesage analytique.

## 14. Masse volumique : la conversion que l'on oublie

### 14.1 Deux grandeurs, deux usages

La masse volumique, notée ρ, relie masse et volume : ρ = m / V. Elle s'exprime en g·cm⁻³ ou g·mL⁻¹, valeurs numériquement identiques. La densité relative est le rapport de la masse volumique du produit à celle de l'eau à 4 °C ; elle est sans dimension.

En formulation, la masse volumique sert à trois choses : convertir un volume de prélèvement en masse, calculer la masse d'un produit conditionné dans un volume donné, et vérifier la cohérence d'un dosage par pompe volumétrique.

### 14.2 Exemples chiffrés

Une formule de densité 1,02 g·mL⁻¹, conditionnée dans un flacon de 50 mL : la masse de produit est de 50 × 1,02 = 51,0 g. Un pot de 200 mL contient 204 g.

Un prélèvement de 20 mL pour un essai de viscosité correspond à 20,4 g, et non à 20 g. Si l'essai est exprimé en masse, cette différence de 2 % se retrouve dans le résultat.

Une pompe volumétrique délivre 0,25 mL par coup. Pour une phase huileuse de densité 0,91 g·mL⁻¹, chaque coup apporte 0,2275 g. Pour atteindre 45,5 g, il faut 200 coups exactement.

### 14.3 La masse volumique dépend de la température

L'eau passe de 0,9982 g·mL⁻¹ à 20 °C à 0,9922 g·mL⁻¹ à 40 °C, soit une variation de 0,6 %. Les huiles varient davantage : un triglycéride de densité 0,918 à 20 °C peut tomber à 0,900 à 40 °C.

Conséquence pratique : toute conversion volume-masse doit préciser la température. Un tableau qui indique « 1 mL = 1,02 g » sans température est incomplet, et l'erreur induite peut atteindre plusieurs pour cent pour les corps gras.

| Produit | ρ à 20 °C (g·mL⁻¹) | ρ à 40 °C (g·mL⁻¹) | Variation |
|---|---|---|---|
| Eau | 0,998 | 0,992 | − 0,6 % |
| Glycérine | 1,261 | 1,254 | − 0,6 % |
| Triglycéride végétal | 0,918 | 0,900 | − 2,0 % |
| Émulsion H/E type | 1,02 | 1,01 | − 1,0 % |

## 15. Arrondis et propagation des incertitudes

### 15.1 La règle d'arrondi d'un tableau de formule

Un tableau de formule s'écrit avec trois décimales de pourcentage, ce qui correspond à 10 ppm. Ce choix n'est pas arbitraire : il permet de représenter les actifs introduits à 0,010 % sans perte de signification, tout en gardant une somme exactement égale à 100,000.

L'arrondi doit être fait ligne par ligne, puis la différence résiduelle doit être absorbée par la ligne d'ajustement. On n'arrondit jamais le total, on arrondit les lignes et on ajuste l'eau.

### 15.2 L'accumulation des erreurs de pesée

Supposons un lot de 500 g préparé avec quatre pesées : 343,0 g d'eau tolérée à ± 0,5 g, 25,00 g de glycérine à ± 0,13 g, 3,000 g de polymère à ± 0,015 g et 0,500 g d'EDTA à ± 0,005 g.

L'erreur absolue maximale cumulée est de 0,5 + 0,13 + 0,015 + 0,005 = 0,650 g sur 500 g, soit 0,13 % de la masse totale. Cette valeur reste faible, mais elle ne renseigne pas sur la composition : une erreur de 0,13 g sur 0,500 g d'EDTA représenterait 26 % de la ligne.

C'est la distinction essentielle entre erreur sur la masse totale et erreur sur la composition. Une erreur absolue identique n'a pas le même poids selon la ligne concernée.

### 15.3 L'erreur relative par ligne

| Ligne | Masse (g) | Tolérance absolue (g) | Erreur relative |
|---|---|---|---|
| Eau | 343,0 | ± 0,5 | ± 0,15 % |
| Glycérine | 25,00 | ± 0,13 | ± 0,52 % |
| Polymère | 3,000 | ± 0,015 | ± 0,50 % |
| EDTA | 0,500 | ± 0,005 | ± 1,00 % |
| Actif | 0,050 | ± 0,005 | ± 10,00 % |

La dernière ligne est celle qui pose problème. Une tolérance de 10 % sur un actif est rarement acceptable pour une revendication. Deux solutions existent : réduire la tolérance absolue en utilisant une balance plus fine, ou augmenter la masse pesée par une prédilution.

## 16. Rendement, pertes et réconciliation de masse

### 16.1 Le rendement de fabrication

Le rendement est le rapport entre la masse de produit conforme obtenue et la masse de matières chargées : rendement = masse obtenue / masse chargée × 100. Il ne se confond pas avec la conformité : un lot peut avoir un bon rendement et être non conforme, ou un rendement faible et être parfaitement conforme.

### 16.2 Exemple de réconciliation

Matières chargées : 515,50 g. Produit obtenu et conditionné : 498,20 g. Écart : 17,30 g, soit 3,36 %.

| Poste de perte | Masse (g) | Méthode de mesure |
|---|---|---|
| Rétention sur parois et mobile | 8,40 | Pesée de la cuve avant/après |
| Prélèvements de contrôle | 4,00 | Pesée des échantillons |
| Rétention dans le filtre | 3,20 | Pesée du filtre |
| Évaporation à chaud | 1,70 | Pesée en cours de procédé |
| **Total** | **17,30** | |

La réconciliation est complète lorsque la somme des postes de perte égale l'écart global. Un écart non expliqué supérieur à 1 % de la masse chargée doit déclencher une investigation : il peut révéler une erreur de pesée, une fuite, un double comptage ou une erreur de saisie.

### 16.3 L'effet du rendement sur le coût

Si le coût matière chargé est de 2,65 €·kg⁻¹ et que la masse chargée est de 0,5155 kg, le coût chargé est de 1,366 €. Rapporté à la masse conforme de 0,4982 kg, le coût matière réel devient 2,742 €·kg⁻¹, soit une hausse de 3,5 %.

Ce calcul montre qu'un rendement médiocre se paie deux fois : une fois en matières perdues, une fois en coût unitaire. Il montre aussi qu'un rendement affiché sans réconciliation n'a pas de valeur analytique.

## 17. Structure d'une feuille de pesée professionnelle

Une feuille de pesée comporte douze colonnes et un en-tête.

L'en-tête porte : le numéro de lot, la date, le code de la formule et sa version, la masse théorique du lot, l'identité de l'opérateur et celle du contrôleur.

Les colonnes sont : le numéro de ligne, le code matière, la désignation, le numéro de lot de la matière première, la fonction, le pourcentage, la masse théorique, la tolérance, la masse réelle, l'écart, la balance utilisée et la signature.

| Colonne | Rôle | Erreur si absente |
|---|---|---|
| Lot matière | Traçabilité amont | Impossibilité de rappel |
| Fonction | Compréhension | Erreur d'ordre d'introduction |
| Masse théorique | Référence | Aucun contrôle possible |
| Tolérance | Critère | Acceptation arbitraire |
| Masse réelle | Preuve | Pas de réconciliation |
| Balance | Métrologie | Pas d'analyse d'écart |
| Signature | Responsabilité | Pas de double contrôle |

La double signature n'est pas une formalité. Elle matérialise le contrôle à quatre yeux sur les pesées critiques, c'est-à-dire celles dont une erreur affecte un attribut critique du produit.

## 18. Contrôle métrologique : trois vérifications simples

### 18.1 La vérification de justesse

On pèse un poids étalon de masse connue, proche de la portée utile ou de la masse habituellement pesée. L'écart mesuré doit rester dans la tolérance définie par le fabricant, généralement exprimée en échelons.

### 18.2 Le test d'excentration

On place le même poids étalon successivement au centre du plateau, puis à quatre positions proches des bords. L'écart entre les lectures doit rester dans la tolérance. Un écart important révèle un défaut de nivellement ou un problème de cellule de mesure.

### 18.3 Le suivi par carte de contrôle

On pèse quotidiennement un poids de contrôle et l'on reporte la valeur sur une carte. Les limites d'alerte sont souvent posées à deux écarts-types et les limites d'action à trois. Une dérive progressive signale un besoin de maintenance avant que la balance ne sorte des tolérances.

| Vérification | Fréquence indicative | Critère |
|---|---|---|
| Justesse sur poids étalon | Quotidienne | Écart ≤ tolérance constructeur |
| Excentration | Périodique | Écart ≤ tolérance |
| Carte de contrôle | Quotidienne | Pas de tendance sur 7 points |
| Étalonnage externe | Annuelle | Certificat tracé |

## 19. Revue réglementaire du tableau de formule

### 19.1 L'ordre INCI

L'étiquetage liste les ingrédients par ordre de concentration décroissante, jusqu'à 1 %. En dessous de 1 %, l'ordre est libre. Les colorants peuvent être listés dans n'importe quel ordre, après les autres ingrédients. Les parfums et arômes sont désignés globalement, sauf les allergènes soumis à déclaration.

### 19.2 Les allergènes de parfum

Le règlement (CE) n° 1223/2009 impose la déclaration de certaines substances allergènes lorsque leur concentration dépasse 0,001 % dans les produits sans rinçage et 0,01 % dans les produits à rincer. La teneur doit donc être connue au niveau de la formule, ce qui suppose que le fournisseur du parfum ait communiqué la composition allergénique.

### 19.3 Les nanomatériaux

Les ingrédients sous forme de nanomatériaux doivent être déclarés avec le suffixe « nano » entre parenthèses. Cette exigence impose de connaître la distribution de taille des matières reçues, ce qui n'est pas toujours documenté par le fournisseur.

### 19.4 Les restrictions de l'annexe III

Certaines substances sont soumises à des restrictions de concentration, de zone d'application ou de catégorie de produit. La revue du tableau de formule doit vérifier chaque ligne concernée contre l'annexe III et ses conditions d'emploi, et non contre une valeur mémorisée.

| Point de revue | Source | Vérification |
|---|---|---|
| Ordre de déclaration | Règlement 1223/2009, art. 19 | Concentrations décroissantes |
| Allergènes | Art. 19, seuils 0,001 / 0,01 % | Teneur connue |
| Nanomatériaux | Art. 19 et art. 16 | Suffixe « nano » |
| Restrictions | Annexe III | Concentration et conditions |
| Substances interdites | Annexe II | Absence |

## 20. Versionnage de la formule

Une formule change. Chaque changement doit être tracé par une version, une date, un motif et un auteur. Trois types de changements se distinguent : le changement de présentation (aucune modification de composition), le changement mineur (substitution de grade à composition équivalente), et le changement majeur (modification de composition ou de procédé).

Un changement majeur impose une réévaluation de la stabilité et de la sécurité. Un changement mineur impose au minimum une vérification de la conformité réglementaire et un essai de confirmation.

L'erreur la plus fréquente n'est pas le changement lui-même, mais la coexistence de deux versions en circulation. La règle est donc simple : une seule version active, identifiée, et un archivage des versions antérieures consultables.

## 21. Transfert vers la production : six points à figer

Le transfert n'est pas une simple communication de recette. Six points doivent être figés avant le premier lot industriel.

Premier point : la correspondance des matières premières entre le laboratoire et la production, y compris les grades et les fournisseurs. Deuxièmement : la correspondance des équipements, avec les paramètres équivalents. Troisièmement : les tolérances de pesée adaptées aux balances industrielles. Quatrièmement : les points de contrôle en cours de procédé. Cinquièmement : les critères de libération. Sixièmement : le plan d'échantillonnage.

| Point | Question à trancher | Risque si non tranché |
|---|---|---|
| Matières | Même grade ? | Texture différente |
| Équipement | Paramètre équivalent ? | Émulsion plus grossière |
| Pesée | Tolérance réaliste ? | Non-conformité systématique |
| Contrôles | Que mesure-t-on ? | Dérive non détectée |
| Libération | Critères ? | Produit libéré à tort |
| Échantillons | Combien, où ? | Lot non représentatif |

## 22. Atelier guidé 2 : un lot qui ne ferme pas

### 22.1 Les données

Masse théorique du lot : 2 000 g. Masse obtenue : 1 952 g. Pertes documentées : prélèvements 6 g, rétention cuve 12 g. Écart expliqué : 18 g. Écart observé : 48 g. Écart inexpliqué : 30 g, soit 1,5 % de la masse théorique.

### 22.2 Les hypothèses à tester

Première hypothèse : une erreur de pesée sur une ligne. On recontrôle la somme des masses réelles de la feuille. Deuxième hypothèse : une évaporation non mesurée, si le procédé comporte une phase chaude longue. Troisième hypothèse : une erreur d'unité, par exemple un ingrédient pesé en grammes au lieu de milligrammes. Quatrième hypothèse : une perte lors du transfert vers le conditionnement, non comptabilisée. Cinquième hypothèse : une erreur de saisie dans la masse obtenue.

### 22.3 La démarche

On commence par la vérification documentaire, qui coûte quelques minutes. On passe ensuite à la vérification métrologique, puis à l'examen du procédé. L'ordre n'est pas arbitraire : il va du moins coûteux au plus coûteux.

| Étape | Vérification | Coût | Probabilité de trouver |
|---|---|---|---|
| 1 | Somme de la feuille de pesée | Nul | Élevée |
| 2 | Recalcul des conversions | Nul | Élevée |
| 3 | Relecture des unités | Nul | Moyenne |
| 4 | Pesée de contrôle des restes | Faible | Moyenne |
| 5 | Examen du procédé | Moyen | Faible |

### 22.4 Ce que l'atelier révèle

Dans la majorité des cas, l'écart inexpliqué se trouve à l'étape 1 ou 2. La démarche coûteuse est souvent engagée d'emblée, alors que la vérification documentaire aurait suffi. L'atelier installe donc un réflexe : avant d'accuser le procédé, vérifier les chiffres.

## 23. Six conversions d'unités à maîtriser

| Conversion | Facteur | Piège |
|---|---|---|
| % → ppm | × 10 000 | Confondre ppm massique et volumique |
| mg → g | ÷ 1 000 | Décalage de trois décimale |
| mL → L | ÷ 1 000 | |
| g·L⁻¹ → % | ÷ 10 | |
| mPa·s → Pa·s | ÷ 1 000 | |
| meq·g⁻¹ → mmol·g⁻¹ | dépend de la valence | Oublier la valence |

Le piège du ppm mérite un exemple. Un ingrédient à 0,001 % correspond à 10 ppm. Dans 1 kg de produit, cela représente 10 mg. Si l'on pèse 10 mg sur une balance de résolution 1 mg, l'incertitude d'affichage atteint 10 % : la prédilution n'est pas une option, c'est une nécessité.

## 24. Synthèse : les cinq vérifications avant de lancer un lot

Première vérification : la somme des pourcentages vaut 100,000 et la ligne d'ajustement est positive.

Deuxième vérification : chaque ligne dont la teneur en matière active est inférieure à 100 % a été convertie, et la colonne correspondante est renseignée.

Troisième vérification : chaque masse pesée est supérieure à la portée utile de la balance choisie, ou une prédilution est prévue avec déduction du support.

Quatrième vérification : les tolérances sont exprimées en valeur absolue, ou en forme combinée avec plancher absolu.

Cinquième vérification : la somme des masses de la feuille égale la masse du lot, pertes de procédé incluses.

Cinq vérifications, dix minutes, et la plupart des écarts de lot disparaissent avant la première pesée.

## 25. Le rôle de l'ajusteur de pH dans la feuille de pesée

L'ajusteur de pH figure toujours en fin de formule, avec une quantité souvent faible et parfois variable. Trois méthodes de traitement existent.

La première inscrit une quantité fixe, déterminée lors du développement. Elle est simple et reproductible, mais fragile : une variation de la matière première acide ou basique peut faire sortir le pH de la cible.

La deuxième inscrit une quantité cible avec une tolérance large, et laisse l'opérateur ajuster jusqu'au pH visé. Elle est robuste, mais la composition finale varie d'un lot à l'autre.

La troisième inscrit une quantité nulle dans le tableau et traite l'ajusteur comme une matière de correction, pesée jusqu'à obtention du pH. Cette méthode est la plus rigoureuse du point de vue du pH et la moins rigoureuse du point de vue de la composition ; elle est réservée aux produits où le pH est l'attribut critique.

| Méthode | Quantité dans le tableau | Avantage | Limite |
|---|---|---|---|
| Fixe | Valeur déterminée | Composition constante | pH variable |
| Cible + tolérance | Valeur avec plage | Compromis | Deux variables |
| Correction | Nulle | pH exact | Composition variable |

Quelle que soit la méthode, la quantité réellement pesée doit figurer sur la feuille, et son impact sur le bilan doit être absorbé par une ligne d'eau. Sans cela, le bilan ne ferme plus et la teneur de tous les autres ingrédients baisse de la quantité ajoutée.

## 26. L'eau purifiée : une matière première à spécifier

L'eau est l'ingrédient le plus abondant de nombreuses formules, et le moins spécifié dans les documents de développement. Pourtant sa qualité conditionne la stabilité et la conservation.

Quatre paramètres méritent une spécification. La conductivité, qui reflète la teneur en ions : une eau purifiée se situe typiquement en dessous de quelques microsiemens par centimètre. La teneur en carbone organique total, qui reflète la charge organique résiduelle. Le comptage microbien, avec une limite d'alerte et une limite d'action. Enfin l'absence de biomasse dans les boucles de distribution.

| Paramètre | Grandeur | Conséquence si non maîtrisé |
|---|---|---|
| Conductivité | µS·cm⁻¹ | Interaction avec gélifiants ioniques |
| COT | ppb | Nourriture microbienne |
| Comptage | UFC·mL⁻¹ | Contamination du lot |
| Biofilm | Présence | Contamination chronique |

Un exemple concret : un polymère réticulé neutralisé est sensible aux ions. Une eau dont la conductivité augmente brutalement peut faire chuter la viscosité du lot sans qu'aucune matière première n'ait changé. La cause est dans l'eau, pas dans la formule.

## 27. Prélèvement : la partie invisible de la mesure

Un prélèvement non représentatif rend toute mesure inutilisable, y compris une mesure parfaitement exacte. Trois questions se posent : où prélever, quand prélever, et comment prélever.

Où : pour un produit en cuve agitée, plusieurs points sont définis, en haut, au milieu et en bas, et les prélèvements sont parfois mélangés. Pour un produit conditionné, le prélèvement se fait sur des unités réparties dans le lot.

Quand : après homogénéisation et refroidissement, mais avant que le produit ne s'immobilise dans les tuyaux. Un prélèvement en début de transfert ne représente que le début du transfert.

Comment : avec un dispositif propre, rincé avec le produit lui-même, et sans créer de mousse dans le cas des produits tensioactifs. Une spatule essuyée n'est pas un dispositif de prélèvement.

| Erreur | Effet | Correction |
|---|---|---|
| Prélèvement en surface | Sous-estimation des grains | Prélèvement en profondeur |
| Prélèvement à chaud | Viscosité fausse | Attendre 25 °C |
| Récipient non rincé | Contamination | Rinçage au produit |
| Échantillon unique | Non-représentatif | Plan d'échantillonnage |

## 28. Poids net et tolérance de remplissage

Le poids net déclaré n'est pas la masse exacte de chaque unité : c'est la masse que l'unité doit atteindre, avec une tolérance légale et une variabilité de remplissage. Deux notions se distinguent : la tolérance réglementaire, qui porte sur l'écart entre le poids net déclaré et le poids net réel d'un lot, et la variabilité de la remplisseuse, qui décrit la dispersion entre unités.

Un exemple aide à voir l'enjeu. Une émulsion de densité 1,02 g·mL⁻¹ est déclarée à 50 mL. Le poids net déclaré est de 51,0 g. Si la remplisseuse a une variabilité de ± 1,5 %, les unités varient de 50,2 à 51,8 g. La moyenne du lot doit rester supérieure ou égale à la valeur déclarée, ce qui impose en pratique de viser légèrement au-dessus.

| Grandeur | Valeur | Remarque |
|---|---|---|
| Volume déclaré | 50 mL | Mention d'étiquetage |
| Densité | 1,02 g·mL⁻¹ | Mesurée à 20 °C |
| Poids net déclaré | 51,0 g | Volume × densité |
| Variabilité de remplissage | ± 1,5 % | À mesurer sur 30 unités |
| Cible de réglage | 51,5 g | Marge de sécurité |

Notez le lien avec la partie 05 : la densité n'est pas un détail d'étiquetage, c'est le pont entre la formule massique et le volume annoncé au consommateur.

## 29. Cas guidé 3 : du lot de 250 g au lot pilote de 5 kg

### 29.1 Le point de départ

Une formule a été mise au point sur des lots de 250 g dans un bécher de 400 mL, avec un agitateur à hélice de 40 mm tournant à 600 tr·min⁻¹. Le lot pilote visé est de 5 kg dans une cuve de 10 L, avec un mobile de 100 mm.

### 29.2 Ce qui change

Premièrement la géométrie : le rapport entre le diamètre du mobile et celui de la cuve change, donc le régime d'écoulement change. Deuxièmement la vitesse en bout de pale : elle passe de 1,26 m·s⁻¹ à 3,14 m·s⁻¹ si l'on garde la même vitesse de rotation, ce qui double le cisaillement maximal. Troisièmement les transferts thermiques : la surface d'échange par unité de volume diminue, donc le chauffage et le refroidissement sont plus lents.

| Grandeur | Bécher 250 g | Cuve 5 kg | Variation |
|---|---|---|---|
| Diamètre du mobile | 40 mm | 100 mm | × 2,5 |
| Vitesse de rotation | 600 tr·min⁻¹ | 600 tr·min⁻¹ | Identique |
| Vitesse en bout de pale | 1,26 m·s⁻¹ | 3,14 m·s⁻¹ | × 2,5 |
| Volume | 0,25 L | 5 L | × 20 |
| Surface spécifique | Élevée | Faible | Baisse |

### 29.3 La stratégie de transfert

On ne cherche pas à reproduire la vitesse de rotation, on cherche à reproduire la grandeur qui gouverne le phénomène. Pour une émulsion formée sous cisaillement, c'est la vitesse en bout de pale ou la contrainte appliquée. Pour un mélange d'homogénéisation, c'est le temps de mélange, souvent relié au nombre de renouvellements de volume.

La démarche pratique consiste à identifier la grandeur pertinente, à calculer sa valeur au laboratoire, puis à déterminer le paramètre machine qui la reproduit à l'échelle pilote. Deux essais suffisent généralement à valider l'équivalence, à condition de mesurer la même caractéristique : taille de goutte, viscosité, ou aspect.

### 29.4 Ce que le pilote révèle presque toujours

Trois écarts sont classiques. La texture est plus épaisse, parce que le mélange est moins énergique à volume égal et que l'air est moins incorporé. La taille de goutte est plus grande, parce que le cisaillement est plus hétérogène dans une grande cuve. La couleur est légèrement différente, parce que le temps passé à température élevée est plus long.

Ces trois écarts ne sont pas des défauts : ce sont des informations. Ils indiquent quelles grandeurs doivent être suivies en routine de production.

## 30. Auto-évaluation complémentaire

**10. Pourquoi la densité doit-elle être accompagnée de sa température ?** Parce qu'elle varie de façon significative avec la température, surtout pour les corps gras.

**11. Quelle est la différence entre erreur sur la masse totale et erreur sur la composition ?** Une même erreur absolue peut être négligeable sur une ligne majeure et majeure sur une ligne mineure.

**12. Que signifie un écart inexpliqué de 1,5 % entre masse chargée et masse obtenue ?** Qu'une perte n'est pas documentée : erreur de pesée, évaporation, transfert ou saisie.

**13. Pourquoi une feuille de pesée comporte-t-elle le numéro de lot de chaque matière ?** Pour permettre la traçabilité amont et le rappel en cas de défaut fournisseur.

**14. Quel est l'intérêt du test d'excentration ?** Il détecte un défaut de nivellement ou de cellule que la vérification au centre ne voit pas.

**15. Quand un ingrédient peut-il être listé sans respecter l'ordre décroissant ?** En dessous de 1 % de concentration, et pour les colorants.

**16. Quel seuil déclenche la mention d'un allergène de parfum ?** 0,001 % dans un produit sans rinçage, 0,01 % dans un produit à rincer.

**17. Pourquoi un changement de grade est-il un changement de formule ?** Parce que la teneur en matière active et les impuretés peuvent différer.

**18. Quelle grandeur reproduit-on lors d'un changement d'échelle pour une émulsion ?** Celle qui gouverne la formation des gouttes, par exemple la vitesse en bout de pale ou la contrainte appliquée.

**19. Pourquoi l'eau doit-elle figurer dans la spécification des matières premières ?** Parce que sa conductivité et sa charge organique modifient la viscosité et la conservation.

**20. Combien de vérifications avant de lancer un lot, et lesquelles ?** Cinq : somme, conversion d'activité, portée utile, tolérances, cohérence des masses.

## Références complémentaires

8. OIML R 87, Quantité de produit dans les préemballages.
9. Pharmacopée européenne, monographie « Eau purifiée ».
10. Règlement (CE) n° 1223/2009 du Parlement européen et du Conseil, articles 16 et 19, annexes II et III.
11. ISO 22716:2007, chapitres sur les matières premières et la production.
12. Taylor, J. R. *An Introduction to Error Analysis*, 2e éd., University Science Books, 1997.

## Conclusion élargie : ce que cette partie rend possible

Une partie consacrée au tableau de formule paraît austère. Elle rend pourtant possible tout le reste du programme. Sans bilan qui ferme, une étude de stabilité porte sur un produit indéterminé. Sans conversion d'activité, une évaluation de sécurité porte sur une dose inconnue. Sans tolérance exprimée, un contrôle de conformité devient une appréciation personnelle.

Le critère de réussite de cette partie est simple : une personne extérieure, disposant de la seule feuille de pesée, doit pouvoir reconstituer le lot et retrouver les mêmes grandeurs mesurées. Si elle ne le peut pas, c'est le document qui est en cause, pas la compétence de l'opérateur.
