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
