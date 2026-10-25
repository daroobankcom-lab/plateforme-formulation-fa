# Méthode de fabrication : température, cisaillement, refroidissement

[@SCREEN: Trois images côte à côte — une cuve à double enveloppe avec ancre, un rotor-stator en fonctionnement, une courbe de refroidissement avec un palier de cristallisation.]

## Ouverture : un procédé est une suite de décisions, pas une suite de gestes

Nous avons produit un tableau de formule, un bilan qui ferme, une feuille de pesée vérifiable. Nous abordons maintenant le moment où la matière change d'état : les poudres se dispersent, les cristaux fondent, les phases se mélangent, les gouttes se forment, puis le produit se refroidit et se structure.

Cette partie traite de quatre grandeurs qui gouvernent presque tout : la température, le temps, le cisaillement et l'ordre des opérations. Nous verrons que chacune a un mode d'action identifiable, une fenêtre d'usage, et des conséquences mesurables lorsqu'elle sort de sa fenêtre.

L'objectif n'est pas d'apprendre des recettes, mais de comprendre pourquoi une recette fonctionne, afin de pouvoir la corriger quand une matière première change, quand un équipement est remplacé, ou quand un lot se comporte différemment des précédents.

## 1. Les opérations unitaires d'une fabrication cosmétique

### 1.1 La liste de référence

Une fabrication cosmétique se décompose en opérations unitaires, chacune avec un objectif physique clair.

La pesée transforme une composition en masses. La dispersion introduit une poudre dans un liquide. La dissolution fait passer un solide en solution. La fusion fait passer un solide en liquide. Le chauffage amène une phase à température. L'émulsification crée une dispersion de gouttes. L'homogénéisation réduit la taille des gouttes. Le refroidissement ramène le produit à température d'usage et déclenche la structuration. L'ajustement corrige le pH ou la viscosité. Le dégazage retire l'air occlus. Le conditionnement transfère le produit dans son récipient.

| Opération | Objectif physique | Grandeur de contrôle |
|---|---|---|
| Dispersion | Séparer les agrégats | Absence de grains, turbidité |
| Fusion | Passer de solide à liquide | Température, limpidité |
| Émulsification | Créer des gouttes | Taille de goutte, aspect |
| Homogénéisation | Réduire la taille | Taille de goutte, viscosité |
| Refroidissement | Structurer | Température, rhéologie |
| Dégazage | Retirer l'air | Masse volumique, aspect |

### 1.2 Pourquoi cette décomposition est utile

Décomposer permet de localiser un défaut. Un produit granuleux signale un défaut de dispersion ou d'hydratation. Un produit trop fluide peut signaler un excès de cisaillement, une température trop élevée, ou une erreur de pH. Une émulsion qui se sépare après refroidissement signale un défaut de cinétique de refroidissement ou un défaut de formulation.

Sans décomposition, le diagnostic reste global et l'on corrige au hasard. Avec décomposition, on sait à quelle étape chercher et quelle grandeur mesurer.

## 2. Chauffage : combien d'énergie, combien de temps

### 2.1 Le calcul de l'énergie

L'énergie nécessaire pour élever la température d'une masse m de capacité thermique massique cp d'une différence ΔT est : Q = m · cp · ΔT.

Prenons 500 g d'une phase aqueuse et huileuse combinée, de capacité thermique massique moyenne 2,5 kJ·kg⁻¹·K⁻¹, à chauffer de 20 °C à 75 °C. La différence est de 55 K. Q = 0,5 × 2,5 × 55 = 68,75 kJ.

Si la puissance utile de chauffe est de 300 W, soit 0,3 kJ·s⁻¹, la durée théorique est de 68,75 / 0,3 = 229 s, soit environ 3,8 minutes. La durée réelle est toujours supérieure, car une partie de l'énergie est perdue vers l'ambiance et parce que la cuve elle-même doit être chauffée.

### 2.2 Le rôle de la cuve

Une cuve en acier inoxydable de 2 kg, de capacité thermique massique 0,5 kJ·kg⁻¹·K⁻¹, absorbe 2 × 0,5 × 55 = 55 kJ, soit presque autant que le produit. C'est une des raisons pour lesquelles un petit lot chauffe plus lentement qu'on ne l'attend : la masse morte de l'équipement est du même ordre que la masse utile.

Ce constat a une conséquence pratique : à petite échelle, préchauffer la cuve à l'eau chaude avant d'introduire le produit fait gagner un temps considérable et rend les cinétiques plus reproductibles.

| Élément | Masse | cp (kJ·kg⁻¹·K⁻¹) | Énergie pour 55 K |
|---|---|---|---|
| Produit | 0,5 kg | 2,5 | 68,75 kJ |
| Cuve inox | 2,0 kg | 0,5 | 55,0 kJ |
| Mobile | 0,3 kg | 0,5 | 8,25 kJ |
| **Total** | | | **132,0 kJ** |

### 2.3 Chauffage par conduction ou par vapeur

Trois modes coexistent : la double enveloppe à eau chaude, la double enveloppe à vapeur, et le chauffage direct par résistance plongeante. Le premier est le plus doux et le plus contrôlable ; le second est le plus rapide mais expose à des points chauds locaux, redoutables pour les émulsifiants sensibles. Le troisième crée une zone de température très élevée au contact de la résistance, ce qui peut dégrader localement les matières.

La règle est simple : plus la matière est sensible, plus le gradient thermique entre la paroi et le produit doit être faible. Un écart de 5 à 10 K entre la paroi et le produit est considéré comme doux ; un écart de 40 K est agressif.

## 3. Pourquoi chauffer les phases avant l'émulsification

### 3.1 Faire fondre la phase grasse

Les alcools gras, les cires et certains émulsifiants sont solides à température ambiante. Ils doivent être fondus pour être dispersés de façon homogène. Chauffer au-dessus de leur point de fusion, avec une marge de 5 à 10 K, garantit une phase huileuse limpide, sans cristaux résiduels.

Un cristal non fondu qui subsiste au moment de l'émulsification produit un grain dur, visible au toucher. Ce défaut est irréversible : il ne disparaît pas lors du refroidissement.

### 3.2 Favoriser la formation de la phase lamellaire

De nombreux émulsifiants forment, au contact de l'eau et au-dessus de leur température de transition de phase, une phase lamellaire gonflée. Cette phase est le réservoir du film interfacial et la source de la stabilité. Elle se forme dans une fenêtre de température qui dépend de l'émulsifiant et de la composition.

