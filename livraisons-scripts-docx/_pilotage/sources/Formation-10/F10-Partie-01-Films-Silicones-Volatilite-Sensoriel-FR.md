# Formation 10 / 31 — Formulation de soin de la peau avec silicones et émollients volatils

## 1. Rappel et annonce du plan

Rappel : cette partie est la première de la formation 10. Elle suppose une connaissance générale des phases huileuses, des émulsions et des tensioactifs, vue dans les formations 01, 02 et 08, ainsi que la notion de solvant volatil et de point d'ébullition. Aucune séance précédente n'est nécessaire pour la suivre.

La formation 10 porte sur un choix précis : utiliser les silicones pour obtenir un toucher, une glisse et un film sur la peau, sans sacrifier la stabilité ni la traçabilité. Cette première partie établit le vocabulaire, les grandeurs physiques et les méthodes d'évaluation qui serviront aux sept parties suivantes.

Plan de l'heure :

1. Familles de silicones utilisées en soin et vocabulaire (sections 2 et 3).
2. Structure moléculaire, viscosité et propriétés de surface (section 4).
3. Volatilité : pression de vapeur, évaporation et données disponibles pour le D5 (section 5).
4. Film, sensation et perception : ce qu'un silicone fait sur la peau (section 6).
5. Lire une fiche technique de silicone : spécifications utiles (section 7).
6. Calcul posé, cas résolu, pièges, auto-évaluation, glossaire et bibliographie (sections 8 à 15).

---

## 2. Vocabulaire et familles de silicones

Un **silicone** (au sens courant en formulation cosmétique) est un polymère ou un oligomère dont le squelette alterne des atomes de silicium et d'oxygène, appelé squelette siloxane (Si–O–Si). Les groupements latéraux sont le plus souvent des méthyles (–CH₃), parfois remplacés par des phényles ou par des chaînes organiques. Les noms INCI sont porteurs d'information : « Dimethicone » désigne un polydiméthylsiloxane linéaire (PDMS), « Cyclopentasiloxane » désigne le cycle à cinq unités, et « Phenyl Trimethicone » désigne une structure à groupes phényles.

Trois familles suffisent pour cette formation. Le tableau 1 les compare.

**Tableau 1. Familles de silicones utilisées en soin de la peau**

| Famille | Exemple INCI | Structure simplifiée | Volatilité à 25 °C | Fonction principale en soin |
|---|---|---|---|---|
| Diméthicones linéaires | Dimethicone | Chaîne linéaire de motifs (CH₃)₂SiO | Non volatile | Glisse, film, sensation de douceur, barrière à l'eau |
| Cyclométhicones | Cyclopentasiloxane (D5) | Cycle à cinq motifs (CH₃)₂SiO | Volatile (évaporation en quelques heures sur la peau) | Véhicule, glisse initiale, séchage sans résidu gras |
| Silicones fonctionnels ou modifiés | Phenyl Trimethicone, alkyl diméthicones, silicones polyéther | Diméthicone avec groupes latéraux substitués | Généralement non volatile | Brillance, compatibilité, émulsifiants, texture |

Le terme « volatil » doit toujours être précisé : il renvoie à la pression de vapeur à une température donnée, et à la vitesse d'évaporation dans des conditions d'essai définies. Un silicone « volatil » n'est pas un silicone qui disparaît instantanément. Un silicone « non volatil » ne reste pas indéfiniment sur la peau : il se répartit, se transfère au textile ou s'élimine au lavage selon sa formulation.

Pour la suite de la formation, on retiendra la règle suivante : **le volatil apporte le départ et le séchage ; le non volatil apporte l'effet résiduel**. Un bon choix de silicone commence par la question « quel effet doit rester après 30 minutes ? ».

---

## 3. Vocabulaire du toucher et de la performance

Les professionnels utilisent un vocabulaire sensoriel précis. Le tableau 2 définit les termes utilisés dans les sections 6 et 7. Les définitions sont des définitions opérationnelles de ce cours ; elles ne remplacent pas un protocole d'analyse sensorielle.

**Tableau 2. Descripteurs sensoriels utilisés dans cette formation**

| Descripteur | Définition opérationnelle | Ce qui le produit en formulation | Limite de l'interprétation |
|---|---|---|---|
| Glisse (slip) | Facilité avec laquelle le doigt glisse sur la surface pendant l'étalement | Film silicone non volatil, viscosité modérée | Peut être confondue avec le fluide initial |
| Étalement (spreadability) | Surface couverte par une quantité donnée de produit sous une charge définie | Faible tension de surface, faible viscosité | Dépend de la température et de la charge appliquée |
| Collant (tack) | Résistance perçue à la séparation des doigts après application | Résidu de polymère, humidité, tensioactifs | Un résidu sec peut être perçu comme collant |
| Résidu | Sensation de film persistant après séchage | Silicone non volatil à dose élevée | Dépend de la dose, de la zone et de la formule |
| Sec au toucher (dry-touch) | Sensation de surface sèche après quelques minutes | Silicone volatil, poudres, polymères | Peut se faire au détriment de l'hydratation perçue |
| Brillance | Intensité de la réflexion lumineuse sur le film | Indice de réfraction, film lisse | Influencée par la lumière et la surface de référence |

---

## 4. Structure, viscosité et propriétés de surface

### 4.1 Pourquoi les silicones s'étalent

La liaison Si–O est longue et flexible par rapport à une liaison C–C. Les groupes méthyles sont peu polarisables et les forces intermoléculaires entre chaînes sont faibles. Ces deux caractéristiques expliquent la très faible tension de surface des diméthicones : une valeur de l'ordre de 21 mN/m est donnée pour le polydiméthylsiloxane dans une revue de référence sur les propriétés des cosmétiques (voir bibliographie, ref. 8). Une tension de surface plus basse que celle de l'eau (environ 72 mN/m à 25 °C) et que celle de la plupart des huiles végétales explique l'étalement rapide d'un silicone sur une surface peu énergétique comme la peau.

Ce point est important pour la formulation. Un produit qui s'étale bien ne mouille pas forcément mieux la peau au sens de l'hydratation : l'étalement est un phénomène de surface, la pénétration et l'hydratation sont d'autres phénomènes. Confondre les deux conduit à des allégations non démontrées.

### 4.2 Viscosité : la grandeur de référence

Pour les silicones fluides, la viscosité est exprimée en centistokes (cSt) à 25 °C. Un stokes (St) vaut 10⁻⁴ m²/s, soit 1 cSt = 1 mm²/s. La viscosité dynamique, exprimée en mPa·s, se calcule à partir de la viscosité cinématique et de la masse volumique :

**η (mPa·s) = ν (mm²/s) × ρ (g/cm³)**

Cette relation sera utilisée dans la section 8. Elle permet de passer des fiches fournisseurs, souvent en cSt, aux données de rhéologie des formulations, souvent en mPa·s.

Le tableau 3 présente des valeurs de masse volumique et d'indice de réfraction pour une gamme de diméthicones, à 25 °C, telles que rapportées dans une monographie de référence sur ce composé.

**Tableau 3. Diméthicones : viscosité, masse volumique et indice de réfraction à 25 °C**

