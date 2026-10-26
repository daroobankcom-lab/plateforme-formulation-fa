# Formation 06 · Partie 01 — Fondamentaux de rhéologie : lire l'écoulement plutôt qu'une valeur isolée

## Ouverture

### Ce que cette formation prend en charge

Une formation sur les épaississants parle de quelque chose d'invisible. On ne voit pas une viscosité. On voit un produit qui coule vite ou lentement, qui s'étale ou qui reste en tas, qui reprend sa forme après un doigt passé ou qui garde la trace.

Ce que l'on observe, c'est un comportement d'écoulement. Ce que l'on mesure, c'est une réponse instrumentale. Entre les deux, il y a un vocabulaire, des conventions et des pièges.

Cette partie installe ce vocabulaire. Les trois suivantes l'appliquent : d'abord aux polymères (xanthane, sclérotique, HEC), puis au procédé d'hydratation et de dispersion, enfin à un comparatif complet de quatre gels avec électrolytes, suspension et stabilité.

### Pourquoi commencer par là

Parce que la majorité des erreurs de formulation sur les gélifiants ne sont pas des erreurs de dosage. Ce sont des erreurs de lecture.

Un formulateur qui lit « 4 000 mPa·s » sur une fiche technique et transpose cette valeur dans sa formule croit comparer deux produits. Il ne compare rien : il compare deux mesures faites avec des mobiles, des vitesses et des températures différents, et parfois sur des produits qui n'ont pas la même histoire mécanique.

### La question directrice

Une seule question traverse cette partie, et elle se répète à chaque section : que puis-je dire, et que ne puis-je pas dire, à partir de ce nombre ?

Une formation qui répond à cette question rend service. Une formation qui donne des valeurs sans conditions fabrique des confusions durables.

### Ce que vous saurez faire à la fin

Distinguer viscosité apparente, pseudoplasticité, contrainte seuil et thixotropie.

Lire une courbe d'écoulement et repérer ce qu'elle montre et ce qu'elle cache.

Comprendre ce qu'un viscosimètre rotatif mesure réellement, et ce qu'une méthode de chute de bille ne peut pas mesurer.

Écrire un résultat rhéologique dans un rapport, avec ses conditions, sa dispersion et ses limites.

### Ce que cette partie ne fera pas

Elle ne formera pas des rhéologues. Un rhéomètre oscillatoire, correctement employé, demande des années de pratique et une compréhension fine de la mécanique des milieux continus.

Elle ne donnera pas de valeurs de référence pour des produits réels. Les valeurs employées ici sont des données de calcul, explicitement signalées comme simulées, ou des ordres de grandeur pédagogiques.

Elle ne remplacera pas les notices des instruments. Chaque appareil a ses géométries, ses constantes et ses corrections.

### Comment lire ce document

Chaque section est courte et se termine par une idée utilisable. Les tableaux sont faits pour être consultés, pas lus en continu.

Les encadrés de type « ce que cela ne prouve pas » sont les plus importants : ils signalent les endroits où une phrase mal écrite transforme une mesure en allégation.

## 1. Trois grandeurs et une relation

### La contrainte de cisaillement

La contrainte de cisaillement, notée τ (tau), décrit une force tangentielle appliquée par unité de surface.

Son unité est le pascal. Une contrainte de 10 Pa correspond à une force de 10 newtons répartie sur un mètre carré, soit une force modeste : un dixième de kilogramme-force sur un carré de 31 centimètres de côté.

Cette image aide à se représenter ce qui se passe quand on étale une crème : la main applique une contrainte tangentielle, et le produit répond en s'écoulant.

### Le taux de cisaillement

Le taux de cisaillement, noté γ̇ (gamma point), décrit la variation de vitesse entre des couches de fluide.

Son unité est le s⁻¹, parfois écrit « par seconde » ou « 1/s ».

Un taux de 100 s⁻¹ signifie qu'entre deux couches séparées d'un millimètre, la vitesse diffère de 0,1 mètre par seconde. Cette valeur est atteinte dans un étalement rapide, un pompage, un remplissage.

### La viscosité

La viscosité relie les deux. Pour un liquide newtonien idéal, la relation est proportionnelle : τ = η × γ̇, où η (êta) est la viscosité.

L'unité est le pascal-seconde (Pa·s). Le millipascal-seconde (mPa·s) vaut un millième de pascal-seconde, et correspond numériquement au centipoise (cP) : 1 mPa·s = 1 cP.

L'eau à 20 °C a une viscosité d'environ 1 mPa·s. L'huile d'olive, environ 80 mPa·s à la même température. Une crème épaisse peut dépasser 20 000 mPa·s dans certaines conditions de mesure.

### Ce que la relation suppose

La proportionnalité suppose quatre choses : un fluide newtonien, une température constante, un écoulement laminaire, et l'absence de glissement aux parois.

Aucune de ces quatre conditions n'est réunie dans un gel cosmétique en conditions réelles. C'est pourquoi la relation sert de point de départ et non de description complète.

### Tableau des grandeurs

| Grandeur | Symbole | Unité | Ce qu'elle décrit |
|---|---|---|---|
| Contrainte de cisaillement | τ | Pa | force tangentielle par surface |
| Taux de cisaillement | γ̇ | s⁻¹ | gradient de vitesse entre couches |
| Viscosité | η | Pa·s | rapport contrainte / taux |
| Viscosité apparente | η app | Pa·s | rapport mesuré à un point donné |
| Module élastique | G′ | Pa | réponse solide en oscillation |
| Module visqueux | G″ | Pa | réponse liquide en oscillation |

### Une image utile

Imaginez un jeu de cartes posé sur une table. Si vous poussez la carte du dessus, chaque carte glisse un peu plus que celle du dessous : c'est un gradient de vitesse, donc un cisaillement. La force que vous appliquez, divisée par la surface de la carte, est la contrainte.

Cette image explique aussi pourquoi la géométrie compte : un jeu de cartes épais et un jeu fin, poussés avec la même force, ne donnent pas le même gradient.

## 2. Newtonien et non newtonien

### Le liquide newtonien

Un liquide newtonien a une viscosité qui ne dépend pas du taux de cisaillement, à température donnée.

L'eau, l'éthanol, la glycérine, la plupart des huiles végétales raffinées se comportent approximativement de cette façon sur des plages usuelles.

Cette simplicité a une conséquence pratique : une seule mesure suffit à caractériser le produit, à condition de préciser la température.

### Le fluide non newtonien

Un fluide non newtonien a une viscosité apparente qui dépend du taux de cisaillement, de la durée d'application, ou des deux.

Les gels cosmétiques, les émulsions concentrées, les pâtes, les suspensions sont dans ce cas.

Cette dépendance n'est pas un défaut. C'est souvent une propriété recherchée : un gel doit être épais au repos pour ne pas couler du flacon, et fluide sous contrainte pour s'étaler.

### Trois familles utiles

Les fluides rhéofluidifiants voient leur viscosité apparente diminuer quand le taux de cisaillement augmente. C'est le cas le plus fréquent en cosmétique.

Les fluides rhéoépaississants voient leur viscosité augmenter avec le taux. C'est plus rare, et souvent indésirable.

Les fluides à contrainte seuil ne s'écoulent de manière mesurable qu'au-delà d'une contrainte minimale.

Ces trois familles ne sont pas exclusives : un même produit peut être rhéofluidifiant, avoir un seuil, et présenter une réponse temporelle.

### Ce que le mot « visqueux » ne dit pas

Dans le langage courant, « visqueux » signifie épais, collant, désagréable. En rhéologie, la viscosité est une grandeur définie par un rapport.

Un produit peut être très visqueux à faible cisaillement et peu visqueux à fort cisaillement. Dire d'un produit qu'il est « visqueux » sans préciser à quel cisaillement revient à décrire une voiture par sa vitesse sans dire sur quelle route.

### Tableau des comportements

| Comportement | Viscosité apparente | Exemple courant |
|---|---|---|
| Newtonien | constante | eau, huile raffinée |
| Rhéofluidifiant | diminue avec γ̇ | gel de xanthane |
| Rhéoépaississant | augmente avec γ̇ | certaines suspensions denses |
| À seuil | nulle avant τ₀ | gel structuré, dentifrice |
| Thixotrope | dépend du temps | gel cosmétique, peinture |

### Un point de vigilance

Un produit peut sembler newtonien si la plage de cisaillement explorée est étroite. La conclusion « ce produit est newtonien » n'est valable que sur la plage testée, et cette plage doit être écrite.

## 3. La viscosité apparente est une définition opératoire

### La définition

La viscosité apparente, à un point donné, se calcule comme le rapport de la contrainte au taux de cisaillement : η app = τ / γ̇.

Cette définition est simple, et c'est précisément ce qui la rend dangereuse : elle donne l'impression d'une grandeur unique alors qu'elle dépend du point où on la calcule.

### Ce qu'il faut toujours préciser

La température. Une variation de 10 °C peut modifier la viscosité d'un gel de plusieurs dizaines de pour cent.

La géométrie : mobile, diamètre, entrefer, type de géométrie.

La vitesse ou le taux de cisaillement appliqué.

La durée de la mesure et l'ordre des points.

La préparation de l'échantillon et son temps de repos.

Le délai après fabrication.

### Pourquoi cette liste n'est pas bureaucratique

Deux laboratoires peuvent mesurer le même gel et obtenir des valeurs différentes d'un facteur trois, sans qu'aucun des deux n'ait tort.

Celui qui lit les deux valeurs sans les conditions conclut à une différence de produit. Il n'y a peut-être qu'une différence de protocole.

### Le cas de la valeur unique

Beaucoup de fiches techniques donnent une valeur unique, souvent en mPa·s, avec la mention d'un mobile et d'une vitesse.

Cette valeur est utile pour un contrôle de conformité entre lots, si le protocole est identique.

Elle est insuffisante pour prédire le comportement à l'étalement, au pompage, au versement ou à la suspension.

### Tableau : ce que dit une valeur isolée

| Question posée | La valeur unique répond-elle ? |
|---|---|
| Ce lot est-il conforme au précédent ? | oui, si le protocole est identique |
| Ce produit s'étale-t-il bien ? | non |
| Ce produit se pompe-t-il ? | non |
| Ce produit suspend-il des particules ? | non |
| Ce produit tient-il dans le flacon ? | partiellement |

### Une règle de rédaction

Toute valeur de viscosité écrite dans un document doit être accompagnée de trois éléments au minimum : l'instrument, la géométrie et la température.

Sans ces trois éléments, la valeur n'est pas communicable. Elle reste une observation privée.

## 4. Pseudoplasticité : une dépendance au taux

### La définition

Un fluide est pseudoplastique, ou rhéofluidifiant, lorsque sa viscosité apparente diminue à mesure que le taux de cisaillement augmente.

Cette diminution est réversible et n'implique pas nécessairement le temps : elle se décrit par une courbe, à un instant donné, en comparant des états d'écoulement définis.

### Pourquoi cela se produit

Dans une solution de polymère, les chaînes s'orientent dans le sens de l'écoulement quand le cisaillement augmente.

Cette orientation réduit la résistance à l'écoulement. Quand le cisaillement cesse, l'agitation thermique rétablit une conformation plus désordonnée, et la viscosité remonte.

Dans une suspension, les particules s'organisent en couches et glissent plus facilement.

### Conséquence pour le produit

Un gel pseudoplastique est épais au repos, ce qui est utile pour la tenue en flacon, et fluide sous contrainte, ce qui est utile pour l'étalement.

C'est exactement le profil recherché dans beaucoup de produits cosmétiques : une impression de richesse au prélèvement, et une application facile.

### Ce que la pseudoplasticité ne prouve pas

Elle ne prouve pas que le produit est thixotrope.

Elle ne prouve pas qu'il a un seuil d'écoulement.

Elle ne prouve pas qu'il sera stable dans le temps.

### Un piège de langage

On lit souvent qu'un produit « devient liquide quand on le secoue ». C'est une description de perception, pas une caractérisation.

Un produit qui redevient épais immédiatement après agitation n'a pas la même réponse qu'un produit qui met plusieurs minutes à récupérer. Les deux peuvent sembler identiques à l'œil.

### Tableau : lecture d'une courbe rhéofluidifiante

| Taux de cisaillement | Viscosité apparente | Interprétation |
|---|---|---|
| très faible | élevée | structure au repos |
| faible | élevée, en baisse | orientation commence |
| moyen | en forte baisse | zone de transition |
| élevé | basse, stabilisée | structure orientée |

### Où cela se voit dans le geste

Au prélèvement, le doigt rencontre une résistance. À l'étalement, la résistance diminue et le produit s'étend.

Un produit newtonien de même viscosité au prélèvement s'étalerait avec la même résistance quelle que soit la vitesse du geste : la sensation serait différente, et souvent jugée « collante » ou « lourde ».

## 5. Thixotropie : une dimension temporelle

### La définition

La thixotropie décrit une évolution temporelle : après un repos, la viscosité apparente diminue progressivement sous un cisaillement donné, puis récupère avec le temps lorsque le cisaillement cesse ou diminue.

La récupération peut être complète, partielle, rapide ou lente. Elle dépend du protocole.

### Ce qui distingue thixotropie et pseudoplasticité

La pseudoplasticité se lit sur une courbe à un instant donné : viscosité en fonction du taux.

La thixotropie se lit sur une évolution : viscosité en fonction du temps, à taux constant, ou récupération après arrêt.

Un produit peut être pseudoplastique sans être thixotrope. Un produit peut aussi être thixotrope de façon marquée avec une pseudoplasticité modérée.

### La boucle d'hystérésis

