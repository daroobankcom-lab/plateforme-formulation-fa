# Formation 12 · Partie 03 — pH, spéciation et solubilité de l'acide salicylique

**Formation 12 — Formulation anti-acné et séborégulation ciblée**

**Niveau intermédiaire · 11 heures · Cette partie : 1 h 20 pédagogique (partie 3 sur 8)**

---

## Rappel des parties 01 et 02, et annonce du plan

La partie 01 a posé le cadre : l'acné est multifactorielle, un vocabulaire de lésions ne vaut pas diagnostic, et une allégation exige une preuve portant sur le produit fini. La partie 02 a appliqué ces distinctions à trois matières : l'acide salicylique, le Zinc PCA et la niacinamide. Elle a montré qu'une valeur de solubilité dans l'eau pure ne décrit pas une formule, et qu'un pH ne se lit pas comme une efficacité.

Cette partie prend l'acide salicylique comme cas d'étude et pose une question précise : comment le pH et la solubilité d'une matière se traduisent-ils dans une formule, et comment organiser un screening de paillasse pour répondre à une question de formulation sans sortir de ce que l'essai peut établir ?

Le plan suit la trame de la partie : relier pH et fraction non ionisée (section 1), solubilité, véhicule et dilution (section 2), plan d'essais de paillasse (section 3), interprétation des limites (section 4). Un atelier modulable (section 5) propose de lire une courbe de spéciation sans la surinterpréter. Un approfondissement (section 6) peut remplacer une discussion de même durée. Les calculs sont fictifs ; les valeurs de référence proviennent des sources de la partie 02.

> **Cadre de la formation.** Ce cours porte sur la formulation cosmétique. Il ne fournit ni diagnostic, ni traitement médical. Les prototypes aqueux non conservés ou non évalués ne sont pas destinés à l'usage humain. Aucun test cutané n'est proposé : les exercices utilisent des supports inertes, des éprouvettes et des flacons de laboratoire. Les données simulées sont identifiées ; aucun résultat n'est inventé. Les grades et la réglementation du marché visé doivent être vérifiés avant toute décision.

La partie 03 s'inscrit dans la séance officielle 2 (2 h 45), avec la partie 04. Pour cette partie pédagogique, la trame estimative est la suivante : 5 minutes d'ouverture et de rappel, 45 minutes d'exposé guidé, 20 minutes d'activité ou d'analyse, 5 minutes de retour et 5 minutes de synthèse.

## 1. Relier pH et fraction non ionisée

### 1.1 Un acide faible en solution

