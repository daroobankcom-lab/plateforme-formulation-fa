# Chapitre 4 — Génie des procédés, équipements de laboratoire et transposition industrielle

La qualité d'une formule dépend autant de la précision des équipements que de la justesse de la recette. Une balance mal étalonnée, un agitateur qui ne cisaille pas assez ou un pH-mètre non calibré produisent des formules qui ne se reproduisent pas. Ce chapitre présente les équipements essentiels, leur fonction et les règles de base pour les utiliser correctement.

![Homogénéisateur et instruments de mesure en laboratoire](../images/photos/laboratoire-homogeneisateur.jpg)

## 7.1 Peser : la balance

La pesée est l'opération la plus fréquente. On distingue :

- la **balance de précision** (lecture au centigramme ou au milligramme), pour les matières premières en faible quantité ;
- la **balance analytique** (lecture au dixième de milligramme), pour les actifs puissants et les conservateurs dosés finement ;
- la **balance de production**, pour les lots de plusieurs kilogrammes.

Règles de base : étalonnez régulièrement la balance avec des masses de référence, pesez dans un récipient taré, notez chaque masse avec sa précision réelle, et évitez les courants d'air qui faussent la lecture.

> **Calcul de correction.** Pour un actif fourni à 20 % de matière active, la quantité à peser pour obtenir 2 g de matière active est : 2 / 0,20 = 10 g de produit commercial.

## 7.2 Agiter et cisailler

L'agitation a pour but de mélanger les phases et, pour les émulsions, de réduire la taille des gouttes. On utilise :

- **l'agitateur à hélice ou à pales** : mélange doux, adapté aux phases aqueuses et aux solutions simples ;
- **l'agitateur à ancre ou racloir** : utile pour les produits visqueux et pour éviter les zones mortes ;
- **le mélangeur rotor-stator** (homogénéisateur) : cisaillement intense qui réduit la taille des gouttes ; c'est l'outil central de l'émulsification.

Le choix dépend de la viscosité, du volume et de la taille de gouttes visée. Un agitateur trop faible produit une émulsion grossière qui se sépare rapidement ; un cisaillement excessif peut au contraire dégrader certains polymères.

## 7.3 Chauffer et refroidir

Les procédés d'émulsification demandent souvent de chauffer les phases grasse et aqueuse séparément, puis de refroidir le mélange. On utilise des **bains-marie** ou des **chauffe-ballons** équipés de régulation de température. La température doit être contrôlée à la sonde, dans le produit lui-même, et non seulement sur la plaque chauffante.

Le refroidissement est une étape critique : une vitesse mal contrôlée peut modifier la cristallisation des cires, la viscosité ou la stabilité de l'émulsion.

## 7.4 Mesurer le pH

Le **pH-mètre** est indispensable. Il se calibre avant chaque série de mesures, avec des solutions tampons de pH connu (typiquement pH 4 et pH 7, ou pH 7 et pH 10 selon la gamme attendue). L'électrode doit être rincée entre les mesures et conservée dans sa solution de stockage.

Pour les formules visqueuses ou semi-solides, la mesure se fait après dilution dans de l'eau déminéralisée, selon le protocole interne. Cette dilution doit être documentée, car elle influence la valeur mesurée.

## 7.5 Mesurer la viscosité

Le **viscosimètre rotatif** (type Brookfield ou équivalent) mesure la résistance au mouvement d'un mobile immergé dans le produit. Les mesures se font à vitesse de rotation et à température contrôlées, et l'on note le mobile et la vitesse utilisés.

La rhéologie n'est pas une valeur unique : une même crème peut afficher des viscosités très différentes selon la vitesse de cisaillement. On réalise donc des mesures à plusieurs vitesses pour caractériser le comportement du produit, comme indiqué au chapitre 3.

## 7.6 Mesurer la taille des gouttes

La taille des gouttes d'une émulsion conditionne sa stabilité. Plusieurs techniques existent :

- la **microscopie optique**, simple et utile pour un contrôle visuel, avec une lame et une lamelle ;
- la **diffusion dynamique de la lumière**, qui donne une distribution granulométrique rapide ;
- la **diffraction laser**, adaptée aux dispersions plus grossières.

Le choix dépend de la taille attendue et du niveau de précision recherché. En laboratoire de formulation, la microscopie est souvent le premier outil.

## 7.7 Tester la stabilité