| Viscosité (mm²/s = cSt) | Masse volumique (g/cm³) | Indice de réfraction | Usage typique indicatif |
|---|---|---|---|
| 1,5 | 0,853 | 1,388 | Solvant léger, sensoriel très fluide |
| 10 | 0,935 | 1,399 | Sérums, primers, glisse légère |
| 100 | 0,965 | 1,403 | Émulsions, lotions, soins de jour |
| 1 000 | 0,970 | 1,403 | Crèmes riches, film plus substantiel |
| 10 000 | 0,975 | 1,403 | Films protecteurs, cheveux, usages spécialisés |
| 100 000 | 0,977 | 1,403 | Gommes et fluides très visqueux |
| 1 000 000 | 0,978 | 1,403 | Gommes à haute masse moléculaire |

*Source : tableau reproduit à partir de la monographie « Dimethicone » de The Cosmetic Chemist (voir bibliographie, ref. 8). Les usages sont indicatifs et proviennent de fiches fournisseurs ; ils sont à confirmer par les fiches techniques de chaque matière.*

On voit dans ce tableau que la masse volumique varie peu avec la viscosité (de 0,935 à 0,978 g/cm³ entre 10 et 1 000 000 cSt), alors que la viscosité varie de cinq ordres de grandeur. L'indice de réfraction reste, lui, voisin de 1,40 pour les diméthicones de viscosité supérieure à 100 cSt. La viscosité est donc le paramètre qui pilote la sensation et le comportement de la formule, tandis que l'indice de réfraction est peu sensible à la gamme et sert plutôt à reconnaître la famille.

Une précision de vocabulaire : les fournisseurs parlent parfois de « grade » pour désigner une viscosité nominale. Un grade « 350 cSt » n'a pas une viscosité exacte de 350 cSt ; il respecte une fourchette de spécification. La fiche technique donne cette fourchette, et c'est elle qui doit figurer dans le cahier des charges.

### 4.3 Hydrophobie, inertie et stabilité

Les diméthicones sont hydrophobes et très peu solubles dans l'eau. Les cyclométhicones le sont également : pour le D5, la solubilité dans l'eau est de l'ordre de 17 µg/L à 23 °C (voir section 5 et bibliographie, ref. 3). Les silicones sont chimiquement peu réactifs dans la plupart des conditions de formulation. Leur stabilité dépend cependant de la nature des catalyseurs résiduels, de la présence d'acides ou de bases forts, et des températures de procédé. Ces points sont repris dans la partie 7, consacrée à la stabilité.

---

## 4 bis. Nomenclature et identification des matières

La nomenclature INCI donne le nom de la matière dans les listes d'ingrédients. Elle ne donne ni la viscosité, ni la teneur en cycles, ni le grade. Deux matières qui portent le même nom INCI peuvent donc différer fortement par leur comportement. C'est une source fréquente d'erreurs lors des changements de fournisseur.

Le numéro CAS identifie la substance chimique. Le D5 est identifié par le CAS 541-02-6 dans les documents cités dans cette partie. Pour les diméthicones, le CAS désigne une famille de polymères de masse moléculaire variable, et ne suffit pas à identifier le grade.

Le cahier des charges doit donc contenir au minimum : le nom INCI, le CAS, la viscosité nominale et sa fourchette, la masse volumique, la teneur en cycles (si la matière peut en contenir), et la référence du fournisseur. Ce cahier sert de base à la réception et à la traçabilité, sujet de la partie 7.

## 4 ter. Méthodes de caractérisation des silicones

Un service de formulation caractérise une matière silicone avant de l'utiliser, puis vérifie le lot reçu. Les méthodes suivantes sont courantes ; leur choix dépend de l'équipement disponible et du niveau de contrôle attendu. Les normes de référence doivent être consultées dans leur version en vigueur, [À DOCUMENTER : numéros ISO ou ASTM retenus par le laboratoire].

**Viscosité.** La viscosité cinématique des fluides silicones se mesure avec un viscosimètre capillaire ou rotatif, à 25 °C, avec une température régulée. La valeur est comparée à la fourchette de la fiche technique. Un écart systématique de quelques pourcents peut signaler un changement de lot, une contamination ou un défaut de thermostatisation. Il faut donc relever la température réelle à chaque mesure, car la viscosité d'un fluide silicone varie avec la température comme celle de tout liquide.

**Masse volumique.** Le pycnomètre ou le densimètre à tube oscillant donne la masse volumique à 20 ou 25 °C. Cette valeur sert à convertir la viscosité cinématique en viscosité dynamique (section 4.2), et à convertir une masse en volume pour le dosage au volume.

**Indice de réfraction.** Le réfractomètre donne une mesure rapide et peu coûteuse. Pour les diméthicones de gamme courante, les valeurs voisines de 1,40 (tableau 3) servent de contrôle d'identité. Un indice nettement différent, ou un indice mal reproductible, oriente vers un autre grade ou une autre famille (phényl triméthicone, par exemple, a un indice plus élevé, selon sa fiche technique).

**Tension de surface.** La tension de surface se mesure par la méthode de l'anneau ou de la plaque, à température contrôlée. Pour les diméthicones, la valeur voisine de 21 mN/m (section 4.1) permet de vérifier qu'un produit classé « silicone » n'est pas un fluide hydrocarboné de tension plus élevée.

**Teneur en cycles.** La teneur en D4, D5 et D6 est déterminée par chromatographie en phase gazeuse, avec étalon interne. Le résultat est exprimé en pourcentage massique. C'est une analyse de contrôle de lot et de dossier réglementaire ; elle n'est pas une mesure de performance. Le laboratoire doit disposer d'une méthode validée pour la matière concernée.

**Évaporation.** La méthode gravimétrique décrite dans la section 6 bis permet de mesurer la perte de masse d'un film dans des conditions définies. Elle donne une information de comportement, non une mesure de conformité.

**Tableau de sélection des méthodes.** Pour une réception de routine, la viscosité, la masse volumique et l'indice de réfraction suffisent en général. Pour un nouveau fournisseur, la teneur en cycles et la tension de surface sont ajoutées. Pour un dossier de sécurité ou d'allégation, l'évaporation et l'évaluation sensorielle sont ajoutées, avec les protocoles appropriés.

## 5. Volatilité : pression de vapeur, évaporation et données du D5

### 5.1 Grandeurs à distinguer

Trois grandeurs décrivent la volatilité d'un composé. Elles ne doivent pas être confondues.

1. **La pression de vapeur** (Pa ou mmHg) à une température donnée. C'est une propriété du corps pur. Elle permet de comparer deux composés dans les mêmes conditions.
2. **Le point d'ébullition** à pression atmosphérique. Il donne une idée de la volatilité à haute température, mais ne décrit pas l'évaporation à 25 °C sur une peau.
3. **La vitesse d'évaporation** d'un film ou d'un mélange, mesurée en masse par unité de surface et de temps (mg/cm²/min) dans des conditions définies (température, surface, ventilation). Elle dépend de la formule : un silicone volatil dans une émulsion s'évapore plus lentement que le corps pur.

Pour un cycle à cinq motifs comme le D5, les données de pression de vapeur sont proches mais pas identiques selon les sources. Le tableau 4 le montre.

**Tableau 4. Données du décaméthylcyclopentasiloxane (D5) à 25 °C**