Travailler en dessous de cette fenêtre donne un film interfacial incomplet et une émulsion grossière. Travailler au-dessus dégrade les matières thermosensibles. La fenêtre se détermine par observation : aspect de la phase, viscosité, comportement au refroidissement.

### 3.3 Homogénéiser les viscosités

Deux phases de viscosités très différentes se mélangent mal. L'eau à 75 °C a une viscosité d'environ 0,38 mPa·s, contre 1,00 mPa·s à 20 °C. Une huile de viscosité 60 mPa·s à 20 °C tombe à environ 15 mPa·s à 75 °C. Le rapport de viscosités se resserre, ce qui facilite la dispersion.

### 3.4 Les limites du chauffage

Chauffer n'est pas neutre. Trois risques existent : la dégradation thermique des actifs, l'évaporation des composés volatils, et l'oxydation accélérée des corps gras insaturés. Chaque degré supplémentaire accélère les réactions d'un facteur qui suit approximativement la loi d'Arrhenius : une augmentation de 10 K multiplie souvent la vitesse par 2 à 3.

| Matière | Température de fusion indicative | Marge de travail |
|---|---|---|
| Acide stéarique | 69 °C | + 5 K |
| Alcool cétylique | 49 °C | + 5 K |
| Alcool stéarylique | 58 °C | + 5 K |
| Beurre de karité | 32 – 35 °C | + 5 K |
| Cire d'abeille | 62 – 65 °C | + 5 K |

Ces valeurs sont des ordres de grandeur : le point de fusion dépend de la pureté et du mélange. Un mélange d'alcools gras fond souvent plus bas que le composé majoritaire pur.

## 4. Émulsification : deux mécanismes qu'il faut savoir distinguer

### 4.1 La dispersion par forte agitation

Le premier mécanisme consiste à fragmenter une phase dans l'autre par apport d'énergie mécanique. Les gouttes se déforment sous l'effet de la contrainte, puis se rompent lorsque la déformation dépasse un seuil. La taille finale résulte d'un équilibre entre fragmentation et coalescence.

Ce mécanisme domine dans les procédés à rotor-stator et dans les homogénéisateurs haute pression. Il produit des gouttes de quelques dixièmes à quelques micromètres, et sa performance dépend fortement de l'énergie spécifique apportée.

### 4.2 L'inversion de phase

Le second mécanisme utilise un changement de conditions pour provoquer une inversion : on prépare d'abord une émulsion eau-dans-huile, puis on ajoute de l'eau jusqu'à obtenir une émulsion huile-dans-eau. L'inversion crée une structure très fine, souvent plus fine que la dispersion directe, avec une consommation d'énergie plus faible.

Ce mécanisme est utilisé dans les procédés dits à inversion de phase, où la température et la vitesse d'ajout d'eau sont les paramètres critiques. Il est plus difficile à maîtriser, mais il donne des textures difficiles à obtenir autrement.

| Critère | Dispersion directe | Inversion de phase |
|---|---|---|
| Énergie | Élevée | Modérée |
| Taille de goutte | 1 – 5 µm | 0,5 – 2 µm |
| Robustesse | Bonne | Sensible au protocole |
| Équipement | Rotor-stator | Ancre + ajout contrôlé |

### 4.3 La place du tensioactif

Dans les deux mécanismes, le tensioactif joue deux rôles : il abaisse la tension interfaciale, ce qui facilite la fragmentation, et il stabilise les gouttes formées en créant une barrière. Un tensioactif insuffisant donne des gouttes grosses et une coalescence rapide ; un tensioactif en excès peut créer des structures liquides cristallines qui augmentent la viscosité de façon imprévue.

La concentration optimale n'est pas la concentration maximale. Elle se situe souvent près de la concentration micellaire critique ou de la concentration de saturation de l'interface, et au-delà, l'excès ne sert plus à stabiliser.

## 5. Cisaillement : la grandeur mal comprise

### 5.1 Les trois grandeurs à ne pas confondre

La vitesse de rotation, en tours par minute, décrit la machine. La vitesse en bout de pale, en mètres par seconde, décrit le mouvement du point le plus rapide du mobile : v = π · D · N, avec D le diamètre du mobile et N la fréquence de rotation en tours par seconde. Le taux de cisaillement, en s⁻¹, décrit le gradient de vitesse dans le fluide : γ ≈ v / e, où e est l'épaisseur de la zone cisaillée.

Confondre ces trois grandeurs est la source la plus fréquente d'échec de transfert d'échelle.

### 5.2 Exemple chiffré

Un mobile de 40 mm tournant à 600 tr·min⁻¹, soit 10 tr·s⁻¹ : v = π × 0,040 × 10 = 1,26 m·s⁻¹.

Un mobile de 100 mm tournant à 600 tr·min⁻¹ : v = π × 0,100 × 10 = 3,14 m·s⁻¹.

Le second tourne à la même vitesse de rotation, mais son bout de pale va 2,5 fois plus vite. Le cisaillement maximal est donc 2,5 fois plus élevé, à géométrie comparable. Un polymère qui supportait le premier ne supportera peut-être pas le second.

### 5.3 Ce que le cisaillement fait aux polymères

Les polymères de haute masse molaire sont dégradés par cisaillement : leurs chaînes se rompent, la masse molaire moyenne diminue, la viscosité chute. Le phénomène est irréversible.

Un exemple typique : une solution de polymère à 0,6 % présentant une viscosité de 18 000 mPa·s après une agitation douce à 300 tr·min⁻¹, et de 9 000 mPa·s après vingt minutes à 1 500 tr·min⁻¹ avec un mobile de grand diamètre. La perte de 50 % n'est pas due à une erreur de pesée : elle est due à la rupture des chaînes.

| Condition | Vitesse (tr·min⁻¹) | Durée (min) | Viscosité (mPa·s) |
|---|---|---|---|
| Agitation douce | 300 | 20 | 18 000 |
| Agitation forte | 1 500 | 5 | 14 500 |
| Agitation forte | 1 500 | 20 | 9 000 |

### 5.4 Ce que le cisaillement fait aux émulsions

