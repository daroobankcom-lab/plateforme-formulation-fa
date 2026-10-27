# Formation 09 / 31 — Mousses galéniques et systèmes moussants

## Partie 01 / 08 — La mousse en formulation : bulles, interfaces, moussabilité et nettoyage

**Séance officielle 1 (2 h), première heure.** Durée de la partie : 1 h 00. Niveau intermédiaire.

**Cadre.** Les données chiffrées de cette partie sont des **exemples pédagogiques** sauf mention contraire ; elles ne sont pas des résultats d'essais réels. Les prototypes présentés ne sont pas validés pour la vente ni pour un usage humain : aucun essai cutané n'est proposé. Un travail pratique documenté ne constitue pas, à lui seul, une étude réglementaire BPL.

---

## 1. Rappel et annonce du plan

Rappel : cette première partie n'a pas de séance précédente. Le prérequis est une connaissance générale des tensioactifs et de la formulation aqueuse, vue en formation 01 et en formation 02. Cette partie ouvre la formation 09. Elle établit le vocabulaire et les mécanismes qui serviront à toutes les séances suivantes : ce qu'est une mousse, comment un tensioactif agit à l'interface air-eau, pourquoi la mousse n'est pas un indicateur direct du nettoyage, et comment les tests de moussabilité et de stabilité se réalisent.

Plan de l'heure :

1. Définitions et vocabulaire (sections 2 et 3).
2. Interfaces, tension de surface et adsorption (section 4).
3. Mécanismes de vie d'une mousse : formation, drainage, coalescence, mûrissement (section 5).
4. Méthodes de mesure : Ross-Miles, ISO 696 et lecture de la hauteur (section 6).
5. Mousse et nettoyage : ce que la mousse prouve et ce qu'elle ne prouve pas (section 7).
6. Pièges fréquents, calcul posé, cas résolu, auto-évaluation, glossaire et bibliographie (sections 8 à 19).

---

## 2. Définitions de base

Une **mousse** est une dispersion de gaz dans un liquide, stabilisée par une interface. Dans une mousse aqueuse, les bulles d'air sont séparées par des **films liquides minces** appelés lamelles. Ces films se rejoignent en **canaux de Plateau** (jonctions de trois films) et en **nœuds** (jonctions de quatre canaux). Le liquide circule principalement dans ces canaux, ce qui explique la sensibilité de la mousse à l'écoulement du liquide.

Quatre notions doivent être distinguées dès le départ :

| Notion | Définition opérationnelle | Grandeur typique | Ce qu'elle ne dit pas |
|---|---|---|---|
| Moussabilité (foamability) | Volume ou hauteur de mousse produit immédiatement après une agitation définie | cm ou mL | Ne dit pas combien de temps la mousse tient |
| Stabilité de mousse | Évolution de la hauteur ou du volume de mousse dans le temps | % de la valeur initiale après un délai donné | Ne dit pas si la mousse est crémeuse ou grossière |
| Pouvoir moussant | Mesure conventionnelle d'une méthode donnée (moussabilité et stabilité) | Dépend de la méthode | Ne se transpose pas d'une méthode à l'autre |
| Capacité nettoyante | Quantité de salissure éliminée dans des conditions définies | g, % d'élimination, score sensoriel | Ne se déduit pas du volume de mousse |

Le tableau montre qu'une même formule peut être bien classée selon une grandeur et mal classée selon une autre. Le choix de l'indicateur doit donc être décidé avant la mesure, et non après.

**Exemple pédagogique.** Une solution A produit 350 mL de mousse immédiatement, mais n'en garde que 60 mL après cinq minutes. Une solution B produit 220 mL et en garde 180 mL. Pour un usage où la mousse doit persister pendant le rinçage, B est meilleure. Pour un test de « mousse immédiate » au lancement, A est meilleure. Aucune des deux conclusions n'est absolue.

---

### 2.1 Familles de tensioactifs et tendance à mousser

Les grandes familles ne mousent pas de la même façon. La tendance générale suivante sert de point de départ ; elle doit toujours être confirmée par la mesure, car la longueur de chaîne, le pH et la présence de co-tensioactifs changent les résultats.

| Famille | Exemples (INCI, à titre indicatif) | Tendance à la mousse | Remarques pratiques |
|---|---|---|---|
| Anionique | Laureth sulfate de sodium, lauryl sulfate de sodium | Forte et rapide | Sensibles à la dureté de l'eau ; base de la plupart des nettoyants moussants |
| Non ionique | Glucosides d'alkyle, alcools gras éthoxylés | Modérée, souvent plus stable que son volume initial ne le laisse croire | Moins sensibles à l'eau dure ; souvent utilisés en co-tensioactifs |
| Amphotère | Cocamidopropyl bétaïne | Moyenne à bonne, stable | Améliorent la douceur perçue ; leur charge dépend du pH |
| Cationique | Chlorure de béhentrimonium | Faible en mousse | Utilisés pour le conditionnement ; souvent incompatibles avec les anioniques |

**Lecture.** Une formule qui associe une base anionique à un amphotère est une combinaison classique. L'anionique apporte la mousse rapide ; l'amphotère stabilise le film et atténue l'agressivité perçue. Un cationique et un anionique forment souvent un complexe peu soluble : la mousse peut alors disparaître presque totalement. Cette incompatibilité est un piège fréquent quand on combine un après-shampooing et un shampooing sans contrôle.

**Exemple pédagogique.** Une base 100 % anionique à 0,5 % d'actif donne 160 mm de mousse initiale dans l'eau déminéralisée. En ajoutant 20 % de son poids d'amphotère, la mousse initiale augmente à 175 mm (exemple pédagogique), et le taux de stabilité passe de 78 % à 88 %. La combinaison améliore donc la mousse sans changer la concentration totale d'actif.

---

## 3. Tensioactifs, polarité et adsorption