| Grandeur | Valeur | Source | Remarque |
|---|---|---|---|
| Pression de vapeur | 33,2 Pa | Évaluation SCCS, reprise par l'ECHA (vPvB) | Valeur « handbook » utilisée dans plusieurs dossiers réglementaires |
| Pression de vapeur | 22,7 Pa | Revue environnementale de Mackay et al. (2015) | Valeur recommandée après revue critique des données |
| Pression de vapeur | 20,4 Pa | Fiche de données publique agrégée | Valeur à recouper avec la source primaire |
| Point d'ébullition | 210 °C | SCCS, Mackay et al. | Concordant entre sources |
| Viscosité cinématique | 3,87 cSt | SCCS | Valeur de référence de l'évaluation |
| Masse volumique | 0,954 g/cm³ (25 °C) ou 959 kg/m³ | SCCS ; Mackay et al. | Les deux valeurs diffèrent par la température de référence ou l'arrondi |
| Solubilité dans l'eau | 17 µg/L à 23 °C | Mackay et al. ; ECHA | Très faible |
| log K_OW | 8,0 à 8,1 | Mackay et al. ; SCCS | Très lipophile |
| Demi-vie dans l'air | 6,9 jours | Mackay et al. | Donnée environnementale, hors usage cosmétique |

Le message pédagogique est le suivant : pour un calcul de formulation, on utilise la pression de vapeur comme ordre de grandeur, et on mesure la vitesse d'évaporation dans la formule réelle. Les écarts entre 20 et 33 Pa peuvent avoir un effet sur le temps de séchage prévu, donc il faut annoncer la source et la condition quand on compare deux produits.

### 5.2 Évaporation sur la peau et dans une émulsion

Un article d'évaluation de l'exposition indique que le D5 pur, déposé sur une surface d'aluminium, s'évapore à un taux moyen de 0,029 mg/cm²/min à 23 °C et de 0,060 mg/cm²/min à 32 °C. Dans des crèmes, l'effet de la formule réduit cette vitesse ; pour la crème de visage testée, la vitesse est divisée par deux à 32 °C (voir bibliographie, ref. 4). Le même article souligne que ces mesures sont faites dans des conditions de laboratoire, et qu'elles ne reproduisent pas exactement la peau.

La SCCS rapporte par ailleurs que le D5 s'évapore de la peau ou des cheveux en 4 à 12 heures après application, selon les conditions (voir bibliographie, ref. 1). Ce délai large montre qu'un silicone volatil ne « disparaît » pas en quelques minutes dans toutes les situations : la formule, la quantité et la température font varier le résultat.

### 5.3 Calcul posé : part volatile d'une phase silicone

**Exemple pédagogique.** Une phase silicone de 30 g est composée de 18 g de D5 (60 %), 9 g de diméthicone 100 cSt (30 %) et 3 g d'un actif lipophile (10 %). On suppose que le D5 s'évapore entièrement et que les autres composants restent sur la peau.

1. Masse de D5 volatil : 18 g.
2. Résidu non volatil : 9 g + 3 g = 12 g.
3. Part du résidu dans la phase initiale : 12 / 30 = 0,40, soit 40 %.
4. Composition du résidu : diméthicone 9 / 12 = 75 %, actif 3 / 12 = 25 %.
5. Facteur de concentration de l'actif : de 10 % à 25 %, soit × 2,5.

**Résultat.** Un actif présent à 10 % dans la phase silicone initiale se retrouve à 25 % dans le film résiduel si le D5 s'évapore en totalité. Ce facteur de 2,5 n'est pas un effet d'activité : c'est un effet de concentration par évaporation. Il peut expliquer une sensation plus riche après séchage, et il doit être évalué pour la sécurité et la tolérance si l'actif est actif à dose élevée. Dans une formule réelle, le D5 est partiellement emprisonné dans l'émulsion et ne s'évapore pas en totalité ; le facteur réel est donc inférieur, à mesurer.

---

## 5 bis. Stabilité chimique et thermique : repères qualitatifs

Les diméthicones et les cyclométhicones sont généralement stables aux températures de procédé des émulsions de soin, qui restent en dessous de 85 °C dans la plupart des cas courants. Cette phrase est un repère qualitatif, pas une garantie : la stabilité dépend du grade, de la présence de catalyseurs résiduels, du pH et des autres matières de la formule. La vérification doit être faite par essai de stabilité (partie 7).

Trois risques sont à surveiller. Le premier est la présence de traces d'acides ou de bases fortes qui peuvent favoriser la scission de la liaison Si–O dans certaines conditions. Le deuxième est l'oxydation des matières organiques associées (actifs, huiles végétales) qui peut générer des odeurs, même si le squelette silicone est peu réactif. Le troisième est la séparation de phase lorsque l'émulsifiant n'est pas adapté au grade de silicone choisi ; ce point est traité dans la partie 4.

Ces trois risques ne sont pas quantifiés dans cette partie. Les seuils de température et de pH doivent provenir de la fiche technique de la matière et des essais de la formule.

## 5 ter. Facteurs qui modifient le séchage d'un silicone volatil

Le séchage d'un silicone volatil dépend de cinq facteurs. Les connaître évite d'attribuer à la matière ce qui vient des conditions d'essai ou d'usage.

**1. La température.** La pression de vapeur augmente avec la température. Dans les données de la section 5.2, le taux d'évaporation du D5 pur passe de 0,029 à 0,060 mg/cm²/min entre 23 et 32 °C, soit un facteur voisin de 2,1 pour une élévation de 9 °C. Ce facteur ne doit pas être extrapolé à d'autres températures sans mesure : il décrit un seul couple de conditions et une seule surface.

**2. La quantité déposée.** Un film épais contient plus de volatil et met plus de temps à sécher qu'un film fin, car le volatil situé au cœur du film doit diffuser jusqu'à la surface avant de s'évaporer. Une dose double ne double pas forcément le temps de séchage, mais elle l'allonge en général.

**3. La ventilation.** Un flux d'air accélère l'évaporation en renouvelant la couche d'air saturée au-dessus du film. Un essai en hotte ventilée et un essai en chambre fermée ne donnent pas les mêmes courbes.

**4. Le support.** Une plaque inerte, un textile et une peau n'absorbent et ne retiennent pas le silicone de la même façon. Sur un textile, une partie du fluide est absorbée par les fibres, ce qui modifie la masse résiduelle mesurée.

**5. La formule.** Un silicone volatil dans une émulsion s'évapore plus lentement que le corps pur (section 5.2). Les tensioactifs, la phase aqueuse et les polymères forment une matrice qui ralentit la sortie du volatil. Ce ralentissement est la raison principale pour laquelle un essai sur matière pure ne peut pas remplacer un essai sur formule.

**Calcul posé 6 : sensibilité à la température.** Pour le D5 pur, on note v(23 °C) = 0,029 mg/cm²/min et v(32 °C) = 0,060 mg/cm²/min. Le rapport est 0,060 / 0,029 = 2,07. Pour un film de 0,30 mg/cm² de D5 (calcul 3), le temps d'évaporation complète est 0,30 / 0,029 = 10,3 min à 23 °C, et 0,30 / 0,060 = 5,0 min à 32 °C. Une élévation de 9 °C divise donc le temps par deux environ. Dans une formule dont l'évaporation est ralentie d'un facteur 2 (section 5.2), les temps sont multipliés par deux dans les deux cas.