La méthode la plus employée consiste à augmenter le taux de cisaillement par paliers, puis à le diminuer par paliers, et à comparer les deux courbes.

L'écart entre la montée et la descente forme une boucle. Cette boucle est compatible avec une réponse thixotrope.

### Ce que la boucle ne prouve pas

L'aire de la boucle dépend du balayage : nombre de paliers, durée de chaque palier, plage explorée.

Elle dépend de la géométrie, du préconditionnement, de la température.

Elle dépend de la vitesse de montée et de descente.

Deux laboratoires peuvent obtenir des aires différentes pour le même produit, avec deux programmes différents. Comparer les aires sans comparer les programmes est une erreur de méthode.

### Comment décrire proprement

Il faut écrire : le programme de cisaillement, la durée de chaque palier, la plage, la température, le temps de repos préalable, et la géométrie.

Il faut présenter les deux courbes, pas seulement l'aire.

Il faut indiquer si la récupération a été mesurée, et comment.

### Tableau : trois protocoles courants

| Protocole | Principe | Ce qu'il montre |
|---|---|---|
| Boucle d'hystérésis | montée puis descente | écart entre les deux courbes |
| Trois intervalles | cisaillement fort, repos, cisaillement faible | vitesse de récupération |
| Palier constant | cisaillement maintenu | décroissance dans le temps |

### Une précaution

Un produit très thixotrope mal préconditionné donne des résultats non répétables. Le repos préalable doit être défini et respecté : dix minutes, une heure, une nuit, selon le produit.

Sans cette définition, chaque mesure part d'un état différent, et la dispersion observée n'est pas une propriété du produit mais du protocole.

## 6. Contrainte seuil : un mot difficile

### La notion

Certains matériaux semblent nécessiter une contrainte minimale avant de s'écouler de manière mesurable.

En dessous de cette contrainte, le matériau se déforme de façon élastique, puis revient. Au-delà, il s'écoule.

### Le modèle de Herschel-Bulkley

La relation s'écrit : τ = τ₀ + K × γ̇ⁿ, où τ₀ est la contrainte seuil, K l'indice de consistance et n l'indice d'écoulement.

Ce modèle décrit certaines courbes sur une plage définie. Il comporte trois paramètres, ce qui le rend souple, et donc facile à ajuster même quand le mécanisme n'est pas celui-là.

### Ce qu'un ajustement prouve

Un ajustement prouve qu'une équation décrit des points sur une plage, avec une précision donnée.

Il ne prouve pas que le matériau possède un seuil vrai, indépendant de la méthode.

### Pourquoi la question est difficile

Aux très faibles contraintes, la mesure est délicate : le signal est faible, le glissement aux parois peut dominer, et le temps d'observation nécessaire devient long.

Un matériau peut sembler avoir un seuil simplement parce que l'instrument ne détecte pas les très faibles écoulements pendant la durée de l'essai.

### Ce que cela change pour le formulateur

La question utile n'est pas « ce gel a-t-il un seuil vrai ? » mais « à quelle contrainte ce gel commence-t-il à couler dans mon usage ? ».

Cette seconde question est mesurable, comparable et suffisante pour décider.

### Tableau : contrainte seuil et usage

| Usage | Ce qui importe | Ce qu'on mesure |
|---|---|---|
| Tenue en flacon | pas d'écoulement au repos | contrainte seuil apparente |
| Étirement d'un sérum | écoulement dès le geste | contrainte de début d'écoulement |
| Suspension de particules | pas de sédimentation | seuil et viscosité à faible γ̇ |
| Pompage | écoulement à contrainte modérée | viscosité à γ̇ de pompage |

### Une formulation prudente

« Ce gel présente une contrainte de début d'écoulement d'environ X Pa, mesurée par telle méthode, à telle température ; au-delà de cette valeur, il s'écoule selon un modèle de Herschel-Bulkley sur la plage Y à Z s⁻¹. »

Cette phrase est longue et ennuyeuse. Elle est aussi défendable, et c'est ce qui compte dans un dossier technique.

## 7. La loi de puissance : décrire sans baptiser

### La forme

Pour un fluide qui suit approximativement une loi de puissance sur une plage donnée, on écrit : τ = K × γ̇ⁿ.

K est l'indice de consistance ; ses unités dépendent de n, ce qui déroute souvent. n est l'indice d'écoulement, sans unité.

### Trois cas

Quand n est inférieur à 1, la courbe est rhéofluidifiante : la viscosité apparente diminue avec le taux.

Quand n vaut 1, le modèle devient linéaire et K devient la viscosité newtonienne.

Quand n est supérieur à 1, le modèle décrit un épaississement sous cisaillement sur la plage considérée.

### Un jeu de nombres pour comprendre

Prenons un exemple entièrement simulé, destiné au calcul et non à la mesure : K = 10 Pa·sⁿ et n = 0,5.

À un taux de cisaillement de 1 s⁻¹, la viscosité apparente prévue vaut 10 Pa·s et la contrainte 10 Pa.

À 10 s⁻¹, la viscosité vaut environ 3,16 Pa·s et la contrainte environ 31,6 Pa.

À 100 s⁻¹, la viscosité vaut 1 Pa·s et la contrainte 100 Pa.

### Comment se fait le calcul

La viscosité apparente se calcule à partir de la loi de puissance par η app = K × γ̇^(n−1).

Avec n = 0,5, l'exposant vaut −0,5. Multiplier le taux par 10 divise donc la viscosité apparente par racine de 10, soit environ 3,16.

La contrainte se calcule directement : τ = K × γ̇ⁿ. Multiplier le taux par 10 multiplie la contrainte par racine de 10.

### Ce que ce calcul enseigne

Un produit qui divise sa viscosité apparente par trois quand le cisaillement est multiplié par dix n'est pas « trois fois moins visqueux » de manière absolue : il l'est à ce cisaillement précis.

La valeur que l'on cite doit donc être rattachée à un point de la courbe, pas à une moyenne.

### Tableau de calcul — données simulées, exercice

| Taux de cisaillement (s⁻¹) | Viscosité apparente (Pa·s) | Contrainte (Pa) |
|---|---|---|
| 1 | 10,00 | 10,00 |
| 10 | 3,16 | 31,62 |
| 100 | 1,00 | 100,00 |

### La vérification par le produit

À chaque ligne, τ = η app × γ̇. Pour la deuxième ligne : 3,16 × 10 = 31,6, ce qui correspond bien à 31,62 aux arrondis près.

Cette vérification est le premier réflexe à acquérir : toute viscosité apparente multipliée par son taux de cisaillement doit redonner la contrainte.

### Ce qu'un ajustement ne dit pas

Un bon ajustement sur trois points n'est pas une validation du mécanisme moléculaire.

Une même série de points peut être décrite par plusieurs modèles différents, avec des qualités d'ajustement comparables, selon la plage retenue.

Un rapport sérieux donne les points mesurés, les unités, la méthode d'ajustement, la plage de validité et les résidus. Il ne donne pas seulement K et n.

### Le vocabulaire du rapport

« Les données sont décrites par une loi de puissance sur la plage 1 à 100 s⁻¹, avec K = … et n = …, l'écart maximal entre le modèle et les points étant de … %. En dessous de 1 s⁻¹, le modèle n'est pas validé. »

Cette formulation est modeste et complète. Elle protège celui qui l'écrit autant que celui qui la lit.

## 8. Les autres modèles, et leur usage

### Bingham

Le modèle de Bingham décrit un matériau qui ne s'écoule qu'au-delà d'une contrainte seuil, puis s'écoule linéairement : τ = τ₀ + η p × γ̇.

Il convient à certaines suspensions et pâtes. Il est souvent employé comme approximation de commodité, plus que comme description exacte.

### Herschel-Bulkley

Il ajoute un exposant : τ = τ₀ + K × γ̇ⁿ.

Trois paramètres, une grande souplesse. Attention : un modèle à trois paramètres ajuste presque toujours mieux qu'un modèle à deux, sans que cela signifie que le matériau a réellement un seuil.

### Cross

Le modèle de Cross décrit une viscosité qui tend vers un plateau à faible cisaillement et vers un autre plateau à fort cisaillement : η = η∞ + (η₀ − η∞) / (1 + (γ̇/γ̇c)^m).

Il est utile pour décrire des courbes complètes avec deux plateaux, fréquentes dans les solutions de polymères.

### Carreau-Yasuda

Variante à un paramètre supplémentaire, très employée en rhéologie des polymères fondus et des solutions concentrées.

Elle décrit bien la transition entre les deux plateaux, avec une courbure ajustable.

### Le choix du modèle

Le modèle se choisit en fonction de la plage et de l'objectif, pas en fonction du prestige.

Pour un contrôle de lot, une valeur unique à taux fixé suffit souvent.

Pour décrire un comportement d'étalement, une loi de puissance sur la plage concernée est souvent suffisante.

Pour un dossier technique complet, une description à deux plateaux est plus informative.

### Tableau : quatre modèles

| Modèle | Paramètres | Usage typique | Limite |
|---|---|---|---|
| Newton | 1 | liquides simples | ignore la dépendance au taux |
| Loi de puissance | 2 | solutions de polymères | pas de plateau bas |
| Bingham | 2 | pâtes, suspensions | suppose une linéarité |
| Herschel-Bulkley | 3 | gels à seuil | souplesse excessive |
| Cross | 4 | courbes complètes | besoin de nombreux points |

### Une règle de prudence

Plus un modèle a de paramètres, plus il faut de points indépendants pour l'ajuster de façon fiable.

Ajuster quatre paramètres sur cinq points n'est pas une analyse : c'est une interpolation.

## 9. Unités, conversions et ordres de grandeur

### Les unités de viscosité

Le pascal-seconde (Pa·s) est l'unité cohérente avec les unités SI.

Le millipascal-seconde (mPa·s) vaut 10⁻³ Pa·s.

Le centipoise (cP) vaut exactement 1 mPa·s. C'est l'unité historique, encore très employée dans les fiches techniques.

Le poise (P) vaut 0,1 Pa·s. Le centistokes (cSt) est une unité cinématique, qui n'est pas une unité de viscosité dynamique : elle vaut la viscosité dynamique divisée par la masse volumique.

### La conversion la plus utile

1 Pa·s = 1 000 mPa·s = 1 000 cP = 10 P.

Un gel à 25 000 mPa·s vaut donc 25 Pa·s, soit 250 P.

### Confusion fréquente

Une fiche qui indique « 3 500 cps » et une autre « 3 500 mPa·s » décrivent la même valeur. Une fiche qui indique « 3 500 cSt » décrit autre chose : pour la convertir, il faut la masse volumique.

Pour un produit de masse volumique 1,05 g/cm³, 3 500 cSt correspondent à environ 3 675 mPa·s.

### Les ordres de grandeur

Eau à 20 °C : environ 1 mPa·s.

Éthanol à 20 °C : environ 1,2 mPa·s.

Huile d'olive à 20 °C : environ 80 mPa·s.

Glycérine à 20 °C : environ 1 400 mPa·s.

Miel à 20 °C : plusieurs milliers de mPa·s, très variable.

Gel cosmétique épais : de 10 000 à plus de 100 000 mPa·s selon la mesure.

### Ce que ces nombres ne sont pas

Ce ne sont pas des spécifications. Ce sont des repères destinés à donner un ordre de grandeur et à éviter les erreurs d'un facteur mille.

Un dossier qui confond mPa·s et Pa·s produit des valeurs fausses d'un facteur 1 000, et parfois une incompréhension durable entre fournisseur et client.

### Tableau de conversions

| Valeur | Pa·s | mPa·s | cP | P |
|---|---|---|---|---|
| eau | 0,001 | 1 | 1 | 0,01 |
| huile d'olive | 0,08 | 80 | 80 | 0,8 |
| gel fluide | 5 | 5 000 | 5 000 | 50 |
| gel épais | 40 | 40 000 | 40 000 | 400 |

### Une vérification de bon sens

Si un fournisseur annonce 2 000 000 mPa·s pour une lotion fluide, il y a une erreur : soit l'unité, soit le produit.

Le bon sens dimensionnel est le meilleur garde-fou contre les erreurs de conversion.

## 10. La température, variable la plus souvent oubliée

### L'ampleur de l'effet

La viscosité d'un liquide diminue quand la température augmente. L'effet est considérable : pour beaucoup de produits, une hausse de 10 °C divise la viscosité par un facteur de l'ordre de 1,5 à 3.

Ce facteur dépend du produit. Un gel de polymère et une huile minérale ne réagissent pas de la même façon.

### La loi d'Andrade

Sur une plage limitée, la dépendance suit souvent une loi exponentielle : η = A × exp(Ea / (R × T)), où Ea est une énergie d'activation apparente, R la constante des gaz et T la température absolue.

En pratique, on trace le logarithme de la viscosité en fonction de l'inverse de la température : une droite indique que la loi s'applique sur la plage.

### Ce que cela impose en pratique

Toute mesure doit être faite à température contrôlée, ou à défaut à température mesurée et notée.

Comparer deux produits mesurés à 20 °C et 25 °C est une erreur courante : la différence observée peut être entièrement thermique.

### Le cas des produits à changement d'état

Certains produits contiennent des corps gras qui fondent autour de 30 °C. Leur viscosité ne suit alors pas une simple loi exponentielle : elle chute brutalement au passage de la fusion.

Ces produits doivent être mesurés à plusieurs températures pour être compris, et jamais comparés à une seule température sans mention.

### Conséquence pour le contrôle qualité

Un contrôle de lot à température non contrôlée produit des écarts qui ne reflètent pas la variabilité du procédé mais celle de l'atelier.

