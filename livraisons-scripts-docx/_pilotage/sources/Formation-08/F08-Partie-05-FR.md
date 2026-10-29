# Partie 05 — Procédé d'émulsification : cisaillement, température

## 1. La formule ne fait pas l'émulsion seule

Deux formules identiques, fabriquées dans deux ateliers différents, peuvent donner deux émulsions différentes. L'une a des gouttes de quelques micromètres et tient six mois ; l'autre a des gouttes plus grosses, se crème en quelques jours et reste fluide là où la première est nappante. La composition est la même. Ce qui diffère, c'est le procédé : la vitesse d'agitation, la durée de cisaillement, la température des phases, l'ordre d'addition et la vitesse de refroidissement.

La partie 01 a posé le principe : une émulsion est une dispersion de gouttes dans une phase continue, stabilisée par un tensioactif qui abaisse la tension interfaciale. La partie 04 a montré comment calculer le HLB d'un mélange. Cette partie traite de l'étape qui transforme une recette en objet : la fabrication. Elle répond à trois questions. Comment casser la phase dispersée en gouttes fines ? Comment régler la température pour que le système reste dans le bon régime ? Comment consigner les réglages pour qu'un lot soit reproductible ?

**Point de départ.** Le procédé et la formule sont couplés. Modifier la vitesse d'agitation change la taille des gouttes, donc la surface à couvrir, donc la quantité de tensioactif nécessaire. Modifier la température change l'hydratation des tensioactifs non ioniques, donc le HLB effectif. Il n'est donc pas possible d'optimiser la formule sans fixer le procédé, ni le procédé sans fixer la formule.

## 2. L'énergie fabrique les gouttes

Une émulsion ne se fait pas par simple mélange. Lorsque l'on verse une phase huileuse dans une phase aqueuse sous agitation légère, on obtient une grosse goutte ou des gouttes de quelques dizaines de micromètres, qui remontent ou se séparent. Pour obtenir des gouttes fines, il faut apporter de l'énergie mécanique, qui déforme les gouttes jusqu'à ce qu'elles se rompent.

Deux forces s'opposent. La tension interfaciale γ tend à ramener la goutte à une sphère, et la pression de Laplace, vue en partie 01, rend plus difficile la division des gouttes petites. Le cisaillement tend au contraire à allonger la goutte. Une goutte se casse lorsque les contraintes visqueuses dues au cisaillement dépassent la pression capillaire qui la retient. Plus la tension interfaciale est basse, plus la goutte se casse facilement et plus le diamètre final est petit, à énergie égale.

Cette relation a un corollaire pratique : le tensioactif ne sert pas seulement à stabiliser, il facilite la fabrication. Une formule qui ne contient pas assez de tensioactif au moment de l'émulsification peut se recombiner aussitôt après la rupture. Les gouttes fines formées pendant le cisaillement se rejoignent alors et grossissent. C'est pourquoi l'ajout du tensioactif, son temps de contact et la quantité présente pendant le cisaillement sont des paramètres de procédé, et non des détails.

**Repère.** Une émulsion est fabriquée en deux temps : rupture des gouttes, puis stabilisation des gouttes nouvellement formées. Une bonne formule couvre les deux temps. Un bon procédé donne le temps nécessaire au second.

## 3. Le cisaillement : vitesse, contrainte et intensité

Le cisaillement est une déformation d'un fluide entre deux surfaces qui se déplacent l'une par rapport à l'autre. On le caractérise par le taux de cisaillement γ̇, exprimé en s⁻¹, c'est-à-dire la vitesse relative divisée par la distance entre les surfaces. La contrainte de cisaillement σ, en Pa, est la force par unité de surface transmise au fluide. Pour un fluide newtonien, σ = η × γ̇, où η est la viscosité.

Dans un atelier, on ne mesure pas directement le taux de cisaillement local. On règle une vitesse de rotation, un diamètre d'outil, un entrefer, et l'on déduit un ordre de grandeur. Le point important est que le cisaillement n'est pas uniforme : il est plus fort près de l'outil, plus faible au fond de la cuve. Une cuve de 500 mL n'a donc pas le même profil qu'une cuve de 50 L, même à la même vitesse nominale.

Le cisaillement a deux effets distincts. Le premier est la rupture des gouttes, qui dépend de l'intensité et de la durée. Le second est l'homogénéisation de la structure, qui dépend du mélange global. Une agitation très forte mais locale peut produire des gouttes fines dans une zone, et laisser une phase non dispersée ailleurs. Un bon réglage combine les deux.

**Exemple pédagogique.** Deux lots de la même formule : le premier est agité à faible vitesse pendant dix minutes, le second à forte vitesse pendant deux minutes. Le premier donne une émulsion blanche et homogène, mais des gouttes grossières, mesurées à 8 µm en moyenne. Le second donne des gouttes de 3 µm, mais une structure hétérogène au centre de la cuve. Aucun des deux réglages n'est bon sans vérification. Le réglage recherché est celui qui atteint la taille cible et l'homogénéité, dans le temps imparti.

## 4. Les moyens de cisaillement

Les équipements de fabrication se rangent en familles, selon le lieu où se produit le cisaillement et l'intensité qu'ils atteignent. Le choix dépend du volume, de la viscosité, de la taille de goutte visée et des contraintes de nettoyage. Le tableau ci-dessous les résume ; les valeurs de vitesse sont des ordres de grandeur, non des spécifications d'appareil.

| Moyen | Principe | Usage typique | Points de vigilance |
|---|---|---|---|
| Agitateur à pales ou ancre | cisaillement faible, mélange global | phases de base, dissolution, ajouts | gouttes grossières si utilisé seul |
| Turbine à disque (type Rushton) | cisaillement modéré, écoulement radial | dispersion de poudres, phases fluides | zones mortes en bord de cuve |
| Rotor-stator (dispersion haute cisaillement) | cisaillement intense dans un entrefer étroit | émulsions O/W courantes | chauffe locale, volume de passage limité |
| Homogénéisateur haute pression | fluide forcé à travers une valve étroite | émulsions fines, lots pilotes et industriels | pression, colmatage, température de sortie |
| Ultrasons | cavitation dans le liquide | petits volumes, laboratoire | érosion, échauffement, reproductibilité |

Le rotor-stator est le moyen le plus répandu en laboratoire de formulation. Il combine un rotor qui tourne et un stator fixe percé de fentes. Le fluide est aspiré au centre, projeté à travers les fentes, et soumis à un cisaillement très intense dans l'entrefer. Le réglage utile est la vitesse de rotation, la durée et la position de la tête dans la cuve.

L'homogénéisation haute pression force la phase à travers une valve de faible section sous plusieurs centaines de bars. La chute de pression dans la valve crée des contraintes élevées et de la cavitation. Elle donne des gouttes plus fines et plus uniformes que le rotor-stator, mais elle demande un équipement plus lourd et une maîtrise de la température, car l'échauffement est important.

Les ultrasons sont employés surtout en laboratoire ou pour de petits volumes. Ils produisent des bulles de cavitation qui s'effondrent et créent des microjets. Leur reproductibilité dépend de la sonde, de l'amplitude et de la position, et l'échauffement exige un refroidissement.

**Règle pratique.** Ne transférez jamais une émulsion d'un moyen à un autre sans refaire un essai de taille de goutte. Un rotor-stator de laboratoire et un homogénéisateur industriel ne donnent pas les mêmes gouttes à la même « vitesse », même pour une formule identique.

## 5. Durée, énergie et homogénéité

La durée de cisaillement compte autant que l'intensité. Au-delà d'un certain temps, la taille des gouttes ne diminue plus : on atteint un plateau où la rupture et la recombinaison se compensent. Prolonger le cisaillement après ce plateau ne sert à rien, et peut dégrader la formule en échauffant les phases, en introduisant de l'air ou en altérant des actifs sensibles.

On peut relier l'intensité et la durée par une énergie spécifique, c'est-à-dire l'énergie apportée par unité de masse. Dans un lot de 500 g, une puissance moyenne de 50 W pendant 60 s apporte 3 000 J, soit une énergie spécifique de 6 kJ/kg. Cette grandeur permet de comparer deux réglages entre lots de tailles différentes, à condition que la puissance réellement dissipée soit mesurée, et non seulement la puissance nominale du moteur.

L'homogénéité n'est pas la taille des gouttes. Une émulsion peut avoir une taille moyenne correcte et une distribution large, avec quelques gouttes très grosses qui initient le crémage. La mesure de la distribution, abordée dans la partie 06, est donc nécessaire pour valider un réglage.

**Exemple pédagogique.** Un lot d'émulsion à 1 kg est dispersé pendant 90 s. Après mesure, la taille moyenne est de 4 µm, mais 3 % du volume dépasse 20 µm. Le réglage est refusé : la moyenne est acceptable, mais la queue de distribution menace la stabilité. Le même lot, dispersé pendant 150 s avec une vitesse plus faible, donne une distribution resserrée et un réglage accepté.

## 6. Température : viscosité, solubilité et hydratation

La température agit sur le procédé par trois voies. Elle modifie la viscosité des phases, ce qui change l'efficacité du cisaillement. Elle modifie la solubilité des matières solides, cires et tensioactifs. Et elle modifie l'hydratation des tensioactifs non ioniques, donc leur HLB effectif.

La viscosité diminue quand la température augmente. Une phase huileuse plus fluide se disperse plus facilement, mais elle peut aussi se séparer plus vite une fois l'agitation arrêtée. Une phase aqueuse chaude apporte un risque inverse : la cire qu'elle contient peut se figer au contact d'une phase froide. Le choix de température est un compromis entre dispersion et stabilité.

La solubilité des cires et des corps gras cristallins exige de les fondre complètement avant mélange, généralement quelques degrés au-dessus de leur point de fusion, sans excès de température pour ne pas dégrader les composants. La partie 02 de la formation 05 traite des cires végétales et de leur cristallisation ; ici, retenons seulement la règle : une cire mal fondue reste en grains et crée des défauts de texture.

L'hydratation des tensioactifs non ioniques est le point le plus délicat. Les chaînes polyoxyéthylène forment des liaisons hydrogène avec l'eau. Quand la température augmente, ces liaisons se rompent, le tensioactif devient moins hydrophile, et son HLB effectif baisse. Une formule fabriquée à chaud n'a donc pas le même équilibre que la même formule fabriquée à froid. Ce point est repris en section 9.

**Repère.** La température est un paramètre de formule autant que de procédé. Une formule validée à 75 °C n'est validée qu'à 75 °C pour l'émulsification, et l'étape de refroidissement doit être décrite aussi précisément que la montée en température.

## 7. L'ordre d'addition

L'ordre dans lequel on met les phases en contact modifie la structure finale. Deux règles dominent. La première : la phase qui doit devenir continue est souvent celle qui reçoit l'autre phase progressivement. La seconde : le tensioactif doit être présent dans la phase où il se dissout avant que la rupture commence.