**Conséquence pour l'essai.** Un essai de séchage doit enregistrer la température réelle, sous peine de comparer des résultats obtenus dans des conditions différentes. La même formule peut paraître « sèche » en été dans une pièce chauffée et « grasse » en hiver dans un local froid. C'est une information utile pour le marketing comme pour le laboratoire : elle conduit à définir les conditions d'usage prévues et à les tester.

**Limite.** Les valeurs de cette section sont des exemples de calcul. La sensibilité réelle d'une formule doit être mesurée, et elle ne doit pas être étendue à des matières différentes sans données.

## 6. Film, sensation et perception sur la peau

### 6.1 Ce que fait un film silicone

Une fois étalé, un diméthicone non volatil forme un film fin, flexible et hydrophobe. Ce film modifie la surface : il réduit le frottement perçu, lisse les irrégularités visibles à faible échelle, et limite la perte d'eau par la surface cutanée dans certaines conditions. Ce dernier point est souvent cité dans les documents commerciaux et dans les évaluations de sécurité ; il doit être démontré par des mesures de perte insensible en eau (TEWL) dans un protocole défini, et il dépend fortement de l'épaisseur et de la dose appliquée.

Les évaluations de sécurité du groupe des diméthicones et méthicones, rédigées par le Cosmetic Ingredient Review (CIR), concluent à une sécurité d'usage dans les conditions d'emploi décrites (voir bibliographie, ref. 9). Ces conclusions concernent la sécurité, non l'efficacité. La partie 6 de cette formation traite de l'évaluation de la glisse, de la brillance et du résidu.

### 6.2 Ce que fait un silicone volatil

Le D5 se comporte comme un véhicule. Pendant quelques minutes, il réduit la viscosité apparente, améliore l'étalement de la formule et aide à déposer les autres ingrédients uniformément. Puis il s'évapore et laisse un résidu dont la quantité dépend de la formule. C'est pourquoi les cyclométhicones sont employés dans les produits de finition, les sérums à séchage rapide, les fonds de teint et certains produits capillaires.

Le revers est connu : le D5 seul ne construit pas un film. Une formule qui repose uniquement sur un silicone volatil peut paraître sèche après séchage, voire décevante si l'objectif est un confort prolongé. Le choix de l'association volatil / non volatil fixe donc le profil de la formule.

### 6.3 Pourquoi le toucher n'est pas une mesure physique

Le toucher est une perception. Un même film peut être décrit comme « soyeux » par un panel et comme « gras » par un autre, selon la dose, la température de la peau, la zone du corps et les attentes. La mesure physique (viscosité, tension de surface, friction instrumentale) est utile pour comparer des lots ou des matières, mais elle ne remplace pas une évaluation sensorielle.

Les méthodes d'analyse sensorielle descriptive sont décrites dans les normes de la série ISO 13299 (voir bibliographie, ref. 10) ; la définition précise du protocole (nombre de juges, entraînement, échelles) relève de chaque laboratoire et doit être documentée. Les parties 6 et 7 reprennent ces points pour l'évaluation et la stabilité.

### 6.4 Doses et ordres de grandeur

Les dosages de silicones en soin varient selon la fonction et la famille. Les fournisseurs proposent des plages indicatives, souvent de l'ordre de quelques pourcents pour une diméthicone en émulsion, et davantage pour des formules de finition ou des produits capillaires. Ces plages ne sont pas des règles réglementaires ; elles doivent être confirmées par les fiches techniques, par les essais de stabilité et par le dossier de sécurité. Dans cette formation, toute dose donnée dans un exemple est une **dose de travail pédagogique**, sauf mention contraire.

---

## 6 bis. Mesurer le séchage : protocole pédagogique

Une allégation de séchage rapide (« sèche en deux minutes ») n'a de sens que si elle s'appuie sur une mesure reproductible. Le protocole ci-dessous est un **protocole d'apprentissage** : il montre les variables à fixer et les sorties à enregistrer. Il ne remplace pas une méthode validée par le laboratoire, ni une étude sur peau humaine conduite selon les règles éthiques applicables.

**Variables à fixer et à déclarer.**

| Variable | Valeur recommandée pour un essai de formation | Pourquoi elle compte |
|---|---|---|
| Température ambiante | 20 à 23 °C, relevée à chaque essai | L'évaporation augmente avec la température (voir section 5.2) |
| Hygrométrie | Relevée ; à consigner | Un air plus sec accélère le séchage de l'eau, pas forcément du silicone |
| Support | Plaque inerte (par exemple aluminium ou verre traité) ou support textile standardisé | Un support différent modifie le résultat ; la peau n'est pas une plaque |
| Quantité déposée | Masse connue, par exemple 2 mg/cm² sur une surface définie | La vitesse absolue dépend de la quantité |
| Ventilation | Absente ou contrôlée et notée | Un flux d'air accélère l'évaporation |
| Mesure | Masse résiduelle par pesée à intervalles définis, ou observation du film par un observateur formé | La pesée donne une valeur objective ; l'observation donne le ressenti de séchage |

**Procédure.**

1. Préparer au moins trois répétitions par formule, sur des supports identiques.
2. Déposer la masse prévue avec une micropipette ou une seringue pesée, et enregistrer l'heure.
3. Peser ou observer à 1, 2, 5, 10, 15, 30 et 60 minutes, puis à 2 et 4 heures si la formule est destinée à un produit de jour.
4. Calculer la masse perdue par cm² et la fraction volatile restante, puis tracer la courbe de masse en fonction du temps.
5. Comparer les courbes à l'aide d'un même critère : temps pour atteindre 90 % de la perte finale, par exemple.
6. Consigner les écarts, les anomalies et les conditions de l'air.

**Sortie attendue.** Un tableau de temps et de masses restantes pour chaque formule, une courbe, le temps à 90 % de la perte finale, et une phrase de conclusion limitée aux conditions de l'essai. Une conclusion du type « la formule A sèche plus vite que la formule B dans les conditions X, avec trois répétitions » est acceptable. Une conclusion du type « la formule A sèche en deux minutes sur la peau » ne l'est pas.

**Lecture de la courbe.** Une courbe qui décroît rapidement puis se stabilise indique qu'une part volatile a été libérée ; le plateau correspond à la fraction non volatile et à l'eau résiduelle, si la formule est une émulsion. Une courbe qui ne se stabilise pas peut indiquer une évaporation incomplète, une erreur de pesée ou une absorption dans le support. Ce dernier cas doit être signalé.

## 6 ter. Lecture critique d'une allégation

Les textes commerciaux utilisent des expressions qui semblent techniques et qui ne sont pas toujours démontrées. Le tableau suivant donne, pour cinq expressions courantes, la preuve attendue avant d'utiliser l'expression dans un dossier interne.

**Tableau 6. Expressions courantes et preuves attendues (indicatif)**

| Expression | Ce qu'elle suggère | Preuve à exiger avant usage interne | Limite |
|---|---|---|---|
| « Sèche en deux minutes » | Séchage rapide sur la peau | Mesure de séchage à conditions définies (section 6 bis), répétitions, conditions d'air | Ne vaut pas pour une autre dose ou une autre zone |
| « Sans résidu » | Aucun film après séchage | Pesée résiduelle ou évaluation sensorielle avec protocole, test de toucher | Un résidu invisible peut rester perceptible |
| « Respirant » | Pas d'effet occlusif marqué | Mesure de la perte insensible en eau dans un protocole défini, ou évaluation documentée | Dépend de l'épaisseur et de la dose |
| « Non comédogène » | Pas d'obstruction des pores | Protocole clinique ou référence publiée sur la formule, pas seulement sur la matière | La matière seule ne prouve pas la formule |
| « Hydratant par film » | Amélioration de l'hydratation perçue ou mesurée | Mesure de l'hydratation (corné) et de la TEWL dans un protocole | Un film peut protéger sans hydrater |