Sur une émulsion, l'effet est inverse : le cisaillement réduit la taille des gouttes, ce qui augmente la viscosité et améliore la finesse. Mais un cisaillement excessif peut aussi provoquer une coalescence par surchauffe locale ou par désorption du tensioactif.

Il existe donc un optimum, et non un maximum. L'optimum se trouve en suivant la taille de goutte ou la viscosité en fonction de l'énergie apportée : la courbe se stabilise à un moment, et au-delà, elle se dégrade ou n'évolue plus.

### 5.5 La puissance dissipée

La puissance dissipée par un mobile en régime turbulent s'écrit P = Np · ρ · N³ · D⁵, avec Np le nombre de puissance, caractéristique du mobile. Pour un mobile de type turbine à pales droites, Np vaut typiquement autour de 5.

Avec ρ = 1 000 kg·m⁻³, N = 10 s⁻¹ et D = 0,100 m : P = 5 × 1 000 × 1 000 × 10⁻⁵ = 50 W. Pour un volume de 5 L, la puissance spécifique est de 10 kW·m⁻³.

Avec D = 0,040 m, à la même vitesse : P = 5 × 1 000 × 1 000 × 1,024 × 10⁻⁷ = 0,512 W. Pour 0,25 L, la puissance spécifique est de 2,05 kW·m⁻³.

L'écart est d'un facteur 5 : le bécher est, en puissance spécifique, plus intensément mélangé que la cuve pilote à vitesse de rotation égale. C'est pourquoi conserver la vitesse de rotation ne conserve rien d'utile.

### 5.6 Les trois règles de changement d'échelle

Trois règles classiques existent, et elles ne peuvent pas être satisfaites simultanément.

Première règle, vitesse en bout de pale constante : N₂ = N₁ × D₁ / D₂. Elle conserve le cisaillement maximal.

Deuxième règle, puissance spécifique constante : N₂ = N₁ × (D₁ / D₂)^(2/3). Elle conserve l'énergie apportée par unité de volume.

Troisième règle, temps de mélange constant : elle conduit à une dépendance différente, souvent plus sévère.

| Règle | Exposant sur D | Ce qui est conservé | Usage |
|---|---|---|---|
| Vitesse en bout de pale | 1 | Cisaillement maximal | Dispersion, émulsification |
| Puissance spécifique | 2/3 | Énergie volumique | Mélange de liquides |
| Temps de mélange | ~0 | Cinétique de mélange | Réactions lentes |

Le choix dépend du phénomène limitant. Pour une émulsion, la vitesse en bout de pale est un point de départ raisonnable. Pour une dissolution lente, la puissance spécifique est plus pertinente.

### 5.7 Application numérique

Un mobile de 40 mm à 600 tr·min⁻¹ au laboratoire. Passage à un mobile de 100 mm.

Vitesse en bout de pale constante : N₂ = 600 × 40 / 100 = 240 tr·min⁻¹. La vitesse en bout de pale est alors π × 0,100 × 4 = 1,26 m·s⁻¹, identique.

Puissance spécifique constante : N₂ = 600 × (40 / 100)^(2/3) = 600 × 0,543 = 326 tr·min⁻¹. La vitesse en bout de pale devient 1,71 m·s⁻¹, soit 36 % de plus que la valeur de laboratoire.

Les deux règles donnent des vitesses différentes de 36 %. Le choix doit être justifié par le phénomène que l'on cherche à reproduire, et validé par une mesure.

## 6. Mélange : ce que fait vraiment un agitateur

### 6.1 Le régime d'écoulement

Le nombre de Reynolds d'agitation s'écrit Re = ρ · N · D² / µ. En dessous d'environ 10, l'écoulement est laminaire ; au-delà de quelques milliers, il est turbulent.

Avec ρ = 1 000 kg·m⁻³, N = 10 s⁻¹, D = 0,1 m et µ = 1 Pa·s, Re = 1 000 × 10 × 0,01 / 1 = 100. Le régime est intermédiaire : ni franchement laminaire, ni turbulent. C'est le régime de nombreuses émulsions épaisses, et c'est le plus difficile à modéliser.

Conséquence : dans ce régime, augmenter la vitesse n'augmente pas la turbulence de façon simple, et le mélange peut rester hétérogène malgré une agitation intense en apparence.

### 6.2 Le vortex et l'air incorporé

À forte vitesse, un mobile central crée un vortex en surface, qui aspire de l'air. L'air incorporé produit une mousse, une baisse apparente de densité, et une instabilité à moyen terme. Trois solutions existent : décaler le mobile de l'axe, ajouter des contre-pales, ou réduire la vitesse et allonger la durée.

L'air incorporé est souvent invisible à la fabrication et visible après quelques jours, sous forme de bulles fines ou d'un aspect mousseux. Un contrôle de masse volumique en fin de fabrication permet de le détecter.

### 6.3 La position du mobile

Un mobile placé trop haut ne mélange que la surface ; placé trop bas, il crée une zone morte au-dessus. La règle empirique est de placer le mobile au tiers inférieur de la hauteur de liquide, avec un diamètre compris entre le tiers et la moitié du diamètre de la cuve.

Ces règles sont des points de départ. Dans une cuve sans contre-pales, un mobile central tourne avec le liquide, qui tourne en bloc : le mélange devient très inefficace malgré une agitation visible.

## 7. Refroidissement : l'étape qui structure le produit

### 7.1 Ce qui se passe pendant le refroidissement

Pendant le refroidissement, trois phénomènes se produisent simultanément. L'émulsifiant cristallise et forme un réseau de cristaux liquides qui emprisonne l'huile. La phase huileuse se solidifie partiellement. La viscosité augmente fortement, ce qui réduit le mélange et peut créer des hétérogénéités.

Le produit fini se structure donc pendant cette étape. Un refroidissement trop rapide fige une structure désordonnée ; un refroidissement trop lent laisse le temps à la coalescence de progresser.

### 7.2 Le calcul de la vitesse de refroidissement

Une vitesse de 1,5 K·min⁻¹ de 75 à 25 °C représente 50 K, soit environ 33 minutes. Une vitesse de 4 K·min⁻¹ réduit cette durée à 12,5 minutes.

La vitesse réelle n'est pas constante : elle est maximale lorsque l'écart de température avec le fluide caloporteur est grand, et elle ralentit à l'approche de la cible. C'est pourquoi il faut vérifier le profil, pas seulement la durée totale.