Pour une émulsion O/W, la pratique usuelle consiste à ajouter lentement la phase huileuse dans la phase aqueuse sous cisaillement, ou inversement selon le système. La vitesse d'ajout est un paramètre de procédé à consigner : une phase versée d'un seul coup forme des gouttes grossières et une structure hétérogène, même si la dispersion finale est forte.

Le principe inverse est valable pour les émulsions W/O : la phase aqueuse est ajoutée à la phase huileuse, et le ratio eau/huile passe par le domaine où la phase dispersée change de nature. La partie 03 a montré ce passage, appelé inversion. Il est souvent plus délicat à contrôler qu'une O/W standard.

**Exemple pédagogique.** Une émulsion O/W à 30 % de phase huileuse est fabriquée en deux variantes. Dans la première, la phase huileuse est versée d'un coup dans l'eau, puis dispersée 2 min. Dans la seconde, elle est versée en 3 min sous cisaillement, puis dispersée 2 min. La seconde donne une taille moyenne plus faible, de l'ordre de 40 % en moins, et une distribution plus étroite.

## 8. À chaud ou à froid : deux logiques de fabrication

Une émulsion peut être fabriquée à chaud, en émulsifiant les phases portées à une température donnée, puis en refroidissant ; ou à froid, à température ambiante, sans apport de chaleur significatif. Chaque voie a sa logique.

La fabrication à chaud est la plus courante. Elle permet de fondre les cires et les corps gras, de dissoudre les tensioactifs et d'obtenir une viscosité de phase facile à disperser. Elle exige en revanche un refroidissement contrôlé, car la structure se fixe pendant la descente en température. Un refroidissement trop lent favorise le crémage et la coalescence ; un refroidissement trop brusque peut figer une structure grossière ou créer des chocs thermiques sur des actifs sensibles.

La fabrication à froid repose sur des tensioactifs ou des systèmes qui s'émulsifient à température ambiante, et sur un cisaillement suffisant. Elle évite la dégradation thermique et réduit l'énergie. Elle impose en revanche une maîtrise du rHLB de la phase grasse, car l'équilibre ne se déplace pas avec la température de fabrication.

| Critère | À chaud | À froid |
|---|---|---|
| Fusion des cires | oui, nécessaire | limitée ou absente |
| Stabilité thermique des actifs | à surveiller | favorable |
| Contrôle de la structure | pendant le refroidissement | pendant le cisaillement |
| Risque principal | crémage ou choc thermique | gouttes grossières, HLB mal calé |
| Énergie | plus élevée | plus faible |

Le choix ne se fait pas par principe, mais par la formule, le matériel et les exigences du produit. Une crème riche en cires fabriquée à froid demande des tensioactifs très efficaces et un cisaillement fort. Un gel léger fabriqué à chaud risque de perdre des actifs volatils.
## 9. Température et point d'inversion de phase

Les tensioactifs non ioniques à chaîne polyoxyéthylène sont plus hydratés à basse température. Quand la température monte, l'eau qui entoure la chaîne s'éloigne progressivement, le tensioactif devient moins hydrophile et son HLB effectif baisse. Au-delà d'une certaine température, la solution peut se troubler : c'est le point de trouble, déjà présenté dans la partie 01.

La température d'inversion de phase, notée PIT (phase inversion temperature), est celle à laquelle une émulsion donnée change de type. Une émulsion O/W à basse température peut devenir W/O en chauffant. Au refroidissement, l'inversion peut se produire dans l'autre sens. Le PIT dépend du tensioactif, de la phase huileuse, de la salinité et du rapport eau/huile. Il ne se lit donc pas dans une fiche : il se détermine pour un système donné, par mesure.

La méthode d'émulsification par inversion de phase exploite ce phénomène. On émulsifie à une température proche du PIT, où les gouttes sont très petites, puis on refroidit rapidement au-delà du PIT pour figer la structure. Les gouttes obtenues peuvent être très fines. Cette méthode exige cependant une maîtrise précise de la température, du rapport des phases et de la vitesse de refroidissement.

**Règle de sécurité procédé.** Dans une fabrication à chaud, la température des phases reste sous le PIT pendant l'émulsification, sauf si l'inversion est voulue et maîtrisée. Un procédé qui franchit le PIT sans le savoir produit une émulsion dont le type a changé. Cette émulsion peut être inutilisable, et le défaut n'est pas toujours visible à l'œil avant plusieurs jours.

| Température de fabrication | État du tensioactif non ionique | Tendance de l'émulsion |
|---|---|---|
| basse | très hydraté, hydrophile | O/W favorisée |
| voisine du PIT | hydratation réduite | inversion possible, structure instable |
| élevée | peu hydraté, lipophile | W/O favorisée |

**Exemple pédagogique.** Une formule O/W contenant un tensioactif non ionique est fabriquée à 80 °C, puis refroidie. Si la phase aqueuse reste à 72 °C pendant l'ajout de la phase huileuse, et que le PIT mesuré pour ce système est de 70 °C, l'émulsion risque de s'inverser pendant l'ajout. Le procédé est corrigé en ajoutant la phase huileuse à 60 °C, puis en mesurant la taille de goutte sur trois répétitions.

## 10. La montée en température des phases

Chaque phase est chauffée séparément avant émulsification, sauf dans les procédés à une seule phase portée à chaud. La phase grasse contient les corps gras, les cires et les tensioactifs lipophiles. La phase aqueuse contient l'eau, les humectants, les polymères hydrosolubles et les tensioactifs hydrophiles.

La règle de base est simple : chaque matière doit être complètement fondue ou dissoute avant de rejoindre l'autre phase. Une cire qui reste en grains dans la phase grasse se retrouve dans l'émulsion sous forme de particules, qui créent un grain sensible au toucher et qui peuvent se dégrader à la surface. Un polymère mal hydraté forme des grumeaux qui ne se redispersent pas après refroidissement.

La température cible doit être atteinte dans les deux phases, mais la phase la plus chaude n'est pas forcément celle qui doit l'être le plus. On cherche une température de travail commune, souvent entre 70 et 80 °C pour une émulsion O/W à base de cires, à condition que cette plage soit validée pour la formule.

**Point de vigilance.** La température de fusion d'une cire n'est pas la température idéale de mélange. Une cire fondue à 85 °C et ajoutée à une eau à 50 °C se fige en fines particules au contact. Le choix de température tient compte des deux phases ensemble.

**Repère.** Notez pour chaque phase : la température de consigne, l'heure d'atteinte, la durée de maintien et la température au moment du mélange. Ces quatre valeurs suffisent à reconstituer le procédé.

## 11. Mélange eau et huile : le moment de la rupture

Le moment où les deux phases se rencontrent est le plus sensible du procédé. Trois états se succèdent : une phase qui coule sur l'autre, une dispersion grossière, puis une émulsion fine une fois le cisaillement suffisant. Le passage de l'une à l'autre dépend de la vitesse d'agitation, de la viscosité et de la quantité de tensioactif présente.

Si l'on ajoute la phase dispersée trop vite, les gouttes formées au début ne sont pas stabilisées. Elles se rejoignent et forment des gouttes plus grosses, que le cisaillement ultérieur ne réduit plus. Si l'on ajoute trop lentement, le temps passé à mi-chemin peut produire une structure intermédiaire, parfois plus visqueuse ou plus fragile.