Un tensioactif (ou agent de surface) comporte une partie **hydrophile** (polaire, qui aime l'eau) et une partie **lipophile** (apolaire, qui aime les huiles et s'éloigne de l'eau). Ces deux parties donnent à la molécule une tendance à se placer à l'interface air-eau, où la partie apolaire se tourne vers l'air.

Cette adsorption réduit la **tension superficielle** de l'eau, qui vaut environ 72 mN/m à 25 °C pour l'eau pure. Plus le tensioactif couvre l'interface, plus la tension baisse, jusqu'à un plateau. La tension superficielle d'une solution de tensioactif dépend de sa concentration, de sa structure chimique, de la température, de la force ionique et du temps.

Deux notions de temps doivent être distinguées :

- **Tension dynamique** : mesurée pendant que l'interface se crée ou se renouvelle. Elle conditionne la facilité avec laquelle la mousse se forme pendant l'agitation.
- **Tension à l'équilibre** : mesurée lorsque l'adsorption est terminée. Elle ne décrit pas la mousse obtenue en quelques secondes dans un flacon ou une pompe.

Un tensioactif très efficace pour abaisser la tension à l'équilibre peut être lent à s'adsorber sur une interface fraîchement créée. Il donne alors une mousse initiale faible, malgré une bonne tension d'équilibre. C'est une source fréquente de confusion lors de la comparaison de deux matières premières.

### 3.1 Concentration micellaire critique

Au-delà d'une certaine concentration, les tensioactifs s'associent en **micelles** dans l'eau. La concentration à laquelle ce phénomène commence est la **concentration micellaire critique** (CMC). Dans ce domaine, la tension superficielle varie peu avec la concentration, car l'interface est saturée. La CMC dépend de la molécule, de la température, des sels et des co-tensioactifs. Elle sert à décrire le comportement d'un système donné ; elle ne prédit pas, à elle seule, la mousse d'un produit fini.

**Point de vigilance.** Les formules cosmétiques contiennent rarement un seul tensioactif. Les mélanges (par exemple anionique et amphotère) présentent souvent une synergie de moussabilité et de stabilité, mais la CMC du mélange ne se déduit pas simplement des CMC des composants. Il faut la mesurer ou la déterminer par des essais de moussage.

---

### 3.2 Lire la fiche technique d'un tensioactif

Avant toute formulation, la fiche technique du fournisseur (et la fiche de données de sécurité) doit être lue point par point. Elle contient les informations qui conditionnent la mousse et la formule. Les points suivants doivent être relevés pour chaque matière.

| Rubrique de la fiche | Ce qu'il faut relever | Pourquoi c'est important pour la mousse |
|---|---|---|
| Nom INCI et nom chimique | Identité exacte de la molécule | Deux matières de même nom commercial peuvent différer par la longueur de chaîne |
| Teneur en matière active | Pourcentage d'actif et de matière résiduelle | Les calculs de concentration doivent se faire sur l'actif (section 9.3) |
| pH d'une solution à concentration donnée | Valeur et concentration de mesure | Le pH modifie la charge de certains tensioactifs et leur mousse |
| Viscosité | Valeur, température, concentration | Une matière très visqueuse s'incorpore mal et peut modifier la mousse |
| Compatibilité ionique | Incompatibilités avec les cations et certains ingrédients | Une incompatibilité peut réduire la mousse sans signe visible |
| Données de moussage | Méthode, concentration, eau et température | Permet de comparer, à condition que la méthode soit identique |
| Pureté et impuretés | Teneur en sels, en alcool, en matière non sulfatée | Les sels modifient la CMC et la mousse ; les impuretés peuvent altérer le film |
| Conditions de stockage | Température et durée | Une dégradation chimique modifie la mousse au fil du temps |

**Règle de lecture.** Une valeur de fiche n'a de sens que si ses conditions sont connues. « Mousse élevée » sur une fiche ne dit ni la méthode, ni la concentration, ni l'eau. Demander au fournisseur le protocole, ou réaliser sa propre mesure dans les conditions du projet.

**Exemple pédagogique.** Deux matières de même nom commercial affichent un pH de 6,5 et de 8,0 à 10 % d'actif. Le pH plus élevé de la seconde peut modifier la charge de la molécule et donc la mousse. La comparaison directe des deux mousses sans correction de pH n'est pas valable.

### 3.3 Rôle des co-tensioactifs et des co-ingrédients

Les formules pratiques combinent rarement un seul tensioactif. Les co-ingrédients sont choisis pour :

- **augmenter ou stabiliser la mousse**, par exemple en renforçant le film et sa viscosité ;
- **améliorer la douceur et le rinçage**, en modifiant le contact avec la peau et la quantité de résidus ;
- **ajuster la viscosité**, pour la présentation et la distribution ;
- **réduire l'irritation perçue**, en diluant l'effet des tensioactifs principaux.

Les bétaïnes amphotères (par exemple la cocamidopropyl bétaïne, INCI) sont souvent utilisées comme co-tensioactifs pour augmenter la mousse et la stabilité, à côté d'un tensioactif anionique. Les alcanolamides de coco ont été utilisés pour le même usage ; leur statut réglementaire et leur risque de contamination doivent être vérifiés avant tout choix, car ces règles évoluent.

**Ce qu'il faut retenir.** Un co-tensioactif modifie plusieurs propriétés à la fois. Son effet sur la mousse doit être mesuré dans la formule complète, et non déduit de la fiche de la seule molécule.

**Piège.** Ajouter un co-tensioactif pour « gagner de la mousse » peut dégrader la douceur ou le rinçage. Une amélioration sur un critère doit être contrôlée sur les autres critères retenus dans le cahier des charges.


---

## 4. Mécanismes de vie d'une mousse

La vie d'une mousse peut se décomposer en quatre phénomènes. Ils sont liés mais différents.

### 4.1 Formation

La formation exige de créer une grande aire interfaciale, donc de fournir un travail mécanique (agitation, pompage, aspiration d'air, pression de propulseur). La facilité de formation dépend de la vitesse d'adsorption du tensioactif et de la viscosité du liquide. Une solution très visqueuse peut mousser moins, non pas parce qu'elle a moins de tensioactif, mais parce que l'air ne s'incorpore pas bien.

### 4.2 Drainage

Le drainage est l'écoulement du liquide hors des films sous l'effet de la gravité et de la pression capillaire. Dans les canaux de Plateau, le liquide se concentre ; les films s'amincissent. Le drainage rend la mousse plus sèche en haut, plus humide en bas, et prépare la rupture des films les plus minces.

La pression capillaire à l'intérieur d'une bulle sphérique de rayon R, séparée du liquide environnant par une interface de tension γ, est donnée par la loi de Laplace :

**ΔP = 2γ / R**

Plus la bulle est petite, plus la surpression interne est grande. Ce point est repris dans le calcul posé (section 9).

### 4.3 Coalescence

La coalescence est la rupture d'un film qui sépare deux bulles, ce qui les fusionne en une seule bulle plus grosse. Elle est favorisée par des films minces, une faible élasticité de surface (le film ne se réparant pas assez vite) et des perturbations mécaniques ou thermiques.

### 4.4 Mûrissement (disproportionnement)

Dans une mousse polydisperse, le gaz diffuse à travers les films depuis les petites bulles (forte surpression) vers les grosses. Les petites bulles disparaissent, les grosses grossissent. Le mûrissement est lent, mais il augmente la taille moyenne des bulles et diminue la fermeté de la mousse. Une mousse fine au départ perd son aspect crémeux par mûrissement.

**Distinction à retenir.** Drainage, coalescence et mûrissement ne sont pas synonymes. Un drainage rapide ne signifie pas une coalescence rapide ; une mousse peut drainer beaucoup et conserver son nombre de bulles, ou au contraire garder son liquide et perdre ses bulles.

---

## 5. Facteurs qui modulent la mousse

Les facteurs suivants modifient la moussabilité et la stabilité. Ils doivent être fixés et notés dans chaque essai.

| Facteur | Effet habituel sur la mousse | Point de contrôle |
|---|---|---|
| Concentration en tensioactif | Augmente la mousse jusqu'à un palier, puis peu d'effet | Tester au moins deux concentrations |
| Température | Une élévation diminue souvent la viscosité et favorise le drainage | Température notée (par exemple 25 °C ± 1 °C) |
| Dureté de l'eau | Les ions calcium et magnésium peuvent réduire la mousse de certains anioniques | Utiliser une eau spécifiée et notée |
| pH | Modifie la charge de certains tensioactifs et de certains co-tensioactifs | Mesurer le pH de la solution d'essai |
| Présence de graisse ou de sébum | Peut réduire fortement la mousse, par étalement sur le film | Préciser si l'essai est à blanc |
| Co-tensioactifs et polymères | Peuvent stabiliser le film et augmenter la viscosité | Noter la composition complète |
| Agitation et débit | Modifient la taille des bulles et la quantité d'air incorporée | Fixer la méthode et son débit |

**Exemple pédagogique.** Une formule à base de tensioactif anionique perd environ un tiers de sa mousse initiale lorsque l'eau passe de 0 à 300 mg/L de CaCO₃ (dureté moyenne à élevée). Une formule contenant un co-tensioactif amphotère peut conserver une part plus grande de sa mousse dans les mêmes conditions. Ce chiffre est une illustration : il ne remplace pas la mesure sur la matière première retenue.

---

## 6. Méthodes de mesure : Ross-Miles, ISO 696 et lecture de la hauteur

### 6.1 Méthode de Ross-Miles

La méthode de Ross-Miles est la référence historique. Une solution est versée d'un réservoir placé au-dessus d'un cylindre, en sorte que le jet tombe sur une même solution déjà présente dans le cylindre. La hauteur de mousse est mesurée immédiatement après la fin du versement, puis à intervalles fixés. La norme ASTM D1173 décrit la méthode dans ses détails : géométrie du récepteur, dimensions de l'orifice, température, concentration et eau d'essai.

Les relevés courants sont : hauteur initiale (t = 0), puis hauteur à 1, 3 et 5 minutes. La stabilité est souvent exprimée par le rapport entre la hauteur à 5 minutes et la hauteur initiale. La méthode ne suit pas la hauteur de la limite liquide-mousse, qui descend par drainage ; des relevés supplémentaires de la limite inférieure permettent d'en tirer des informations sur le drainage.

### 6.2 Méthode modifiée (ISO 696)

La norme ISO 696 (édition de 1975) décrit une version modifiée : 500 mL de solution sont versés d'une hauteur de 450 mm sur la surface de la même solution. Le volume de mousse est mesuré à 30 secondes, 3 minutes et 5 minutes après la fin de l'écoulement. Le résultat est donc exprimé en volume (mL), et non en hauteur. La norme indique que les solutions de substances facilement hydrolysables ne donnent pas de résultats fiables, car les produits d'hydrolyse s'accumulent dans les films. Vérifier le statut de la norme avant citation officielle.

### 6.3 Lecture de la hauteur et règles de constance

Trois règles simples améliorent la reproductibilité de toute mesure de mousse :

1. **Température contrôlée** : noter la température de la solution avant et après l'essai.
2. **Eau spécifiée** : noter la dureté, le pH et la source de l'eau.
3. **Lecture à heure fixe** : mesurer à l'instant prévu, en utilisant un chronomètre, et non à l'estime.

Une lecture visuelle de la hauteur est sujette à l'erreur quand la surface de mousse est irrégulière. Dans ce cas, on note une hauteur moyenne et on signale l'irrégularité. La méthode est alors plus qualitative que quantitative.

### 6.4 Autres approches

D'autres méthodes existent : mesure de volume de mousse produite dans une éprouvette agitée (test de flacon), mesure de la durée de demi-vie de la mousse, analyse de la taille des bulles par imagerie. Chacune mesure une facette différente. Le choix dépend de l'usage (produit lavant, mousse de rasage, nettoyage de la peau, mousse d'une pompe). La partie 5 traite de la mesure à la pompe.

---

### 6.5 La mousse en contrôle qualité de routine

En production, la mousse sert de contrôle de conformité entre lots. Dans ce cas, la méthode doit être simple, rapide et robuste, et ses critères d'acceptation doivent être fixés à partir de l'historique du produit, et non d'une valeur théorique.

**Démarche en quatre étapes.**

1. **Établir une référence.** Mesurer au moins dix lots acceptés, en conditions identiques, pour définir la moyenne et l'écart-type de la hauteur initiale et du taux de stabilité.
2. **Fixer les limites.** Par exemple, moyenne ± 3 écarts-types, ou une limite basse définie par le cahier des charges si elle est plus sévère.
3. **Contrôler le matériel.** Vérifier la propreté du cylindre et de la pipette, la température de l'eau et le chronomètre avant chaque série.
4. **Suivre les tendances.** Une dérive lente, même dans les limites, doit déclencher une analyse (matière première, eau, procédé).

**Exemple pédagogique.** Dix lots acceptés donnent une hauteur initiale moyenne de 142 mm, avec un écart-type de 4 mm. Les limites de contrôle à ± 3 écarts-types sont donc 130 mm et 154 mm. Un lot à 129 mm est hors limite et doit être examiné. Un lot à 136 mm est dans les limites, mais si les cinq derniers lots ont tous été entre 137 et 140 mm, la tendance mérite une vérification.

**Piège.** Fixer les limites à partir d'un seul lot. Un seul lot ne permet pas d'estimer la variabilité de la méthode ; il faut au moins dix lots.


---

## 7. Mousse et nettoyage : deux résultats distincts

La mousse est un repère sensoriel important. Elle rassure l'utilisateur, signale la présence de tensioactifs et contribue à la perception de couverture pendant le lavage. Elle ne mesure pas directement l'élimination du sébum, des particules ou des résidus de maquillage. Une mousse dense peut accompagner un nettoyage médiocre ; un système peu moussant peut nettoyer efficacement, selon sa composition, son pH et le protocole.

Trois questions doivent donc être posées séparément :

1. **La mousse est-elle suffisante pour l'usage ?** Mesure de moussabilité et de stabilité, dans une méthode définie.
2. **Le produit élimine-t-il la salissure visée ?** Mesure de nettoyage, sur un sol défini (sébum modèle, maquillage, particules), avec un protocole contrôlé.
3. **Le consommateur perçoit-il un nettoyage efficace ?** Évaluation sensorielle, avec un panel formé et des critères décrits.

Le lien entre ces trois questions existe, mais il doit être démontré. Une formule qui gagne sur la mousse n'a pas, par ce seul fait, un meilleur nettoyage. Il en va de même pour la douceur : un tensioactif doux pour la peau n'est pas automatiquement un tensioactif de faible mousse, et réciproquement. La partie 6 traite de la douceur et du rinçage.

Le qualificatif « doux » est un allégation. Il doit reposer sur une évaluation documentée, conformément aux exigences du règlement (CE) n° 1223/2009 sur les allégations et sur la preuve à fournir. Ne pas promettre « plus de mousse égale plus propre » sans étude pertinente.

**Exemple pédagogique.** Deux produits lavants ont le même volume de mousse initiale (300 mL). Sur un sol de sébum modèle, le produit X élimine 62 % de la salissure et le produit Y 81 %. Le produit Y mousse moins à 5 minutes, mais nettoie mieux. La mousse ne peut donc pas servir d'indicateur unique du nettoyage. Ces chiffres sont des exemples pédagogiques.

---

## 8. Pièges fréquents

Les erreurs suivantes reviennent dans les dossiers de formulation et les comptes rendus de test. Chacune est accompagnée de sa correction.

1. **Comparer deux mousses mesurées par deux méthodes différentes.** Un résultat Ross-Miles et un résultat par agitation en flacon ne se comparent pas. Garder la même méthode, le même appareil et la même concentration.
2. **Confondre concentration de matière commerciale et concentration active.** Une matière à 30 % d'actif, dosée à 5 %, apporte 1,5 % de tensioactif actif. Toujours calculer sur la matière active.
3. **Ignorer la dureté de l'eau.** Une formule testée à l'eau déminéralisée peut mousser très différemment à l'eau dure. Préciser l'eau d'essai et la tester à au moins une dureté d'usage.
4. **Mesurer trop tôt ou trop tard.** La stabilité se lit à un instant fixé ; une lecture à 4 minutes 30 n'est pas une lecture à 5 minutes.
5. **Oublier la température.** Une différence de 5 °C peut modifier la viscosité du film et donc la mousse. Noter la température réelle de la solution.
6. **Attribuer à la formule un défaut de l'eau ou du matériel.** Un cylindre mal rincé, avec des traces de graisse, peut réduire la mousse de façon artificielle. Contrôler le matériel avant chaque série.
7. **Conclure sur une seule répétition.** La mousse est une mesure variable. Une conclusion demande au minimum trois répétitions indépendantes et une comparaison statistique simple (moyenne et écart-type).
8. **Supposer qu'un tensioactif doux est peu moussant.** Certains tensioactifs très doux ont une mousse abondante. Le caractère doux se démontre par des tests de tolérance, et non par la mousse.
9. **Présenter le volume de mousse comme preuve de nettoyage.** Voir la section 7.
10. **Ne pas noter la composition complète.** Un co-tensioactif, un polymère ou un sel modifient la mousse. Un compte rendu doit reprendre l'ensemble de la formule d'essai.

---

## 9. Calcul posé : pression de Laplace et rapport de stabilité

### 9.1 Surpression dans une bulle

**Énoncé.** Une bulle de rayon R = 50 µm est stabilisée par une interface de tension γ = 30 mN/m. Calculer la surpression interne ΔP.

**Données.** γ = 30 mN/m = 0,030 N/m ; R = 50 µm = 5,0 × 10⁻⁵ m.

**Calcul.**

ΔP = 2γ / R = (2 × 0,030) / (5,0 × 10⁻⁵) = 0,060 / (5,0 × 10⁻⁵) = 1,2 × 10³ Pa = 1 200 Pa.

**Pour une bulle dix fois plus petite** (R = 5,0 µm) : ΔP = 0,060 / (5,0 × 10⁻⁶) = 1,2 × 10⁴ Pa = 12 000 Pa.

**Lecture.** Une bulle dix fois plus petite subit une surpression dix fois plus grande. Les petites bulles sont donc les plus instables au mûrissement. Ce résultat justifie l'intérêt d'une mousse à bulles fines et régulières, mais la surpression ne suffit pas à prédire la durée de vie : elle doit être lue avec la viscosité et l'élasticité du film.

### 9.2 Rapport de moussabilité et rapport de stabilité

**Définition.**

- Rapport de moussabilité = volume de mousse initial / volume de solution introduit.
- Taux de stabilité à t = (volume de mousse à t / volume de mousse initial) × 100.

**Données (exemple pédagogique).** Volume de solution : 100 mL. Volume de mousse initial : 350 mL. Volume de mousse à 5 minutes : 60 mL.

**Calcul.**

Rapport de moussabilité = 350 / 100 = 3,5.

Taux de stabilité à 5 min = (60 / 350) × 100 = 17,1 %, soit 17 %.

**Lecture.** La solution a une bonne moussabilité, mais elle perd plus de 80 % de sa mousse en cinq minutes. Pour un produit dont la mousse doit persister pendant l'application, ce résultat est insuffisant.

### 9.3 Préparation d'une solution d'essai

**Énoncé.** Préparer 500 mL d'une solution à 0,5 % de tensioactif actif, à partir d'une matière commerciale à 30 % d'actif.

**Calcul.**

Masse de solution ≈ 500 g (densité voisine de 1). Masse d'actif nécessaire = 0,5 % × 500 g = 2,5 g d'actif.

Masse de matière commerciale = 2,5 / 0,30 = 8,33 g, soit environ 8,3 g.

**Vérification.** 8,33 g × 0,30 = 2,5 g d'actif ; 2,5 g / 500 g = 0,5 %.

**Dilution.** Pour passer d'une solution-mère à 1 % à 100 mL de solution à 0,1 % : volume de solution-mère = (0,1 × 100) / 1 = 10 mL, complétés à 100 mL avec de l'eau d'essai.

---

## 10. Cas résolu : choisir une base moussante pour un nettoyant d'usage quotidien

### 10.1 Énoncé

Une équipe compare trois bases tensioactives A, B et C pour un nettoyant doux d'usage quotidien. Le cahier des charges fixe deux critères de moussage, mesurés selon une méthode de type Ross-Miles à 25 °C, dans une eau d'essai de dureté moyenne, à la concentration de 0,5 % d'actif :

- hauteur initiale au moins 130 mm ;
- taux de stabilité à 5 minutes au moins 85 %.

Les données sont **simulées** (exemple pédagogique).

| Base | Hauteur initiale (mm) | Hauteur à 5 min (mm) | Taux de stabilité (%) | Critère initial (≥ 130 mm) | Critère stabilité (≥ 85 %) |
|---|---|---|---|---|---|
| A | 160 | 120 | 75 | Oui | Non |
| B | 140 | 126 | 90 | Oui | Oui |
| C | 115 | 110 | 96 | Non | Oui |

### 10.2 Calculs

Taux de stabilité = (hauteur à 5 min / hauteur initiale) × 100.

- A : (120 / 160) × 100 = 75 %.
- B : (126 / 140) × 100 = 90 %.
- C : (110 / 115) × 100 = 95,7 %, soit 96 %.

Le taux de C est arrondi à 96 %, comme dans le tableau.

### 10.3 Décision

La base A a la plus forte mousse initiale mais perd un quart de sa hauteur en cinq minutes ; elle ne respecte pas le critère de stabilité. La base C conserve très bien sa mousse, mais sa hauteur initiale est trop faible pour l'usage visé. La base B est la seule qui satisfait les deux critères.

**Décision retenue :** B est conservée pour l'étape suivante. Elle reste soumise à deux vérifications avant tout choix définitif : la tolérance cutanée documentée et l'évaluation de la douceur (parties 5 et 6). Le résultat de moussage ne suffit pas à lui seul à valider la base.

**Limite.** Les données sont des exemples pédagogiques. Une décision réelle exige trois répétitions indépendantes, une eau d'essai documentée et une comparaison statistique.

---

## 17. Auto-évaluation (10 questions)

1. Quelle différence fait-on entre moussabilité et stabilité de mousse ?
2. Pourquoi la tension superficielle à l'équilibre ne suffit-elle pas à prévoir la mousse obtenue en quelques secondes ?
3. Citer les trois phénomènes qui détruisent une mousse et les distinguer.
4. Une bulle de 10 µm et une bulle de 100 µm, sous la même tension γ, ont-elles la même surpression ? Laquelle est la plus élevée ?
5. Quel est le rôle d'une eau d'essai spécifiée dans une mesure de mousse ?
6. Une solution a un volume initial de mousse de 280 mL et 140 mL à 5 minutes. Calculer le taux de stabilité.
7. Pourquoi la hauteur de mousse ne mesure-t-elle pas directement l'élimination du sébum ?
8. Pour un produit à 25 % d'actif, quelle masse faut-il peser pour obtenir 200 g de solution à 2 % d'actif ?
9. Quelles informations manquent dans un compte rendu qui indique seulement « mousse bonne » ?
10. Pourquoi une mesure de mousse doit-elle être répétée au moins trois fois avant conclusion ?

**Réponses justifiées.**

1. La moussabilité décrit la formation immédiate de mousse dans une méthode définie ; la stabilité décrit son évolution dans le temps et sous contrainte. Les deux se mesurent séparément.
2. La mousse se forme pendant l'agitation, sur une interface fraîchement créée. La vitesse d'adsorption du tensioactif, qui détermine la tension dynamique, peut être très différente de la tension à l'équilibre.
3. Le drainage (écoulement du liquide hors des films), la coalescence (rupture d'un film entre deux bulles) et le mûrissement (diffusion du gaz des petites vers les grandes bulles). Ce sont des mécanismes distincts.
4. Non. La surpression ΔP = 2γ / R est inversement proportionnelle au rayon. La bulle de 10 µm a une surpression dix fois plus élevée que celle de 100 µm.
5. Elle permet de comparer des résultats, car la dureté de l'eau modifie la mousse de certains tensioactifs. Sans elle, les résultats ne sont pas reproductibles.
6. (140 / 280) × 100 = 50 %.
7. Parce que le volume de mousse ne donne pas l'information sur la quantité de salissure éliminée. Le nettoyage doit être mesuré sur un sol défini, avec un protocole contrôlé.
8. Masse d'actif = 2 % × 200 g = 4 g. Masse de matière commerciale = 4 / 0,25 = 16 g.
9. La méthode, la concentration d'actif, la température, l'eau d'essai, le pH, la durée de lecture, le nombre de répétitions et la composition complète de la formule.
10. La mousse est une mesure variable. Trois répétitions permettent de calculer une moyenne et un écart-type, et de juger si la différence observée dépasse la variabilité de la méthode.

---

## 18. Glossaire

| Terme | Définition |
|---|---|
| Adsorption | Accumulation d'une molécule à une interface, ici des tensioactifs à l'interface air-eau. |
| Canal de Plateau | Jonction de trois films liquides dans une mousse, où le liquide se concentre. |
| CMC | Concentration micellaire critique : concentration au-delà de laquelle des micelles se forment. |
| Coalescence | Rupture d'un film entre deux bulles, qui les fusionne. |
| Drainage | Écoulement du liquide hors des films, sous l'effet de la gravité et de la capillarité. |
| Foamabilité | Synonyme de moussabilité : aptitude à former une mousse dans une méthode définie. |
| Lamelle | Film liquide mince séparant deux bulles. |
| Loi de Laplace | Relation ΔP = 2γ / R entre surpression d'une bulle, tension et rayon. |
| Matière active | Fraction de la matière commerciale qui correspond au tensioactif réel. |
| Mûrissement | Diffusion du gaz des petites bulles vers les grosses, qui augmente la taille moyenne. |
| Ross-Miles | Méthode de mesure de la moussabilité et de la stabilité par hauteur de mousse (ASTM D1173). |
| Tension superficielle | Énergie par unité de surface d'une interface liquide-gaz, exprimée en mN/m. |
| Tensioactif | Molécule à partie hydrophile et partie lipophile, qui s'adsorbe aux interfaces. |
| Taux de stabilité | Rapport, en pourcentage, entre le volume ou la hauteur de mousse à un instant t et la valeur initiale. |

---

## 19. Bibliographie

Les références suivantes ont été contrôlées dans les sources accessibles. Les références marquées « [À VÉRIFIER] » doivent être confirmées (volume, pages, édition) avant diffusion.

1. Ross J, Miles GD. « An apparatus for comparison of foaming properties of soaps and detergents ». *Oil & Soap*. 1941 ; 18 (5) : 99–102. DOI : 10.1007/BF02545418. **Vérifié** (titre, volume, pages et DOI concordants sur la notice Springer et la base AOCS).
2. ASTM D1173 — Standard Test Method for Foaming Properties of Surface-Active Agents (méthode Ross-Miles). ASTM International. Version en vigueur : D1173-23 (publiée le 30 juin 2023) ; la version D1173-07 (réapprouvée 2015) est retirée. Lectures à 0, 1, 3 et 5 min. Catalogue : https://www.astm.org/Standards/D1173.htm
3. ISO 696:1975 — Surface active agents — Measurement of foaming power — Modified Ross-Miles method. Édition 1 (1975-07). Fiche ISO consultée : confirmée en 2019, en vigueur à cette date ; statut à relire sur iso.org le jour de la diffusion.
4. Kruss Scientific — glossaire, méthode Ross-Miles : https://www.kruss-scientific.com/en/know-how/glossary/ross-miles-method
5. Rosen MJ, Kunjappu JT. *Surfactants and Interfacial Phenomena*. 4e éd. Hoboken : Wiley ; 2012. [À VÉRIFIER : pagination.]
6. Exerowa D, Kruglyakov PM. *Foam and Foam Films*. Amsterdam : Elsevier ; 1998. [À VÉRIFIER : pagination.]
7. Règlement (CE) n° 1223/2009 du Parlement européen et du Conseil relatif aux produits cosmétiques.
8. ISO 22716:2007 — Cosmétiques — Bonnes pratiques de fabrication.
9. OCDE — Principes de bonnes pratiques de laboratoire (BPL).

---

## 11. Courbe de vie de la mousse : lire le temps

Une mesure à un seul instant ne décrit pas la mousse. Pour la comprendre, il faut suivre la hauteur (ou le volume) dans le temps et lire la forme de la courbe. Trois profils sont fréquents.

| Profil | Allure de la courbe | Interprétation probable | Action possible |
|---|---|---|---|
| Mousse flash | Hauteur élevée à t = 0, chute rapide dans la première minute | Tensioactif à adsorption rapide mais film fragile ; drainage et coalescence dominent | Ajouter un co-tensioactif stabilisant ou augmenter la viscosité du liquide |
| Mousse persistante | Hauteur initiale modérée, chute lente | Film élastique et drainage limité | Vérifier que la hauteur initiale suffit pour l'usage |
| Mousse faible | Hauteur basse dès le départ, chute modérée | Peu de tensioactif actif ou adsorption lente | Revoir la concentration ou la nature du tensioactif |

**Demi-vie de mousse.** On appelle demi-vie le temps nécessaire pour que la hauteur tombe à la moitié de sa valeur initiale. C'est un indicateur simple, souvent plus parlant que le taux à un instant fixé.

**Exemple pédagogique.** Une mousse initiale de 140 mm atteint les valeurs suivantes : 110 mm à 1 min, 80 mm à 3 min, 62 mm à 5 min.

- Moitié de la hauteur initiale : 70 mm.
- La valeur 70 mm n'est pas atteinte à 3 min (80 mm) mais est dépassée à 5 min (62 mm).
- Par interpolation linéaire entre 3 et 5 minutes, la baisse de 80 à 70 mm (soit 10 mm sur une pente de 9 mm/min entre les deux points) demande environ 1,1 min. La demi-vie est donc d'environ 4,1 min.

Cette interpolation est une estimation. Pour une demi-vie précise, il faut des relevés plus rapprochés (par exemple toutes les 30 secondes).

**Point de méthode.** Lorsque la mousse tombe sous la hauteur de lecture avant la fin de l'essai, la demi-vie est dite « non atteinte » ou « supérieure à la durée de l'essai ». On ne doit pas la déclarer infinie ni la calculer par extrapolation sans le signaler.

---

## 12. Dureté de l'eau : conversion et effet sur la mousse

La dureté de l'eau est principalement due aux ions calcium (Ca²⁺) et magnésium (Mg²⁺). Elle s'exprime en mg/L de CaCO₃, en degrés français (°f) ou en degrés allemands (°d) selon les pays. Pour les comparaisons d'essais, la conversion est nécessaire.

**Relation usuelle.** 1 °f = 10 mg/L de CaCO₃ ; 1 °d = 10 mg/L de CaO. Les unités de ces conversions doivent être vérifiées dans la norme d'eau retenue pour l'essai.

**Calcul.** Une eau de 300 mg/L de CaCO₃ correspond à 300 / 10 = 30 °f.

**Effet sur la mousse.** Les ions calcium et magnésium se combinent aux tensioactifs anioniques (par exemple les sulfates d'alkyle et les éthersulfates) pour former des sels peu solubles ou peu actifs. La mousse diminue alors, parfois fortement. Les tensioactifs non ioniques, amphotères et certains mélanges sont souvent moins sensibles, mais la règle doit être vérifiée pour chaque formule.

**Exemple pédagogique de présentation des résultats.** Une base anionique mesurée dans trois eaux :

| Eau d'essai | Dureté (mg/L CaCO₃) | Dureté (°f) | Hauteur initiale (mm) | Variation par rapport à l'eau déminéralisée |
|---|---|---|---|---|
| Déminéralisée | 0 | 0 | 150 | référence |
| Moyenne | 150 | 15 | 135 | −10 % |
| Dure | 300 | 30 | 105 | −30 % |

Calcul de la variation pour l'eau dure : (105 − 150) / 150 × 100 = −30 %. Pour l'eau moyenne : (135 − 150) / 150 × 100 = −10 %.

**Décision pratique.** Si l'usage visé est une eau du réseau dont la dureté est inconnue, l'essai doit être réalisé au moins dans l'eau déminéralisée et dans une eau de dureté définie. Le compte rendu doit indiquer la dureté de chaque eau, en mg/L de CaCO₃, et non seulement en °f.

**Piège.** Ne pas confondre dureté temporaire (liée aux carbonates) et dureté permanente (liée aux sulfates, chlorures). Pour les mesures de mousse, c'est la concentration totale en calcium et magnésium qui pèse le plus, mais la composition ionique peut modifier le résultat.

---

## 13. Lecture statistique simple et compte rendu

### 13.1 Moyenne, écart-type et coefficient de variation

Une mesure de mousse n'est jamais exactement reproductible. Trois grandeurs suffisent pour une lecture de base :

- **Moyenne** : somme des valeurs divisée par leur nombre.
- **Écart-type** (échantillon) : racine carrée de la somme des carrés des écarts à la moyenne, divisée par (n − 1).
- **Coefficient de variation** (CV) : écart-type divisé par la moyenne, en pourcentage.

**Exemple posé.** Trois répétitions de la hauteur initiale de la base B (section 10) : 138 mm, 142 mm et 140 mm.

- Moyenne : (138 + 142 + 140) / 3 = 140,0 mm.
- Écarts à la moyenne : −2, +2, 0 mm. Carrés : 4, 4, 0 ; somme = 8.
- Variance : 8 / (3 − 1) = 4 mm² ; écart-type = √4 = 2,0 mm.
- CV = 2,0 / 140,0 × 100 = 1,4 %.

**Taux de stabilité à 5 minutes, mêmes répétitions.** Hauteurs à 5 minutes : 124, 130 et 127 mm. Taux individuels : 124/138 = 89,9 % ; 130/142 = 91,5 % ; 127/140 = 90,7 %.

- Moyenne des taux : (89,9 + 91,5 + 90,7) / 3 = 90,7 %.
- Écart-type des taux : environ 0,8 %.

Le taux moyen est donc de 90,7 %, soit 91 % arrondi, avec une dispersion faible. Cette valeur est cohérente avec le tableau de la section 10 (90 %), à la précision de l'arrondi près.

**Règle de conclusion.** Deux formules ne se distinguent que si l'écart entre leurs moyennes est nettement supérieur à la variabilité de la méthode. Un écart de 2 mm entre deux moyennes, avec un écart-type de 2 mm, ne permet pas de conclure. Un écart de 20 mm, avec la même dispersion, le permet, sous réserve d'une analyse statistique appropriée.

### 13.2 Protocole de compte rendu

Un compte rendu de mousse doit permettre à un tiers de refaire l'essai. Le modèle suivant est un minimum.

| Rubrique | Contenu attendu |
|---|---|
| Identification | Référence de la formule ou de la base, lot, date, opérateur |
| Méthode | Nom de la méthode (par exemple ASTM D1173), version, écart éventuel |
| Concentration | Concentration en actif, mode de calcul, matière commerciale utilisée |
| Eau d'essai | Source, dureté en mg/L de CaCO₃, pH, température |
| Matériel | Type de cylindre, pipette, chronomètre, vérification de la propreté |
| Relevés | Hauteurs (ou volumes) à chaque instant, répétitions, moyenne, écart-type, CV |
| Anomalies | Mousse irrégulière, bulles de grande taille, incident de manipulation |
| Conclusion | Résultat par rapport au critère, limites, décision |

### 13.3 Synthèse de la séance

- La mousse est une dispersion de gaz stabilisée par des tensioactifs ; son volume et sa durée sont deux grandeurs distinctes.
- Le drainage, la coalescence et le mûrissement sont trois phénomènes différents.
- La tension à l'équilibre ne prédit pas la mousse obtenue en quelques secondes.
- Une mesure de mousse n'est pas une mesure de nettoyage.
- Une conclusion exige des répétitions, une eau d'essai notée et une lecture statistique simple.

**Lien avec la séance suivante.** La partie 2 introduit les matières premières : SCAA, glucoside et aloe. Les notions de moussabilité, de stabilité et de dureté de l'eau de cette partie serviront à interpréter leurs fiches techniques.

---

## 14. Activité guidée (12 minutes)

Cette activité s'appuie sur les données de la section 10. Elle se réalise en binôme. Les résultats doivent être notés sur une fiche, puis comparés en fin d'activité.

**Consigne 1 (3 min).** Calculer le taux de stabilité des bases A, B et C à partir du tableau de la section 10. Vérifier que les résultats sont identiques à ceux de la section 10.2.

**Consigne 2 (4 min).** Une quatrième base D a une hauteur initiale de 132 mm et une hauteur à 5 minutes de 112 mm. Dire si elle satisfait les deux critères du cahier des charges (hauteur initiale au moins 130 mm ; taux de stabilité au moins 85 %).

*Réponse attendue :* taux = 112 / 132 × 100 = 84,8 %, soit 85 % arrondi. Selon l'arrondi retenu, le critère est à la limite. Le compte rendu doit indiquer 84,8 % et non 85 %, et conclure « non validé » ou « limite à confirmer par répétition ». Un arrondi qui permet de franchir un seuil est une faute de méthode.

**Consigne 3 (3 min).** Rédiger, en une phrase, la décision pour la base D, en tenant compte de la limite.

**Consigne 4 (2 min).** Indiquer la répétition minimale à réaliser pour confirmer la base D.

*Réponse attendue :* au minimum trois répétitions indépendantes. Si la moyenne du taux reste sous le seuil, la base est écartée ou reformulée.

**Restitution (en fin d'heure).** Chaque binôme présente en 30 secondes sa décision et l'unique point de méthode qu'il estime le plus important.

**Questions de discussion (pour le groupe, 5 min si le temps le permet).**

1. Une équipe affirme que son nouveau produit « nettoie mieux » parce qu'il mousse deux fois plus. Quelles mesures faut-il exiger avant d'accepter cette affirmation ?
2. Pourquoi l'eau d'essai doit-elle être notée en mg/L de CaCO₃, et non seulement en degrés français ?
3. Une base mousse bien à l'eau déminéralisée mais très peu à l'eau dure. Quelle information manque-t-elle pour décider de sa commercialisation ?
4. Dans quelle situation une mousse persistante peut-elle être un défaut plutôt qu'une qualité ?

---

## 15. Cas complémentaire : sébum modèle, mousse et nettoyage

### 15.1 Énoncé

Un nettoyant liquide (produit P) doit démontrer qu'il élimine le sébum modèle sur une surface d'essai standardisée. Une formule de référence (produit R) a une mousse initiale de 300 mL et une bonne performance de nettoyage. Le produit P a une mousse de 340 mL et doit être comparé à R. Les données suivantes sont **simulées** (exemple pédagogique) :

| Produit | Mousse initiale (mL) | Taux de stabilité à 5 min (%) | Élimination du sébum modèle (%) | Nombre de répétitions |
|---|---|---|---|---|
| R | 300 | 65 | 70 | 3 |
| P | 340 | 80 | 58 | 3 |

### 15.2 Lecture

- P mousse davantage que R (340 mL contre 300 mL) et stabilise mieux sa mousse (80 % contre 65 %).
- P élimine moins de sébum que R (58 % contre 70 %).
- Le volume de mousse et la performance de nettoyage vont donc en sens contraire dans ce cas.

Écart de performance de nettoyage : (58 − 70) / 70 × 100 = −17,1 %. P est donc inférieur à R de 17 % sur le critère d'élimination.

**Conclusion.** Il serait faux de conclure que P est meilleur parce qu'il mousse davantage. Le critère de nettoyage est le critère principal pour ce produit ; la mousse est un critère sensoriel secondaire. P ne peut pas être retenu en l'état pour une allégation de nettoyage.

**Pistes de correction.** Modifier la composition (par exemple un co-tensioactif favorisant le contact avec le sébum, sans augmenter la mousse) puis refaire l'essai avec trois répétitions. Vérifier également que la mousse élevée de P ne réduit pas l'effet mécanique du geste. Toute modification de formule doit être documentée, car elle crée une nouvelle formule à évaluer.

**Ce que le cas enseigne.** Une formule peut améliorer un critère sensoriel au détriment d'un critère d'efficacité. Le plan d'essai doit donc comporter, dès le départ, au moins un critère d'efficacité et un critère sensoriel, dont l'ordre de priorité est défini avant la mesure.

---

## 16. Matrice de décision pour les essais de mousse

La matrice suivante aide à décider après un essai de mousse. Elle ne remplace pas le cahier des charges ; elle rend explicite la logique de décision.

| Situation observée | Lecture | Décision recommandée |
|---|---|---|
| Hauteur initiale et stabilité conformes, répétitions cohérentes | Critère de mousse atteint | Passer à l'essai suivant (nettoyage, tolérance) |
| Hauteur initiale conforme, stabilité insuffisante | Film fragile | Ajuster le co-tensioactif ou la viscosité, puis refaire l'essai |
| Hauteur initiale insuffisante, stabilité élevée | Peu de tensioactif actif | Augmenter la concentration (dans les limites de la formule) ou changer de base |
| Résultats dispersés (CV élevé) | Méthode ou opérateur mal maîtrisés | Vérifier le matériel, l'eau et la température avant de conclure |
| Mousse conforme mais nettoyage insuffisant | Mousse non liée à l'efficacité | Ne pas conclure sur la mousse ; revoir la formule pour le nettoyage |
| Mousse élevée, nettoyage élevé | Résultat favorable | Confirmer par trois répétitions indépendantes et une lecture de dureté |

---

