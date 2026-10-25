# Évaluation initiale : apparence, pH, viscosité, stress

[@SCREEN: Une paillasse de contrôle avec un colorimètre, un pH-mètre, un rhéomètre et des flacons en enceinte climatique, plus une courbe de viscosité en fonction du taux de cisaillement.]

## Ouverture : mesurer avant de vieillir

Un produit vient d'être fabriqué. Il est homogène, brillant, il a la bonne odeur, il s'étale comme prévu. Cette première impression est nécessaire, mais elle ne suffit pas : elle ne dit rien de ce qui se passera dans trois mois, ni de ce que donnera le même produit dans un autre contenant, ni de ce que mesurerait un appareil là où l'œil voit une uniformité.

L'évaluation initiale consiste à transformer une impression en données. Elle comporte quatre familles de mesures : l'apparence, le pH, la rhéologie, et les essais de stress. Ces quatre familles ne remplacent pas l'observation : elles la rendent comparable, transmissible et discutable.

Cette partie est aussi un exercice de lucidité. Chaque méthode a un domaine de validité, et l'utiliser hors de ce domaine produit des chiffres exacts et des conclusions fausses. Nous verrons plusieurs exemples.

## 1. Ce que doit contenir une évaluation initiale

### 1.1 Les quatre objectifs

Une évaluation initiale poursuit quatre objectifs. Décrire le produit de référence, afin de pouvoir dire si un lot ultérieur en diffère. Vérifier la conformité aux spécifications, afin de libérer ou non le lot. Alimenter les essais de stabilité, en fournissant la valeur de départ. Documenter les écarts, afin de relier un défaut observé à une cause.

### 1.2 Le tableau de référence

| Famille | Mesure | Méthode type | Fréquence |
|---|---|---|---|
| Apparence | Couleur, brillance, homogénéité | Colorimètre, observation | Chaque lot |
| Odeur | Profil | Panel de deux | Chaque lot |
| pH | pH à 25 °C | Électrode | Chaque lot |
| Rhéologie | Viscosité à taux défini | Rhéomètre | Chaque lot |
| Structure | Taille de goutte | Microscopie | Développement |
| Stabilité | Séparation, évolution | Observation, essais accélérés | Développement et suivi |

### 1.3 La règle des conditions

Toute mesure doit préciser trois conditions : la température, la méthode, et l'état de l'échantillon. Une viscosité sans température n'est pas une viscosité. Un pH sans méthode d'étalonnage n'est pas un pH. Une couleur sans illuminant n'est pas une couleur.

## 2. Apparence : couleur, brillance, homogénéité

### 2.1 Les trois dimensions de la couleur

La colorimétrie décrit une couleur dans un espace à trois dimensions. L'axe L* représente la clarté, de 0 pour le noir à 100 pour le blanc. L'axe a* représente la position vert-rouge. L'axe b* représente la position bleu-jaune.

Deux échantillons se comparent par leur écart total : ΔE* = √((ΔL*)² + (Δa*)² + (Δb*)²). Cet écart s'exprime sans unité.

### 2.2 Les seuils de perception

Les seuils couramment utilisés dans l'industrie, pour un observateur dans des conditions normalisées, sont les suivants : un écart inférieur à 1 est considéré comme imperceptible ; entre 1 et 2, il est perceptible par un œil entraîné ; entre 2 et 3,5, il est perceptible par un observateur non entraîné ; au-delà de 5, les couleurs sont perçues comme différentes.

Ces seuils dépendent de la teinte, de la texture et de la taille de l'échantillon. Un blanc et un beige n'ont pas la même tolérance perceptive. C'est pourquoi une spécification de couleur doit être établie sur le produit réel, et non sur une règle générale.

| ΔE* | Perception | Usage industriel |
|---|---|---|
| < 1 | Imperceptible | Tolérance de lot |
| 1 – 2 | Œil entraîné | Alerte |
| 2 – 3,5 | Œil non entraîné | Défaut visible |
| > 5 | Couleurs différentes | Non-conformité |

### 2.3 La brillance

La brillance se mesure par réflexion spéculaire à un angle défini, généralement 20°, 60° ou 85° selon le niveau de brillance. Un produit mat réfléchit peu ; un produit brillant réfléchit beaucoup dans un cône étroit.

La brillance dépend fortement de la rugosité de surface, qui dépend elle-même du procédé. Deux lots de composition identique peuvent différer en brillance si le refroidissement a produit des surfaces différentes. C'est un exemple de mesure qui renseigne sur le procédé autant que sur la formule.

### 2.4 L'homogénéité

L'homogénéité s'évalue par observation sous éclairage défini, sur une couche mince étalée, et par examen sous lumière rasante. Elle se documente par photographie normalisée : fond neutre, éclairage fixe, distance fixe, appareil fixe.

Une photographie non normalisée ne sert à rien : elle ne permet ni comparaison dans le temps, ni discussion entre deux observateurs.

## 3. Odeur et parfum : un contrôle sous-estimé

### 3.1 Pourquoi l'odeur se contrôle

L'odeur est un attribut de qualité perçue majeur, et un indicateur de dégradation. Une odeur de « rance » signale une oxydation ; une odeur « phénolée » signale une contamination ; une odeur « piquante » peut signaler un excès d'ammoniaque ou d'amine.

### 3.2 Comment l'évaluer

Trois conditions rendent une évaluation olfactive exploitable. Un vocabulaire défini : notes de tête, de cœur, de fond, avec des descripteurs communs. Une procédure fixe : même quantité, même contenant, même temps d'attente, même température. Deux observateurs au minimum, dont les réponses sont comparées.

| Condition | Valeur type | Effet si non maîtrisée |
|---|---|---|
| Quantité | 1 g sur papier | Intensité variable |
| Température | 25 °C | Volatilité différente |
| Temps d'attente | 0, 5, 30 min | Notes de tête confondues |
| Observateurs | 2 minimum | Avis isolé |

### 3.3 La limite de la méthode

L'évaluation olfactive est subjective, saturable et dépendante de l'état de l'observateur. Elle doit donc être utilisée comme un signal d'alerte, pas comme une mesure quantitative. Un écart d'odeur justifie une investigation, il ne constitue pas à lui seul une non-conformité, sauf si le critère a été posé ainsi.

## 4. pH : une mesure simple, des pièges nombreux

### 4.1 Le principe