L'acide salicylique est un acide faible. Dans l'eau, il existe en équilibre entre sa forme non ionisée, notée HA, et sa forme ionisée, notée A⁻ (l'anion carboxylate). Cet équilibre se décrit par la constante d'acidité, pKa, qui indique le pH auquel les deux formes sont présentes à parts égales. Pour l'acide salicylique, le pKa est voisin de 2,97 à température ambiante en solution aqueuse diluée [1][2].

La relation qui relie la proportion de forme non ionisée au pH est celle de Henderson–Hasselbalch. Pour un acide faible en solution idéale diluée :

**fraction non ionisée = 1 ÷ (1 + 10^(pH − pKa))**

Cette formule donne la fraction de l'acide présente sous forme HA. Elle ne dit pas quelle quantité de matière est disponible sur la peau, quelle quantité pénètre, ni quel effet est obtenu. Elle décrit seulement un équilibre chimique dans un modèle simple.

### 1.2 Lire la relation

La relation a trois conséquences à retenir. Premièrement, quand le pH est égal au pKa, la moitié de l'acide est non ionisée : la fraction vaut 50 %. Deuxièmement, quand le pH est inférieur au pKa d'une unité, la forme non ionisée domine nettement ; quand il est supérieur d'une unité, la forme ionisée domine. Troisièmement, la transition n'est pas brutale : elle s'étale sur environ deux unités de pH autour du pKa.

Ces conséquences se lisent directement sur le tableau suivant, calculé à partir d'un pKa de 2,97.

**Tableau 1 · Fraction non ionisée (HA) en fonction du pH, calcul idéal, pKa = 2,97**

| pH | HA (%) | A⁻ (%) |
|---|---|---|
| 2,0 | 90,3 | 9,7 |
| 2,5 | 74,7 | 25,3 |
| 3,0 | 48,3 | 51,7 |
| 3,5 | 22,8 | 77,2 |
| 4,0 | 8,5 | 91,5 |
| 4,5 | 2,9 | 97,1 |
| 5,0 | 0,9 | 99,1 |
| 5,5 | 0,3 | 99,7 |
| 6,0 | 0,1 | 99,9 |

Les valeurs à pH 3, 4 et 5 sont celles de la trame : environ 48 % à pH 3, 8,5 % à pH 4 et moins de 1 % à pH 5. Elles décrivent une tendance de spéciation dans un modèle idéal. Elles ne décrivent pas une performance.

### 1.3 Calcul 1 : vérifier une valeur à pH 3 (fictif)

Un groupe veut vérifier la fraction non ionisée à pH 3, avec un pKa de 2,97.

- Différence pH − pKa : 3,00 − 2,97 = 0,03.
- Terme : 10^0,03 ≈ 1,072.
- Fraction non ionisée : 1 ÷ (1 + 1,072) = 1 ÷ 2,072 ≈ 0,483, soit 48,3 %.
- Fraction ionisée : 100 − 48,3 = 51,7 %.

**Lecture.** À pH 3, la moitié environ de l'acide est sous forme non ionisée. Ce résultat est sensible au pKa : un pKa à 3,20 donnerait une fraction non ionisée nettement plus élevée à pH 3 (≈ 61 % au lieu de 48 %), car le pH est alors plus proche du pKa. C'est la raison pour laquelle la source du pKa doit être notée.

### 1.4 Calcul 2 : vérifier une valeur à pH 4 (fictif)

- Différence pH − pKa : 4,00 − 2,97 = 1,03.
- Terme : 10^1,03 ≈ 10,72.
- Fraction non ionisée : 1 ÷ (1 + 10,72) = 1 ÷ 11,72 ≈ 0,085, soit 8,5 %.

**Lecture.** Une unité de pH de plus, par rapport à pH 3, réduit la fraction non ionisée d'un facteur voisin de six (48,3 ÷ 8,5 ≈ 5,7). Un écart d'une unité de pH n'est donc pas une petite variation : il modifie fortement la spéciation.

### 1.5 Calcul 3 : pH 3,5 et 4,5 (fictif)

Le calcul 3 est proposé comme exercice de contrôle dans l'atelier de la section 5. Les résultats sont donnés ici pour référence.

- À pH 3,5 : 10^(0,53) ≈ 3,39 ; fraction non ionisée = 1 ÷ 4,39 ≈ 22,8 %.
- À pH 4,5 : 10^(1,53) ≈ 33,9 ; fraction non ionisée = 1 ÷ 34,9 ≈ 2,9 %.
- Rapport des fractions non ionisées : 22,8 ÷ 2,9 ≈ 7,9.

**Lecture.** Le rapport n'est pas égal à 10, qui serait la valeur obtenue pour un écart d'une unité de pH si la fraction non ionisée était proportionnelle à 10^(−pH). La différence vient du terme « 1 + » au dénominateur, qui compte lorsque la forme ionisée devient majoritaire. Cette subtilité doit être comprise avant toute extrapolation.

### 1.6 Ce que le calcul suppose

La relation de Henderson–Hasselbalch repose sur des hypothèses qu'il faut écrire explicitement, car elles ne sont pas toujours vraies dans une formule réelle :

- **température de référence** : le pKa dépend de la température ; la valeur de 2,97 est donnée à température ambiante ;
- **activité assimilée à la concentration** : en solution concentrée ou en présence de sels, l'activité réelle diffère de la concentration ;
- **absence d'association** : l'acide peut former des agrégats ou des complexes avec d'autres composants ;
- **absence d'effet de solvant** : un co-solvant modifie le pKa apparent et la solubilité ;
- **système homogène** : le calcul suppose que le pH mesuré est celui de la phase où se trouve l'acide.

Dans une formule contenant du propylène glycol, de l'éthanol, un polymère ou un électrolyte, ces hypothèses peuvent ne plus tenir. Le calcul donne alors un ordre de grandeur, pas une prédiction.

### 1.7 Ce que le pH ne dit pas

Un pH plus bas augmente la proportion de forme non ionisée. Cela ne prouve pas que le produit est plus efficace, plus stable, mieux toléré ou plus adapté à la peau. Trois erreurs sont fréquentes : confondre spéciation et effet, oublier que l'acidité peut augmenter l'irritation, et oublier que l'effet dépend de la libération de la matière dans le véhicule. La section 4 reprend ces limites.

### 1.8 Mesurer le pH : un préalable

Le pH annoncé dans un calcul doit être celui que l'on mesure. La mesure se fait avec un appareil étalonné, à l'aide de solutions tampons de référence encadrant la gamme visée, à une température notée. Une mesure dans un échantillon concentré ou visqueux doit être décrite : dilution éventuelle, électrode utilisée, temps de stabilisation. Un pH « théorique » ne remplace pas une mesure.

Un écart entre le pH calculé et le pH mesuré doit être noté. Il peut venir de la composition réelle de la formule, de la présence de tampons naturels ou ajoutés, ou d'une erreur de préparation. Dans tous les cas, c'est un signal à traiter avant de comparer des séries d'essais.

### 1.9 Tracer la courbe de spéciation

Tracer soi-même la courbe est un exercice utile, car il oblige à choisir l'échelle et à placer le pKa. Un tracé minimal comporte un axe horizontal gradué de 2 à 6 par pas de 0,5 unité de pH, et un axe vertical de 0 à 100 % pour la fraction non ionisée. On place les points du tableau 1, on relie les points par une courbe régulière, et on marque le pKa à 2,97 par une verticale. La fraction vaut 50 % sur cette verticale, à la hauteur de l'horizontale 50 %.

Le tracé fait apparaître la forme en S de la courbe. Elle est presque horizontale à pH inférieur à 2, presque nulle à pH supérieur à 5, et sa partie la plus raide se situe entre pH 2,5 et 3,5. Une courbe qui ne passe pas par 50 % au pKa est erronée, et la première vérification d'un tracé consiste à contrôler ce point.

### 1.10 Lire une plage de pH plutôt qu'un point

Un résultat à un seul pH ne décrit pas une transition. Il vaut mieux raisonner par plage : entre pH 2,5 et 3,5, la fraction non ionisée passe d'environ 75 % à environ 23 % ; entre pH 3,5 et 4,5, elle passe d'environ 23 % à environ 3 %. Dans les deux cas, la variation est de l'ordre d'un facteur 3 à 8 pour une unité de pH. Le formulateur qui raisonne par plage sait qu'un petit écart de pH de préparation peut produire un changement sensible de spéciation, et qu'il doit donc mesurer et contrôler le pH avec soin.

## 2. Solubilité, véhicule et dilution

### 2.1 Une solubilité dépend de son système

La partie 02 a rappelé que l'acide salicylique est soluble à environ 2,24 mg/mL dans l'eau pure à 25 °C [1]. Dans une formule, cette valeur ne suffit pas. Le solvant change, la température change, la présence de tensioactifs, de polymères et de sels change, et le pH change la forme dissoute. Une matière peut donc être soluble dans un solvant concentré et précipiter lorsqu'on la diluerait dans l'eau.

La trame de cette partie pose la règle en termes simples : la solubilité mesurée dans un solvant concentré ne garantit pas la stabilité après ajout dans l'eau, incorporation dans un gel ou évaporation du co-solvant. Un précipité peut apparaître après refroidissement, dilution, changement de pH ou stockage. Le formulateur doit donc se poser une question précise avant de choisir une méthode.

### 2.2 Définir la question

« La solution est-elle stable ? » n'est pas une question suffisamment précise. Il faut décider ce que l'on mesure. Quatre questions sont distinctes :

- **clarté immédiate** : la solution est-elle limpide au moment de la préparation ?
- **maintien de dissolution** : reste-t-elle limpide après un temps défini, à une température définie ?
- **homogénéité** : la matière est-elle répartie de façon uniforme dans le produit, sans gradient ni dépôt ?
- **contenu dosé** : la quantité présente dans la phase analysée correspond-elle à la quantité ajoutée ?

Une cinquième question, la libération de la matière depuis le véhicule, relève d'un autre type d'essai et n'est pas abordée ici. Chaque réponse exige une méthode adaptée. Une observation visuelle répond à la clarté ; elle ne répond pas au contenu dosé. Un dosage répond au contenu ; il ne dit pas si la solution est sursaturée.

### 2.3 Solvant concentré, dilution, saturation

Un formulateur prépare souvent une solution mère concentrée dans un co-solvant, puis la dilue dans la phase aqueuse. Cette étape est critique : le co-solvant maintient la matière en solution dans la solution mère, mais la dilution réduit sa concentration en co-solvant et peut faire dépasser la limite de solubilité du système final.

Pour raisonner, on utilise un indice de saturation simple :

**indice de saturation S = concentration du prototype ÷ solubilité de référence dans le système considéré**

Si S est supérieur à 1, le prototype est au-dessus de la solubilité de référence. Ce n'est pas une preuve de précipitation : une solution peut rester limpide, sursaturée, pendant un temps variable. Ce n'est pas non plus une preuve de stabilité. C'est une alerte qui impose un essai.

### 2.4 Calcul 4 : dilution d'une solution mère (fictif)

Une solution mère fictive contient 200 mg/mL d'acide salicylique dans un co-solvant. On prélève 1 mL et on le dilue dans 9 mL d'eau pour obtenir 10 mL de solution finale.

- Quantité d'acide dans le prélèvement : 200 mg/mL × 1 mL = 200 mg.
- Volume final : 1 mL + 9 mL = 10 mL.
- Concentration finale : 200 mg ÷ 10 mL = 20 mg/mL.
- Facteur de dilution : 200 ÷ 20 = 10.

**Lecture.** La concentration finale de 20 mg/mL est identique à celle du calcul 1 de la partie 02. Par rapport à la solubilité de référence dans l'eau pure (2,24 mg/mL), l'indice de saturation vaut : S = 20 ÷ 2,24 ≈ 8,9. Le prototype est donc très au-dessus de la solubilité de référence. Une précipitation est attendue dans l'eau pure ; elle peut être retardée par le co-solvant résiduel, mais l'essai doit la vérifier.

### 2.5 Calcul 5 : ajuster la concentration (fictif)

Le groupe souhaite un prototype final à 2,0 mg/mL dans une phase aqueuse de 10 mL, à partir de la même solution mère à 200 mg/mL.

- Quantité d'acide visée : 2,0 mg/mL × 10 mL = 20 mg.
- Volume de solution mère nécessaire : 20 mg ÷ 200 mg/mL = 0,10 mL.
- Volume d'eau complémentaire : 10,00 − 0,10 = 9,90 mL.
- Indice de saturation : S = 2,0 ÷ 2,24 ≈ 0,89.

**Lecture.** Dans l'eau pure, ce prototype est sous la solubilité de référence. Cela ne garantit pas la stabilité en présence de polymères, de sels ou d'un pH différent, mais le risque de précipitation est nettement plus faible que dans le calcul 4. Le volume de 0,10 mL est difficile à mesurer avec précision : le groupe devrait préférer une solution mère plus diluée, ou une masse pesée.

### 2.6 Véhicule et ordre d'incorporation

Le véhicule contrôle la solubilité, la viscosité, le pH et la cinétique de dissolution. L'ordre d'incorporation compte autant que la composition. Une matière ajoutée trop vite à une phase visqueuse peut former des agrégats qui se dissolvent lentement, ce qui donne une fausse impression de stabilité si l'observation est faite trop tôt. Une matière ajoutée à une phase trop chaude peut se dégrader ou précipiter au refroidissement.

Le protocole doit donc noter l'ordre d'ajout, la température de chaque étape, le temps d'agitation et le temps de repos avant observation. Une formule qui n'est pas reproductible dans son ordre de fabrication n'est pas comparable à une autre.

### 2.7 Refroidissement, dilution, pH : trois déclencheurs de précipité

Un précipité peut apparaître pour trois raisons courantes, qu'il faut tester séparément :

- **refroidissement** : la solubilité diminue souvent quand la température baisse ; une solution limpide à 40 °C peut troubler à 5 °C ;
- **dilution** : la dilution réduit la concentration en co-solvant et peut faire dépasser la solubilité du système (calcul 4) ;
- **changement de pH** : la forme dissoute dépend du pH (section 1) ; un pH plus bas augmente la proportion non ionisée, moins soluble dans l'eau.

Ces trois déclencheurs peuvent agir ensemble. Un prototype peut être limpide à température ambiante, au pH de préparation, et précipiter après une semaine à 5 °C. Le plan d'essais doit donc inclure des cycles de température et des mesures de pH après stockage.

### 2.8 Ce que la solubilité ne dit pas

Une solution limpide n'est pas une formule efficace. Une solution sursaturée peut être limpide. Une dispersion trouble peut être homogène et stable sans être une solution moléculaire. Ces trois observations ne doivent pas être confondues avec une qualité d'action. La solubilité décrit l'état physique de la matière dans le produit ; elle ne décrit pas l'effet sur la peau.

### 2.9 Dilution en deux étapes (fictif)

Lorsque le facteur de dilution est élevé, une dilution en une seule étape est difficile à réaliser avec précision, car elle exige de prélever un très petit volume. On préfère alors une dilution en deux étapes.

**Calcul 6 : dilution en deux étapes (fictif).** On veut passer d'une solution mère à 200 mg/mL à une solution finale à 2,0 mg/mL, soit un facteur de dilution total de 100.

- Première étape : 1 mL de solution mère dans 4 mL de solvant, soit 5 mL. Concentration intermédiaire : 200 ÷ 5 = 40 mg/mL ; facteur 5.
- Deuxième étape : 1 mL de solution intermédiaire dans 19 mL d'eau, soit 20 mL. Concentration finale : 40 ÷ 20 = 2,0 mg/mL ; facteur 20.
- Facteur total : 5 × 20 = 100 ; vérification : 200 ÷ 100 = 2,0 mg/mL.
- Indice de saturation final : S = 2,0 ÷ 2,24 ≈ 0,89.

**Lecture.** Le résultat est identique à celui d'une dilution directe de 0,10 mL dans 9,90 mL (calcul 5), mais les volumes prélevés sont plus grands et l'erreur de prélèvement est moins sensible. La dilution en deux étapes réduit l'erreur, au prix d'une étape supplémentaire à documenter. Il faut noter la concentration intermédiaire dans le cahier de laboratoire, car elle conditionne la précision du résultat final.

### 2.10 Lire une fiche de solubilité

Une fiche de solubilité donne une valeur dans des conditions précises. Avant de l'utiliser, le formulateur doit relever cinq éléments : le solvant (eau, co-solvant, mélange), la température, la méthode de détermination (saturation à l'équilibre, observation visuelle, dosage), le pH de la solution, et la durée d'équilibrage. Une valeur sans l'une de ces informations ne peut pas être comparée à un prototype.