Le réglage pratique consiste à ajouter la phase dispersée en un temps fixé, à cisaillement constant, puis à maintenir le cisaillement pendant une durée déterminée. Ces trois paramètres (temps d'ajout, vitesse, durée de maintien) sont à consigner. Pour les émulsions O/W courantes, un temps d'ajout de quelques minutes pour un lot de 500 g est une valeur de départ, à ajuster par essai.

**Exemple pédagogique.** Pour le lot de 500 g de la section précédente, la phase huileuse est ajoutée en 4 min à vitesse constante, puis le cisaillement est maintenu 3 min supplémentaires. La taille moyenne obtenue est de 5 µm. Une variante en 30 s donne 9 µm et une distribution plus large. Le temps d'ajout est donc un paramètre de qualité, pas une simple commodité.

## 12. Le refroidissement : fixer la structure

Après émulsification, l'émulsion est encore chaude et fluide. Sa structure n'est pas figée. Les gouttes continuent de se déplacer, les tensioactifs de se réorganiser, et les cires, si elles sont présentes, ne se sont pas encore recristallisées. Le refroidissement est donc une étape de procédé à part entière, et non une attente.

Un refroidissement lent favorise le crémage et la coalescence, car les gouttes restent longtemps mobiles dans une phase encore peu visqueuse. Un refroidissement très rapide peut figer une structure grossière, ou créer des contraintes sur les actifs sensibles à la chaleur, et il peut aussi provoquer des stries de cristallisation dans les crèmes riches en cires.

La vitesse de refroidissement doit donc être choisie. On la décrit par une rampe, par exemple en degrés par minute, ou par une durée entre deux paliers. La mesure de la température dans le cœur du lot, et non seulement dans la double enveloppe, donne la réalité du procédé.

**Repère.** Une émulsion qui se crème pendant le refroidissement, mais pas après, a souvent été refroidie trop lentement, alors que la structure était encore mobile. Une émulsion qui devient granuleuse a souvent été refroidie trop vite, ou après une cristallisation incomplète de la cire.

| Défaut observé | Cause probable de procédé | Action |
|---|---|---|
| crémage pendant le refroidissement | refroidissement lent, gouttes grossières | accélérer après émulsification, vérifier la taille |
| grain ou granulosité | cristallisation incomplète ou choc thermique | fondre plus complètement, rampe plus régulière |
| viscosité trop faible | structure non fixée | ajuster la vitesse et la température de fin de procédé |

## 13. pH et électrolytes au moment du procédé

Le pH et la force ionique de chaque phase modifient le comportement des tensioactifs et des polymères. Un tensioactif anionique est moins efficace en milieu très acide ; un polymère anionique se contracte quand le pH baisse. Les électrolytes, comme le chlorure de sodium, écrantent les charges et modifient la solubilité des tensioactifs non ioniques, ce qui peut déplacer le PIT.

Pour le procédé, la règle est d'ajuster le pH et la force ionique avant émulsification, dans chaque phase, et non après. Un ajustement de pH en fin de fabrication est possible, mais il peut déformer la structure formée, surtout pour les gels et les émulsions stabilisées par polymère. Lorsque l'ajustement final est nécessaire, il est fait lentement, sous agitation légère, et son effet est mesuré à la même température que le lot.

Le sel est souvent ajouté à la fin pour régler la viscosité. Il faut alors connaître l'effet de la concentration, qui n'est pas linéaire. Une addition brutale peut faire chuter la viscosité ou créer des grumeaux.

**Exemple pédagogique.** Un épaississant anionique est dispersé dans une phase aqueuse à pH 7,0, puis le pH est abaissé à 5,5 après émulsification. La viscosité chute de 40 % à température constante. Le même polymère, neutralisé avant dispersion, n'aurait pas perdu de viscosité au même pH. La partie 06 traite cet effet en détail.

## 14. Dégazage, mousse et incorporation d'air

Le cisaillement intense incorpore de l'air dans l'émulsion. Cet air forme des bulles qui restent piégées dans la crème, donnent un aspect blanchâtre, peuvent faire monter le volume apparent et fragilisent la structure. Les bulles peuvent aussi servir de sites d'oxydation pour certains actifs.

Plusieurs réglages limitent l'incorporation d'air. Placer la tête de dispersion sous la surface, éviter les tourbillons, réduire la vitesse en fin de cisaillement, et faire un dégazage sous vide léger ou sous agitation lente à la fin du procédé sont les pratiques courantes. Le dégazage est un paramètre à consigner, avec sa durée et sa pression si elle est mesurée.

La mousse en surface est un signal : elle indique souvent une agitation trop forte ou une tête de dispersion mal positionnée. Elle peut aussi révéler la présence de tensioactifs moussants en excès. Le contrôle visuel en fin de cisaillement donne une première indication.

**Repère.** Une émulsion qui s'éclaircit en séchant, ou qui forme des bulles visibles au microscope, a souvent été fabriquée avec trop d'air. Notez la densité du lot : une densité inférieure à la valeur attendue traduit un excès d'air.

## 15. Contrôle en cours de fabrication

Le contrôle en cours permet de corriger un lot avant qu'il ne soit complet. Il porte sur les grandeurs faciles à mesurer : température, pH de chaque phase, aspect après émulsification, viscosité approximative, et densité. Ces mesures ne remplacent pas le contrôle final, mais elles détectent les dérives tôt.

Le contrôle de température doit être fait au cœur du lot, à un point représentatif. Le contrôle de pH doit être fait sur une fraction homogène, après refroidissement partiel si la valeur dépend de la température, avec un étalonnage du pH-mètre vérifié le jour même. La viscosité se mesure à une température fixée, car elle varie fortement avec elle.

Un point de contrôle en cours est utile à la fin de l'émulsification, avant le refroidissement, et au moment où l'on ajoute les actifs thermosensibles. Les actifs ajoutés trop chauds peuvent se dégrader, et ceux ajoutés trop tard peuvent ne pas se répartir.

**Règle BPL.** Une mesure en cours de fabrication se consigne au même moment que le réglage associé. Une valeur écrite après coup, de mémoire, n'a pas la même valeur de preuve. Les exigences de traçabilité sont traitées dans la formation 07, partie 07 (atelier BPL).

## 16. Les paramètres à consigner

Un procédé qui n'est pas écrit ne peut pas être reproduit. Pour une émulsion, le minimum à consigner comprend : les masses et les densités de chaque phase, les températures de consigne et réelles, les vitesses et durées de cisaillement, les moyens utilisés, le temps d'ajout de la phase dispersée, la vitesse de refroidissement et la température de fin de fabrication, le pH, et les observations de contrôle.

Ce minimum doit être adapté au moyen. Pour un rotor-stator, on consigne la vitesse de rotation et la position de la tête. Pour un homogénéisateur, on consigne la pression, le nombre de passages et la température de sortie. Pour les ultrasons, on consigne l'amplitude, la durée d'impulsion et la position de la sonde.

Le modèle de fiche de procédé présenté en fin de partie reprend ces champs. Il ne doit pas être détourné : une fiche remplie sans les mesures réelles est pire qu'une fiche absente, car elle donne l'illusion de la maîtrise.

## 17. Tableau de réglage

Le tableau de réglage relie un défaut observé à un paramètre à modifier. Il ne remplace pas l'essai, mais il organise la recherche. Il doit toujours modifier un seul paramètre à la fois, pour que l'effet soit attribuable.

| Symptôme | Paramètre à examiner en premier | Sens de la correction | Contrôle à faire |
|---|---|---|---|
| gouttes trop grosses | vitesse ou durée de cisaillement | augmenter, par paliers | taille de goutte |
| distribution large | homogénéité du cisaillement | réduire la zone morte | distribution |
| crémage rapide | taille de goutte, refroidissement | réduire la taille, accélérer la fin | observation à 24 h |
| inversion | température de fabrication | rester sous le PIT | type par dilution |
| aspect blanc mousseux | incorporation d'air | réduire vitesse, dégazer | densité |
| grain | fusion ou refroidissement | fondre plus, rampe régulière | microscopie |

Le tableau sert de point de départ. Un défaut peut avoir plusieurs causes ; le premier réglage à changer est celui dont l'effet est le plus probable, mesuré par la littérature ou l'expérience du laboratoire.

## 18. Le procédé dans la chaîne de décision

Le procédé n'est pas une étape isolée. Il découle de la formule, puis influence la formule. Une taille de goutte cible détermine une quantité minimale de tensioactif. Une température de fabrication détermine le HLB effectif. Un temps d'ajout détermine la structure. La décision de procédé s'appuie donc sur les parties précédentes : la partie 03 pour les régimes, la partie 04 pour le HLB, et la partie 06 pour la mesure de taille et de texture.

Une décision de procédé doit donc être écrite avec sa justification : pourquoi cette température, pourquoi ce moyen, pourquoi cette durée. Un réglage hérité sans justification est fragile : il fonctionne jusqu'à ce qu'une matière, un équipement ou un opérateur change.
## 19. Atelier : l'énergie spécifique d'un lot

Cet atelier relie un réglage de cisaillement à une énergie par kilogramme, pour comparer deux lots de tailles différentes. Il se fait à la calculette, avec les valeurs de la fiche de procédé.

**Données de départ (exemple pédagogique).** Lot de 800 g. Puissance moyenne mesurée au wattmètre : 60 W. Durée de cisaillement : 150 s. Température de la phase : 65 °C.

**Étape 1 — énergie totale.** E = P × t = 60 W × 150 s = 9 000 J.

**Étape 2 — masse.** m = 0,800 kg.

**Étape 3 — énergie spécifique.** E/m = 9 000 ÷ 0,800 = 11 250 J/kg, soit 11,25 kJ/kg.

**Étape 4 — comparaison.** Un second lot de 2 kg, dispersé à 60 W pendant 150 s, reçoit 9 000 J pour 2 kg, soit 4,5 kJ/kg. Pour obtenir la même énergie spécifique, il faut 375 s, soit 60 W × 375 s = 22 500 J pour 2 kg, qui donnent bien 11,25 kJ/kg.

**Point à retenir.** L'énergie spécifique n'est pas un résultat ; elle est un moyen de comparer des réglages. Deux lots de même énergie spécifique n'ont pas forcément la même taille de goutte, car la répartition du cisaillement dans la cuve change avec le volume. La mesure de taille reste le critère.

## 20. Atelier : plan de réglage en trois paliers

Un réglage de procédé se construit en paliers, et non par essais aléatoires. Le plan ci-dessous est un modèle à adapter.

1. **Palier 1 — réglage grossier.** Trois vitesses (faible, moyenne, forte) à durée fixe, sur une même formule et une même température. Objectif : repérer la zone où la taille de goutte change.
2. **Palier 2 — réglage fin.** Dans la zone repérée, cinq durées, à vitesse fixe. Objectif : trouver le plateau de taille, ou le point où elle ne baisse plus.
3. **Palier 3 — confirmation.** Trois lots indépendants au réglage retenu, avec mesure de taille et d'aspect à 24 h. Objectif : vérifier la reproductibilité.

**Exemple pédagogique.** Palier 1 : 3 vitesses, 120 s chacune. Taille moyenne : 9 µm, 6 µm et 5 µm. Palier 2 : dans la zone forte, 60, 90, 120, 150 et 180 s. Taille : 6,5, 5,4, 5,0, 4,9 et 4,9 µm. Le plateau commence vers 120 s : la durée retenue est 120 s, car 150 s et 180 s n'apportent rien. Palier 3 : trois lots à 120 s donnent 5,0, 5,2 et 4,9 µm, dans la tolérance de ±0,5 µm fixée pour ce projet.

**Règle.** Les seuils (tolérance, nombre de lots) doivent être fixés avant l'essai. Un seuil choisi après avoir vu les résultats n'a pas de valeur.

## 21. Atelier : lire une fiche de procédé

Une fiche de procédé bien remplie se lit comme une recette, avec ses unités et ses seuils. Le point de départ est de vérifier que chaque étape a une valeur, une unité et un moment.

**Exercice.** Une fiche indique : « émulsifier à 75 °C, cisaillement fort, 3 min ». Quatre manques apparaissent : la vitesse n'est pas précisée, la phase qui reçoit l'autre n'est pas nommée, la température de l'autre phase manque, et le moment d'ajout de l'actif thermosensible n'est pas indiqué.

**Réponse.** La fiche corrigée doit dire : vitesse de rotation (valeur et unité), phase dispersée et phase réceptrice, temps d'ajout, température de chaque phase, durée de maintien, moment d'ajout de l'actif. Une fiche qui ne précise pas ces points ne peut pas être reproduite par un autre opérateur.

## 22. Erreurs fréquentes en procédé

Les erreurs de procédé se répètent d'un laboratoire à l'autre. Les connaître évite de reconstruire le même défaut.

- **Mesurer la puissance nominale du moteur** au lieu de la puissance dissipée. L'énergie réelle est plus faible, surtout à faible viscosité.
- **Comparer des tailles de goutte** mesurées à des dilutions différentes. La dilution change la lecture de la distribution.
- **Émulsifier la phase huileuse à une température sous son point de fusion** : des grains de cire restent dans la crème.
- **Ajouter un actif thermosensible au-dessus de sa température limite**, par souci de dispersion.
- **Oublier de refroidir le cœur du lot**, en ne contrôlant que la double enveloppe.
- **Ajuster le pH après une émulsification faite pour un pH différent**, puis conclure à une instabilité de la formule.
- **Changer deux paramètres à la fois** dans un plan de réglage, puis attribuer l'effet à l'un des deux.
- **Ne pas consigner les temps d'ajout**, parce qu'ils semblent triviaux.

**Repère.** Une erreur de procédé se voit souvent dans la fiche avant de se voir dans le produit. Relire la fiche avant de fabriquer est la vérification la moins coûteuse.

## 23. Sécurité procédé : chaleur et pression

Le procédé d'émulsification présente des risques propres : brûlures par phases chaudes, projections lors de l'ouverture de cuves sous pression, échauffement des moteurs et des sondes, exposition aux vapeurs de solvants lors de la fusion des matières grasses.

Les règles de base sont les suivantes. Les phases chaudes sont manipulées avec des équipements de protection adaptés. Les cuves sous pression ne sont ouvertes qu'après retour à la pression atmosphérique, selon la procédure de l'équipement. Les moteurs et les sondes sont arrêtés et refroidis avant nettoyage. La zone de fusion est ventilée, et les fiches de données de sécurité des matières sont consultées avant chauffage.

Pour un homogénéisateur haute pression, la sécurité commence avant la mise en marche : vérifier le joint, la valve, la connexion et la limite de pression. Une fuite à haute pression peut projeter un jet dangereux. Ne jamais placer la main près d'une valve sous pression.

**Point de vigilance.** La température de fin de fabrication peut être élevée. Une émulsion sortant d'un homogénéisateur est souvent très chaude ; son refroidissement doit être planifié, et son transfert ne doit pas se faire dans un récipient fragile à la chaleur.

## 24. Le procédé à chaud : risques particuliers

La fabrication à chaud ajoute trois risques au procédé. D'abord, la dégradation thermique des actifs et des conservateurs, qui peut réduire l'efficacité et créer des produits de dégradation. Ensuite, l'évaporation de l'eau, qui modifie la concentration de la formule si la cuve n'est pas fermée ou équipée d'un condenseur. Enfin, la formation de mousse et de bulles, déjà vue en section 14.

La compensation de l'évaporation est un point de procédé à décrire. Une cuve ouverte à 80 °C peut perdre plusieurs pourcents d'eau en quelques dizaines de minutes. Une correction par ajout d'eau chaude après émulsification doit être prévue dans la fiche, avec le volume et la température.

**Exemple pédagogique.** Une formule de 500 g fabriquée à 80 °C dans une cuve ouverte pendant 40 min perd 12 g d'eau. La formule finale n'est donc plus à 100 %. La fiche prévoit une compensation de 12 g d'eau chaude à 80 °C, ajoutée après émulsification, ou une fermeture de cuve avec condenseur, selon la validation.

## 25. Le procédé à froid : risques particuliers

La fabrication à froid évite la plupart des risques thermiques, mais elle expose à d'autres défauts. Le principal est la dispersion insuffisante : l'énergie apportée à température ambiante ne casse pas toujours les gouttes assez fines. Il faut alors plus de tensioactif, une agitation plus forte, ou un rapport de phases différent.

La fabrication à froid se contrôle plus difficilement dans le temps : la structure n'est pas figée par un refroidissement, elle évolue en quelques heures. L'observation doit donc être répétée à différents moments : fin de fabrication, 2 h, 24 h, 7 jours.

Un autre risque concerne la matière première : une huile ou un actif qui change de viscosité avec la saison peut modifier le résultat d'un procédé à froid. La température de la matière première doit être notée, car elle conditionne l'efficacité du cisaillement.

## 26. Un exemple complet de procédé

Cet exemple reprend les étapes vues dans les sections précédentes, sur une émulsion O/W à 500 g, fabriquée à chaud.

**Formule (exemple pédagogique).** Phase huileuse : 15 % de corps gras et de cire, 3 % de tensioactif lipophile. Phase aqueuse : 78 % d'eau, 2 % d'émulsifiant hydrophile, 2 % d'humectant. Conservateur et actif ajoutés en fin de fabrication.

**Procédé.**
1. Phase huileuse fondue à 78 °C, sans dépasser 80 °C.
2. Phase aqueuse chauffée à 75 °C, pH ajusté avant émulsification.
3. Phase huileuse ajoutée à la phase aqueuse en 4 min, sous rotor-stator à 8 000 tr/min (valeur d'exemple, à valider sur l'équipement).
4. Cisaillement maintenu 3 min après l'ajout.
5. Refroidissement à 1 °C/min jusqu'à 50 °C, puis à température ambiante.
6. Actif et conservateur ajoutés à 40 °C maximum.
7. Compensation de l'eau évaporée, mesurée à la pesée.

**Contrôles.** Taille de goutte en fin de cisaillement, aspect et pH à 24 h, densité du lot, observation à 7 jours.

**Lecture.** Chaque étape a une valeur, une unité et un moment. Si le lot échoue, les étapes se lisent dans l'ordre pour trouver la cause, sans changer deux paramètres en même temps.

## 27. Le procédé et la reproductibilité

La reproductibilité d'un procédé se mesure en répétant le même réglage sur des lots indépendants. Trois lots donnent une première indication, cinq lots une meilleure. Le critère doit être défini avant l'essai : par exemple, une taille moyenne dans ±0,5 µm pour 100 % des lots, ou un écart-type donné.

Un procédé reproductible ne garantit pas un produit identique si la matière première varie. Il faut donc distinguer deux sources de variation : celle du procédé et celle des matières. Un plan qui fait varier les deux à la fois ne permet pas de les séparer.

**Repère.** Une fois le réglage retenu, notez la matière première utilisée avec son numéro de lot. Le procédé n'est reproductible que pour une matière donnée.

## 28. Le contrôle de la taille après émulsification

La taille de goutte est le premier indicateur du procédé. Elle se mesure après émulsification, à une dilution fixée et dans une solution compatible avec la méthode. La méthode est décrite dans la partie 06 ; ici, retenons seulement qu'une mesure doit être faite au même moment, à la même dilution, et sur le même appareil pour être comparable.

Le contrôle de taille est aussi un outil de décision. Si la taille dépasse le seuil après cisaillement, il est inutile d'attendre la fin de fabrication : il faut prolonger le cisaillement ou revoir le réglage. Si la taille est dans la cible, la fabrication peut se poursuivre.

## 29. Quand arrêter le cisaillement

Un cisaillement trop long dégrade la formule. Il échauffe, incorpore de l'air, et peut casser les polymères. Il est donc utile de savoir quand arrêter. La règle pratique est de s'arrêter quand la taille a atteint le plateau mesuré au palier 2 de la section 20, et non quand l'opérateur juge que l'aspect est « assez homogène ».

**Exemple pédagogique.** Un plateau de taille est atteint à 120 s. Un opérateur prolonge à 240 s, par précaution. La taille reste à 4,9 µm, mais la température a monté de 3 °C et la viscosité a baissé de 15 %. Le lot est plus fluide, donc plus difficile à stabiliser dans le pot.

## 30. Procédé, formule et décision

Une décision de procédé relie trois éléments : la formule, la taille de goutte et la stabilité. Une fois la formule fixée, le procédé est le levier qui permet d'atteindre la taille cible. La stabilité confirme que la taille choisie suffit. Si elle ne suffit pas, il faut revoir la formule, pas seulement augmenter le cisaillement.

Cette logique se retrouve dans la décision écrite : formule, procédé retenu, mesure de taille, résultat de stabilité, et conclusion. La partie 08 de cette formation reprend cette logique pour la décision d'un dossier complet.
## 31. Le rotor-stator en détail : géométrie et vitesse périphérique

Le rotor-stator est souvent choisi sans qu'on sache ce qui le rend efficace. Son action dépend de la géométrie de la tête, de sa position dans la cuve et de la vitesse à laquelle la périphérie du rotor se déplace. C'est cette dernière grandeur, et non la vitesse de rotation seule, qui permet de comparer deux têtes de tailles différentes.

La vitesse périphérique se calcule ainsi : v = π × D × N, où D est le diamètre du rotor en mètres et N la vitesse de rotation en tours par seconde. Elle s'exprime en m/s. Pour un rotor de 40 mm tournant à 8 000 tr/min, soit 133 tr/s, la vitesse périphérique est π × 0,040 × 133 ≈ 16,7 m/s. Le même rotor à 4 000 tr/min donne environ 8,4 m/s. La division par deux de la vitesse de rotation divise donc par deux la vitesse périphérique, et réduit l'intensité de cisaillement dans l'entrefer.

L'entrefer, c'est-à-dire la distance entre rotor et stator, est un autre paramètre. Un entrefer étroit augmente le cisaillement, mais il limite le débit et peut s'encrasser avec des phases contenant des particules. Un entrefer large réduit le cisaillement, mais favorise la recirculation. Les têtes à entrefer fixe sont généralement comparées à leur fabricant ; les têtes à entrefer réglable permettent de tester plusieurs valeurs sur un même équipement.

La position de la tête compte autant que sa géométrie. Une tête placée au centre de la cuve, légèrement décentrée, crée une recirculation qui renouvelle le fluide au voisinage de la fente. Une tête placée trop haut aspire de l'air. Une tête trop près du fond crée une zone morte où les phases ne se mélangent pas. La position se note dans la fiche de procédé, en distance depuis le fond ou depuis la surface.

**Repère.** Pour transférer un réglage d'une tête à une autre, comparez d'abord les vitesses périphériques, puis les débits et les positions. Une vitesse périphérique identique ne garantit pas une même taille de goutte, mais elle donne un point de départ plus justifié qu'une vitesse de rotation identique.

**Exemple pédagogique.** Une tête de 25 mm tourne à 10 000 tr/min pour un lot pilote : v = π × 0,025 × 167 ≈ 13,1 m/s. Pour une tête de 50 mm sur la ligne de production, la même vitesse périphérique demande N = 13,1 ÷ (π × 0,050) ≈ 83 tr/s, soit environ 5 000 tr/min. La vitesse de rotation a été divisée par deux pour garder le même cisaillement moyen au bord du rotor.

## 32. Homogénéisation haute pression : pression, passages et température

L'homogénéisateur haute pression fait passer la phase, sous forte pression, à travers une valve de faible section. Les gouttes sont déformées et cassées dans la zone de rétrécissement, puis dans la détente. Trois paramètres comptent : la pression de consigne, le nombre de passages et la température de sortie.

La pression fixe l'intensité des contraintes. Une augmentation de pression réduit en général la taille des gouttes, mais avec des rendements décroissants : au-delà d'un certain niveau, le gain devient faible et l'échauffement croît. Les appareils de laboratoire et de production ont des plages de pression différentes. Les valeurs indiquées dans la fiche doivent toujours être accompagnées de l'appareil et de la valve utilisés.

Le nombre de passages est le nombre de fois où la phase traverse la valve. Un premier passage produit une dispersion grossière ; un second passage, puis un troisième, affinent la distribution. Au-delà d'un certain nombre de passages, la taille se stabilise, et la formule peut être dégradée par l'échauffement cumulé. La courbe taille en fonction du nombre de passages se trace sur trois ou quatre points.

La température de sortie est la température du fluide à la fin de l'homogénéisation. Elle est plus élevée que la température d'entrée, car l'énergie de cisaillement se dissipe en chaleur. Pour une émulsion sensible, la température de sortie se maîtrise par un échangeur, et la mesure se fait juste après la valve.

**Points de vigilance.** La valve peut se colmater avec des particules, des cristaux de cire ou des polymères mal hydratés. Un colmatage augmente la pression sans améliorer la dispersion : il faut alors contrôler la pression d'alimentation et la propreté du fluide avant passage. La pression sortie de la valve peut aussi fuir par les joints, ce qui modifie le réglage réel sans le signaler sur l'afficheur.

**Exemple pédagogique.** Une émulsion O/W est passée à 300 bar : taille moyenne 0,9 µm au premier passage, 0,6 µm au second, 0,55 µm au troisième. Le troisième passage n'apporte pas de gain significatif ; le réglage retenu est deux passages à 300 bar. La température de sortie passe de 55 °C à 68 °C sur les deux premiers passages : le contrôle de température devient nécessaire.

## 33. Ultrasons : amplitude, sonde et cavitation

Les ultrasons créent des bulles de cavitation dans le liquide. Les bulles grossissent, puis implosent, et génèrent des microjets et des ondes de choc qui cassent les gouttes. L'efficacité dépend de l'amplitude de la sonde, de sa profondeur d'immersion, du volume et de la température.

Le réglage se fait par l'amplitude, exprimée en pourcentage de la puissance maximale, et par la durée d'impulsion, si l'appareil le permet. Une amplitude élevée augmente l'effet, mais aussi l'échauffement et l'érosion de la sonde, qui peut libérer des particules de titane dans la formule. Ce point est à noter dans la fiche, et il impose un contrôle de la sonde à intervalles réguliers.

La position de la sonde compte : elle doit être immergée au bon niveau et loin des parois. Une sonde trop haute crée de la mousse ; une sonde trop basse heurte la cuve. Pour un volume donné, la profondeur d'immersion se fixe une fois et se note.

**Repère.** Les ultrasons conviennent bien aux petits volumes et à la recherche. Leur transfert vers un grand volume demande une nouvelle étude, car la répartition des ondes ne se conserve pas. Ne pas extrapoler un réglage de laboratoire à 50 mL vers un lot de 50 L sans essai.

## 34. Dispersion de poudres et d'épaississants

Les poudres (polymères, gommes, certains actifs) se dispersent mal si elles sont jetées dans l'eau d'un coup : elles forment des grumeaux dont la surface s'hydrate avant le cœur, et qui ne se défont plus. La règle est de disperser la poudre lentement, dans un vortex, en la saupoudrant à la surface, puis de la laisser s'hydrater sans cisaillement excessif.

La dispersion se déroule en trois temps. D'abord, la poudre est mouillée, ce qui suppose qu'elle n'est pas hydrophobe et qu'elle n'agglomère pas. Ensuite, elle s'hydrate, ce qui prend du temps et dépend de la température et du pH. Enfin, elle gonfle et développe la viscosité. Le cisaillement fort doit intervenir avant le gonflement, pour casser les agglomérats ; après gonflement, il dégrade les chaînes.

La température d'hydratation est propre à chaque polymère. Certains se dispersent mieux à froid, d'autres exigent une chauffe modérée. La fiche fournisseur donne la plage recommandée ; elle doit être suivie.

**Exemple pédagogique.** Un épaississant est ajouté par saupoudrage à 1 % dans 400 g d'eau à 25 °C, sous agitation modérée, en 3 min. Après 30 min de repos sans cisaillement, la viscosité est stable. La même poudre jetée d'un coup, sous forte agitation, forme des grumeaux visibles, dont la viscosité finale est de 40 % inférieure.

## 35. Dégazage sous vide et protection contre l'oxydation

Le dégazage élimine l'air incorporé pendant le cisaillement. Il se fait en plaçant la cuve sous un vide léger, pendant quelques minutes, sous agitation lente. Le vide fait remonter les bulles, qui éclatent en surface. Un vide trop fort fait bouillir l'eau à température élevée, ce qui est à éviter : le réglage doit rester sous le point d'ébullition à la température du lot.

L'air est aussi un facteur d'oxydation. Une huile insaturée, un actif sensible à l'oxygène ou un extrait végétal peuvent se dégrader plus vite en présence d'air. La protection passe par un dégazage efficace, une atmosphère d'azote lors des ajouts sensibles, et un stockage à l'abri de la lumière. Ces mesures complètent, sans remplacer, les antioxydants de la formule.

**Repère.** Un dégazage se consigne par sa durée, son niveau de vide et sa température. Une absence de dégazage doit aussi être consignée, avec sa raison.

## 36. Le procédé des émulsions W/O

Les émulsions W/O se fabriquent avec la phase aqueuse dispersée dans la phase huileuse continue. Le procédé diffère de l'O/W sur plusieurs points. La phase aqueuse est ajoutée lentement à la phase huileuse, car une addition rapide forme des gouttes d'eau grossières qui sédimentent. La viscosité de la phase continue est plus forte, ce qui exige un cisaillement plus soutenu.

Le rapport eau/huile est souvent plus faible que dans une O/W. Quand la fraction d'eau augmente, la structure passe par des états intermédiaires, et une inversion involontaire peut se produire si la température ou la composition change. La partie 03 a traité ce point, et le procédé doit en tenir compte : une W/O doit rester dans son domaine pendant toute la fabrication.

Le refroidissement d'une W/O est lui aussi délicat. Une descente trop rapide peut figer une structure grossière, et une descente trop lente peut laisser des gouttes d'eau migrer. La rampe de refroidissement est un paramètre de qualité, comme pour l'O/W.

**Exemple pédagogique.** Une W/O à 25 % d'eau est fabriquée en ajoutant l'eau en 10 min à la phase huileuse, sous rotor-stator, à 65 °C. Une variante avec ajout en 2 min donne des gouttes d'eau de 12 µm contre 4 µm, et une sédimentation visible à 48 h.

## 37. Transfert d'échelle : ce qui se conserve et ce qui change

Le transfert d'un laboratoire à un atelier ne se fait pas en multipliant les quantités. Plusieurs grandeurs changent avec le volume : le rapport surface/volume, le temps de chauffe et de refroidissement, la répartition du cisaillement, la durée du mélange et la qualité de la mesure. Une règle simple ne suffit donc pas, et le transfert doit être étudié par paliers.

Ce qui se conserve, en principe, est la composition, le HLB calculé, le pH et l'ordre d'addition. Ce qui change est la géométrie, la vitesse périphérique, le temps de passage et la vitesse de refroidissement. Le plan de transfert doit donc identifier les paramètres qui conditionnent la taille de goutte et les paramètres qui ne changent que la cinétique.

Une erreur fréquente consiste à conserver la même énergie spécifique pour un lot plus grand. L'énergie spécifique est une aide à la comparaison, mais la répartition du cisaillement dans une cuve de 50 L n'est pas celle d'une cuve de 500 mL. Le critère de transfert reste la taille de goutte et la stabilité.

## 38. Plan de transfert en trois lots

Le transfert se fait en trois lots, chacun avec une mesure. Le premier lot pilote reprend le réglage de laboratoire, à volume agrandi, avec les mêmes moyens si possible. Il sert à repérer les écarts de comportement : temps de chauffe, cisaillement, refroidissement, pertes par évaporation. Le deuxième lot corrige ces écarts avec un réglage ajusté. Le troisième lot confirme le réglage à la taille cible, avec la reproductibilité définie.

Chaque lot est comparé au précédent sur les mêmes critères : taille de goutte, distribution, viscosité, densité, pH, aspect à 24 h. Un écart sur l'un des critères déclenche une analyse, pas un ajustement immédiat.

**Exemple pédagogique.** Un lot de 500 g au laboratoire donne 5 µm. Le lot pilote de 5 kg, avec le même rotor-stator à vitesse périphérique égale, donne 7 µm. L'analyse montre une zone morte en bas de cuve, et une durée de chauffe plus longue. Le lot 2, avec une tête repositionnée et une durée d'ajout plus lente, donne 5,3 µm. Le lot 3 confirme 5,1 µm, 5,4 µm et 5,0 µm.

## 39. Fenêtre de travail et tolérances de procédé

Une fenêtre de travail est l'ensemble des valeurs de paramètres pour lesquelles le produit reste dans ses critères. Elle se trace en faisant varier deux paramètres à la fois, par exemple la température et la vitesse, et en notant les zones où la taille et la stabilité sont acceptables. Une fenêtre étroite signifie un procédé sensible ; une fenêtre large, un procédé robuste.

La fenêtre se construit par un plan à deux facteurs, sur quelques points. Elle ne remplace pas un plan complet, mais elle donne une vue suffisante pour fixer les tolérances. Les tolérances de la fiche de procédé doivent se situer à l'intérieur de la fenêtre, avec une marge.

**Repère.** Une tolérance trop serrée rend le procédé impossible à tenir en atelier ; une tolérance trop large laisse passer des lots hors critères. La tolérance se justifie par la fenêtre, et non par un chiffre rond.

## 40. Contrôle statistique simple du procédé

Le contrôle statistique du procédé suit la dérive d'une grandeur dans le temps. Pour la taille de goutte, on trace la moyenne de chaque lot sur une carte de contrôle, avec une ligne centrale et des limites. Les limites usuelles sont à ±3 écarts-types de la moyenne historique, à condition qu'elle soit établie sur un nombre suffisant de lots.

Une dérive se repère par une série de points d'un même côté de la ligne centrale, ou par un point hors limites. Dans les deux cas, la cause est recherchée avant de changer le réglage. Le contrôle statistique ne donne pas la cause ; il signale qu'il faut en chercher une.

**Exemple pédagogique.** Sur dix lots, la taille moyenne est de 5,0 µm, avec un écart-type de 0,1 µm. Les limites sont à 4,7 et 5,3 µm. Les lots 8, 9 et 10 sont à 5,2, 5,3 et 5,4 µm : trois points consécutifs au-dessus de la ligne centrale, dont le dernier hors limite. Une cause est recherchée sur la matière première, la température et l'équipement avant de corriger.

## 41. Opérateurs, formation et gestes

Le procédé dépend aussi du geste. Deux opérateurs peuvent suivre la même fiche et obtenir des résultats différents, si la position de la tête, la vitesse d'ajout ou la lecture de la température ne sont pas maîtrisées. La formation au procédé doit donc combiner la lecture de la fiche et la pratique sous supervision.

La formation comporte trois volets : la compréhension des paramètres, la réalisation d'un lot sous contrôle, et l'évaluation de la reproductibilité d'un opérateur sur trois lots. Un opérateur qui ne reproduit pas un lot à ±0,5 µm doit être accompagné, et non blâmé ; la cause est souvent un geste, pas une faute.

## 42. Changement de procédé : une modification contrôlée

Un procédé validé peut devoir changer : nouvel équipement, nouvelle matière première, nouveau volume, nouvelle contrainte de production. Tout changement doit suivre une procédure écrite : description du changement, justification, essai de comparaison, décision, mise à jour de la fiche, et information des personnes concernées.

Un changement non documenté est la première cause de dérive inexpliquée. Un opérateur qui modifie la vitesse « pour gagner du temps » crée un procédé qui n'est plus celui de la fiche, même si le produit semble identique. La règle est simple : le procédé est celui qui est écrit, et toute modification passe par la procédure.

**Repère.** Chaque changement reçoit un numéro, une date et une version de fiche. Le lot fabriqué avec le nouveau procédé porte la nouvelle version, pour que l'analyse de dérive puisse distinguer les deux.
## 43. Les matières premières dans le procédé

Une matière première change le procédé même quand la fiche de formule ne change pas. Un corps gras stocké dans un entrepôt chaud peut arriver partiellement cristallisé. Une poudre humide peut former des grumeaux. Une huile oxydée peut modifier la viscosité et le comportement des tensioactifs. Le procédé doit donc tenir compte de l'état réel des matières à leur arrivée.

Trois points sont à noter à réception. Le premier est la température de stockage, qui détermine le temps de fusion. Le deuxième est l'humidité des poudres, qui conditionne leur dispersion. Le troisième est le numéro de lot, qui permet de relier un défaut de procédé à une matière précise. Une matière dont l'aspect a changé depuis le dernier lot doit être signalée avant fabrication, et non après.

**Repère.** Une matière qui fond plus lentement que d'habitude n'est pas forcément « de mauvaise qualité » : elle peut avoir été stockée à une température plus basse. La vérification se fait par la fiche de stockage et la température de fusion annoncée, pas par la seule impression visuelle.

## 44. Qualité de l'eau et ordre d'addition

L'eau de procédé contient des ions dont la concentration varie selon la source. Le calcium et le magnésium, en particulier, interagissent avec certains tensioactifs anioniques et avec les polymères. La partie 02 de cette formation a présenté ce point pour les matières. Au procédé, il faut retenir que l'eau est une matière, et qu'elle se consigne comme telle, avec son origine et sa dureté si elle est mesurée.

L'ordre d'addition est lié à l'eau. Un polymère dispersé dans une eau dure peut se comporter différemment d'un polymère dispersé dans une eau déminéralisée. Une règle prudente consiste à disperser l'épaississant dans l'eau à la même qualité que celle de la fabrication, et à mesurer la viscosité du produit fini avec la même eau.

**Exemple pédagogique.** Un gel à 0,8 % de polymère est préparé avec une eau de dureté moyenne, puis avec une eau déminéralisée. Dans la première version, la viscosité est inférieure de 25 %. La fiche indique désormais la qualité d'eau et son contrôle à réception.

## 45. Refroidissement en cuve : mesurer au cœur

Dans une cuve de plusieurs dizaines de litres, la température n'est pas uniforme. La paroi refroidit plus vite que le centre, et le haut de la cuve diffère du fond. Une mesure faite sur la double enveloppe, ou sur la paroi, ne donne pas la température du lot. Le refroidissement se pilote donc sur une sonde placée au cœur du volume, à mi-hauteur.

Le gradient thermique dépend de l'agitation pendant le refroidissement. Une agitation lente homogénéise la température, mais elle peut laisser se former des couches de surface. Une agitation trop forte réchauffe le lot et introduit de l'air. Le choix d'une vitesse d'agitation de refroidissement se fait par essai, et se consigne avec la rampe.

**Repère.** La fin de refroidissement se déclare quand le cœur du lot est au-dessous de la température de fin fixée, pas quand la double enveloppe est atteinte. Cette règle évite les lots qui ont encore une structure mobile à leur sortie de cuve.

## 46. L'inversion de phase en pratique

La méthode d'inversion de phase, présentée en section 9, se met en œuvre en trois temps. D'abord, on forme une émulsion à une température proche du PIT, où la courbure de l'interface favorise de très petites gouttes. Ensuite, on ajoute la phase dispersée complémentaire, ou on dilue l'émulsion avec de l'eau froide, pour franchir l'inversion. Enfin, on refroidit rapidement pour fixer la structure.

La difficulté tient à la précision du contrôle. Une température trop basse ne donne pas les gouttes fines ; une température trop haute provoque une inversion trop tôt. La fenêtre est étroite, et elle se déplace avec la composition, la salinité et la proportion de phase grasse. La méthode demande donc un essai préalable pour chaque formule, et une mesure de PIT dans les conditions du lot.

**Exemple pédagogique.** Un système à PIT mesuré de 68 °C est émulsifié à 66 °C, puis dilué avec de l'eau froide en 5 min, sous agitation. La taille moyenne obtenue est de 0,3 µm. À 72 °C, la même formule s'inverse pendant l'ajout, et donne une W/O grossière. La fenêtre se situe donc quelques degrés sous le PIT, et non au PIT.

## 47. Mesure de viscosité pendant et après le procédé

La viscosité permet de suivre le procédé : elle augmente à mesure que la structure se forme, elle chute lors d'une surchauffe, elle change avec le pH et le sel. Une mesure de viscosité en fin de cisaillement, à température fixe, donne une valeur comparable d'un lot à l'autre.

La viscosité se mesure à une température précise, car elle varie fortement avec elle. Elle se mesure aussi au même volume, dans le même récipient, avec le même mobile, à la même vitesse. Les méthodes de mesure sont détaillées dans la partie 06. Ici, retenons qu'une mesure de viscosité sans température ni géométrie notées n'est pas exploitable.

**Repère.** Une viscosité qui baisse de plus de 10 % après refroidissement peut signaler une structure non fixée, une surchauffe, ou une dégradation du polymère. Le diagnostic demande de comparer avec les lots précédents et de noter les étapes de procédé concernées.

## 48. Enregistrement et traçabilité du procédé

Un enregistrement de procédé doit être daté, signé et complet. Il doit pouvoir être relu par une personne qui n'a pas fabriqué le lot, et retrouver la décision de chaque réglage. Les enregistrements papier sont acceptés s'ils sont lisibles et conservés ; les enregistrements électroniques doivent comporter l'horodatage et la signature de l'opérateur.

La traçabilité relie le lot à la fiche de procédé, aux matières (numéros de lot), aux équipements (identifiant et étalonnage), et aux contrôles (valeurs, opérateur, heure). Un lot dont l'un de ces liens manque ne peut pas être justifié pleinement, même si le produit est conforme.

Les exigences de traçabilité sont développées dans la formation 07, partie 07 (atelier BPL). Ici, retenons qu'un enregistrement se corrige par une mention barrée et datée, jamais par effacement.

## 49. Dépannage : de l'observation à la cause

Le dépannage suit une démarche en trois étapes : observer précisément, classer le défaut, proposer une hypothèse de procédé à tester. Le tableau suivant regroupe les défauts les plus fréquents.

| Observation | Hypothèses de procédé | Premier contrôle |
|---|---|---|
| crémage en 24 h | taille trop grosse, refroidissement lent | taille de goutte après cisaillement |
| sédimentation de particules | agitation insuffisante, poudre mal dispersée | observation et dispersion de la poudre |
| inversion pendant la fabrication | température au-dessus du PIT | température des phases pendant l'ajout |
| grain ou granulosité | cire non fondue, refroidissement brusque | aspect au microscope, température de fusion |
| mousse et bulles | cisaillement trop haut, air incorporé | position de la tête, dégazage |
| viscosité qui chute | surchauffe, pH modifié, polymère dégradé | pH et viscosité à température fixe |
| odeur ou couleur qui changent | oxydation, dégradation thermique | température maximale atteinte, dégazage |

**Règle.** Ne changez qu'une hypothèse à la fois, et notez le résultat avant de passer à la suivante. Un dépannage qui modifie plusieurs réglages à la fois donne un nouveau produit, et non une cause.

## 50. Coûts du procédé : énergie, temps et pertes

Le coût du procédé se compose de l'énergie, du temps de fabrication, des pertes et de la main-d'œuvre. Pour un lot de laboratoire, l'énergie est souvent négligeable ; pour un lot de production, elle devient un poste à part entière, et la durée de cisaillement a un coût direct.

**Exemple pédagogique.** Un lot de 200 kg est dispersé pendant 15 min à 15 kW de puissance moyenne. L'énergie est de 15 × 0,25 = 3,75 kWh. À un prix d'exemple de 0,20 €/kWh, le coût énergétique est de 0,75 €. Le même lot, dispersé 30 min, coûte 1,50 € en énergie, avec un risque d'échauffement accru. La différence de coût est faible ; la différence de qualité peut être importante.

Les pertes au transfert sont souvent plus coûteuses. Une cuve qui retient 4 % de sa charge sur un lot de 200 kg perd 8 kg de produit. Ces pertes se réduisent par un dimensionnement de cuve et de pompe adapté, et par une procédure de rinçage consignée.

## 51. Atelier : bilan de matière d'un lot

Cet atelier calcule les masses réelles à chaque étape, pour repérer les pertes et corriger la formule.

**Données (exemple pédagogique).** Charge théorique : 1 000 g. Pesée après transfert : 960 g. Pesée après refroidissement et prélèvements : 935 g. Prélèvements de contrôle : 15 g.

**Étape 1 — perte au transfert.** 1 000 − 960 = 40 g, soit 4,0 %.
**Étape 2 — perte au refroidissement et à l'évaporation.** 960 − 935 − 15 = 10 g, soit 1,0 % de la charge initiale (10 ÷ 1 000 × 100 = 1,0 %), après correction des prélèvements.
**Étape 3 — masse finale utile.** 935 g, soit 93,5 % de la charge théorique.

**Conclusion.** La perte totale, prélèvements compris, est de 6,5 % (dont 1,5 % de prélèvements de contrôle, et 5,0 % de pertes réelles au transfert et au refroidissement). La compensation d'évaporation (section 24) doit être ajoutée à la fiche, et la perte au transfert (4 %) doit être réduite par un rinçage contrôlé. La formule finale est alors recalculée à partir de la masse réelle, et non de la masse théorique.

## 52. Liens avec les autres parties

Le procédé s'appuie sur les parties précédentes et prépare les suivantes. La partie 01 a donné les principes : tension interfaciale, Laplace et PIT. La partie 02 a présenté les matières et leur comportement. La partie 03 a posé les régimes O/W, W/O et HIPE, qui déterminent les réglages. La partie 04 a fixé le HLB et le rHLB, qui conditionnent le procédé.

La partie 06 traitera la mesure de taille, la viscosité et la texture ; le procédé produit les gouttes, la mesure les qualifie. La partie 07 aborde les travaux pratiques de microscopie et de centrifugation, qui servent à vérifier un réglage. La partie 08 traite l'étude industrielle, la mise à l'échelle et le diagnostic, qui reprennent les principes de transfert de cette partie.

En pratique, la lecture de la partie suit cet enchaînement. Commencez par la section 1 pour l'énergie, puis les sections 3 et 4 pour le cisaillement et les moyens. Lisez ensuite la section 9 avant toute fabrication à chaud, car le PIT conditionne le réglage de température. Les ateliers des sections 19 à 21 permettent de tester les calculs sur papier avant de toucher à un équipement. Les sections 31 à 42 approfondissent les moyens et le transfert ; elles sont utiles avant tout changement d'échelle.

Les sections 43 à 59 traitent les conditions autour du procédé : matières, eau, refroidissement, mesure et conditionnement. Elles sont souvent sous-estimées, alors qu'elles expliquent une part importante des écarts constatés en atelier. Les exercices et cas de la fin ne demandent pas de connaissance supplémentaire ; ils demandent de relier les sections entre elles.

Une question de contrôle revient tout au long de la partie : quel paramètre a été modifié, quelle mesure le confirme, et quelle décision en découle ? Si cette question peut être répondue par écrit pour chaque lot, la partie est comprise, quel que soit le moyen de fabrication utilisé.
## 53. Cas de réflexion 19 : une mousse qui persiste

Une émulsion O/W fabriquée depuis des mois sans problème présente, après le remplacement d'une pompe de transfert, une mousse persistante en cuve. La formule n'a pas changé, et la température de fabrication est la même. La mousse disparaît lentement, mais elle reste visible plusieurs heures au moment du conditionnement.

**Questions.** Quelle est l'hypothèse la plus probable ? Quel contrôle permet de la vérifier avant de modifier la formule ?

**Discussion.** La pompe nouvelle a peut-être une aspiration plus forte, ou un point d'entrée d'air plus bas, qui incorpore davantage d'air pendant le transfert. Le contrôle consiste à observer la mousse à l'entrée de la pompe, puis à mesurer la densité du lot avant et après transfert. Si la densité baisse après pompage, l'air est incorporé pendant le transfert, et non pendant la dispersion. La correction porte alors sur la pompe (vitesse, joint d'aspiration, hauteur de la prise) et sur la procédure de dégazage avant conditionnement, et non sur la formule.