La solution la plus simple est un bain thermostaté, ou une pièce à température régulée. La solution la plus économique est de mesurer la température et de la noter, puis d'interpréter avec prudence.

### Tableau : effet de la température sur un gel type

| Température | Viscosité relative | Commentaire |
|---|---|---|
| 15 °C | 140 | produit plus épais au froid |
| 20 °C | 100 | référence |
| 25 °C | 74 | baisse sensible |
| 30 °C | 55 | baisse marquée |
| 40 °C | 33 | produit fluide |

### Une remarque sur les valeurs du tableau

Ces valeurs sont un exemple pédagogique destiné à montrer l'ordre de grandeur. Elles ne décrivent aucun produit réel et ne doivent pas être transposées.

La seule façon de connaître l'effet pour un produit donné est de le mesurer à plusieurs températures.

## 11. Le viscosimètre rotatif : ce qu'il mesure

### Le principe

Un mobile plongé dans le produit tourne à vitesse constante. Le couple nécessaire pour maintenir cette rotation est mesuré.

De ce couple, de la géométrie du mobile et de la vitesse, l'appareil déduit une contrainte et un taux de cisaillement, puis une viscosité apparente.

### Ce que l'appareil affiche

L'appareil affiche une viscosité apparente associée à un protocole : un mobile donné, une vitesse donnée, un modèle de calcul donné.

Changer de mobile change le résultat, même à vitesse identique, parce que la géométrie du champ d'écoulement change.

### Les mobiles usuels

Les mobiles cylindriques (type LV, RV) sont adaptés à des viscosités faibles à moyennes.

Les mobiles en forme de disque ou de T sont utilisés pour des produits pâteux et des gels.

Les mobiles à ailettes sont employés pour des matériaux qui glissent ou qui contiennent des particules.

Le choix du mobile est un choix de méthode, pas un détail : il conditionne la plage de mesure accessible.

### La plage de mesure

Chaque mobile a une plage de couple exploitable. Trop faible, le couple est noyé dans le bruit ; trop élevé, l'appareil sature.

Un résultat proche des bornes de la plage doit être signalé : il n'a pas la même valeur qu'un résultat au centre.

### La vitesse

Les viscosimètres rotatifs de type Brookfield proposent des vitesses discrètes, souvent exprimées en tours par minute.

Le taux de cisaillement correspondant n'est pas uniforme dans l'échantillon : il varie selon la distance au mobile. La valeur affichée est donc une moyenne associée à une géométrie, pas un taux de cisaillement rigoureusement défini.

C'est une différence essentielle avec un rhéomètre à géométrie calibrée.

### Tableau : ce qu'il faut noter

| Élément | Exemple | Pourquoi |
|---|---|---|
| Instrument | modèle et fabricant | constantes de calcul |
| Mobile | référence | plage et géométrie |
| Vitesse | tr/min | taux de cisaillement associé |
| Température | °C | effet majeur |
| Durée de lecture | secondes | stabilisation |
| Temps de repos | minutes | histoire de l'échantillon |
| Délai après fabrication | jours | maturation du gel |

### Un exemple chiffré

Une lecture de 4 000 mPa·s avec un mobile donné et une vitesse donnée ne signifie pas qu'un autre gel, mesuré à 4 000 dans une autre configuration, aura la même viscosité à l'étalement.

Le nombre est utile avec sa méthode, et seulement avec elle.

## 12. Le rhéomètre : géométries et précautions

### Trois géométries usuelles

Le plan-plan : deux disques parallèles, avec un entrefer réglable. Adapté aux pâtes et aux gels, facile à nettoyer, mais le taux de cisaillement n'est pas uniforme.

Le cône-plan : un cône de faible angle sur un plan. Le taux de cisaillement est presque uniforme, ce qui en fait la géométrie de référence pour les courbes d'écoulement. Adapté aux liquides peu visqueux à moyennement visqueux.

Le cylindre coaxial (Couette) : deux cylindres concentriques, l'entrefer étant petit devant le rayon. Adapté aux liquides peu visqueux, permet un contrôle de température efficace.

### Le choix de la géométrie

Le choix dépend de la viscosité du produit, de la présence de particules, de la facilité de nettoyage et de la quantité d'échantillon disponible.

Un gel chargé en particules peut être impossible à mesurer en cône-plan : les particules bloquent l'entrefer.

### Les corrections

Un rhéomètre applique des corrections : correction de courbure, correction de bord libre, correction d'inertie, parfois correction de glissement.

Ces corrections supposent des conditions. Un entrefer trop grand, un échantillon qui déborde, une température mal stabilisée les rendent inopérantes.

### Le glissement aux parois

C'est la difficulté majeure avec les gels.

L'échantillon peut glisser sur la surface métallique au lieu de se déformer. La contrainte mesurée est alors plus faible que la contrainte réelle, et la viscosité apparente est sous-estimée.

Les signes évocateurs : des valeurs anormalement basses, une dépendance à l'entrefer, une courbe irrégulière.

Les remèdes : surfaces rugueuses ou striées, entrefer adapté, essais à plusieurs entrefers pour vérifier la cohérence.

### Les essais oscillatoires

En oscillation, on applique une déformation sinusoïdale de faible amplitude et on mesure la réponse.

Deux modules en résultent : G′ (module élastique, réponse en phase) et G″ (module visqueux, réponse déphasée).

Le rapport G″/G′ s'appelle tangente de perte. Il indique si le produit se comporte plutôt comme un solide (G′ > G″) ou comme un liquide (G″ > G′).

### La région viscoélastique linéaire

Les modules ne sont constants que pour de faibles déformations. Au-delà, la structure se casse et les modules chutent.

La détermination de la limite de cette région est un préalable : mesurer en dehors n'a pas de sens pour comparer des structures.

### Tableau : deux instruments, deux usages

| Question | Viscosimètre rotatif | Rhéomètre |
|---|---|---|
| Contrôle de lot | adapté | possible mais coûteux |
| Courbe d'écoulement | limitée | adapté |
| Seuil d'écoulement | indicatif | adapté avec précautions |
| Structure au repos | non | oui, en oscillation |
| Coût et formation | modérés | élevés |

## 13. La chute de bille : utile, mais sous conditions

### Le principe

Une bille sphérique tombe dans un liquide. Sa vitesse terminale dépend de son diamètre, de la différence de masse volumique entre la bille et le liquide, et de la viscosité du liquide.

C'est la loi de Stokes, valable pour un écoulement laminaire autour d'une sphère, loin des parois, dans un fluide newtonien.

### Ce que la loi permet

Pour des liquides simples, la méthode donne une viscosité avec une précision acceptable, si la bille, le tube et la température sont maîtrisés.

Elle est employée dans l'industrie pétrolière et dans certains contrôles de lubrifiants.

### Ce que la méthode ne permet pas

Un gel qui a un seuil ne tombe pas selon Stokes : la bille peut rester immobile, ou descendre en créant un écoulement complexe autour d'elle.

Un produit élastique ne suit pas non plus la loi : la bille peut être retenue par la structure.

Un produit qui glisse sur les parois du tube donne une vitesse surestimée.

Un produit dont la viscosité dépend du cisaillement ne peut pas être décrit par une seule valeur : la loi suppose une viscosité constante.

### La conclusion pratique

La chute de bille donne un indice comparatif propre à l'appareil, pas une viscosité fondamentale certifiée.

Elle est excellente pour comparer des liquides simples entre eux, dans le même tube, à la même température.

Elle est inadaptée pour caractériser un gel structuré.

### Un usage pédagogique

En formation, la chute de bille est précieuse : elle rend visible la notion de vitesse terminale, et elle montre concrètement l'effet de la température.

Elle permet aussi de faire toucher du doigt la différence entre « mesurer une viscosité » et « mesurer dans des conditions qui permettent d'appliquer une loi ».

## 14. Le capillaire et les méthodes d'écoulement

### Le principe

On fait passer le produit dans un tube de diamètre connu, sous une pression connue, et on mesure le débit.

La loi de Poiseuille relie débit, pression, géométrie et viscosité, pour un fluide newtonien en régime laminaire.

### L'usage industriel

La méthode est normalisée pour les produits pétroliers et pour certaines matières premières.

Elle donne des résultats très reproductibles sur des fluides newtoniens.

### La limite

Pour un fluide non newtonien, le taux de cisaillement varie le long du tube et selon la position radiale.

L'exploitation des données demande alors des corrections, dites de Rabinowitsch, et une connaissance du comportement.

Sans ces corrections, la valeur obtenue est une viscosité apparente dans des conditions mal définies.

### Un intérêt pratique

Le capillaire est la méthode la plus proche de certains écoulements réels : passage dans un goulot, dans une buse, dans un tube de pompe.

Pour un produit destiné à être pompé, une mesure capillaire est souvent plus informative qu'une lecture Brookfield.

### Tableau : quatre méthodes

| Méthode | Fluide adapté | Grandeur obtenue | Limite |
|---|---|---|---|
| Rotatif à mobile | large | viscosité apparente | géométrie mal définie |
| Rhéomètre à géométrie | large | courbe d'écoulement | formation requise |
| Chute de bille | newtonien | viscosité dynamique | pas de seuil ni d'élasticité |
| Capillaire | newtonien | viscosité dynamique | corrections pour non newtonien |

### Une règle de choix

La méthode se choisit en fonction de la question posée, pas de la disponibilité du matériel.

Si le matériel disponible ne permet pas de répondre à la question, la réponse honnête est « nous ne pouvons pas le mesurer ici », et non une extrapolation.

## 15. Les essais empiriques : utiles s'ils sont définis

### Pourquoi ils existent

Dans beaucoup d'ateliers, le rhéomètre est absent ou réservé à d'autres usages. Les essais empiriques permettent de comparer des lots et de détecter des dérives.

### Quelques essais courants

L'étalement sur plaque : une quantité définie de produit est déposée et étalée avec un dispositif normalisé ; on mesure le diamètre obtenu.

Le drainage : un film est appliqué sur une plaque verticale, et l'on observe la vitesse de descente.

La tenue en tube : un tube est rempli, retourné, et l'on observe si le produit s'écoule.

La pénétration : un cône ou une aiguille pénètre le produit sous un poids défini, et l'on mesure la profondeur.

### Ce que ces essais apportent

Ils sont rapides, peu coûteux, et directement liés à l'usage.

Ils sont reproductibles si et seulement si le mode opératoire est écrit : quantité, dispositif, durée, température, opérateur.

### Ce qu'ils ne donnent pas

Ils ne donnent pas de viscosité. Ils donnent un indice.

Un indice n'est pas transposable d'un atelier à l'autre sans étalonnage croisé.

### Le compromis utile

Un essai empirique bien défini vaut mieux qu'une valeur de viscosité mal mesurée.

Il vaut moins qu'une courbe d'écoulement, mais il peut être employé pour un contrôle quotidien, la courbe d'écoulement servant de référence périodique.

### Tableau : essais empiriques et conditions

| Essai | Ce qu'on mesure | Conditions à écrire |
|---|---|---|
| Étalement sur plaque | diamètre après 1 min | quantité, dispositif, température |
| Drainage | longueur descendue après 10 min | épaisseur, angle, température |
| Tenue en tube | présence d'écoulement | volume, position, durée |
| Pénétration | profondeur | cône, poids, durée |

## 16. Préconditionner : l'étape que personne ne note

### De quoi parle-t-on

Le préconditionnement est l'ensemble des opérations qui amènent l'échantillon dans un état défini avant la mesure : repos, température, éventuellement cisaillement préalable normalisé.

Sans préconditionnement, chaque mesure part d'un état inconnu, et la dispersion observée décrit l'opérateur autant que le produit.

### Trois paramètres

Le temps de repos après prélèvement ou après fabrication.

La température d'équilibrage, et sa durée.

L'histoire mécanique : le produit a-t-il été agité, versé, transvasé, pompé avant la mesure ?

### Un exemple concret

Deux prélèvements du même gel, l'un prélevé doucement à la spatule, l'autre prélevé après avoir secoué le flacon.

Le premier donne une viscosité apparente plus élevée que le second, parce que la structure a été partiellement détruite par l'agitation.

Les deux mesures sont exactes. Elles ne décrivent pas le même état.

### Le protocole minimal

Laisser l'échantillon au repos à la température de mesure pendant un temps défini, souvent quinze à trente minutes pour un gel cosmétique.

Ne pas le transvaser plusieurs fois.

Charger l'instrument sans cisaillement inutile.

Attendre la stabilisation avant le premier point.

### Ce que cela coûte

Du temps. C'est la principale raison pour laquelle le préconditionnement est négligé.

Un contrôle de lot qui exige trente minutes de repos par échantillon devient difficile à tenir en production. D'où l'intérêt de définir un protocole allégé mais constant : dix minutes, toujours dix minutes.

### Tableau : préconditionnement minimal

| Étape | Durée | Ce qu'elle évite |
|---|---|---|
| Équilibrage thermique | 15 à 30 min | écart de température |
| Repos sans agitation | inclus | structure détruite |
| Chargement doux | immédiat | cisaillement parasite |
| Stabilisation avant lecture | 30 à 60 s | lecture instable |

## 17. Comparer deux produits : la méthode

### La condition de départ

Deux produits ne se comparent correctement que si l'on connaît les géométries, les vitesses, les températures, les volumes, les temps de repos et les paramètres de lecture.

Si l'un de ces éléments diffère, la comparaison doit être qualifiée : « à protocole différent, les valeurs ne sont pas comparables ».

### La démarche en cinq étapes

Définir la question : tenue, étalement, pompage, suspension.