![Enceinte et tests de stabilité](../images/photos/laboratoire-stabilite.jpg)

Pour évaluer la stabilité d'une formule, on utilise des **étuves** et des **enceintes climatiques** qui simulent les conditions de stockage. Les tests accélérés (par exemple à 40 °C ou 45 °C) permettent de détecter plus rapidement les problèmes de séparation, de changement de couleur ou de perte de viscosité. Les **centrifugeuses** permettent d'accélérer la séparation d'une émulsion pour comparer des formules entre elles.

Ces tests accélérés ne remplacent pas un suivi en conditions réelles : une formule peut bien se comporter en étuve et se dégrader en conditions de stockage plus variables.

## 7.8 Hygiène et propreté du laboratoire

Les équipements doivent être nettoyés entre les lots. Les contaminations croisées sont une source fréquente de non-conformités. Un plan de nettoyage documenté, avec les produits utilisés et les contrôles effectués, fait partie des bonnes pratiques.

## Résumé

- La précision de la pesée et l'étalonnage régulier des instruments sont la base de la reproductibilité.
- L'agitation et le cisaillement déterminent la taille des gouttes et la stabilité de l'émulsion.
- Le pH et la viscosité se mesurent avec des protocoles calibrés et documentés.
- Les tests de stabilité accélérés permettent de comparer les formules, sans remplacer le suivi réel.

## Exercices

1. Calculez la masse de produit commercial à peser pour obtenir 0,5 g d'actif, sachant que le produit est dosé à 15 %.
2. Une formule donne une viscosité très différente selon la vitesse du mobile. Que mesurez-vous réellement et comment présenteriez-vous le résultat ?
3. Listez cinq paramètres à documenter lors de la fabrication d'un lot test.



---

## Techniques de fabrication : émulsification à froid, à chaud et par inversion de phase

La méthode de fabrication n'est pas un détail : elle détermine la taille des gouttes, la stabilité de l'émulsion, la sensibilité des actifs à la chaleur et, au final, la sensorialité du produit. Ce chapitre décrit les grands procédés, leur logique et les points de contrôle.