| Vitesse | Durée pour 50 K | Effet observé |
|---|---|---|
| 0,5 K·min⁻¹ | 100 min | Structure homogène, risque de coalescence |
| 1,5 K·min⁻¹ | 33 min | Compromis courant |
| 4,0 K·min⁻¹ | 12,5 min | Risque de structure irrégulière |
| > 8 K·min⁻¹ | < 6 min | Fort risque de grains et de fissures |

### 7.3 Le palier de cristallisation

Lorsqu'un corps gras cristallise, il libère de la chaleur latente. La courbe de température présente alors un ralentissement, voire un plateau. Ce palier est une information : il indique la température à laquelle la structure se met en place.

Négliger ce palier conduit à une erreur d'appréciation : le produit peut sembler refroidi alors qu'il est encore en cours de cristallisation. Le contrôle doit donc suivre la température réelle du produit, et non la température de la double enveloppe.

### 7.4 Refroidir en agitant, ou sans agiter

Il faut agiter pendant le refroidissement, mais modérément. Agiter trop fort à ce stade dégrade la structure naissante et incorpore de l'air ; ne pas agiter crée un gradient thermique et des hétérogénéités.

La règle pratique est de réduire la vitesse d'agitation progressivement, en suivant la montée de viscosité, de manière à maintenir un mouvement sans cisailler excessivement.

## 8. Matières sensibles : le bon moment et la bonne température

### 8.1 Trois familles

Les matières thermosensibles, qui se dégradent au-dessus d'une température seuil : certains actifs, certaines vitamines, certains enzymes.

Les matières volatiles, qui s'évaporent : les parfums, les alcools légers, certains solvants.

Les matières sensibles au pH ou à l'oxygène, qui doivent être introduites à l'abri de l'air ou dans une plage de pH étroite.

### 8.2 La règle d'introduction

La règle est de les introduire le plus tard possible, à la température la plus basse compatible avec leur dispersion, et après les étapes qui les dégraderaient. En pratique, cela signifie refroidir sous 40 °C avant d'ajouter parfum, conservateur et actifs thermosensibles.

| Famille | Température d'introduction indicative | Précautions |
|---|---|---|
| Parfum | < 35 – 40 °C | Ajout sous agitation douce |
| Conservateur | < 40 °C | Vérifier le pH avant |
| Vitamines | < 35 °C | À l'abri de l'air |
| Enzymes | < 30 °C | Pas de cisaillement fort |
| Acides libres | < 40 °C | Contrôle de pH après |

### 8.3 L'erreur d'ordre la plus fréquente

L'erreur la plus fréquente n'est pas une erreur de température, mais une erreur d'ordre : introduire le conservateur avant l'ajustement de pH. Un conservateur dont la forme active dépend du pH est alors réparti dans une matrice dont le pH final n'est pas encore atteint, et l'opérateur ajuste ensuite le pH sans se demander si la forme active a changé.

La règle est donc : ajuster le pH, puis introduire le conservateur, puis contrôler le pH final.

## 9. Vide et dégazage : un réglage souvent négligé

### 9.1 Pourquoi l'air pose problème

L'air occlus produit quatre effets. Il réduit la densité apparente, ce qui fausse le calcul du poids net. Il crée des bulles visibles, qui sont un défaut d'aspect. Il accélère l'oxydation, parce que l'oxygène est en contact direct avec les corps gras. Enfin il modifie la rhéologie, en introduisant des inhomogénéités qui rendent les mesures moins reproductibles.

### 9.2 Les moyens de réduction

Trois moyens existent. La réduction de la vitesse d'agitation, qui limite l'aspiration d'air. Le travail sous vide partiel, qui abaisse la pression partielle et favorise la remontée des bulles. Le repos avant conditionnement, qui laisse les bulles remonter par flottation.

| Moyen | Efficacité | Limite |
|---|---|---|
| Vitesse réduite | Bonne en prévention | Allonge la durée |
| Vide partiel | Très bonne | Équipement spécifique |
| Repos | Moyenne | Nécessite du temps et un froid suffisant |

### 9.3 Le contrôle de la densité comme indicateur

Une densité mesurée inférieure de 2 % à la valeur attendue, sur un produit dont la formule est inchangée, signale presque toujours de l'air occlus. C'est un contrôle simple, rapide, et souvent absent des procédures.

## 10. Trois schémas d'ordre des opérations

### 10.1 Schéma classique en deux phases chaudes

On prépare séparément une phase aqueuse et une phase huileuse, on les chauffe, on introduit la phase huileuse dans la phase aqueuse sous agitation, on maintient à température, puis on refroidit. Ce schéma convient aux émulsions H/E simples.

### 10.2 Schéma par ajout de la phase interne progressif

On place la phase externe dans la cuve, puis on ajoute la phase interne en filet, sous agitation. Ce schéma donne souvent des gouttes plus fines et plus régulières, parce que chaque portion ajoutée est dispersée dans un excès de phase externe. Il exige une agitation constante et une vitesse d'ajout contrôlée.

### 10.3 Schéma par inversion

On prépare une émulsion eau-dans-huile, puis on ajoute de l'eau jusqu'à l'inversion. Ce schéma donne des structures très fines, mais il est sensible à la vitesse d'ajout et à la température.

| Schéma | Avantage | Risque |
|---|---|---|
| Deux phases chaudes | Simple, robuste | Gouttes moyennes |
| Ajout progressif | Gouttes fines | Durée d'ajout critique |
| Inversion | Structure très fine | Sensible au protocole |

### 10.4 Le choix ne se fait pas au laboratoire seul

Un schéma qui fonctionne en bécher n'est pas toujours transposable. L'ajout progressif en filet suppose un opérateur disponible pendant toute la durée, ce qui est rare sur une ligne de production. L'inversion suppose un contrôle précis du débit, ce qui suppose une pompe et non une main humaine.

Le procédé se conçoit donc en tenant compte de l'équipement réel, pas seulement de la performance au laboratoire.

## 11. Contrôles en cours de procédé

### 11.1 À quoi servent-ils

Un contrôle en cours de procédé vérifie un paramètre avant que l'étape suivante ne fige le défaut. Il permet une correction, alors qu'un contrôle final ne permet qu'un constat.

### 11.2 Les six contrôles les plus utiles