Choisir le protocole qui correspond à la question, pas celui qui est disponible.

Mesurer les deux produits dans les mêmes conditions, si possible le même jour.

Répéter au moins deux fois, sur deux prélèvements distincts.

Écrire les résultats avec leurs conditions et leur dispersion.

### Les comparaisons interdites

Comparer une valeur Brookfield avec une valeur de rhéomètre.

Comparer des valeurs obtenues à des températures différentes.

Comparer une mesure après une nuit de repos avec une mesure immédiate.

Comparer une mesure sur produit neuf avec une mesure sur produit vieilli sans le dire.

### Ce qu'une comparaison honnête produit

Une conclusion limitée, du type : « à 20 °C, avec le mobile X et la vitesse Y, le produit A présente une viscosité apparente supérieure d'environ 30 % à celle du produit B, avec une dispersion de 5 % sur trois mesures. Cela ne préjuge pas du comportement à l'étalement. »

Cette phrase est moins spectaculaire qu'un classement. Elle est utilisable.

### Tableau : trois niveaux de comparaison

| Niveau | Conditions | Ce qu'on peut conclure |
|---|---|---|
| même protocole, même jour | identiques | différence de produit |
| même protocole, jours différents | proches | différence à confirmer |
| protocoles différents | non comparables | rien de quantitatif |

## 18. Douze erreurs classiques

### Erreur 1 : confondre viscosité et épaisseur perçue

La perception d'épaisseur dépend de la viscosité à faible cisaillement, de la densité, de la texture et du toucher. Une valeur unique ne la prédit pas.

### Erreur 2 : citer une valeur sans instrument

Une valeur sans instrument n'est pas communicable.

### Erreur 3 : comparer des mesures faites à des températures différentes

L'effet thermique peut dépasser l'effet de formule.

### Erreur 4 : oublier le préconditionnement

La dispersion observée décrit alors le protocole, pas le produit.

### Erreur 5 : confondre pseudoplasticité et thixotropie

L'une est une dépendance au taux, l'autre une dépendance au temps.

### Erreur 6 : conclure à un seuil à partir d'un ajustement

Un modèle à trois paramètres ajuste presque toujours.

### Erreur 7 : mesurer hors de la plage du mobile

Un résultat aux bornes n'a pas la même fiabilité qu'un résultat au centre.

### Erreur 8 : ignorer le glissement aux parois

La viscosité est sous-estimée, souvent sans signe visible.

### Erreur 9 : employer la chute de bille sur un gel

Les hypothèses de Stokes ne sont pas réunies.

### Erreur 10 : confondre cSt et cP

L'une est cinématique, l'autre dynamique.

### Erreur 11 : présenter une boucle d'hystérésis comme une mesure absolue

L'aire dépend du programme.

### Erreur 12 : extrapoler hors de la plage mesurée

Un modèle validé de 1 à 100 s⁻¹ ne dit rien à 0,01 s⁻¹.

### Tableau récapitulatif

| Erreur | Conséquence | Correction |
|---|---|---|
| valeur sans instrument | non communicable | noter instrument, mobile, vitesse |
| températures différentes | faux écart | thermostatiser |
| pas de préconditionnement | dispersion artificielle | protocole de repos |
| pseudoplasticité = thixotropie | mauvais modèle | distinguer taux et temps |
| seuil par ajustement | surinterprétation | décrire, ne pas conclure |
| hors plage | résultat non fiable | changer de mobile |
| glissement | sous-estimation | surfaces rugueuses |
| cSt = cP | erreur d'unité | convertir |
| aire de boucle | comparaison invalide | écrire le programme |

## 19. Démonstration : même chiffre, écoulements différents

### Le dispositif

Trois échantillons portent la même valeur sur une fiche : 4 000 mPa·s, mesurée avec un mobile et une vitesse donnés.

Le premier est fortement rhéofluidifiant.

Le second varie peu avec le cisaillement.

Le troisième récupère lentement après cisaillement.

### Ce que l'on observe

À la vitesse de mesure de la fiche, les trois donnent une lecture proche.

Versés dans une coupelle, ils se comportent différemment : le premier coule vite, le second coule lentement et régulièrement, le troisième s'arrête puis reprend.

Étalés sur une plaque, les trois donnent des films d'épaisseur différente.

### Ce que la démonstration prouve

Un chiffre identique peut correspondre à des comportements très différents.

La valeur de fiche est un point de comparaison, pas une description.

### Ce que la démonstration ne prouve pas

Elle ne prouve pas qu'un des trois produits est meilleur. Cela dépend de l'usage.

Elle ne prouve pas que la fiche est fausse. Elle prouve qu'elle est incomplète.

### Comment l'animer

Faire prédire par le groupe ce qui va se passer avant le versement.

Noter les prédictions au tableau, puis comparer aux observations.

L'écart entre prédiction et observation est l'enseignement : il montre que la valeur de fiche ne suffit pas à se représenter le comportement.

### Tableau des prédictions

| Produit | Prédiction courante | Observation typique |
|---|---|---|
| fortement rhéofluidifiant | « épais, donc lent » | coule vite dès qu'on incline |
| peu dépendant | « comme les autres » | coule lentement et régulièrement |
| thixotrope | « pareil » | s'arrête, puis reprend après attente |

## 20. Atelier : lire trois courbes

### Le matériel

Trois jeux de données, présentés en tableaux plutôt qu'en courbes : la lecture d'un tableau est plus exigeante et plus formatrice.

Le premier montre une viscosité presque constante quand le taux varie.

Le deuxième montre une baisse régulière de la viscosité avec le taux.

Le troisième montre une baisse au cours du temps sous cisaillement, puis une récupération après repos.

### La consigne

Classer chaque jeu comme « compatible avec un comportement newtonien », « rhéofluidifiant », ou « réponse temporelle compatible avec une thixotropie ».

Ajouter pour chaque classement une réserve sur la plage ou le protocole.

### Les réponses attendues

Jeu 1 : newtonien sur la plage testée. Réserve : la plage est étroite, et un comportement non newtonien à plus faible cisaillement ne peut pas être exclu.

Jeu 2 : rhéofluidifiant. Réserve : on ne sait pas si la structure récupère, ni en combien de temps.

Jeu 3 : réponse temporelle compatible avec une thixotropie. Réserve : la récupération dépend du protocole de repos, et l'ampleur n'est pas quantifiée.

### L'exercice complémentaire

Distribuer une fiche technique qui ne donne qu'une valeur et un numéro de mobile.

Demander ce qui manque.

La réponse attendue comprend au minimum : instrument et modèle, mobile, vitesse, température, durée de lecture, conditionnement, délai après fabrication, nombre de répétitions, critère d'acceptation.

### Ce que l'exercice enseigne

Un document technique peut être exact et insuffisant.

La différence entre exact et utilisable est le cœur de cette formation.

### Tableau : ce qui manque sur une fiche

| Information | Présente ? | Conséquence de l'absence |
|---|---|---|
| instrument | parfois | valeurs non comparables |
| mobile | parfois | géométrie inconnue |
| vitesse | parfois | taux inconnu |
| température | rarement | effet thermique confondu |
| durée de lecture | rarement | valeur non stabilisée |
| répétitions | presque jamais | dispersion inconnue |

## 21. Le protocole de mesure, en une page

### Objectif

Disposer d'un protocole écrit, court, applicable, qui rende deux mesures comparables même faites par deux opérateurs différents.

### Contenu

Identification de l'échantillon, avec numéro de lot et date de fabrication.

Instrument, mobile, géométrie, entrefer.

Température de mesure et durée d'équilibrage.

Vitesse ou rampe de cisaillement, avec la liste des paliers.

Durée de chaque palier, nombre de points.

Préconditionnement : repos, éventuel cisaillement normalisé.

Nombre de répétitions et mode de calcul (moyenne, médiane).

Critère d'acceptation, formulé à l'avance.

Observations : bulles, dépôt, séparation, inhomogénéité.

### Ce que le protocole ne doit pas contenir

Des valeurs cibles sans conditions.

Des tolérances non justifiées.

Des références à des pratiques orales.

### La forme

Une page, un tableau, des cases à cocher.

Un protocole de quatre pages n'est pas appliqué. Un protocole d'une page est appliqué, et corrigé quand il révèle ses limites.

### Tableau du protocole

| Rubrique | Exemple | Obligatoire |
|---|---|---|
| Échantillon | lot, date | oui |
| Instrument | modèle | oui |
| Géométrie | mobile, entrefer | oui |
| Température | 20 °C, 20 min | oui |
| Rampe | 0,1 à 100 s⁻¹ | oui |
| Répétitions | 3 | oui |
| Critère | écart < 10 % | oui |
| Observations | bulles, dépôt | oui |

## 22. Ce que la rhéologie change dans la formulation

### Trois déplacements

Le premier concerne le dosage : on ne dose plus un gélifiant pour « obtenir une viscosité », mais pour obtenir un comportement à un cisaillement donné.

Le deuxième concerne le procédé : l'hydratation, la dispersion et le refroidissement déterminent la structure autant que la concentration.

Le troisième concerne le contrôle : une valeur unique peut suffire au lot à lot, mais pas à la conception.

### Ce que cela impose au formulateur

Savoir ce que son produit doit faire, et à quel cisaillement.

Savoir quel instrument peut le mesurer.

Savoir écrire le résultat de manière défendable.

### Ce que cela apporte

Moins de reformulations inutiles.

Moins de discussions sans fin avec un fournisseur sur des valeurs non comparables.

Une capacité à expliquer un comportement par une structure, et non par une impression.

### Une phrase pour la suite

La rhéologie ne dit pas si un produit est bon. Elle dit comment il s'écoule, dans quelles conditions, et avec quelle réversibilité.

C'est déjà beaucoup : c'est ce qui permet de discuter d'un produit sans se disputer sur des adjectifs.

## 23. Suspension : la rhéologie qui empêche de tomber

### Le problème

Une particule plus dense que le liquide sédimente. Une particule plus légère remonte. C'est la loi de Stokes, qui donne une vitesse proportionnelle au carré du diamètre et à la différence de masse volumique, et inversement proportionnelle à la viscosité.

### Ce que la loi suggère

Augmenter la viscosité ralentit la sédimentation.

Réduire la taille des particules la ralentit beaucoup plus, puisque l'effet est quadratique.

### Ce que la loi ne dit pas

Elle suppose des particules isolées, sphériques, dans un fluide newtonien au repos.

Dans une suspension réelle, les particules interagissent, s'agglomèrent, forment des réseaux.

Un gel à contrainte seuil peut empêcher complètement la sédimentation, sans que la viscosité soit très élevée : c'est la structure au repos qui porte les particules, pas la viscosité en écoulement.

### La conséquence pratique

Il ne suffit pas d'épaissir pour suspendre. Il faut une structure au repos.

Un produit fluide au cisaillement et structuré au repos suspend mieux qu'un produit très visqueux en écoulement mais sans seuil.

### Comment l'évaluer

Observation de la sédimentation dans le temps, dans des tubes gradués, à température contrôlée.

Mesure du seuil apparent à faible cisaillement.

Observation de la redistribution après agitation : un produit qui se resuspend facilement est souvent préférable à un produit qui sédimente en masse compacte.

### Tableau : trois stratégies de suspension

| Stratégie | Mécanisme | Limite |
|---|---|---|
| Viscosité élevée | ralentit la chute | produit peu agréable, pompage difficile |
| Seuil d'écoulement | supporte les particules | peut être fragile au transport |
| Réseau de particules | interactions entre charges | dépend du pH et des ions |

## 24. Concentration : la relation non linéaire

### L'allure générale

La viscosité augmente avec la concentration en polymère, de façon fortement non linéaire.

À faible concentration, l'effet est modéré : les chaînes sont isolées et leur contribution est approximativement linéaire en concentration.

Au-delà d'une concentration critique, les chaînes s'enchevêtrent, et la viscosité croît beaucoup plus vite.

### Conséquence pour le formulateur

Doubler la concentration ne double pas la viscosité. Selon la zone, l'effet peut être de 1,5 fois ou de 10 fois.

La conséquence inverse est plus importante : une petite erreur de dosage dans la zone d'enchevêtrement produit une grande erreur de viscosité.

C'est l'une des raisons pour lesquelles les gélifiants se dosent avec une balance précise et non au volume.

### La zone utile

En pratique, on cherche souvent la concentration la plus faible qui donne le comportement voulu, pour trois raisons : coût, sensation, et facilité de mise en œuvre.

Un gel surdosé est plus difficile à pomper, plus collant, et parfois moins stable.

### Ce qu'il faut mesurer

Une série de concentrations, avec le même protocole, et une courbe.

La courbe est plus informative que trois points isolés, et elle permet d'interpoler la concentration utile.

### Tableau : effet de la concentration (exemple pédagogique)

| Concentration relative | Viscosité relative | Zone |
|---|---|---|
| 0,5 | 8 | diluée |
| 1 | 100 | référence |
| 2 | 900 | enchevêtrement |
| 3 | 3 000 | fortement structurée |

### Une remarque

Les valeurs ci-dessus illustrent une allure, pas un produit. Le facteur de croissance dépend du polymère, de sa masse molaire, du grade et du véhicule.

## 25. Électrolytes et pH : l'effet à connaître avant de formuler

### Le cas des polymères ioniques

La gomme xanthane est un polysaccharide anionique : elle porte des charges négatives.

En présence d'électrolytes, les charges sont écrantées, la répulsion entre segments diminue, et la chaîne adopte une conformation plus compacte. La viscosité peut diminuer.