Ce tableau ne fixe pas de règle réglementaire. Il indique la prudence attendue dans un document de formulation. La partie 8 reprend l'évaluation des allégations et le cadre de sécurité.

## 6 quater. Trois scénarios d'usage et le choix du silicone

Le choix d'un silicone commence par le scénario d'usage. Trois scénarios reviennent dans les projets de soin. Le tableau 7 les résume ; chaque ligne est un exemple de raisonnement, non une formule validée.

**Tableau 7. Scénarios d'usage et critères de choix (exemples pédagogiques)**

| Scénario | Effet recherché | Silicone candidat | Critère de décision | Point de vigilance |
|---|---|---|---|---|
| Sérum de finition à séchage rapide | Glisse à l'application, toucher sec ensuite | D5 en véhicule, diméthicone 10 cSt en fraction minoritaire | Résidu après 30 min accepté par le panel | Effet de concentration des actifs lipophiles (section 5.3) |
| Lotion de jour légère | Étalement facile, film doux | Diméthicone 10 à 100 cSt | Temps d'étalement et note de film en panel | Compatibilité avec l'émulsifiant (partie 4) |
| Crème nourrissante de nuit | Film protecteur, glisse persistante | Diméthicone 350 à 1 000 cSt, éventuellement alkyl diméthicone | Mesure de la perte d'eau et évaluation du confort | Ne pas confondre film et hydratation (section 6.1) |

Ces trois scénarios montrent que le même silicone peut être bon dans un cas et mauvais dans un autre. Un diméthicone 100 cSt peut convenir à une crème de nuit et être trop riche pour une lotion légère. Un D5 peut améliorer le départ d'un sérum et devenir un problème de concentration des actifs dans une formule à actif lipophile élevé. La démarche consiste donc à partir de l'effet recherché, puis à choisir la matière, puis à vérifier la dose et la compatibilité.

Une méthode simple consiste à remplir, pour chaque scénario, quatre cases : l'effet attendu à 2 minutes, à 30 minutes et à 4 heures ; le critère mesurable ; la dose de travail ; la matière de repli si le critère n'est pas atteint. Cette fiche de décision est reprise dans la partie 8 pour le cas industriel.

## 7. Lire une fiche technique de silicone

Une fiche technique de silicone (TDS, *technical data sheet*) contient en général les informations suivantes : nom INCI, nom chimique, numéro CAS, aspect, couleur, odeur, viscosité (fourchette), masse volumique à 25 °C, indice de réfraction, point éclair, teneur en matières volatiles, et parfois la teneur résiduelle en cycles D4, D5, D6 pour les matières destinées à des usages cosmétiques.

Quatre points doivent être vérifiés à la réception :

1. **La viscosité**, dans la fourchette annoncée, à la température de référence (25 °C). Une dérive de viscosité modifie la sensation et la rhéologie de la formule.
2. **La teneur en cycles** (D4, D5, D6). Les cycles de faible masse moléculaire sont suivis pour des raisons réglementaires et environnementales. La réglementation européenne sur les cycles siloxanes évolue ; le statut exact des limites applicables doit être vérifié au moment de la formulation et de la mise sur le marché, [À DOCUMENTER : texte réglementaire en vigueur à la date de mise sur le marché].
3. **La masse volumique**, utilisée pour convertir les masses en volumes et pour le calcul de viscosité dynamique.
4. **La compatibilité** indiquée par le fournisseur (émulsion, anhydre, capillaire), car elle conditionne le choix de l'émulsifiant et du procédé.

Dans la pratique, la fiche technique est un document contractuel partiel. Elle ne remplace pas les essais de réception ni le certificat d'analyse du lot.

---

**Traçabilité à la réception.** Le certificat d'analyse (CoA) du lot est le document qui relie la fiche technique à la matière réellement livrée. Il doit comporter le numéro de lot, la date d'analyse, les méthodes utilisées, les résultats mesurés et leurs limites. La fiche technique décrit la matière type ; le CoA décrit le lot. Les deux ne doivent pas être confondus dans un dossier.

Une procédure de réception minimale comporte : la vérification du nom INCI et du numéro CAS sur l'étiquette et sur le CoA ; la mesure de la viscosité et de la masse volumique sur un échantillon représentatif ; la vérification de la teneur en cycles si la matière peut en contenir ; l'enregistrement de la température de mesure ; la décision de libération ou de refus, signée. Les écarts sont consignés avec leur cause probable.

Cette traçabilité est directement reliée aux parties 6 et 7 : une évaluation sensorielle ou un essai de stabilité n'a de valeur que si la matière testée est identifiée par son lot.

## 7 bis. Sécurité, réglementation et limites de cette partie

Cette partie décrit les silicones du point de vue de la formulation. Elle ne porte pas de jugement de sécurité sur les matières citées. Trois niveaux doivent être distingués.

**Sécurité d'usage.** Les évaluations de sécurité des diméthicones et des méthicones concluent à une sécurité d'usage dans les conditions d'emploi décrites par leurs auteurs (réf. 8). Ces conclusions s'appliquent aux matières dans les grades et les usages évalués. Une nouvelle formule doit être évaluée dans son ensemble, par son dossier de sécurité.

**Environnement et cycles.** Le D5 a fait l'objet d'évaluations environnementales et réglementaires distinctes. L'évaluation canadienne conclut qu'il ne pose pas de risque pour l'environnement aux niveaux considérés (réf. 5). En Europe, l'ECHA a identifié le D5 comme substance vPvB (réf. 5). Ces deux conclusions ne se contredisent pas, mais elles reposent sur des critères différents. Le statut réglementaire des cycles D4, D5 et D6 dans les produits cosmétiques est en évolution : la vérification doit être faite au moment de la mise sur le marché (réf. 10).

**Limites de la formation.** Les données présentées servent à comprendre les mécanismes. Elles ne constituent pas un dossier réglementaire. Toute décision de mise sur le marché exige une évaluation de sécurité formelle, un dossier d'information produit et une vérification du statut réglementaire des matières par un responsable réglementaire qualifié.

## 8. Tableau de données et calcul de viscosité

**Tableau 5. Trois silicones de référence pour une lotion de jour (exemples pédagogiques)**

| Matière | Viscosité (cSt) | Masse volumique (g/cm³) | Viscosité dynamique calculée (mPa·s) | Fonction principale | Résidu après séchage |
|---|---|---|---|---|---|
| Diméthicone 10 cSt | 10 | 0,935 | 9,4 | Glisse légère, primer | Film léger |
| Diméthicone 100 cSt | 100 | 0,965 | 96,5 | Lotion, émulsion riche | Film modéré |
| Cyclopentasiloxane (D5) | 3,87 | 0,954 | 3,7 | Véhicule volatil | Quasi nul si seul |

*Viscosités des diméthicones : tableau 3. Viscosité du D5 : SCCS. Valeurs dynamiques calculées par la formule de la section 4.2.*