| Étape | Contrôle | Critère type | Action si hors critère |
|---|---|---|---|
| Après dispersion | Absence de grains | Observation sur lame | Prolonger l'agitation |
| Après fusion | Limpidité | Observation | Réchauffer |
| Après émulsification | Aspect | Homogène, brillant | Rehomogénéiser |
| Après refroidissement | Viscosité | Plage définie | Ajuster ou arrêter |
| Après ajustement | pH | Plage définie | Corriger |
| Avant conditionnement | Densité | Plage définie | Dégazer |

### 11.3 La question du prélèvement en cours de procédé

Un prélèvement en cours de procédé doit être refroidi à la température de mesure avant analyse, sinon la valeur obtenue n'est pas comparable à la spécification. Une viscosité mesurée à 60 °C n'a aucune signification par rapport à une spécification établie à 25 °C.

## 12. Écrire un protocole : neuf rubriques

### 12.1 La structure

Un protocole se compose de neuf rubriques : l'objet, le domaine d'application, les matières et leur statut, les équipements, la préparation, le déroulé étape par étape, les contrôles, les critères d'acceptation, et les enregistrements.

### 12.2 Le déroulé étape par étape

Chaque étape comporte quatre éléments : le numéro, l'action, les conditions, et le critère de fin. Une étape sans condition n'est pas applicable ; une étape sans critère de fin n'est pas vérifiable.

| Rubrique | Contenu | Erreur si absente |
|---|---|---|
| Objet | Ce que décrit le document | Document ambigu |
| Matières | Codes, statut, teneurs | Matière non contrôlée |
| Équipements | Type, capacité, mobile | Paramètres non transposables |
| Déroulé | Actions, conditions, critères | Non-reproductibilité |
| Contrôles | Points, méthodes, fréquences | Défaut non détecté |
| Critères | Valeurs et tolérances | Acceptation arbitraire |
| Enregistrements | Formulaires, durées | Perte de traçabilité |

### 12.3 Le piège du vocabulaire

« Chauffer jusqu'à 75 °C » peut signifier « jusqu'à ce que la consigne soit 75 °C » ou « jusqu'à ce que le produit soit à 75 °C ». La différence est de plusieurs minutes, et parfois de plusieurs degrés.

« Mélanger jusqu'à homogénéité » ne définit pas l'homogénéité. Un protocole professionnel écrit : « agiter à 400 tr·min⁻¹ pendant 10 minutes minimum, puis contrôler l'absence de grains sur lame ».

## 13. Cas guidé 1 : une émulsion granuleuse

### 13.1 Le symptôme

Une crème présente, au toucher, des grains fins perceptibles, et une rugosité visible en lumière rasante. Les mesures de pH et de viscosité sont dans la spécification. Le défaut apparaît sur trois lots consécutifs.

### 13.2 Les hypothèses

Première hypothèse : fusion incomplète de l'alcool gras. Deuxième : émulsification à une température trop basse par rapport à la fenêtre de l'émulsifiant. Troisième : refroidissement trop rapide. Quatrième : cristallisation de l'émulsifiant dans une forme polymorphique différente.

### 13.3 Les essais discriminants

On chauffe une petite quantité de produit à 80 °C : si les grains disparaissent, il s'agit d'une phase solide fondue, donc d'un problème de fusion ou de cristallisation. On refait un lot en augmentant la température d'émulsification de 5 K : si le défaut disparaît, la fenêtre de température était en cause. On refait un lot en refroidissant à 1 K·min⁻¹ au lieu de 3 : si le défaut persiste, le refroidissement n'est pas la cause principale.

| Essai | Résultat observé | Interprétation |
|---|---|---|
| Fusion à 80 °C | Grains disparaissent | Phase solide en cause |
| Émulsification à + 5 K | Défaut réduit | Fenêtre thermique |
| Refroidissement lent | Défaut inchangé | Cinétique non causale |
| Maintien 20 min à 75 °C | Défaut supprimé | Maturation insuffisante |

### 13.4 La conclusion

Le maintien à température après émulsification était trop court. L'émulsifiant n'avait pas eu le temps de s'organiser à l'interface, et la cristallisation ultérieure produisait des cristaux grossiers. L'ajout d'une étape de maintien de 20 minutes à 75 °C a supprimé le défaut.

La leçon est importante : l'émulsification ne se termine pas à la fin du versement. Le système a besoin d'un temps de maturation pour que l'interface s'organise.

## 14. Cas guidé 2 : une émulsion qui « huile » après un refroidissement rapide

### 14.1 Le symptôme

Une crème présente, après 48 heures, un film huileux en surface et une sensation de gras. La séparation reste limitée, mais elle progresse sur deux semaines.

### 14.2 L'analyse

Un refroidissement trop rapide provoque une cristallisation désordonnée de l'émulsifiant, qui ne forme pas un film interfacial continu. Une partie de l'huile n'est plus stabilisée et migre vers la surface.

Un deuxième mécanisme possible est la surfusion : la phase huileuse reste liquide en dessous de son point de fusion, puis cristallise brutalement, en expulsant l'huile liquide.

| Paramètre | Valeur « rapide » | Valeur « lente » | Effet |
|---|---|---|---|
| Vitesse de refroidissement | 4 K·min⁻¹ | 1,5 K·min⁻¹ | Cristallisation |
| Agitation pendant refroidissement | 800 tr·min⁻¹ | 300 tr·min⁻¹ | Structure |
| Maintien à 40 °C | Aucun | 15 min | Organisation du film |

### 14.3 Le protocole corrigé

Refroidir à 1,5 K·min⁻¹ sous agitation réduite à 300 tr·min⁻¹, avec un palier de 15 minutes à 40 °C, puis poursuivre jusqu'à 25 °C. Le palier permet à la structure de s'organiser avant que la viscosité ne devienne trop élevée pour le mélange.

## 15. Cas guidé 3 : une viscosité qui chute après homogénéisation

### 15.1 Le symptôme

Une formulation gélifiée présente une viscosité de 22 000 mPa·s après fabrication. Après un passage supplémentaire de cinq minutes au rotor-stator, elle tombe à 11 000 mPa·s. Le pH est inchangé, la teneur en polymère est conforme.

### 15.2 L'analyse

Deux mécanismes sont possibles : la dégradation mécanique des chaînes de polymère, ou la rupture d'un réseau structurant par cisaillement. Le premier est irréversible, le second peut être partiellement réversible au repos.