L'effet dépend de la concentration en sel et de la valence des ions. Les ions divalents ont un effet plus marqué que les ions monovalents.

### Le cas des polymères non ioniques

L'hydroxyéthylcellulose est non ionique : elle est beaucoup moins sensible aux électrolytes.

En revanche, elle est sensible à la température, avec une chute de viscosité au-delà d'une température de transition.

### Le cas du pH

Les polymères dont la charge dépend du pH — les polymères dits sensibles au pH — voient leur viscosité varier fortement autour de leur pKa.

Pour un gel destiné à un produit à pH 5,5, il faut vérifier le comportement à ce pH, et non dans l'eau pure.

### Ce que cela change dans l'essai

Un gel mesuré dans l'eau déminéralisée donne une valeur qui ne prédit pas le comportement dans une formule contenant des sels, des acides, des tensioactifs.

Le test doit se faire dans le véhicule réel, ou au moins dans un véhicule représentatif.

### Tableau : sensibilité comparée

| Polymère | Électrolytes | pH | Température |
|---|---|---|---|
| Xanthane | sensible | modérée | faible |
| Sclérotique | peu sensible | faible | faible |
| HEC | peu sensible | faible | marquée |
| Carbomère (rappel) | sensible | forte | faible |

### Une précaution de transposition

Les valeurs de la littérature sont souvent obtenues dans l'eau. Un produit formulé dans un sérum salin ou un gel contenant des actifs ioniques peut se comporter très différemment.

La phrase « le xanthane donne 10 000 mPa·s à 1 % » est donc incomplète : elle manque le véhicule.

## 26. Vieillissement rhéologique

### Ce qui change avec le temps

Un gel continue d'évoluer après sa fabrication.

L'hydratation du polymère peut se poursuivre, augmentant la viscosité pendant les premiers jours.

Les interactions peuvent se réorganiser, produisant parfois un raidissement, parfois un ramollissement.

L'eau peut migrer, les bulles remonter, les particules sédimenter.

### Conséquence pour la mesure

Une mesure à J+1 et une mesure à J+30 ne décrivent pas le même produit.

Il faut donc préciser le délai après fabrication, et mesurer à plusieurs échéances quand on veut caractériser une évolution.

### Ce qu'on observe souvent

Une viscosité qui augmente dans les premières 24 à 72 heures, puis se stabilise.

Dans certains cas, une baisse progressive liée à la dégradation du polymère ou à une contamination microbienne.

Dans d'autres cas, une hétérogénéité croissante, qui rend la mesure non répétable : c'est un signal d'instabilité, pas un artefact.

### Le plan minimal

Mesurer à J+1, J+7 et J+30, à température contrôlée, avec le même protocole.

Conserver des témoins à 4 °C, à température ambiante et à 40 °C.

Noter les changements d'aspect, qui précèdent souvent les changements de viscosité.

### Tableau : plan de suivi

| Échéance | Mesure | Observation |
|---|---|---|
| J+1 | viscosité, pH | aspect, bulles |
| J+7 | viscosité | séparation, dépôt |
| J+30 | viscosité, pH | couleur, odeur |
| J+90 | viscosité | évolution complète |

## 27. Écrire un résultat rhéologique

### La structure de la phrase

Trois blocs : ce qui a été mesuré, comment, et dans quelle limite.

Exemple : « À 20 °C, avec un mobile LV3 à 10 tr/min, le gel présente une viscosité apparente de 12 400 mPa·s (moyenne de trois prélèvements, écart-type 600 mPa·s). Cette valeur n'est pas transposable à un autre mobile ni à un autre taux de cisaillement. »

### Ce qu'il faut éviter

Les valeurs sans unité.

Les valeurs sans instrument.

Les pourcentages sans référence.

Les conclusions sur l'usage à partir d'une mesure de contrôle.

### Le vocabulaire de la mesure

« Mesuré », « observé », « estimé », « déduit du modèle » : quatre mots qui ne sont pas interchangeables.

Un point de courbe est mesuré. Une valeur de seuil est déduite d'un modèle. Une impression d'épaisseur est observée. Une valeur à un cisaillement non testé est estimée.

### Un exercice utile

Prendre trois phrases de fiches techniques et les réécrire en respectant les trois blocs.

L'exercice prend vingt minutes et transforme durablement la façon d'écrire.

### Tableau : les quatre statuts d'une valeur

| Statut | Exemple | Verbe |
|---|---|---|
| mesuré | point de courbe | mesuré |
| déduit | seuil par modèle | déduit |
| observé | tenue en tube | observé |
| estimé | extrapolation | estimé |

## 28. Plan de la séance de deux heures quinze

### Séquence 1 : ouverture, vingt minutes

Objectif de la séance, question directrice, présentation des trois grandeurs.

Un produit apporté en séance, une question simple : « qu'est-ce que ce produit fait quand vous le versez ? »

### Séquence 2 : démonstration, quinze minutes

Trois produits de même valeur affichée, versés et étalés.

Recueil des prédictions, puis observation, puis discussion de l'écart.

### Séquence 3 : atelier de lecture de courbes, cinquante minutes

Trois jeux de données, classement argumenté, réserves exigées.

Puis analyse d'une fiche technique incomplète, avec liste de ce qui manque.

### Séquence 4 : calculs, vingt minutes

Calcul de viscosité apparente à partir de la contrainte et du taux.

Vérification par le produit.

Conversion d'unités.

### Séquence 5 : restitution, vingt minutes

Deux groupes présentent leurs classements et leurs réserves.

Le formateur corrige les formulations trop affirmatives.

### Séquence 6 : pause, dix minutes

Pause réelle, sans contenu. Elle fait partie du dispositif : elle laisse le temps d'assimiler.

### Séquence 7 : évaluation, dix minutes

Huit questions courtes, sans calcul complexe.

Objectif : vérifier que les distinctions principales sont acquises.

### Tableau du plan

| Séquence | Durée | Livrable |
|---|---|---|
| Ouverture | 20 min | question posée |
| Démonstration | 15 min | prédictions notées |
| Atelier courbes | 50 min | classement argumenté |
| Calculs | 20 min | fiches de calcul |
| Restitution | 20 min | deux présentations |
| Pause | 10 min | — |
| Évaluation | 10 min | réponses écrites |

### Ce qui peut être déplacé

Les calculs peuvent passer en travail personnel si la séance est serrée.

L'atelier de courbes ne doit pas être raccourci : c'est le cœur de la séance.

## 29. Huit exercices avec corrigés

### Exercice 1

Un fluide présente une contrainte de 15 Pa à un taux de cisaillement de 30 s⁻¹. Quelle est sa viscosité apparente ?

Corrigé : 15 / 30 = 0,5 Pa·s, soit 500 mPa·s.

### Exercice 2

Une lecture donne 8 500 cP. Exprimer en Pa·s et en mPa·s.

Corrigé : 8 500 cP = 8 500 mPa·s = 8,5 Pa·s.

### Exercice 3

Un gel suit une loi de puissance avec K = 6 Pa·sⁿ et n = 0,4. Calculer la viscosité apparente à 10 s⁻¹.

Corrigé : η app = 6 × 10^(−0,6) ≈ 6 × 0,251 ≈ 1,51 Pa·s.

### Exercice 4

Toujours pour ce gel, calculer la contrainte à 10 s⁻¹, puis vérifier la cohérence avec la question précédente.

Corrigé : τ = 6 × 10^0,4 ≈ 6 × 2,512 ≈ 15,07 Pa. Vérification : 1,51 × 10 = 15,1 Pa. Cohérent.

### Exercice 5

Un produit affiche 2 000 mPa·s à 20 °C et 1 100 mPa·s à 30 °C. Quel est le facteur de variation, et que peut-on en dire ?

Corrigé : facteur d'environ 1,8. On peut dire que la viscosité est fortement dépendante de la température ; on ne peut pas en déduire le comportement à 40 °C sans mesure.

### Exercice 6

Une fiche indique « 4 000 mPa·s, mobile LV2, 12 tr/min ». Citer quatre informations manquantes.

Corrigé possible : température, durée de lecture, temps de repos, nombre de répétitions, date de fabrication, modèle d'instrument.

### Exercice 7

Un gel est mesuré à 4 et à 8 s⁻¹ ; la viscosité passe de 20 à 12 Pa·s. Ce produit est-il rhéofluidifiant ? Thixotrope ?

Corrigé : rhéofluidifiant sur cette plage, oui. Thixotrope, on ne peut pas le dire : il faudrait une mesure temporelle.

### Exercice 8

Deux produits donnent 5 000 et 5 200 mPa·s avec le même protocole, la même température, et une dispersion de 400 mPa·s sur trois mesures. Que peut-on conclure ?

Corrigé : la différence (200) est inférieure à la dispersion (400) : on ne peut pas conclure à une différence de produit.

### Tableau des exercices

| Exercice | Compétence | Durée |
|---|---|---|
| 1 et 2 | calcul, unités | 5 min |
| 3 et 4 | loi de puissance | 10 min |
| 5 | température | 5 min |
| 6 | lecture de fiche | 10 min |
| 7 et 8 | interprétation | 10 min |

## 30. Dix-huit questions de contrôle

### Question 1

Que relie la loi τ = η × γ̇, et à quelles conditions ?

Réponse : elle relie contrainte et taux de cisaillement pour un fluide newtonien, à température constante, en écoulement laminaire, sans glissement aux parois.

### Question 2

Pourquoi une viscosité apparente n'est-elle pas un attribut du produit ?

Réponse : parce qu'elle dépend du point de mesure, donc du taux de cisaillement, et du protocole.

### Question 3

Quelle est la différence entre pseudoplasticité et thixotropie ?

Réponse : la première décrit une dépendance au taux de cisaillement ; la seconde une dépendance au temps, avec récupération.

### Question 4

Un produit peut-il être pseudoplastique sans être thixotrope ?

Réponse : oui, les deux propriétés sont indépendantes.

### Question 5

Qu'appelle-t-on contrainte seuil ?

Réponse : la contrainte en dessous de laquelle l'écoulement mesurable n'est pas observé ; sa détermination dépend de la méthode.

### Question 6

Que signifie un indice d'écoulement n inférieur à 1 ?

Réponse : un comportement rhéofluidifiant sur la plage décrite.

### Question 7

Pourquoi les unités de K dépendent-elles de n ?

Réponse : parce que l'équation doit être dimensionnellement cohérente : K × (s⁻¹)ⁿ doit donner des pascals.

### Question 8

Que mesure un viscosimètre rotatif à mobile ?

Réponse : un couple pour une vitesse donnée, converti en viscosité apparente associée à une géométrie.

### Question 9

Pourquoi la valeur affichée dépend-elle du mobile ?

Réponse : parce que la géométrie du champ d'écoulement change, donc le taux de cisaillement associé.

### Question 10

Qu'est-ce que la région viscoélastique linéaire ?

Réponse : la plage de déformation dans laquelle les modules G′ et G″ sont indépendants de l'amplitude.

### Question 11

Que mesure G′ et que mesure G″ ?

Réponse : G′ la composante élastique (énergie stockée), G″ la composante visqueuse (énergie dissipée).

### Question 12

Pourquoi la chute de bille est-elle inadaptée à un gel ?

Réponse : parce que les hypothèses de Stokes (fluide newtonien, sphère isolée, régime laminaire, sans seuil) ne sont pas réunies.

### Question 13

Pourquoi la température doit-elle être contrôlée ?

Réponse : parce qu'une variation de 10 °C peut modifier la viscosité de plusieurs dizaines de pour cent.

### Question 14

Qu'est-ce que le préconditionnement ?

Réponse : l'ensemble des opérations qui amènent l'échantillon dans un état défini avant la mesure.

### Question 15

Pourquoi une boucle d'hystérésis ne donne-t-elle pas une « force thixotrope » universelle ?

Réponse : parce que son aire dépend du programme, de la géométrie, du préconditionnement et de la température.

### Question 16

Que faut-il indiquer au minimum avec une valeur de viscosité ?

Réponse : l'instrument, la géométrie et la température ; en pratique davantage.

### Question 17

Pourquoi épaissir ne suffit-il pas à suspendre ?

Réponse : parce que la suspension dépend de la structure au repos, pas seulement de la viscosité en écoulement.

### Question 18

Quelle différence entre « mesuré » et « déduit » ?

Réponse : un point de courbe est mesuré ; un seuil obtenu par ajustement est déduit d'un modèle.

### Tableau des questions

| Bloc | Questions | Thème |
|---|---|---|
| A | 1 à 5 | grandeurs et comportements |
| B | 6 à 9 | modèles et instrumentation |
| C | 10 à 12 | oscillation et méthodes |
| D | 13 à 16 | conditions de mesure |
| E | 17 et 18 | suspension et vocabulaire |

## 31. Dix questions fréquentes

### Peut-on comparer deux valeurs de fournisseurs différents ?

Uniquement si les protocoles sont connus et compatibles. Sinon, la comparaison est indicative, et doit être présentée comme telle.

### Faut-il toujours mesurer une courbe complète ?

Non. Pour un contrôle de lot, une valeur à taux fixé suffit. Pour concevoir ou diagnostiquer, la courbe est nécessaire.

### Combien de points pour une courbe ?

Assez pour décrire la courbure : une dizaine de points répartis logarithmiquement est un bon point de départ.

### Quelle vitesse choisir pour un contrôle ?

Celle qui correspond à l'usage visé, ou celle du protocole historique de l'entreprise. Le plus important est de ne pas la changer sans le dire.

### Un gel qui « reprend » après agitation est-il thixotrope ?