Une fiche qui indique « soluble dans les alcools » sans concentration ne permet ni de calculer un indice de saturation ni de choisir une dilution. La demande au fournisseur doit alors préciser le solvant, la température et la concentration (voir la partie 02, annexe B).

## 3. Plan d'essais de paillasse

### 3.1 Principes

Un screening de paillasse vise à répondre à une question précise, avec un petit nombre d'échantillons, dans des conditions contrôlées, et à décider ce qui doit être testé ensuite. Il ne vise pas à produire une formule finale. Les règles de base sont les suivantes : des aliquots identiques, un témoin, des facteurs modifiés un à la fois ou selon un plan explicite, des temps d'observation définis à l'avance, et une règle de décision écrite avant l'essai.

La trame recommande de préparer de petits aliquots identiques, avec la même masse, le même grade, la même concentration de co-solvant et la même température. Cette règle évite qu'une différence entre aliquots soit attribuée à la formule alors qu'elle vient de la préparation.

### 3.2 Choisir les pH de screening

Les pH de screening doivent être compatibles avec les contraintes de sécurité et d'usage du produit visé. Ils ne doivent pas être choisis au hasard, ni dans une série arbitraire de formules cutanées. Dans le cadre de cette formation, la question est la suivante : quelles plages de pH sont à considérer pour la matière, le véhicule et le marché ? Le pH est un paramètre de formulation, pas une promesse d'effet.