**Point de méthode.** Le cas montre une règle générale : un changement d'équipement, même sans lien apparent avec le cisaillement, peut modifier la structure du produit. Le contrôle doit suivre la matière, de la cuve au conditionnement.

## 54. Cas de réflexion 20 : un lot pilote qui se crème

Un lot pilote de 10 kg fabriqué selon la fiche de laboratoire se crème au bout de quatre jours. Le lot de laboratoire, à 500 g, est resté stable sur trois mois. L'équipe propose trois hypothèses : la taille de goutte est trop grosse, la vitesse de refroidissement est trop lente, la température de la phase grasse était trop élevée.

**Questions.** Quel ordre d'essais proposez-vous ? Qu'est-ce qui doit être mesuré en premier ?

**Discussion.** La première mesure est la taille de goutte après cisaillement, car elle est la cause la plus directe du crémage. La deuxième est la température au cœur du lot pendant le refroidissement, qui n'est pas la même qu'au laboratoire (section 45). La troisième est la température de la phase grasse au moment de l'ajout, qui doit être vérifiée sur les enregistrements. Si la taille est dans la cible, les deux autres hypothèses deviennent prioritaires. Si la taille est trop grosse, le réglage de cisaillement est revu avant toute autre modification.

**Point de méthode.** Un lot pilote n'est pas un lot de laboratoire agrandi. Le temps de chauffe, la masse à refroidir et la répartition du cisaillement changent. Un résultat de laboratoire ne se transfère qu'après un lot pilote mesuré, comme indiqué en section 38.