Probablement, mais il faut le mesurer : la vitesse de récupération et son ampleur doivent être quantifiées.

### Peut-on mesurer un gel contenant des particules ?

Oui, avec des géométries adaptées (plan-plan à entrefer large, mobile à ailettes) et en acceptant une incertitude plus grande.

### Pourquoi deux mesures du même gel diffèrent-elles de 20 % ?

Souvent : température, préconditionnement, présence de bulles, ou prélèvement non représentatif. Rarement : une erreur de l'instrument.

### Faut-il dégazer l'échantillon ?

Quand c'est possible, oui : les bulles perturbent la mesure et créent une dispersion importante.

### Que faire si l'instrument sature ?

Changer de mobile ou de vitesse, et noter le changement. Ne jamais extrapoler une valeur hors plage.

### Comment présenter un résultat dans une réunion commerciale ?

En indiquant la valeur, la méthode et la limite, en une phrase. Le commercial retiendra la limite si elle est courte et claire.

## 32. Glossaire

### Viscosité

Grandeur qui relie contrainte et taux de cisaillement. Pour un fluide newtonien, elle est constante à température donnée.

### Viscosité apparente

Rapport τ / γ̇ au point de mesure. Dépend du point, du protocole et de l'histoire de l'échantillon.

### Rhéofluidifiant

Dont la viscosité apparente diminue quand le taux de cisaillement augmente.

### Rhéoépaississant

Dont la viscosité apparente augmente avec le taux de cisaillement.

### Thixotropie

Évolution temporelle réversible : diminution sous cisaillement, récupération au repos.

### Contrainte seuil

Contrainte en dessous de laquelle l'écoulement mesurable n'est pas observé, selon la méthode employée.

### Indice de consistance

Paramètre K d'une loi de puissance ; ses unités dépendent de l'exposant.

### Indice d'écoulement

Paramètre n d'une loi de puissance ; n < 1 indique un comportement rhéofluidifiant.

### Module élastique

G′, composante en phase de la réponse oscillatoire ; caractérise le comportement solide.

### Module visqueux

G″, composante déphasée ; caractérise le comportement liquide.

### Tangente de perte

Rapport G″ / G′ ; supérieur à 1 pour un comportement plutôt liquide.

### Glissement aux parois

Déplacement de l'échantillon le long de la surface de mesure au lieu d'une déformation interne.

### Hystérésis

Écart entre la courbe de montée et la courbe de descente en cisaillement.

### Préconditionnement

Ensemble des opérations qui amènent l'échantillon à un état défini avant la mesure.

### Tableau du glossaire

| Terme | Catégorie | Piège associé |
|---|---|---|
| viscosité apparente | grandeur | croire qu'elle est unique |
| thixotropie | comportement | confondre avec pseudoplasticité |
| seuil | comportement | croire qu'il est indépendant de la méthode |
| G′ et G″ | oscillation | mesurer hors région linéaire |
| glissement | artefact | sous-estimation silencieuse |

## 33. Synthèse en dix phrases

### Phrases 1 et 2

Une viscosité sans conditions n'est pas un résultat.

Une valeur isolée sert au contrôle, pas à la conception.

### Phrases 3 et 4

La pseudoplasticité est une dépendance au taux ; la thixotropie une dépendance au temps.

Un produit peut réunir les deux, ou seulement l'une.

### Phrases 5 et 6

Un modèle décrit une plage ; il ne prouve pas un mécanisme.

Un seuil déduit d'un ajustement n'est pas un seuil démontré.

### Phrases 7 et 8

Le protocole fait la moitié du résultat : instrument, géométrie, température, repos.

Deux mesures ne se comparent que si leurs protocoles se comparent.

### Phrases 9 et 10

Suspendre exige une structure au repos, pas seulement une viscosité élevée.

Écrire la limite est ce qui distingue une donnée d'une opinion.

### Tableau des phrases

| Phrase | Thème | Section |
|---|---|---|
| 1 et 2 | conditions | 3 |
| 3 et 4 | comportements | 4 et 5 |
| 5 et 6 | modèles | 6 et 7 |
| 7 et 8 | protocole | 16 et 17 |
| 9 et 10 | suspension, rédaction | 23 et 27 |

## 34. Grille d'évaluation de la séance

### Critère 1 : distinction des comportements

Deux points : distingue correctement newtonien, rhéofluidifiant, thixotrope et à seuil, avec un exemple pour chacun.

Un point : distingue les catégories mais confond pseudoplasticité et thixotropie.

Zéro : emploie les termes comme synonymes.

### Critère 2 : lecture de courbe

Deux points : identifie l'allure, la plage, et formule une réserve.

Un point : identifie l'allure sans réserve.

Zéro : lit une valeur isolée sans voir la courbe.

### Critère 3 : conditions de mesure

Deux points : cite instrument, géométrie, température, préconditionnement, répétitions.

Un point : cite trois éléments sur cinq.

Zéro : ne cite aucune condition.

### Critère 4 : calcul

Deux points : calcule correctement et vérifie par le produit.

Un point : calcule sans vérifier.

Zéro : confond les unités.

### Critère 5 : rédaction

Deux points : écrit un résultat en trois blocs, avec limite explicite.

Un point : écrit un résultat sans limite.

Zéro : écrit une affirmation sans mesure.

### Seuils

L'absence du critère 3 plafonne à six.

L'absence du critère 5 plafonne à cinq.

### Tableau de la grille

| Critère | 2 points | 1 point | 0 |
|---|---|---|---|
| Comportements | distingués | partiellement | confondus |
| Lecture | allure et réserve | allure | valeur isolée |
| Conditions | cinq éléments | trois | aucun |
| Calcul | juste et vérifié | juste | unités fausses |
| Rédaction | trois blocs | sans limite | sans mesure |

## 35. Trois profils de participants

### Profil 1 : le praticien pressé

Connaît son instrument, obtient des valeurs reproductibles, mais ne sait pas expliquer pourquoi.

Bénéfice de la séance : comprendre ce que sa valeur représente, et pouvoir la défendre.

Travail proposé : rédiger le protocole de son contrôle habituel, puis le critiquer.

### Profil 2 : le théoricien prudent

Maîtrise les modèles, hésite à conclure, produit des rapports très prudents et peu utiles.

Bénéfice de la séance : apprendre à conclure dans les limites du mesurable.

Travail proposé : écrire trois conclusions utilisables à partir de données fournies.

### Profil 3 : le commercial technique

Sait vendre, emploie les valeurs sans conditions, se met en difficulté en réunion technique.

Bénéfice de la séance : disposer de phrases courtes et exactes.

Travail proposé : transformer cinq affirmations commerciales en affirmations défendables.

### Tableau des profils

| Profil | Force | Risque | Travail |
|---|---|---|---|
| Praticien | reproductibilité | explication absente | protocole critiqué |
| Théoricien | rigueur | paralysie | conclusions |
| Commercial | clarté | imprécision | reformulation |

### Une remarque

Les trois profils sont nécessaires dans une entreprise. Le problème n'est pas le profil, c'est l'absence de traduction entre eux.

## 36. Ce que cette partie prépare

### Pour la partie 02

Les trois polymères étudiés — xanthane, sclérotique, hydroxyéthylcellulose — produisent les comportements décrits ici.

Comprendre leur famille chimique, leur charge et leur mode d'hydratation permet de prévoir lequel donnera un seuil, lequel sera sensible aux sels, lequel sera stable en pH.

### Pour la partie 03

L'hydratation et la dispersion déterminent la structure réelle, donc la courbe mesurée.

Un gel mal hydraté donne une courbe plate et une dispersion élevée : ce n'est pas une propriété du polymère, c'est un défaut de procédé.

### Pour la partie 04

Le comparatif de quatre gels réunit tout : courbes, électrolytes, suspension, stabilité.

La qualité de ce comparatif dépend directement des réflexes installés ici : conditions écrites, dispersion rapportée, limites explicites.

### Une phrase de transition

Nous savons maintenant lire un comportement. Il reste à savoir quels matériaux le produisent, et comment les mettre en œuvre.

## 37. Annexe A — Protocole complet, prêt à l'emploi

### Identification

Numéro d'échantillon, numéro de lot, date de fabrication, date de mesure, opérateur.

### Matériel

Viscosimètre rotatif avec mobile adapté, bain thermostaté ou pièce à température contrôlée, thermomètre, spatule, récipient de mesure, chronomètre.

### Préparation

Laisser l'échantillon revenir à la température de mesure pendant vingt minutes au minimum, dans son flacon fermé.

Ouvrir, vérifier l'absence de séparation visible ; noter toute anomalie.

Prélever sans agitation excessive, en évitant d'incorporer de l'air.

Remplir le récipient de mesure jusqu'au niveau indiqué, sans débordement.

### Mesure

Immerger le mobile jusqu'au repère, sans bulle au contact.

Attendre trente secondes avant la première lecture.

Effectuer trois lectures successives, à la même vitesse, avec dix secondes d'intervalle.

Noter chaque lecture, pas seulement la moyenne.

### Calcul

Moyenne arithmétique des trois lectures.

Écart-type et coefficient de variation.

Si le coefficient de variation dépasse 10 %, refaire la mesure après un nouveau préconditionnement et signaler l'incident.

### Expression du résultat

Valeur en mPa·s, moyenne et dispersion, instrument, mobile, vitesse, température, date.

### Archivage

Conserver la feuille de mesure avec les valeurs individuelles.

Un résultat moyen sans valeurs individuelles ne permet pas de diagnostiquer une dispersion anormale.

### Tableau du protocole

| Étape | Durée | Critère |
|---|---|---|
| Équilibrage | ≥ 20 min | température atteinte |
| Prélèvement | 2 min | sans bulle |
| Immersion | 1 min | repère respecté |
| Lectures | 3 × 10 s | dispersion < 10 % |
| Expression | 5 min | conditions complètes |

## 38. Annexe B — Tableau de données simulées

### Avertissement

Les données ci-dessous sont construites pour l'exercice. Elles ne proviennent d'aucune mesure et ne décrivent aucun produit commercial.

Elles servent à s'entraîner au calcul, à la vérification par le produit, et à l'identification d'une loi de puissance.

### Tableau

| γ̇ (s⁻¹) | τ (Pa) | η app (Pa·s) | η app calculée (loi de puissance) |
|---|---|---|---|
| 1 | 10,0 | 10,0 | 10,0 |
| 2 | 14,1 | 7,07 | 7,07 |
| 5 | 22,4 | 4,47 | 4,47 |
| 10 | 31,6 | 3,16 | 3,16 |
| 20 | 44,7 | 2,24 | 2,24 |
| 50 | 70,7 | 1,41 | 1,41 |
| 100 | 100,0 | 1,00 | 1,00 |

### Lecture

La loi de puissance avec K = 10 et n = 0,5 reproduit exactement la colonne de contrainte, ce qui est attendu puisqu'elle a servi à la construire.

L'exercice utile consiste à retrouver K et n à partir des colonnes, par régression sur les logarithmes, puis à vérifier la qualité de l'ajustement.

### Vérification

À chaque ligne, η app × γ̇ doit redonner τ.

Pour la ligne 5 s⁻¹ : 4,47 × 5 = 22,35, cohérent avec 22,4.

### Question posée au groupe

Que se passerait-il si l'on mesurait à 0,1 s⁻¹ ? Le modèle prédirait une viscosité de 31,6 Pa·s. Cette valeur est une extrapolation : rien ne garantit que le produit réel suive encore la loi à ce cisaillement.

## 39. Annexe C — Comparaison des cinq méthodes

### Le tableau de décision

| Méthode | Ce qu'elle donne | Fluide adapté | Formation requise | Coût |
|---|---|---|---|---|
| Rotatif à mobile | viscosité apparente | large | faible | modéré |
| Rhéomètre | courbe, modules | large | élevée | élevé |
| Chute de bille | viscosité dynamique | newtonien | faible | faible |
| Capillaire | viscosité dynamique | newtonien | modérée | modéré |
| Essai empirique | indice | large | faible | faible |

### Comment choisir

Si la question est « ce lot est-il conforme ? », un rotatif suffit.

Si la question est « comment ce produit s'écoule-t-il ? », un rhéomètre est nécessaire.

Si la question est « ce produit est-il pompable dans mon installation ? », un capillaire ou un essai sur banc est plus pertinent.

Si la question est « comment se comporte-t-il au repos ? », seule l'oscillation répond.

### Ce qu'aucune méthode ne remplace

La définition préalable de la question.

Un instrument sophistiqué employé sans question produit des courbes que personne n'utilise.

## 40. Annexe D — Douze vérifications avant de publier un résultat

### La liste

1. L'unité est-elle écrite, et cohérente avec le reste du document ?

2. L'instrument est-il nommé, avec son modèle ?

3. La géométrie est-elle précisée ?

4. La vitesse ou la rampe sont-elles données ?

5. La température est-elle indiquée, ainsi que sa tolérance ?

6. Le préconditionnement est-il décrit ?

7. Le nombre de répétitions est-il mentionné ?

8. La dispersion est-elle rapportée ?

9. La date de fabrication et le délai de mesure sont-ils notés ?

10. La plage de validité du modèle est-elle écrite ?

11. La conclusion reste-t-elle dans les limites des données ?

12. Une phrase de limite est-elle présente ?

### Utilisation

Cette liste s'emploie avant l'envoi d'un rapport, en cinq minutes.

Elle évite les allers-retours avec un client technique, qui sont coûteux et souvent évitables.

### Une remarque

Les points 9 à 12 sont les plus souvent oubliés, et ce sont ceux qui distinguent un rapport utilisable d'un rapport décoratif.