Le pH est l'opposé du logarithme décimal de l'activité des ions hydronium : pH = − log a(H₃O⁺). Une électrode de verre produit une différence de potentiel proportionnelle au pH, selon la relation de Nernst : E = E° − 2,303 · (RT/F) · pH.

À 25 °C, le facteur 2,303·RT/F vaut 59,16 mV par unité de pH. C'est la pente théorique d'une électrode. Une électrode dont la pente mesurée s'écarte de cette valeur de plus de quelques pour cent est en fin de vie ou mal entretenue.

### 4.2 L'étalonnage

L'étalonnage se fait avec au moins deux solutions tampons encadrant la plage de mesure. Un étalonnage sur une plage étroite autour de la valeur attendue donne la meilleure justesse, mais ne détecte pas les défauts de linéarité. La pratique courante combine un étalonnage à trois points en développement et un étalonnage à deux points en routine.

| Paramètre | Valeur attendue | Contrôle |
|---|---|---|
| Pente | 95 – 105 % de la théorie | Étalonnage |
| Point zéro | ± 20 mV | Étalonnage |
| Temps de réponse | < 60 s | Observation |
| Dérive | < 0,05 pH/h | Vérification en série |

### 4.3 La température

La pente de Nernst varie avec la température, et l'équilibre acide-base aussi. Un pH mesuré à 20 °C et un pH mesuré à 25 °C peuvent différer de plusieurs dixièmes d'unité. La compensation automatique de température corrige l'effet sur la pente, mais pas l'effet réel de la température sur l'équilibre chimique du produit.

Conséquence pratique : la température de mesure doit être spécifiée, et la valeur rapportée doit être celle de la température spécifiée. Une comparaison entre deux lots mesurés à des températures différentes est invalide.

### 4.4 Les produits non aqueux et les mesures particulières

Pour les produits peu conducteurs, l'électrode de verre peut répondre lentement ou de façon instable. Certaines méthodes proposent une dilution préalable dans l'eau, mais la valeur obtenue est alors un pH apparent, qui dépend du taux de dilution. Cette valeur n'est comparable qu'à une valeur obtenue avec le même protocole.

### 4.5 Les limites du pH

Le pH mesure l'activité des ions hydronium dans la phase aqueuse. Dans une émulsion, il ne décrit pas l'acidité de l'interface, ni la spéciation des acides lipophiles. Deux produits de même pH peuvent avoir des propriétés très différentes vis-à-vis de la peau, de la conservation et de la stabilité.

| Situation | Ce que mesure le pH | Ce qu'il ne mesure pas |
|---|---|---|
| Émulsion H/E | Phase aqueuse continue | Interface, phase huileuse |
| Gel acide | Activité des ions H₃O⁺ | Réserve acide |
| Produit peu conducteur | Valeur instable | Acidité totale |
| Solution tamponnée | pH d'équilibre | Capacité tampon |

## 5. Conductivité et tests rapides de stabilité

### 5.1 Le principe de la conductivité

Une émulsion huile-dans-eau conduit le courant, car la phase continue est aqueuse. Une émulsion eau-dans-huile ne conduit pas. La conductivité permet donc de vérifier le sens de l'émulsion, ce qui est un contrôle simple et rapide.

Une chute brutale de conductivité dans une émulsion H/E signale souvent une inversion ou une séparation, avec passage à une phase continue huileuse.

### 5.2 Le test de dilution

Une goutte d'émulsion déposée dans l'eau se disperse si la phase continue est aqueuse ; elle reste en goutte si la phase continue est huileuse. C'est un test de terrain, immédiat, qui ne demande aucun instrument.

### 5.3 Le test de la tache

Une goutte déposée sur papier filtre : une émulsion H/E s'étale et mouille le papier ; une émulsion E/H reste en goutte. Ce test est qualitatif et sensible à la viscosité, mais il complète utilement les deux précédents.

| Test | Résultat H/E | Résultat E/H |
|---|---|---|
| Conductivité | Élevée | Faible |
| Dilution | Dispersion | Goutte |
| Tache sur papier | Mouille | Reste en goutte |

## 6. Rhéologie : ce que mesure un viscosimètre

### 6.1 La viscosité n'est pas une constante

Pour un liquide newtonien, la contrainte est proportionnelle au taux de cisaillement, et le rapport est constant : c'est la viscosité. Les émulsions, les gels et les produits structurés ne sont pas newtoniens : leur viscosité apparente dépend du taux de cisaillement appliqué.

Une valeur de viscosité sans indication du taux de cisaillement, ou sans indication du mobile et de la vitesse, n'est pas interprétable.

### 6.2 Trois grandeurs à distinguer

La viscosité apparente est le rapport entre contrainte et taux de cisaillement à un point donné. La contrainte seuil est la contrainte minimale à appliquer pour mettre le produit en écoulement. La thixotropie décrit la dépendance à l'histoire de cisaillement : un produit thixotrope voit sa viscosité diminuer lorsqu'il est cisaillé, puis remonter au repos, avec un retard.

### 6.3 Les instruments

| Instrument | Ce qu'il impose | Ce qu'il mesure | Limite |
|---|---|---|---|
| Viscosimètre à mobile | Vitesse, mobile défini | Couple | Taux de cisaillement non uniforme |
| Cône-plan | Taux de cisaillement défini | Contrainte | Échantillon peu chargé en particules |
| Plan-plan | Taux défini, entrefer réglable | Contrainte | Effets de bord |
| Capillaire | Écoulement forcé | Perte de charge | Non adapté aux gels |

### 6.4 La loi d'Ostwald-de Waele

De nombreux produits suivent une loi de puissance : τ = K · γ̇^n, avec τ la contrainte, γ̇ le taux de cisaillement, K l'indice de consistance et n l'indice d'écoulement. Pour n inférieur à 1, le produit est rhéofluidifiant.

Prenons deux produits. Le produit A a K = 40 Pa·s^n et n = 0,25. Le produit B a K = 8 Pa·s^n et n = 0,70. À un taux de cisaillement de 1 s⁻¹, la viscosité apparente vaut K, soit 40 et 8 Pa·s. Mais à 100 s⁻¹ : pour A, 40 × 100^(−0,75) = 40 / 31,6 = 1,26 Pa·s ; pour B, 8 × 100^(−0,30) = 8 / 3,98 = 2,01 Pa·s.