L'essai discriminant consiste à laisser reposer l'échantillon 24 heures puis à remesurer. Si la viscosité remonte partiellement, il s'agit d'une rupture de réseau réversible. Si elle reste basse, il s'agit d'une dégradation.

| Essai | Résultat | Interprétation |
|---|---|---|
| Repos 24 h | 11 500 mPa·s | Réversibilité partielle |
| Nouvelle homogénéisation | 9 800 mPa·s | Effet cumulatif |
| Mesure de masse molaire | Diminution | Dégradation des chaînes |

### 15.3 La correction

La correction consiste à limiter l'énergie apportée : réduire la durée d'homogénéisation, réduire la vitesse, et introduire le polymère après l'étape d'homogénéisation lorsque la formule le permet. Le point clé est de définir l'énergie spécifique maximale admissible, et d'en faire un paramètre de procédé suivi.

## 16. Mesurer la température : trois pièges

### 16.1 La sonde ne mesure pas le produit

Une sonde de double enveloppe mesure la température du fluide caloporteur, pas celle du produit. Un écart de 10 à 20 K peut exister pendant la montée en température, et se réduire à zéro à l'équilibre. Utiliser la température de la double enveloppe comme critère de fin de chauffe est donc une erreur fréquente.

### 16.2 Le temps de réponse

Une sonde a un temps de réponse, souvent de quelques secondes à quelques dizaines de secondes selon sa gaine. Une montée rapide en température est donc lue avec un retard. Ce retard n'a pas d'importance à l'équilibre, mais il en a pendant les phases transitoires.

### 16.3 La position de la sonde

Une sonde placée près de la paroi lit une température plus élevée que la moyenne ; une sonde placée dans une zone morte lit une température plus basse. La position doit être définie dans le protocole, et non laissée à l'appréciation de l'opérateur.

| Piège | Effet | Correction |
|---|---|---|
| Lire la double enveloppe | Sous-estimation de l'écart | Sonde dans le produit |
| Ignorer le temps de réponse | Fin de chauffe anticipée | Attente de stabilisation |
| Sonde en zone morte | Lecture non représentative | Position définie |
| Sonde non étalonnée | Biais systématique | Étalonnage périodique |

## 17. Fenêtre de procédé et robustesse

### 17.1 La notion de fenêtre

Une fenêtre de procédé définit, pour chaque paramètre, une plage dans laquelle le produit reste conforme. Une fenêtre n'est pas une valeur cible avec une tolérance arbitraire : elle se mesure, par des essais aux bornes.

### 17.2 Le plan minimal

Pour un procédé à trois paramètres — température d'émulsification, vitesse d'agitation, vitesse de refroidissement — un plan aux bornes demande huit essais. Ces essais sont coûteux, mais ils évitent une surprise industrielle.

| Paramètre | Borne basse | Borne haute | Effet observé |
|---|---|---|---|
| Température d'émulsification | 70 °C | 80 °C | Finesse |
| Vitesse d'agitation | 300 tr·min⁻¹ | 800 tr·min⁻¹ | Taille de goutte |
| Vitesse de refroidissement | 1 K·min⁻¹ | 4 K·min⁻¹ | Structure |

### 17.3 La notion de paramètre critique

Un paramètre est critique lorsqu'une variation dans sa plage d'usage modifie un attribut critique du produit. Tous les paramètres ne sont pas critiques, et le travail consiste précisément à identifier ceux qui le sont. Un procédé dont tous les paramètres sont déclarés critiques est un procédé ingérable ; un procédé dont aucun ne l'est est un procédé non maîtrisé.

## 18. Neuf pièges fréquents

1. Conserver la vitesse de rotation lors d'un changement d'échelle.
2. Confondre vitesse de rotation et vitesse en bout de pale.
3. Confondre température de double enveloppe et température de produit.
4. Introduire le conservateur avant l'ajustement de pH.
5. Refroidir trop vite une émulsion structurée par cristaux liquides.
6. Homogénéiser trop longtemps un produit contenant un polymère de haute masse molaire.
7. Négliger le temps de maturation après émulsification.
8. Écrire un protocole sans critère de fin d'étape.
9. Mesurer une viscosité sur un échantillon non ramené à la température de référence.

## 19. Nettoyage entre deux produits : une question de procédé, pas de logistique

### 19.1 Pourquoi cela concerne la fabrication

Un changement de produit dans une même cuve introduit un risque de contamination croisée : résidus de parfum, de colorant, ou de conservateur. Ce risque se traite au niveau du procédé de nettoyage, avec des critères de validation.

Dans le domaine cosmétique, la démarche s'appuie sur les principes de l'ISO 22716 et sur une évaluation du risque : deux produits de composition proche, sans allergène ni colorant fort, ne justifient pas le même niveau de nettoyage que deux produits très différents.

### 19.2 Les trois critères d'un nettoyage validé

Le premier est visuel : absence de résidu visible. Le second est chimique : absence de la matière active précédente au seuil défini. Le troisième est microbiologique, lorsque le procédé le requiert.

| Critère | Méthode | Limite type |
|---|---|---|
| Visuel | Inspection sous éclairage défini | Aucun résidu |
| Chimique | Rinçage final analysé | Seuil défini par évaluation |
| Microbiologique | Ecouvillonnage | Selon le produit |

### 19.3 Le lien avec la conception du procédé

Un procédé qui laisse beaucoup de produit sur les parois est plus difficile à nettoyer, et perd du rendement. La conception de la cuve et du mobile a donc un effet direct sur les deux. C'est un exemple où le procédé et la qualité ne se séparent pas.

## 20. Sécurité opérationnelle : quatre points concrets

Le premier est thermique : une phase aqueuse à 75 °C dans une cuve ouverte présente un risque de brûlure. Les équipements de protection et les procédures de manipulation ne sont pas optionnels.

Le deuxième est mécanique : un mobile en rotation ne doit jamais être approché, même à faible vitesse, et le couvercle doit être en place. Les dispositifs de sécurité de la machine ne se neutralisent pas.

Le troisième est chimique : certaines matières premières sont irritantes ou sensibilisantes à l'état concentré, et leur pesée doit se faire avec les protections prévues par la fiche de données de sécurité.

Le quatrième est électrique : dans un environnement humide, les prises et les raccordements doivent être adaptés.

Un protocole de fabrication qui ne mentionne pas ces points est un protocole incomplet, même s'il est techniquement exact.