## 55. Le procédé dans le plan qualité

Le procédé est une partie du plan qualité du produit. Il définit les points de contrôle en cours, les tolérances, les enregistrements et les actions à prendre en cas d'écart. Il s'articule avec les spécifications du produit fini : taille de goutte, pH, viscosité, densité, aspect, stabilité.

Un plan qualité efficace ne multiplie pas les contrôles. Il retient ceux qui détectent un défaut à temps : la température de la phase grasse avant ajout, la taille après cisaillement, le pH avant refroidissement, la densité après refroidissement. Chaque contrôle a une valeur cible, une tolérance, une action en cas d'écart et une personne responsable.

**Repère.** Un contrôle sans action définie ne sert à rien. Si la taille dépasse la limite, l'action doit être écrite : prolonger le cisaillement sous contrôle, ou mettre le lot en attente. L'opérateur ne doit pas décider seul d'une modification de procédé.

## 56. Nettoyage des équipements et procédé

Le nettoyage n'est pas une étape annexe. Un équipement mal nettoyé apporte des résidus d'un lot à l'autre : une cire qui a figé dans une valve, un polymère qui a séché sur une sonde, une huile rancie dans un joint. Ces résidus modifient le lot suivant, parfois de façon subtile.

Le nettoyage se conçoit par zone : cuve, tête de dispersion, valve, tuyauteries, joints, sondes. Chaque zone a sa procédure et sa vérification. La vérification la plus simple est une inspection visuelle, complétée parfois par un contrôle de rinçage ou un prélèvement sur la dernière eau de rinçage. Les produits de nettoyage doivent être compatibles avec les matériaux et les joints, et rincés complètement.