**Calcul posé 1 : viscosité dynamique du diméthicone 100 cSt.**

η = ν × ρ = 100 mm²/s × 0,965 g/cm³ = 96,5 mPa·s.

Vérification d'unités : 1 mm²/s = 10⁻⁶ m²/s ; 1 g/cm³ = 1 000 kg/m³ ; le produit donne 96,5 × 10⁻³ Pa·s, soit 96,5 mPa·s. La valeur est cohérente avec la valeur de référence de l'ordre de 100 mPa·s pour un fluide de cette gamme.

**Calcul posé 2 : écart entre deux fournisseurs.** Un fournisseur A annonce un diméthicone « 100 cSt » de masse volumique 0,965 g/cm³ ; un fournisseur B annonce « 100 cSt » avec une masse volumique de 0,975 g/cm³. Pour la même viscosité cinématique, la viscosité dynamique passe de 96,5 à 97,5 mPa·s, soit +1,0 %. L'écart est faible, mais il doit être connu si la formule est soumise à une tolérance de viscosité serrée.

---

**Calcul posé 3 : borne haute de l'évaporation d'un D5 dans un film déposé.** On dépose 2 mg/cm² d'une formule contenant 15 % de D5. Masse de D5 par cm² : 2 × 0,15 = 0,30 mg/cm².

Si l'évaporation suivait le taux mesuré pour le D5 pur sur aluminium à 23 °C (0,029 mg/cm²/min, section 5.2), le temps d'évaporation complète serait de 0,30 / 0,029 ≈ 10,3 minutes.

**Lecture critique.** Ce résultat est une **borne basse** du temps réel, pour deux raisons : la formule ralentit l'évaporation (divisée par deux dans l'exemple de la crème, section 5.2), et la peau n'est pas une plaque d'aluminium. Le calcul montre en revanche que l'ordre de grandeur est la dizaine de minutes, non la seconde, et qu'une allégation « séchage en quelques secondes » est incompatible avec ces données pour une dose de 2 mg/cm². Si la formule ralentit l'évaporation d'un facteur 2, le temps passe à environ 21 minutes.

**Calcul posé 5 : conversion d'une formule en masses.** Un lot de 500 g d'une émulsion de jour est prévu. La phase silicone doit représenter 8 % de la masse totale, avec 60 % de diméthicone 100 cSt et 40 % de D5 dans cette phase. Quelles masses peser ?

1. Masse de phase silicone : 500 × 0,08 = 40 g.
2. Masse de diméthicone 100 cSt : 40 × 0,60 = 24 g.
3. Masse de D5 : 40 × 0,40 = 16 g.
4. Vérification : 24 + 16 = 40 g, soit 8,0 %.

Pour le volume de diméthicone (utile si le dosage se fait à la pipette), on utilise la masse volumique : 24 g / 0,965 g/cm³ = 24,9 cm³ (soit environ 25 mL). Le calcul au volume est une source d'erreur fréquente : une erreur de 3 % sur la masse volumique produit une erreur de même ordre sur le volume. Il est donc préférable de peser les silicones fluides.

## 9. Cas résolu : un sérum de finition à séchage rapide

**Énoncé (exemple pédagogique).** Un chef de projet souhaite un sérum de finition pour le visage : un toucher sec après 2 minutes, une glisse agréable pendant l'application, et un film qui ne soit pas gras après 30 minutes. La phase silicone est fixée à 25 % de la formule. Deux options sont envisagées :

- Option A : 20 % de D5 et 5 % de diméthicone 10 cSt.
- Option B : 10 % de D5 et 15 % de diméthicone 10 cSt.

**Analyse.**

1. *Séchage.* Option A contient plus de volatil (20 % contre 10 %). Elle sèche plus vite, mais le volume volatil libéré est plus important, ce qui peut modifier la sensation de la formule et l'aspect de la surface.
2. *Film résiduel.* Dans l'option A, le résidu silicone est 5 % sur 25 % de phase silicone, soit 20 % de la phase qui reste après séchage complet. Dans l'option B, le résidu est 15 % sur 25 %, soit 60 % de la phase. Le film est donc plus marqué dans l'option B.
3. *Glisse.* Le diméthicone 10 cSt est léger ; il apporte la glisse sans charge visuelle. La glisse de l'option B est plus persistante ; celle de l'option A s'arrête plus tôt.
4. *Risque.* L'option A a un risque de séchage trop rapide pendant l'étalement, qui peut produire des traces. L'option B a un risque de film trop présent pour un sérum de finition.

**Décision.** L'option retenue pour l'essai pilote est une option intermédiaire : 15 % de D5 et 10 % de diméthicone 10 cSt, soit 25 % de phase silicone. Le résidu est alors 10 % sur 25 %, soit 40 % de la phase. Cette décision reste **provisoire** : elle doit être confirmée par une évaluation sensorielle en panel et par une mesure de temps de séchage dans des conditions contrôlées (partie 6).

**Point de contrôle.** Ce cas ne démontre pas un temps de séchage sur peau humaine. Il montre comment la proportion volatil / non volatil change le résidu attendu, et pourquoi la décision doit être fondée sur un essai.

---

## 9 bis. Cas résolu n° 2 : diméthicone 10 cSt ou 100 cSt dans une lotion de jour

**Énoncé (exemple pédagogique).** Une lotion de jour O/E doit être légère, s'étaler sans traînée et laisser un film doux après 30 minutes. La formule est en cours de mise au point. Le laboratoire hésite entre deux diméthicones : 10 cSt (5 % de la formule) ou 100 cSt (5 % de la formule). Les deux matières ont un coût voisin. Le cahier des charges demande une viscosité de phase huileuse adaptée au procédé d'incorporation (section 8).

**Données.**

- Diméthicone 10 cSt : ν = 10 mm²/s, ρ = 0,935 g/cm³ (tableau 3), η = 9,35 mPa·s.
- Diméthicone 100 cSt : ν = 100 mm²/s, ρ = 0,965 g/cm³, η = 96,5 mPa·s.
- Dose : 5 % dans la formule, identique dans les deux essais.

**Analyse.**

1. *Étalement.* Le 10 cSt est dix fois moins visqueux en termes de fluide propre. Son étalement initial est plus facile, ce qui convient à une lotion légère. Le 100 cSt s'étale plus lentement et apporte une glisse plus marquée.
2. *Film.* Le 100 cSt laisse un film plus substantiel. Le film du 10 cSt est plus fin, donc moins protecteur à film égal. Ce point ne prouve pas une efficacité barrière : il indique seulement la différence de matière déposée pour une même quantité appliquée.
3. *Procédé.* Un fluide plus visqueux demande plus d'énergie de cisaillement pour se disperser dans la phase aqueuse. Le 10 cSt s'incorpore plus facilement, ce qui réduit le risque de gouttelettes grossières. Le procédé doit être adapté (partie 4).
4. *Stabilité.* Le choix du grade influence la compatibilité avec l'émulsifiant. Un essai de stabilité sur trois lots est nécessaire pour trancher.

**Décision provisoire.** Retenir le diméthicone 10 cSt pour la lotion légère, et conserver le 100 cSt comme variante si l'évaluation en panel signale une sensation trop fine. Cette décision n'est pas une conclusion sur la performance ; elle oriente les essais suivants.

