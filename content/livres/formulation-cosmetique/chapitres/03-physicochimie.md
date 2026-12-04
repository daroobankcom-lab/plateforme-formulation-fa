# Chapitre 3 — Physicochimie appliquée : tensioactifs, émulsions, rhéologie

Une formule cosmétique est un système dispersé. Une crème, par exemple, contient deux liquides non miscibles, l'eau et l'huile, plus des solides et des molécules qui agissent aux interfaces. Comprendre ces interfaces, c'est comprendre pourquoi une formule tient ou se défait.

## 3.1 Tension superficielle et interfaces

À l'interface entre deux phases, les molécules subissent des forces asymétriques : elles sont attirées par leur propre phase, mais pas par la phase voisine. Il en résulte une énergie par unité de surface, la **tension interfaciale** (mN/m). L'eau, par exemple, a une tension superficielle d'environ 72 mN/m à 20 °C, contre environ 30 mN/m pour beaucoup d'huiles végétales vis-à-vis de l'air.

Un système dispersé tend à réduire son aire interfaciale, car cette réduction abaisse l'énergie du système. C'est pourquoi les gouttes d'huile dans l'eau tendent à se rassembler et à se séparer. Le formulateur cherche à contrecarrer cette tendance naturelle, en abaissant la tension interfaciale et en stabilisant les gouttes.

## 3.2 Les tensioactifs

Un **tensioactif** (ou agent de surface) est une molécule amphiphile : elle possède une partie hydrophile (qui aime l'eau) et une partie lipophile (qui aime l'huile). Placée à une interface, elle s'oriente de manière à réduire la tension interfaciale.

Au-delà d'une certaine concentration, la **concentration micellaire critique (CMC)**, les molécules s'associent spontanément en agrégats appelés **micelles**. Ce phénomène est exploité dans les nettoyants : les micelles emprisonnent les salissures huileuses dans leur cœur hydrophobe.

![Schéma d'un tensioactif et de la formation d'une micelle](../images/svg/tensioactif-micelle.svg)

### Classification

On classe les tensioactifs selon la nature de leur tête polaire :

Pour **Anionique**, **Charge :** négative; **Exemples courants :** lauryl sulfate de sodium, lauryl éther sulfate de sodium; **Usage typique :** shampooings, gels douche (fort pouvoir moussant).

Pour **Cationique**, **Charge :** positive; **Exemples courants :** chlorure de béhentrimonium, chlorure de cétrimonium; **Usage typique :** après-shampooings, démêlants.

Pour **Non ionique**, **Charge :** aucune; **Exemples courants :** polysorbates, alkylglucosides, esters de glycérol; **Usage typique :** émulsionnants, produits doux.

Pour **Amphotère**, **Charge :** selon le pH; **Exemples courants :** bétaïnes, cocamidopropyl bétaïne; **Usage typique :** co-tensioactifs, réduction de l'irritation.

Le choix d'un tensioactif ne se fait jamais seul. Il dépend de la fonction recherchée (mousse, nettoyage, émulsion), de la douceur souhaitée et de la compatibilité avec les autres ingrédients. Un **système** de tensioactifs, combinant souvent un anionique principal et un amphotère, est généralement plus doux et plus stable qu'un tensioactif isolé.

### Équilibre hydrophile-lipophile (HLB)

Pour choisir un émulsionnant, on utilise l'échelle HLB (Hydrophilic-Lipophilic Balance), proposée par Griffin. Un HLB faible (environ 3 à 6) favorise les émulsions eau-dans-huile ; un HLB élevé (environ 8 à 18) favorise les émulsions huile-dans-eau. Chaque huile possède un **HLB requis** : pour obtenir une émulsion stable, il faut un mélange d'émulsionnants dont le HLB moyen correspond à celui de l'huile.

Pour un mélange de deux émulsionnants de HLB respectifs HLB₁ et HLB₂, présents en masses m₁ et m₂ :

**HLB mélange = (m₁ × HLB₁ + m₂ × HLB₂) / (m₁ + m₂)**