Le classement s'inverse. Le produit A est plus épais au repos et plus fluide à l'étalement ; le produit B est l'inverse. Un classement unique n'a donc pas de sens : il faut choisir le taux de cisaillement correspondant à l'usage.

### 6.5 Le protocole de mesure

Un protocole rhéologique comporte six éléments : la géométrie, l'entrefer, la température, la rampe de cisaillement, la durée, et le protocole de remise à zéro de l'histoire mécanique. Ce dernier point est souvent omis : un échantillon prélevé après homogénéisation n'a pas la même histoire qu'un échantillon au repos depuis 24 heures.

| Élément | Exemple | Pourquoi c'est nécessaire |
|---|---|---|
| Géométrie | Cône-plan 40 mm, 2° | Définit le taux appliqué |
| Entrefer | 0,05 mm | Influence la mesure |
| Température | 25,0 ± 0,1 °C | Viscosité très sensible |
| Rampe | 0,1 → 100 s⁻¹ en 3 min | Courbe complète |
| Repos préalable | 24 h | Histoire mécanique |
| Répétition | 3 mesures | Dispersion |

## 7. Taille de goutte et microscopie

### 7.1 Pourquoi mesurer la taille

La taille des gouttes conditionne la stabilité, la texture et l'aspect. Une émulsion fine est plus stable à la crémation, plus blanche, plus lisse. Une émulsion grossière est plus brillante, plus fluide, et plus fragile.

### 7.2 Les méthodes

La microscopie optique donne une image et une distribution approximative. Elle est simple, mais elle ne voit pas les gouttes inférieures à la limite de résolution, et elle est biaisée par la préparation de lame. La diffraction laser donne une distribution en volume, plus fiable statistiquement, mais elle suppose une dilution qui peut modifier l'échantillon.

| Méthode | Grandeur | Avantage | Limite |
|---|---|---|---|
| Microscopie | Diamètre observé | Direct, visuel | Biais de lame, seuil de résolution |
| Diffraction laser | Distribution en volume | Statistique | Dilution nécessaire |
| Diffusion dynamique | Taille nanométrique | Fines dispersions | Non adaptée aux émulsions |

### 7.3 L'indice de polydispersité

Une émulsion n'a jamais une taille unique. On caractérise la distribution par une valeur centrale et une largeur. Deux émulsions de même diamètre moyen peuvent avoir des distributions très différentes, et donc des stabilités différentes.

## 8. Essais de stress : accélérer le temps sans se tromper

### 8.1 Le principe

Les essais de stress soumettent le produit à des conditions plus sévères que les conditions d'usage, afin de révéler en quelques semaines des mécanismes qui se manifesteraient en plusieurs mois. Ils ne remplacent pas le vieillissement réel : ils l'anticipent, avec une incertitude qu'il faut connaître.

### 8.2 Les quatre familles d'essais

La température élevée accélère les réactions chimiques et les changements de phase. Les cycles de température testent la résistance aux contraintes mécaniques de dilatation et de cristallisation. La centrifugation applique une contrainte gravitationnelle intense et révèle les instabilités de séparation. L'exposition lumineuse révèle les mécanismes photochimiques.

| Essai | Ce qu'il révèle | Ce qu'il ne révèle pas |
|---|---|---|
| 40 °C | Oxydation, hydrolyse, changement de phase | Séparation lente |
| Cycles gel-dégel | Cristallisation, synérèse | Oxydation |
| Centrifugation | Séparation, crémation | Cinétique réelle |
| Lumière | Photodégradation, couleur | Stabilité mécanique |

### 8.3 La centrifugation : calcul de la contrainte

La force centrifuge relative s'écrit RCF = 1,118 × 10⁻⁵ × r × N², avec r le rayon en centimètres et N la vitesse en tours par minute.

Pour r = 10 cm et N = 3 000 tr·min⁻¹ : RCF = 1,118 × 10⁻⁵ × 10 × 9 × 10⁶ = 1 006. La contrainte est donc environ mille fois la gravité.

Une centrifugation de 15 minutes à 1 000 g ne correspond pas à un temps d'usage précis : elle révèle une instabilité potentielle, sans fournir d'équivalence temporelle fiable. C'est pourquoi la centrifugation est un essai de dépistage, jamais une preuve de stabilité.

## 9. Cycles de température et gel-dégel

### 9.1 Pourquoi ce test existe

Un produit peut passer l'été dans un colis, l'hiver dans un entrepôt non chauffé, puis revenir à température ambiante. Les cycles de température reproduisent ces alternances et révèlent trois défauts : la cristallisation irréversible d'une phase grasse, la synérèse d'un gel, et l'apparition de grains par recristallisation.

### 9.2 Le protocole type

Un cycle courant associe 24 heures à − 10 °C, puis 24 heures à 25 °C, répété trois à cinq fois. Certains protocoles utilisent − 5 °C ou − 18 °C, et 40 °C pour la phase chaude, afin d'accentuer la contrainte.

Le nombre de cycles et les températures ne sont pas normalisés pour les cosmétiques : ils se choisissent en fonction de la chaîne logistique réelle du produit. Un produit destiné à un marché tropical n'a pas le même profil qu'un produit destiné à un marché tempéré.

| Paramètre | Valeur type | Variante |
|---|---|---|
| Température basse | − 10 °C | − 5 °C, − 18 °C |
| Température haute | 25 °C | 40 °C |
| Durée par palier | 24 h | 12 h |
| Nombre de cycles | 3 à 5 | Jusqu'à 10 |
| Observations | Aspect, séparation, grains | + rhéologie |

### 9.3 L'interprétation

Un produit qui ressort intact après cinq cycles est robuste vis-à-vis de la cristallisation. Un produit qui présente des grains après deux cycles a un problème de cinétique de cristallisation, souvent lié à l'émulsifiant ou au procédé de refroidissement.

Attention à un piège : un produit qui se sépare au dégel mais qui se réhomogénéise par agitation simple n'a pas le même défaut qu'un produit dont la séparation est irréversible. Le critère doit distinguer les deux cas.

## 10. Lumière : mesurer l'énergie et non la durée

### 10.1 L'unité pertinente

L'effet de la lumière dépend de l'énergie reçue, c'est-à-dire de l'éclairement multiplié par la durée. L'unité usuelle est le lux-heure. Une exposition de 1,2 million de lux-heures correspond, par exemple, à 1 200 heures à 1 000 lux, soit cinquante jours en continu.

### 10.2 Le protocole