**Erreur fréquente à éviter.** Dire que « le 100 cSt hydrate mieux parce qu'il est plus épais » est une erreur : l'épaisseur du film n'est pas une mesure d'hydratation.

## 9 ter. Exercice comparatif : trois fiches techniques

Trois fiches fictives sont données ci-dessous. Elles servent à entraîner la lecture, non à décider d'une matière réelle. Les valeurs sont cohérentes avec les ordres de grandeur de cette partie, mais elles ne proviennent d'aucun fournisseur.

**Tableau 8. Fiches fictives à comparer (exercice)**

| Matière | Nom INCI indiqué | Viscosité nominale (cSt) | Fourchette (cSt) | Masse volumique à 25 °C (g/cm³) | Teneur en D5 annoncée |
|---|---|---|---|---|---|
| Fiche A | Dimethicone | 50 | 45 à 55 | 0,96 | non précisée |
| Fiche B | Dimethicone | 50 | 45 à 55 | 0,97 | 0,3 % |
| Fiche C | Cyclopentasiloxane | 4 | 3,5 à 4,5 | 0,95 | 99 % (teneur en D5) |

**Questions.**

1. Calculer la viscosité dynamique maximale possible pour la fiche A, à partir de la borne haute de sa fourchette (55 cSt) et de sa masse volumique (0,96 g/cm³). *Réponse : 55 × 0,96 = 52,8 mPa·s.*
2. Calculer la viscosité dynamique minimale pour la fiche B à partir de la borne basse (45 cSt) et de sa masse volumique (0,97 g/cm³). *Réponse : 45 × 0,97 = 43,65 mPa·s, soit environ 43,7 mPa·s.*
3. Quelle fiche est la plus à risque au regard de la teneur en cycles, et pourquoi ? *Réponse : la fiche A, parce que la teneur n'est pas précisée ; la fiche B la donne ; la fiche C est, par nature, une matière cyclique.*
4. Laquelle des fiches A et B est la plus proche de la fiche C dans l'usage ? *Réponse : aucune au sens strict ; la fiche C est volatile, les fiches A et B sont non volatiles.*
5. Quelle information manque-t-il pour trancher entre A et B ? *Réponse : la teneur en cycles de A, le certificat d'analyse du lot, et la compatibilité avec la formule.*

**Discussion.** Cet exercice montre qu'une fiche technique bien lue se compare par des chiffres et par des absences. Une teneur non précisée n'est pas une teneur nulle. Une fourchette de viscosité chevauche d'autres fourchettes : deux matières « 50 cSt » peuvent donc être aussi éloignées qu'une matière à 45 cSt et une autre à 55 cSt.

## 10. Pièges fréquents

1. **Confondre volatil et évaporé.** Un silicone volatil peut rester plusieurs heures sur la peau selon la dose et la formule (SCCS : 4 à 12 h, voir ref. 1).
2. **Comparer des pressions de vapeur sans indiquer la source.** Pour le D5, les valeurs publiées vont de 20 à 33 Pa à 25 °C ; une comparaison doit citer la source et la condition.
3. **Oublier la conversion cSt → mPa·s.** La viscosité dynamique dépend de la masse volumique ; ignorer ce point fausse les calculs de rhéologie.
4. **Attribuer une fonction hydratante à un film silicone sans mesure.** Un film peut réduire la perte d'eau dans certaines conditions ; l'hydratation réelle doit être démontrée séparément.
5. **Lire la viscosité nominale comme une valeur exacte.** Le grade est une fourchette ; la fiche technique donne les bornes.
6. **Ignorer la teneur en cycles D4, D5, D6.** Le statut réglementaire et environnemental de ces cycles impose une vérification à chaque changement de fournisseur.
7. **Utiliser le toucher comme preuve unique.** Un panel de quelques personnes ne donne pas une conclusion générale ; il faut un protocole, un entraînement et des échelles définies.
8. **Oublier l'effet de concentration par évaporation.** Un actif lipophile peut être présent à une concentration plus élevée dans le film résiduel que dans la formule initiale (section 5.3).

9. **Peser un silicone fluide au volume.** Une pipette calibrée pour l'eau ne délivre pas la même masse de silicone, dont la masse volumique est différente (0,935 à 0,978 g/cm³ dans le tableau 3). Dans un lot de 500 g, une erreur de 3 % sur le volume devient une erreur de 3 % sur la dose.

10. **Comparer deux lots sans contrôler la température.** Une viscosité mesurée à 22 °C et une viscosité mesurée à 25 °C ne sont pas comparables. Le protocole doit fixer et relever la température.

---

## 11. Activité guidée (15 minutes, en binôme)

1. Choisir une fiche technique de silicone (réelle ou fictive) et repérer : viscosité, masse volumique, teneur en cycles, compatibilité.
2. Calculer la viscosité dynamique à partir de la viscosité cinématique et de la masse volumique.
3. Pour une phase silicone de 40 g composée de 24 g de D5, 12 g de diméthicone 100 cSt et 4 g d'actif lipophile, calculer la masse du résidu après évaporation complète du D5, et la concentration de l'actif dans ce résidu.
4. Rédiger une phrase de décision : « Je retiens (ou je rejette) ce silicone parce que… » en citant la source de chaque donnée.
5. Comparer deux essais de séchage fictifs : l'un réalisé à 22 °C sans ventilation, l'autre à 30 °C en hotte ventilée. Lister les variables qui diffèrent, puis dire lequel des deux résultats peut être comparé à une spécification et pourquoi. *(Réponse : aucun des deux n'est comparable sans le même protocole ; la comparaison doit être faite à conditions égales, ou l'écart doit être attribué explicitement à la température et à la ventilation.)*
6. Rédiger, en trois lignes maximum, les conditions à déclarer dans le compte rendu d'un essai de séchage : température, hygrométrie, support, masse déposée, ventilation, méthode de mesure. *(Réponse attendue : ces six éléments sont présents, chacun avec sa valeur.)*

Temps indicatif : 15 minutes en binôme, puis 5 minutes de mise en commun. Les réponses attendues sont données dans chaque question ; l'objectif est la justification, non la reproduction d'un chiffre.

Correction du point 3 : résidu = 12 + 4 = 16 g ; concentration de l'actif = 4 / 16 = 25 %.

---

## 12. Auto-évaluation (12 questions)