Pour l'acide salicylique, la section 1 montre que la plage pH 3 à 5 couvre le passage d'une forme majoritairement non ionisée à une forme majoritairement ionisée. Un screening qui ne couvrirait qu'une plage étroite ne permettrait pas de décrire cette transition. Un screening qui couvrirait une plage très acide devrait être justifié par les contraintes du produit et ne pourrait pas être présenté comme une recommandation.

### 3.3 Construire le plan

Un plan simple repose sur trois facteurs : le pH (trois niveaux), la concentration (trois niveaux), et la réplication (deux réplicats par condition). Les temps d'observation sont fixés à l'avance : immédiatement, après une heure, après 24 heures, après une semaine. La température de stockage est la même pour toutes les conditions, sauf pour le test de cycle décrit plus loin.

**Tableau 2 · Plan de screening (exemple fictif)**

| Facteur | Niveaux |
|---|---|
| pH de préparation | 3,5 ; 4,0 ; 4,5 |
| Concentration (mg/mL) | 1,0 ; 2,0 ; 5,0 |
| Réplicats | 2 par condition |
| Temps d'observation | 0 ; 1 h ; 24 h ; 7 jours |
| Témoin | phase sans acide salicylique, même pH, même co-solvant |

### 3.4 Calcul 7 : nombre d'aliquots et d'observations (fictif)

- Conditions : 3 pH × 3 concentrations × 2 réplicats = 18 aliquots.
- Observations par aliquot : 4 temps (0 ; 1 h ; 24 h ; 7 jours).
- Total d'observations : 18 × 4 = 72.
- Masse par aliquot : 5 g ; masse totale d'aliquots : 18 × 5 g = 90 g.
- Témoins : 3 pH × 2 réplicats = 6 aliquots supplémentaires, soit 6 × 5 g = 30 g.

**Lecture.** Le plan demande 72 observations sur 24 aliquots, soit 120 g de matière préparée. Ce volume est réaliste pour un screening de paillasse, mais il doit être vérifié contre la quantité de matière disponible. Une matière rare ou coûteuse impose de réduire le plan, par exemple en retirant une concentration intermédiaire.

### 3.5 Préparer les témoins

Un témoin est indispensable. Il contient le même pH, le même co-solvant et les mêmes autres composants, mais pas l'acide salicylique. Il permet de distinguer ce qui vient de l'acide (précipitation, trouble, changement de couleur) de ce qui vient du véhicule ou du pH. Sans témoin, une observation de trouble ne peut pas être attribuée.

### 3.6 Ordre de préparation et pesée

La préparation suit un ordre écrit : peser la matière sur balance étalonnée, noter la masse exacte, dissoudre dans le co-solvant si prévu, ajouter la phase aqueuse dans l'ordre défini, ajuster le pH par petites additions en notant les volumes, puis compléter au volume final. Les écarts (masse, température, volume de correction) doivent être consignés.

Un écart de pesée est fréquent sur de petites masses. Pour 5 g d'aliquot, une erreur de 0,05 g représente 1 % de la masse. Les masses faibles doivent être pesées avec une balance adaptée, et l'erreur de pesée doit figurer dans le compte rendu.

### 3.7 Observer : méthode

Chaque aliquot est photographié sur fond et éclairage constants. L'observation est faite immédiatement après préparation, puis aux temps définis. La grille d'observation (annexe B) distingue cinq états : limpide, léger trouble, trouble net, cristaux visibles, séparation de phase. Les cristaux sont notés avec leur localisation (fond, paroi, surface). Le trouble est noté après agitation douce et après repos.

L'observation sous lumière rasante aide à détecter des cristaux très fins. Elle doit être faite dans les mêmes conditions à chaque temps. Une observation seule ne dit pas la nature du solide : si cette nature compte pour la qualité, une méthode d'identification ou de dosage doit être prévue.

### 3.8 Mesurer le pH

Le pH est mesuré avec un appareil étalonné, à l'aide de tampons de référence encadrant la gamme visée. La température de mesure est notée. La mesure est faite après stabilisation de l'électrode. Pour une solution limpide, la mesure est directe ; pour une dispersion ou un gel, la méthode doit être décrite (dilution, électrode adaptée). Le pH est mesuré au début et à la fin de l'essai, car il peut dériver pendant le stockage.

### 3.9 Cycles de température

Un test de cycle complète le plan. Les aliquots sont soumis à une alternance de températures, par exemple une période à température ambiante puis une période au froid, avec retour à température commune avant observation. Ce test vise le refroidissement et la précipitation tardive. Les températures et durées sont définies dans le protocole ; elles ne sont pas une recommandation de stockage pour un produit fini, mais un outil de screening.

### 3.10 Règle de décision écrite à l'avance

Une règle de décision doit être écrite avant l'essai. Elle précise, par exemple, qu'une condition est retenue pour la suite si elle reste limpide à 24 heures et après le cycle, avec un pH stable à ± 0,2 unité. Une condition qui trouble après 24 heures est écartée, même si elle est limpide à l'instant zéro.

Cette règle empêche une décision après coup. Elle impose aussi de dire ce que le screening ne permet pas de conclure : il ne décide pas de l'efficacité, il décide seulement quelles conditions méritent un essai ultérieur.

### 3.11 Sécurité et supports

Le plan d'essais se fait sur paillasse, avec des supports inertes : éprouvettes, flacons, tubes à essai. Aucun échantillon de cours n'est appliqué sur la peau. Les prototypes aqueux non conservés ou non évalués ne sont pas destinés à l'usage humain ; ils sont éliminés ou conservés selon la procédure du laboratoire. Les gants, lunettes et blouse sont portés selon les règles de l'établissement. La fiche de données de sécurité de chaque matière doit être consultée avant la manipulation.

### 3.12 Ce que le plan permet de conclure

Le plan permet de conclure sur la clarté, la précipitation et la stabilité physique observées dans des conditions définies, pour un nombre donné d'aliquots. Il ne permet pas de conclure sur la biodisponibilité, la pénétration, l'activité sur la peau ou la tolérance. Ces questions relèvent d'autres protocoles, et ne sont pas abordées dans cette partie.

### 3.13 Traçabilité et notes de laboratoire

Chaque essai de screening doit être relié à ses matières et à ses conditions : numéro de lot, date de pesée, opérateur, balance, température de préparation, pH mesuré, temps d'observation, photographie. Sans ces informations, un résultat ne peut être ni répété ni expliqué. La traçabilité est aussi une question de honnêteté scientifique : une observation qui n'a pas été notée au moment où elle a été faite ne doit pas être reconstruite après coup.

Les écarts au protocole doivent être notés dans le cahier, avec leur cause probable et leur effet attendu. Un aliquot préparé avec un pH hors plage, une balance non étalonnée ou une température de préparation différente doit être signalé, et ses résultats doivent être présentés séparément.

### 3.14 Calcul 8 : proportion de conditions retenues (fictif)

Un screening compte douze conditions, toutes testées sur deux réplicats. Huit conditions sont limpides après 24 heures et après le cycle, quatre ne le sont pas.

