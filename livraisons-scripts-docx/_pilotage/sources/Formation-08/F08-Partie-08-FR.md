# Formation 08 — Partie 08 — Étude industrielle, mise à l'échelle et diagnostic

## 1. Objectifs de la partie

Cette partie est une séance de deux heures consacrée au passage d'une formule de laboratoire à une fabrication industrielle. Elle s'appuie sur les parties 05 (procédé d'émulsification), 06 (cisaillement, taille des gouttes, viscosité) et 07 (travaux pratiques de microscopie et de centrifugation). Elle montre comment un changement d'échelle modifie le procédé, et comment diagnostiquer un écart quand il apparaît.

À la fin de la séance, vous saurez :

- identifier les paramètres qui doivent rester identiques lors d'un changement d'échelle, et ceux qui doivent changer ;
- calculer un point de départ d'échelle à partir de règles usuelles, puis le vérifier par un essai ;
- relier un défaut industriel (taille de goutte, séparation, texture) à une cause de procédé ;
- constituer un dossier de transfert qui permette une décision traçable.

Les valeurs chiffrées de cette partie sont des exemples pédagogiques. Elles servent à apprendre la méthode. Elles ne sont pas des spécifications d'un procédé réel, et elles ne remplacent ni l'essai sur l'équipement cible ni la validation du fabricant.

## 2. Sécurité sur pilote et en production

Le passage à l'échelle augmente les risques. Un réacteur de 200 litres n'est pas un bécher agrandi : il contient plus d'énergie mécanique, plus de chaleur à évacuer et plus de matière à gérer en cas d'incident.

Règles de base :

- ne jamais ouvrir une cuve sous pression ou en rotation ; vérifier l'arrêt complet de l'agitateur et la consignation de l'alimentation ;
- connaître la température maximale admise par l'enveloppe et ne pas la dépasser pendant le chauffage ou l'émulsification ;
- prévoir une procédure en cas de déversement, et s'assurer que les fiches de données de sécurité des matières premières sont accessibles à l'équipe ;
- signaler immédiatement toute vibration, bruit anormal, fuite ou odeur ;
- ne jamais modifier une consigne de vitesse ou de température en production sans autorisation écrite de l'équipe qualité.

La sécurité prime sur le rendement. Un essai d'échelle qui dépasse la capacité thermique ou mécanique de l'équipement doit être arrêté, même si le résultat semble prometteur.

## 3. Pourquoi changer d'échelle est difficile

Une émulsion est un système où les gouttes, le tensioactif et la phase continue réagissent aux conditions de cisaillement, de température et de temps. Ces conditions ne se transposent pas simplement d'un volume à un autre.

Trois raisons expliquent la difficulté :

- le temps de chauffage ou de refroidissement d'une grande masse n'est pas celui d'une petite ;
- l'énergie fournie par l'agitateur se répartit différemment dans un volume plus grand, avec des zones de cisaillement inégales ;
- les conditions d'ajout (débit, point d'introduction, durée) changent la façon dont la phase dispersée est incorporée.

Un procédé qui donne une émulsion stable à 1 litre peut donc donner une distribution plus large, une viscosité différente ou une séparation précoce à 200 litres. Le changement d'échelle n'est pas une multiplication des quantités : c'est une nouvelle étude du procédé.

## 4. Grandeurs de procédé à connaître

Pour raisonner sur un changement d'échelle, quelques grandeurs suffisent.

**Diamètre de l'agitateur** (D). Pour une géométrie donnée, c'est la dimension de référence de l'agitateur, en mètres.

**Vitesse de rotation** (N). Elle s'exprime en tours par seconde pour les formules, et en tours par minute sur le tableau de bord de l'équipement. Il faut toujours vérifier l'unité avant calcul.

**Vitesse en bout de pale.** Elle se calcule par v = π × D × N, avec N en tours par seconde. Elle donne une idée de l'intensité du cisaillement global.

**Puissance** (P). C'est la puissance absorbée par l'agitateur. Elle dépend de la densité et de la viscosité du milieu, de la géométrie et de la vitesse.

**Puissance par unité de volume** (P/V). C'est le rapport entre la puissance absorbée et le volume de la cuve. Elle est souvent utilisée comme critère d'échelle pour les opérations de dispersion.

**Nombre de Reynolds de l'agitation** (Re). Il se calcule par Re = ρ × N × D² ÷ μ, avec ρ la masse volumique (kg/m³), N en tours par seconde, D en mètres et μ la viscosité dynamique (Pa·s). Il indique si l'écoulement est laminaire, transitoire ou turbulent.

## 5. Le point de départ : des règles d'échelle usuelles