1. Quelle est la différence entre la pression de vapeur et la vitesse d'évaporation d'un film ? *(Réponse : la pression de vapeur est une propriété du corps pur à une température donnée ; la vitesse d'évaporation est une mesure sur un film ou une formule, dans des conditions définies.)*
2. Pourquoi les diméthicones s'étalent-ils facilement sur la peau ? *(Réponse : faible tension de surface, de l'ordre de 21 mN/m, et squelette Si–O flexible.)*
3. Donner la formule reliant viscosité dynamique, viscosité cinématique et masse volumique. *(Réponse : η = ν × ρ.)*
4. Calculer η pour un diméthicone de 350 cSt et une masse volumique de 0,97 g/cm³. *(Réponse : 350 × 0,97 = 339,5 mPa·s, soit environ 340 mPa·s.)*
5. Donner deux valeurs de pression de vapeur du D5 à 25 °C et leurs sources. *(Réponse : 33,2 Pa (SCCS/ECHA) ; 22,7 Pa (Mackay et al., 2015).)*
6. Quelle est la durée d'évaporation du D5 sur la peau indiquée par la SCCS ? *(Réponse : 4 à 12 heures, selon les conditions.)*
7. Dans l'exemple de la section 5.3, quelle est la part du résidu dans la phase initiale ? *(Réponse : 40 %.)*
8. Pourquoi un actif lipophile peut-il être plus concentré dans le film après séchage ? *(Réponse : le volatil s'évapore, la masse non volatile restante est plus faible, donc la proportion de l'actif augmente.)*
9. Qu'est-ce qu'un grade de viscosité ? *(Réponse : une fourchette nominale de spécification, non une valeur exacte.)*
10. Pourquoi une évaluation sensorielle nécessite-t-elle un protocole ? *(Réponse : la perception varie selon le juge, la dose, la zone et les attentes ; un protocole défini et entraîné limite les biais.)*
11. Pourquoi faut-il peser un silicone fluide plutôt que le doser au volume ? *(Réponse : la masse volumique varie selon le grade ; une dose volumique donne une masse erronée, avec une erreur de l'ordre de celle sur la masse volumique.)*
12. Quelle est la masse de diméthicone 100 cSt contenue dans 25 mL, sachant que ρ = 0,965 g/cm³ ? *(Réponse : 25 × 0,965 = 24,1 g.)*

---

## 13. Glossaire

- **Cyclométhicone** : silicone cyclique, par exemple le D5 (décaméthylcyclopentasiloxane).
- **Diméthicone** : polydiméthylsiloxane linéaire ; nom INCI courant.
- **Étalement** : surface couverte par un produit sous une charge définie.
- **Indice de réfraction** : rapport de la vitesse de la lumière dans le vide à celle dans le matériau ; utilisé pour identifier et caractériser les silicones.
- **Masse volumique** : masse par unité de volume (g/cm³ ou kg/m³).
- **Pression de vapeur** : pression exercée par la vapeur d'un corps pur en équilibre avec sa phase liquide à une température donnée.
- **Résidu** : fraction non volatile qui reste après évaporation des composants volatils.
- **Silicone volatil** : silicone de faible point d'ébullition et de pression de vapeur notable à 25 °C.
- **Squelette siloxane** : chaîne alternée Si–O.
- **TEWL** (perte insensible en eau) : quantité d'eau perdue par la peau vers l'air, mesurée par des méthodes spécifiques.
- **Viscosité cinématique** : rapport de la viscosité dynamique à la masse volumique ; exprimée en cSt ou mm²/s.
- **Viscosité dynamique** : résistance à l'écoulement, exprimée en mPa·s.

---

- **Dose de travail** : dose utilisée dans un exemple ou un essai pédagogique, non une dose réglementaire ni une recommandation d'emploi.
- **Grade** : désignation commerciale d'une matière, associée à une fourchette de spécification (par exemple de viscosité).
- **vPvB** : très persistant et très bioaccumulable, catégorie de l'annexe XIII de REACH ; s'applique à certaines substances, dont le D5 selon l'ECHA (réf. 5).
- **Phase silicone** : partie de la formule constituée des silicones et des matières liposolubles associées, à laquelle on applique des calculs de proportion.
- **Véhicule** : matière volatile ou fluide qui transporte les autres ingrédients sur la peau et se sépare ensuite.

## 14. Bibliographie

1. Scientific Committee on Consumer Safety (SCCS). *Opinion on Decamethylcyclopentasiloxane (cyclopentasiloxane, D5) in cosmetic products*. SCCS/1549/15, version finale du 29 juillet 2016. https://health.ec.europa.eu/system/files/2021-08/sccs_o_174_0.pdf (consulté ; données physico-chimiques et mention de l'évaporation en 4 à 12 h).
2. Mackay D., et al. (2015). Decamethylcyclopentasiloxane (D5) environmental sources, fate, transport, and routes of exposure. *Environmental Toxicology and Chemistry*, 34(12), 2689. DOI : 10.1002/etc.2941 (données physico-chimiques recommandées : pression de vapeur 22,7 Pa, masse volumique 959 kg/m³, solubilité 17 µg/L).
3. Évaluation de l'évaporation du D5 à partir de produits cosmétiques (article du journal *Environment International*, 2015 ; ScienceDirect, identifiant S0160412015300192). Taux d'évaporation de 0,029 mg/cm²/min à 23 °C et 0,060 mg/cm²/min à 32 °C sur aluminium ; effet de la crème de visage. [À DOCUMENTER : auteurs et volume de l'article.]
4. Environment Agency / UK Government. *Science Report : Environmental Risk Assessment : Decamethylcyclopentasiloxane*. Rapport scientifique (référence scho0309bpqx). Données : pression de vapeur de 33,2 Pa, comparaison des valeurs de la littérature.
5. ECHA. *Substance Name : Decamethylcyclopentasiloxane (D5)*, identification comme substance vPvB (critères de l'article 57 de REACH). Pression de vapeur de 33,2 Pa à 25 °C (*Handbook data*).
6. Health Canada / Environnement et Changement climatique Canada. *Décaméthylcyclopentasiloxane (D5) : évaluation*, Défi de la Liste des substances d'intérêt prioritaire, lot 2. Conclusion révisée de 2012 (ne pose pas de risque pour l'environnement aux niveaux considérés).
7. The Cosmetic Chemist. *Molecule of the Week : Dimethicone*. Tableau de viscosité, masse volumique et indice de réfraction à 25 °C ; tension de surface 21,3 mN/m. http://www.thecosmeticchemist.com/molecule_of_the_week/dimethicone.html (consulté ; données reprises en tableau 3).
8. Cosmetic Ingredient Review (CIR). *Safety Assessment of Dimethicone, Methicone, and Substituted Methicones as Used in Cosmetics*. https://www.cir-safety.org/sites/default/files/Methicones.pdf [À DOCUMENTER : année et version exacte de publication].
9. ISO 13299:2016. *Analyse sensorielle — Méthodologie — Lignes directrices générales pour l'établissement d'un profil sensoriel*. [À DOCUMENTER : vérification du titre et de l'année sur le site de l'ISO.]
10. Texte réglementaire sur les cycles siloxanes D4, D5 et D6 (annexe XVII de REACH, restriction sur les produits cosmétiques). [À DOCUMENTER : numéro du règlement modificatif en vigueur, date d'application et seuils exacts.]

---

## 15. Synthèse et lien avec la suite

Retenir cinq points :

1. Un silicone se caractérise d'abord par sa famille (linéaire, cyclique, fonctionnel), puis par sa viscosité, sa masse volumique et sa volatilité.
2. La volatilité se mesure ; elle ne se déduit pas du nom. Les données du D5 varient selon la source, et la comparaison doit citer la condition.
3. Le film résiduel dépend de la proportion volatil / non volatil, et l'évaporation concentre les actifs lipophiles.
4. Le toucher est une perception : il se décrit avec un vocabulaire défini et se mesure avec un protocole.
5. La fiche technique est un document de réception à vérifier, notamment pour la viscosité et la teneur en cycles.

La partie 2 aborde les matières de référence : diméthicone, alcane C15-C19 et Hydrogenated Ethylhexyl Olivate. Elle reprend les notions de viscosité, de volatilité et de film pour lire leurs fiches techniques et comparer leur comportement dans une formule.