![Schéma de fabrication d'une émulsion](../images/svg/procede-emulsion.svg)

### 8.1 Les principes communs

Quelle que soit la méthode, une émulsion suit toujours une logique en quatre étapes :

1. **préparer les phases** : phase aqueuse, phase huileuse, et éventuellement phase des actifs sensibles ;
2. **disperser une phase dans l'autre**, sous cisaillement, en contrôlant la température ;
3. **réduire la taille des gouttes** par homogénéisation ;
4. **refroidir et ajouter** les ingrédients thermosensibles, puis ajuster le pH et la viscosité.

L'ordre d'ajout est essentiel. Une erreur fréquente consiste à ajouter le conservateur ou un actif à une température trop élevée, ce qui peut les dégrader.

### 8.2 L'émulsification à chaud

C'est le procédé le plus courant pour les crèmes et les laits. Les phases aqueuse et grasse sont chauffées séparément, généralement entre 70 et 80 °C, puis la phase grasse est ajoutée à la phase aqueuse (ou l'inverse selon le type d'émulsion) sous agitation. Le mélange est ensuite homogénéisé.

**Avantages :** la fusion des cires et la solubilisation des émulsionnants sont facilitées ; la taille des gouttes est généralement bien contrôlée.

**Points de vigilance :**
- la température doit être comparable dans les deux phases, afin d'éviter un choc thermique qui provoque une émulsion grossière ;
- le refroidissement doit être progressif et contrôlé, pour que les cires cristallisent de manière homogène ;
- les actifs thermosensibles (vitamine C, certains extraits, probiotiques) doivent être ajoutés à basse température, généralement en dessous de 40 °C.

### 8.3 L'émulsification à froid

L'émulsification à froid évite le chauffage, ce qui préserve les actifs sensibles et réduit la consommation d'énergie. Elle repose sur des émulsionnants et des systèmes capables de former une émulsion à température ambiante, souvent par cisaillement mécanique intense.

**Avantages :** préservation des actifs thermosensibles, procédé plus simple.

**Limites :** la stabilité dépend fortement de l'émulsionnant choisi ; la taille des gouttes est souvent plus grande que par émulsification à chaud. Ces produits demandent une validation plus rigoureuse de la stabilité.

### 8.4 L'inversion de phase

L'inversion de phase exploite le comportement de certains émulsionnants non ioniques : leur affinité pour l'eau ou l'huile varie avec la température. Au voisinage d'une **température d'inversion de phase (PIT)**, une émulsion peut passer de la forme huile-dans-eau à la forme eau-dans-huile, ou inversement. En contrôlant cette transition et en la figeant par refroidissement brusque, on obtient des gouttes très fines.

Ce procédé permet d'obtenir des émulsions fines et stables avec relativement peu de tensioactifs, mais il demande une maîtrise fine de la température et de la composition. Il est fréquemment utilisé pour les émulsions de solaires, les laits et certains produits de soin.

### 8.5 Les étapes de contrôle

À chaque étape, des contrôles permettent de sécuriser la fabrication :

Pour **Préparation des phases**, **Contrôle :** pesée, température, aspect; **Objectif :** conformité des matières premières.

Pour **Émulsification**, **Contrôle :** température, vitesse, durée de cisaillement; **Objectif :** taille des gouttes.

Pour **Refroidissement**, **Contrôle :** vitesse, température de transfert; **Objectif :** cristallisation, viscosité.

Pour **Ajout des actifs**, **Contrôle :** température, ordre d'ajout; **Objectif :** intégrité des actifs.

Pour **Ajustement**, **Contrôle :** pH, viscosité, aspect; **Objectif :** conformité au cahier des charges.

Pour **Fin de fabrication**, **Contrôle :** aspect, odeur, densité; **Objectif :** conformité du lot.

### 8.6 Documenter le procédé

La fabrication doit être décrite dans un **mode opératoire** précis : quantités, températures, vitesses, durées, ordre d'ajout, points de contrôle et critères d'acceptation. Un mode opératoire flou produit des lots différents, même avec les mêmes ingrédients. La reproductibilité est un objectif fondamental du formulateur.

### Résumé

- L'émulsification à chaud est la méthode la plus répandue ; elle exige un contrôle précis des températures et du refroidissement.
- L'émulsification à froid préserve les actifs thermosensibles, mais sa stabilité dépend fortement de l'émulsionnant.
- L'inversion de phase permet des gouttes très fines, au prix d'une maîtrise thermique rigoureuse.
- Le mode opératoire est le document central qui garantit la reproductibilité.

### Exercices

1. Pourquoi ajoute-t-on la vitamine C à basse température dans une crème fabriquée à chaud ?
2. Décrivez ce qui se passe lors d'une inversion de phase et pourquoi un refroidissement brusque est souvent recherché.
3. Rédigez les cinq lignes essentielles d'un mode opératoire pour une crème émulsionnée à chaud.

### Approfondissement — chauffage, cisaillement, refroidissement : les trois leviers

Le procédé chaud classique (émulsion O/W) : phases A (aqueuse) et B (huileuse) chauffées séparément à 70–75 °C, B incorporée lentement dans A sous agitation modérée, homogénéisation 5–10 minutes, refroidissement contrôlé sous agitation lente jusqu'à < 40 °C, puis ajout des phase C (conservateur, parfum, actifs thermosensibles). Trois leviers : (1) la température — trop bas, la phase huileuse cristallise mal et l'émulsion est grossière ; trop haut, les actifs sont détruits et l'énergie est gaspillée ; (2) le cisaillement — l'homogénéisation à haut cisaillement réduit la taille des gouttes, mais un excès détruit les polymères (carbomer) et peut faire monter la température ; (3) la courbe de refroidissement — trop rapide, les cristaux grossiers créent la granuleuse ; trop lente, la structure thixotrope s'organise tardivement. La fiche de lot doit enregistrer les trois, à chaque fabrication.

### Procédés alternatifs — à froid et inversion de phase (PIT)

Le procédé à froid avec polymères associatifs (acrylates/steareth-20) et émulsifiants « cold process » permet de fabriquer sans chauffer : intéressant pour les actifs fragiles et le petit atelier, mais exige des matières premières certifiées cold process et un contrôle de viscosité plus serré. La méthode PIT (phase inversion temperature) exploite le point de transition des émulsifiants non ioniques : on chauffe la formule au-delà du PIT (l'émulsion devient W/O), puis on refroidit rapidement sous agitation ; le retour à O/W produit une dispersion ultrafine et une stabilité remarquable — technique réservée aux ateliers équipés et aux formules riches en non-ions éthoxylés.



---

## Du laboratoire à l'échelle pilote et industrielle

Une formule qui fonctionne parfaitement dans un bécher de 200 ml ne se comporte pas toujours de la même manière dans une cuve de 500 litres. Le passage d'échelle est l'une des étapes les plus risquées du développement. Ce chapitre présente les défis de l'industrialisation et les méthodes pour les anticiper.

### 9.1 Pourquoi l'échelle change le résultat

Quand on augmente le volume, plusieurs paramètres changent :

- **le transfert de chaleur** : une grande cuve met plus de temps à chauffer et à refroidir, ce qui modifie la cristallisation des cires et la taille des gouttes ;
- **le cisaillement** : un homogénéisateur de laboratoire et un homogénéisateur industriel n'appliquent pas le même cisaillement ;
- **le temps de mélange** : une cuve plus grande demande plus de temps pour atteindre l'homogénéité ;
- **l'exposition à l'air** : les grands volumes favorisent l'incorporation d'air, qui peut entraîner des bulles et une oxydation.

Le passage d'échelle n'est donc pas une simple multiplication des quantités. Il demande une adaptation des paramètres de procédé.

### 9.2 L'étape pilote

L'échelle pilote, généralement de quelques litres à quelques dizaines de litres, permet de tester le procédé dans des conditions proches de l'industrie, avec des équipements similaires. C'est l'étape où l'on valide :

- les temps et les températures de chauffe et de refroidissement ;
- les vitesses et durées de cisaillement ;
- la reproductibilité sur plusieurs lots ;
- la stabilité sur un échantillon représentatif.

Un formulateur sérieux réalise au moins deux ou trois lots pilotes avant de figer le mode opératoire industriel.

### 9.3 Les points de vigilance à l'industrialisation

- **Qualité des matières premières** : une variation de lot peut modifier la viscosité ou le pH, il faut prévoir des spécifications d'achat et des contrôles à réception.
- **Équipements** : le matériel doit être dimensionné, étalonné et nettoyé ; les matériaux en contact doivent être compatibles avec la formule.
- **Ressources humaines** : les opérateurs doivent être formés et disposer de modes opératoires clairs.
- **Traçabilité** : chaque lot doit être identifié, avec ses matières premières, ses paramètres et ses résultats de contrôle.

### 9.4 Le cahier des charges du produit

Avant l'industrialisation, il faut figer un cahier des charges qui décrit les caractéristiques attendues du produit fini :

- aspect, couleur, odeur ;
- pH et plage acceptable ;
- viscosité et comportement rhéologique ;
- taille des gouttes, si pertinent ;
- conservation et durée de vie ;
- conditionnement compatible.

Ce cahier des charges sert de référence pour les contrôles qualité et pour les décisions de libération des lots.

### 9.5 Les coûts et la rentabilité

Le coût d'un produit dépend des matières premières, mais aussi du temps de fabrication, des rebuts et des contrôles. Une formule très performante mais difficile à fabriquer peut revenir plus cher qu'une formule moins sophistiquée mais robuste. La simplicité du procédé est donc un critère économique.

### 9.6 Le passage d'échelle en pratique

Une démarche structurée comprend généralement les étapes suivantes :

1. valider la formule au laboratoire, avec plusieurs répétitions ;
2. réaliser un lot pilote en reproduisant les conditions industrielles ;
3. ajuster le mode opératoire et documenter chaque modification ;
4. réaliser un lot de validation et les tests de stabilité associés ;
5. figer le mode opératoire et le cahier des charges ;
6. suivre les premiers lots industriels avec un contrôle renforcé.

### Résumé

- Le passage d'échelle modifie le transfert thermique, le cisaillement et le temps de mélange.
- L'étape pilote permet de valider le procédé dans des conditions proches de l'industrie.
- La qualité des matières premières, la traçabilité et la formation des opérateurs sont des conditions de réussite.
- Le cahier des charges sert de référence pour les contrôles et la libération des lots.

### Exercices

1. Expliquez pourquoi une émulsion fabriquée dans une cuve de 500 l peut avoir une taille de gouttes différente de celle obtenue au laboratoire.
2. Quels paramètres intégreriez-vous dans le cahier des charges d'un lait corporel ?
3. Un lot pilote présente une viscosité 20 % inférieure à la cible. Décrivez votre démarche d'analyse.