Le nettoyage entre deux formules différentes exige une attention particulière, surtout si l'une contient un tensioactif cationique ou un actif puissant. Le résidu d'une formule peut déstabiliser la suivante. La procédure de changement de formule doit prévoir un nettoyage renforcé, et un premier lot de contrôle.

**Exemple pédagogique.** Un lot de crème riche en cire est suivi d'un lot de lotion légère. Le premier lot laisse un résidu de cire dans la valve. Le second lot présente des particules au microscope et un grain au toucher. Le rinçage renforcé avec une eau chaude contrôlée résout le problème sans modifier la formule.

## 57. Questions de discussion

1. Une même formule, fabriquée à 75 °C ou à 85 °C, donne-t-elle le même produit ? Quelles mesures le montreraient ?
2. Pourquoi une vitesse de rotation identique ne garantit-elle pas une taille de goutte identique entre deux têtes de dispersion ?
3. Un procédé dont la fenêtre de travail est étroite doit-il être abandonné ? Quelles options existent ?
4. Quel est le risque d'ajuster le pH en fin de fabrication, et dans quels cas cela reste-t-il acceptable ?
5. Comment décider qu'un plateau de taille est atteint, sans prolonger inutilement le cisaillement ?
6. Quelle information minimale faut-il pour reproduire un lot fabriqué il y a deux ans ?