## 21. Déroulé minuté de la séance

| Temps | Séquence | Contenu | Support |
|---|---|---|---|
| 0 – 5 min | Ouverture | Quatre grandeurs gouvernent le procédé | Image de cuve |
| 5 – 15 min | Opérations unitaires | Liste et objectifs | Tableau des opérations |
| 15 – 27 min | Chauffage | Énergie, cuve, modes | Calcul 68,75 kJ |
| 27 – 40 min | Émulsification | Dispersion et inversion | Tableau comparatif |
| 40 – 55 min | Cisaillement | Vitesse, taux, puissance | Calcul 1,26 / 3,14 m·s⁻¹ |
| 55 – 65 min | Changement d'échelle | Trois règles, exemple 240 / 326 tr·min⁻¹ | Tableau des règles |
| 65 – 72 min | Refroidissement | Vitesse, palier, structure | Courbe de refroidissement |
| 72 – 78 min | Cas pratique | Émulsion granuleuse | Tableau des essais |
| 78 – 80 min | Synthèse | Neuf pièges | |

## 22. Auto-évaluation

**1. Quelle énergie faut-il pour chauffer 500 g de 20 à 75 °C avec cp = 2,5 kJ·kg⁻¹·K⁻¹ ?** 0,5 × 2,5 × 55 = 68,75 kJ.

**2. Pourquoi la cuve ralentit-elle le chauffage d'un petit lot ?** Parce que sa capacité thermique est du même ordre que celle du produit.

**3. Quelle est la vitesse en bout de pale d'un mobile de 100 mm à 600 tr·min⁻¹ ?** π × 0,100 × 10 = 3,14 m·s⁻¹.

**4. Que conserve la règle de la vitesse en bout de pale constante ?** Le cisaillement maximal.

**5. Que donne cette règle pour passer de 40 à 100 mm à 600 tr·min⁻¹ ?** 600 × 40 / 100 = 240 tr·min⁻¹.

**6. Que donne la règle de puissance spécifique constante dans le même cas ?** 600 × (0,4)^(2/3) ≈ 326 tr·min⁻¹.

**7. Pourquoi un cisaillement excessif fait-il chuter la viscosité d'un gel ?** Parce qu'il rompt les chaînes de polymère, ce qui abaisse la masse molaire.

**8. Pourquoi faut-il un temps de maturation après émulsification ?** Pour que l'interface s'organise et que l'émulsifiant forme un film continu.

**9. Quel est l'effet d'un refroidissement trop rapide ?** Une cristallisation désordonnée, un film interfacial discontinu et un risque de relargage d'huile.

**10. Quelle est la température d'introduction des matières volatiles ?** En général sous 35 à 40 °C.

**11. Pourquoi ajuster le pH avant d'introduire le conservateur ?** Parce que la forme active du conservateur dépend du pH.

**12. Quel contrôle simple révèle l'air occlus ?** La mesure de la masse volumique.

**13. Pourquoi la température de double enveloppe n'est-elle pas un critère de fin de chauffe ?** Parce qu'elle diffère de la température du produit pendant le transitoire.

**14. Qu'est-ce qu'un paramètre critique de procédé ?** Un paramètre dont la variation dans sa plage d'usage modifie un attribut critique du produit.

**15. Pourquoi conserver la vitesse de rotation ne conserve-t-il rien d'utile ?** Parce que la vitesse en bout de pale et la puissance spécifique varient avec le diamètre.

## 23. Glossaire

**Cisaillement** : gradient de vitesse dans un fluide en écoulement.
**Émulsification** : dispersion d'une phase liquide dans une autre sous forme de gouttes.
**Homogénéisation** : réduction de la taille des gouttes par apport d'énergie mécanique.
**Inversion de phase** : passage d'une émulsion eau-dans-huile à une émulsion huile-dans-eau, ou l'inverse.
**Maturation** : période de stabilisation de l'interface après émulsification.
**Puissance spécifique** : puissance dissipée par unité de volume, en W·m⁻³.
**Taux de cisaillement** : rapport entre la vitesse et l'épaisseur de la zone cisaillée, en s⁻¹.
**Vitesse en bout de pale** : vitesse du point le plus éloigné de l'axe du mobile, en m·s⁻¹.

## 24. Conclusion et transition

Nous savons maintenant ce que fait chaque opération, quelles grandeurs la gouvernent, et comment les transposer d'une échelle à l'autre sans confondre la vitesse de la machine avec le cisaillement subi par le produit.

Trois idées méritent d'être retenues. D'abord, le procédé structure le produit autant que la formule : la même composition, deux procédés, deux produits. Ensuite, les grandeurs pertinentes ne sont pas celles que l'on règle sur la machine, mais celles que subit la matière. Enfin, un protocole sans critère de fin d'étape n'est pas un protocole, c'est un mode d'emploi approximatif.

La partie 07 change de point de vue : nous allons mesurer le produit fini. Aspect, pH, viscosité, mais aussi les essais dits de stress, qui révèlent en quelques semaines ce qu'une année de vieillissement naturel révélerait lentement.

## Références vérifiées

1. Tadros, T. F. *Emulsion Formation and Stability*, Wiley-VCH, 2013.
2. Holmberg, K.; Jönsson, B.; Kronberg, B.; Lindman, B. *Surfactants and Polymers in Aqueous Solution*, 2e éd., Wiley, 2002.
3. Barel, A. O.; Paye, M.; Maibach, H. I., eds. *Handbook of Cosmetic Science and Technology*, 4e éd., CRC Press, 2014.
4. ISO 22716:2007. Bonnes pratiques de fabrication des cosmétiques.
5. ISO 3219-1:2021 et ISO 3219-2:2021. Rhéologie — viscosimètres rotationnels.
6. Règlement (CE) n° 1223/2009, annexe I, partie A, point 2 : caractéristiques physico-chimiques et stabilité.

## 25. Cas guidé 4 : un lot pilote plus visqueux que le lot de laboratoire

### 25.1 Les faits

Viscosité au laboratoire : 24 000 mPa·s. Viscosité du lot pilote de 5 kg : 31 500 mPa·s, soit + 31 %. La formule est identique, le pH est identique, la teneur en polymère est conforme.

### 25.2 Les quatre causes plausibles