**Exemple.** Une huile demande un HLB de 11. On dispose d'un émulsionnant A (HLB 14) et d'un émulsionnant B (HLB 6). Pour obtenir un HLB de 11, il faut un mélange avec une proportion d'environ 60 % de A et 40 % de B. En effet, (0,6 × 14) + (0,4 × 6) = 8,4 + 2,4 = 10,8, valeur proche de la cible. Dans la pratique, on ajuste à l'expérimentation.

## 3.3 Les émulsions

Une **émulsion** est un système constitué d'au moins deux liquides non miscibles, dont l'un est dispersé sous forme de gouttelettes dans l'autre. On distingue :

- **l'émulsion huile-dans-eau (H/E ou O/W)** : des gouttes d'huile dispersées dans une phase aqueuse. Elle est fraîche, peu grasse et facile à étaler ; c'est la structure des laits et des crèmes légères ;
- **l'émulsion eau-dans-huile (E/H ou W/O)** : des gouttes d'eau dispersées dans une phase grasse. Elle est plus riche, plus protectrice et plus résistante à l'eau ; c'est la structure de nombreuses crèmes de soin, de certains produits solaires et de baumes.

![Émulsion huile-dans-eau et eau-dans-huile](../images/svg/emulsions-types.svg)

### Instabilités

Une émulsion se dégrade par plusieurs mécanismes, parfois simultanés :