## 41. Note d'usage

### Ce que cette partie est

Un support de formation de deux heures quinze, accompagné d'exercices corrigés, d'un protocole et de quatre annexes.

Elle est conçue pour être lue avant la séance, puis utilisée pendant.

### Ce qu'elle n'est pas

Un manuel de rhéométrie. Les questions de mécanique des milieux continus, de correction de courbure et de traitement du glissement y sont seulement signalées.

Un catalogue de valeurs. Toutes les valeurs citées sont soit des ordres de grandeur explicitement signalés, soit des données simulées d'exercice.

### Pour quel public

Formulateurs, techniciens de laboratoire, responsables qualité, commerciaux techniques.

Chacun y trouvera un usage différent : les premiers la lecture de courbe, les deuxièmes le protocole, les troisièmes les phrases défendables.

### Comment l'employer en entreprise

Comme base d'un protocole interne de mesure, à adapter à l'instrument disponible.

Comme grille de relecture des fiches techniques reçues.

Comme support d'une réunion courte sur les conditions de mesure.

### Une limite à assumer

La formation ne remplace pas la pratique instrumentale. Un participant qui n'a jamais chargé un rhéomètre ne saura pas le faire en sortant.

Elle donne le vocabulaire et les réflexes ; la main vient avec les heures d'usage.

## 42. Annexe E — Répétabilité, reproductibilité, incertitude

### Trois mots, trois questions

La répétabilité pose la question : le même opérateur, le même instrument, le même jour, obtient-il la même valeur ?

La reproductibilité pose la question : un autre opérateur, dans un autre laboratoire, obtient-il la même valeur ?

L'incertitude pose la question : de combien la valeur affichée peut-elle s'écarter de la valeur vraie ?

Ces trois questions ne se confondent pas, et une entreprise qui n'en traite qu'une se trompe sur les deux autres.

### Ce qui affecte la répétabilité

Le préconditionnement, la présence de bulles, la position du mobile, la température locale, la durée de lecture, la façon de prélever.

Sur un gel cosmétique, une répétabilité de 5 % est considérée comme bonne dans beaucoup de laboratoires. Une répétabilité de 20 % signale un protocole insuffisant, pas nécessairement un produit variable.

### Ce qui affecte la reproductibilité

Le modèle d'instrument, la géométrie, la vitesse, les constantes internes de l'appareil, la formation de l'opérateur.

Deux laboratoires équipés d'instruments différents obtiennent souvent des valeurs différentes sur le même échantillon, sans que l'un soit en faute.

D'où l'importance des essais croisés : envoyer le même échantillon à deux laboratoires, comparer, et documenter l'écart.

### Ce qui affecte l'incertitude

Toutes les causes précédentes, plus l'étalonnage de l'appareil et la justesse de la géométrie.

Un viscosimètre dont le ressort est déréglé donne des valeurs reproductibles et fausses : le pire des cas, car rien ne le signale.

### La pratique raisonnable

Trois lectures pour la répétabilité.

Un essai croisé annuel pour la reproductibilité.

Un étalonnage selon les préconisations du fabricant pour la justesse.

### Tableau : trois niveaux

| Niveau | Question | Essai | Fréquence |
|---|---|---|---|
| Répétabilité | même opérateur | 3 lectures | chaque mesure |
| Reproductibilité | autre laboratoire | échantillon envoyé | annuelle |
| Justesse | valeur vraie | étalonnage | selon fabricant |

### Une erreur fréquente

Confondre la dispersion de mesure avec la variabilité du produit.

Un produit parfaitement homogène peut donner une dispersion de 15 % si le protocole est mauvais. Un produit hétérogène peut donner une dispersion de 15 % si le protocole est bon.

Seule la comparaison avec un témoin de référence permet de trancher.

## 43. Annexe F — Trois cas résolus

### Cas 1 : le gel qui « perd sa viscosité »

Une entreprise constate qu'un gel de xanthane passe de 18 000 à 12 000 mPa·s en trois mois, à température ambiante.

Première hypothèse : dégradation du polymère.

Vérification : mesure à J+1, J+30, J+90 sur des échantillons conservés à 4 °C, 20 °C et 40 °C.

Observation : à 4 °C, la viscosité reste stable ; à 40 °C, elle chute dès J+30.

Conclusion : la chute est thermique, pas due au vieillissement intrinsèque du polymère. Le produit doit être conservé à l'abri de la chaleur, ou la formule doit être renforcée.

Ce que ce cas enseigne : sans témoins à plusieurs températures, la conclusion aurait été fausse et la reformulation inutile.

### Cas 2 : le sérum qui « ne s'étale pas »

Un sérum présente une viscosité de 30 000 mPa·s au mobile, jugée correcte, mais les utilisateurs le trouvent difficile à étaler.

Vérification : courbe d'écoulement sur une plage étendue.

Observation : la viscosité chute peu avec le cisaillement (comportement presque newtonien) et le produit présente une adhérence élevée à faible cisaillement.

Conclusion : le problème n'est pas la valeur de viscosité mais l'absence de rhéofluidifiance. Le produit résiste à l'étalement parce que sa structure ne s'oriente pas sous cisaillement.

Ce que ce cas enseigne : une valeur correcte peut cacher un comportement inadapté.

### Cas 3 : le gel qui sédimente malgré une viscosité élevée

Une suspension de particules microniques sédimente en deux semaines, alors que la viscosité mesurée est élevée.

Vérification : mesure de la contrainte de début d'écoulement à faible cisaillement, et observation de la redistribution après agitation.

Observation : la contrainte de début d'écoulement est très faible ; le produit est visqueux en écoulement mais sans structure au repos.

Conclusion : la viscosité élevée ne suffit pas. Il faut une structure au repos, obtenue par un polymère à seuil ou par un réseau de particules.

Ce que ce cas enseigne : la suspension est une propriété de structure, pas de viscosité.

### Tableau des trois cas

| Cas | Symptôme | Mesure décisive | Conclusion |
|---|---|---|---|
| 1 | perte de viscosité | témoins à trois températures | effet thermique |
| 2 | étalement difficile | courbe d'écoulement | pas de rhéofluidifiance |
| 3 | sédimentation | seuil à faible cisaillement | pas de structure au repos |

### Un point commun

Dans les trois cas, la mesure initiale était exacte et insuffisante.

La deuxième mesure, choisie pour répondre à la question, a produit la réponse.

## 44. Annexe G — Unités : le tableau des pièges

### Les confusions les plus fréquentes

Pa·s et mPa·s : facteur 1 000.

cP et cSt : l'un est dynamique, l'autre cinématique.

Poise et Pa·s : facteur 0,1.

mPa·s et N·s/m² : équivalents.

Tour par minute et s⁻¹ : la conversion dépend de la géométrie, elle n'est pas universelle.

### Les erreurs de lecture

« 3 500 cps » sur une fiche : à lire comme 3 500 mPa·s.

« 35 poises » : à lire comme 3,5 Pa·s.

« 0,35 Pa·s » : équivalent à 350 mPa·s.

« 350 cSt » sur une huile de densité 0,9 : environ 315 mPa·s.

### Le tableau

| Écriture | Valeur en mPa·s | Piège |
|---|---|---|
| 3 500 cP | 3 500 | confondre avec cSt |
| 35 P | 35 000 | facteur 10 |
| 0,35 Pa·s | 350 | facteur 1 000 |
| 350 cSt (d = 0,9) | ≈ 315 | dépend de la densité |

### Une règle

Toute valeur de viscosité doit être écrite avec son unité complète, jamais avec un symbole ambigu.

« mPa·s » ou « Pa·s » sont préférables à « cps », « cst », « P ».

### Une vérification de cohérence

Si une valeur semble trop grande ou trop petite d'un facteur 1 000, c'est presque toujours une erreur d'unité.

Un gel cosmétique à 25 000 000 mPa·s n'existe pas : c'est une valeur de pâte dentaire très épaisse ou une erreur.

## 45. Questions ouvertes pour la suite

### Question 1

Comment déterminer expérimentalement la limite de la région viscoélastique linéaire d'un gel cosmétique, et que se passe-t-il si l'on mesure au-delà ?

Cette question relève d'une pratique instrumentale que la séance ne peut pas couvrir.

### Question 2

Dans quelle mesure le glissement aux parois peut-il être détecté sans géométrie rugueuse ?

Pistes : essais à plusieurs entrefers, comparaison de géométries, observation visuelle après mesure.

### Question 3

Comment relier une courbe d'écoulement à une perception sensorielle ?

C'est un champ de recherche à part entière : corrélation entre rhéologie et analyse sensorielle, avec panels entraînés.

### Question 4

Quelle est la validité d'un modèle de Herschel-Bulkley sur un gel qui présente plusieurs échelles de structure ?

Question ouverte : la réponse dépend du produit et de la plage.

### Question 5

Comment définir une spécification de viscosité qui soit à la fois simple et utile ?

Piste : une valeur à un cisaillement représentatif de l'usage, plus une tolérance fondée sur la répétabilité mesurée.

### Tableau des questions

| Question | Difficulté | Suite possible |
|---|---|---|
| Région linéaire | technique | pratique rhéomètre |
| Glissement | technique | essais comparatifs |
| Perception | recherche | panel sensoriel |
| Modèles multiples | théorique | étude de cas |
| Spécification | pratique | projet qualité |

## 46. Ce que les participants retiennent trois mois après

### Les trois réponses les plus fréquentes

« Je note toujours l'instrument et la température. »

« Je ne compare plus deux valeurs sans vérifier les protocoles. »

« Je dis "sur la plage mesurée" au lieu de "toujours". »

### Ce qui est oublié

Les formules des modèles, les valeurs de K et n, les noms des géométries.

Cet oubli n'est pas un échec : ces éléments se retrouvent dans les documents. Ce qui doit rester, c'est le réflexe.

### Ce qui manque souvent

La pratique régulière. Un participant qui ne mesure plus pendant six mois perd la main sur l'instrument, même s'il garde les réflexes.

D'où l'intérêt d'un exercice trimestriel simple : un gel, une courbe, un protocole, une page.

### Tableau

| Élément | Retenu | Où le retrouver |
|---|---|---|
| Réflexe des conditions | oui | pratique |
| Formules des modèles | non | documents |
| Valeurs numériques | non | documents |
| Gestes instrumentaux | partiellement | pratique régulière |

### Une remarque finale

Une formation de deux heures ne transforme pas un technicien en rhéologue.

Elle installe une exigence : ne pas citer un chiffre sans son contexte. Cette exigence, une fois installée, ne se perd pas facilement.

## 47. Conclusion de la partie

### Ce qui a été posé

Trois grandeurs et une relation.

Quatre comportements et leurs signatures.

Cinq méthodes et leurs limites.

Un protocole et quatre annexes.

### Ce qui a été refusé

Les valeurs sans conditions.

Les conclusions hors plage.

Les modèles employés comme preuves.

### Ce qui vient ensuite

Les trois polymères qui produisent ces comportements, leur chimie, leurs grades, leur sensibilité aux sels et au pH.

Puis le procédé : comment faire passer une poudre dans l'eau sans faire de grumeaux, et obtenir un gel dont la mesure soit interprétable.

Puis le comparatif : quatre gels, un électrolyte, une suspension, un plan de stabilité.

### Une phrase de clôture

La rhéologie n'est pas une discipline de spécialistes réservée aux laboratoires équipés. C'est une exigence de langage : dire ce qu'on a mesuré, comment, et jusqu'où.

Cette exigence est accessible à tous, et elle change immédiatement la qualité des échanges techniques.


## 48. Annexe H — Fiche de synthèse à distribuer

### Recto : les cinq questions à se poser

Quel comportement mon produit doit-il avoir, et à quel cisaillement ?

Quel instrument peut le mesurer dans mon laboratoire ?

Quelles conditions dois-je fixer pour que deux mesures soient comparables ?

Quelle dispersion est acceptable dans mon contexte ?

Que puis-je conclure, et qu'est-ce que je ne peux pas conclure ?

### Recto : les cinq informations minimales

Instrument et modèle.

Géométrie ou mobile.

Température et durée d'équilibrage.

Vitesse ou rampe, avec les paliers.

Nombre de répétitions et dispersion.

### Verso : les cinq phrases interdites

« La viscosité est de 4 000 mPa·s » — sans conditions.

« Ce produit est thixotrope » — sans protocole.

« Ce gel a un seuil de 12 Pa » — sans méthode.

« Ce produit est plus épais » — sans protocole commun.

« À faible cisaillement, la viscosité est… » — si le faible cisaillement n'a pas été mesuré.

### Verso : les cinq phrases recommandées

« À 20 °C, mobile LV3, 10 tr/min, trois mesures : 12 400 ± 600 mPa·s. »

« Sur la plage 1 à 100 s⁻¹, les données sont décrites par une loi de puissance, avec K = … et n = … »

« La contrainte de début d'écoulement est estimée à … Pa par la méthode …, à … °C. »

« À protocole identique, le produit A est supérieur au produit B de … %, avec une dispersion de … %. »

« Le comportement à faible cisaillement n'a pas été mesuré dans cette étude. »

### Tableau de la fiche

| Face | Contenu | Usage |
|---|---|---|
| Recto | questions et informations | avant la mesure |
| Verso | phrases interdites et recommandées | avant l'envoi |

## 49. Annexe I — Dix exercices supplémentaires corrigés

### Exercice 9

Une contrainte de 45 Pa est appliquée à un taux de 90 s⁻¹. Viscosité apparente ?

Corrigé : 0,5 Pa·s, soit 500 mPa·s.

### Exercice 10