- Proportion de conditions retenues : 8 ÷ 12 ≈ 0,67, soit 67 %.
- Proportion de réplicats concordants : à vérifier, car une condition peut avoir un réplicat limpide et un autre trouble.

**Lecture.** La proportion de 67 % décrit le screening, pas la stabilité du produit. Avec douze conditions, un seul réplicat discordant change la proportion d'environ 8 points. Une proportion doit donc être accompagnée du nombre de conditions et du nombre de réplicats. Elle ne se généralise pas à d'autres pH, d'autres concentrations ou d'autres co-solvants.

### 3.15 Protocole type (modèle)

Un protocole de screening suit une structure fixe, afin que deux équipes puissent le reproduire. Le tableau suivant en donne la trame.

**Tableau 4 · Trame d'un protocole de screening**

| Rubrique | Contenu attendu |
|---|---|
| Question | Une phrase qui précise ce que l'essai doit décider |
| Matières | Nom, CAS, lot, grade, fiche de données de sécurité consultée |
| Plan | Facteurs, niveaux, réplicats, témoins, temps d'observation |
| Préparation | Ordre d'ajout, températures, pH cible, méthode de correction |
| Observation | Grille, lumière, fond, temps, photographie |
| Mesure du pH | Appareil, étalonnage, tampons, température, moment de mesure |
| Cycle | Températures, durée, retour à température commune |
| Règle de décision | Critère de retenue et de rejet, écrit avant l'essai |
| Limites | Ce que le screening ne conclut pas |
| Écarts | Enregistrement des écarts et de leur traitement |

### 3.16 Liste de contrôle avant lancement

Avant de lancer un screening, l'équipe vérifie les points suivants et les coche dans le protocole :

- la question de l'essai tient en une phrase, et chaque observation prévue répond à une partie de cette question ;
- la balance et le pH-mètre ont été étalonnés le jour même, et les tampons de référence encadrent la gamme visée ;
- chaque matière a une fiche de données de sécurité consultée, un numéro de lot et une fiche de solubilité ou une méthode de détermination ;
- les témoins sont prévus à chaque pH, avec le même co-solvant et les mêmes composants ;
- les temps d'observation et le cycle de température sont fixés, avec la date et l'heure de chaque étape ;
- la règle de décision est écrite, signée par le responsable de l'essai, et datée avant la première pesée ;
- les supports sont inertes, étiquetés, et l'élimination des prototypes est prévue par la procédure du laboratoire ;
- la grille d'observation (annexe B) est imprimée ou prête sur tablette, avec le fond et l'éclairage définis.

Une case non cochée n'interdit pas l'essai, mais elle doit être notée dans le protocole avec sa justification. Un essai lancé avec des cases vides ne peut pas être comparé à un essai ultérieur.

## 4. Interprétation des limites

### 4.1 L'erreur centrale : « plus de forme non ionisée, meilleur produit »

Il est tentant de conclure que, puisque la forme non ionisée domine à pH bas, un produit plus acide est meilleur. Cette conclusion n'est pas démontrée par la spéciation. La forme ionisée et la forme non ionisée ont des propriétés différentes, mais l'effet d'un produit dépend d'un ensemble de facteurs qui interagissent. La trame le formule clairement : ne concluez pas « plus de forme non ionisée égale meilleur produit ».

Les facteurs qui interagissent sont au minimum les suivants : la forme ionisée ou non ionisée, le véhicule, l'activité thermodynamique de la matière, sa libération depuis la formule, la durée de contact, et la tolérance. Modifier l'un d'eux modifie les autres. Le calcul de spéciation ne capture aucun de ces effets isolément.

### 4.2 Acidité, irritation et autres ingrédients

Une augmentation d'acidité peut accroître l'irritation et affecter les autres ingrédients de la formule. Ce point n'est pas une recommandation d'usage : c'est une limite à prendre en compte dès la conception. Un pH plus bas peut modifier la stabilité d'un autre actif, la couleur d'une formule, la solubilité d'un polymère ou la compatibilité d'un conservateur. Ces effets doivent être recherchés dans le plan de screening, et non déduits du seul pKa.

Le présent cours ne fournit aucune donnée de tolérance pour une population donnée, et ne décrit aucune précaution d'usage individuelle. Les questions de tolérance relèvent d'une évaluation de sécurité du produit fini, conduite selon les méthodes réglementaires et les protocoles de l'établissement.

### 4.3 Ce que la spéciation n'explique pas

Une courbe de spéciation décrit une fraction en fonction du pH. Elle n'explique pas :

- **la quantité qui pénètre la peau** : la pénétration dépend de la matière, du véhicule, de la surface et de la durée, et n'est pas mesurée ici ;
- **le niveau d'exfoliation** : aucun essai de screening de paillasse ne le mesure ;
- **la tolérance d'un produit réel** : elle dépend de la formule complète et de sa population d'usage.

La trame précise que les valeurs de spéciation expliquent une tendance, non la quantité qui pénètre, le niveau d'exfoliation ou la tolérance d'un produit réel. Cette distinction doit être répétée dans tout compte rendu.

### 4.4 Tableau d'interprétation : quoi conclure, quoi ne pas conclure

**Tableau 3 · Lire un résultat de screening**

| Observation | Conclusion permise | Conclusion interdite |
|---|---|---|
| Limpide à 0 h, 24 h, après cycle | Pas de précipitation observée dans ces conditions | Solubilité garantie à toute température |
| Léger trouble à 24 h, témoin limpide | Interaction ou dépassement probable de la solubilité du système | Cause identifiée sans essai complémentaire |
| Cristaux visibles après cycle froid | Précipitation tardive dans ces conditions | Formule non stable en toute circonstance |
| Limpide avec pH mesuré en dérive de 0,5 unité | Le système n'est pas tamponné dans ces conditions | Pas de stabilité chimique du pH |
| Limpide, forme non ionisée calculée élevée | Condition physiquement retenue pour un essai ultérieur | Efficacité supérieure sur la peau |

### 4.5 Ce que le screening décide

Un screening de paillasse décide d'une chose : quelles conditions méritent un essai ultérieur. Il ne décide pas du produit final, ni de la concentration à afficher, ni de l'allégation. Une condition retenue est une candidate pour la partie suivante ; une condition écartée est une condition qui ne satisfait pas la règle de décision écrite à l'avance (section 3.10).

La partie 04 traduit ce screening en conception de gels, avec calculs de masse et choix du système gélifiant. Une condition qui semble limpide dans une eau pure peut précipiter dans un gel, car le gélifiant, le pH et les électrolytes modifient la solubilité. Le passage au gel doit donc être refait, non déduit.

### 4.6 Lien avec la partie 02

Les matières de la partie 02 posent les mêmes questions. Pour le Zinc PCA, la compatibilité avec un gélifiant dépend du pH et de la présence d'ions divalents. Pour la niacinamide, la stabilité dépend du pH, de la chaleur et du temps. Dans tous les cas, le pH est un paramètre à mesurer et à contrôler, non une caractéristique qui se lit dans une formule.

### 4.7 Un résultat mixte

