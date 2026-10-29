# Fondations : interface, phases, HLB et HIPE

**Formation 08 — Partie 01 / 08 · 2 h · 42 pages**

Une crème est un paradoxe bien rangé. Elle contient de l'eau et de l'huile, deux liquides qui refusent de se mélanger, et elle reste pourtant blanche, lisse et stable pendant des mois dans un pot. Ce tour de force n'est pas un mystère : il résulte d'une organisation précise de la matière à l'échelle du micromètre, d'un équilibre entre des forces opposées, et d'un choix de molécules qui se placent exactement là où elles doivent être. Cette partie pose les fondations de toute la formation : que se passe-t-il à l'interface entre l'eau et l'huile, pourquoi une émulsion se défait, comment un tensioactif la maintient, et comment l'équilibre hydrophile-lipophile (HLB) permet de choisir le bon outil.

Le fil conducteur est un trio de produits. Une émulsion huile dans eau (O/W) de type crème légère, une émulsion eau dans huile (W/O) de type beurre ou baume, et une émulsion à phase interne très concentrée (HIPE), qui ressemble à une mousse dense. Les trois utilisent les mêmes principes ; ils ne diffèrent que par la proportion et la répartition des phases. Les matières cités dans le catalogue de la formation sont reprises ici en exemple : le Cetearyl Glucoside associé au Cetearyl Alcohol, le Polyglyceryl-3 Polyricinoleate, et le Magnesium Sulfate. Leur rôle sera précisé dans la partie 02.

Cette partie est théorique, mais elle est écrite pour être utilisée au laboratoire. Chaque notion conduit à une question de formulation : quelle phase est continue, quel tensioactif, à quelle quantité, avec quel procédé ? Les valeurs numériques données sont des ordres de grandeur pédagogiques ou des résultats de la littérature citée en fin de partie ; elles ne remplacent pas les fiches fournisseurs ni les essais de la formulation.

## 1. Une émulsion, deux liquides et une surface

### Définition

Une émulsion est un système dispersé dans lequel un liquide, la phase dispersée (ou interne), forme des gouttelettes au sein d'un second liquide non miscible, la phase continue (ou externe). Les deux liquides ne se mélangent pas spontanément, et la dispersion n'est donc pas stable par nature : elle est un état hors équilibre, qui tend à se défaire. Le travail du formulateur est de ralentir cette tendance jusqu'à une durée compatible avec l'usage et la conservation du produit.

### Une question de surface

L'eau et l'huile se séparent parce qu'il existe entre elles une interface, une surface de contact dont l'énergie est positive. Plus les gouttelettes sont petites, plus la surface totale est grande, et plus l'énergie stockée est importante. Un système qui peut réduire son énergie le fait : les gouttes ont donc naturellement tendance à se regrouper et à diminuer leur surface totale. C'est la force motrice de la séparation de phases.

Ce raisonnement explique pourquoi l'émulsification exige de l'énergie. Pour fabriquer une dispersion fine, il faut créer une surface nouvelle, et donc fournir un travail mécanique (cisaillement, agitation, homogénéisation). Cette énergie est ensuite stockée dans l'interface, où elle attend d'être libérée par la coalescence. Le rôle du tensioactif est précisément d'abaisser l'énergie de cette interface et de la protéger.

### Tableau : les grandeurs qui gouvernent l'interface

| Grandeur | Symbole | Unité usuelle | Effet sur l'émulsion |
|---|---|---|---|
| tension interfaciale | γ (ou σ) | mN/m | plus elle est basse, plus la dispersion est facile à former |
| rayon des gouttes | r | µm | plus il est petit, plus la surface est grande et plus l'énergie est élevée |
| fraction volumique de la phase dispersée | φ | sans unité (ou %) | détermine la densité de contacts entre gouttes |
| viscosité de la phase continue | η | mPa·s | ralentit la migration des gouttes (crémage, sédimentation) |
| charge ou encombrement stérique | — | — | s'oppose au rapprochement des gouttes |

### Trois idées à retenir

La première : une émulsion est toujours un système thermodynamiquement instable, dont on maîtrise la cinétique. La deuxième : toute émulsion se fabrique avec de l'énergie, et la quantité d'énergie détermine la taille des gouttes. La troisième : la stabilité ne dépend pas d'un seul paramètre, mais de la combinaison de la tension interfaciale, de la taille des gouttes, de la viscosité et de la nature de la couche protectrice.

## 2. Tension interfaciale et pression de Laplace

### La tension interfaciale

À l'interface entre deux liquides, les molécules subissent des forces asymétriques : dans chaque phase, elles sont entourées de molécules semblables, mais à l'interface elles sont attirées vers l'intérieur de chaque phase. Il en résulte une tension qui tend à réduire la surface, exprimée en millinewtons par mètre (mN/m). Entre l'eau et une huile pure, la tension interfaciale est élevée, de l'ordre de plusieurs dizaines de mN/m. Un tensioactif la fait baisser, parfois de manière importante.

La valeur exacte dépend de l'huile, de la température, du pH et de la concentration de tensioactif. Elle se mesure par tensiométrie (méthode de l'anneau ou de la lame de Wilhelmy, par exemple). Pour un formulateur, cette mesure est utile : elle renseigne sur l'efficacité d'un tensioactif avant même de fabriquer une émulsion.

### La pression de Laplace

Une goutte sphérique de rayon r, entourée d'une interface de tension γ, est soumise à une surpression intérieure donnée par la loi de Laplace :

ΔP = 2γ / r

Cette relation a une conséquence pratique majeure : plus la goutte est petite, plus la pression interne est forte. Une goutte très fine est donc davantage tendue, et tend à se défaire pour réduire cette tension. Elle explique aussi pourquoi les gouttes fines mûrissent : les petites gouttes se dissolvent et leur matière migre vers les grandes, c'est le mûrissement d'Ostwald (section 7).

### Exemple de calcul

Prenons une goutte de 1 µm de rayon (r = 1 × 10⁻⁶ m) à une tension interfaciale de 10 mN/m (γ = 1 × 10⁻² N/m). La surpression vaut ΔP = 2 × 1 × 10⁻² / 1 × 10⁻⁶ = 2 × 10⁴ Pa, soit environ 0,2 bar. Pour une goutte de 0,1 µm, la même tension donne 2 × 10⁵ Pa, soit dix fois plus. Ce calcul montre pourquoi une émulsion très fine exige un tensioactif efficace et une couche interfaciale robuste.

### Ce qu'il faut retenir

Une tension interfaciale basse facilite la fabrication d'une émulsion fine, mais ne suffit pas à la stabiliser. Un tensioactif peut abaisser la tension et pourtant ne pas former une couche solide. La stabilité dépend aussi de la capacité de la couche à résister à la compression lorsque deux gouttes se rapprochent.

## 3. Les tensioactifs : une molécule à deux faces

### Structure amphiphile

Un tensioactif, ou agent de surface, est une molécule amphiphile : elle comporte une partie hydrophile, qui aime l'eau (tête polaire, ionique ou non), et une partie lipophile, qui aime l'huile (chaîne hydrocarbonée, souvent de 8 à 22 carbones). Cette dualité lui permet de se placer à l'interface, la tête dans l'eau et la queue dans l'huile. Une fois en place, elle abaisse la tension interfaciale et forme une barrière autour de chaque goutte.

### Classes principales

Les tensioactifs se répartissent en quatre classes selon la charge de la tête polaire. Les anioniques portent une charge négative (savons, sulfates, phosphates). Les cationiques portent une charge positive (ammoniums quaternaires, utilisés dans les conditionneurs). Les amphotères ont une charge qui dépend du pH. Les non ioniques ne portent pas de charge : ce sont les esters de polyols, les éthers de polyéthylène glycol, les alkylpolyglucosides (APG), et les esters de glycérol.

Dans les émulsions cosmétiques, les non ioniques dominent, pour des raisons de tolérance cutanée et de stabilité vis-à-vis des électrolytes et du pH. Les alkylpolyglucosides, comme le Cetearyl Glucoside de notre exemple, sont dérivés de sucres et d'alcools gras ; leur tête est un glucose, leur queue un alcool gras.

### La concentration micellaire critique

Au-delà d'une certaine concentration, appelée concentration micellaire critique (CMC), les tensioactifs s'assemblent en micelles dans la phase aqueuse. Avant la CMC, la tension interfaciale baisse avec la concentration ; au-delà, elle reste sensiblement constante. Pour une émulsion, la CMC importe moins que la quantité totale de tensioactif nécessaire pour couvrir toutes les gouttes. Un calcul simple le montre : si la surface totale des gouttes est S et qu'un tensioactif occupe une aire a par molécule à l'interface, il faut au moins N = S / a molécules. Une émulsion fine, à forte fraction interne, nécessite donc une quantité importante de tensioactif, même si la concentration dans l'eau reste faible.

### Tableau : classes de tensioactifs et usage en cosmétique

| Classe | Exemples (génériques) | Usage typique | Remarque |
|---|---|---|---|
| anionique | savons, sulfates d'alkyle | nettoyage, shampoings | sensibilité des peaux, sensibilité aux électrolytes |
| cationique | ammoniums quaternaires | conditionneurs, antistatiques | adsorption sur les fibres |
| amphotère | bétaïnes | shampoings doux | comportement dépendant du pH |
| non ionique | esters de polyols, APG, éthoxylats | émulsions, crèmes, lotions | tolérance élevée, stable aux électrolytes |

### Point de vigilance

Un tensioactif n'est jamais un ingrédient neutre. Il modifie la texture, la perméabilité de la peau, la sensation et la stabilité. Un ester de glycérol à faible HLB peut rendre une crème grasse et fermée ; un alkylpolyglucoside, plus hydrophile, peut donner une lotion légère. Le choix suit le cahier des charges, pas une habitude.

## 4. Émulsion huile dans eau et eau dans huile

### Deux types de base

Une émulsion O/W (huile dans eau) a pour phase continue l'eau et pour phase dispersée l'huile. Elle est légère, se dilue facilement à l'eau et donne une sensation fraîche. Une émulsion W/O (eau dans huile) a l'inverse : l'huile est continue, l'eau est dispersée. Elle est riche, occlusive, et se rince mal à l'eau. Dans le langage courant, on parle de « crème » pour une O/W légère et de « beurre » ou de « baume » pour une W/O.

### La règle de Bancroft

En 1913, Bancroft a formulé une règle empirique : le tensioactif tend à favoriser la formation d'une émulsion dont il est la phase continue. Un tensioactif plutôt soluble dans l'eau stabilise une émulsion O/W, un tensioactif plutôt soluble dans l'huile stabilise une W/O. Cette règle est un point de départ, pas une loi absolue : elle ne prend pas en compte la concentration, la température ni la nature des huiles. Elle reste toutefois un repère utile pour orienter le choix initial.

### Tableau : repères de type d'émulsion

| Caractère | O/W | W/O |
|---|---|---|
| phase continue | eau | huile |
| sensation | légère, fraîche | riche, grasse |
| dilution à l'eau | oui | non (rinçage difficile) |
| tensioactif typique | HLB élevé | HLB faible |
| exemple cosmétique | lotion, crème fluide | beurre, baume |

### Émulsions multiples

Une émulsion multiple (W/O/W ou O/W/O) est une émulsion dans laquelle les gouttelettes contiennent elles-mêmes de plus petites gouttes. Elle est plus complexe à stabiliser, et elle n'est pas le sujet principal de cette partie. Elle est mentionnée ici pour signaler que le type d'émulsion est un choix de structure, pas seulement une question de tensioactif.

## 5. L'équilibre hydrophile-lipophile : l'échelle HLB

### La notion