Une chambre d'exposition normalisée contrôle l'éclairement, la température et parfois l'humidité. Les échantillons sont placés dans des récipients identiques à ceux du marché, car le matériau filtre une partie du spectre.

| Paramètre | Valeur type | Remarque |
|---|---|---|
| Éclairement | 1 000 – 1 200 lux | Mesuré au niveau des échantillons |
| Énergie cumulée | 1,2 × 10⁶ lux·h | Pratique issue du domaine pharmaceutique |
| Température | 25 °C | Contrôlée |
| Durée | 40 – 50 jours | Selon l'éclairement |
| Témoin | Échantillon à l'abri | Indispensable |

Le témoin à l'abri de la lumière est indispensable : sans lui, on ne peut pas distinguer l'effet de la lumière de l'effet du temps passé à 25 °C.

### 10.3 Les mécanismes révélés

Trois mécanismes dominent : la décoloration des colorants, l'oxydation des huiles insaturées photo-amorcée, et la dégradation de certains actifs, notamment les vitamines et les filtres UV. Les filtres UV sont un cas particulier : leur fonction est d'absorber la lumière, ce qui les rend eux-mêmes vulnérables.

## 11. Accélération par la température : ce que permet et ce que ne permet pas la loi d'Arrhenius

### 11.1 La relation

La constante de vitesse d'une réaction chimique suit souvent une loi d'Arrhenius : k = A · exp(−Ea / (R·T)), avec Ea l'énergie d'activation, R la constante des gaz et T la température absolue. Le rapport des constantes entre deux températures s'écrit : k₂ / k₁ = exp(−Ea/R · (1/T₂ − 1/T₁)).

### 11.2 Un exemple chiffré

Prenons une énergie d'activation de 75 kJ·mol⁻¹, valeur plausible pour une oxydation lipidique. Entre 25 °C (298,15 K) et 40 °C (313,15 K) : 1/298,15 − 1/313,15 = 0,0001608 K⁻¹. Multiplié par 75 000 / 8,314 = 9 021, la différence vaut 1,451. L'exponentielle vaut 4,27.

La réaction est donc environ 4,3 fois plus rapide à 40 °C qu'à 25 °C. Trois mois à 40 °C correspondent approximativement à treize mois à 25 °C, pour cette réaction et cette énergie d'activation.

### 11.3 Les limites

Trois limites rendent l'extrapolation fragile. Premièrement, l'énergie d'activation n'est pas connue : on prend une valeur plausible, ce qui introduit une incertitude importante. Deuxièmement, le mécanisme peut changer avec la température : une réaction dominante à 40 °C peut ne pas être celle qui domine à 25 °C. Troisièmement, les phénomènes physiques — séparation, crémation, cristallisation — ne suivent pas une loi d'Arrhenius.

| Cas | Arrhenius applicable | Remarque |
|---|---|---|
| Oxydation lipidique | Oui, approximativement | Ea typique 60 – 90 kJ·mol⁻¹ |
| Hydrolyse | Oui | Dépend du pH |
| Séparation de phases | Non | Phénomène physique |
| Cristallisation | Non | Cinétique de nucleation |
| Photodégradation | Non | Dépend de l'énergie lumineuse |

La conclusion pratique est claire : l'essai à 40 °C est un outil de dépistage et un indicateur de tendance. Il ne remplace pas les données à température ambiante sur la durée de vie annoncée.

## 12. Le plan de stabilité

### 12.1 La structure

Un plan de stabilité définit : les conditions, la durée, les points de mesure, les grandeurs suivies, les critères d'acceptation, et les échantillons de réserve. Il se rédige avant l'essai, et il ne se modifie pas en cours d'essai sans justification tracée.

| Condition | Température | Humidité | Durée minimale |
|---|---|---|---|
| Ambiante | 25 ± 2 °C | 60 ± 5 % HR | 12 à 24 mois |
| Accélérée | 40 ± 2 °C | 75 ± 5 % HR | 3 à 6 mois |
| Intermédiaire | 30 ± 2 °C | 65 ± 5 % HR | 6 à 12 mois |
| Cycles | − 10 / 25 °C | — | 3 à 5 cycles |
| Lumière | 25 °C | — | 1,2 × 10⁶ lux·h |

Ces conditions relèvent de la pratique industrielle courante dans le domaine cosmétique. Elles s'inspirent des schémas utilisés en pharmacie, mais il n'existe pas, pour les cosmétiques, un texte unique imposant un plan précis : le règlement exige une stabilité démontrée, pas une méthode unique.

### 12.2 Les points de mesure

Un plan type prévoit des mesures à 0, 1, 2, 3, 6, 9, 12, 18 et 24 mois pour la condition ambiante, et à 0, 1, 2, 3 et 6 mois pour la condition accélérée. Les points sont plus rapprochés au début, car les évolutions initiales sont les plus rapides.

### 12.3 Les grandeurs suivies

Les grandeurs suivies sont celles qui figurent dans la spécification : aspect, couleur, odeur, pH, viscosité, et le cas échéant teneur en actif et test microbiologique. Suivre une grandeur qui ne figure pas dans la spécification produit des données sans critère, donc sans décision.

### 12.4 Le nombre d'échantillons

Le nombre d'échantillons doit couvrir les points de mesure, les répétitions et les réserves. Une réserve est nécessaire pour refaire une mesure douteuse, et pour répondre à une question ultérieure. Un plan qui ne prévoit aucune réserve se trouve démuni au premier résultat inattendu.

## 13. Critères d'acceptation et décision

### 13.1 Poser les critères avant

Un critère d'acceptation est une valeur ou un état, défini avant l'essai, en dessous duquel le produit est accepté. Un critère posé après l'essai n'est pas un critère, c'est une rationalisation.

### 13.2 Les trois catégories de critères

Les critères absolus, qui ne tolèrent aucun écart : absence de séparation visible, absence de développement microbien. Les critères gradués, qui acceptent une évolution limitée : variation de pH de ± 0,3, variation de viscosité de ± 20 %, variation de couleur de ΔE inférieur à 3. Les critères qualitatifs, qui reposent sur une évaluation définie : odeur conforme au référentiel.

| Grandeur | Critère type | Type |
|---|---|---|
| Aspect | Absence de séparation | Absolu |
| pH | ± 0,3 unité | Gradué |
| Viscosité | ± 20 % de la valeur initiale | Gradué |
| Couleur | ΔE < 3 | Gradué |
| Odeur | Conforme au référentiel | Qualitatif |
| Microbiologie | Conforme ISO 11930 | Absolu |