Un résultat mixte est fréquent : une condition est limpide à 24 heures mais trouble après le cycle froid, et le témoin est limpide dans les deux cas. Le groupe doit alors décider s'il retient la condition, la retient sous réserve ou la rejette. La règle écrite à l'avance tranche : si le critère est un cycle complet sans trouble, la condition est rejetée. Si le groupe souhaite nuancer, il doit le faire par une nouvelle règle, formulée avant de revoir les données, et il doit signaler que la règle a été modifiée.

Le témoin limpide dans les deux cas indique que le trouble vient de la matière et non du véhicule. Ce point est important : il oriente la suite vers la solubilité de l'acide dans le système, non vers le pH ou le co-solvant seul. Le groupe doit noter cette conclusion sans l'étendre à la peau.

## 5. Atelier : lire une courbe de spéciation sans la surinterpréter

### 5.1 Consigne

Cet atelier peut remplacer une activité de même durée (20 minutes), ou être donné comme travail complémentaire. Il ne s'ajoute pas automatiquement à la durée de la partie. Les apprenants travaillent en petits groupes, avec la courbe du tableau 1 (ou un tracé à l'échelle sur papier).

Demandez aux groupes de recalculer la fraction non ionisée à pH 3,5 et 4,5, puis de noter trois hypothèses cachées dans le calcul. Les réponses sont à comparer en fin d'activité.

### 5.2 Calcul de l'atelier

- À pH 3,5 : fraction non ionisée = 1 ÷ (1 + 10^(3,5 − 2,97)) = 1 ÷ (1 + 3,39) ≈ 22,8 %.
- À pH 4,5 : fraction non ionisée = 1 ÷ (1 + 10^(4,5 − 2,97)) = 1 ÷ (1 + 33,9) ≈ 2,9 %.

Les groupes doivent aussi remarquer que la courbe passe de 22,8 % à 2,9 % sur une unité de pH : la fraction chute d'un facteur voisin de huit. Ce point est la conséquence du terme « 1 + » (section 1.5).

### 5.3 Trois hypothèses cachées

Les groupes doivent identifier au moins trois hypothèses implicites dans le calcul :

1. **température de référence** : le pKa de 2,97 est donné à température ambiante ; à une autre température, le pKa change.
2. **activité assimilée à la concentration** : en présence de sels ou de co-solvants, l'activité réelle diffère de la concentration, et la spéciation effective aussi.
3. **absence d'association et d'effet de solvant** : le calcul ne tient pas compte des agrégats, des complexes ni de la solubilité dans un co-solvant.

Une quatrième hypothèse, souvent oubliée, est que le pH de la phase est uniforme. Dans un gel ou une émulsion, le pH peut varier d'une zone à l'autre.

### 5.4 Séparer deux observations

Les groupes doivent séparer deux observations qui sont souvent confondues. Une solution peut être limpide mais sursaturée, et cristalliser plus tard. Une dispersion trouble peut rester homogène sans être une solution moléculaire. Observer sous lumière rasante, après un délai, et après retour à température commune permet de les distinguer.

Les filtres visuels ne donnent pas la nature d'un solide. Si cette nature compte pour la qualité, il faut prévoir une méthode d'identification ou de dosage.

### 5.5 Rédiger une conclusion autorisée

Le groupe rédige une conclusion à partir d'un scénario hypothétique : « aucun cristal visible après 24 heures à la température testée ». Cette observation ne signifie ni « solubilité garantie à toute température », ni « activité clinique optimisée ». Le mot « efficace » exige un critère de résultat (endpoint) et une preuve appropriée au produit, et ne peut pas être justifié par un calcul de pKa seul.

Les groupes doivent rédiger deux phrases : une conclusion autorisée, qui reste dans le périmètre de l'essai, et une phrase interdite, qui dépasse ce périmètre. Un corrigé est donné en section 5.6.

### 5.6 Corrigé de l'atelier (indicatif)