En 1949, William C. Griffin a proposé un système de classement des tensioactifs non ioniques, fondé sur le rapport entre la partie hydrophile et la partie lipophile de la molécule. Il a attribué à chaque tensioactif un nombre, le HLB (hydrophilic-lipophilic balance), sur une échelle de 0 à 20 pour les non ioniques. Un HLB bas (environ 3 à 6) correspond à un tensioactif plutôt lipophile, favorable aux W/O. Un HLB élevé (environ 8 à 18) correspond à un tensioactif plutôt hydrophile, favorable aux O/W.

Griffin a aussi proposé une formule pour les esters de polyols : HLB = 20 × Mh / M, où Mh est la masse molaire de la partie hydrophile et M la masse molaire totale. Cette formule donne une estimation utile pour les esters de polyols non ioniques. Elle ne s'applique pas telle quelle aux molécules ioniques ou aux systèmes complexes.

### La méthode de Davies

En 1957, Davies a proposé une approche par contributions de groupes : le HLB est calculé comme 7 plus la somme des contributions des groupes hydrophiles, moins la somme des contributions des groupes lipophiles. Cette méthode est plus générale, mais ses valeurs de contribution doivent être prises dans les tables publiées, et elle reste une estimation. Dans la pratique industrielle, le HLB est le plus souvent donné par le fournisseur, et mesuré ou validé en laboratoire par un essai d'émulsification comparatif.

### Une précaution

Le HLB est une propriété du tensioactif, pas de l'émulsion. Il indique une tendance, non une garantie : deux tensioactifs de même HLB peuvent donner des émulsions très différentes si leurs chaînes, leur cristallinité ou leur charge diffèrent. Le HLB oriente le choix ; il ne le termine pas.

### Tableau : fourchettes indicatives de HLB

| Plage de HLB | Usage principal | Exemple de rôle |
|---|---|---|
| 1 à 3 | antimousse, dispersant lipophile | W/O, dispersion de pigments hydrophobes |
| 3 à 6 | émulsionnant W/O | beurres, baumes, émulsions riches |
| 7 à 9 | agent mouillant, dispersant | transition |
| 8 à 18 | émulsionnant O/W | crèmes, lotions |
| 13 à 16 | solubilisant | huiles essentielles dans l'eau |

Ces plages sont des repères pédagogiques, pas des normes. Les valeurs réelles de chaque produit figurent sur la fiche technique du fournisseur.

## 6. HLB requis : l'équilibre d'une huile

### Une huile a un besoin

Chaque phase huileuse a un HLB requis (rHLB), c'est-à-dire la valeur de HLB d'un tensioactif ou d'un mélange qui stabilise au mieux cette huile. Ce besoin dépend de la polarité de l'huile : une huile apolaire (paraffine, par exemple) demande un HLB différent d'une huile plus polaire (ester, triglycéride), et des valeurs de rHLB sont publiées pour un grand nombre de corps gras. La valeur n'est pas un absolu : elle dépend aussi de la phase aqueuse et de la concentration.

### Mélange de tensioactifs

Dans la pratique, un seul tensioactif rarement atteint le rHLB exact. On mélange donc deux tensioactifs de HLB différents, et le HLB du mélange est la moyenne pondérée par leurs masses :

HLB mélange = (m_A × HLB_A + m_B × HLB_B) / (m_A + m_B)

Un exemple : un mélange de 60 % d'un tensioactif de HLB 14 et de 40 % d'un tensioactif de HLB 4 donne un HLB de (0,6 × 14) + (0,4 × 4) = 8,4 + 1,6 = 10,0. Si l'huile demande un HLB de 10, ce mélange est un point de départ.

### Démarche pratique

La démarche suit quatre étapes. D'abord, identifier les huiles et leurs rHLB (fiches fournisseurs, tables publiées). Ensuite, calculer le HLB du mélange de tensioactifs pour le rHLB visé. Puis fabriquer de petites émulsions à ce HLB, en faisant varier la proportion de tensioactifs autour de la valeur calculée. Enfin, observer la stabilité, et ajuster. Cette méthode, dite de balance HLB, est la base de l'optimisation d'une émulsion. Elle sera détaillée dans la partie 04.

### Tableau : un exemple de calcul de mélange

| Tensioactif | HLB | Masse (g pour 10 g de mélange) | Contribution |
|---|---|---|---|
| tensioactif A | 14 | 6,0 | 6,0 × 14 / 10 = 8,4 |
| tensioactif B | 4 | 4,0 | 4,0 × 4 / 10 = 1,6 |
| mélange | — | 10,0 | HLB = 10,0 |

Les HLB des tensioactifs A et B sont des valeurs d'exemple. Dans un cahier des charges réel, elles viennent de la fiche fournisseur.

## 7. La vie d'une émulsion : crémage, coalescence, mûrissement

### Un système qui évolue

Une émulsion fabriquée est un état transitoire. Elle évolue dans le temps selon plusieurs mécanismes, qui peuvent se produire seuls ou se combiner. Comprendre ces mécanismes permet de choisir la bonne parade. Quatre phénomènes dominent : le crémage (ou la sédimentation), la floculation, la coalescence et le mûrissement d'Ostwald.

### Crémage et sédimentation

Si la densité de la phase dispersée diffère de celle de la phase continue, les gouttes migrent. L'huile, moins dense que l'eau, remonte en crémage dans une O/W ; une goutte d'eau dans une W/O peut sédimenter. La vitesse de migration suit la loi de Stokes, qui donne la vitesse de chute ou de remontée d'une sphère : elle augmente avec le carré du rayon de la goutte et avec la différence de densité, et elle diminue avec la viscosité de la phase continue. La parade est double : réduire la taille des gouttes, et augmenter la viscosité de la phase continue (épaississant, gélifiant, voir la formation 06).

Le crémage est souvent réversible : une légère agitation redisperse la crème. Il n'est pas une rupture, mais il signale une instabilité.

### Floculation

Les gouttes peuvent se rapprocher sans fusionner, et former des agrégats. C'est la floculation. Elle reste réversible si la couche protectrice est intacte. Elle est dangereuse parce qu'elle accélère le crémage et prépare la coalescence, car les gouttes rapprochées ont plus de chances de se toucher.

### Coalescence

La coalescence est la fusion irréversible de deux gouttes, à la suite de la rupture du film qui les sépare. Elle est l'événement qui transforme une émulsion en deux phases séparées. Elle est favorisée par une couche interfaciale faible, par une température élevée, par la présence de charges qui se neutralisent, et par un choc mécanique. Une fois qu'elle commence, elle s'accélère, car la surface totale diminue et l'énergie libérée est importante.

### Mûrissement d'Ostwald

Dans une émulsion polydisperse, les petites gouttes ont une pression interne plus élevée (section 2) et se dissolvent légèrement dans la phase continue. Cette matière se redépose sur les grandes gouttes, qui grossissent. Le mûrissement est lent, mais il est inévitable tant que la phase dispersée est partiellement soluble dans la phase continue. Il explique qu'une émulsion initialement fine puisse s'épaissir progressivement en grosses gouttes, sans coalescence visible.

La parade principale est une distribution de tailles étroite, et une huile peu soluble dans la phase continue. Certains formulateurs ajoutent une faible proportion d'un corps gras très peu soluble dans l'eau, pour limiter le transport de matière.

### Tableau : diagnostic des instabilités

| Phénomène | Aspect visible | Réversible ? | Première parade |
|---|---|---|---|
| crémage | couche plus fluide en surface | oui, par agitation | épaississant, réduire la taille des gouttes |
| floculation | grumeaux, aspect granuleux | souvent | renforcer la couche protectrice |
| coalescence | séparation nette des phases | non | tensioactif plus efficace, procédé |
| mûrissement | grossissement progressif des gouttes | non | distribution étroite, huile peu soluble |

## 8. La phase interne : fraction volumique et géométrie

### Une fraction qui change tout

La fraction volumique φ de la phase dispersée est l'une des variables les plus puissantes de l'émulsion. Pour de faibles fractions (φ inférieur à 0,2 environ), les gouttes sont isolées : l'émulsion se comporte presque comme un liquide newtonien légèrement plus visqueux. Quand φ augmente, les gouttes se rapprochent, se déforment et forment un réseau. La viscosité et l'élasticité augmentent fortement.

### Gouttes sphériques et gouttes polyédriques

Au-delà d'une certaine fraction, les gouttes ne peuvent plus rester sphériques. Elles prennent une forme polyédrique, en se pressant les unes contre les autres. Pour des gouttes monodisperses, la fraction maximale d'un empilement compact de sphères est d'environ 0,74 (empilement cubique à faces centrées ou hexagonal compact). Au-delà, la structure ne peut être maintenue que par la déformation des gouttes.

### Le seuil de 74 %

Une émulsion dont la phase interne dépasse environ 74 % est appelée à phase interne très élevée, en anglais high internal phase emulsion (HIPE). Elle présente des propriétés particulières : une grande élasticité, une tenue à l'écoulement (seuil de contrainte), et une texture de gel ou de mousse dense. Une des premières caractérisations rhéologiques de ces systèmes est associée à Princen et Kiss, qui ont établi des relations empiriques entre le module de cisaillement, la tension interfaciale, le rayon moyen des gouttes et la fraction volumique.

Dans leur étude de 1986, Princen et Kiss proposent pour le module de cisaillement statique G une relation de la forme G = 1,769 × σ × R₃₂⁻¹ × φ^(1/3) × (φ − 0,712), où σ est la tension interfaciale, R₃₂ le rayon moyen surface-volume et φ la fraction dispersée. Cette relation a été établie pour des émulsions huile dans eau concentrées ; elle indique qu'une émulsion est d'autant plus rigide que les gouttes sont petites, que la tension est élevée et que la fraction dépasse nettement 0,712. Elle sert de repère, non de calcul de production.

### Tableau : régimes selon la fraction

| Fraction φ | Régime | Comportement |
|---|---|---|
| faible (< 0,2) | gouttes isolées | liquide légèrement visqueux |
| intermédiaire (0,2 à 0,5) | interactions croissantes | crème fluide, viscosité accrue |
| élevé (0,5 à 0,74) | gouttes déformées, réseau | gel, crème riche |
| très élevé (> 0,74) | HIPE, gouttes polyédriques | élasticité forte, seuil d'écoulement |

Les seuils sont des repères, leur valeur exacte dépend de la polydispersité et de l'interface.

## 9. Les HIPE dans la cosmétique

### Une texture recherchée

Les HIPE sont employées pour leur texture : elles fondent sur la peau, sont légères malgré une phase huileuse importante, et peuvent contenir une phase aqueuse riche en actifs hydrosolubles. Leur fabrication exige toutefois une maîtrise plus fine du procédé et des tensioactifs que les émulsions classiques. Elles sont plus sensibles à la coalescence, car les gouttes sont déjà presque en contact.

### Pourquoi le tensioactif compte davantage

Dans une HIPE, la couche interfaciale doit couvrir une surface très importante, et résister à la compression mutuelle des gouttes. Un tensioactif seul forme souvent une couche trop fine. On associe donc un émulsionnant et un co-émulsionnant, ou un tensioactif avec un polymère, pour renforcer la couche. Ce choix sera développé dans la partie 02.

### Un ordre de grandeur utile

Pour une émulsion à 80 % de phase interne, la surface de gouttes par unité de volume est très grande. Une estimation simple suit de la fraction et du rayon : la surface spécifique vaut environ 3φ/R₃₂, où R₃₂ est le rayon moyen surface-volume. Doubler la finesse des gouttes double donc la surface à protéger, et donc la quantité de tensioactif nécessaire, à fraction constante.

### Exemple pédagogique

Une HIPE à 80 % d'huile, 20 % d'eau, avec des gouttes de rayon moyen 2 µm, a une surface spécifique de 3 × 0,8 / (2 × 10⁻⁶ m) = 1,2 × 10⁶ m² par m³ d'émulsion. Cet ordre de grandeur est donné pour montrer pourquoi les HIPE exigent une quantité de tensioactif et un procédé qui ne sont pas ceux d'une crème.