Première cause : l'air occlus, qui augmente la viscosité apparente mesurée sur un produit non dégazé. Deuxième cause : la taille de goutte, plus fine à l'échelle pilote si l'énergie spécifique est supérieure. Troisième cause : la cristallisation, plus lente dans une grande cuve, ce qui laisse une structure différente. Quatrième cause : l'évaporation d'eau pendant la phase chaude, qui concentre légèrement la formule.

### 25.3 L'ordre des vérifications

| Vérification | Résultat | Écart écarté |
|---|---|---|
| Densité du pilote | 0,985 vs 1,01 | Air occlus probable |
| Taille de goutte | 2,1 vs 2,8 µm | Gouttes plus fines |
| Masse du lot | 4 940 g vs 5 000 g | Concentration + 1,2 % |
| Profil de refroidissement | 45 min vs 20 min | Cristallisation différente |

### 25.4 La conclusion

Trois causes additives : air occlus, gouttes plus fines, et concentration légèrement supérieure du fait de l'évaporation. La correction a consisté à dégazer sous vide partiel, à réduire l'énergie spécifique d'homogénéisation, et à couvrir la cuve pendant la phase chaude.

Ce cas illustre le fait que l'écart d'échelle n'est jamais mono-causal. Le rôle du formulateur n'est pas de trouver la cause, mais de quantifier la contribution de chaque cause.

## 26. Le formulaire de comparaison entre deux essais

Comparer deux essais sans grille conduit à comparer des impressions. Une grille de huit critères rend la comparaison exploitable.

| Critère | Méthode | Unité | Verdict |
|---|---|---|---|
| Aspect visuel | Observation sous éclairage défini | Photographie | Identique / différent |
| Couleur | Colorimètre | ΔE | Seuil défini |
| Odeur | Évaluation par deux opérateurs | Échelle | Identique / différent |
| pH | Électrode étalonnée | unités pH | ± 0,1 |
| Viscosité | Rhéomètre, 25 °C | mPa·s | ± 10 % |
| Taille de goutte | Microscopie | µm | ± 20 % |
| Stabilité 4 semaines | 40 °C | Observation | Conforme / non |
| Sensation | Panel entraîné | Échelle | À interpréter |

La dernière ligne mérite une remarque. La sensation ne se mesure pas avec un appareil, mais elle se compare entre deux essais réalisés dans les mêmes conditions, avec un vocabulaire défini. Un panel de deux personnes, entraîné sur un référentiel, donne des informations exploitables ; un avis isolé n'en donne pas.

## 27. Six conversions d'unités du procédé

| Conversion | Facteur | Piège |
|---|---|---|
| tr·min⁻¹ → tr·s⁻¹ | ÷ 60 | Oublier la conversion dans π·D·N |
| tr·min⁻¹ → rad·s⁻¹ | × 0,1047 | Confondre fréquence et pulsation |
| Puissance W → kW | ÷ 1 000 | |
| W·m⁻³ → kW·m⁻³ | ÷ 1 000 | Erreur de trois ordres |
| K·min⁻¹ → K·s⁻¹ | ÷ 60 | |
| mm → m | ÷ 1 000 | Erreur classique sur D |

Le piège de la conversion des tours par minute est le plus coûteux. Une vitesse en bout de pale calculée avec N en tr·min⁻¹ au lieu de tr·s⁻¹ donne une valeur soixante fois trop grande, donc un résultat absurde que l'on identifie facilement. Le piège plus dangereux est le calcul de la puissance, où l'erreur sur D, porté à la puissance cinq, change le résultat d'un facteur 100 000 entre millimètres et mètres.

Un mobile de 100 mm pris en millimètres dans la formule P = Np·ρ·N³·D⁵ donne une puissance 100 000 fois trop grande. Ce type d'erreur se détecte en vérifiant l'ordre de grandeur : une cuve de 5 L ne dissipe pas 5 MW.

## 28. Trois questions à poser à tout nouveau procédé

Première question : quelle grandeur physique limite le résultat ? Tant que cette question n'a pas de réponse, tout réglage est empirique et aucun transfert d'échelle n'est justifiable. Pour une émulsion, c'est souvent la contrainte appliquée aux gouttes. Pour une dispersion de poudre, c'est souvent le temps d'humectation. Pour un gel, c'est souvent l'énergie cumulée.

Deuxième question : quelle est la plage acceptable de cette grandeur ? Une plage se mesure, par des essais aux bornes, et non se suppose. Un procédé dont on ignore la plage ne peut pas être piloté, seulement répété.

Troisième question : comment vérifie-t-on, en cours de fabrication, que l'on est dans la plage ? Sans contrôle en cours de procédé, l'opérateur ne dispose que d'un constat final, trop tardif pour corriger.

Ces trois questions constituent un test de maturité d'un procédé. Un procédé qui y répond peut être transféré. Un procédé qui n'y répond pas peut encore produire, mais il produit sans garantie de répétabilité, et chaque lot est un pari.

## Note finale : le procédé comme mémoire du produit

Un procédé bien écrit conserve la mémoire de ce qui a été essayé : quelles températures ont échoué, quelles vitesses ont donné un grain, quel refroidissement a produit un huilage. Cette mémoire n'est pas dans la tête de l'opérateur, elle est dans le document et dans les données qui l'accompagnent.

C'est pourquoi la partie 08 du programme traite de la documentation et des données. Un procédé sans enregistrement se perd à chaque changement de personne ; un procédé documenté se transmet, se critique et s'améliore. La compétence du formulateur se mesure autant à ce qu'il écrit qu'à ce qu'il obtient.

Trois acquis sont attendus à la fin de cette séance, et ils servent de critères d'évaluation pédagogique.

Le premier est la capacité à calculer, sans aide, une vitesse en bout de pale et une puissance spécifique, et à en déduire ce qui change lors d'un passage d'échelle. Le deuxième est la capacité à expliquer, en trois phrases, pourquoi un refroidissement rapide peut produire une émulsion qui huile. Le troisième est la capacité à réécrire une instruction floue en instruction vérifiable, avec action, conditions et critère de fin.

Ces trois acquis ne sont pas des connaissances isolées : ils se combinent dans la rédaction du mode opératoire, qui est l'exercice pratique de la séance. Un stagiaire qui sait rédiger un mode opératoire lisible par un tiers a compris cette partie ; un stagiaire qui sait seulement citer des températures a mémorisé une recette.