Les réponses se construisent à partir des sections de la partie. Elles doivent citer le paramètre concerné, la mesure qui le vérifie et la décision qui en découle.
## 58. Ce que le procédé doit prévoir pour la mesure de taille

La mesure de taille de goutte est décrite en partie 06. Le procédé doit cependant prévoir, à l'avance, les conditions qui rendent la mesure possible et comparable. Un prélèvement mal préparé donne une taille fausse, quelle que soit la qualité de la méthode.

Trois points sont à prévoir. Le premier est le moment du prélèvement : une émulsion mesurée juste après cisaillement n'a pas la même distribution qu'après une heure de repos, car des phénomènes de coalescence et de crémage peuvent déjà s'être produits. La fiche doit donc fixer un délai de prélèvement, identique pour tous les lots comparés.

Le deuxième point est la température du prélèvement. Une émulsion chaude se mesure différemment d'une émulsion à température ambiante, car la viscosité et l'indice de réfraction de la phase continue changent. Le prélèvement est ramené à la température de référence de la méthode, dans des conditions notées.

Le troisième point est la représentativité. Un prélèvement en surface, dans une zone de mousse ou au contact de la paroi, n'est pas représentatif. Le prélèvement se fait à mi-hauteur, dans le volume, après un bref repos pour éliminer les bulles et les grumeaux de surface. Trois prélèvements indépendants par lot permettent d'estimer la dispersion de la mesure.

**Exemple pédagogique.** Un lot est prélevé à 5 min, puis à 60 min, à la même température. Les tailles moyennes sont de 5,1 µm et de 5,6 µm. Le second prélèvement montre une légère coalescence. La fiche retient donc le prélèvement à 5 min, à 25 °C, pour tous les lots comparés.

**Repère.** Un résultat de taille sans délai, température et point de prélèvement notés ne se compare pas à un autre. Ces trois informations appartiennent au résultat.

## 59. Conditionnement à chaud et choc thermique

Le conditionnement consiste à remplir les contenants. Pour une émulsion sortant de cuve chaude, le conditionnement peut se faire à une température encore élevée, ou après refroidissement. Le choix a des conséquences sur la structure et sur les matériaux d'emballage.

Remplir à chaud permet de chasser l'air de la tête du contenant et de limiter la contamination. Il expose en revanche le contenant à une déformation, et la structure de l'émulsion peut encore évoluer pendant le refroidissement dans le pot. Remplir à froid évite les déformations, mais demande une émulsion assez stable pour être transférée, et augmente le risque d'incorporation d'air lors des transferts.

Le choc thermique est un risque à part. Une émulsion qui passe brusquement d'une température élevée à une température basse peut se séparer localement, notamment au contact des parois. Une rampe modérée au conditionnement, et une agitation douce pendant le remplissage, réduisent ce risque.

| Mode de conditionnement | Avantage | Risque principal |
|---|---|---|
| à chaud | moins d'air, moins de contamination | déformation, structure encore mobile |
| à température intermédiaire | compromis courant | à vérifier par essai |
| à froid | pas de déformation | incorporation d'air, transfert plus difficile |

**Point de vigilance.** Le contenant doit être compatible avec la température de remplissage. Un flacon en plastique conçu pour 25 °C ne doit pas recevoir une émulsion à 70 °C, même si la quantité est faible. La compatibilité des matériaux est vérifiée par la fiche fournisseur de l'emballage.

**Exemple pédagogique.** Une lotion O/W remplie à 65 °C dans des flacons souples présente un flacon déformé à 48 h. Le remplissage à 45 °C, sous agitation douce et avec un contenant compatible, supprime le défaut. La structure de l'émulsion était fixée à 45 °C, pas à 65 °C.

## 60. Exercices corrigés

Les exercices suivent l'ordre de la partie. Les données sont pédagogiques. Chaque réponse donne le calcul, son unité et la conclusion.

**Exercice 1 — Énergie spécifique.** Un lot de 1,2 kg est dispersé pendant 200 s à une puissance moyenne de 45 W. Calculer l'énergie spécifique.
*Réponse.* E = 45 × 200 = 9 000 J. E/m = 9 000 ÷ 1,2 = 7 500 J/kg, soit 7,5 kJ/kg.

**Exercice 2 — Durée pour une énergie cible.** On veut la même énergie spécifique (7,5 kJ/kg) pour un lot de 3 kg, à 45 W. Quelle durée ?
*Réponse.* E = 7 500 × 3 = 22 500 J. t = 22 500 ÷ 45 = 500 s.

**Exercice 3 — Volume et temps d'ajout.** Une phase huileuse de 150 g est ajoutée à une vitesse constante de 25 g/min. Quel est le temps d'ajout ? Si l'on doit le réduire de moitié, à quelle vitesse ?
*Réponse.* t = 150 ÷ 25 = 6 min. Pour 3 min, vitesse = 150 ÷ 3 = 50 g/min.

**Exercice 4 — Perte d'eau par évaporation.** Une cuve ouverte de 600 g perd 2 % de sa masse par heure à 80 °C. Après 45 min, quelle masse d'eau à compenser ? On suppose que la perte est proportionnelle au temps.
*Réponse.* Perte = 600 × 0,02 × 0,75 = 9 g. Compensation de 9 g d'eau chaude à 80 °C, après émulsification.