## 10. Le procédé : énergie, cisaillement et température

### L'énergie fabrique les gouttes

Une émulsion se fabrique en deux temps : on mélange les phases, puis on casse la phase dispersée en gouttes fines par cisaillement. La taille des gouttes dépend de l'intensité et de la durée du cisaillement, de la viscosité des phases, et de la tension interfaciale. Plus la tension est basse, plus le cisaillement est efficace. Le procédé et la formule sont donc couplés, et il est illusoire d'optimiser l'un sans l'autre.

### Température et phase inversion

La température influence la solubilité des tensioactifs non ioniques, qui dépend de l'hydratation de leur chaîne polyoxyéthylène. Quand la température augmente, cette hydratation diminue, et le tensioactif devient plus lipophile. Pour certains systèmes, on observe une inversion de phase : une O/W se transforme en W/O quand on élève la température, ou l'inverse au refroidissement. Ce phénomène, appelé inversion de phase, peut être exploité pour fabriquer des émulsions très fines, mais il exige une maîtrise précise de la température.

### Tableau : paramètres de procédé

| Paramètre | Effet principal | Risque si mal réglé |
|---|---|---|
| vitesse de cisaillement | taille des gouttes | gouttes trop grosses, instabilité |
| durée | homogénéité | surchauffe, mousse |
| température des phases | solubilité, viscosité | inversion de phase non voulue |
| ordre d'addition | structure de la phase | émulsion grossière |
| refroidissement | fixation de la structure | crémage si trop lent |

La partie 05 détaillera ces paramètres, avec les procédés à chaud et à froid.

## 11. Le contrôle minimal d'une émulsion

### Observer avant de mesurer

Une émulsion se juge d'abord à l'œil et au toucher : aspect, homogénéité, présence de grumeaux, d'une couche séparée, ou d'un liquide libre. Ces observations sont rapides et indispensables. Elles doivent être consignées avec la date, le lot, la température de conservation et la durée d'observation.

### Mesures de base

Trois mesures suffisent pour une première caractérisation : la taille des gouttes (microscopie optique, ou granulométrie laser), la viscosité (rhéomètre ou viscosimètre à géométrie définie, avec une vitesse de cisaillement précisée), et le pH. Pour une émulsion O/W, la conductivité aide à confirmer la phase continue : une émulsion O/W conduit le courant, une W/O non. Cette mesure simple est utile pour détecter une inversion de phase.

### Stabilité accélérée

Les tests accélérés (cycles de température, centrifugation, vieillissement à 40 °C) permettent de prédire la stabilité en quelques jours ou semaines. Ils ne remplacent pas la durée réelle, mais ils classent les formules. La centrifugation, par exemple, accélère le crémage en multipliant la force de gravité ; elle sera pratiquée en partie 07.

### Tableau : contrôle minimal

| Contrôle | Méthode | Ce qu'il révèle |
|---|---|---|
| aspect | observation à 20 °C | grumeaux, séparation |
| taille des gouttes | microscopie, granulométrie | finesse, distribution |
| viscosité | rhéomètre, cisaillement précisé | texture, tenue |
| type d'émulsion | conductivité, test de dilution | O/W ou W/O, inversion |
| stabilité | cycles de température, centrifugation | tendance à l'instabilité |

## 12. Pourquoi c'est un sujet de BPL

### Une émulsion doit se répéter

Une formule qui fonctionne une fois ne suffit pas. Elle doit se reproduire à l'identique, avec le même procédé, le même matériel et les mêmes matières premières. La traçabilité est donc une partie de la technique : lot de chaque matière, température et vitesse réelles, durée de cisaillement, et résultats de contrôle. Cette exigence rejoint les principes des bonnes pratiques de laboratoire présentés dans la formation 07.

### Les écarts comptent

Une variation de quelques degrés pendant la fusion d'une phase grasse, ou un lot de tensioactif d'un autre fournisseur, peut modifier la taille des gouttes et la stabilité. Le formulateur doit donc noter les écarts, même mineurs, et évaluer leur effet avant de conclure. Un essai dont les conditions ne sont pas notées ne peut pas être répété ni comparé.

## 13. Synthèse : la boussole de la partie

### Ce qu'il faut savoir expliquer

À la fin de cette partie, un participant doit pouvoir expliquer, avec ses propres mots : pourquoi une émulsion est instable par nature ; ce que fait un tensioactif à l'interface ; pourquoi les petites gouttes sont sous pression ; comment le HLB classe les tensioactifs et comment on calcule le HLB d'un mélange ; quelle différence il y a entre crémage, coalescence et mûrissement ; et ce qui distingue une HIPE d'une crème.

### Ce qu'il faut savoir faire

Il doit savoir choisir un type d'émulsion à partir d'une cible de texture, calculer un HLB de mélange pour un rHLB donné, identifier une instabilité à partir de son aspect, et proposer un contrôle minimal avec sa méthode.

### Une règle de travail

Toute émulsion se pense en trois questions : quelle phase est continue, quelle couche protège les gouttes, et quelle énergie a fabriqué la structure. Si l'une de ces trois réponses est absente, la formule n'est pas comprise, même si elle semble fonctionner.

## 14. Trois matières du catalogue, trois rôles

### Cetearyl Glucoside et Cetearyl Alcohol : l'émulsionnant O/W de base

Le Cetearyl Glucoside est un alkylpolyglucoside, un tensioactif non ionique dérivé d'un sucre (glucose) et d'un alcool gras (ici un mélange d'alcools cétylique et stéarylique, d'où le nom « cetearyl »). Il est généralement livré en association avec le Cetearyl Alcohol, un alcool gras solide qui participe à la structure de la phase grasse. Le mélange forme, dans l'eau, des structures lamellaires ou des cristaux liquides qui épaississent la phase continue et gênent le mouvement des gouttes. C'est un système classique pour les émulsions O/W à texture de crème.

Son intérêt principal est sa tolérance : il est dérivé de matières premières d'origine végétale et présente un profil d'irritation généralement faible, ce qui en fait un choix fréquent pour les produits destinés à une utilisation quotidienne. Son HLB, valeur à confirmer sur la fiche fournisseur, est élevé, ce qui le place du côté O/W.

Dans une formule, le couple émulsionnant et alcool gras doit être pesé avec soin : une proportion trop faible donne une émulsion fluide et instable, une proportion trop forte donne une texture lourde, voire cireuse.

### Polyglyceryl-3 Polyricinoleate : le tensioactif W/O

Le Polyglyceryl-3 Polyricinoleate (souvent noté PGPR) est un ester de polyglycérol et d'acide ricinoléique, issu de l'huile de ricin. C'est un tensioactif non ionique à HLB faible, utilisé pour stabiliser les émulsions W/O, notamment les systèmes riches et les beurres. Sa chaîne ricinoléique, avec une fonction hydroxyle, est fortement lipophile, et son squelette polyglycérol est hydrophile mais modeste. Son HLB se situe dans la zone des W/O ; la valeur exacte est à confirmer sur la fiche technique.

Le PGPR est efficace à faible dose pour les émulsions W/O, et il est souvent associé à une cire ou à un corps gras structurant pour donner une texture ferme. Son usage dans une O/W est en général limité, car son HLB ne convient pas aux interfaces huile dans eau.

### Magnesium Sulfate : l'électrolyte

Le sulfate de magnésium est un sel minéral, soluble dans l'eau. Dans une émulsion, il agit comme électrolyte dans la phase aqueuse. Il modifie la force ionique, donc l'hydratation des chaînes polyoxyéthylène des tensioactifs non ioniques, et donc la viscosité et la stabilité de la phase continue. Il peut aussi être utilisé pour épaissir certaines émulsions O/W, en interagissant avec le réseau d'émulsionnant. Son effet dépend de la concentration et de la nature de l'émulsionnant : il ne doit jamais être ajouté « au hasard ».

Un électrolyte peut aussi nuire : il peut déstabiliser une émulsion, en réduisant la répulsion entre gouttes, ou faire précipiter un tensioactif ionique. Il doit donc être testé dans le système exact, et jamais transposé d'une formule à une autre.

### Tableau : les trois matières en un coup d'œil

| Matière | Famille | Rôle principal | Point de vigilance |
|---|---|---|---|
| Cetearyl Glucoside + Cetearyl Alcohol | APG, alcool gras | émulsionnant O/W, structure lamellaire | proportion, texture cireuse à forte dose |
| Polyglyceryl-3 Polyricinoleate | ester de polyglycérol | émulsionnant W/O | HLB faible, inadapté aux O/W |
| Magnesium Sulfate | sel minéral | électrolyte, viscosité | effet dépendant du système, risque de déstabilisation |

Les données de sécurité, la concentration maximale et la dénomination exacte doivent être vérifiées sur la fiche de données de sécurité et dans les bases réglementaires au moment de la formulation.

## 15. Calculer la quantité de tensioactif

### Le principe de la couverture

On a vu (section 3) qu'une émulsion fine doit être couverte d'une couche de tensioactif. La question pratique est : quelle masse faut-il ? Le raisonnement suit trois étapes. D'abord, la surface totale des gouttes, à partir de la fraction, du rayon moyen et de la densité de la phase dispersée. Ensuite, la quantité de tensioactif qui couvre une unité de surface, donnée par l'aire occupée par une molécule à l'interface. Enfin, la conversion en masse, à partir de la masse molaire.

### Une méthode en cinq lignes

Pour une émulsion de masse totale M, de fraction dispersée φ, de densité ρ de la phase dispersée et de rayon moyen surface-volume R₃₂ :

1. Volume de phase dispersée : V = φ × M / ρ.
2. Surface totale : S = 3 × V / R₃₂.
3. Nombre de molécules nécessaires : N = S / a, où a est l'aire par molécule (environ quelques dizaines d'Å², soit quelques 10⁻¹⁹ m² par molécule, valeur à vérifier).
4. Masse de tensioactif : m = N × M_mol / N_A, où N_A est le nombre d'Avogadro.
5. Ratio : m / M, à comparer aux teneurs de travail.

Cette méthode donne un ordre de grandeur, pas une formule de production. Elle ne tient pas compte de l'adsorption du polymère, de la fraction de tensioactif libre dans la phase continue, ni de la répartition inhomogène de l'émulsionnant entre les phases.

### Exemple pédagogique

Prenons une émulsion de 100 g, φ = 0,20, ρ = 0,9 g/cm³ pour l'huile, R₃₂ = 2 µm. Le volume de phase dispersée vaut V = 0,20 × 100 / 0,9 ≈ 22,2 cm³ = 2,22 × 10⁻⁵ m³. La surface totale vaut S = 3 × 2,22 × 10⁻⁵ / 2 × 10⁻⁶ = 33,3 m². Avec une aire de 60 Å² par molécule (6 × 10⁻¹⁹ m²), on obtient N = 33,3 / 6 × 10⁻¹⁹ ≈ 5,6 × 10¹⁹ molécules, soit environ 9 × 10⁻⁵ mol. Pour un tensioactif de masse molaire 500 g/mol, la masse nécessaire est d'environ 0,045 g, soit 0,045 % de la formule. C'est une valeur très inférieure à la teneur réelle d'une crème, ce qui signifie que l'émulsionnant couvre la surface d'un facteur important : c'est la réalité du formulateur, qui dose au-delà de la couverture théorique pour tenir compte de la stabilité, de la tenue dans le temps et des pertes.

L'enseignement est double : la couverture théorique est un minimum, et une formule réelle contient toujours plus de tensioactif, parce que la couche doit résister à la déformation, à la température et au vieillissement.

## 16. Atelier : balayage HLB pas à pas

### Objectif