Un gel suit une loi de puissance avec K = 20 et n = 0,3. Quelle est sa viscosité apparente à 100 s⁻¹ ?

Corrigé : η app = 20 × 100^(−0,7) ≈ 20 × 0,0398 ≈ 0,8 Pa·s.

### Exercice 11

Pour le même gel, quelle contrainte à 100 s⁻¹ ?

Corrigé : τ = 20 × 100^0,3 ≈ 20 × 3,98 ≈ 79,6 Pa. Vérification : 0,8 × 100 = 80, cohérent.

### Exercice 12

Un produit donne 12 000 mPa·s à 20 °C. On estime un facteur 2 par 10 °C. Quelle valeur attendre à 30 °C, et quelle réserve formuler ?

Corrigé : environ 6 000 mPa·s, avec la réserve qu'il s'agit d'une estimation, non d'une mesure.

### Exercice 13

Deux laboratoires mesurent 20 000 et 26 000 mPa·s sur le même échantillon. Proposer trois explications.

Corrigé : protocoles différents (mobile, vitesse), températures différentes, préconditionnement différent, instruments non étalonnés de la même façon.

### Exercice 14

Une boucle d'hystérésis est mesurée avec une rampe de 10 minutes, puis de 30 minutes. Les aires diffèrent de 40 %. Que conclure ?

Corrigé : que l'aire dépend du protocole. Aucune des deux n'est « la » valeur ; il faut fixer un programme et le conserver.

### Exercice 15

Un gel est trop fluide en application. Quel paramètre rhéologique examiner avant de changer la formule ?

Corrigé : la viscosité à faible cisaillement et la contrainte de début d'écoulement ; si elles sont trop faibles, la structure au repos est insuffisante.

### Exercice 16

Un sérum « file » au prélèvement. Quel comportement examiner ?

Corrigé : l'extensibilité et la réponse à faible cisaillement ; un produit trop élastique ou trop cohésif file.

### Exercice 17

Une suspension sédimente en une semaine. Citer deux pistes de formulation et une piste de mesure.

Corrigé : piste 1, introduire une contrainte seuil ; piste 2, réduire la taille des particules ou ajuster la densité. Mesure : suivi de sédimentation en tubes gradués et seuil à faible cisaillement.

### Exercice 18

Rédiger en une phrase un résultat complet pour une mesure à 25 °C, mobile RV4, 20 tr/min, 9 200 mPa·s, trois mesures, dispersion 300 mPa·s.

Corrigé : « À 25 °C, avec un mobile RV4 à 20 tr/min, la viscosité apparente est de 9 200 mPa·s (moyenne de trois mesures, écart-type 300 mPa·s), valeur non transposable à une autre géométrie. »

### Tableau des exercices

| Exercice | Compétence | Durée |
|---|---|---|
| 9 à 11 | calcul de loi de puissance | 10 min |
| 12 | température | 3 min |
| 13 | reproductibilité | 5 min |
| 14 | hystérésis | 5 min |
| 15 et 16 | diagnostic | 10 min |
| 17 | suspension | 5 min |
| 18 | rédaction | 5 min |


## 50. Annexe J — Modèle de rapport de mesure rhéologique

### Section 1 : objet et question

Une phrase : quel produit, quelle question, pourquoi cette mesure.

Exemple : « Gel épaississant à 1 % de gomme xanthane ; question : le lot 2409 est-il conforme au lot de référence ? »

### Section 2 : échantillon

Identification, lot, date de fabrication, date de mesure, conditions de conservation depuis la fabrication.

### Section 3 : méthode

Instrument, géométrie, température, préconditionnement, rampe, nombre de points, nombre de répétitions.

### Section 4 : résultats

Tableau des valeurs individuelles, moyenne, écart-type, coefficient de variation.

Si une courbe a été mesurée, la courbe et les valeurs de ses paramètres, avec la plage de validité.

### Section 5 : interprétation

Ce que les données disent, en restant strictement dans la plage mesurée.

Une phrase de limite.

### Section 6 : conclusion et suite

Conformité ou non, décision, et mesure suivante éventuelle.

### La longueur

Deux pages suffisent pour une mesure de contrôle.

Une étude complète en demande quatre à six.

### Ce que ce modèle évite

Les rapports qui ne contiennent que des valeurs, sans méthode ni limite.

Ce sont les plus fréquents, et les moins utilisables.

### Tableau du modèle

| Section | Contenu | Longueur |
|---|---|---|
| 1 | objet et question | 2 lignes |
| 2 | échantillon | 5 lignes |
| 3 | méthode | 10 lignes |
| 4 | résultats | tableau |
| 5 | interprétation | 5 lignes |
| 6 | conclusion | 3 lignes |

## 51. Annexe K — Trois questions à poser à un fournisseur d'instrument

### Question 1

Quelle est la plage de viscosité exploitable avec chaque géométrie, et comment l'appareil signale-t-il une mesure hors plage ?

Un fournisseur sérieux donne des plages chiffrées et explique comment l'appareil se comporte aux bornes.

### Question 2

Quelles corrections sont appliquées par le logiciel, et sont-elles désactivables ?

La réponse renseigne sur la transparence du calcul et sur la possibilité de comparer avec un autre appareil.

### Question 3

Comment l'appareil est-il étalonné, à quelle fréquence, et avec quels matériaux de référence ?

L'étalonnage est la seule garantie de justesse. Sans réponse claire, la valeur affichée n'est qu'une indication.

### Pourquoi ces trois

Parce que les trois difficultés majeures d'un laboratoire qui débute sont : mesurer hors plage, ne pas savoir ce que le logiciel calcule, et ne pas étalonner.

### Tableau

| Question | Ce qu'elle protège | Signal d'alerte |
|---|---|---|
| Plage | validité | réponse vague |
| Corrections | comparabilité | logiciel opaque |
| Étalonnage | justesse | pas de procédure |


## 52. Annexe L — Tableau récapitulatif comportement / essai / piège

### Le tableau

| Comportement soupçonné | Essai minimal | Piège principal |
|---|---|---|
| newtonien | deux vitesses très différentes | plage trop étroite |
| rhéofluidifiant | rampe de 5 à 10 paliers | conclure sur trois points |
| à seuil | faibles contraintes, temps long | glissement aux parois |
| thixotrope | montée puis descente, puis récupération | comparer des programmes différents |
| élastique dominant | balayage en amplitude | mesurer hors région linéaire |
| instable | mesures répétées à J+1, J+30 | confondre instabilité et dispersion |

### Comment employer ce tableau

En diagnostic : partir du symptôme observé, choisir la ligne, réaliser l'essai minimal.

En revue de rapport : vérifier que l'essai réalisé correspond bien au comportement affirmé.

En formation : le distribuer en début de séance et le commenter ligne par ligne.

### Ce que le tableau ne remplace pas

La connaissance du produit et de son usage.

Un comportement « compatible avec » n'est pas un diagnostic définitif : c'est une orientation qui demande confirmation.

### Une remarque de méthode

Chaque ligne de ce tableau correspond à une question différente. Poser la question avant de choisir l'essai évite de produire des données inutiles.

## 53. Annexe M — Ce que l'on peut dire en réunion, en une minute

### Le contexte

Une réunion technique dure rarement plus longtemps qu'un échange court sur chaque point. Un formulateur qui ne peut pas résumer un résultat en une minute perd l'occasion de le faire valoir.

### La structure en quatre phrases

Ce que l'on a mesuré, avec quel instrument et à quelle température.

La valeur, avec sa dispersion.

Ce que cela implique pour le produit.

Ce que cela ne dit pas.

### Exemple

« Nous avons mesuré la viscosité à 20 °C avec un mobile LV3 à 10 tr/min, trois prélèvements. »

« Moyenne 12 400 mPa·s, écart-type 600, soit environ 5 % de dispersion. »

« C'est cohérent avec le lot de référence, et suffisant pour tenir en flacon. »

« En revanche, cela ne dit rien de l'étalement : pour cela il faudrait une courbe sur une plage plus large. »

### Ce que cette structure évite

Les affirmations sans mesure.

Les chiffres sans conditions.

Les promesses que la donnée ne soutient pas.

### Tableau

| Phrase | Contenu | Erreur évitée |
|---|---|---|
| 1 | méthode | chiffre sans contexte |
| 2 | valeur et dispersion | valeur isolée |
| 3 | implication | mesure sans usage |
| 4 | limite | surpromesse |


## 54. Annexe N — Cinq lectures pour aller plus loin

### Une lecture de vocabulaire

ISO 3219-1:2021 fixe les termes et les symboles. C'est la référence à citer quand un doute existe sur un mot : « viscosité apparente », « contrainte de cisaillement », « taux de cisaillement ».

### Une lecture de méthode

ISO 3219-2:2021 expose les principes généraux de la rhéométrie rotationnelle et oscillatoire. Utile pour comprendre ce qu'un appareil fait réellement.

### Une lecture sur la thixotropie

L'article de Mewis et Wagner publié en 2009 dans *Advances in Colloid and Interface Science* reste la référence la plus citée sur la question. Il explique pourquoi la mesure de la thixotropie dépend du protocole.

### Une lecture d'introduction

L'ouvrage de Barnes, Hutton et Walters, *An Introduction to Rheology*, reste un point d'entrée accessible pour un formulaire qui veut comprendre les fondements sans entrer dans les détails mathématiques.

### Une lecture normative de terrain

ISO 2555:2018 décrit la détermination de la viscosité apparente au moyen d'un viscosimètre rotatif à un seul cylindre, ce qui correspond à l'instrument le plus répandu en atelier.

### Comment lire ces documents

Le vocabulaire et la méthode d'abord, l'article ensuite, l'ouvrage en dernier.

Lire un article de rhéologie sans le vocabulaire revient à lire une partition sans connaître les notes.

### Tableau des lectures

| Document | Niveau | Usage |
|---|---|---|
| ISO 3219-1 | base | vocabulaire |
| ISO 3219-2 | base | méthode |
| Mewis et Wagner 2009 | avancé | thixotropie |
| Barnes et al. 1989 | intermédiaire | fondements |
| ISO 2555 | base | pratique d'atelier |

## 55. Annexe O — Erreurs de vocabulaire à corriger en séance

### « La viscosité est de 4 000 »

Il manque l'unité. Il manque aussi les conditions : la phrase devrait préciser l'instrument et la température.

### « Ce gel est plus épais »

Épais est une perception. La phrase devrait dire : « à protocole identique, ce gel présente une viscosité apparente supérieure de X % ».

### « Le produit est thixotrope, il redevient épais »

La récupération perçue ne quantifie ni la vitesse ni l'ampleur. La phrase devrait renvoyer au protocole de mesure.

### « Le gel a un seuil de 15 Pa »

Sans méthode, la valeur n'est pas vérifiable. La phrase devrait indiquer le modèle employé et la plage.

### « C'est newtonien »

Sur quelle plage, à quelle température ? Un produit peut être newtonien de 10 à 100 s⁻¹ et très non newtonien en dessous.

### « La viscosité a baissé de 40 % »

Par rapport à quoi : au lot de référence, à la mesure précédente, à la spécification ? La référence doit être nommée.

### « L'instrument est faux »

L'instrument est peut-être mal étalonné, mal employé, ou employé hors plage. La phrase devrait décrire le symptôme avant d'accuser l'appareil.

### Tableau des corrections

| Formulation courante | Problème | Reformulation |
|---|---|---|
| « 4 000 » | unité absente | « 4 000 mPa·s, LV3, 10 tr/min, 20 °C » |
| « plus épais » | perception | « supérieur de X % à protocole identique » |
| « thixotrope » | non mesuré | « récupération mesurée selon protocole Y » |
| « seuil de 15 Pa » | méthode absente | « estimé à 15 Pa par modèle Z, plage … » |
| « newtonien » | plage absente | « newtonien entre 10 et 100 s⁻¹ à 20 °C » |

### Pourquoi ce dernier tableau

Parce que le vocabulaire est le premier instrument de la rigueur. Une phrase mal construite rend une mesure inutilisable, même quand la mesure est bonne.


## Références — F06 P01

### Normes

ISO 3219-1:2021. *Rhéologie — Partie 1 : Vocabulaire et symboles pour la rhéométrie rotationnelle et oscillatoire*. Organisation internationale de normalisation.

ISO 3219-2:2021. *Rhéologie — Partie 2 : Principes généraux de la rhéométrie rotationnelle et oscillatoire*. Organisation internationale de normalisation.

ISO 2555:2018. *Plastiques — Résines à l'état liquide, en émulsion ou en dispersion — Détermination de la viscosité apparente au moyen d'un viscosimètre rotatif du type à un seul cylindre*. Organisation internationale de normalisation.

### Articles et ouvrages

Mewis J., Wagner N. J., « Thixotropy », *Advances in Colloid and Interface Science*, 2009, 147–148, p. 214–227. DOI : 10.1016/j.cis.2008.09.005.

Barnes H. A., Hutton J. F., Walters K., *An Introduction to Rheology*, Elsevier, 1989.

Herschel W. H., Bulkley R., « Konsistenzmessungen von Gummi-Benzollösungen », *Kolloid-Zeitschrift*, 1926, 39, p. 291–300.

### Remarque sur les valeurs

Les valeurs de viscosité citées pour l'eau, l'éthanol, l'huile d'olive, la glycérine et le miel sont des ordres de grandeur usuels, dépendant de la température et de la qualité du produit.

Les tableaux de calcul (loi de puissance, effet de la température, effet de la concentration) sont des données simulées à but pédagogique. Ils ne constituent ni des mesures, ni des spécifications, ni des valeurs de référence.
