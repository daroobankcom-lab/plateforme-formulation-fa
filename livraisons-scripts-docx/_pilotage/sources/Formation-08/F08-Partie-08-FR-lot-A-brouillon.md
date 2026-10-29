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