- Fractions : 22,8 % à pH 3,5 et 2,9 % à pH 4,5.
- Hypothèses : température de référence, activité assimilée à la concentration, absence d'association et d'effet de solvant (une quatrième, l'uniformité du pH, peut être ajoutée).
- Conclusion autorisée : « Dans ces conditions de préparation, aucun cristal n'a été observé après 24 heures à la température testée. »
- Phrase interdite : « Le produit est efficace et stable pour la peau. »

## 6. Approfondissement modulable (12 à 20 minutes)

Cet approfondissement peut remplacer une activité ou une discussion de durée comparable, ou être donné comme travail complémentaire. Il ne s'ajoute pas automatiquement à la durée de la partie.

### 6.1 Sensibilité du résultat au pKa

Le pKa de 2,97 est une valeur de référence. Demandez aux groupes de calculer la fraction non ionisée à pH 3,0 avec un pKa de 2,90, puis de 3,20. Ils doivent observer que le résultat varie de façon importante. La conclusion : un calcul de spéciation n'est aussi fiable que la valeur de pKa qu'il utilise, et que les conditions dans lesquelles cette valeur a été mesurée.

### 6.2 Concentration et saturation

Demandez aux groupes de calculer l'indice de saturation S pour trois concentrations (1,0 ; 2,0 ; 5,0 mg/mL) dans l'eau pure à 2,24 mg/mL. Ils doivent classer les trois conditions selon le risque de précipitation, puis préciser ce qui peut modifier ce classement : co-solvant, polymère, pH, température.

### 6.3 Un cas de mauvaise lecture

Présentez le scénario suivant : « Notre prototype reste limpide à pH 3,5. La forme non ionisée est de 23 %, donc il est plus efficace que le prototype à pH 4,5. » Demandez au groupe d'identifier les erreurs. Les erreurs attendues sont : confusion entre spéciation et effet, absence de témoin, absence de mesure de la libération, et extrapolation à la tolérance.

### 6.4 Cas intégré : du brief à la décision (fictif)

Une équipe fictive, « Laboratoire Test », reçoit un brief pour une « base aqueuse transparente contenant de l'acide salicylique ». Le responsable commercial souhaite une concentration de 2,0 % et un pH « doux ». Le brief ne précise ni le véhicule final, ni la température de stockage, ni le marché.

**Analyse.** Le groupe commence par traduire le brief en questions. « Transparente » : quelle clarté, à quel moment, après quel stockage ? « 2,0 % » : s'agit-il de 20 mg/mL, et quelle est la solubilité de référence dans le système ? « pH doux » : quel pH, mesuré comment, et quel effet attendu ? Le groupe note que 2,0 % correspond à 20 mg/mL et donc à un indice de saturation de 8,9 dans l'eau pure (calcul 1 de la partie 02) : la limpidité est donc incertaine.

**Décision.** Le groupe ne retient pas la formulation telle quelle. Il propose un plan de screening sur trois concentrations (1,0 ; 2,0 ; 5,0 mg/mL) et trois pH (3,5 ; 4,0 ; 4,5), avec témoins, observations à 0, 1 h, 24 h et 7 jours, et un cycle froid. Il écrit la règle de décision avant l'essai. Il signale que le mot « doux » n'est pas une caractéristique mesurable et demande au responsable de le remplacer par une spécification de pH.

**Ce que le groupe ne conclut pas.** Le groupe n'affirme ni la tolérance, ni l'effet sur la peau, ni le caractère « doux ». Ces questions relèvent d'autres protocoles. Le compte rendu le précise en tête de document.

## 7. Treize erreurs fréquentes

**Erreur 1 : Lire la fraction non ionisée comme une efficacité.** La spéciation décrit un équilibre chimique, non un effet sur la peau (section 4.1).

**Erreur 2 : Oublier que le pKa dépend des conditions.** Une valeur de pKa sans température ni solvant est incomplète (section 1.6).

**Erreur 3 : Croire qu'une unité de pH change peu de chose.** Une unité de pH autour du pKa modifie fortement la fraction non ionisée (calcul 2).

**Erreur 4 : Confondre limpidité et stabilité.** Une solution peut être limpide et sursaturée (section 5.4).

**Erreur 5 : Calculer S sans relier la solubilité au système.** La solubilité de 2,24 mg/mL vaut pour l'eau pure, non pour une formule (section 2.3).

**Erreur 6 : Ne pas faire de témoin.** Sans témoin, un trouble ne peut pas être attribué à l'acide (section 3.5).

**Erreur 7 : Observer une seule fois.** Un précipité peut apparaître après 24 heures, un cycle froid ou une semaine (section 2.7).

**Erreur 8 : Choisir les pH de screening au hasard.** Les pH doivent être compatibles avec les contraintes du produit et justifiés (section 3.2).

**Erreur 9 : Décider après avoir observé.** La règle de décision doit être écrite avant l'essai (section 3.10).

**Erreur 10 : Généraliser un résultat de paillasse à la peau.** Le screening ne mesure ni la pénétration, ni la tolérance (section 3.12).

**Erreur 11 : Choisir une dilution en une étape quand le facteur est élevé.** Le prélèvement de très petits volumes amplifie l'erreur ; une dilution en deux étapes est préférable (calcul 6).

**Erreur 12 : Ne pas noter la concentration intermédiaire.** Sans elle, le résultat final ne peut pas être vérifié.

**Erreur 13 : Présenter une proportion sans son dénominateur.** « 67 % » n'a de sens que pour douze conditions et deux réplicats (calcul 8).

## 8. Exercices de consolidation

**Exercice 1.** Calculez la fraction non ionisée d'un acide faible de pKa 4,20 à pH 4,20, puis à pH 5,20. Expliquez pourquoi la différence entre les deux résultats n'est pas celle d'un facteur 10.

**Exercice 2.** Un prototype fictif contient 10 mg/mL d'acide salicylique dans un co-solvant. On prélève 2 mL et on les dilue dans 8 mL d'eau. Calculez la concentration finale, le facteur de dilution et l'indice de saturation par rapport à 2,24 mg/mL. Dites ce que l'indice permet de décider.

**Exercice 3.** Pour un plan de screening de 2 pH, 4 concentrations, 3 réplicats et 3 temps d'observation, sans témoin, calculez le nombre d'aliquots et d'observations. Ajoutez les témoins (un par pH, en deux réplicats) et calculez le nombre total d'aliquots.

**Exercice 4.** Une condition est limpide à l'instant zéro, trouble à 24 heures, et limpide après un cycle froid. Quelle conclusion permet ce résultat ? Quelle règle de décision écrite à l'avance s'applique ?

**Exercice 5 (sans calcul).** Rédigez une phrase qui explique à un responsable de projet pourquoi un pH plus bas ne prouve pas une meilleure efficacité, et proposez une formulation prudente pour le compte rendu.

**Exercice 6.** Un groupe affirme : « Notre gel est stable car il n'a pas changé de couleur en une semaine. » Identifiez ce qui manque pour que la phrase soit recevable, et proposez un protocole minimal pour la vérifier.

**Exercice 7.** Une dispersion trouble est homogène après agitation. Peut-on la décrire comme une solution ? Quelles observations permettraient de répondre ?

**Exercice 8.** Un écart de 0,4 unité entre le pH calculé et le pH mesuré est observé. Listez trois causes possibles et la vérification à faire pour chacune.

## 9. Auto-évaluation

Répondez sans consulter le texte, puis vérifiez.

1. Quelle est la formule de la fraction non ionisée d'un acide faible en solution idéale diluée ?
2. Quelle est la fraction non ionisée de l'acide salicylique à pH 3, avec un pKa de 2,97 ?
3. Pourquoi une unité de pH ne change-t-elle pas la fraction non ionisée d'un facteur exactement égal à 10 ?
4. Quelle est la différence entre clarté immédiate et contenu dosé ?
5. Qu'indique un indice de saturation supérieur à 1 ? Que n'indique-t-il pas ?
6. Combien d'aliquots faut-il pour 3 pH, 3 concentrations et 2 réplicats ?
7. Pourquoi le témoin doit-il avoir le même pH et le même co-solvant que la condition testée ?
8. Quelles conclusions un screening de paillasse ne permet-il pas de tirer ?

**Corrigé indicatif.** (1) fraction non ionisée = 1 ÷ (1 + 10^(pH − pKa)). (2) Environ 48 % (48,3 %). (3) Parce que le terme « 1 + » du dénominateur compte lorsque la forme ionisée devient majoritaire ; le rapport observé entre pH 3,5 et 4,5 vaut environ 7,9. (4) La clarté immédiate est une observation visuelle à l'instant de préparation ; le contenu dosé est une quantité mesurée dans la phase analysée. (5) Qu'une précipitation est possible ou probable dans le système considéré ; il n'indique ni la stabilité garantie, ni le moment de cristallisation, ni l'effet sur la peau. (6) 3 × 3 × 2 = 18 aliquots. (7) Pour attribuer un trouble ou un changement à l'acide, et non au véhicule ou au pH. (8) La pénétration, l'exfoliation, l'activité sur la peau et la tolérance d'un produit réel.

## 10. Glossaire

- **Acide faible** : acide qui n'est pas totalement dissocié en solution ; il existe en équilibre entre forme non ionisée et forme ionisée.
- **Aliquot** : petite portion d'un mélange, préparée dans des conditions identiques à ses voisines.
- **Co-solvant** : solvant ajouté pour augmenter la solubilité d'une matière dans une formule.
- **Contenu dosé** : quantité d'une matière mesurée par une méthode analytique dans une phase donnée.
- **Cycle de température** : alternance contrôlée de températures, utilisée pour détecter une précipitation tardive.
- **Fraction non ionisée** : proportion d'un acide présente sous sa forme HA, non chargée.
- **Henderson–Hasselbalch** : relation qui relie le pH, le pKa et le rapport entre forme ionisée et non ionisée.
- **Indice de saturation (S)** : rapport entre la concentration d'un prototype et la solubilité de référence dans le système considéré.
- **pKa** : constante d'acidité ; pH auquel les formes ionisée et non ionisée sont à parts égales.
- **Spéciation** : répartition d'une matière entre ses différentes formes chimiques, à un pH donné.
- **Témoin** : échantillon identique à la condition testée, sans l'élément étudié.

## Lexique complémentaire

- **Activité** : grandeur qui corrige la concentration pour les effets des autres espèces dissoutes.
- **Endpoint (critère de résultat)** : grandeur ou observation définie à l'avance pour répondre à une question.
- **Sursaturation** : état d'une solution qui contient plus de matière que sa solubilité d'équilibre ; elle peut rester limpide pendant un temps variable.
- **Tampon de référence** : solution de pH connu, utilisée pour étalonner un pH-mètre.

## 11. Déroulé de la séance (80 minutes)

| Temps | Séquence | Contenu |
|---|---|---|
| 00:00–00:05 | Ouverture et rappel | Rappeler les parties 01 et 02 ; le cadre cosmétique ; la distinction pH et efficacité. |
| 00:05–00:50 | Exposé guidé | Sections 1 à 4 ; calculs 1, 2, 4 et 5 en direct ; calcul 3 et calcul 6 en lecture. |
| 00:50–01:10 | Activité | Atelier de la section 5 (ou exercices 1 et 4). |
| 01:10–01:15 | Retour | Corrigé de l'atelier ; hypothèses cachées ; phrase interdite. |
| 01:15–01:20 | Synthèse | Règle de décision écrite avant l'essai ; ce que le screening ne conclut pas. |

L'approfondissement (section 6) peut remplacer l'activité si le temps est court, ou être donné en travail complémentaire.

## 12. Ce que cette partie ne couvre pas

Cette partie ne décrit ni posologies, ni traitements médicamenteux, ni précautions d'usage pour une population donnée. Elle ne mesure ni la pénétration, ni l'exfoliation, ni la tolérance. Elle ne donne aucune formule, aucune concentration recommandée et aucun protocole d'étude humaine. Elle ne traite pas la conception de gels ni le choix du système gélifiant : ces sujets relèvent de la partie 04.

## 13. Sources et points à vérifier

[1] SCCS, *Opinion on Salicylic Acid (CAS 69-72-7, EC 200-712-3)*, soumission I, 2018, section 3.1.6 (solubilité : 2,24 mg/mL à 25 °C ; pKa). Ce texte est une évaluation, non une fiche produit.

[2] Évaluation australienne EVA00150 (projet, avril 2024) : pKa 2,98 ; valeur de 2,97 citée dans d'autres sources. **Référence à compléter pour la publication.**

Les calculs de spéciation de cette partie reposent sur la relation de Henderson–Hasselbalch appliquée à un acide faible en solution diluée. La relation elle-même est un modèle ; elle n'est pas une source de données.

**Points à documenter avant publication.** Température et conditions exactes de la valeur de pKa retenue (la valeur de 2,97 est donnée à température ambiante, sans conditions complètes dans nos sources) ; méthode de mesure du pH du système concentré ; choix des plages de pH de screening pour un marché donné ; méthode d'identification d'un solide précipité, si la nature compte pour la qualité.

## Annexe D. Feuille de calcul de spéciation (modèle)

La feuille suivante permet de calculer la fraction non ionisée pour un pKa donné, à partir de la formule du tableau 1. Elle se remplit en quatre colonnes : le pH cible, la différence pH − pKa, le terme 10^(pH − pKa), puis la fraction non ionisée 1 ÷ (1 + terme).

| pH cible | pH − pKa | 10^(pH − pKa) | Fraction non ionisée (%) |
|---|---|---|---|
| 2,5 | | | |
| 3,0 | | | |
| 3,5 | | | |
| 4,0 | | | |
| 4,5 | | | |
| 5,0 | | | |

**Vérification.** Pour pKa = 2,97, la ligne pH 3,0 doit donner 48,3 %, et la ligne pH 4,0 doit donner 8,5 %. Si ces deux valeurs ne sont pas retrouvées, l'erreur est dans le calcul du terme exponentiel ou dans le signe de la différence.

**Précaution.** La feuille ne remplace pas une mesure de pH. Elle ne tient compte ni de la température, ni de l'activité, ni des associations. Chaque résultat doit être accompagné de ces hypothèses.

## Préparation de la partie 04

La partie 04 traduit le screening en conception de gels, avec calculs de masse et choix du système gélifiant. Avant la séance, préparez pour une condition retenue par la règle de décision une question : quel gélifiant, à quel pH, pour quelle masse, et quelle observation reste à faire dans le gel ?

## Annexe A. Fiche de screening (modèle vierge)

| Champ | Donnée | Source ou méthode | Statut (mesuré, calculé, à demander) |
|---|---|---|---|
| Matière (INCI, CAS, lot) | | | |
| Solubilité de référence (système, T) | | | |
| pKa (valeur, conditions) | | | |
| Co-solvant et concentration | | | |
| pH de préparation (méthode, T) | | | |
| Concentrations testées | | | |
| Réplicats, témoins | | | |
| Temps d'observation | | | |
| Cycle de température (si prévu) | | | |
| Règle de décision (écrite avant l'essai) | | | |

## Annexe B. Grille d'observation (modèle)

| Aliquot | Temps | Aspect (limpide, léger trouble, trouble net, cristaux, séparation) | Localisation (fond, paroi, surface) | pH mesuré | Photo (oui/non) | Remarques |
|---|---|---|---|---|---|---|
| | 0 h | | | | | |
| | 1 h | | | | | |
| | 24 h | | | | | |
| | 7 j | | | | | |

## Annexe C. Compte rendu fictif (modèle)

**Question.** Quelles conditions d'acide salicylique (pH 3,5 à 4,5 ; 1,0 à 5,0 mg/mL) restent limpides après 24 heures et un cycle froid, dans le système testé ?

**Plan.** 3 pH, 3 concentrations, 2 réplicats, 4 temps, témoins à chaque pH. Données fictives.

**Résultats (fictifs).** Les conditions à 1,0 mg/mL restent limpides à tous les temps. À 5,0 mg/mL, un léger trouble apparaît à 24 heures dans les trois pH. À 2,0 mg/mL, un trouble apparaît après le cycle froid à pH 4,5 seulement. Le pH mesuré dérive de moins de 0,2 unité.

**Règle appliquée.** Une condition est retenue si elle reste limpide à 24 heures et après le cycle, avec un pH stable à ± 0,2 unité.

**Décision.** Retenir 1,0 mg/mL aux trois pH pour la partie suivante. Retenir 2,0 mg/mL à pH 3,5 et 4,0 pour la partie suivante, sous réserve d'un contrôle de précipitation après cycle sur lot répété. Écarter 2,0 mg/mL à pH 4,5. Écarter 5,0 mg/mL aux trois pH.

**Limites.** Le résultat ne vaut que pour ce système, ce co-solvant et ces températures. Il ne mesure ni la pénétration, ni la tolérance, ni l'efficacité. La nature du solide éventuel n'a pas été identifiée.