### 13.3 La notion de tendance

Un résultat qui reste dans le critère mais qui évolue régulièrement dans le même sens doit alerter. Une viscosité qui passe de 100 à 85 % en trois mois est encore conforme, mais la tendance indique qu'elle sortira du critère avant la fin de la durée de vie annoncée.

L'analyse de tendance est donc aussi importante que le respect du critère. C'est elle qui permet de prévoir, et donc d'anticiper.

## 14. Cas guidé 1 : un pH qui dérive de 5,2 à 6,1

### 14.1 Les faits

Un gel à pH initial 5,20 présente, après trois mois à 40 °C, un pH de 6,10, soit une dérive de + 0,90 unité. À 25 °C, le pH reste à 5,35 après six mois.

### 14.2 Les hypothèses

Première hypothèse : une réaction d'hydrolyse qui consomme un acide ou libère une base. Deuxième : une absorption de dioxyde de carbone atmosphérique, qui reste faible dans un récipient fermé mais peut être significative si le produit est conservé ouvert. Troisième : une réaction entre l'actif acide et un composant du récipient. Quatrième : une désorption d'amine issue d'un polymère ou d'un parfum.

### 14.3 Les essais

| Essai | Résultat | Conclusion |
|---|---|---|
| Récipient scellé sous azote | Dérive + 0,25 | Rôle de l'oxygène/CO₂ confirmé |
| Récipient ouvert | Dérive + 0,95 | CO₂ atmosphérique en cause |
| Dosage de l'actif acide | − 12 % | Consommation de l'acide |
| pH du témoin sans actif | + 0,05 | Actif en cause |

### 14.4 La conclusion

Deux causes additives : la consommation de l'actif acide, qui réduit la réserve acide, et l'échange avec l'atmosphère, qui apporte du CO₂. La correction combine une augmentation de la capacité tampon, un conditionnement plus étanche, et une marge de pH initial plus basse.

La leçon : une dérive de pH n'a pas toujours une cause chimique interne. L'atmosphère et le récipient sont des partenaires de la réaction.

## 15. Cas guidé 2 : une viscosité qui baisse de 30 % en six semaines

### 15.1 Les faits

Un gel présente une viscosité initiale de 28 000 mPa·s à 25 °C. Après six semaines à 40 °C, elle est de 19 000 mPa·s. L'aspect reste homogène, le pH est stable.

### 15.2 Les hypothèses

Première : une dégradation du polymère par hydrolyse, favorisée par la température. Deuxième : une modification de la structure du réseau, par exemple une relaxation des enchevêtrements. Troisième : une interaction avec un électrolyte libéré par une matière première. Quatrième : une évolution de l'émulsifiant, qui modifie la fraction volumique effective des gouttes.

### 15.3 Les essais

| Essai | Résultat | Conclusion |
|---|---|---|
| Viscosité à 25 °C après retour | 19 500 | Non réversible |
| Masse molaire du polymère | − 18 % | Dégradation |
| Conductivité | Stable | Pas de libération d'électrolyte |
| Taille de goutte | Stable | Structure dispersée inchangée |

### 15.4 La conclusion

La dégradation du polymère est établie. Deux corrections sont possibles : choisir un grade plus résistant à l'hydrolyse, ou augmenter légèrement la concentration pour conserver la viscosité en fin de vie. La seconde solution modifie la formule et exige une nouvelle évaluation ; la première est préférable.

## 16. Cas guidé 3 : une séparation à la centrifugation qui ne se produit jamais en réel

### 16.1 Les faits

Un lait hydratant présente, après centrifugation à 3 000 tr·min⁻¹ pendant 30 minutes, un léger anneau huileux en surface. Aucune séparation n'est observée après douze mois à température ambiante.

### 16.2 L'interprétation

Trois explications sont possibles. La première est que la séparation est réelle mais très lente : la centrifugation révèle une instabilité qui se manifesterait au-delà de la durée de vie. La deuxième est que la centrifugation déforme le film interfacial par compression, ce qui crée un artefact. La troisième est que l'anneau provient d'huile libre non émulsionnée, présente dès la fabrication à l'état de traces.

### 16.3 Le diagnostic

Une observation au microscope avant et après centrifugation permet de distinguer l'artefact de la réalité : si les gouttes grossissent, la coalescence est réelle ; si elles sont intactes, l'anneau provient d'huile libre.

| Observation | Interprétation | Action |
|---|---|---|
| Gouttes intactes, anneau fin | Huile libre résiduelle | Améliorer l'émulsification |
| Gouttes grossies | Coalescence sous contrainte | Revoir le film interfacial |
| Séparation réversible | Instabilité mécanique | Revoir la rhéologie |

### 16.4 La conclusion

La centrifugation est un test de dépistage destiné à hiérarchiser des formules, pas à décider seul d'une conformité. Un résultat positif impose une investigation ; il ne constitue pas une preuve de non-conformité en soi.

## 17. Compatibilité contenant-contenu

### 17.1 Pourquoi c'est une mesure à part entière

Un produit n'est stable que dans son récipient. Trois phénomènes déjà évoqués en partie 04 — adsorption, migration, perméation — se mesurent par des essais dédiés, réalisés sur le matériau réel.

### 17.2 Les essais à prévoir

Le premier est l'essai de contact : produit en contact avec le matériau, aux conditions de stabilité, avec dosage de l'actif et recherche de migrants. Le deuxième est l'essai de vieillissement du matériau seul, pour distinguer une dégradation du produit d'une dégradation du récipient. Le troisième est l'essai de contrainte mécanique : chute, compression, ouverture répétée, qui révèle les défauts d'usage.

| Essai | Objet | Durée type |
|---|---|---|
| Contact à 40 °C | Adsorption, migration | 1 à 3 mois |
| Matériau seul à 40 °C | Vieillissement du récipient | 1 à 3 mois |
| Chute | Résistance mécanique | Immédiat |
| Ouverture répétée | Fonctionnement | 50 à 200 cycles |
| Perméation | Échange avec l'atmosphère | 1 à 3 mois |

### 17.3 Le cas des pompes et des valves