Les règles ci-dessous donnent un point de départ. Elles ne garantissent pas le résultat. Elles supposent une géométrie semblable (même forme de cuve, même type d'agitateur, même rapport entre diamètre et hauteur) et un régime d'écoulement comparable.

**Vitesse en bout de pale constante.** La vitesse N varie comme l'inverse du diamètre : N₂ = N₁ × (D₁ ÷ D₂). Cette règle conserve l'intensité du cisaillement de pale, mais elle réduit la puissance par volume dans un grand réacteur.

**Puissance par volume constante.** Pour une géométrie semblable en régime turbulent, la puissance varie comme N³D⁵ et le volume comme D³. Garder P/V constant impose N₂ = N₁ × (D₁ ÷ D₂)^(2/3). Cette règle est souvent utilisée pour les émulsions, mais elle ne conserve pas la vitesse en bout de pale.

**Nombre de Reynolds constant.** La vitesse varie comme l'inverse du carré du diamètre. Cette règle se justifie surtout en régime visqueux, et elle est rarement adaptée à un grand volume industriel.

Exemple pédagogique : un pilote utilise un agitateur de 0,10 m tournant à 600 tr/min. On veut passer à un agitateur de 0,30 m.

- vitesse en bout de pale constante : N₂ = 600 × (0,10 ÷ 0,30) = 200 tr/min ;
- puissance par volume constante : N₂ = 600 × (0,10 ÷ 0,30)^(2/3) ≈ 288 tr/min.

Les deux points de départ diffèrent de presque 90 tr/min. Le choix entre les deux dépend du mécanisme qui limite la qualité de l'émulsion : le cisaillement local dans la zone de l'agitateur, ou l'énergie moyenne dans la cuve.

## 6. Ce qui doit rester identique, ce qui doit changer

Un bon transfert identifie explicitement les paramètres de procédé et leur statut.

Paramètres à garder identiques, sauf justification écrite :

- la composition qualitative et quantitative de la formule, y compris les ordres de grandeur des matières actives ;
- la température de phase (lorsqu'elle conditionne la fusion d'un tensioactif ou la viscosité de la phase grasse) ;
- le rapport phase dispersée / phase continue ;
- l'ordre d'introduction et les conditions de pré-mélange.

Paramètres qui doivent changer selon la règle choisie :

- la vitesse de rotation ;
- le temps de traitement, qui se détermine par essai (il n'est pas proportionnel au volume) ;
- le débit d'ajout, s'il est imposé par la taille de la cuve ;
- le type de refroidissement, qui peut passer d'un bain à une enveloppe ou à un échangeur.

Le changement d'un paramètre de procédé doit toujours être consigné avec sa raison, le résultat attendu et la mesure qui le vérifie.

## 7. Le dossier de transfert : un document, pas une intuition

Un transfert d'échelle doit s'appuyer sur un dossier écrit. Ce dossier contient au minimum :

- la formule de référence, avec les matières premières et leurs lots ;
- le procédé de laboratoire, avec les vitesses, températures et temps réellement utilisés ;
- l'équipement cible : volume utile, diamètre d'agitateur, puissance installée, système de chauffage et de refroidissement ;
- le calcul d'échelle retenu, avec la règle choisie et la justification ;
- le plan d'essais sur l'échelle intermédiaire et sur l'échelle cible ;
- les critères d'acceptation (taille de goutte, viscosité, stabilité accélérée) et leurs seuils, fixés avant l'essai.

Ce dossier protège l'équipe. Si un lot ne satisfait pas les critères, il permet de savoir si la cause est la formule, le procédé, la matière première ou l'équipement.

## 8. Démarche générale en quatre étapes

La démarche proposée dans cette partie suit quatre étapes.

1. **Caractériser le procédé de référence.** Décrire les conditions réelles, mesurer les résultats (taille, viscosité, stabilité) et noter les marges.
2. **Calculer un point de départ.** Choisir la règle d'échelle et justifier son choix en fonction du mécanisme dominant.
3. **Essayer sur une échelle intermédiaire.** Un pilote de taille proche de l'équipement cible permet de corriger les paramètres avant la production.
4. **Valider sur l'équipement cible.** Vérifier les critères d'acceptation sur au moins trois lots de vérification, puis décider de la libération.

Les sections suivantes détaillent chacune de ces étapes, puis le diagnostic des écarts.

## 9. Du bécher au pilote

Le passage du laboratoire au pilote est la première marche. Un bécher de 500 millilitres se mélange presque à la main ; une cuve pilote de 20 litres exige un agitateur motorisé, une enveloppe de chauffage et des capteurs. Ces différences ne sont pas des détails : elles changent la manière dont l'énergie entre dans le système.

Le pilote a deux fonctions. Il sert à corriger le procédé avant l'équipement cible, et il permet de produire assez de matière pour les essais de stabilité et de texture. Il ne doit pas être considéré comme la production en miniature : son rôle est de révéler les variables qui comptent.

Avant de commencer les essais, notez pour chaque équipement : le volume utile, la forme du fond, la position et la taille de l'agitateur, la présence de chicanes, la possibilité de contrôler la température et l'emplacement des sondes. Ces informations conditionnent l'interprétation de tous les résultats.

## 10. Plan d'essais sur le pilote

Un essai isolé ne suffit pas. Un plan d'essais minimal compare le procédé d'échelle à la référence, en changeant un petit nombre de facteurs à la fois.

Facteurs fréquemment retenus :

- la vitesse de rotation, au niveau retenu par le point de départ et à deux niveaux voisins ;
- le temps de traitement, à trois valeurs ;
- la température d'émulsification, dans la plage autorisée par la formule ;
- le débit ou la durée d'ajout de la phase dispersée.

Un plan simple consiste à faire varier la vitesse et le temps sur trois niveaux chacun, soit neuf combinaisons, avec un lot de référence et un lot de contrôle. Chaque combinaison est mesurée sur les mêmes critères. Cette méthode permet de voir si la réponse est régulière ou si elle présente un seuil : une légère variation de vitesse peut changer fortement la distribution près d'une limite de cisaillement.

Le plan doit être écrit avant l'essai. Changer les critères après avoir vu les résultats est une erreur de méthode, même si l'intention est bonne.

## 11. Mesures en ligne et hors ligne

Certaines mesures se font pendant le procédé, d'autres sur un prélèvement.

**Mesures en ligne.** Température, couple ou puissance de l'agitateur, débit d'ajout, pression dans un homogénéisateur. Elles sont continues, mais elles mesurent un état global et ne donnent pas la taille des gouttes.

**Mesures hors ligne.** Prélèvement, puis analyse au laboratoire : taille de goutte par diffraction laser ou microscopie, viscosité, pH, aspect, stabilité accélérée. Elles sont plus précises, mais elles arrivent après le lot.

Un bon plan d'échelle combine les deux. La puissance absorbée sert à vérifier que la machine fonctionne dans la plage prévue. Le prélèvement sert à confirmer que l'émulsion a la taille de goutte attendue. Une puissance normale ne prouve pas une taille correcte, et une taille correcte ne prouve pas une bonne viscosité.

## 12. Régime d'écoulement et nombre de Reynolds

Le régime d'écoulement dans la cuve dépend du nombre de Reynolds de l'agitation, Re = ρ × N × D² ÷ μ. Pour une turbine à pales, on distingue en général trois régimes : laminaire (Re faible), transitoire et turbulent (Re élevé). Les seuils exacts dépendent de la géométrie ; ils doivent être vérifiés sur la documentation de l'agitateur.

Pourquoi c'est important : la puissance par unité de volume, la vitesse de mélange et la nature du cisaillement ne se comportent pas de la même façon dans les trois régimes. Une émulsion très visqueuse, par exemple une phase grasse épaisse, peut rester en régime laminaire ou transitoire même à une vitesse qui semble élevée. Dans ce cas, augmenter la vitesse augmente le cisaillement local mais n'homogénéise pas toute la cuve.

Pour une même viscosité, un agrandissement de D à N constant augmente Re avec D². Un passage au pilote qui change de régime doit être considéré comme un changement de procédé, pas comme une simple extrapolation.

## 13. Puissance spécifique

La puissance spécifique est la puissance dissipée par unité de masse de liquide. Elle s'écrit ε = P ÷ (ρ × V), en W/kg, avec P la puissance absorbée en W, ρ la masse volumique en kg/m³ et V le volume en m³.

La puissance absorbée se calcule par P = Np × ρ × N³ × D⁵, où Np est le nombre de puissance de l'agitateur (sans dimension), N en tours par seconde et D en mètres. Pour une turbine de type Rushton en régime turbulent, Np vaut environ 5 ; cet ordre de grandeur est usuel, mais il doit être vérifié sur la fiche de l'agitateur.

Exemple pédagogique : Np = 5, ρ = 1 000 kg/m³, N = 5 tr/s, D = 0,10 m. La puissance vaut P = 5 × 1 000 × 5³ × 0,10⁵ = 6,25 W. Pour un volume de 1 litre (10⁻³ m³), la puissance spécifique vaut 6 250 W/m³, soit 6,25 W/kg.

La puissance spécifique est utile pour comparer des procédés, mais elle ne suffit pas. Deux cuves avec la même valeur peuvent avoir des zones de cisaillement très différentes selon la géométrie. Elle doit donc accompagner le régime d'écoulement et la taille de goutte mesurée.

## 14. Temps de mélange

Le temps de mélange est le temps nécessaire pour obtenir une homogénéité jugée suffisante après une addition. Il se mesure par un traceur (colorant, sel dans une solution, ou une sonde de conductivité) injecté en un point, puis suivi dans plusieurs points de la cuve.

Le critère d'homogénéité doit être fixé à l'avance, par exemple 95 % de la valeur finale en tous points de mesure. Le temps mesuré dépend de la vitesse, de la position de l'agitateur, de la viscosité et de la géométrie.

Un temps de mélange trop long a deux conséquences. D'abord, la phase ajoutée peut se disperser de façon irrégulière et créer des gouttes plus grosses localement. Ensuite, la formule reste plus longtemps dans une zone de cisaillement incertaine, ce qui peut modifier la viscosité et la texture.

Dans un transfert, le temps de mélange est un paramètre à mesurer, pas à supposer. Il doit être répété au moins deux fois sur l'équipement cible.

## 15. Débit d'ajout et point d'introduction

Lorsqu'une phase est ajoutée à une autre (phase grasse dans la phase aqueuse, ou l'inverse), le débit et le point d'introduction déterminent la manière dont la phase dispersée se disperse. Un ajout trop rapide peut créer des amas ; un ajout trop lent peut prolonger la phase de chauffage et modifier la répartition des tensioactifs.

Le point d'introduction doit se situer dans la zone la plus cisaillée, près de l'agitateur, et non sur la surface calme. Si l'équipement cible impose un point différent, cette différence doit être simulée sur le pilote avant le lot de vérification.

Consignez le débit en masse ou en volume par minute, la durée totale d'ajout, la position de la canne ou du tube d'alimentation et la température de la phase ajoutée.

## 16. Gestion thermique

Le chauffage et le refroidissement d'une grande cuve sont plus lents que ceux d'un pilote. Une émulsion qui doit être formée au-dessus de la température de fusion d'un tensioactif peut rester trop froide dans une zone de la cuve. Un refroidissement trop lent peut aussi prolonger le temps passé dans une plage où la cristallisation ou la séparation se produit.

Relevez la température en plusieurs points, dont au moins un près de la paroi et un au centre. Notez le temps nécessaire pour atteindre la consigne et le temps passé dans la plage critique.

Ne jugez pas une émulsion seulement sur la température de consigne. Si la sonde est mal placée, la consigne peut être atteinte alors que le centre du lot est encore en dessous.

## 17. Échantillonnage représentatif

Un prélèvement doit représenter le lot. Un échantillon pris en surface, près de la paroi ou au moment de la vidange peut être très différent du reste de la cuve.

Règles pratiques :

- prélever à au moins deux hauteurs et à deux positions différentes dans la cuve ;
- homogénéiser doucement le prélèvement avant analyse, sans introduire d'air ;
- noter l'heure, le point et la méthode de prélèvement ;
- ne pas réutiliser un prélèvement pour une seconde mesure sans le signaler.

Un résultat qui varie fortement entre deux prélèvements du même lot n'est pas une donnée fiable pour une décision de libération. Il faut d'abord comprendre l'hétérogénéité, puis décider.

## 18. Premier bilan de l'échelle intermédiaire

Après l'essai pilote, faites un bilan écrit avant de passer à l'équipement cible. Ce bilan répond à quatre questions :

1. Les critères d'acceptation ont-ils été atteints ? Sur combien de lots, avec quelle variabilité ?
2. Le régime d'écoulement, la puissance spécifique et le temps de mélange sont-ils cohérents avec le point de départ ?
3. Quelles variables ont eu le plus d'effet sur la taille de goutte et la viscosité ?
4. Quelles mesures manquent pour décider sur l'équipement cible ?

Si la réponse à la première question est non, ne passez pas à l'équipement cible en espérant que le résultat s'améliorera. Corrigez le procédé pilote, puis refaites le plan d'essais.
## 19. Diagnostiquer un écart

Un écart industriel est une différence entre un lot et la référence : taille de goutte plus grosse, viscosité plus faible, séparation après quelques jours, texture granuleuse. Le diagnostic commence par une description précise du défaut, sans interprétation. « Le lot est mauvais » n'est pas une description ; « après 14 jours à 25 °C, une couche de 6 % de volume apparaît en surface » en est une.

Trois questions structurent le diagnostic :

1. Quel est le défaut, mesuré comment, et à partir de quand est-il apparu ?
2. Qu'est-ce qui a changé entre le lot de référence et le lot défaillant ?
3. Quelle est la cause la plus probable, et quelle mesure la confirmerait ou l'infirmerait ?

La démarche consiste à lister les causes possibles par famille, puis à les tester une par une. Les cinq familles usuelles sont la matière première, la formule, le procédé, l'équipement et la mesure. Une cause de mesure est souvent oubliée, alors qu'un changement de méthode d'analyse peut produire un écart apparent.

## 20. Arbre de décision

L'arbre de décision ci-dessous aide à ordonner les vérifications. Il ne remplace pas le raisonnement : il évite de commencer par les hypothèses les plus spectaculaires.

- **Le défaut est-il dans la mesure ?** Vérifier le même échantillon avec la même méthode, par deux opérateurs si possible. Si l'écart disparaît, la cause est dans la mesure. Arrêter ici.
- **Le défaut est-il présent dans le prélèvement, mais pas sur les autres points du lot ?** Si oui, l'hétérogénéité est en cause (voir section 17).
- **Les matières premières ont-elles changé ?** Comparer les certificats d'analyse, les lots et les dates de réception. Vérifier en particulier la teneur active des tensioactifs et la qualité de l'eau.
- **Le procédé a-t-il changé ?** Comparer les consignes réelles, pas les consignes théoriques : vitesse effectivement atteinte, température mesurée, temps de traitement, ordre d'addition.
- **L'équipement a-t-il changé ?** Vérifier la hauteur de l'agitateur, l'état des chicanes, la position des sondes, l'état des joints et du couvercle.
- **La formule a-t-elle changé ?** Seulement après avoir vérifié tous les points précédents. Une modification de formule doit suivre une procédure de changement contrôlé.

Cet ordre compte. Modifier une formule pour corriger un problème de procédé produit un nouveau produit qui n'est pas tout à fait celui qu'on voulait corriger, et qui peut avoir ses propres défauts.

## 21. Causes liées aux matières premières

Les matières premières varient d'un lot à l'autre. Pour une émulsion, les plus sensibles sont les tensioactifs, les épaississants et l'eau.

Pour un tensioactif, vérifiez la teneur en matière active, le HLB annoncé, la température de fusion et l'historique de stockage. Un même nom commercial peut désigner des produits légèrement différents selon le fournisseur. Un écart de quelques pour cent de teneur active peut suffire à changer la quantité réelle d'interface disponible.

Pour un épaississant, vérifiez la granulométrie de la poudre, le temps d'hydratation prévu et la tendance à former des grumeaux. Un épaississant mal hydraté laisse des particules non gonflées qui modifient la viscosité et la texture.

Pour l'eau, vérifiez la conductivité et le pH, surtout si la formule contient un électrolyte ou un tensioactif ionique. Une eau plus minérale peut modifier l'efficacité d'un émulsionnant.

## 22. Causes liées au procédé

Le procédé est souvent la cause principale d'un écart après un changement d'échelle. Les variables à comparer sont les suivantes.

- **Vitesse réelle.** La consigne n'est pas forcément la vitesse atteinte, surtout sur un agitateur chargé. Relevez la vitesse ou la puissance absorbée pendant le lot.
- **Temps de traitement.** Un temps trop court peut laisser des gouttes grossières ; un temps trop long peut dégrader une formule sensible à la température.
- **Température.** Vérifiez la température de chaque phase au moment de l'addition, pas seulement la température de consigne.
- **Ordre d'addition et débit.** Un changement d'ordre ou une addition plus rapide modifie la répartition des tensioactifs à l'interface.
- **Puissance spécifique.** Comparez la puissance par unité de masse, pas seulement la vitesse de rotation.

## 23. Causes liées à l'équipement

L'équipement cible ne diffère pas du pilote seulement par son volume. Les écarts fréquents sont les suivants.

- Une hauteur d'agitateur mal réglée modifie la zone de cisaillement et la circulation du liquide.
- Une chicane absente ou mal fixée crée un vortex qui réduit le mélange vertical.
- Une sonde de température placée près de la paroi indique une valeur plus élevée que le centre du lot.
- Un joint, une garniture ou un couvercle mal ajusté peuvent faire entrer de l'air, qui produit des bulles et modifie l'aspect.

Ces points sont souvent sous-estimés, parce qu'ils ne figurent pas dans la formule. Ils doivent figurer dans le dossier de transfert (section 7).

## 24. Causes liées à la mesure

Une mesure peut produire un écart sans qu'il existe un écart réel. Trois causes sont fréquentes.

- **Définition du diamètre.** Un diamètre de Feret et un diamètre équivalent ne donnent pas le même résultat (voir la partie 07).
- **Seuil de détection.** Un seuil de l'analyseur d'images, ou une fenêtre d'acquisition, peut éliminer ou ajouter des gouttes.
- **Dilution.** Une dilution dans un milieu qui n'est pas la phase continue peut modifier la taille apparente des gouttes, par floculation ou par dissolution partielle.

Avant de conclure à un écart réel, refaites la mesure sur le lot de référence avec la même méthode. Si la référence change aussi, le problème est dans la mesure.

## 25. Cas 1 : séparation après transfert

Une crème de référence est fabriquée à 1 litre sur un agitateur de 0,10 m tournant à 600 tr/min. Le transfert vers un réacteur de 0,30 m est fait avec la règle de vitesse de bout de pale constante, soit 200 tr/min (voir section 5). Après deux semaines à 25 °C, le lot industriel présente une couche de crème de 6 % de volume. La référence de laboratoire n'en présente pas.

Calcul de l'écart de procédé. La vitesse de bout de pale est la même dans les deux cas, environ 3,1 m/s (π × 0,10 × 10 tr/s ; π × 0,30 × 3,33 tr/s). Mais la puissance absorbée suit N³D⁵. Le rapport des puissances vaut (1/3)³ × 3⁵ = 9 ; le rapport des volumes vaut 3³ = 27. La puissance par unité de volume dans le réacteur industriel vaut donc un tiers de celle du pilote (9 ÷ 27).

Interprétation : la règle de bout de pale a conservé le cisaillement de pale, mais elle a réduit l'énergie moyenne par unité de volume. Les gouttes produites sont plus grosses, et la distribution est plus large. Un D90 en volume plus élevé est cohérent avec ce mécanisme.

Décision. Ne pas modifier la formule. Réaliser un essai à 288 tr/min (règle P/V constant) sur l'échelle intermédiaire, mesurer la distribution et la stabilité accélérée, puis décider sur l'équipement cible. Cet exemple est pédagogique : les valeurs sont choisies pour illustrer le calcul.

## 26. Cas 2 : texture plus fluide que la référence

Un lot industriel a une viscosité de 8 000 mPa·s, alors que la référence de laboratoire est à 12 000 mPa·s. L'aspect est plus fluide, et la formule est identique. Les mesures de taille de goutte montrent une distribution légèrement plus fine.

Hypothèses à tester, dans l'ordre :

1. **Mesure.** La viscosité a-t-elle été mesurée à la même vitesse de cisaillement et à la même température ? Un écart de température peut modifier la lecture ; il faut donc le noter et le contrôler.
2. **Matière.** L'épaississant a-t-il été hydraté pendant le même temps ? Une hydratation incomplète réduit la viscosité.
3. **Procédé.** La température de la phase épaississante était-elle la même ? Une température trop élevée peut réduire la viscosité apparente ou dégrader le réseau.

Le résultat le plus instructif est le suivant : si la viscosité est mesurée à la même température et que l'épaississant est hydraté dans les mêmes conditions, l'écart est probablement lié au procédé ou à la matière, non à l'équipement. Un test de confirmation consiste à refaire un lot de vérification avec un seul paramètre modifié.

## 27. Tester une seule cause à la fois

Le piège le plus fréquent du diagnostic est de modifier plusieurs variables en même temps. Si le lot suivant est meilleur, on ne sait pas quelle modification a agi, ni si une autre a aggravé le problème.

Règle pratique : une seule variable par essai, avec une référence fixe et une mesure définie à l'avance. Si le temps est limité, choisissez la variable la plus probable, et notez ce qui n'a pas été testé.

## 28. Plan de confirmation

Une cause probable doit être confirmée par un essai indépendant. Le plan minimal comporte :

- un lot de référence, produit dans les conditions validées ;
- un lot avec la seule modification retenue ;
- au moins trois lots de vérification, pour estimer la variabilité ;
- les mêmes méthodes de mesure, avec un opérateur différent pour la moitié des mesures si possible.

La confirmation n'est acceptée que si le lot modifié se situe dans les critères d'acceptation fixés avant l'essai. Un lot meilleur qu'attendu n'est pas une preuve à lui seul.

## 29. Erreurs fréquentes du diagnostic

- **Corriger la formule au lieu du procédé.** Le défaut revient avec le lot suivant, et la nouvelle formule introduit un nouveau risque.
- **Accepter la première explication plausible.** Une explication cohérente n'est pas une preuve.
- **Conclure sur un seul lot.** Un lot isolé peut être un hasard.
- **Oublier la mesure.** Un écart de méthode est un écart réel dans le dossier, même s'il n'est pas dans le produit.
- **Ne pas consigner les tentatives.** Les essais qui n'ont pas résolu le problème sont aussi informatifs que ceux qui l'ont résolu.

## 30. Synthèse du diagnostic

Une fiche de diagnostic doit contenir :

1. la description du défaut, avec la méthode et la date d'apparition ;
2. la référence utilisée et la comparaison faite ;
3. les causes examinées, par famille, et le résultat de chaque test ;
4. la cause retenue, son niveau de preuve et ce qui reste incertain ;
5. l'action corrective, son responsable et le plan de confirmation.

Un diagnostic qui n'aboutit pas à une cause claire reste utile s'il dit précisément ce qui a été exclu et ce qu'il reste à tester.
## 31. Structure du dossier de transfert

La section 7 a présenté le contenu minimal du dossier de transfert. Cette section en donne la structure pratique. Un dossier utile se lit de haut en bas sans poser de question à son auteur. Il contient une page de synthèse, des annexes datées et une liste des versions.

Ordre recommandé :

1. page de synthèse : produit, équipement cible, décision demandée, date ;
2. formule de référence et matières premières, avec les certificats et les lots utilisés ;
3. procédé maître, rédigé comme une instruction de fabrication ;
4. calcul d'échelle, avec la règle retenue et sa justification (section 5) ;
5. résultats pilote, présentés en tableaux et non seulement en commentaires ;
6. plan de validation et critères d'acceptation ;
7. résultats de validation, lot par lot ;
8. écarts, déviations et actions correctives ;
9. conclusion et décision signée.

Chaque document porte un numéro de version, une date et le nom de la personne qui l'a rédigé. Une modification après signature crée une nouvelle version, et l'ancienne reste archivée.

## 32. Le procédé maître

Le procédé maître est l'instruction de fabrication qui décrit le lot à produire. Il doit être assez précis pour qu'un opérateur qui n'a pas participé aux essais obtienne le même produit.

Il comprend :

- la liste des équipements, avec leur volume utile, le type d'agitateur et son diamètre ;
- les consignes de vitesse, de température et de durée, chacune avec sa tolérance ;
- l'ordre d'introduction des matières, avec le point d'addition et le débit ;
- les contrôles en cours de fabrication, avec leur fréquence et leur méthode ;
- les points d'arrêt : ce qui doit être vérifié avant de passer à l'étape suivante ;
- les actions à prendre en cas d'écart pendant le lot.

Une consigne « agiter jusqu'à homogénéité » n'est pas acceptable. Une consigne « agiter à 288 tr/min pendant 20 minutes, puis contrôler l'aspect et prélever deux échantillons » peut être suivie, contrôlée et reproduite.

## 33. Fixer les critères d'acceptation

Un critère d'acceptation sépare un lot conforme d'un lot à examiner. Il doit être fixé avant les essais de validation, à partir de deux sources : les exigences du produit (aspect, texture, stabilité) et la variabilité du procédé de référence.

Deux erreurs sont fréquentes. La première consiste à fixer un critère après avoir vu les résultats, ce qui revient à choisir le critère qui convient au lot. La seconde consiste à fixer un critère trop étroit, qui sera dépassé par la variabilité normale du procédé même si le produit est bon.

Exemple pédagogique : pour un D50 de référence de 2,0 µm, un critère de 2,0 ± 0,3 µm (soit de 1,7 à 2,3 µm) est choisi. Ce critère doit être comparé aux résultats des lots de référence : si ces lots varient déjà de ±0,3 µm, le critère est trop étroit pour être utile ; s'ils varient de ±0,05 µm seulement, le critère peut être plus serré.

## 34. Plan de validation sur l'équipement cible

La validation sur l'équipement cible vérifie que le procédé maître produit des lots conformes aux critères. Le plan minimal est le suivant :

- au moins trois lots consécutifs, fabriqués avec le procédé maître tel qu'il est écrit ;
- un prélèvement par lot à au moins deux positions, comme indiqué à la section 17 ;
- les mesures prévues au plan : taille de goutte, viscosité, aspect, et stabilité accélérée sur un sous-ensemble de lots ;
- un enregistrement des paramètres réels : vitesse, puissance, température, temps, débit d'ajout.

Les trois lots ne donnent pas une estimation fiable de la variabilité, mais ils permettent de détecter un problème grossier. Pour une décision de production en série, le plan doit prévoir davantage de lots, ou un suivi sur plusieurs semaines.

## 35. Lire les résultats de trois lots

Supposons que trois lots de validation donnent les D50 suivants : 1,9 µm, 2,1 µm et 2,2 µm, avec un critère de 1,7 à 2,3 µm.

- moyenne : (1,9 + 2,1 + 2,2) ÷ 3 ≈ 2,07 µm ;
- écart-type d'échantillon : environ 0,15 µm ;
- coefficient de variation : 0,15 ÷ 2,07 ≈ 7 % ;
- position par rapport au critère : les trois valeurs sont dans l'intervalle.

Conclusion correcte : les trois lots sont conformes au critère, et leur moyenne est proche de la cible. Le coefficient de variation de 7 % est un indicateur à surveiller, mais trois lots ne suffisent pas à le considérer comme connu. Une conclusion incorrecte serait : « le procédé est maîtrisé », sans précision sur le nombre de lots.

## 36. Documents à conserver

Le dossier de transfert ne se limite pas aux résultats. Les documents suivants doivent être archivés, dans la durée prévue par le système qualité de l'entreprise :

- les fiches de lot signées, avec les paramètres réels ;
- les certificats d'analyse des matières premières utilisées ;
- les relevés de puissance, de température et de vitesse, si l'équipement les enregistre ;
- les fiches de prélèvement, avec l'heure, le point et l'opérateur ;
- les rapports d'analyse, avec la méthode et la version du mode opératoire ;
- le journal des écarts et des actions correctives ;
- la version signée du procédé maître et des critères d'acceptation.

Un document qui n'est pas retrouvable ne sert pas à la décision. Il doit être classé avec un numéro unique, et la liste des documents doit figurer dans la synthèse.

## 37. Écarts et déviations

Une déviation est un écart par rapport au procédé maître, constaté pendant la fabrication ou l'analyse. Elle doit être enregistrée au moment où elle est constatée, pas plus tard.

Chaque déviation comporte :

- la description de l'écart, avec la consigne prévue et la valeur réelle ;
- l'impact possible sur le produit, évalué par la personne compétente ;
- la décision : poursuivre, retenir le lot pour examen, ou rejeter ;
- l'action corrective, si elle est nécessaire, et son délai.

Une déviation n'est pas un échec personnel. Elle est une information sur le procédé. Le système qualité doit permettre de la déclarer sans crainte, sinon les écarts restent cachés et se répètent.

Les exigences détaillées de bonnes pratiques de fabrication cosmétique sont décrites dans la norme ISO 22716, citée dans les parties précédentes de cette formation.

## 38. Changements contrôlés

Tout changement après validation déclenche une évaluation. Le changement peut concerner la formule, une matière première (changement de fournisseur ou de grade), l'équipement, le procédé, le lieu de fabrication ou le contrôle.

L'évaluation se pose trois questions :

1. Le changement peut-il modifier la qualité du produit ou la validité de la méthode d'analyse ?
2. Quelle partie de la validation doit être refaite ?
3. Qui valide le changement, et quand peut-il être mis en œuvre ?

Un changement mineur peut être justifié par un essai court. Un changement de fournisseur de tensioactif, par exemple, demande en général une comparaison de lots, car la même dénomination peut recouvrir des produits voisins.

## 39. Rôles et responsabilités

Le transfert implique plusieurs fonctions. Chacune doit savoir ce qu'elle décide.

- **Recherche et développement** : rédige la formule et le procédé de référence, fournit les données de laboratoire, propose le calcul d'échelle.
- **Production** : adapte le procédé maître à l'équipement, exécute les lots, enregistre les paramètres réels, signale les écarts.
- **Qualité** : valide les critères d'acceptation, contrôle les lots, décide de la libération, supervise les déviations.
- **Direction technique** : arbitre en cas de désaccord, approuve les changements importants.

Le désaccord entre R&D et production sur la faisabilité d'un procédé doit être tranché par écrit, avec les données disponibles, et non par l'urgence.

## 40. Décision de libération

Après les lots de validation, la décision de libération prend l'une des quatre formes suivantes :

- **libérer** : tous les critères sont respectés, et les écarts éventuels n'ont pas d'impact ;
- **retenir** : un critère est dépassé ou un écart n'est pas évalué ; le lot reste bloqué jusqu'à examen ;
- **retester** : les résultats sont ambigus ; un nouvel échantillon est analysé avec la même méthode, dans un délai fixé ;
- **rejeter** : le lot ne peut pas être utilisé, et la cause est recherchée.

Une décision de libération ne doit pas être prise à partir d'un seul résultat isolé. Si un lot est retenu, la décision suivante ne peut pas être prise sans consulter le dossier complet.

## 41. Revue après transfert

Un transfert n'est pas terminé à la première libération. Une revue après une période définie, par exemple trois mois de production, vérifie que le procédé reste dans les critères. Elle examine :

- les tendances des mesures de taille, de viscosité et de stabilité, lot après lot ;
- les écarts et déviations, leur fréquence et leurs causes ;
- les changements survenus (matières, personnel, équipement) ;
- la nécessité d'ajuster le procédé maître ou les critères.

La revue produit un document daté, qui devient une annexe du dossier de transfert. Si elle montre une dérive, elle déclenche une nouvelle évaluation (section 38).

## 42. Erreurs fréquentes dans le dossier de transfert

- **Un dossier qui ne décrit que le résultat**, sans les paramètres réels de fabrication.
- **Des critères d'acceptation fixés après les essais**, ou modifiés pour faire passer un lot.
- **Une validation sur un seul lot**, présentée comme une preuve de maîtrise.
- **Des consignes vagues** dans le procédé maître, comme « agiter jusqu'à homogénéité ».
- **Des documents non datés ou non signés**, ce qui rend le dossier inutilisable en cas de contrôle.
- **Une révision du procédé sans nouvelle évaluation**, ce qui fait diverger la production du dossier.

Un bon dossier se relit facilement. Si une personne qui n'a pas participé au transfert peut comprendre la décision et la reproduire, le dossier remplit son rôle.
## 43. Étude de cas complète : transfert d'une émulsion de 20 litres à 200 litres

Cette étude de cas reprend les notions des sections 4 à 18 et 25 à 42. Toutes les données sont fictives et pédagogiques. Elles ne représentent aucun produit réel.

**Contexte.** Une émulsion huile dans eau de référence est fabriquée à 20 litres sur un pilote : agitateur de diamètre D₁ = 0,15 m, vitesse N₁ = 500 tr/min. La production prévoit une cuve de 200 litres. Le volume est multiplié par 10 ; en géométrie semblable, le diamètre de l'agitateur est donc multiplié par 10^(1/3) ≈ 2,15, soit D₂ ≈ 0,32 m.

**Données du pilote (lot de référence).** D50 en volume de 2,0 µm ; viscosité de 12 000 mPa·s ; aucune séparation après quatre semaines à 40 °C.

**Question de transfert.** Quelle vitesse régler sur la cuve de 200 litres ? Deux règles sont candidates : vitesse en bout de pale constante, ou puissance par volume constante.

## 44. Calcul des deux points de départ

Règle de bout de pale constante : N₂ = N₁ × (D₁ ÷ D₂) = 500 × (0,15 ÷ 0,32) ≈ 234 tr/min. La valeur retenue, arrondie, est 232 tr/min avec D₂ = 0,323 m, qui donne exactement la même vitesse de pale qu'au pilote, soit environ 3,9 m/s (π × 0,15 × 8,33 ≈ π × 0,323 × 3,87).

Règle de puissance par volume constante : N₂ = N₁ × (D₁ ÷ D₂)^(2/3) = 500 × (0,464)^(2/3) ≈ 300 tr/min.

Pour comparer, calculez le rapport P/V obtenu avec la règle de bout de pale. Le rapport de puissance est (N₂/N₁)³ × (D₂/D₁)⁵ ; le rapport de volume est (D₂/D₁)³. Le rapport P/V vaut donc (N₂/N₁)³ × (D₂/D₁)². Avec N₂/N₁ ≈ 0,464 et D₂/D₁ ≈ 2,15, on obtient 0,100 × 4,64 ≈ 0,46. La cuve de 200 litres dissiperait donc, par unité de volume, environ 46 % de l'énergie du pilote. Avec la règle de puissance constante, ce rapport vaut 1 par construction.

## 45. Quelle règle choisir

Le choix dépend du mécanisme qui limite la qualité de l'émulsion. Deux situations sont à distinguer :

- si la taille de goutte est gouvernée par le cisaillement local près de l'agitateur, la règle de bout de pale est une bonne hypothèse de départ ;
- si la taille de goutte dépend de l'énergie moyenne dans la cuve, la règle de puissance par volume est plus sûre.

Dans cette étude, la séparation observée après transfert suggère que l'énergie moyenne est insuffisante (voir section 25). La règle de puissance par volume constante est donc le choix raisonnable pour un premier essai, à condition de vérifier la vitesse maximale admise par l'agitateur et la puissance installée.

## 46. Plan de confirmation sur l'échelle intermédiaire

Un essai de 60 litres, avec un agitateur de diamètre intermédiaire, permet de valider l'hypothèse avant la cuve de 200 litres. Le plan minimal est le suivant :

- deux conditions de vitesse : 232 tr/min (bout de pale) et 300 tr/min (P/V constant), en plus du lot de référence à 20 litres ;
- un lot par condition, avec les mêmes matières et le même ordre d'addition ;
- mesure de la taille de goutte (D50 et D90 en volume), de la viscosité et du comportement après une semaine à 40 °C, avec témoin.

Le critère d'acceptation est fixé avant l'essai : D50 entre 1,7 et 2,3 µm, aucune séparation visible après une semaine à 40 °C, viscosité comprise entre 10 000 et 14 000 mPa·s. Ces valeurs sont pédagogiques.

## 47. Résultats fictifs de l'essai intermédiaire

| Condition | N (tr/min) | D50 (µm) | D90 (µm) | Viscosité (mPa·s) | Séparation à 1 semaine, 40 °C |
|---|---|---|---|---|---|
| Référence 20 L | 500 | 2,0 | 3,6 | 12 000 | aucune |
| 60 L, bout de pale | 232 | 2,5 | 4,8 | 11 500 | faible crémage |
| 60 L, P/V constant | 300 | 2,1 | 3,8 | 11 900 | aucune |

Lecture : la condition à 232 tr/min reproduit l'effet observé en production. Le D50 augmente, le D90 augmente davantage, et un crémage apparaît. La condition à 300 tr/min reste dans les critères. Un seul essai par condition ne suffit pas pour une décision de production ; il faut au moins trois lots (section 34).

## 48. Décision et plan de production

Décision proposée : fixer la vitesse de la cuve de 200 litres à 300 tr/min, sous réserve de trois lots de validation consécutifs dans les critères. Mettre à jour le procédé maître (section 32) avec la vitesse, la durée et le point d'addition retenus. Enregistrer la puissance absorbée réelle pendant les trois lots.

Ne pas corriger la formule pour compenser le crémage observé en 232 tr/min. Le problème vient du procédé, et une formule modifiée serait un nouveau produit à évaluer séparément.

## 49. Ce que cette étude montre

- Une règle d'échelle est un point de départ, pas une garantie.
- Les deux règles produisent des résultats différents dont l'écart se calcule (ici un rapport P/V de 0,46 contre 1).
- La décision s'appuie sur un essai intermédiaire, puis sur des lots de validation, et non sur un calcul seul.
- Le dossier de transfert doit contenir les deux hypothèses, les résultats de chacune et la raison du choix.

## 50. Corrigé de l'exercice P1 : vitesse pour un volume triplé

Un pilote de 10 litres, de diamètre D₁ = 0,12 m, tourne à 400 tr/min. La cuve cible a un volume triple et le même rapport géométrique. Calculer la vitesse avec la règle de bout de pale constante.

Corrigé : le diamètre est multiplié par 3^(1/3) ≈ 1,44, donc D₂ ≈ 0,173 m. Vitesse : N₂ = 400 × (0,12 ÷ 0,173) ≈ 277 tr/min.

## 51. Corrigé de l'exercice P2 : rapport de puissance

Avec les données de la section 50, calculer le rapport de puissance absorbée P₂/P₁ si la vitesse est celle de la règle de bout de pale.

Corrigé : P₂/P₁ = (N₂/N₁)³ × (D₂/D₁)⁵ = (0,6925)³ × (1,44)⁵ ≈ 0,332 × 6,2 ≈ 2,06. La puissance absorbée est donc environ deux fois celle du pilote, alors que le volume a triplé.

## 52. Corrigé de l'exercice P3 : temps de mélange

Un traceur atteint 95 % de l'homogénéité finale en 40 secondes à 500 tr/min, sur le pilote. Estimer le temps à 300 tr/min, en supposant que le temps de mélange varie comme l'inverse de la vitesse.

Corrigé : t₂ = 40 × (500 ÷ 300) ≈ 67 secondes. Cette estimation est une règle de premier ordre. Elle doit être vérifiée par mesure sur l'équipement cible, car elle ignore la géométrie et la viscosité.

## 53. Corrigé de l'exercice P4 : lecture d'un écart

Un lot industriel présente une taille de goutte D90 deux fois plus grande que la référence, mais un D50 identique. Quelle hypothèse est la plus probable ?

Corrigé : une distribution élargie avec un D50 stable indique une population de grosses gouttes peu nombreuses. Cela peut venir d'un mélange inhomogène, d'un point d'addition mal placé, ou d'un prélèvement qui ne représente pas la cuve. Avant de conclure, comparer les prélèvements à deux positions (section 17) et vérifier la mesure (section 24).

## 54. QCM de la partie

**QCM 1.** Dans la règle de puissance par volume constante, la vitesse varie comme :
(a) D⁻¹ ; (b) D⁻²/³ ; (c) D⁻² ; (d) D⁰.
Réponse : (b). Voir section 5.

**QCM 2.** Un traceur atteint 95 % d'homogénéité en 40 s. Ce critère :
(a) est universel ; (b) doit être fixé avant l'essai ; (c) se déduit de la viscosité ; (d) n'est pas nécessaire.
Réponse : (b). Voir section 14.

**QCM 3.** Une mesure de viscosité à 25 °C est comparée à une référence à 20 °C. La conclusion immédiate est :
(a) le lot est meilleur ; (b) l'écart peut venir de la température ; (c) la formule a changé ; (d) le procédé est correct.
Réponse : (b). Voir section 26.

**QCM 4.** Une déviation constatée pendant un lot doit être :
(a) notée après la libération ; (b) enregistrée au moment où elle est constatée ; (c) ignorée si le lot passe ; (d) corrigée sans trace.
Réponse : (b). Voir section 37.

**QCM 5.** Trois lots de validation sont dans le critère. Cela permet de conclure :
(a) que le procédé est maîtrisé ; (b) que le procédé est probablement conforme, sous réserve de lots supplémentaires ; (c) que la variabilité est connue ; (d) que la revue après transfert est inutile.
Réponse : (b). Voir section 35.

## 55. Questions de réflexion, avec éléments de corrigé

**Q1.** Pourquoi la règle de bout de pale est-elle souvent préférée pour une première estimation ?
Éléments : elle conserve le cisaillement local de l'agitateur, elle est simple à calculer, et elle donne un point de départ facile à relier au pilote. Son défaut est qu'elle réduit l'énergie moyenne par volume.

**Q2.** Un lot de production est libéré avec un D90 légèrement au-dessus du critère, mais un D50 et une viscosité conformes. Que faites-vous ?
Éléments : la décision n'est pas automatique. Il faut évaluer si le D90 dépasse le seuil de la spécification, examiner la distribution, vérifier la mesure, et consigner la déviation. Une libération sans cette évaluation n'est pas acceptable.

**Q3.** Quelle information manquerait si le dossier de transfert ne contenait que les vitesses de consigne ?
Éléments : la vitesse réellement atteinte, la puissance absorbée, les températures effectives, l'ordre et le débit d'addition, et la position des prélèvements. Sans ces données, le lot ne peut pas être reproduit.
## 56. Glossaire des termes clés

**Changement d'échelle (scale-up).** Passage d'un procédé du laboratoire ou du pilote à un équipement de plus grand volume, avec une nouvelle évaluation des conditions de fabrication.

**Critère d'acceptation.** Valeur ou intervalle qui sépare un lot conforme d'un lot à examiner. Fixé avant la validation.

**Déviation.** Écart constaté par rapport au procédé maître, enregistré au moment où il survient.

**Dossier de transfert.** Ensemble daté et signé qui justifie le procédé retenu à la nouvelle échelle.

**Équipement cible.** Équipement de production sur lequel le procédé doit être validé.

**Lot de validation.** Lot fabriqué avec le procédé maître, à l'équipement cible, pour vérifier les critères.

**Procédé maître.** Instruction de fabrication qui décrit le lot à produire, avec consignes, tolérances et points d'arrêt.

**Puissance par unité de volume (P/V).** Puissance absorbée par l'agitateur divisée par le volume de la cuve, en W/m³.

**Puissance spécifique (ε).** Puissance dissipée par unité de masse de liquide, en W/kg.

**Règle de bout de pale constante.** Règle d'échelle qui conserve la vitesse linéaire en bout de pale, en réduisant la vitesse de rotation quand le diamètre augmente.

**Règle de puissance par volume constante.** Règle d'échelle qui conserve la puissance par unité de volume, sous hypothèse de géométrie semblable et de régime turbulent.

**Reynolds de l'agitation (Re).** Nombre sans dimension qui caractérise le régime d'écoulement dans la cuve.

**Temps de mélange.** Temps nécessaire pour atteindre une homogénéité définie après une addition, mesuré à l'aide d'un traceur.

**Validation.** Démonstration, par des résultats mesurés, que le procédé produit des lots conformes à l'équipement cible.

## 57. Symboles et unités

| Symbole | Signification | Unité usuelle |
|---|---|---|
| D | diamètre de l'agitateur | m |
| N | vitesse de rotation | tr/s (formules), tr/min (équipement) |
| v | vitesse en bout de pale | m/s |
| P | puissance absorbée | W |
| V | volume de la cuve | m³ ou L |
| ρ | masse volumique | kg/m³ |
| μ | viscosité dynamique | Pa·s |
| Np | nombre de puissance | sans dimension |
| Re | nombre de Reynolds de l'agitation | sans dimension |
| ε | puissance spécifique | W/kg |

Attention aux unités. La vitesse est souvent lue en tours par minute sur l'équipement, mais les formules demandent des tours par seconde. Une erreur d'un facteur 60 est fréquente et donne un résultat faux sans signal d'alarme apparent.

## 58. Erreurs fréquentes en changement d'échelle

- **Multiplier les quantités sans reconsidérer le procédé.** Le temps, la vitesse et le point d'addition doivent être réévalués.
- **Choisir une règle d'échelle par habitude.** La règle doit correspondre au mécanisme qui limite la qualité du produit.
- **Confondre vitesse de consigne et vitesse réelle.** Un agitateur chargé peut tourner moins vite que la consigne.
- **Ignorer la température réelle au point de mesure.** Une sonde près de la paroi ne représente pas le centre.
- **Oublier la mesure.** Un écart de méthode se comporte comme un écart réel.
- **Libérer un lot sur un seul résultat favorable.** Un résultat isolé ne prouve pas la maîtrise.

## 59. Références à vérifier avant diffusion

Les références suivantes sont citées pour orienter la lecture. Elles n'ont pas été vérifiées dans la session de rédaction. Elles doivent être confirmées (titre, édition, pages) avant toute diffusion.

- Paul, E. L., Atiemo-Obeng, V. A. et Kresta, S. M. (éd.), *Handbook of Industrial Mixing*, Wiley, 2004 : règles d'échelle, puissance, temps de mélange.
- Norme ISO 22716 (bonnes pratiques de fabrication des produits cosmétiques) : déjà citée dans les parties précédentes comme confirmée.

Les règles d'échelle présentées dans les sections 5 et 6 sont des règles usuelles. Leur domaine de validité doit être confirmé sur le procédé et l'équipement réels.

## 60. Liste de contrôle avant un transfert

- La formule de référence est figée et ses matières premières sont identifiées par lot.
- Le procédé de référence est décrit avec les vitesses, températures et durées réelles.
- L'équipement cible est caractérisé : volume utile, diamètre d'agitateur, puissance installée, chauffage et refroidissement.
- La règle d'échelle est choisie et justifiée par le mécanisme dominant.
- Un essai intermédiaire est prévu, avec des critères fixés à l'avance.
- Les critères d'acceptation et les méthodes de mesure sont écrits et approuvés.
- Le plan de validation prévoit au moins trois lots consécutifs.
- Les documents à conserver sont listés, avec leur responsable.

## 61. Carte de la partie

La partie se déroule en cinq temps.

1. **Sécurité et enjeux** (sections 1 à 3) : ce qui change lorsqu'on passe à une grande cuve.
2. **Grandeurs et règles** (sections 4 à 8) : vitesse, puissance, Reynolds, règles d'échelle, dossier de transfert.
3. **Pilote et mesures** (sections 9 à 18) : plan d'essais, puissance spécifique, temps de mélange, prélèvement.
4. **Diagnostic et dossier** (sections 19 à 42) : écarts, causes, validation, libération.
5. **Application et synthèse** (sections 43 à 69) : étude de cas, corrigés, QCM, glossaire et synthèse.

## 62. Démarche en quatre étapes, résumée

1. Caractériser le procédé de référence, avec ses marges.
2. Calculer un point de départ et justifier la règle choisie.
3. Essayer sur une échelle intermédiaire, avec des critères fixés à l'avance.
4. Valider sur l'équipement cible, sur au moins trois lots, puis décider.

## 63. Liens avec les parties précédentes

- La **partie 05** a présenté le procédé d'émulsification. Les variables de cisaillement et de température y sont la base de cette partie.
- La **partie 06** a relié la taille de goutte, la viscosité et la texture. Ces grandeurs servent de critères ici.
- La **partie 07** a introduit la microscopie et la centrifugation. Elle fournit les méthodes de mesure et les règles de comptage.

Le transfert d'échelle est donc la rencontre entre le procédé, la mesure et la décision.

## 64. Questions à se poser avant un transfert

- Quel mécanisme limite la qualité du produit : cisaillement local ou énergie moyenne ?
- Quelles variables peut-on garder, lesquelles doivent changer, et pourquoi ?
- Quelle mesure montrerait le plus tôt qu'un lot dévie ?
- Qui décide si un lot est libéré, et sur quels documents ?
- Quelle information manquerait à une personne qui reprendrait le dossier dans un an ?

## 65. Ce qui reste incertain

Certaines conclusions d'un transfert restent incertaines, même après validation. Il faut les nommer dans le dossier :

- la variabilité réelle d'une production sur plusieurs semaines, que trois lots ne permettent pas d'estimer ;
- l'effet de changements de matières premières non prévus ;
- le comportement à long terme, au-delà des essais de stabilité accélérée ;
- les différences de comportement entre les opérateurs et les équipes.

Une incertitude nommée est une information utile. Une incertitude cachée devient une surprise en production.

## 66. Termes à ne pas confondre

- **Vitesse de rotation et vitesse en bout de pale.** La première est en tours par seconde ou par minute ; la seconde est une vitesse linéaire en m/s.
- **Puissance et puissance spécifique.** La première est une énergie par seconde ; la seconde est divisée par la masse de liquide.
- **Consigne et valeur réelle.** La consigne est ce qu'on règle ; la valeur réelle est ce qui est mesuré.
- **Validation et vérification.** La validation démontre l'adéquation du procédé ; la vérification contrôle un lot donné.
- **Critère et spécification.** Le critère est un seuil de décision pour un essai ; la spécification est une exigence du produit.

## 67. Synthèse de la partie

Passer à une grande échelle ne consiste pas à multiplier les quantités. Il faut comprendre quel mécanisme gouverne la qualité de l'émulsion, choisir une règle d'échelle qui le respecte, vérifier le résultat sur une échelle intermédiaire, puis valider sur l'équipement cible avec des critères fixés à l'avance. Chaque étape produit un document, et chaque décision s'appuie sur une mesure.

## 68. Ce qu'il faut retenir

- Une règle d'échelle est un point de départ. Elle se vérifie par l'essai.
- La vitesse en bout de pale et la puissance par volume ne se conservent pas ensemble. Le choix doit être justifié.
- La puissance absorbée, la température réelle et le temps de mélange doivent être mesurés, pas supposés.
- Un écart se diagnostique par familles de causes, une variable à la fois.
- Une libération repose sur plusieurs lots, un dossier complet et une décision signée.

## 69. Pour aller plus loin

- Relire les sections 25 et 45 (cas de séparation et de texture) et refaire le calcul de la section 44 avec d'autres diamètres.
- Choisir un procédé de votre entreprise et rédiger, pour une seule étape, une fiche de procédé maître conforme à la section 32.
- Préparer une liste de dix questions à poser à l'équipe de production avant un transfert, en vous aidant de la section 64.
## Annexe A — Formules de référence avec unités

Toutes les formules sont données avec leurs unités. Les valeurs de Np et des exposants sont des ordres de grandeur usuels, à confirmer sur la fiche de l'agitateur et sur le procédé réel.

| Grandeur | Formule | Unités | Remarque |
|---|---|---|---|
| Vitesse en bout de pale | v = π × D × N | v en m/s ; D en m ; N en tr/s | Convertir les tr/min en tr/s en divisant par 60 |
| Nombre de Reynolds de l'agitation | Re = ρ × N × D² ÷ μ | ρ en kg/m³ ; N en tr/s ; D en m ; μ en Pa·s | Sans dimension |
| Puissance absorbée | P = Np × ρ × N³ × D⁵ | P en W ; Np sans dimension ; N en tr/s | Np dépend du type d'agitateur et du régime |
| Puissance par volume | P/V | W/m³ | V en m³ (1 L = 10⁻³ m³) |
| Puissance spécifique | ε = P ÷ (ρ × V) | W/kg | Puissance par masse de liquide |
| Règle de bout de pale constante | N₂ = N₁ × (D₁ ÷ D₂) | N en tr/s ou tr/min, même unité | Géométrie semblable |
| Règle de P/V constant | N₂ = N₁ × (D₁ ÷ D₂)^(2/3) | idem | Régime turbulent, géométrie semblable |
| Rapport de P/V à bout de pale constante | (P/V)₂ ÷ (P/V)₁ = D₁ ÷ D₂ | sans dimension | Démonstration : section 44 |
| Diamètre à volume multiplié | D₂ = D₁ × (V₂ ÷ V₁)^(1/3) | m | Géométrie semblable |

**Contrôle d'unité.** Avant tout calcul, écrivez les unités de chaque donnée. Si une vitesse est en tr/min et une formule attend des tr/s, le résultat est faux d'un facteur 60 (ou 3 600 si la puissance est élevée au cube).

**Contrôle de cohérence.** Dans une règle à bout de pale constante, la vitesse en bout de pale doit être la même au pilote et à l'échelle cible. Si ce n'est pas le cas, le calcul a une erreur.

## Annexe B — Fiche de transfert modèle

La fiche suivante résume le transfert. Elle accompagne le dossier complet (section 31) et peut être reprise telle quelle, après adaptation aux équipements.

| Rubrique | Contenu attendu | Exemple (pédagogique) |
|---|---|---|
| Produit et version | Nom interne, numéro de version de la formule | Émulsion O/W de référence, version 3 |
| Équipement de référence | Volume, agitateur, diamètre, vitesse | 20 L, D = 0,15 m, 500 tr/min |
| Équipement cible | Volume utile, agitateur, puissance installée | 200 L, D ≈ 0,32 m, puissance installée à vérifier |
| Règle d'échelle retenue | Règle, justification, point de départ | P/V constant, 300 tr/min |
| Mécanisme dominant | Cisaillement local ou énergie moyenne | Énergie moyenne (voir section 45) |
| Critères d'acceptation | Valeurs, tolérances, date de fixation | D50 de 1,7 à 2,3 µm ; viscosité de 10 000 à 14 000 mPa·s |
| Essai intermédiaire | Volume, condition, résultats | 60 L, deux vitesses, voir section 47 |
| Lots de validation | Nombre, dates, opérateurs | Trois lots consécutifs |
| Écarts | Numéros, décisions | Aucun écart à ce jour (exemple) |
| Décision | Libération, retenue, rejet | Libération sous réserve de la revue à trois mois |
| Signatures | R&D, production, qualité | Noms, fonctions, dates |

## Annexe C — Tableau d'échelle pour une série de volumes

Le tableau suivant applique les deux règles à une même référence : 20 L, D = 0,15 m, 500 tr/min. Toutes les valeurs sont calculées avec les formules de l'annexe A et sont données pour l'exemple.

| Volume (L) | D (m) | N, bout de pale constante (tr/min) | N, P/V constant (tr/min) | P/V relatif (bout de pale) | Vitesse de pale (m/s) à N bout de pale |
|---|---|---|---|---|---|
| 20 | 0,150 | 500 | 500 | 1,00 | 3,9 |
| 60 | 0,216 | 347 | 392 | 0,69 | 3,9 |
| 200 | 0,323 | 232 | 300 | 0,46 | 3,9 |
| 1 000 | 0,553 | 136 | 210 | 0,27 | 3,9 |

Lecture du tableau. La colonne « P/V relatif » vaut D₁ ÷ D₂ : plus la cuve est grande, plus la puissance par volume à bout de pale constante baisse. Pour une cuve de 1 000 L, la règle de bout de pale conserve la vitesse de pale mais ne fournit qu'environ 27 % de la puissance par volume du pilote. Cette observation justifie de ne jamais choisir une règle sans l'avoir confrontée au mécanisme du produit.

Limite. Ce tableau suppose une géométrie semblable, un régime turbulent et un agitateur de même type. Un changement d'agitateur, de chicane ou de rapport hauteur-diamètre rend le tableau inutilisable sans recalcul et sans essai.
## Annexe D — Corrigés détaillés des QCM

**QCM 1 — réponse (b).** Dans la règle de puissance par volume constante, N₂ = N₁ × (D₁ ÷ D₂)^(2/3). La vitesse varie donc comme D^(-2/3). La réponse (a) correspond à la règle de bout de pale, la (c) à une règle de Reynolds constant en régime visqueux, et la (d) à une vitesse indépendante de la taille, ce qui n'est jamais une règle d'échelle.

**QCM 2 — réponse (b).** Le critère de 95 % d'homogénéité est une convention de mesure. Il doit être choisi, justifié et fixé avant l'essai, puis appliqué à tous les essais comparés. Les réponses (a) et (c) sont fausses : le critère n'est pas universel et ne dépend pas directement de la viscosité. La réponse (d) est fausse : sans critère, le temps de mélange n'est pas mesurable.

**QCM 3 — réponse (b).** Une mesure de viscosité à une température différente de la référence ne permet pas de conclure sur le lot. La première hypothèse à vérifier est la température de mesure. La réponse (a) est une conclusion hâtive, la (c) suppose un changement de formule qui n'a pas été vérifié, et la (d) présume la conformité du procédé sans preuve.

**QCM 4 — réponse (b).** Une déviation est enregistrée au moment où elle est constatée, avec la consigne prévue, la valeur réelle et l'évaluation d'impact. Un enregistrement tardif ou une absence de trace rend l'analyse impossible et contrevient aux principes de traçabilité.

**QCM 5 — réponse (b).** Trois lots dans le critère sont un signal positif, mais insuffisant pour estimer la variabilité d'un procédé. La conclusion défendable est qu'il est probablement conforme, sous réserve de lots supplémentaires et d'une revue après transfert.

## Annexe E — Questions d'examen, avec corrigé

**Question 1 (6 points).** Un pilote de 5 litres, de diamètre d'agitateur 0,10 m, tourne à 600 tr/min. La cuve cible a un volume de 100 litres. Calculer le diamètre de l'agitateur à géométrie semblable, la vitesse avec la règle de bout de pale constante, et le rapport de puissance par volume.

*Corrigé.* Le volume est multiplié par 20. Le diamètre est donc multiplié par 20^(1/3) ≈ 2,714, soit D₂ ≈ 0,271 m. Vitesse à bout de pale constante : N₂ = 600 × (0,10 ÷ 0,271) ≈ 221 tr/min. Rapport P/V à bout de pale constante : D₁ ÷ D₂ ≈ 0,37. La cuve cible dissipe donc environ 37 % de la puissance par volume du pilote. Points : diamètre (2), vitesse (2), rapport (2).

**Question 2 (5 points).** Un lot industriel a un D50 en volume de 2,1 µm, mais un D90 de 6,5 µm, alors que la référence a un D50 de 2,0 µm et un D90 de 3,6 µm. Quelle hypothèse est la plus probable, et quelle mesure la confirmerait ?

*Corrigé.* Le D50 stable et le D90 élevé indiquent une population de grosses gouttes peu nombreuses, qui pèsent fortement en volume. Les causes possibles sont une homogénéisation insuffisante, un point d'addition mal placé ou une hétérogénéité de prélèvement. Une comparaison de prélèvements à deux positions, avec la même méthode de mesure et un contrôle du seuil de détection (section 24), permet de trancher. Points : hypothèse (3), mesure de confirmation (2).

**Question 3 (4 points).** Pourquoi un critère d'acceptation doit-il être fixé avant la validation ?

*Corrigé.* Un critère fixé après les résultats peut être choisi pour faire passer le lot. Il perd alors sa valeur de décision et ne permet plus de distinguer un procédé conforme d'un procédé dérivé. Il doit être justifié par les exigences du produit et par la variabilité du procédé de référence (section 33). Points : raison (2), lien avec la référence (2).

**Question 4 (5 points).** Pendant un lot de validation, la température du centre est restée 4 °C sous la consigne pendant 15 minutes. Le lot est conforme sur tous les critères. Que décidez-vous ?

*Corrigé.* L'écart doit être enregistré comme déviation (section 37), avec son impact possible. Le lot n'est pas libéré automatiquement : l'évaluation doit établir si la température a modifié la taille de goutte, la viscosité ou la stabilité, et si la sonde a été mal placée. Selon le résultat, le lot est libéré avec justification ou retenu. Points : enregistrement (2), évaluation d'impact (2), décision motivée (1).

**Question 5 (5 points).** Citer les trois éléments qu'un dossier de transfert doit contenir pour qu'un tiers puisse reproduire le lot.

*Corrigé.* Le procédé maître avec consignes et tolérances, les paramètres réels de fabrication (vitesse effective, puissance, température, temps, débit d'ajout), et la position et la méthode des prélèvements. Points : un point par élément, deux points pour une justification.

## Annexe F — Grille de revue d'un dossier de transfert

La grille suivante sert à relire un dossier avant la décision de libération. Chaque ligne se coche par « oui », « non » ou « non applicable », avec une justification pour « non ».

| Rubrique | Question de contrôle | Réponse attendue |
|---|---|---|
| Formule | Les matières premières sont-elles identifiées par lot et par certificat ? | Oui |
| Procédé de référence | Les vitesses, températures et durées sont-elles les valeurs réelles ? | Oui |
| Équipement | Le volume, l'agitateur et la puissance installée sont-ils décrits ? | Oui |
| Règle d'échelle | La règle est-elle justifiée par le mécanisme dominant ? | Oui |
| Essai intermédiaire | Les critères ont-ils été fixés avant l'essai ? | Oui |
| Critères | Les critères sont-ils justifiés par la référence et le produit ? | Oui |
| Validation | Y a-t-il au moins trois lots consécutifs ? | Oui |
| Mesures | Les méthodes sont-elles décrites avec leur version ? | Oui |
| Écarts | Toutes les déviations sont-elles enregistrées et évaluées ? | Oui |
| Décision | La décision est-elle motivée et signée ? | Oui |

Une réponse « non » sur la règle d'échelle, les critères ou les écarts bloque la décision. Une réponse « non » sur la formulation d'un document peut être corrigée sans bloquer le lot, mais elle doit être corrigée avant archivage.

## Annexe G — Compte rendu d'essai intermédiaire, modèle

**Titre.** Essai intermédiaire de transfert, émulsion de référence, 60 litres.

**Objectif.** Comparer deux règles d'échelle à 60 litres avant le passage à 200 litres.

**Équipement.** Cuve de 60 litres, agitateur de diamètre 0,216 m, chauffage par enveloppe, sonde de température au centre et près de la paroi.

**Conditions.** Deux vitesses : 347 tr/min (bout de pale constante) et 392 tr/min (P/V constant), en plus du lot de référence à 20 litres à 500 tr/min. Même formule, même ordre d'addition, même débit d'ajout.

**Méthodes.** Taille de goutte par diffraction laser, avec contrôle par microscopie sur un échantillon, selon la partie 07. Viscosité à 25 °C, même cisaillement que la référence. Stabilité : une semaine à 40 °C, témoin inclus.

**Résultats.** Présentés dans un tableau, lot par lot, avec les paramètres réels (vitesse, puissance, température, temps).

**Écarts.** Liste des écarts constatés, avec leur numéro de déviation et leur évaluation.

**Interprétation.** Limitée aux données. Toute cause avancée est présentée comme une hypothèse, avec le test qui la confirmerait.

**Conclusion.** Recommandation de règle et de vitesse pour l'équipement cible, sous réserve des lots de validation.

**Signatures.** Auteur, relecteur qualité, date.

Ce modèle est volontairement sobre. Un compte rendu doit permettre de décider, pas de raconter l'essai.

## Annexe H — Exercices supplémentaires, avec réponses

**Exercice H1.** Un pilote de 10 litres (D = 0,12 m) tourne à 400 tr/min. Calculer la vitesse en bout de pale et la vitesse de rotation à 100 litres avec la règle de bout de pale constante.

*Réponse.* Vitesse de pale au pilote : π × 0,12 × 6,67 tr/s ≈ 2,51 m/s. Diamètre à 100 litres : 0,12 × 10^(1/3) ≈ 0,258 m. Vitesse : N₂ = 400 × (0,12 ÷ 0,258) ≈ 186 tr/min.

**Exercice H2.** Avec les données de H1, calculer le rapport de puissance par volume à bout de pale constante.

*Réponse.* D₁ ÷ D₂ ≈ 0,12 ÷ 0,2585 ≈ 0,46.

**Exercice H3.** Un traceur atteint 95 % de l'homogénéité en 30 s à 400 tr/min. Estimer le temps à 186 tr/min, avec la règle de premier ordre de la section 52.

*Réponse.* t = 30 × (400 ÷ 186) ≈ 65 s. Cette estimation doit être vérifiée sur l'équipement cible.

**Exercice H4.** Un lot présente un D50 de 2,4 µm et un D90 de 4,2 µm, la référence ayant 2,0 µm et 3,6 µm. Le critère est D50 entre 1,7 et 2,3 µm. Le lot est-il conforme ?

*Réponse.* Non : le D50 de 2,4 µm dépasse la limite de 2,3 µm. Le lot doit être retenu et examiné ; le D90 plus élevé suggère une cause de distribution à rechercher (section 53).

**Exercice H5.** Quatre lots de validation donnent des D50 de 2,0, 2,1, 2,2 et 2,4 µm. Calculer la moyenne et l'écart-type d'échantillon.

*Réponse.* Moyenne : 2,175 µm. Écart-type d'échantillon : environ 0,17 µm. Le coefficient de variation est d'environ 8 %. Les quatre lots sont dans l'intervalle de 1,7 à 2,3 µm, sauf le quatrième (2,4 µm), qui dépasse la limite.
## Annexe I — Étude de cas : la vitesse réelle n'est pas la consigne

**Contexte.** La cuve de 200 litres de la section 43 a été réglée à 232 tr/min, soit la vitesse de bout de pale constante, pour un agitateur de 0,323 m. Le contrôleur affiche bien 232 tr/min. Pourtant, le lot de validation n°1 présente un crémage léger, et la distribution est plus large que prévu.

**Premier réflexe, et sa limite.** La tentation est de conclure que la règle d'échelle est fausse. Avant de changer la règle, la vitesse réelle doit être vérifiée. La vitesse affichée est une consigne ; elle peut ne pas correspondre à la rotation effective de l'agitateur, surtout si le couple résistant augmente avec la viscosité.

**Mesure.** Un tachymètre optique, pointé sur l'arbre, donne 210 tr/min pendant le lot. La puissance absorbée, relevée sur l'afficheur de l'entraînement, est inférieure à la valeur attendue.

**Calcul.**

- Vitesse de bout de pale à 232 tr/min : π × 0,323 × (232 ÷ 60) ≈ 3,92 m/s.
- Vitesse de bout de pale à 210 tr/min : π × 0,323 × (210 ÷ 60) ≈ 3,55 m/s.
- Écart de vitesse : (210 ÷ 232) ≈ 0,905, soit environ 9,5 % de moins.
- Puissance absorbée : elle varie comme N³. Le rapport vaut (210 ÷ 232)³ ≈ 0,742, soit environ 26 % de moins que la puissance attendue.

**Interprétation.** La cuve travaille donc avec une énergie moyenne et une vitesse de pale nettement plus faibles que prévu. Le crémage et la distribution élargie sont cohérents avec cette sous-énergie, ce qui renforce l'hypothèse du mécanisme d'énergie moyenne (section 45). La cause n'est pas la formule, ni la règle d'échelle, mais l'écart entre consigne et rotation réelle.

**Actions.** Vérifier le couple résistant et la puissance installée de l'entraînement ; contrôler la tension de courroie ou le réducteur ; mesurer la vitesse réelle à chaque lot ; ajuster la consigne après correction, puis refaire un lot de validation. Consigner l'écart dans une déviation (section 37), avec la mesure de vitesse réelle et l'évaluation d'impact sur les lots déjà produits.

**Question de discussion.** Pourquoi la puissance absorbée est-elle un meilleur indicateur de la sous-énergie que la seule consigne de vitesse ? *Réponse attendue : la puissance dépend de N³ et révèle une baisse de rotation même faible ; la consigne ne dit rien sur la rotation effective.*

## Annexe J — Questions de réflexion, avec éléments de réponse

**J1. Pourquoi une même règle d'échelle peut-elle réussir pour une émulsion et échouer pour une autre ?**
Éléments : le mécanisme dominant diffère. Une émulsion dont la taille de goutte dépend surtout du cisaillement près de l'agitateur répond à la vitesse de pale. Une émulsion sensible à l'énergie moyenne (dispersion d'une phase grasse très visqueuse, par exemple) répond à la puissance par volume. Le choix de règle doit donc être relié à la nature du produit, et vérifié sur un essai.

**J2. Un fournisseur propose un agitateur différent de celui du pilote. Que devient le calcul ?**
Éléments : les formules de la section 5 supposent une géométrie semblable et un agitateur de même type. Avec un autre agitateur, le nombre de puissance Np change, la relation entre vitesse et débit de pompage change, et la règle d'échelle n'est plus directement applicable. Il faut recalculer avec la fiche du nouvel agitateur et refaire un essai intermédiaire.

**J3. Faut-il toujours faire un essai intermédiaire ?**
Éléments : oui pour un produit nouveau, un changement important de volume ou un équipement inconnu. Pour un produit déjà transféré avec succès sur un équipement identique, un contrôle sur un lot pilote peut suffire, à condition que le dossier le justifie. Le choix doit être documenté.

**J4. Comment expliquer à un responsable de production qu'un lot conforme ne suffit pas pour libérer la série ?**
Éléments : un lot est une observation ponctuelle. La série exige une variabilité connue, qui se mesure sur plusieurs lots, et un procédé dont les paramètres réels sont enregistrés. Libérer la série sur un lot isolé revient à accepter un risque non quantifié.

**J5. Quelle est la différence entre une déviation et un changement contrôlé ?**
Éléments : une déviation est un écart ponctuel, constaté pendant un lot, à traiter et à documenter. Un changement contrôlé est une modification volontaire du procédé, de la formule ou de l'équipement, qui demande une évaluation avant sa mise en œuvre.

## Annexe K — Communiquer une décision de transfert

Une décision de transfert doit être compréhensible par des personnes qui ne sont pas spécialistes de l'émulsion. Le message suit cinq points.

1. **La décision.** Par exemple : « Nous recommandons une vitesse de 300 tr/min pour la cuve de 200 litres, sous réserve de trois lots de validation. »
2. **La raison.** « Le calcul à bout de pale constante donne une énergie par volume d'environ 46 % de celle du pilote, ce qui est insuffisant pour la distribution attendue. »
3. **La preuve.** « L'essai à 60 litres, à 300 tr/min, reste dans les critères, tandis qu'à 232 tr/min un crémage apparaît. »
4. **Le risque restant.** « Trois lots ne donnent pas encore la variabilité de la série. La revue à trois mois est prévue. »
5. **Ce qui est demandé.** « Validation du procédé maître et autorisation de fabrication des lots de validation. »

Éviter les formulations vagues comme « le procédé semble bon » ou « les résultats sont prometteurs ». Une décision se formule avec un chiffre, une condition et une échéance.

Pour un public technique, ajouter les tableaux de l'annexe C et les mesures de l'annexe G. Pour un public de direction, une page suffit, avec la décision, le risque et le coût de l'attente.
## Annexe L — Questions d'examen supplémentaires, avec corrigé

**Question L1 (5 points).** Un agitateur de 0,20 m tourne à 300 tr/min. Calculer la vitesse en bout de pale en m/s.

*Corrigé.* N = 300 ÷ 60 = 5 tr/s. v = π × 0,20 × 5 ≈ 3,14 m/s. Points : conversion en tr/s (2), formule (2), résultat (1).

**Question L2 (6 points).** Une cuve pilote de 20 litres est remplacée par une cuve de 500 litres, à géométrie semblable. Quel est le rapport des diamètres d'agitateur, et quel est le rapport des vitesses avec la règle de puissance par volume constante ?

*Corrigé.* Rapport de volume : 25. Rapport de diamètres : 25^(1/3) ≈ 2,92. Rapport de vitesses : N₂ ÷ N₁ = (D₁ ÷ D₂)^(2/3) = (1 ÷ 2,92)^(2/3) ≈ 0,49. La vitesse de la cuve de 500 litres est donc environ la moitié de celle du pilote. Points : volume (1), diamètre (2), vitesse (3).

**Question L3 (5 points).** Un traceur de conductivité indique que l'homogénéité atteint 95 % en 55 s à un point de la cuve, et en 80 s à un autre point. Quel temps de mélange faut-il retenir, et pourquoi ?

*Corrigé.* Il faut retenir le temps le plus long, soit 80 s, parce que la cuve n'est homogène qu'au moment où tous les points de mesure le sont. Retenir la moyenne ou le point le plus rapide donnerait une image trop optimiste du mélange. Points : valeur retenue (2), justification (3).

**Question L4 (6 points).** Un lot présente une viscosité 15 % plus basse que la référence, à la même température. La taille de goutte est conforme. Quelles hypothèses testez-vous ?

*Corrigé.* Vérifier d'abord la mesure : vitesse de cisaillement, température et temps de repos avant lecture. Vérifier ensuite la matière : teneur en épaississant, hydratation. Puis le procédé : température de la phase épaississante, vitesse et durée de traitement. Tester une variable à la fois (section 27). Points : mesure (2), matière (2), procédé (2).

**Question L5 (6 points).** Rédiger en trois phrases la conclusion d'un essai dont les résultats sont : aucune séparation, D50 conforme, une seule semaine d'observation.

*Corrigé.* Exemple acceptable : « Sur ce lot, aucune séparation n'a été observée après une semaine à 40 °C, et le D50 est dans le critère. Le résultat ne permet pas de conclure sur la stabilité à long terme, qui demande une observation plus longue et des lots supplémentaires. » Points : constat (2), limite (2), suite (2).

## Annexe M — Lexique bilingue anglais-français

Ce lexique aide à lire la littérature et les fiches techniques en anglais. Les équivalents sont donnés à titre indicatif ; le sens exact dépend du contexte.

| Anglais | Français | Remarque |
|---|---|---|
| scale-up | changement d'échelle | Passage à un volume plus grand |
| tip speed | vitesse en bout de pale | Vitesse linéaire de l'extrémité de l'agitateur |
| power number | nombre de puissance (Np) | Sans dimension, dépend de l'agitateur |
| power input | puissance absorbée | En W |
| specific power | puissance spécifique | En W/kg |
| mixing time | temps de mélange | Défini par un critère d'homogénéité |
| tracer | traceur | Substance suivie pour mesurer le mélange |
| baffle | chicane | Élément fixe qui limite le vortex |
| impeller | agitateur, mobile | Organe tournant de la cuve |
| dead zone | zone morte | Région peu renouvelée par l'agitation |
| batch record | fiche de lot, procédé maître | Selon l'usage de l'entreprise |
| deviation | déviation | Écart constaté par rapport au procédé |
| acceptance criteria | critères d'acceptation | Seuils de décision |
| hold time | temps de maintien | Durée passée à une température donnée |
| release | libération | Autorisation de mise sur le marché ou en stock |

## Annexe N — Exercices complémentaires de calcul, avec corrigé

**Exercice N1.** Une cuve de 40 litres tourne à 350 tr/min avec un agitateur de 0,18 m. Une cuve de 320 litres est prévue. Calculer le diamètre cible à géométrie semblable et la vitesse à bout de pale constante.

*Corrigé.* Rapport de volume : 8. Rapport de diamètres : 8^(1/3) = 2. Diamètre cible : 0,36 m. Vitesse : 350 × (0,18 ÷ 0,36) = 175 tr/min.

**Exercice N2.** Avec les données de N1, calculer le rapport P/V à bout de pale constante.

*Corrigé.* D₁ ÷ D₂ = 0,18 ÷ 0,36 = 0,5. La puissance par volume est divisée par deux.

**Exercice N3.** Une puissance mesurée de 12 W dans une cuve de 40 litres. Calculer la puissance spécifique, en W/kg, avec ρ = 1 000 kg/m³.

*Corrigé.* V = 0,040 m³ ; masse = 40 kg ; ε = 12 ÷ 40 = 0,3 W/kg.

**Exercice N4.** Un lot de validation donne des D50 de 2,1, 2,2 et 2,0 µm. Le critère est de 1,7 à 2,3 µm. Calculer la moyenne et conclure.

*Corrigé.* Moyenne : 2,1 µm. Les trois valeurs sont dans le critère. La conclusion doit tenir compte du nombre limité de lots (section 35).

**Exercice N5.** Une déviation de vitesse de 5 % sur un lot de 200 litres est constatée. Quel est l'écart de puissance attendu si la puissance varie comme N³ ?

*Corrigé.* Vitesse réduite de 5 % : rapport 0,95. Puissance : 0,95³ ≈ 0,857, soit environ 14 % de moins. Une baisse de vitesse faible produit une baisse de puissance plus forte, ce qui justifie de surveiller la puissance en plus de la vitesse.
## Annexe O — Outils de terrain pour un transfert

Cette annexe rassemble les outils utilisés sur le terrain : fiche de lot de validation, plan de formation des opérateurs, calendrier type et questions à poser à l'équipe de production. Les exemples sont pédagogiques.

### O.1 — Fiche de lot de validation

| Champ | Contenu | Exemple |
|---|---|---|
| Numéro de lot | Identifiant unique | VAL-200-01 |
| Date et heure de début | Au format jour, mois, année, heure | 12/03, 08 h 30 |
| Opérateur et contrôleur | Deux personnes distinctes pour les contrôles | Nom A (production), Nom B (qualité) |
| Matières premières | Numéros de lot et certificats | Tensioactif, lot T-2041 ; épaississant, lot E-0917 |
| Vitesse consigne et réelle | Consigne et valeur mesurée au tachymètre | 232 tr/min ; 210 tr/min mesurés |
| Puissance absorbée | Valeur relevée pendant la phase principale | À compléter sur l'équipement |
| Températures | Au centre et près de la paroi, avec l'heure | 24 °C au centre à 10 h 05 |
| Durée du traitement | De la fin de l'ajout à l'arrêt | 35 min |
| Prélèvements | Deux positions, deux hauteurs, heure | P1 haut, P2 bas |
| Résultats | D50, D90, viscosité, aspect | À compléter après analyse |
| Écarts | Numéros de déviation, ou « aucun » | Aucun |
| Décision | Libérer, retenir, retester, rejeter | En attente d'analyse |

Cette fiche ne se remplit pas après coup. Chaque ligne est renseignée au moment où l'information est disponible. Une valeur absente est écrite « non mesurée », jamais laissée vide.

### O.2 — Plan de formation des opérateurs

Un transfert échoue souvent parce que les personnes qui conduisent la cuve n'ont pas la même compréhension du procédé que celles qui l'ont conçu. Le plan de formation vise à éviter cet écart.

- **Module 1 (1 h) : principes.** Objectifs du procédé, paramètres critiques, différence entre consigne et valeur réelle.
- **Module 2 (2 h) : équipement.** Tachymètre, lecture de la puissance, positionnement des sondes, nettoyage et consignation.
- **Module 3 (1 h) : prélèvements.** Positions, homogénéisation, étiquetage, traçabilité.
- **Module 4 (1 h) : écarts.** Reconnaître un écart, le déclarer, ne pas le corriger seul sans consigne écrite.

Chaque module se termine par une évaluation pratique : un opérateur réalise une étape sous observation, et son résultat est consigné. Une formation sans évaluation pratique n'est pas une preuve de compétence.

### O.3 — Calendrier type d'un transfert

| Semaine | Activité | Responsable |
|---|---|---|
| 1 | Caractérisation du procédé de référence, dossier initial | R&D |
| 2 | Calcul d'échelle, choix de la règle, plan d'essai intermédiaire | R&D, production |
| 3 | Essai intermédiaire (60 L), mesures, premier compte rendu | R&D, qualité |
| 4 | Revue de l'essai, décision sur la règle et la vitesse | Direction technique |
| 5 à 6 | Formation des opérateurs, préparation de l'équipement cible | Production |
| 7 à 8 | Lots de validation (trois lots au minimum) | Production, qualité |
| 9 | Analyse des lots, décision de libération | Qualité |
| 12 à 14 | Premier suivi de série, revue prévue à trois mois | Qualité, R&D |

Ce calendrier est indicatif. Il doit être adapté à la complexité du produit et aux contraintes de l'équipement. La durée réelle dépend souvent de l'attente des résultats d'analyse, notamment de la stabilité accélérée, qui ne se conclut pas en quelques jours.

### O.4 — Questions à poser à l'équipe de production

Avant de lancer un transfert, poser les questions suivantes. Les réponses doivent figurer dans le dossier.

1. Quelle est la puissance installée de l'entraînement, et à quelle vitesse maximale l'agitateur peut-il tourner à pleine charge ?
2. Le système de chauffage peut-il atteindre la température de consigne dans le délai prévu, avec le volume maximal ?
3. Quels sont les points de prélèvement accessibles, et leur hauteur ?
4. Comment le débit d'ajout est-il mesuré et enregistré ?
5. Quel est le temps de nettoyage entre deux lots, et quelles sont les exigences de propreté ?
6. Quels relevés sont automatiquement enregistrés, et lesquels doivent être notés à la main ?
7. Qui a l'autorité d'arrêter un lot en cas d'anomalie, et à quelle heure au plus tard ?
8. Quelles matières premières sont en stock, et avec quels numéros de lot ?
9. Quel est le planning de maintenance de l'équipement pendant les lots de validation ?
10. Quels sont les documents exigés par la qualité pour l'archivage ?

Ces questions évitent les hypothèses implicites. Une réponse « on verra sur place » doit être transformée en une action datée et attribuée.
## Annexe P — Exercice de synthèse : transfert d'une crème de 5 litres à 500 litres

Cet exercice reprend l'ensemble de la partie. Il doit être résolu sans regarder les corrigés des annexes précédentes. Les données sont fictives et pédagogiques.

**Énoncé.** Une crème de référence est fabriquée à 5 litres avec un agitateur de 0,10 m tournant à 600 tr/min. Le produit est prévu à 500 litres. Le dossier doit proposer une vitesse de départ, justifier la règle, décrire le contrôle de vitesse réelle et fixer le plan de validation.

**Question 1.** Calculer le diamètre de l'agitateur à géométrie semblable pour 500 litres.

*Corrigé.* Rapport de volume : 100. Rapport de diamètres : 100^(1/3) ≈ 4,64. Diamètre cible : 0,10 × 4,64 ≈ 0,464 m.

**Question 2.** Calculer la vitesse à bout de pale constante et la vitesse à puissance par volume constante.

*Corrigé.* Bout de pale constante : N₂ = 600 × (0,10 ÷ 0,464) ≈ 129 tr/min. P/V constant : N₂ = 600 × (0,10 ÷ 0,464)^(2/3) ≈ 216 tr/min. Vérification : la vitesse de pale est de 3,14 m/s au pilote comme à la règle de bout de pale constante (π × 0,464 × 2,15 ≈ 3,14).

**Question 3.** Quel est le rapport de puissance par volume si l'on retient la règle à bout de pale constante ?

*Corrigé.* D₁ ÷ D₂ ≈ 0,215. La puissance par volume est environ 22 % de celle du pilote. Cette valeur est très faible pour une dispersion. Elle rend la règle à bout de pale constante peu sûre pour un produit dont la taille de goutte dépend de l'énergie moyenne.

**Question 4.** Quelle règle recommandez-vous pour le premier essai intermédiaire, et pourquoi ?

*Corrigé.* La règle de puissance par volume constante (216 tr/min) est la plus prudente pour une émulsion dont le mécanisme dominant n'est pas connu. Elle maintient l'énergie moyenne par volume. Elle doit être comparée à la règle de bout de pale sur un essai intermédiaire, avec les mêmes critères, pour trancher de manière documentée.

**Question 5.** Le lot de validation n°1 est fabriqué à 216 tr/min consigne. Le tachymètre mesure 198 tr/min. Calculer l'écart de vitesse et l'écart de puissance attendu.

*Corrigé.* Rapport : 198 ÷ 216 ≈ 0,917, soit environ 8 % de moins. Puissance : 0,917³ ≈ 0,771, soit environ 23 % de moins que prévu. L'écart doit être enregistré comme déviation (section 37), et le lot évalué avant toute décision.

**Question 6.** Proposer un plan de validation minimal, avec les critères et la décision.

*Corrigé.* Trois lots consécutifs à 216 tr/min vérifiée, avec tachymètre et relevé de puissance pour chaque lot. Critères fixés avant l'essai : D50 et D90 conformes à la référence dans l'intervalle défini, viscosité dans la plage prévue, aucune séparation après une semaine à 40 °C avec témoin. Décision : libération de la série si les trois lots sont conformes et si la vitesse réelle est dans la tolérance ; sinon, retenue et examen.

**Points d'évaluation indicatifs.** Question 1 (2 points), question 2 (4 points), question 3 (3 points), question 4 (4 points), question 5 (4 points), question 6 (3 points). Total : 20 points.