Trouver, pour une huile donnée, le mélange de deux tensioactifs qui donne l'émulsion la plus stable à une concentration fixe. L'atelier mobilise les calculs de la section 6 et l'observation de la section 11.

### Matériel et matières

Deux tensioactifs de HLB connus (un à HLB élevé, un à HLB faible), une huile de référence, de l'eau déminéralisée, des tubes à essai gradués ou des flacons identiques, un agitateur à cisaillement contrôlé, une balance au centigramme, un chronomètre et une enceinte à 40 °C si l'on dispose de cet équipement.

### Protocole

Préparer une série de cinq mélanges de tensioactifs, dont le HLB calculé varie par pas de 1 unité autour du rHLB de l'huile. Pour chaque mélange, préparer une émulsion de même composition globale (par exemple 20 % d'huile, 5 % de mélange de tensioactifs, 75 % d'eau), avec le même cisaillement et la même durée. Noter la température, l'heure de fin de fabrication et le volume initial.

Observer à 1 heure, 24 heures, 7 jours. Noter le volume de phase séparée (crémage ou séparation), l'aspect, la présence de grumeaux. Pour les émulsions qui semblent stables, mesurer la taille des gouttes au microscope sur un échantillon représentatif.

### Interprétation

La meilleure formule est celle qui garde son volume de phase séparée le plus faible, sans grumeaux, et dont les gouttes restent fines dans le temps. Si la série montre un maximum net de stabilité, le HLB optimal est proche de ce maximum. Si la stabilité est plate, le choix repose sur la texture, la sécurité et le coût.

### Tableau : fiche d'essai type

| Essai | HLB calculé | Volume séparé à 24 h (mL) | Aspect | Taille moyenne (µm) |
|---|---|---|---|---|
| E1 | 8 | | | |
| E2 | 9 | | | |
| E3 | 10 | | | |
| E4 | 11 | | | |
| E5 | 12 | | | |

Les colonnes vides sont à compléter lors de l'atelier. Les valeurs de HLB sont celles du mélange calculé ; elles ne préjugent pas du résultat.

### Pièges fréquents

Un piège courant est de comparer des émulsions qui ne sont pas de même composition, ou fabriquées avec des cisaillements différents. Un autre est de conclure à partir d'une seule observation à 1 heure, alors que la déstabilisation se joue sur plusieurs jours. Enfin, beaucoup confondent un crémage réversible avec une rupture : une agitation légère doit être testée avant de conclure.

## 17. Lire une fiche fournisseur

### Ce qu'on y cherche

Une fiche technique d'un tensioactif contient des informations utiles, mais elles doivent être lues avec méthode. On y cherche : la dénomination INCI et la nomenclature chimique, la nature (ionique ou non), la valeur de HLB (et la méthode utilisée pour la déterminer), la forme physique (liquide, pâte, poudre), la teneur en matière active, la plage de température de stockage, la compatibilité annoncée (électrolytes, pH, autres tensioactifs), la concentration d'usage recommandée, et les informations de sécurité.

### Trois questions à poser au fournisseur

Quelle méthode a servi à calculer ou mesurer le HLB ? Quelle est la plage de pH et de force ionique dans laquelle la performance est garantie ? Quelles sont les impuretés connues (résidus d'oxyde d'éthylène, catalyseurs, solvants) et leurs limites ? Ces questions ne sont pas un luxe : elles déterminent la reproductibilité de la formule d'un lot à l'autre.

### Tableau : rubriques d'une fiche technique

| Rubrique | Ce qu'elle indique | Pourquoi elle compte |
|---|---|---|
| dénomination | nom INCI, nom chimique | identification réglementaire |
| HLB | valeur et méthode | calcul du mélange |
| matière active | teneur en substance active | dosage réel |
| forme physique | liquide, pâte, poudre | mise en œuvre, températures de fusion |
| compatibilité | électrolytes, pH | risques de déstabilisation |
| dosage recommandé | plage d'usage | point de départ de la formule |
| sécurité | FDS, mentions | manipulation, réglementation |

### Une règle de lecture

Un chiffre sur une fiche n'est pas une garantie de performance dans votre formule. Il est un point de départ, à vérifier dans votre système. La fiche dit ce que le fournisseur garantit ; le laboratoire dit ce que la formule fait.

## 18. Tension interfaciale : comment la mesurer

### Pourquoi mesurer

La tension interfaciale n'est pas une donnée de catalogue : elle dépend de l'huile réellement utilisée, de l'eau (sa pureté, son pH, sa force ionique), de la température et du tensioactif. Une mesure avant fabrication permet de comparer des candidats et de vérifier qu'un lot de matière première n'a pas changé. Elle est un contrôle d'entrée, au même titre qu'un indice de réfraction ou un pH.

### Méthode de l'anneau

Un anneau en platine est immergé dans la phase inférieure, puis retiré lentement à travers l'interface. La force nécessaire pour détacher l'anneau dépend de la tension interfaciale. Une correction géométrique est appliquée pour tenir compte du ménisque. C'est une méthode classique, sensible à la propreté de l'anneau et à la vitesse de retrait.

### Méthode de la lame de Wilhelmy

Une lame fine, généralement en platine, est suspendue à une balance et plongée à l'interface. La force mesurée est liée à la tension interfaciale par la mouillabilité de la lame. Cette méthode est robuste et adaptée à des mesures répétées. Elle demande que la lame soit parfaitement mouillée et propre.

### Méthode de la goutte pendante

Une goutte est formée à l'extrémité d'une aiguille, dans la seconde phase. Son profil, qui dépend de l'équilibre entre gravité et tension, est analysé par traitement d'image. Cette méthode est précise, utile pour les systèmes à tension dynamique, et permet de suivre l'évolution de la tension dans le temps, ce qui est important pour les tensioactifs à diffusion lente.

### Tableau : méthodes et usages

| Méthode | Principe | Atout | Limite |
|---|---|---|---|
| anneau | force de détachement | simple, historique | sensibilité à la propreté |
| lame de Wilhelmy | force sur une lame | répétable | mouillabilité de la lame |
| goutte pendante | profil de goutte | suivi dans le temps | traitement d'image |

### Ce qu'il faut consigner

La température, la nature et la pureté des phases, la méthode, le temps de mesure depuis la création de l'interface, et la concentration de tensioactif. Une tension sans ces informations ne peut être comparée à aucune autre.

## 19. Rhéologie minimale d'une émulsion

### Viscosité et seuil d'écoulement

La viscosité mesure la résistance d'un fluide à l'écoulement. Une crème fluide a une viscosité modeste ; une HIPE a une viscosité apparente élevée à faible cisaillement et une tenue à l'écoulement qui se manifeste par un seuil de contrainte : tant que la contrainte appliquée est inférieure au seuil, la structure reste solide, au-delà elle s'écoule. Ce seuil est une propriété centrale des HIPE et des émulsions très concentrées (section 8).

### Rhéofluidification

Beaucoup d'émulsions sont rhéofluidifiantes : leur viscosité diminue quand le cisaillement augmente. Cette propriété est recherchée, car elle permet une application facile tout en conservant une bonne tenue au repos. Elle résulte de la déformation et de l'orientation des structures (gouttes déformées, réseaux de tensioactifs, polymères) sous cisaillement.

### Thixotropie

La thixotropie est une diminution réversible de la viscosité sous cisaillement prolongé, suivie d'une reprise progressive au repos. Une crème thixotrope se fluidifie au pompage et se reconstitue dans le pot. Cette propriété est une conséquence directe de la structure interne de l'émulsion, et elle se mesure par des cycles de cisaillement croissant puis décroissant.

### Quelques repères de mesure

Le rhéomètre à géométrie cône-plan ou plan-plan permet de tracer la courbe d'écoulement (contrainte en fonction de la vitesse de cisaillement). Le formulateur lit trois informations : la viscosité à faible cisaillement (tenue au repos), la rhéofluidification (comportement à l'application), et le seuil de contrainte, s'il existe. Les épaississants et les gels sont traités en détail dans la formation 06.

### Tableau : comportements et lecture

| Comportement | Observation | Signification |
|---|---|---|
| seuil d'écoulement | pas d'écoulement sous une contrainte limite | structure solide au repos |
| rhéofluidification | viscosité qui diminue avec le cisaillement | application facile |
| thixotropie | viscosité qui se reconstitue au repos | tenue après pompage |
| newtonien | viscosité constante | émulsion très diluée |

## 20. Stabilisation électrostatique et stérique

### Deux mécanismes

Une émulsion se stabilise par répulsion entre les gouttes. Deux mécanismes principaux existent. La stabilisation électrostatique repose sur une charge de surface : les gouttes portent des charges de même signe et se repoussent à distance. La stabilisation stérique repose sur des chaînes polymériques ou non ioniques, qui encombrent l'interface et empêchent les gouttes de s'approcher.

### Électrostatique

La stabilisation électrostatique est efficace en milieu peu salin. Un électrolyte écrante les charges et réduit la répulsion : c'est la raison pour laquelle l'ajout de sel peut déstabiliser une émulsion ionique. Elle est sensible au pH, qui contrôle la charge des tensioactifs ionisables.

### Stérique

La stabilisation stérique est moins sensible au sel et au pH, car elle ne repose pas sur des charges. Elle est assurée par des chaînes de polyéthylène glycol, des alkylpolyglucosides, ou des polymères adsorbés. Son efficacité dépend de l'épaisseur de la couche et de sa densité. Les tensioactifs non ioniques, très utilisés en cosmétique, agissent surtout par ce mécanisme.

### Un système, deux mécanismes

De nombreux systèmes cosmétiques combinent les deux mécanismes, et la qualité de l'émulsion dépend de leur équilibre. Ajouter un électrolyte à un système stérique peut affaiblir la répulsion électrostatique résiduelle, sans toucher à la couche stérique ; le résultat dépend donc de la composition exacte.

### Tableau : électrostatique et stérique

| Critère | Électrostatique | Stérique |
|---|---|---|
| origine | charge de surface | encombrement de chaînes |
| sensibilité au sel | élevée | faible |
| sensibilité au pH | élevée (si ionisable) | faible |
| tensioactifs typiques | ioniques | non ioniques, polymères |

## 21. Corps gras et rHLB : repères par familles

### Pourquoi une famille

Les corps gras sont très nombreux. Les classer par famille permet d'anticiper leur comportement avec les tensioactifs. Les familles principales sont : les hydrocarbures (paraffines, vaselines), les esters (esters d'acides gras et d'alcools), les triglycérides (huiles végétales), les alcools gras (cétylique, stéarylique), les silicones (diméthicones), et les cires (végétales ou minérales).

### Lecture de la polarité

Plus une huile est apolaire, plus elle demande un tensioactif de HLB bas pour une émulsion W/O, et plus elle est difficile à émulsionner en O/W sans un tensioactif lipophile d'appoint. Les esters et les triglycérides, plus polaires, sont souvent plus faciles à émulsionner. Les silicones ont un comportement particulier, et sont traités dans la formation 10.

### Tableau : familles et tendance

| Famille | Exemples génériques | Polarité | Tendance avec les tensioactifs |
|---|---|---|---|
| hydrocarbures | paraffines, vaselines | apolaire | besoin de HLB bas en W/O, émulsion O/W plus délicate |
| esters | esters d'acides gras | intermédiaire à polaire | émulsions faciles, large plage de HLB |
| triglycérides | huiles végétales | polaire modérée | émulsions courantes, sensibilité à l'oxydation |
| alcools gras | cétylique, stéarylique | faible | structure, cristallisation, texture |
| silicones | diméthicones | particulière | voir formation 10 |
| cires | végétales, minérales | variable | fermeté, cristallisation |

Ce tableau donne des tendances, pas des rHLB chiffrés. Ces valeurs doivent être confirmées sur les fiches fournisseurs ou par balayage.