**Exercice 5 — Refroidissement.** Un lot passe de 75 °C à 40 °C à 1 °C/min. Quelle durée ?
*Réponse.* ΔT = 35 °C ; t = 35 min.

**Exercice 6 — Lecture d'un plan de réglage.** Trois vitesses donnent 9, 6 et 5 µm. Le palier suivant, à vitesse forte et durée variable, donne 6,5 µm à 60 s, 5,4 µm à 90 s, 5,0 µm à 120 s, 4,9 µm à 150 s. Quelle durée retenir ?
*Réponse.* 120 s. Le gain entre 120 et 150 s n'est que de 0,1 µm ; ajouter du temps n'apporte rien, et la durée plus longue expose la formule à la chaleur (section 29). Le plateau commence à 120 s.

**Exercice 7 — Contrôle de température.** Une phase huileuse est fondue à 85 °C, et une cire de point de fusion 62 °C est ajoutée à une phase aqueuse à 50 °C. Quel risque ?
*Réponse.* Au contact de l'eau à 50 °C, la cire se fige avant de se disperser : grains dans la crème. Corriger par une température de phase proche (dans la plage de la formule) et une dispersion sous agitation au moment de l'ajout.

**Exercice 8 — Repérer une erreur de fiche.** Une fiche indique : « 80 °C, rotor-stator 3 min ». Quels éléments manquent ?
*Réponse.* Vitesse de rotation, phase dispersée, temps d'ajout, température de la seconde phase, moment d'ajout de l'actif, vitesse de refroidissement.

## 61. Cas de réflexion 16 : le lot qui se crème au refroidissement

Un lot O/W est fabriqué à 75 °C, dispersé 3 min, puis refroidi à 3 °C/min. Au bout de 24 h, la crème présente une couche d'huile en surface. La formule est la même que pour un lot précédent, qui était stable.

**Questions.** Quelle hypothèse de procédé vient en premier ? Quel essai la vérifie ?

**Discussion.** La vitesse de refroidissement a changé : 3 °C/min au lieu de 1 °C/min. Un refroidissement plus rapide fixe la structure plus tôt, mais dans ce cas, la taille de goutte a pu rester grossière, car l'émulsification a été écourtée. L'essai : mesurer la taille de goutte après cisaillement et comparer aux deux lots, puis refaire le lot avec la vitesse précédente et la durée complète.

## 62. Cas de réflexion 17 : une viscosité qui baisse

Une émulsion stabilisée par un épaississant anionique perd sa viscosité après fabrication. Le pH du lot est de 5,4, alors que la fiche indique 6,5.

**Questions.** Quelle est la cause la plus probable ? Quelle action corrective ?

**Discussion.** Le pH bas réduit la charge des groupes anioniques : l'épaississant se contracte et perd sa viscosité. La cause est probablement un ajustement de pH mal fait (section 13). L'action : ajuster le pH dans la phase aqueuse avant dispersion de l'épaississant, puis vérifier le pH final avec un étalonnage du jour.

## 63. Cas de réflexion 18 : deux procédés, une formule

Un même produit est fabriqué à l'atelier pilote par rotor-stator, et à l'atelier de production par homogénéisation haute pression. Les tailles de goutte diffèrent. Le responsable demande : « Peut-on garder les mêmes réglages ? »

**Discussion.** Non. Les deux moyens ne transmettent pas l'énergie de la même façon. Il faut refaire un plan de réglage sur le second moyen, mesurer la taille, et vérifier la stabilité. Le transfert doit s'appuyer sur la mesure, non sur une vitesse nominale.

## 64. Glossaire

- **Cisaillement** : déformation d'un fluide sous contrainte, caractérisée par un taux γ̇ en s⁻¹.
- **Contrainte de cisaillement** : force par unité de surface transmise au fluide, en Pa.
- **Énergie spécifique** : énergie apportée par unité de masse, en J/kg ou kJ/kg.
- **Homogénéisation haute pression** : procédé où la phase traverse une valve étroite sous forte pression.
- **Inversion de phase** : changement du type d'émulsion (O/W vers W/O ou l'inverse).
- **PIT** (phase inversion temperature) : température à laquelle une émulsion donnée change de type.
- **Point de trouble** : température à laquelle un tensioactif non ionique se sépare de la phase aqueuse.
- **Plateau de taille** : niveau de taille de goutte qui ne baisse plus malgré un cisaillement prolongé.
- **Rotor-stator** : tête de dispersion composée d'un rotor en rotation et d'un stator fixe percé de fentes.
- **Rampe de refroidissement** : vitesse de descente en température, généralement exprimée en °C/min.
- **Dégazage** : élimination de l'air incorporé pendant le procédé.
- **Ordre d'addition** : ordre et vitesse de mise en contact des phases.
- **Procédé à chaud** : fabrication avec émulsification des phases portées à température élevée.
- **Procédé à froid** : fabrication à température ambiante, sans apport thermique significatif.
- **Palier de réglage** : étape d'un plan de réglage, à une seule variable modifiée.
- **Reproductibilité** : capacité d'un procédé à donner le même résultat sur des lots indépendants.
- **Compensation d'évaporation** : ajout d'eau pour remplacer celle perdue pendant la fabrication.
- **Vitesse périphérique** : vitesse linéaire de la périphérie d'un rotor, v = π × D × N, en m/s.
- **Entrefer** : distance entre le rotor et le stator d'une tête de dispersion.
- **Zone morte** : volume de cuve où le fluide ne se renouvelle pas et où les phases ne se mélangent pas.
- **Vortex** : creux qui se forme en surface lors de l'agitation, et qui sert à disperser une poudre progressivement.
- **Colmatage** : obstruction progressive d'une valve, d'une conduite ou d'un filtre par des particules ou des cristaux.
- **Carte de contrôle** : graphique de suivi d'une grandeur dans le temps, avec une ligne centrale et des limites.
- **Fenêtre de travail** : ensemble des réglages pour lesquels le produit reste conforme.
- **Rampe de refroidissement** (rappel) : vitesse de descente en température pendant le refroidissement, en °C/min.

## 65. Carte de la partie

- **Sections 1 à 8** : énergie, cisaillement, moyens, durée, température, ordre d'addition, à chaud ou à froid.
- **Sections 9 à 18** : PIT, montée en température, rupture, refroidissement, pH, air, contrôle, paramètres, tableau de réglage, chaîne de décision.
- **Sections 19 à 30** : ateliers, erreurs, sécurité, exemple complet, reproductibilité, arrêt du cisaillement.
- **Sections 31 à 42** : rotor-stator, homogénéisation haute pression, ultrasons, poudres, dégazage, W/O, transfert d'échelle, fenêtre de travail, contrôle statistique, opérateurs, changement de procédé.
- **Sections 43 à 59** : matières premières, eau, refroidissement en cuve, inversion en pratique, viscosité, traçabilité, dépannage, coûts, bilan de matière, liens, cas, mesure de taille, conditionnement.
- **Sections 60 à 69** : exercices, cas, glossaire, sources, fiche de procédé, synthèse et points à retenir.

## 66. Sources et réserves

- Walstra P., « Principles of emulsion formation », *Chemical Engineering Science*, 1993 : à vérifier (référence de principe sur la formation des émulsions).
- Shinoda K., Saito H., « The stability of O/W type emulsions as functions of temperature and the HLB of emulsifiers : the emulsification by PIT-method », *Journal of Colloid and Interface Science*, 1969 : à vérifier.
- Les valeurs de vitesse, de durée, de température et de tolérance sont des exemples pédagogiques. Aucune n'est une spécification d'appareil ou de produit.
- Les points de fusion, les PIT réels et les limites des fabricants doivent être confirmés sur les fiches correspondantes.
- Les références de principe sont citées pour orienter la lecture. Avant publication, chacune est vérifiée dans son texte original (volume, pages, année), et son statut est mis à jour dans la présente liste.
- Les valeurs chiffrées des exemples sont choisies pour être cohérentes entre elles. Elles ne sont pas des résultats d'essai et ne doivent pas être reprises comme telles dans un dossier.

## 67. Plan type d'une fiche de procédé

La fiche de procédé est un document de travail, pas un résumé de la recette. Elle se remplit pendant la fabrication, et non après. Chaque champ est rempli avec une valeur mesurée, ou marqué « non applicable » avec sa raison. Une case vide est un manque de traçabilité, et doit être traitée comme tel.

Pour chaque lot, la fiche de procédé comporte, dans l'ordre : identification de la formule et de la version ; équipement et moyen de cisaillement avec leurs réglages ; masse et température de chaque phase ; ordre et temps d'addition ; durée et vitesse de cisaillement ; contrôle de taille ; vitesse de refroidissement ; température d'ajout des actifs ; compensation d'évaporation ; contrôles de fin de fabrication ; signatures et date.

## 68. Synthèse de la partie

Le procédé fabrique les gouttes, fixe la structure et conditionne la stabilité. Il agit par l'énergie de cisaillement, la température des phases, l'ordre d'addition et la vitesse de refroidissement. Il ne se choisit pas indépendamment de la formule : le HLB effectif, la taille de goutte et la quantité de tensioactif sont liés.

La méthode est la même dans chaque cas : fixer les paramètres, mesurer la taille, vérifier la reproductibilité, consigner. Un procédé qui n'est pas consigné ne peut pas être transféré.

Le procédé relie trois niveaux de décision. Au premier niveau, le choix du moyen de cisaillement et de la température définit la plage de travail. Au second, le plan de réglage, à une variable à la fois, fixe la valeur retenue. Au troisième, le plan de transfert et le contrôle statistique vérifient que cette valeur tient dans la durée, sur d'autres lots, sur d'autres équipements et avec d'autres opérateurs.

Chaque niveau produit un document : la fiche de procédé pour le premier, le rapport de réglage pour le second, la carte de contrôle pour le troisième. Ces documents ne se remplacent pas. Une fiche sans rapport de réglage ne dit pas pourquoi la valeur a été choisie ; une carte de contrôle sans fiche ne dit pas quoi faire quand elle signale une dérive.

## 69. Ce qu'il faut retenir

1. Un procédé ne se choisit pas sans la formule : les deux sont couplés.
2. L'énergie spécifique compare les réglages, mais la mesure de taille décide.
3. La température fixe le HLB effectif des tensioactifs non ioniques, et le PIT est une limite à ne pas franchir par erreur.
4. Le refroidissement fixe la structure ; il ne doit pas être une attente.
5. Chaque réglage est consigné avec sa valeur, son unité et son moment.
6. Un procédé se transfère par paliers, avec une mesure à chaque lot, et non par multiplication des quantités.
7. Un changement de procédé est une décision écrite, datée et versionnée. Le lot fabriqué sous le nouveau réglage porte la nouvelle version.