Les systèmes de distribution ajoutent des pièces mobiles, des ressorts et des joints. Ce sont souvent les éléments les plus sensibles, parce qu'ils contiennent des matériaux différents et qu'ils subissent des contraintes répétées. Un test de fonctionnement à mi-vie est aussi important qu'un test de dosage initial.

## 18. Métrologie : trois mots pour trois réalités

### 18.1 Répétabilité, reproductibilité, justesse

La répétabilité décrit la dispersion de mesures répétées par le même opérateur, avec le même instrument, dans un court intervalle. La reproductibilité décrit la dispersion entre opérateurs, instruments ou jours différents. La justesse décrit l'écart entre la valeur mesurée et la valeur vraie.

Ces trois grandeurs ne se compensent pas. Un instrument répétable peut être faux ; un instrument juste peut être dispersé.

### 18.2 Un exemple sur la viscosité

Trois mesures consécutives donnent 27 800, 28 200 et 28 000 mPa·s. La dispersion est faible : la répétabilité est bonne. Le même échantillon mesuré par un autre opérateur avec un autre mobile donne 31 500 mPa·s. L'écart de 12 % révèle un problème de reproductibilité, souvent dû à une différence de protocole.

| Grandeur | Définition | Exemple de valeur |
|---|---|---|
| Répétabilité | Dispersion à court terme | 1,4 % |
| Reproductibilité | Dispersion entre conditions | 12 % |
| Justesse | Écart à la valeur vraie | Inconnue sans étalon |

### 18.3 Ce que cela change pour les spécifications

Une spécification plus serrée que la reproductibilité de la méthode produit des non-conformités aléatoires. Avant de fixer une tolérance, il faut donc connaître la dispersion de la méthode. C'est un principe simple et fréquemment oublié.

## 19. Le rapport d'évaluation initiale

### 19.1 La structure

Un rapport d'évaluation comporte six parties : l'identification de l'échantillon, les conditions de mesure, les résultats bruts, les résultats calculés, la comparaison à la spécification, et la conclusion. Les résultats bruts sont indispensables : sans eux, le calcul n'est pas vérifiable.

### 19.2 Les erreurs de rédaction

Trois erreurs reviennent. La première est de ne rapporter que la conclusion, sans les données. La deuxième est d'omettre les conditions de mesure. La troisième est de confondre une valeur non mesurée avec une valeur normale.

| Partie | Contenu | Erreur fréquente |
|---|---|---|
| Identification | Lot, date, code | Absent |
| Conditions | Température, méthode | Omises |
| Résultats bruts | Valeurs lues | Remplacés par la moyenne |
| Résultats calculés | Moyennes, écarts | Non vérifiables |
| Comparaison | Écart à la spécification | Non chiffrée |
| Conclusion | Conforme ou non | Nuancée sans critère |

## 20. Dix pièges fréquents

1. Mesurer un pH sans préciser la température.
2. Comparer deux viscosités obtenues avec des mobiles différents.
3. Fixer une tolérance de couleur sans connaître la répétabilité du colorimètre.
4. Conclure à une instabilité sur un seul résultat de centrifugation.
5. Interpréter un essai à 40 °C comme une durée de vie.
6. Oublier le témoin à l'abri de la lumière.
7. Suivre une grandeur absente de la spécification.
8. Poser les critères d'acceptation après avoir vu les résultats.
9. Confondre séparation réversible et séparation irréversible.
10. Rédiger un rapport sans résultats bruts.

## 21. Auto-évaluation

**1. Quelles sont les trois dimensions de la couleur en L*a*b* ?** Clarté, axe vert-rouge, axe bleu-jaune.

**2. Quelle est la valeur de la pente de Nernst à 25 °C ?** 59,16 mV par unité de pH.

**3. Pourquoi une électrode dont la pente est de 85 % est-elle suspecte ?** Parce qu'elle s'écarte significativement de la théorie, ce qui indique un vieillissement ou un défaut.

**4. Que mesure la conductivité d'une émulsion ?** Le caractère continu de la phase aqueuse, donc le sens de l'émulsion.

**5. Que vaut la viscosité apparente d'un produit de loi d'Ostwald à 100 s⁻¹ si K = 40 et n = 0,25 ?** 1,26 Pa·s.

**6. Pourquoi un classement de viscosité peut-il s'inverser selon le taux de cisaillement ?** Parce que les indices d'écoulement diffèrent.

**7. Quelle est la force centrifuge relative à 3 000 tr·min⁻¹ pour r = 10 cm ?** Environ 1 006 fois la gravité.

**8. Que révèle un essai de gel-dégel ?** La cristallisation, la synérèse et la recristallisation.

**9. Pourquoi faut-il un témoin à l'abri de la lumière ?** Pour distinguer l'effet de la lumière de l'effet du temps.

**10. Quel est le rapport de vitesse réactionnelle entre 25 et 40 °C pour Ea = 75 kJ·mol⁻¹ ?** Environ 4,3.

**11. Sur quels phénomènes Arrhenius ne s'applique-t-il pas ?** Les phénomènes physiques : séparation, cristallisation, crémation.

**12. Pourquoi une tendance conforme doit-elle alerter ?** Parce qu'elle annonce une sortie de critère avant la fin de la durée de vie.

**13. Quelle est la différence entre répétabilité et reproductibilité ?** La première est à court terme et à conditions constantes ; la seconde varie opérateur, instrument ou jour.

**14. Pourquoi une spécification plus serrée que la méthode est-elle dangereuse ?** Elle produit des non-conformités aléatoires.

**15. Que doit contenir un rapport d'évaluation ?** Identification, conditions, résultats bruts, résultats calculés, comparaison, conclusion.

## 22. Glossaire

**Crémation** : remontée des gouttes d'huile sous l'effet de la différence de densité.
**Indice d'écoulement** : exposant n de la loi d'Ostwald-de Waele.
**Justesse** : proximité entre valeur mesurée et valeur vraie.
**RCF** : force centrifuge relative, rapportée à la gravité.
**Reproductibilité** : dispersion des mesures entre conditions différentes.
**Répétabilité** : dispersion des mesures dans des conditions identiques.
**Synérèse** : expulsion de liquide d'un gel.
**Thixotropie** : dépendance de la viscosité à l'histoire de cisaillement, avec réversibilité au repos.

## 23. Déroulé minuté de la séance