## 22. Comparer trois formules : une étude chiffrée

### Le cas

Trois formules sont comparées pour une même cible : une émulsion O/W à 20 % de phase grasse, 5 % de tensioactifs, 75 % de phase aqueuse. Elles diffèrent par leur HLB de mélange : 9, 11 et 13. Toutes sont fabriquées au même cisaillement, à la même température, avec le même ordre d'addition.

### Les mesures

Après 24 heures à 25 °C, la séparation est de 0 mL pour la formule HLB 11, 1,5 mL pour la formule HLB 9, et 3 mL pour la formule HLB 13. La taille moyenne des gouttes, mesurée au microscope, est de 3,2 µm pour HLB 9, 1,8 µm pour HLB 11, et 2,6 µm pour HLB 13. La viscosité à 10 s⁻¹ est de 5 Pa·s pour HLB 9, 6,5 Pa·s pour HLB 11, et 4 Pa·s pour HLB 13.

Ces chiffres sont des valeurs pédagogiques, choisies pour illustrer la méthode.

### L'interprétation

La formule HLB 11 est la plus stable et la plus fine, et elle est la plus visqueuse. La formule HLB 9 est trop lipophile : les gouttes sont grosses et la séparation apparaît. La formule HLB 13 est trop hydrophile : la couche interfaciale est moins compacte, et la séparation est plus marquée que pour HLB 11. Le maximum de stabilité se situe donc au voisinage du rHLB de l'huile, comme la théorie le prévoit.

### La conclusion correcte

On retient HLB 11 comme point de départ, avec une vérification à 40 °C et un suivi à 30 jours. On ne conclut pas que « HLB 11 est toujours le meilleur » : l'optimum dépend de l'huile, de la concentration et du procédé. La même démarche, appliquée à une autre huile, donnerait un autre optimum.

### Tableau : résultats de l'étude chiffrée (exemple)

| Formule | HLB | Séparation 24 h (mL) | Taille moyenne (µm) | Viscosité 10 s⁻¹ (Pa·s) |
|---|---|---|---|---|
| F1 | 9 | 1,5 | 3,2 | 5,0 |
| F2 | 11 | 0 | 1,8 | 6,5 |
| F3 | 13 | 3,0 | 2,6 | 4,0 |
## 23. Trois démarches de formulation

### Démarche 1 : une crème O/W légère

On part d'une cible : texture de lotion-crème, sensation fraîche, tenue de trois mois à 25 °C. La démarche suit six étapes.

1. Choisir la phase grasse selon la sensation (ester léger, triglycéride ou mélange), et établir son rHLB.
2. Choisir le système émulsionnant O/W, par exemple un couple APG et alcool gras (section 14), et calculer le HLB du mélange pour le rHLB visé.
3. Fixer la fraction de phase grasse, en général modeste pour une O/W légère (exemple pédagogique : 15 à 20 %).
4. Ajouter un épaississant de la phase aqueuse (gomme, polymère, voir formation 06), pour freiner le crémage.
5. Fabriquer à chaud en phases séparées, émulsionner au cisaillement, puis refroidir en continu avec une agitation douce.
6. Ajouter les actifs thermosensibles en dessous de la température critique, puis ajuster le pH.

### Démarche 2 : un baume W/O riche

On part d'une cible : texture ferme, occlusive, qui fond au contact de la peau. La démarche change de sens. La phase continue est la phase grasse, qui doit être structurée par une cire ou un corps gras cristallin. Le tensioactif W/O (le PGPR de la section 14, par exemple) est dosé à faible teneur, parce que son rôle est de disperser l'eau dans l'huile sans rendre la masse collante.

Le point de vigilance est la température de fusion de la phase grasse et la vitesse de refroidissement, qui fixent la cristallisation et donc la fermeté. Une émulsion refroidie trop vite peut présenter une texture granuleuse ; trop lentement, elle peut sédimenter les gouttes d'eau.

### Démarche 3 : une HIPE

On part d'une cible : texture de mousse dense, légère au toucher, sans sensation grasse persistante. La fraction interne est élevée (au-delà de 0,74 ; section 8). La couche interfaciale doit donc être robuste et couvrir une surface importante (section 9). On associe un émulsionnant à un co-émulsionnant ou à un polymère.

Le procédé est critique. La phase dispersée est ajoutée lentement dans la phase continue sous un cisaillement intense, par petites fractions, pour que chaque goutte se stabilise avant la suivante. Une addition trop rapide provoque une inversion ou une coalescence massive. Le contrôle de la taille des gouttes et de la rhéologie (formation 06) est systématique.

### Tableau : comparaison des trois démarches

| Critère | O/W légère | W/O riche | HIPE |
|---|---|---|---|
| phase continue | eau | huile structurée | eau (le plus souvent) |
| fraction dispersée | modeste | modérée à élevée | supérieure à 0,74 |
| tensioactif | HLB élevé | HLB faible | émulsionnant et co-émulsionnant |
| point critique | crémage | cristallisation, fermeté | coalescence, addition |
| contrôle clé | viscosité, taille | température de fusion | vitesse d'addition, rhéologie |

## 24. Erreurs fréquentes en émulsion

### Erreur 1 : choisir le tensioactif par habitude

Un formulateur reprend le système d'une formule précédente, sans vérifier le rHLB de la nouvelle huile. L'émulsion est grossière ou instable. La parade est le calcul de la section 6, puis un balayage (section 16).

### Erreur 2 : négliger l'ordre d'addition

Ajouter la phase grasse à l'eau froide, ou ajouter les actifs au mauvais moment, donne des gouttes grossières et des actifs dégradés. La règle est de suivre l'ordre du protocole et de noter les températures.

### Erreur 3 : conclure trop tôt

Une émulsion qui semble parfaite à l'issue de la fabrication peut se déstabiliser en quelques jours. Les observations à une heure ne suffisent pas. Il faut un suivi à 24 heures, 7 jours et plusieurs semaines, avec une conservation contrôlée.

### Erreur 4 : confondre crémage et rupture

Un crémage réversible n'est pas une rupture. Une rupture (coalescence) est irréversible. La différence se teste par une agitation douce et par une observation au microscope.

### Erreur 5 : oublier l'effet de l'électrolyte

Ajouter un sel dans la phase aqueuse modifie la stabilité d'une émulsion qui a été optimisée sans sel. Tout ajout doit être testé dans le système final.

### Tableau : diagnostic rapide

| Symptôme | Cause probable | Première action |
|---|---|---|
| grumeaux à la fabrication | huile trop visqueuse, mauvais ordre | revoir la température et l'ordre d'addition |
| crémage en 24 h | gouttes trop grosses, phase continue fluide | augmenter le cisaillement, épaissir |
| séparation nette | coalescence, tensioactif insuffisant | revoir le HLB et la quantité |
| grossissement lent | mûrissement d'Ostwald | distribution plus étroite |
| texture granuleuse (W/O) | refroidissement trop rapide | ajuster la cristallisation |

## 25. Sécurité et tenue du laboratoire

### Les règles de base

Toute manipulation de tensioactifs, d'huiles et de sels s'accompagne d'une lecture de la fiche de données de sécurité. Les gants, les lunettes et la blouse sont obligatoires pour les tensioactifs concentrés, qui peuvent irriter les yeux et la peau. Les phases chauffées à plus de 70 °C exigent des protections contre les projections et les brûlures.

### Les déchets

Les émulsions et les tensioactifs ne doivent pas être jetés dans l'évier sans vérification de la réglementation locale. Les déchets sont collectés et étiquetés selon leur nature. Un laboratoire qui ne sait pas où vont ses déchets ne maîtrise pas son procédé.

### Tableau : repères de sécurité

| Risque | Mesure | Référence |
|---|---|---|
| tensioactif concentré | gants, lunettes, rinçage | fiche de données de sécurité |
| phase chaude | protection, consigne de température | procédure de fabrication |
| sel concentré | étiquetage, pas de mélange sans consigne | fiche de données de sécurité |
| déchets | collecte selon la nature | règles locales |

## 26. Repères historiques : de Bancroft à l'échelle HLB

### Une science jeune

La formulation des émulsions s'appuie sur des règles empiriques établies au début du XXᵉ siècle, puis sur des modèles théoriques plus récents. Bancroft, en 1913, a posé la règle qui relie la solubilité du tensioactif au type d'émulsion. Griffin, en 1949, a donné une échelle quantitative, le HLB, pour classer les tensioactifs non ioniques. Davies, en 1957, a proposé une méthode par contributions de groupes. Ces trois étapes encadrent la pratique moderne : une règle qualitative, une échelle, et un calcul.

### Ce que ces repères ont apporté

Ils permettent de passer de l'essai au hasard à une démarche raisonnée. Ils ne remplacent pas l'expérience : une échelle de HLB ne prend pas en compte toutes les interactions entre huile, eau, tensioactifs, polymères et électrolytes. Elle fournit une hypothèse de départ, qui doit être vérifiée par balayage et par mesure.

### Une limite à garder en tête

La plupart des règles historiques ont été établies sur des systèmes simples, souvent à faible concentration. Les formules cosmétiques actuelles combinent plusieurs tensioactifs, des polymères et des actifs. Elles dépassent donc le cadre de ces règles. Le formulateur doit savoir quand une règle s'applique, et quand il faut la mesurer.

## 27. Émulsions multiples : une structure à trois niveaux

### Définition

Une émulsion multiple est une émulsion de gouttes qui contiennent elles-mêmes des gouttes plus petites. On distingue les émulsions W/O/W, où une phase aqueuse est dispersée dans des gouttes d'huile elles-mêmes dispersées dans l'eau, et les émulsions O/W/O, de structure inverse. Elles combinent deux interfaces de natures différentes, chacune demandant un tensioactif adapté.

### Difficulté de stabilisation

La double interface rend le système plus fragile. Le transfert de la phase aqueuse interne vers la phase externe, à travers la phase huileuse, est un risque constant. Les émulsions multiples exigent donc deux étapes de fabrication, un contrôle de la pression osmotique (ou de la force ionique) des phases internes, et des tensioactifs complémentaires à HLB bas et élevé.

### Lecture pratique

Pour le formulateur, une émulsion multiple est un outil de structure : elle permet de séparer dans le temps ou dans l'espace des actifs incompatibles, ou de moduler la libération. Elle n'est pas une simple émulsion plus complexe. Elle se justifie par un objectif précis, qui doit être démontré par la mesure.

### Tableau : deux types d'émulsions multiples

| Type | Phase externe | Phase interne | Usage typique (exemple) |
|---|---|---|---|
| W/O/W | eau | huile, contenant de l'eau | libération prolongée d'un actif hydrosoluble |
| O/W/O | huile | eau, contenant de l'huile | structure, protection d'une phase aqueuse |

## 28. Température, inversion et point de trouble

### Hydratation et température

Les tensioactifs non ioniques à chaîne polyoxyéthylène sont hydratés à basse température. Quand la température augmente, les liaisons hydrogène avec l'eau se rompent, et le tensioactif devient moins hydrophile. Au-delà d'une certaine température, il peut se séparer de la phase aqueuse : c'est le point de trouble. En dessous de ce point, l'émulsion est stable ; au voisinage, elle peut inverser ou se déstabiliser.

### Le PIT

La température d'inversion de phase (PIT, phase inversion temperature) est la température à laquelle une émulsion inverse de type. Pour une émulsion donnée, elle dépend du tensioactif, de la phase huileuse et de la salinité. Une émulsion fabriquée à une température supérieure au PIT, puis refroidie, peut produire des gouttes très fines : c'est la méthode dite à inversion de phase, utilisée notamment pour des émulsions à très petite taille de gouttes.

### Une règle de sécurité procédé