1. **Crémage ou sédimentation** : les gouttes, plus légères ou plus lourdes que la phase continue, remontent ou descendent sous l'effet de la gravité. Ce phénomène est réversible par agitation, mais il signale une formule fragile.
2. **Floculation** : les gouttes s'agrègent sans fusionner.
3. **Coalescence** : deux gouttes fusionnent, ce qui augmente la taille moyenne et accélère la séparation. C'est l'instabilité la plus grave, souvent irréversible.
4. **Mûrissement d'Ostwald** : les petites gouttes se dissolvent et leur matière se redépose sur les grosses, ce qui grossit progressivement la dispersion.
5. **Inversion de phase** : une émulsion O/W devient W/O (ou l'inverse). Elle peut être déclenchée par la température, la composition ou le rapport des phases.

### Stabilisation

Pour éviter ces instabilités, on combine plusieurs mécanismes :

- **stabilisation stérique** : des polymères ou des chaînes longues entourent les gouttes et les empêchent de se rapprocher ;
- **stabilisation électrostatique** : des charges identiques sur les gouttes les repoussent ;
- **augmentation de la viscosité de la phase continue**, qui ralentit le mouvement des gouttes ;
- **réduction de la taille des gouttes** par homogénéisation, qui rend le crémage plus lent.

Une émulsion est rarement stable par un seul mécanisme. Le plus souvent, la stabilité résulte de la combinaison d'un système émulsionnant, d'un épaississant et d'un contrôle de la taille des gouttes.

## 3.4 Rhéologie : comment un produit s'écoule

La **rhéologie** étudie l'écoulement et la déformation des matériaux. Elle conditionne la sensorialité d'un produit : sa facilité d'étalement, sa sensation au toucher, sa tenue dans le récipient et son comportement pendant l'application.

On distingue principalement :

- les fluides **newtoniens** (eau, huiles simples), dont la viscosité ne dépend pas de la contrainte appliquée ;
- les fluides **rhéofluidifiants** ou **pseudoplastiques**, dont la viscosité diminue quand on les cisaille : c'est le cas de la plupart des crèmes, qui sont épaisses au repos et s'étalent facilement ;
- les fluides **thixotropes**, dont la viscosité diminue avec le temps de cisaillement puis se reconstitue au repos.

Les **épaississants** modifient cette rhéologie. Parmi les plus utilisés :

- les polymères **acryliques réticulés** (carbomères), qui s'activent par neutralisation et donnent des gels transparents ;
- les **gommes naturelles** (xanthane, gomme de guar), efficaces à faible concentration, mais sensibles aux électrolytes et aux enzymes ;
- les **dérivés cellulosiques**, stables et polyvalents ;
- les **cires et alcools gras**, qui structurent les phases grasses.

Une mesure simple au viscosimètre rotatif, réalisée à plusieurs vitesses de cisaillement, permet de caractériser le comportement d'une formule et de comparer des lots entre eux.

## 3.5 Le rôle du pH

Le pH influence la stabilité chimique et physique de la formule. Il agit sur la charge des tensioactifs ioniques, sur l'activité des conservateurs (certains ne sont efficaces que dans une zone de pH donnée), sur l'hydrolyse de certains actifs et sur la gélification de certains polymères. Pour la peau, un pH proche de 5,5 est généralement recherché, car il est proche du pH naturel de l'épiderme ; ce n'est toutefois pas une obligation, et de nombreuses formules efficaces s'en écartent légèrement.

## 3.6 Résumé du chapitre

- La tension interfaciale explique la tendance des systèmes dispersés à se séparer.
- Les tensioactifs se classent par charge ; un système combinant plusieurs tensioactifs est généralement plus doux.
- Le HLB guide le choix des émulsionnants ; un mélange se calcule par moyenne pondérée.
- Une émulsion se stabilise par la combinaison d'un émulsionnant, d'un épaississant et d'un contrôle de la taille des gouttes.
- La rhéologie traduit la sensorialité et doit être mesurée, pas seulement observée.

## Exercices

1. Calculez le HLB d'un mélange de 70 % d'un émulsionnant de HLB 15 et de 30 % d'un émulsionnant de HLB 4.
2. Une émulsion O/W se sépare en trois jours à 45 °C. Quels mécanismes d'instabilité proposez-vous, et quels essais permettraient de les distinguer ?
3. Pourquoi un shampooing contenant uniquement un tensioactif anionique fort est-il souvent qualifié d'agressif ? Quelles solutions de formulation proposez-vous ?

## Approfondissement — HLB en pratique : calcul complet et limites

L'HLB (hydrophile-lipophile balance) de Griffin reste l'outil de premier choix pour une première sélection d'émulsifiant. La démarche : (1) déterminer l'HLB requis de la phase huileuse par la formule pondérée HLB_requis = Σ(w_i × HLB_i) / Σ w_i sur les seuls composants huileux qui ont un HLB ; (2) choisir un émulsifiant ou une paire dont l'HLB global s'en approche ; (3) valider par l'essai — l'HLB est un filtre, jamais une preuve de stabilité. Exemple : phase huileuse composée de 6 % de caprylic/capric triglyceride (HLB ≈ 7), 2 % de cetearyl alcohol (sans HLB, agent de structure) et 1 % de dimethicone (HLB ≈ 10) : HLB_requis = (6×7 + 1×10) / 7 = 7,4. Le couple glyceryl stearate citrate / cetearyl glucoside (≈ 10/10) stabilise correctement la plupart des huiles légères ; pour les huiles minérales lourdes ou la vaseline (HLB requis 9–12), il faut un couple plus hydrophile, par exemple ceteareth-20 / ceteareth-12.

Limites à connaître : l'HLB ne dit rien sur l'épaisseur et l'élasticité du film interfacial, ni sur la température de cristallisation des cires, ni sur le comportement électrolytique. Deux émulsifiants de même HLB peuvent donner des stabilités opposées. C'est pourquoi ce livre insiste sur le duo HLB + essais de stabilité, jamais sur l'un sans l'autre.

## Approfondissement — rhéologie : ce que la bouteille ne dit pas

Les émulsions cosmétiques sont presque toujours pseudo-plastiques avec un seuil d'écoulement (yield stress) : elles résistent au début de la contrainte puis s'affinent en cisaillement. Conséquences pratiques : (1) une viscosité unique (ex. à 10 rpm) ne décrit pas le produit ; il faut au minimum deux points de mesure, idéalement une courbe complète ; (2) la thixotropie (récupération progressive) gouverne la sensation sur la peau après application et le comportement à la pompe ; (3) le seuil d'écoulement garantit un maintien dans le pot et évite le synérèse ; (4) en QC, fixez des tolérances sur le couple (viscosimètre, broche, vitesse, température) — « 25 000 mPa·s » seul ne signifie rien.