| Temps | Séquence | Contenu | Support |
|---|---|---|---|
| 0 – 5 min | Ouverture | Mesurer avant de vieillir | Paillasse de contrôle |
| 5 – 15 min | Apparence | Couleur, brillance, homogénéité | Échelle ΔE |
| 15 – 22 min | Odeur | Vocabulaire et procédure | Grille sensorielle |
| 22 – 35 min | pH | Nernst, étalonnage, température | 59,16 mV/pH |
| 35 – 50 min | Rhéologie | Ostwald, 1,26 vs 2,01 Pa·s | Courbe de viscosité |
| 50 – 60 min | Stress | Température, cycles, lumière, centrifugation | Tableau des essais |
| 60 – 72 min | Plan de stabilité | Conditions, points, critères | Tableau du plan |
| 72 – 78 min | Cas | pH qui dérive | Tableau des essais |
| 78 – 80 min | Synthèse | Dix pièges | |

## 24. Conclusion et transition

Nous savons maintenant décrire un produit avec des grandeurs comparables, mesurer ce qui peut l'être, et interpréter les essais de stress sans leur prêter une précision qu'ils n'ont pas.

Trois idées structurent cette partie. D'abord, une mesure sans condition n'est pas une mesure. Ensuite, un essai accéléré est un outil de dépistage, pas une preuve de durée de vie. Enfin, une tendance conforme est une information aussi utile qu'un écart net, parce qu'elle permet de prévoir.

La partie 08 referme le cycle : elle traite de la documentation, des données, des bonnes pratiques de laboratoire et du dossier de lot. Ce qui a été mesuré ne vaut que s'il est enregistré de façon lisible, retrouvable et vérifiable.

## Références vérifiées

1. ISO 3219-1:2021 et ISO 3219-2:2021. Rhéologie — vocabulaire et principes des mesures rotationnelles.
2. ISO 2555:2018. Plastiques — résines à l'état liquide ou en émulsion ou dispersion — détermination de la viscosité apparente par la méthode du viscosimètre à rotation du type Brookfield.
3. Barel, A. O.; Paye, M.; Maibach, H. I., eds. *Handbook of Cosmetic Science and Technology*, 4e éd., CRC Press, 2014.
4. ISO 11930:2019. Évaluation de la protection antimicrobienne d'un produit cosmétique.
5. Règlement (CE) n° 1223/2009, annexe I, partie A, points 2 et 3 : stabilité et qualité microbiologique.
6. Tadros, T. F. *Emulsion Formation and Stability*, Wiley-VCH, 2013.

## 25. Texture : décrire ce que la main ressent

### 25.1 Pourquoi la texture se mesure aussi

La texture est l'attribut qui décide de la fidélité d'usage, et c'est aussi celui qui évolue le plus vite au vieillissement. Une crème qui devient plus ferme ou plus granuleuse est perçue comme un produit différent, même si sa composition n'a pas changé.

### 25.2 Les descripteurs

Les descripteurs les plus utilisés sont : la fermeté à la prise, la résistance à l'étalement, la vitesse de rupture, la quantité de résidu, la sensation de gras, et la durée de la sensation. Ces descripteurs se notent sur des échelles simples, de 1 à 5, après entraînement sur un référentiel.

| Descripteur | Ce qu'il décrit | Mesure instrumentale associée |
|---|---|---|
| Fermeté | Résistance à la déformation | Module de stockage |
| Étalement | Travail nécessaire | Viscosité à faible cisaillement |
| Résidu | Matière laissée sur la peau | Rhéologie après évaporation |
| Gras | Sensation lipidique | Fraction huileuse libre |

### 25.3 L'écart entre instrument et perception

Un rhéomètre mesure une contrainte et une déformation. La perception combine la contrainte, la vitesse d'application, la chaleur de la peau et la friction. Deux produits de même module peuvent être perçus différemment si leur vitesse de rupture diffère.

C'est pourquoi une spécification purement instrumentale est insuffisante pour un produit dont la texture est l'argument principal. Elle doit être complétée par une évaluation sensorielle, même légère.

## 26. Microbiologie de routine : ce que l'évaluation initiale doit inclure

### 26.1 Les deux niveaux

Le premier niveau est le contrôle du produit fini : recherche de germes spécifiés selon les critères applicables. Le second est l'évaluation de la protection antimicrobienne, qui relève d'un essai dédié et non d'un simple comptage.

### 26.2 Pourquoi le comptage ne suffit pas

Un produit peut être conforme au comptage à la libération et échouer en conservation, parce que sa protection n'empêche pas la croissance lors des contaminations d'usage. Inversement, un produit dont la protection est efficace peut présenter un comptage initial non nul si l'hygiène de fabrication est insuffisante.

Les deux essais sont donc complémentaires : le comptage évalue l'hygiène, l'essai de protection évalue la formule.

| Essai | Ce qu'il évalue | Moment |
|---|---|---|
| Comptage aérobies mésophiles | Hygiène de fabrication | Chaque lot |
| Recherche de germes spécifiés | Absence de pathogènes | Chaque lot ou selon plan |
| Essai de protection antimicrobienne | Efficacité de la formule | Développement et changement majeur |

### 26.3 Le lien avec l'eau et l'emballage

Une contamination chronique provient presque toujours de l'eau, d'un biofilm dans une conduite, ou d'un récipient mal lavé. Le diagnostic microbiologique doit donc inclure l'environnement de fabrication, pas seulement le produit.

## 27. Cas guidé 4 : une odeur de rance détectée à trois semaines

### 27.1 Les faits

Un lait corporel présente, à trois semaines à 25 °C, une odeur décrite comme « carton humide » par deux observateurs. Aucun changement de couleur n'est mesuré, le pH est stable, la viscosité est inchangée.

### 27.2 Le diagnostic

L'odeur « carton » est typique des aldéhydes issus de la dégradation des hydroperoxydes. Le dosage confirme : indice de peroxyde 18 meq O₂·kg⁻¹ et indice d'anisidine 11, contre 3 et 2 au départ. Le TOTOX passe de 7 à 40.

### 27.3 La recherche de cause

| Vérification | Résultat | Conclusion |
|---|---|---|
| Indice de peroxyde de l'huile à réception | 7,5 | Au-dessus de la spécification (5) |
| Teneur en fer de l'huile | 1,8 ppm | Élevée |
| Présence de chélatant | Aucune | Absence de protection secondaire |
| Teneur en antioxydant | 0,02 % | Faible |
| Exposition à la lumière | Vitrine | Facteur aggravant |

### 27.4 La correction