Dans une fabrication à chaud, la température des phases doit rester au-dessous du PIT jusqu'à l'émulsification, sauf si l'on exploite délibérément l'inversion. La température de refroidissement doit ensuite être maîtrisée pour fixer la structure. Un procédé qui franchit le PIT sans le savoir produit une émulsion qui change de type, et qui peut rester inutilisable.

### Tableau : effet de la température

| Température | Tensioactif non ionique | Émulsion |
|---|---|---|
| basse | très hydraté, hydrophile | O/W favorisée |
| voisine du PIT | hydratation réduite | inversion possible, instabilité |
| élevée | peu hydraté, lipophile | W/O favorisée |

## 29. Distribution de tailles : lire une courbe

### Pourquoi une distribution

Une émulsion n'a pas une seule taille de gouttes. Elle a une distribution. Le rayon moyen seul ne suffit donc pas : une émulsion qui a 90 % de gouttes à 1 µm et 10 % à 20 µm n'a pas la même stabilité qu'une émulsion monodispersée à 3 µm. Les grosses gouttes sont plus sensibles au crémage, et elles alimentent le mûrissement d'Ostwald.

### Lecture d'une courbe

Une courbe de distribution donne, pour chaque classe de taille, la fraction de gouttes (en nombre ou en volume). Une distribution étroite est une courbe en cloche resserrée ; une distribution large est aplatie, ou présente une queue vers les grandes tailles. Le formulateur doit surveiller la queue : c'est elle qui détermine la stabilité à long terme.

### Trois indicateurs

Le rayon moyen en nombre renseigne sur la taille typique. Le diamètre moyen en volume (ou surface-volume, R₃₂ de la section 9) pèse davantage les grosses gouttes, et il est plus représentatif de la stabilité. L'indice de polydispersité résume la largeur de la distribution. Ces trois indicateurs doivent être rapportés ensemble.

### Tableau : distributions et stabilité

| Distribution | Aspect | Risque principal |
|---|---|---|
| étroite | gouttes homogènes | faible, stabilité bonne |
| large | hétérogène | mûrissement, crémage |
| bimodale | deux populations | séparation partielle |

## 30. Stabilité à long terme : répétitions et statistiques

### Un essai n'est pas une preuve

Une observation isolée ne suffit pas à conclure. Un essai de stabilité doit être répété : au minimum trois réplicats par formule, fabriqués dans des conditions identiques, ou fabriqués sur des jours différents pour évaluer la variabilité du procédé. Le résultat est la moyenne et l'écart type, non une valeur unique.

### Lire un écart type

Si deux formules donnent 1,5 mL et 1,8 mL de séparation, avec des écarts types de 0,3 mL, la différence n'est pas significative. Si elles donnent 1,5 et 3,0 mL avec le même écart type, la différence est nette. Le formulateur doit comparer les écarts à la variabilité de la mesure, pas aux seules moyennes.

### Tableau : exemple de lecture (valeurs pédagogiques)

| Formule | Séparation moyenne (mL) | Écart type (mL) | Lecture |
|---|---|---|---|
| A | 1,5 | 0,3 | référence |
| B | 1,8 | 0,3 | différence non nette |
| C | 3,0 | 0,3 | différence nette |

## 31. Sensation, pénétration et usage

### La sensation fait partie du cahier des charges

Une émulsion est un produit qui se touche. Sa sensation (fraîcheur, gras, glissant, absorption) dépend de la phase grasse, du tensioactif, de la taille des gouttes et du polymère épaississant. Une crème techniquement stable peut être rejetée si elle colle, si elle reste grasse ou si elle sent mal. La sensation se mesure par un panel sensoriel entraîné, et se pilote par la formule.

### Pénétration et occlusion

Certaines phases grasses ont un effet occlusif, c'est-à-dire qu'elles ralentissent la perte d'eau de la peau. D'autres pénètrent davantage. La composition de la phase grasse est donc un choix d'effet, pas seulement de texture. Ces effets seront développés dans les formations 04 et 05.

### Réglementation et allégations

Toute allégation de sensation ou d'effet doit s'appuyer sur un essai adapté, comme pour les autres ingrédients. Une émulsion « légère » doit être mesurée comme telle. La formation 08, partie 08, traite des exigences de preuve.

## 32. Actifs et émulsions : où vit la molécule

### Le problème de la solubilité

Un actif hydrosoluble (un sel, un acide, un peptide court) se trouve surtout dans la phase aqueuse. Un actif lipophile (un ester, un extrait huileux, un tocophérol) se trouve dans la phase grasse. Un actif amphiphile se place à l'interface et peut modifier la stabilité. Savoir où vit l'actif est donc aussi important que de savoir où vit l'huile : il change la protection de l'émulsion et la disponibilité de la matière.

### Phase de l'actif et conséquences

Un actif placé dans la mauvaise phase peut être inactif, dégradé, ou faire précipiter un tensioactif. Un actif très polaire, ajouté à une phase grasse, peut se regrouper et former des amas qui sédimentent. Un actif acide ou basique modifie le pH de la phase aqueuse et donc la charge des tensioactifs ionisables.

### Une règle d'ordre

L'actif est ajouté dans la phase où il est soluble, à la température la plus basse compatible avec sa stabilité, et après que l'émulsion est formée lorsque cela est possible. Cette règle évite les chocs thermiques et les interactions avec l'émulsionnant pendant la fabrication. Elle doit être vérifiée pour chaque actif, en particulier pour les molécules sensibles à la chaleur ou à l'oxydation.

### Tableau : placement des actifs

| Type d'actif | Phase de placement | Précaution |
|---|---|---|
| hydrosoluble | aqueuse | pH, interactions avec les électrolytes |
| lipophile | grasse | solubilité, oxydation |
| amphiphile | interface | effet sur la stabilité |
| thermosensible | ajout à froid | température de la phase finale |

## 33. Protocole de mesure de la viscosité

### Objectif

Obtenir une valeur de viscosité comparable entre formules, avec une incertitude connue. Le protocole décrit ici est un modèle pédagogique ; il doit être adapté au rhéomètre et au produit.

### Préparation de l'échantillon

L'échantillon est prélevé après un temps de repos fixé (par exemple 24 heures à 25 °C), pour que la structure se reconstitue. Il est placé dans le rhéomètre sans bulles, à température contrôlée. Une période de pré-cisaillement standard efface l'historique de la mise en place, et une durée d'équilibre thermique est respectée.

### Mesure

Un balayage à vitesse de cisaillement croissante est réalisé, de 0,1 à 100 s⁻¹ par exemple. La viscosité est relevée à une vitesse de référence (10 s⁻¹ dans les exemples de cette partie). Le résultat est accompagné de la géométrie, de la température et de la durée de repos.

### Incertitude

Trois réplicats au minimum sont mesurés. La viscosité de référence est donnée par la moyenne, et l'écart type donne la reproductibilité. Une différence entre formules n'est retenue que si elle dépasse la variabilité de la mesure.

### Tableau : fiche de mesure type

| Champ | Valeur (exemple) |
|---|---|
| géométrie | cône-plan, angle petit |
| température | 25 °C |
| repos préalable | 24 h |
| balayage | 0,1 à 100 s⁻¹ |
| vitesse de référence | 10 s⁻¹ |
| réplicats | 3 |

## 34. Plan d'essai simple et reproductibilité

### Pourquoi un plan

Quand on compare plusieurs formules, chaque variable qui change en plus de la formule introduit un biais. Un plan d'essai fixe ce qui varie et ce qui reste constant. Le plan le plus simple consiste à ne faire varier qu'un seul facteur (le HLB, par exemple) et à garder tout le reste constant.

### Le piège des variables cachées

Une variable cachée est une variable qui change sans être notée : une température ambiante différente, un tensioactif d'un autre lot, une durée de cisaillement plus longue. Elle produit des différences qui ressemblent à un effet de formule. La parade est la consignation systématique de l'environnement et des lots.

### Plan de référence

Un plan de référence pour trois formules comporte : trois réplicats par formule, fabriqués dans le même lot de matières, le même jour, par le même opérateur ; une formule témoin, reconnue ; des mesures à 1 heure, 24 heures et 7 jours ; et une conservation dans des conditions contrôlées. Le plan ne garantit pas la vérité, mais il rend le résultat interprétable.

### Tableau : variables à figer

| Variable | À figer | Pourquoi |
|---|---|---|
| lots de matières | oui | variabilité fournisseur |
| cisaillement et durée | oui | taille des gouttes |
| température de fabrication | oui | solubilité, inversion |
| opérateur | oui si possible | gestes, temps |
| conservation | oui | cinétique de déstabilisation |

## 35. Mesures de pH et de conductivité

### Pourquoi mesurer le pH

Le pH de la phase aqueuse contrôle la charge des tensioactifs ionisables, la stabilité des acides et bases faibles, la tenue de certains polymères et la compatibilité avec la peau. Dans une émulsion, il ne se mesure pas dans l'émulsion elle-même de façon fiable : une électrode plongée dans une crème donne une valeur difficile à interpréter. On mesure le pH après dilution contrôlée, ou directement avec une électrode adaptée aux produits semi-solides, en précisant la méthode.

### Conductivité et électrolytes

La conductivité renseigne sur la quantité d'ions dans la phase aqueuse. Elle est sensible à la teneur en sels, qu'ils proviennent de l'actif, du tampon ou de l'eau. Une variation de conductivité d'un lot à l'autre peut signaler une variation de matière première ou de procédé, avant qu'un effet visible n'apparaisse sur la stabilité.

### Lecture conjointe

Le pH et la conductivité se lisent ensemble. Un pH stable avec une conductivité qui augmente peut indiquer une entrée de sel (dans l'eau ou un actif) ; un pH qui baisse peut signaler une dégradation acide. Ces deux mesures ne remplacent pas l'essai de stabilité, mais elles aident à en comprendre la cause.

### Tableau : deux mesures, deux questions

| Mesure | Question | Piste si la valeur dérive |
|---|---|---|
| pH | la charge des tensioactifs est-elle stable ? | dégradation acide ou basique, tampon insuffisant |
| conductivité | la force ionique a-t-elle changé ? | ajout de sel, eau non conforme |

## 36. Lire un résultat sans le surinterpréter

### Ce qu'un essai montre

Un essai de stabilité de trente jours, sur trois réplicats, à une température donnée, montre le comportement de cette formule, de ce lot, dans ces conditions. Il ne montre pas le comportement à trois ans, dans un autre climat, avec un autre emballage. La portée d'un résultat doit être écrite avec la même précision que la mesure.

### Corrélation n'est pas causalité

Si la formule qui contient le plus de tensioactif est la plus stable, cela ne prouve pas que le tensioactif est la cause. Elle peut contenir aussi plus de polymère, ou avoir été fabriquée avec un cisaillement plus élevé. Le formulateur qui teste une seule variable à la fois peut attribuer la cause ; celui qui change plusieurs variables ensemble ne le peut pas.

### Taille d'échantillon

Trois réplicats donnent une idée de la variabilité, mais une estimation fiable de l'écart type demande davantage de mesures. Pour une décision importante (choix d'un fournisseur, validation d'un procédé), on augmente le nombre de réplicats, et on consigne la méthode de calcul. Le biais d'un seul opérateur doit aussi être évalué.

### Le biais de confirmation

Une fois une hypothèse de HLB retenue, il est tentant de ne regarder que les résultats qui la confirment. La parade est simple : définir avant l'essai le critère de réussite (par exemple une séparation inférieure à 0,5 mL à 30 jours), et conserver les formules qui ne le satisfont pas dans le dossier, avec leur résultat.

### Ce qu'il faut écrire

Pour chaque résultat, la phrase de conclusion doit contenir : la formule, la condition, la durée, le nombre de réplicats, le critère, et la limite de l'interprétation. Une conclusion qui n'indique pas sa limite est incomplète.

## 37. Mesurer la taille des gouttes

### Pourquoi la taille est un résultat central

La taille des gouttes gouverne la stabilité (crémage, mûrissement), l'aspect (opacité, brillance), la sensation et la vitesse de libération de certains actifs. Elle est donc un résultat de formulation autant qu'un contrôle qualité. Une formule ne peut être comparée à une autre que si la méthode de mesure et le traitement des données sont identiques.

### Microscopie optique

Une goutte d'émulsion diluée est observée au microscope, avec une échelle calibrée. Les gouttes sont comptées et mesurées, souvent sur plusieurs centaines d'objets pour une distribution fiable. La méthode est directe et visuelle, mais elle est lente, et elle dépend de l'opérateur. Elle est précieuse pour repérer des populations particulières, comme des gouttes très grosses ou des émulsions multiples.

### Diffraction laser

La diffraction laser mesure la lumière diffusée par un ensemble de gouttes diluées. Elle donne une distribution rapide, sur un grand nombre de gouttes. Son résultat dépend du modèle optique utilisé, et du choix des indices de réfraction des phases. Le protocole doit donc préciser ces paramètres, et la dilution doit être contrôlée pour éviter la diffusion multiple.

### Lecture comparée

Les deux méthodes donnent des résultats différents, car elles ne mesurent pas exactement la même grandeur. La microscopie compte des objets, la diffraction pèse la lumière diffusée. Une comparaison entre formules doit être faite avec la même méthode. Un changement de méthode impose de refaire le référencement sur des témoins.

### Tableau : méthodes de taille

| Méthode | Grandeur | Atout | Limite |
|---|---|---|---|
| microscopie | nombre de gouttes | visuelle, détecte les anomalies | lente, dépend de l'opérateur |
| diffraction laser | volume ou intensité | rapide, grand nombre de gouttes | dépend du modèle optique |

## 38. Le rôle des électrolytes dans les émulsions O/W

### Deux effets opposés

Un électrolyte peut stabiliser ou déstabiliser une émulsion, selon sa concentration et la nature du tensioactif. À faible concentration, il peut réduire la répulsion électrostatique et favoriser la floculation. À concentration plus élevée, il peut aussi modifier l'hydratation des chaînes polyoxyéthylène d'un tensioactif non ionique, et donc modifier son HLB effectif. L'effet n'est donc pas linéaire.

### Pratique

Le formulateur doit connaître la teneur en sels de chaque matière (actif, tampon, eau), et la somme de ces apports. Un ajout apparemment anodin peut dépasser le seuil où la stabilité change. Une règle simple consiste à ne jamais ajouter un sel sans avoir mesuré la conductivité avant et après.

### Tableau : électrolytes et tensioactifs

| Tensioactif | Effet typique d'un sel | Précaution |
|---|---|---|
| ionique | écrantage des charges, floculation possible | tester une gamme de concentrations |
| non ionique | modification de l'hydratation | suivre la stabilité à température |
| mixte | effet combiné | mesurer le système complet |

## 39. Qualité de l'eau et ordre d'addition

### L'eau est une matière première

L'eau représente souvent la majorité de la masse d'une émulsion O/W. Sa qualité est donc un paramètre de formulation : sa dureté (calcium, magnésium), sa conductivité, son pH et sa teneur en micro-organismes influencent la stabilité, la conservation et la conformité. L'eau utilisée doit être décrite dans la fiche de formule, avec son type (déminéralisée, purifiée, ou autre) et son contrôle de réception.

### Dureté et tensioactifs

Les ions calcium et magnésium peuvent précipiter certains tensioactifs anioniques, ou perturber les tensioactifs non ioniques par interactions. Une eau dure peut donc modifier une émulsion qui était stable avec une eau déminéralisée. Le formulateur doit tester la formule avec l'eau de fabrication réelle, ou imposer une eau de qualité définie.

### Ordre d'addition

L'ordre d'addition est une variable de procédé, qui ne se limite pas à la liste de la formule. En général, les phases grasses et les tensioactifs sont fondus ensemble, la phase aqueuse est chauffée séparément, puis l'une est ajoutée à l'autre sous cisaillement, et les actifs thermosensibles sont ajoutés au refroidissement. Ce choix doit être écrit et répété à l'identique : un ordre différent peut produire une taille de gouttes et une stabilité différentes.

### Traçabilité

Pour chaque lot d'émulsion, on consigne : les lots des matières premières, l'ordre d'addition, les températures, les durées de cisaillement, l'opérateur, l'équipement, et les résultats de contrôle. Cette traçabilité permet de remonter à la cause d'un écart et répond aux exigences des bonnes pratiques (section 12).

### Tableau : éléments à consigner

| Élément | Exemple de donnée |
|---|---|
| eau | type, conductivité à réception |
| ordre d'addition | étape 1 à étape n, avec température |
| cisaillement | vitesse, durée, équipement |
| lots | numéros des matières premières |
| contrôles | pH, viscosité, taille, aspect |

## 40. Pesée et précision des quantités

### La pesée est une mesure

Une quantité de tensioactif ou d'huile pesée à 0,1 g près n'a pas la même précision qu'une pesée à 0,001 g. Le formulateur doit choisir la balance en fonction de la plus petite quantité à peser : la règle usuelle est de peser avec une résolution d'au moins 1/1 000 de la masse la plus faible de la formule, ou de mieux. Une erreur de pesée de 0,05 g sur un tensioactif à 0,5 g représente 10 % de la quantité, ce qui peut suffire à déplacer le HLB de mélange.

### Pesée par différence

Pour les petites quantités ou les matières visqueuses, la pesée par différence (peser le récipient plein, verser, peser le récipient vide) est préférable. Elle évite les pertes et les erreurs liées aux adhérences sur le récipient.

### Exemple chiffré

Une formule de 100 g contient 0,50 g d'un tensioactif. Avec une balance au centigramme, l'erreur maximale est de 0,01 g, soit 2 % de la quantité. Avec une balance au milligramme, elle est de 0,001 g, soit 0,2 %. La seconde est nécessaire quand la formule est sensible à la quantité de tensioactif.

## 41. Exercices

**Exercice 1.** Une goutte a un rayon de 0,5 µm et une tension interfaciale de 20 mN/m. Quelle est la surpression de Laplace ? Réponse : ΔP = 2γ/r = 2 × 0,020 / 0,5 × 10⁻⁶ = 8 × 10⁴ Pa, soit environ 0,8 bar.

**Exercice 2.** Un mélange contient 3 g d'un tensioactif de HLB 16 et 7 g d'un tensioactif de HLB 5. Quel est son HLB ? Réponse : (3 × 16 + 7 × 5) / 10 = (48 + 35) / 10 = 8,3.

**Exercice 3.** Une huile demande un rHLB de 11. On dispose de tensioactifs de HLB 14 et de HLB 8. Quelle proportion massique du HLB 14 faut-il ? Réponse : soit x la fraction du HLB 14, alors 14x + 8(1 − x) = 11, donc 6x = 3, x = 0,5. Il faut 50 % de chaque.

**Exercice 4.** Une émulsion présente une couche séparée qui disparaît après agitation douce. De quel phénomène s'agit-il ? Réponse : d'un crémage ou d'une floculation réversible, non d'une coalescence. Il faut vérifier par microscopie et par un suivi dans le temps.

**Exercice 5.** Pourquoi une HIPE à 80 % de phase interne est-elle plus sensible à la coalescence qu'une crème à 20 % ? Réponse : parce que les gouttes sont presque en contact, la couche interfaciale doit être plus robuste, et une rupture locale se propage plus facilement à l'ensemble.

**Exercice 6.** Un formulateur ajoute du sulfate de magnésium à une émulsion stable et observe une séparation. Quelles hypothèses poser ? Réponse : l'électrolyte modifie la solvatation du tensioactif non ionique et la répulsion entre gouttes. L'hypothèse à tester est une déstabilisation par la force ionique. Il faut comparer l'émulsion avec et sans sel, à concentration constante, et ajuster le système.

**Exercice 7.** Quelle est la différence entre le HLB d'un tensioactif et le rHLB d'une huile ? Réponse : le HLB est une propriété du tensioactif (son équilibre hydrophile-lipophile) ; le rHLB est une propriété de l'huile, la valeur de HLB qui la stabilise au mieux.

**Exercice 8.** Une fiche fournisseur indique un HLB sans préciser la méthode. Que faites-vous ? Réponse : vous demandez la méthode, vous considérez la valeur comme indicative, et vous validez le système par un balayage au laboratoire.

**Exercice 9.** Une tension interfaciale passe de 40 à 10 mN/m après ajout d'un tensioactif. La goutte initiale a un rayon de 2 µm. Quelle est la baisse de pression de Laplace ? Réponse : ΔP initial = 2 × 0,040 / 2 × 10⁻⁶ = 4 × 10⁴ Pa ; ΔP final = 1 × 10⁴ Pa ; la pression interne est divisée par quatre, ce qui facilite la fabrication des gouttes fines, à rayon égal.

**Exercice 10.** Une émulsion a une viscosité qui chute fortement avec le cisaillement, puis se reconstitue en quelques minutes au repos. Quel comportement décrit-elle ? Réponse : une thixotropie, avec rhéofluidification. Elle est adaptée à une crème qui doit être pompée puis tenir dans le pot.

**Exercice 11.** Une formule O/W contient 1 % de sel. Une émulsion ionique se déstabilise. Quelle est la première hypothèse ? Réponse : l'écrantage de la charge de surface, qui réduit la répulsion électrostatique. Il faut tester la formule à plusieurs teneurs en sel, ou passer à une stabilisation stérique.

**Exercice 12.** Pour une huile très apolaire, lequel des deux systèmes est le plus adapté à une O/W : un tensioactif de HLB 4 ou un tensioactif de HLB 12 ? Réponse : en principe le HLB 12, plus hydrophile, qui favorise la courbure de l'interface vers l'huile en O/W. Un HLB 4 seul donnerait une émulsion W/O ou très instable en O/W. Le choix doit être validé par balayage.

**Exercice 13.** Une émulsion a un rayon moyen en nombre de 2 µm, mais 5 % de ses gouttes ont un rayon de 20 µm. Pourquoi son comportement est-il plus instable que son rayon moyen ne le laisse croire ? Réponse : les grosses gouttes, rares en nombre, pèsent beaucoup en volume et en surface, elles crèment plus vite (loi de Stokes), et elles alimentent le mûrissement d'Ostwald. Le rayon surface-volume, R₃₂, est plus représentatif de ce risque que le rayon en nombre.

**Exercice 14.** Un tensioactif non ionique forme une émulsion O/W à 20 °C et une W/O à 60 °C. Que suggère ce comportement ? Réponse : une inversion de phase par la température, qui traduit une perte d'hydratation de la chaîne polyoxyéthylène. Le PIT se situe entre les deux températures. Il faut en tenir compte dans la fabrication et le stockage.

**Exercice 15.** Trois réplicats d'une formule donnent des séparations de 1,2, 1,4 et 1,3 mL. Une autre formule donne 1,9, 2,1 et 2,0 mL. Peut-on conclure qu'elles diffèrent ? Réponse : oui, les moyennes sont 1,3 et 2,0 mL et les écarts sont faibles devant l'écart entre moyennes. La différence est nette sur cet échantillon, à confirmer par davantage de réplicats pour une conclusion formelle.

**Exercice 16.** Pourquoi une émulsion multiple exige-t-elle deux interfaces distinctes ? Réponse : chaque niveau d'émulsion (eau dans huile, puis huile dans eau) a sa propre interface, qui doit être stabilisée par un tensioactif adapté à sa polarité. Une seule interface ne suffit pas à maintenir la structure à trois niveaux.

**Exercice 17.** Une formule est jugée stable parce qu'elle n'a pas séparé après 24 heures. Quel élément manque pour conclure ? Réponse : un suivi à plus long terme (7 jours, 30 jours), une répétition de l'essai, et une observation de la taille des gouttes. Une stabilité à 24 heures ne prévoit pas le mûrissement lent.

**Exercice 18.** Un actif thermosensible doit être ajouté à une émulsion chaude. Quelle précaution appliquez-vous ? Réponse : l'ajouter après refroidissement, à la température la plus basse compatible avec sa dispersion, et vérifier sa stabilité dans la phase finale.

**Exercice 19.** Trois réplicats d'une viscosité donnent 5,0, 5,4 et 4,8 Pa·s. Comment exprimer la valeur ? Réponse : moyenne 5,07 Pa·s, avec un écart type de l'ordre de 0,3 Pa·s. On écrit par exemple 5,1 ± 0,3 Pa·s, et on compare les formules à cette incertitude.

**Exercice 20.** Un formulateur fabrique une formule un lundi avec un lot de tensioactif, et la reproduit un vendredi avec un autre lot, sans noter la différence. Le résultat diffère. Que conclure ? Réponse : la différence ne peut pas être attribuée à la formule, car la variable lot n'est pas figée ni consignée. Il faut refaire les deux fabrications avec les mêmes lots, et désormais consigner les lots.

**Exercice 21.** Une formule a donné une séparation nulle à 7 jours, à 25 °C, sur un seul échantillon. Quelle phrase de conclusion est correcte ? Réponse : « Une séparation nulle à 7 jours, à 25 °C, sur un échantillon, est observée ; un essai répété et un suivi à 30 jours sont nécessaires pour conclure à la stabilité. » La phrase « formule stable » est une généralisation non justifiée.

**Exercice 22.** Une équipe change simultanément le HLB, le polymère et le cisaillement entre deux formules, et la seconde est plus stable. Peut-elle attribuer la stabilité au HLB ? Réponse : non. Trois variables ont changé ensemble ; l'effet ne peut pas être attribué à l'une d'elles. Il faut modifier une variable à la fois, ou utiliser un plan d'essai factoriel.

**Exercice 23.** Une distribution de gouttes en microscopie donne un rayon moyen en nombre de 2,0 µm, et une autre méthode en diffraction donne un diamètre volumique moyen de 6 µm. Ces deux résultats sont-ils contradictoires ? Réponse : non nécessairement. Ils mesurent des grandeurs différentes (nombre et volume, avec diamètre et rayon). Le rayon en nombre de 2 µm correspond à un diamètre de 4 µm ; le diamètre volumique de 6 µm, plus élevé, reflète la présence de gouttes plus grosses qui pèsent davantage. Il faut comparer les grandeurs de même nature.

**Exercice 24.** Une formule O/W, mesurée en conductivité à 0,5 mS/cm, passe à 1,2 mS/cm après l'ajout d'un actif. Quelle vérification faites-vous avant de conclure ? Réponse : vérifier la teneur en sels de l'actif, comparer le pH, et tester la stabilité à plusieurs températures. Une hausse de conductivité n'implique pas à elle seule une déstabilisation, mais elle exige une vérification.

**Exercice 25.** Une pesée de 0,50 g de tensioactif est faite avec une balance au centigramme. Quelle est l'erreur relative maximale, et est-elle acceptable pour une formule sensible à ce tensioactif ? Réponse : 0,01 / 0,50 = 2 %. Si la formule est sensible à la quantité, cette erreur est trop grande : il faut une balance au milligramme.

**Exercice 26.** Pourquoi faut-il consigner l'ordre d'addition, même si la liste de la formule ne le donne pas ? Réponse : parce que l'ordre change la taille des gouttes, la répartition des tensioactifs et les températures de contact. Deux fabrications avec la même liste mais un ordre différent peuvent donner deux émulsions différentes.

## 42. Cas de réflexion

### Cas 1 : la crème qui se sépare en huit jours

Une crème O/W passe les contrôles à J+1 mais montre une séparation légère à J+8, à 40 °C. Analyse : le suivi à 40 °C révèle une déstabilisation lente. Hypothèses : mûrissement d'Ostwald (distribution de tailles large), tensioactif insuffisant pour la nouvelle huile, ou épaississant dégradé à chaud. Démarche : mesurer la taille des gouttes à J+1 et J+8, vérifier le rHLB de la phase grasse, et comparer avec une version à épaississant renforcé.

### Cas 2 : le baume qui devient granuleux

Un baume W/O est fabriqué en lot, et la texture est granuleuse dans un lot sur trois. Analyse : la variable la plus probable est la vitesse de refroidissement. Démarche : enregistrer les courbes de température de chaque lot, comparer les lots granuleux et les lots lisses, et fixer une vitesse de refroidissement dans le protocole.

### Cas 3 : la HIPE qui coalesce à l'addition

Une HIPE coalesce partiellement quand la phase dispersée est ajoutée d'un seul bloc. Analyse : l'addition rapide dépasse la capacité de l'émulsionnant à couvrir les nouvelles gouttes. Démarche : passer à une addition en plusieurs fractions, avec un temps de stabilisation entre chaque fraction, et mesurer la taille des gouttes après chaque étape.

### Cas 4 : l'électrolyte qui n'a rien changé

Un chef de projet affirme que le sulfate de magnésium « renforce la stabilité ». Analyse : l'affirmation n'est pas une mesure. Démarche : comparer deux séries (avec et sans sel) sur la même formule, avec le même procédé, et mesurer la stabilité à 24 heures, 7 jours et 30 jours. La conclusion doit reposer sur les données.

### Cas 5 : la mesure de tension qui change d'un lot à l'autre

Deux lots d'une même huile donnent des tensions interfaciales différentes à 25 °C : 18 mN/m pour le lot A et 24 mN/m pour le lot B. Analyse : l'écart peut venir de l'huile (impuretés, oxydation), de l'eau (pH, ions), ou de la méthode (propreté de la lame). Démarche : mesurer les deux phases séparément, contrôler la pureté de l'eau et la propreté de l'instrument, puis comparer les certificats d'analyse des huiles. La conclusion ne peut être tirée que si la mesure est répétée.

### Cas 6 : la crème qui fluidifie trop au pompage

Une crème pompée devient trop fluide à l'usage et perd sa tenue dans le flacon. Analyse : la viscosité au repos est correcte, mais la structure cède trop facilement sous cisaillement : le système est très rhéofluidifiant et peu thixotrope. Démarche : tracer une courbe d'écoulement avec cycles de cisaillement croissant et décroissant, comparer avec une version à épaississant renforcé, et vérifier la reconstitution au repos après trente minutes.

### Cas 7 : l'odeur qui apparaît après trois mois

Une émulsion O/W à base de triglycérides développe une odeur de rance après trois mois à 40 °C. Analyse : l'oxydation de la phase grasse est la première hypothèse, favorisée par la température, la lumière, et la présence de métaux traces. Démarche : vérifier les indices d'oxydation de l'huile à réception, comparer une version avec antioxydant, mesurer le pH et la conductivité pour exclure une dérive, et contrôler l'emballage. La conclusion doit s'appuyer sur un suivi chronologique, pas sur une seule observation.

### Cas 8 : la séparation qui n'apparaît qu'en production

Une formule stable au laboratoire, à petite échelle, se sépare légèrement en production. Analyse : la différence la plus probable est le cisaillement et le temps de fabrication, qui ne sont pas reproduits à l'identique (sections 10 et 13). Démarche : comparer les énergies spécifiques des deux échelles, vérifier la température d'ajout des phases, et refaire un lot pilote en gardant le même cisaillement par unité de volume. Le transfert d'échelle ne se joue pas sur la formule seule.

### Cas 9 : deux méthodes, deux conclusions

Un laboratoire compare deux formules par microscopie (formule A plus fine) et par diffraction laser (formule B plus fine). Analyse : les deux méthodes ne mesurent pas la même grandeur, et la microscopie est sensible au nombre d'objets comptés. Démarche : refaire les deux mesures sur les deux formules avec les deux méthodes, comparer les grandeurs de même nature (rayon moyen en nombre pour la microscopie, diamètre volumique pour la diffraction), et conclure seulement sur ce qui est commun aux deux mesures. Une conclusion contraire d'une méthode à l'autre demande un examen du protocole, non un choix de la méthode qui arrange.

## 43. Glossaire

**Coalescence** : fusion irréversible de deux gouttes après rupture du film qui les sépare.

**Crémage** : remontée des gouttes de la phase dispersée, de moindre densité, vers la surface.

**Émulsion** : dispersion d'un liquide dans un autre, non miscible, stabilisée par un tensioactif.

**HIPE** : émulsion à phase interne très élevée, dont la fraction dispersée dépasse environ 0,74.

**HLB** : équilibre hydrophile-lipophile, indice de classement des tensioactifs.

**Interface** : surface de contact entre deux phases non miscibles.

**Laplace (pression de)** : surpression à l'intérieur d'une goutte, ΔP = 2γ/r.

**Mûrissement d'Ostwald** : croissance des grosses gouttes au détriment des petites, par transport de matière dissoute.

**rHLB** : valeur de HLB requise pour stabiliser une phase huileuse donnée.

**Tension interfaciale** : énergie par unité de surface à l'interface entre deux phases, exprimée en mN/m.

**Tensioactif** : molécule amphiphile qui se place à l'interface et abaisse la tension.

**W/O, O/W** : émulsions eau dans huile et huile dans eau, selon la phase continue.

## 44. Carte de révision

- Une émulsion est instable par nature ; on maîtrise sa cinétique.
- Une goutte petite est sous pression (ΔP = 2γ/r).
- Le tensioactif se place à l'interface et protège les gouttes.
- Le HLB classe les tensioactifs ; le rHLB caractérise les huiles.
- Un mélange de tensioactifs a un HLB moyen pondéré par ses masses.
- Crémage, floculation, coalescence et mûrissement sont des instabilités différentes.
- Au-delà de φ = 0,74, la phase interne est très concentrée (HIPE).
- Le procédé et la formule sont couplés ; l'ordre d'addition compte.
- Un chiffre de fiche fournisseur est un point de départ, pas une garantie.
- Un électrolyte n'est jamais ajouté sans test dans le système final.

## 45. Sources et références

- Griffin WC. Classification of surface-active agents by « HLB ». *J. Soc. Cosmet. Chem.* 1949 ; 1 : 311–326.
- Griffin WC. Calculation of HLB values of non-ionic surfactants. *J. Soc. Cosmet. Chem.* 1954 ; 5 : 249–256 (pagination vérifiée par deux références bibliographiques).
- Davies JT. Méthode de calcul du HLB par contributions de groupes. Communication au 2e congrès international sur les agents de surface, 1957 (pagination non vérifiée).
- Bancroft WD. Règle de Bancroft sur le type d'émulsion. *J. Phys. Chem.* 1913 (référence non vérifiée en ligne : à contrôler avant diffusion).
- Princen HM, Kiss AD. Rheology of foams and highly concentrated emulsions. III. Static shear modulus. *J. Colloid Interface Sci.* 1986 ; 112 : 427–437. DOI 10.1016/0021-9797(86)90111-6.
- Princen HM, Kiss AD. Rheology of foams and highly concentrated emulsions. IV. An experimental study of the shear viscosity and yield stress of concentrated emulsions. *J. Colloid Interface Sci.* 1989 ; 128 : 176. DOI 10.1016/0021-9797(89)90396-2.
- Fiches techniques des fournisseurs des matières citées (Cetearyl Glucoside, Cetearyl Alcohol, Polyglyceryl-3 Polyricinoleate, Magnesium Sulfate) : à consulter pour toute valeur de HLB, de dosage ou de compatibilité.
- Les valeurs de HLB, de rHLB, de dosage et d'aire par molécule données dans cette partie sont **pédagogiques** ou indicatives ; elles doivent être confirmées pour chaque système.