La correction combine quatre actions : une spécification d'achat avec indice de peroxyde maximal et teneur en fer maximale, l'ajout d'un chélatant, l'augmentation de la teneur en antioxydant primaire, et un conditionnement opaque.

L'évaluation à trois semaines a coûté quelques jours ; une découverte après commercialisation aurait coûté un rappel. C'est l'argument économique de l'évaluation initiale.

## 28. Ce que l'évaluation initiale ne peut pas dire

Trois choses échappent à l'évaluation initiale, et il faut le savoir pour ne pas lui demander l'impossible.

Premièrement, elle ne prédit pas le comportement en usage réel : la contamination par les doigts, les températures d'une salle de bain, l'exposition au soleil ne sont pas reproduites fidèlement.

Deuxièmement, elle ne remplace pas la surveillance après commercialisation : les données de pharmacovigilance et de cosmétovigilance apportent des informations que nul essai ne fournit.

Troisièmement, elle ne garantit pas l'absence de défaut de fabrication : un lot peut être conforme en évaluation initiale et issu d'un procédé déviant, si le contrôle ne porte pas sur le bon attribut.

Reconnaître ces limites n'affaiblit pas la méthode : cela permet de la compléter au bon endroit.

## 29. Six formules utiles au poste de contrôle

| Formulaire | Expression | Usage |
|---|---|---|
| Écart de couleur | ΔE* = √(ΔL*² + Δa*² + Δb*²) | Comparaison de lots |
| Pente de Nernst | 2,303·RT/F = 59,16 mV/pH à 25 °C | Diagnostic d'électrode |
| Loi d'Ostwald | τ = K·γ̇^n | Produits rhéofluidifiants |
| Viscosité apparente | η = τ / γ̇ | À un taux donné |
| Force centrifuge relative | RCF = 1,118 × 10⁻⁵ × r × N² | Centrifugation |
| Arrhenius | k₂/k₁ = exp(−Ea/R · (1/T₂ − 1/T₁)) | Accélération thermique |

Un exercice utile consiste à calculer, pour un produit de K = 12 Pa·s^n et n = 0,40, la viscosité apparente à 1 s⁻¹, à 10 s⁻¹ et à 100 s⁻¹.

À 1 s⁻¹ : η = 12 Pa·s. À 10 s⁻¹ : η = 12 × 10^(−0,60) = 12 / 3,98 = 3,01 Pa·s. À 100 s⁻¹ : η = 12 × 100^(−0,60) = 12 / 15,85 = 0,76 Pa·s.

La viscosité varie donc d'un facteur 16 sur trois décades de cisaillement. C'est pourquoi une discussion sur « la » viscosité d'un produit non newtonien n'a pas de sens sans préciser le taux.

## 30. Résumé en dix points

1. Une mesure sans conditions n'est pas une mesure.
2. La couleur se décrit en trois dimensions et se compare par ΔE*.
3. La pente de Nernst est de 59,16 mV/pH à 25 °C.
4. Le pH d'une émulsion ne décrit que la phase aqueuse.
5. La conductivité révèle le sens de l'émulsion.
6. La viscosité d'un produit non newtonien dépend du taux de cisaillement.
7. La centrifugation est un dépistage, pas une preuve.
8. Arrhenius s'applique aux réactions chimiques, pas aux phénomènes physiques.
9. Les critères d'acceptation se posent avant l'essai.
10. Une tendance conforme annonce parfois une non-conformité future.

## 31. Le référentiel interne : l'outil qui rend les mesures comparables

### 31.1 Pourquoi constituer un référentiel

Un référentiel est un échantillon conservé, dont les caractéristiques ont été mesurées et acceptées, et qui sert de point de comparaison pour tous les lots suivants. Sans référentiel, chaque comparaison se fait par rapport au lot précédent, et les dérives lentes deviennent invisibles : un produit peut évoluer de 2 % par lot pendant vingt lots sans qu'aucune comparaison consécutive ne le signale.

### 31.2 Comment le constituer

On prélève une quantité suffisante du premier lot conforme, conditionnée dans des unités identiques, conservée à une température définie et à l'abri de la lumière. On documente ses valeurs de référence : couleur, pH, viscosité, odeur, aspect. On fixe une périodicité de remplacement, par exemple deux ans, en vérifiant au préalable que le référentiel lui-même n'a pas évolué.

| Élément | Contenu | Fréquence de vérification |
|---|---|---|
| Quantité | Plusieurs unités | Selon consommation |
| Conditionnement | Identique au produit | — |
| Conservation | 20 °C, à l'abri de la lumière | Continue |
| Valeurs de référence | Toutes les grandeurs suivies | À la constitution |
| Vérification du référentiel | Remesure | Annuelle |
| Remplacement | Après deux ans ou dérive | Périodique |

### 31.3 Le piège du référentiel vieilli

Un référentiel qui vieillit devient un mauvais point de comparaison : il peut conduire à accepter des lots dérivés, parce qu'ils ressemblent à un référentiel lui-même dérivé. C'est pourquoi le référentiel doit être vérifié, et remplacé avant d'être altéré.

### 31.4 Le lien avec la formation du personnel

Un référentiel ne remplace pas l'entraînement, il le complète. Un opérateur qui n'a jamais vu un défaut ne le reconnaîtra pas, même avec un référentiel à côté de lui. La formation à la reconnaissance des défauts, sur des échantillons réels présentant séparation, grain, jaunissement ou odeur anormale, est un investissement à faible coût et à effet durable.

## 32. Trois questions à poser avant de déclarer un lot conforme

Première question : les conditions de mesure sont-elles celles de la spécification ? Un pH à 20 °C comparé à une spécification établie à 25 °C n'est pas comparable.

Deuxième question : la méthode est-elle dans son domaine de validité ? Une diffraction laser sur une émulsion non diluable, une électrode de verre dans un produit à 5 % d'eau, une centrifugation sur un produit très visqueux : trois situations où la méthode donne un chiffre et pas une information.

Troisième question : le résultat est-il cohérent avec l'ensemble des autres mesures ? Un pH stable avec une viscosité qui chute, une couleur stable avec une odeur qui change : les incohérences sont souvent plus informatives que les valeurs elles-mêmes.

Un lot déclaré conforme sur la base d'une seule mesure est un lot déclaré conforme par habitude. La conformité se juge sur un faisceau, et ce faisceau commence par la cohérence interne des résultats.
