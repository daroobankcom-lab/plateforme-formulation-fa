# Partie 04 — HLB, rHLB, calculs et validation

## 1. Le HLB se calcule, puis se vérifie

Dans une formule d'émulsion, le HLB est souvent traité comme une étiquette : on choisit un tensioactif « HLB 10 » parce qu'un tableau le suggère, puis on fabrique. Cette démarche échoue dès que la phase grasse change, que le tensioactif est remplacé par un équivalent, ou que le mélange ne correspond pas à la valeur visée. La partie 01 a présenté l'échelle HLB et le rHLB comme des repères. Cette partie fait le travail inverse : elle montre comment calculer un HLB de mélange, comment dimensionner une fraction de tensioactif, et comment vérifier par un essai que le calcul correspond à la réalité de l'émulsion.

Le raisonnement suit trois étapes. La première est un calcul sur les masses de matière active. La deuxième est une vérification par une série d'essais construite pour isoler la variable HLB. La troisième est une décision écrite, qui accepte ou rejette la valeur calculée. Chaque étape produit un nombre, une unité et une trace.

**Point de départ.** Un calcul de HLB n'a de sens que pour un système défini : une phase grasse précise, une eau précise, un procédé précis, un type d'émulsion visé. Sans ces quatre données, le nombre obtenu n'est qu'une moyenne sans objet.

## 2. Rappel : l'échelle de Griffin et sa formule

En 1949, Griffin a proposé une échelle de classement des tensioactifs non ioniques fondée sur le rapport entre partie hydrophile et partie lipophile de la molécule [1]. Pour les esters de polyols, Griffin a aussi proposé la formule :

**HLB = 20 × Mh ÷ M**

où Mh est la masse molaire de la partie hydrophile et M la masse molaire totale de la molécule. Une molécule dont la partie hydrophile représente la moitié de la masse obtient HLB = 10. Une molécule presque entièrement hydrophile tend vers 20.

La formule est utile pour un ordre de grandeur. Elle ne décrit ni la ramification, ni la nature de la liaison, ni les impuretés de fabrication. Deux produits de même HLB calculé peuvent donner des émulsions différentes.

**Règle de lecture.** Le HLB d'un tensioactif est une propriété de la molécule, indépendante de la formule où on l'utilise. Il ne dépend pas de la quantité employée ni de la phase grasse. C'est le rHLB, défini plus loin, qui dépend de l'huile.

## 3. La méthode de Davies : contributions de groupes

En 1957, Davies a proposé une méthode fondée sur des contributions de groupes chimiques : le HLB est égal à 7 plus la somme des contributions des groupes hydrophiles, moins la somme des contributions des groupes lipophiles [2]. La méthode permet d'estimer le HLB d'un tensioactif dont la fiche est absente, à partir de sa structure.

Les valeurs de contribution tabulées doivent être lues dans la publication originale ou dans une compilation vérifiée, et non reconstituées de mémoire. Dans cette partie, la méthode est présentée pour sa logique, pas pour ses nombres. Un calcul de Davies sert à décider s'il faut demander la fiche fournisseur, pas à remplacer la fiche.

**Ce qu'il faut retenir.** Les méthodes de calcul à partir de la structure donnent une estimation. La valeur fournisseur, mesurée ou déclarée sur un lot précis, est la référence. Si les deux diffèrent de plus de deux ou trois unités, la fiche doit être vérifiée avant tout calcul de mélange.

## 4. Pourquoi un HLB ne suffit pas

Le HLB décrit le tensioactif. Il ne décrit ni la quantité, ni la phase grasse, ni le procédé. Trois raisons expliquent qu'un bon calcul de HLB puisse donner une émulsion instable.

La première raison est la **quantité**. Un tensioactif de HLB parfait, utilisé en dose insuffisante, ne couvre pas assez de surface. La partie 03 a montré que la surface dépend de la fraction de phase dispersée et de la taille des gouttes ; le HLB ne compense pas un manque de tensioactif.

La deuxième raison est la **phase grasse**. Le rHLB d'une huile dépend de sa polarité, de sa structure et de sa cristallinité. Deux huiles à même apparence peuvent demander des HLB très différents.

La troisième raison est le **procédé**. Un mélange correctement calculé mais mal dispersé, ou refroidi trop vite, peut donner une structure différente de celle attendue. Un ordre d'addition inversé peut déplacer la stabilité sans changer une seule masse.

**Conséquence.** Le calcul de HLB est nécessaire, mais il ouvre une hypothèse. Cette hypothèse se valide par un essai avec variable unique, décrit dans la suite.

## 5. Le HLB d'un mélange : moyenne pondérée sur la matière active

Pour un mélange de deux tensioactifs A et B, le HLB du mélange est la moyenne pondérée par les masses de matière active :

**HLB_mélange = (m_A × HLB_A + m_B × HLB_B) ÷ (m_A + m_B)**

Les masses m_A et m_B sont des masses de matière active, pas des masses de produit commercial. Un produit à 70 % d'actif contient 0,7 g d'actif pour 1 g de produit. Si l'on pèse le produit brut dans la pondération, le HLB du mélange est faussé.

**Pourquoi une moyenne pondérée par la masse.** Le HLB est une moyenne des contributions moléculaires au comportement de l'interface. Dans une première approximation, chaque molécule contribue en proportion du nombre de molécules, donc de la masse divisée par la masse molaire. La pondération par la masse est une approximation acceptable quand les masses molaires des deux tensioactifs sont voisines. Quand elles diffèrent beaucoup, une pondération molaire est plus juste, et le calcul doit l'indiquer.

**Règle de travail.** Calculer en masse d'actif, indiquer la pondération utilisée, et vérifier le résultat par un essai avant de le considérer comme un HLB opérationnel.

## 6. Exemple pas à pas : deux tensioactifs

Un mélange contient 3,0 g de tensioactif A (HLB 15,0) et 2,0 g de tensioactif B (HLB 5,0), tous deux en matière active.

- Masse totale d'actif : 3,0 + 2,0 = 5,0 g.
- Contribution de A : 3,0 × 15,0 = 45,0.
- Contribution de B : 2,0 × 5,0 = 10,0.
- Somme : 45,0 + 10,0 = 55,0.
- HLB du mélange : 55,0 ÷ 5,0 = **11,0**.

Le résultat est attendu : le mélange est plus proche de A que de B, parce que A est présent en plus grande masse. Une erreur fréquente consiste à faire la moyenne simple (15,0 + 5,0) ÷ 2 = 10,0, qui ignore les masses. L'écart de une unité est déjà suffisant pour changer le régime d'une formule sensible.

**Vérification.** Le HLB du mélange doit être compris entre le HLB le plus bas et le plus haut. Si le résultat sort de cet intervalle, le calcul contient une erreur de signe, de masse ou d'unité.

## 7. Trois tensioactifs ou plus

Le même principe s'étend à n tensioactifs :

**HLB_mélange = Σ(m_i × HLB_i) ÷ Σ m_i**

Exemple : 2,0 g d'un tensioactif à HLB 14, 1,5 g à HLB 9 et 0,5 g à HLB 4 (tous en matière active).

- Somme des contributions : 2,0 × 14 = 28,0 ; 1,5 × 9 = 13,5 ; 0,5 × 4 = 2,0. Total : 43,5.
- Masse totale : 2,0 + 1,5 + 0,5 = 4,0 g.
- HLB du mélange : 43,5 ÷ 4,0 = **10,9**.

Cet exemple montre qu'un troisième composant ne change pas la méthode, mais il change la sensibilité. Chaque composant qui entre dans un mélange ajoute une source d'erreur : une erreur de pesée de 0,1 g sur le composant à HLB 14 porte la masse d'actif à 2,1 g ; le HLB passe alors à 44,9 ÷ 4,1 = 10,95, soit un déplacement d'environ 0,07 unité. Dans un mélange de masse totale plus faible, le même écart pèse davantage. Plus le mélange a de composants, plus le contrôle des pesées est déterminant.

## 8. Ce que la moyenne ne dit pas

Une moyenne de HLB est une grandeur d'ensemble. Elle ne dit pas comment les tensioactifs se répartissent entre la surface des gouttes, la phase continue et les micelles. Deux mélanges de même HLB calculé peuvent avoir une répartition différente, et donc une stabilité différente.

Un exemple illustre le point. Un mélange 50/50 de deux tensioactifs très proches en structure donne un comportement homogène. Un mélange de même HLB mais formé d'un composant très hydrosoluble et d'un composant très liposoluble peut donner une répartition inégale : une partie de la surface est couverte par le premier, une autre par le second, avec des tensions interfaciales différentes. La moyenne reste la même, la structure ne l'est pas.

**Conclusion.** La moyenne pondérée est le point de départ. Elle doit être confirmée par un balayage expérimental, surtout quand les tensioactifs ont des structures très différentes.

## 9. Résoudre une fraction pour un rHLB cible

Le problème inverse est plus fréquent. On connaît le rHLB de la phase grasse, on dispose de deux tensioactifs, et l'on cherche la fraction de chacun qui donne le HLB visé. Avec deux composants A et B, et une fraction x d'actif de A dans le total :

**HLB_cible = x × HLB_A + (1 − x) × HLB_B**

d'où :

**x = (HLB_cible − HLB_B) ÷ (HLB_A − HLB_B)**

**Exemple.** Une phase grasse demande rHLB = 10. On dispose de A (HLB 14) et de B (HLB 4).

- x = (10 − 4) ÷ (14 − 4) = 6 ÷ 10 = 0,60.
- Fraction de A : 60 % de l'actif total ; fraction de B : 40 %.
- Vérification : 0,60 × 14 + 0,40 × 4 = 8,4 + 1,6 = 10,0.

Ce résultat est cohérent avec l'exemple de la partie 01. Les masses finales se déduisent du total d'actif visé : pour 10 g d'actif, 6,0 g de A et 4,0 g de B.

**Condition de validité.** La fraction x doit être comprise entre 0 et 1. Si le rHLB cible est en dehors de l'intervalle [HLB_B ; HLB_A], aucun mélange de ces deux composants ne l'atteint : il faut un troisième composant ou un autre choix.

## 10. Passer de la matière active au produit commercial

Les fiches fournisseurs donnent souvent une teneur en matière active. Un tensioactif vendu à 70 % d'actif ne fournit que 0,70 g de matière active pour 1,00 g de produit. Le calcul doit donc être fait sur l'actif, puis reconverti en produit à peser.

**Formule.** Masse de produit = masse d'actif visée ÷ teneur en actif.

**Exemple.** Pour 6,0 g d'actif de A dont la teneur est 70 %, la pesée du produit est 6,0 ÷ 0,70 = 8,6 g. Pour 4,0 g d'actif de B à 50 %, la pesée est 4,0 ÷ 0,50 = 8,0 g. La formule finale contient donc 8,6 + 8,0 = 16,6 g de produits bruts pour 10,0 g d'actif total.

**Erreur fréquente.** Peser 10 g de produit de chaque composant, en pensant avoir des masses égales d'actif. Dans l'exemple, cela donne 7,0 g d'actif de A et 5,0 g de B, soit une fraction x de 0,58 au lieu de 0,60, et un HLB de 9,8 au lieu de 10,0 (98 + 20 = 118 ; 118 ÷ 12 = 9,8). L'écart semble faible, mais il déplace la formule vers un autre comportement.

## 11. rHLB d'une phase grasse

Une phase grasse qui contient plusieurs corps gras a un rHLB calculé comme moyenne pondérée des rHLB de chaque corps gras, par leur masse :

**rHLB_phase = Σ(m_i × rHLB_i) ÷ Σ m_i**

**Exemple (valeurs d'exemple).** 30 g d'une huile à rHLB 10 et 10 g d'une cire à rHLB 14.

- Somme : 30 × 10 = 300 ; 10 × 14 = 140. Total : 440.
- Masse : 40 g.
- rHLB de la phase : 440 ÷ 40 = **11,0**.

Cette méthode est une approximation. Les rHLB des corps gras sont des valeurs de référence, établies sur des huiles données, et leur mélange n'a pas toujours un comportement additif. Pour une formule réelle, le rHLB de la phase grasse doit être vérifié par un balayage, comme on le verra plus loin.

## 12. Où trouver les valeurs de référence

Les rHLB et les HLB se trouvent dans trois sources, de fiabilité croissante.

**Les tables publiées.** Elles donnent des ordres de grandeur, souvent pour des huiles et des tensioactifs génériques. Elles sont utiles pour démarrer un calcul, pas pour fixer une formule.

**Les fiches fournisseurs.** Elles donnent le HLB déclaré du tensioactif, sa teneur en actif, sa forme physique et ses conditions d'usage. Ce sont les données à utiliser, avec leur date et leur numéro de lot.

**Les essais internes.** Un balayage sur la phase grasse réelle fournit le rHLB effectif de la formule. C'est la seule source qui tient compte de tout le système, y compris le procédé.

**Règle.** Une valeur de rHLB tirée d'une table est notée comme « indicative » dans la fiche. Elle devient une valeur de travail seulement après un essai sur la phase grasse de la formule.

## 13. Un tableau de synthèse pour le calcul

Le tableau suivant résume la démarche de calcul. Il sert de feuille de travail.

| Étape | Donnée | Unité | Source |
|---|---|---|---|
| 1 | HLB de chaque tensioactif | sans unité | fiche fournisseur |
| 2 | Teneur en actif de chaque produit | % | fiche ou CoA |
| 3 | Masse d'actif visée par composant | g | cahier des charges |
| 4 | HLB du mélange | sans unité | moyenne pondérée (section 5) |
| 5 | rHLB de la phase grasse | sans unité | moyenne pondérée (section 11) |
| 6 | Écart entre mélange et rHLB | unités | calcul |
| 7 | Masse de produit à peser | g | actif ÷ teneur |

**Seuil d'action.** Un écart supérieur à une demi-unité entre HLB du mélange et rHLB de la phase grasse justifie un balayage avant toute fabrication. Un écart inférieur peut être accepté si le balayage confirme la stabilité.

---

**Références de la section.**
[1] Griffin WC, *J. Soc. Cosmet. Chem.* 1949, 1 : 311–326 (confirmé).
[2] Davies JT, 1957 (publication originale : pages à vérifier avant diffusion ; méthode de contributions de groupes).

## 14. Le balayage HLB : une variable à la fois

Le balayage HLB est l'essai qui transforme un calcul en décision. Son principe est simple : fabriquer une série d'émulsions qui ne diffèrent que par le HLB du mélange de tensioactifs, tout le reste étant identique. Toute différence de comportement peut alors être attribuée au HLB.

La contrainte est de garder constants la phase grasse, la phase aqueuse, la fraction de phase φ, la quantité totale de tensioactif en matière active, l'ordre d'addition, la température, la vitesse et la durée de cisaillement. Si l'un de ces paramètres varie avec le HLB, le balayage ne répond plus à la question posée.

**Schéma de la série.** On choisit cinq mélanges dont le HLB calculé varie par pas de 1 unité, centrés sur le rHLB estimé : par exemple rHLB − 2, rHLB − 1, rHLB, rHLB + 1, rHLB + 2. Pour chaque mélange, on prépare trois répétitions.

## 15. Construire la série pas à pas

**Étape 1. Fixer le total.** Choisir la masse totale d'émulsion (par exemple 100 g) et la fraction de phase φ visée. Calculer les masses de phase grasse, de phase aqueuse et de tensioactif total en matière active.

**Étape 2. Calculer les fractions.** Pour chaque HLB cible, calculer la fraction x de A dans l'actif total avec la formule de la section 9. Un tableau à cinq lignes suffit.

**Étape 3. Convertir en produit.** Pour chaque ligne, convertir la masse d'actif de A et de B en masse de produit brut, en utilisant les teneurs en actif (section 10).

**Étape 4. Préparer les lots.** Préparer les cinq lots dans le même ordre, avec la même phase grasse fondue à la même température, la même eau à la même température, et le même équipement de cisaillement.

**Étape 5. Mesurer.** Pour chaque lot, enregistrer la masse réelle pesée, le temps de cisaillement, la température finale, puis les observations (section 17) à 24 heures et à sept jours.

**Piège.** Les pertes au transfert ne sont pas négligeables avec des tensioactifs visqueux. Peser le récipient vide et plein, et noter la masse réellement transférée, évite de comparer des formules qui n'ont pas la même composition.

## 16. Le plan d'essai et les répétitions

Un balayage avec une seule répétition ne distingue pas une vraie tendance d'un accident de préparation. Trois répétitions par point, préparées sur des journées différentes si possible, donnent une estimation de la dispersion.

**Ordre de fabrication.** Les lots ne doivent pas être fabriqués dans l'ordre croissant de HLB uniquement : une dérive de l'équipement ou de la température ambiante se confondrait alors avec la tendance. Un ordre aléatoire, ou alterné, rend la dérive visible.

**Témoin.** Ajouter une formule témoin de référence, dont le comportement est connu, préparée avec le même lot de phase grasse. Si le témoin change, le balayage est invalide, quel que soit son résultat.

**Nombre de points.** Cinq points avec trois répétitions font quinze lots. C'est le minimum utile. Un balayage plus fin, par exemple tous les demi-points, se justifie quand le premier balayage montre un maximum net.

## 17. Lire les observations

Quatre observations suffisent à lire la plupart des balayages.

**Volume de phase séparée.** Après centrifugation d'essai ou après un temps de repos défini, mesurer le volume de liquide qui s'est séparé. Une valeur faible et stable indique un système bien tenu.

**Taille de goutte.** Une estimation par microscopie, avec une échelle calibrée, suffit pour comparer les lots. Des gouttes fines et homogènes sont un signe favorable ; des gouttes qui grossissent d'un lot à l'autre indiquent une coalescence ou un mûrissement.

**Aspect.** Noter la présence de grumeaux, de granulés, de couche d'huile en surface, ou d'une phase aqueuse au fond. L'aspect doit être noté avec un vocabulaire fixe, décrit dans la fiche de contrôle.

**Viscosité.** Une viscosité mesurée à deux vitesses de cisaillement, à température fixe, donne une information que l'aspect ne donne pas. Une viscosité qui chute brutalement avec le temps est souvent un signe de rupture de structure.

**Lecture.** Le HLB optimal n'est pas toujours le point où toutes les observations sont au maximum. Il est le point où le comportement est robuste : un petit changement de HLB ne change pas beaucoup la stabilité.

## 18. Maximum net ou plateau

Deux formes de courbe sont fréquentes. Dans la première, la stabilité passe par un maximum net à un HLB donné, et chute des deux côtés. Le HLB optimal est alors bien défini, et le rHLB effectif est proche de ce maximum.

Dans la seconde, la stabilité reste à peu près constante sur une plage de HLB, puis chute en dehors de cette plage. Le HLB optimal n'est pas un point, mais une plage. Une formule prise au centre de la plage est plus robuste qu'une formule prise au bord.

**Conséquence pratique.** Le choix du HLB de travail doit tenir compte de la forme de la courbe. Un maximum net impose une précision de dosage élevée ; un plateau tolère une tolérance plus large. Cette information se consigne dans le rapport de balayage.

## 19. Le rapport de balayage

Le rapport de balayage est le document qui conclut l'essai. Il contient les éléments suivants :

- l'identification de la formule, de la phase grasse (lot, fournisseur), des tensioactifs (lot, teneur en actif) ;
- le tableau des HLB calculés, des fractions x et des masses de produit pesées ;
- les conditions de fabrication : température, ordre d'addition, cisaillement, durée ;
- les observations à 24 heures et à sept jours pour chaque lot et chaque répétition ;
- la courbe de stabilité, ou au minimum un tableau des volumes séparés en fonction du HLB ;
- la conclusion : HLB retenu, plage acceptable, limite de robustesse ;
- les écarts constatés, avec leur explication ou leur statut ouvert.

**Critère de qualité.** Un rapport qui ne contient pas le témoin, ou qui ne donne pas les masses réellement pesées, ne peut pas servir de base à une décision de fabrication.

## 20. Critères d'acceptation

Un HLB de travail est accepté quand trois critères sont remplis simultanément.

**Critère 1 : stabilité.** Le volume de phase séparée à sept jours est inférieur à la limite fixée par la fiche de contrôle, sur les trois répétitions.

**Critère 2 : reproductibilité.** L'écart entre répétitions d'un même point reste inférieur à la variation entre points voisins. Sinon, le balayage ne distingue pas les HLB.

**Critère 3 : robustesse.** Une variation de ± 0,5 unité de HLB autour du point retenu ne fait pas sortir l'émulsion des limites de stabilité.

Si l'un des trois critères n'est pas rempli, le HLB retenu est provisoire. Il faut alors soit élargir la série, soit revoir le choix des tensioactifs.

## 21. Pourquoi le balayage ne suffit pas à lui seul

Le balayage répond à une question précise : parmi les HLB testés, lequel donne la meilleure stabilité pour cette phase grasse, à ce φ, avec ce procédé. Il ne répond pas à d'autres questions.

Il ne dit pas si la formule est sûre pour la peau, ni si les tensioactifs choisis sont compatibles avec les actifs (compatibilités des matières premières, partie 02 ; effets du procédé, partie 05). Il ne dit pas si le résultat se maintient à 40 °C pendant trois mois, ce qui relève d'un essai de stabilité accélérée. Il ne dit pas si la texture est celle attendue, ce qui relève d'une évaluation sensorielle.

**Règle.** Un balayage HLB est un essai de classement, pas une validation complète. Sa conclusion doit être reprise dans le dossier de formule, avec les autres essais.

## 22. Lire une fiche fournisseur pour le calcul

Une fiche fournisseur de tensioactif contient les informations nécessaires au calcul. Quatre champs sont essentiels.

**HLB déclaré.** Valeur donnée par le fournisseur, souvent avec une tolérance. Elle doit être comparée à celle d'un autre fournisseur si le produit a un équivalent. Un écart notable entre fiches pour un même nom commercial est un signal d'alerte, à traiter avant tout calcul.

**Teneur en matière active.** Pourcentage de substance active dans le produit livré. Sans cette valeur, le calcul sur l'actif est impossible.

**Forme physique.** Liquide, pâte, poudre, solution aqueuse. La forme détermine la facilité de pesée et la température de fusion ou de dissolution, qui touchent le procédé.

**Compatibilités et conditions d'usage.** Sensibilité aux électrolytes, au pH, à la température, aux conservateurs. Ces informations conditionnent le choix du mélange, pas seulement sa valeur de HLB.

**Règle.** Une fiche sans teneur en actif ni HLB déclaré ne doit pas entrer dans un calcul de formule. Elle est à compléter auprès du fournisseur.

## 23. Trois démarches de formulation

Trois démarches sont couramment utilisées pour choisir un système tensioactif. Elles ne s'excluent pas.

**Démarche par le rHLB.** On calcule le rHLB de la phase grasse, on choisit des tensioactifs dont le mélange atteint cette valeur, puis on valide par balayage. C'est la démarche décrite dans cette partie. Elle est rapide, mais elle suppose que le rHLB de la table est proche de la réalité.

**Démarche par essai.** On fabrique directement plusieurs formules avec des tensioactifs différents, à dose fixe, et on compare. Elle ne suppose rien sur le rHLB, mais elle est coûteuse et ne dit pas pourquoi une formule marche.

**Démarche par structure.** On choisit les tensioactifs selon leur famille chimique et leur comportement connu, puis on ajuste la dose. Elle est utile quand l'expérience de la famille est forte, mais elle dépend fortement de la source.

**Recommandation.** Partir du rHLB pour réduire l'espace de recherche, valider par balayage, et consigner la démarche choisie dans le dossier. Une formule dont on ne sait pas dire comment elle a été choisie est difficile à reproduire.

## 24. Erreurs fréquentes en calcul de HLB

Six erreurs reviennent souvent.

**Erreur 1 : moyenne simple.** Faire la moyenne des HLB sans pondérer par les masses. Le résultat est faux dès que les masses sont inégales.

**Erreur 2 : produit au lieu d'actif.** Pondérer par les masses de produit brut. Un produit à 50 % d'actif fausse la pondération de moitié.

**Erreur 3 : HLB de l'émulsion.** Attribuer un HLB à l'émulsion finie. Le HLB est une propriété du tensioactif, le rHLB une propriété de la phase grasse, et l'émulsion est le résultat de la combinaison.

**Erreur 4 : rHLB d'une table appliqué à une huile différente.** Une table indique un rHLB pour une huile de référence. Une huile de même nom commercial peut avoir une composition différente.

**Erreur 5 : balayage sans témoin.** Conclure sur un HLB sans formule témoin. Une dérive de lot ou de température peut produire une tendance trompeuse.

**Erreur 6 : confondre plateau et maximum.** Choisir le point central d'un plateau comme s'il s'agissait d'un maximum, ou l'inverse. La robustesse n'est pas la même.

## 25. Un exemple complet de décision

Une phase grasse de rHLB estimé 10,0 est associée à deux tensioactifs : A (HLB 14,0 ; teneur 70 %) et B (HLB 4,0 ; teneur 50 %). Le total visé est de 10,0 g d'actif, dans une émulsion de 100 g.

- Fractions : x = (10 − 4) ÷ (14 − 4) = 0,60, soit 6,0 g d'actif de A et 4,0 g de B.
- Pesées : 6,0 ÷ 0,70 = 8,6 g de produit A ; 4,0 ÷ 0,50 = 8,0 g de produit B.
- Balayage : cinq points, de HLB 8 à 12, trois répétitions chacun.
- Résultat hypothétique : stabilité maximale à HLB 10,5, au sein d'une zone de bonne stabilité comprise entre 9,5 et 11,0.
- Décision : retenir HLB 10,0, à l'intérieur de la plage et proche du maximum, sous réserve de l'essai de robustesse à ± 0,5.

Ce cas montre qu'une valeur calculée n'est une décision qu'après le balayage. Il montre aussi que la décision porte sur une plage, pas sur un nombre.


## 26. Le HLB dans l'histoire : de Bancroft à l'échelle de Griffin

Le HLB ne sort pas de nulle part. Au début du vingtième siècle, Bancroft a formulé une règle empirique : la phase dans laquelle un émulsifiant est le plus soluble tend à devenir la phase continue. Cette règle, associée au nom de Bancroft (date de publication à vérifier avant diffusion), explique le sens de l'inversion mais ne donne pas de nombre. Son application reste qualitative.

En 1949, Griffin a transformé cette intuition en échelle graduée, fondée sur la proportion des parties hydrophile et lipophile d'une molécule. C'est le passage du qualitatif au quantitatif qui rend possible un calcul de mélange. En 1957, Davies a proposé la méthode des contributions de groupes, qui permet d'estimer un HLB sans mesure directe. Ces trois étapes montrent une même évolution : le HLB est devenu un outil de calcul, à condition de le manier avec ses limites.

**Pour le praticien.** L'histoire du HLB rappelle qu'il s'agit d'un classement empirique. Il n'a pas la rigueur d'une constante physique. Il sert à orienter le choix, pas à le fermer.

## 27. Les limites de l'échelle HLB

L'échelle HLB présente cinq limites qu'il faut connaître avant tout calcul.

**Limite 1 : elle vaut surtout pour les tensioactifs non ioniques.** Les tensioactifs ioniques (anioniques, cationiques, amphotères) ont des comportements dépendant du pH, de la force ionique et de la nature du contre-ion. Un HLB calculé pour un ester de polyol n'est pas directement transposable à un sulfate.

**Limite 2 : elle ignore la température.** Pour les tensioactifs polyéthoxylés, l'hydratation des chaînes diminue quand la température monte. Un système dont le HLB est adapté à 25 °C peut devenir plus lipophile à 45 °C, et inverser sa phase continue.

**Limite 3 : elle ignore la phase grasse.** Le HLB d'un tensioactif ne dit rien de la phase grasse qu'il doit stabiliser. C'est le rHLB qui relie les deux.

**Limite 4 : elle ignore la géométrie de la molécule.** Deux molécules de même HLB, l'une à chaîne linéaire, l'autre ramifiée, n'empilent pas de la même façon à l'interface. L'empilement détermine la courbure de l'interface, et donc le type d'émulsion.

**Limite 5 : elle ne dit rien de la cinétique.** Un HLB favorable n'assure pas une stabilité sur des mois si la couche interfaciale se dégrade ou si la taille des gouttes évolue.

**Conséquence.** Le HLB est une aide au choix, dont la validité doit être vérifiée par l'essai. Un calcul bien fait ne dispense pas du balayage.

## 28. Le rHLB en profondeur : pourquoi une huile en demande un

Le rHLB d'une phase grasse est la valeur de HLB d'un tensioactif ou d'un mélange qui stabilise au mieux cette phase en émulsion O/W. Cette définition contient deux idées importantes.

La première idée est que le rHLB est une propriété de la phase grasse, pas du tensioactif. Une huile polaire, comme certains esters, s'accommode d'un tensioactif plus hydrophile. Une huile apolaire, comme une huile minérale, demande un tensioactif plus lipophile pour que l'interface se forme sans effondrement.

La seconde idée est que le rHLB dépend du type d'émulsion visé. Un rHLB pour une O/W n'est pas le même que pour une W/O. Les repères de la partie 01 valent pour la préparation d'émulsions O/W ; une formule W/O demande un calcul distinct.

**Règle de travail.** Toujours écrire le type d'émulsion visé à côté de la valeur de rHLB. Une valeur de rHLB sans type d'émulsion est incomplète.

## 29. Mesurer le rHLB d'une phase grasse

Il n'existe pas de mesure directe universelle du rHLB. On l'estime par balayage, comme décrit en sections 14 à 18. Une méthode complémentaire, plus rapide, consiste à observer la stabilité d'émulsions simples faites avec un seul tensioactif de HLB connu, à différentes valeurs, puis à identifier la zone où la stabilité est maximale.

**Protocole simplifié.**
1. Choisir une série de tensioactifs de HLB connus, couvrant une plage de 6 à 16 unités.
2. Préparer une émulsion O/W avec chaque tensioactif, à dose et φ constants.
3. Observer la stabilité à 24 heures et à sept jours.
4. Tracer la stabilité en fonction du HLB.
5. Lire la zone de stabilité maximale. Son centre donne une estimation du rHLB.

**Limite.** Cette méthode ne tient pas compte de la combinaison de tensioactifs. Elle sert à situer le rHLB ; le balayage par mélange affine ensuite la valeur.

## 30. Choisir entre un tensioactif unique et un mélange

Un tensioactif unique est simple à doser et à décrire. Il est pourtant rarement suffisant. Un mélange de deux tensioactifs de HLB différents élargit la zone de stabilité, parce que chaque composant couvre une partie de la plage de rHLB.

Le mélange présente aussi un risque : la répartition des composants à l'interface n'est pas forcément celle de la composition globale. Un composant plus lipophile peut être préférentiellement adsorbé, laissant l'autre en phase aqueuse. Pour cette raison, un mélange doit être validé par balayage, et pas seulement calculé.

**Critère de choix.**
- Tensioactif unique : suffisant si le rHLB de la phase grasse est proche du HLB disponible, et si la formule tolère une plage étroite.
- Mélange : préférable si le rHLB se situe entre deux tensioactifs disponibles, ou si la robustesse est recherchée.

## 31. Le rôle des alcools gras associés

Certaines formules utilisent des alcools gras, comme l'alcool cétéarylique, en association avec un tensioactif. L'alcool ne joue pas seul le rôle d'émulsifiant : il s'insère entre les molécules de tensioactif, modifie la courbure de l'interface et contribue à la structure de la phase continue.

Cette association change le rHLB apparent du système. Le calcul par moyenne pondérée ne suffit alors plus, car l'alcool n'a pas de HLB utilisable dans l'échelle de Griffin pour cet usage. Il faut considérer le système tensioactif-alcool comme un ensemble, validé par balayage.

**Règle.** Quand un alcool gras est présent en quantité notable, le HLB calculé des seuls tensioactifs doit être indiqué comme « partiel », et la validation doit porter sur le système complet.

## 32. Comparer trois formules : une étude chiffrée

Trois formules O/W, notées F1, F2 et F3, ont la même phase grasse (rHLB estimé de 10,0) et le même total de tensioactif (3,0 g d'actif, pour 100 g d'émulsion). Elles ne diffèrent que par la fraction x de tensioactif A (HLB 14,0 ; actif 70 %) dans le mélange avec B (HLB 4,0 ; actif 50 %).

**Calculs.** HLB = x × 14,0 + (1 − x) × 4,0.
- F1 (x = 0,40) : 0,40 × 14,0 + 0,60 × 4,0 = 5,6 + 2,4 = **8,0** ; écart au rHLB : −2,0.
- F2 (x = 0,60) : 0,60 × 14,0 + 0,40 × 4,0 = 8,4 + 1,6 = **10,0** ; écart : 0,0.
- F3 (x = 0,75) : 0,75 × 14,0 + 0,25 × 4,0 = 10,5 + 1,0 = **11,5** ; écart : +1,5.

| Formule | Fraction x de A | HLB du mélange | Écart au rHLB | Séparation à 7 jours (exemple) |
|---|---|---|---|---|
| F1 | 0,40 | 8,0 | −2,0 | 2,0 mL |
| F2 | 0,60 | 10,0 | 0,0 | 0,3 mL |
| F3 | 0,75 | 11,5 | +1,5 | 1,1 mL |

**Lecture.** F2, dont le HLB coïncide avec le rHLB, est la plus stable. F1 et F3 s'écartent du rHLB dans des directions opposées, et chacune se sépare davantage. La courbe de stabilité est donc centrée sur F2, ce qui confirme que la moyenne pondérée et le rHLB sont cohérents ici.

**Précaution.** Ces valeurs de séparation sont des exemples pédagogiques. Un cas réel doit être établi sur des données mesurées, avec répétitions.

## 33. Le HLB et les actifs

Une formule O/W contient souvent des actifs : extraits, vitamines, acides, sels. Ces ingrédients peuvent modifier le comportement du système tensioactif. Un acide qui abaisse le pH peut rendre un tensioactif anionique moins efficace ; un sel peut changer la dissociation d'un tensioactif ionique.

Le calcul de HLB doit donc être refait, ou au moins vérifié, quand la formule contient des ingrédients ionisables ou capables de se lier aux tensioactifs. La partie 02 a traité la compatibilité des matières premières ; la présente partie se concentre sur la somme des contributions tensioactives.

**Règle de vérification.** Après ajout d'un actif ionisable, refaire le balayage sur un lot pilote, et non seulement recalculer le HLB.

## 34. Erreurs de vocabulaire qui faussent un calcul

Trois confusions de vocabulaire conduisent à des erreurs de calcul.

**HLB et rHLB.** Le HLB est une propriété du tensioactif ; le rHLB est une propriété de la phase grasse. Écrire « le HLB de l'huile » conduit à chercher un tensioactif dans le mauvais sens.

**Actif et produit.** Une teneur en actif de 70 % fait passer la pesée de 1,00 g d'actif à 1,43 g de produit, soit une hausse de 43 %. Écrire « 6 g de tensioactif » sans préciser s'il s'agit d'actif ou de produit est ambigu.

**Fraction et pourcentage.** La fraction x (entre 0 et 1) n'est pas le pourcentage (entre 0 et 100). Une valeur x = 60 est impossible ; une valeur de 60 % doit être convertie en 0,60 pour le calcul.

**Conseil.** Dans les feuilles de calcul, nommer les colonnes avec leur unité : « masse d'actif (g) », « teneur (fraction) », « HLB (sans unité) ».

## 35. Calcul sur une formule à trois tensioactifs

Une formule industrielle combine souvent trois tensioactifs : un émulsifiant principal, un co-émulsifiant et un tensioactif de confort. Chacun a une fonction. Le calcul de HLB reste une moyenne pondérée, mais le rôle de chaque composant doit être noté.

**Exemple (valeurs d'exemple).** Émulsifiant principal A : 2,0 g d'actif, HLB 14,0. Co-émulsifiant B : 1,0 g d'actif, HLB 6,0. Tensioactif de confort C : 0,5 g d'actif, HLB 12,0.

- Total d'actif : 3,5 g.
- Somme : 2,0 × 14,0 = 28,0 ; 1,0 × 6,0 = 6,0 ; 0,5 × 12,0 = 6,0. Total : 40,0.
- HLB du mélange : 40,0 ÷ 3,5 = 11,4.

Le tensioactif de confort C a un HLB proche de A ; il ne change guère le résultat. Son rôle n'est pas le HLB, mais la sensation. Le calcul montre qu'un ajout peut être presque neutre pour le HLB et pourtant changer la formule.

**Vérification.** Le HLB du mélange doit être compris entre le plus bas et le plus haut des HLB des composants. Ici 11,4 est bien compris entre 6,0 et 14,0.

## 36. Plan de travail : de la fiche au dossier

Un calcul de HLB devient un dossier quand il suit un plan. Le plan suivant couvre la démarche complète.

1. Identifier la formule, le type d'émulsion et la phase grasse.
2. Collecter les fiches fournisseurs : HLB déclaré, teneur en actif, forme, compatibilités.
3. Calculer le rHLB de la phase grasse, en précisant la source de chaque valeur.
4. Calculer les fractions et les masses de produit à peser.
5. Calculer le HLB du mélange et l'écart au rHLB.
6. Définir la série de balayage et le témoin.
7. Réaliser le balayage avec répétitions.
8. Lire les observations, tracer la courbe de stabilité.
9. Retenir le HLB et la plage de robustesse.
10. Consigner le rapport et l'acceptation.

**Point de contrôle.** Chaque étape doit produire une pièce écrite. Une étape sans pièce ne peut pas être vérifiée par un autre opérateur.

## 37. Ce qu'un HLB ne garantit pas

Un HLB validé ne garantit ni la stabilité sur la durée, ni la tolérance cutanée, ni la sensation. Il garantit seulement que, pour les conditions testées, le système tensioactif se comporte comme prévu.

Cette limite doit figurer dans la fiche de formule. Une fiche qui dit « HLB 10, donc stable » énonce une garantie que le calcul ne donne pas. Une fiche qui dit « HLB 10, stable à 25 °C pendant sept jours dans les conditions du balayage n° 3 » énonce ce qui a été mesuré.

## 38. Calculer le HLB d'un ensemble de matières : méthode de tableau

Pour une formule avec plusieurs matières, la méthode la plus sûre est un tableau. Il sert à la fois au calcul et à la vérification croisée.

| Matière | Rôle | Masse produit (g) | Teneur actif | Masse actif (g) | HLB | HLB × actif |
|---|---|---|---|---|---|---|
| Tensioactif A | émulsifiant | 4,0 | 0,70 | 2,8 | 14,0 | 39,2 |
| Tensioactif B | co-émulsifiant | 3,0 | 0,50 | 1,5 | 6,0 | 9,0 |
| Total | | 7,0 | | 4,3 | | 48,2 |

HLB du mélange = 48,2 ÷ 4,3 = 11,2.

**Lecture du tableau.** La colonne « HLB × actif » est celle qui fait le calcul. Les colonnes de masse produit et de teneur permettent de vérifier la masse d'actif. Une erreur de teneur se voit immédiatement dans la colonne d'actif.

**Vérification croisée.** Le total de masse d'actif doit correspondre au total visé. Si ce n'est pas le cas, la formule ne représente pas le cahier des charges.

## 39. Le rapport entre HLB et procédé

Le HLB du mélange influence aussi le procédé. Un mélange à HLB bas, plus lipophile, est associé aux émulsions W/O. Un mélange à HLB plus élevé est associé aux émulsions O/W.

Le procédé agit en retour. Une température de fusion trop haute pour un tensioactif peut le dégrader ; un cisaillement trop fort peut fragmenter les gouttes au-delà de ce que le tensioactif couvre. Ces liens sont traités en parties 05 et 06. Il faut retenir ici que le HLB et le procédé se valident ensemble.

## 40. Synthèse de la partie

La partie 04 a montré comment passer d'une valeur de HLB à une décision de formule. Trois idées structurent la démarche.

Le HLB d'un mélange est une moyenne pondérée sur la matière active, et non sur le produit brut. Le rHLB d'une phase grasse est une propriété de cette phase, à rapprocher du type d'émulsion visé. Le lien entre les deux se vérifie par balayage à une variable, avec témoin et répétitions, puis se consigne dans un rapport qui fixe un HLB de travail et une plage de robustesse.

Ces trois idées se combinent avec le calcul de la fraction de phase (partie 03) et avec les tests de stabilité (partie 07). Aucune ne suffit seule.

## 41. Exercices résolus

Les exercices suivants utilisent des valeurs d'exemple. Chaque solution donne l'enchaînement complet ; le résultat seul ne suffit pas.

**Exercice 28. HLB d'un mélange à deux tensioactifs.** A : HLB 13, 4,0 g d'actif. B : HLB 5, 6,0 g d'actif. Calculer le HLB du mélange.
*Solution.* Somme des contributions : 4,0 × 13 = 52 ; 6,0 × 5 = 30 ; total 82. Masse d'actif : 10,0 g. HLB = 82 ÷ 10 = **8,2**.

**Exercice 29. Fraction pour un rHLB de 11.** Une phase grasse demande rHLB 11. On dispose de A (HLB 15) et de B (HLB 7). Calculer la fraction x de A.
*Solution.* x = (11 − 7) ÷ (15 − 7) = 4 ÷ 8 = **0,50**. Vérification : 0,5 × 15 + 0,5 × 7 = 11.

**Exercice 30. Quantité d'actif dans un produit.** Un produit contient 60 % d'actif. Quelle est la masse d'actif dans 12 g de produit ?
*Solution.* 12 × 0,60 = **7,2 g** d'actif.

**Exercice 31. Produit à peser pour une cible d'actif.** On vise 6,0 g d'actif d'un produit à 40 % d'actif. Quelle masse de produit faut-il peser ?
*Solution.* 6,0 ÷ 0,40 = **15,0 g** de produit.

**Exercice 32. rHLB d'une phase grasse.** 50 g d'une huile de rHLB 9 et 10 g d'une cire de rHLB 14. Calculer le rHLB de la phase.
*Solution.* (50 × 9 + 10 × 14) ÷ 60 = (450 + 140) ÷ 60 = 590 ÷ 60 = **9,8**.

**Exercice 33. Série de balayage.** Pour un rHLB visé de 10, on prépare une série de cinq HLB cibles avec A (HLB 14) et B (HLB 4). Calculer la fraction x de A pour chaque cible.
*Solution.* x = (HLB cible − 4) ÷ 10. Pour 8 : x = 0,40. Pour 9 : 0,50. Pour 10 : 0,60. Pour 11 : 0,70. Pour 12 : 0,80.

**Exercice 34. Mélange à trois composants.** A : 2,0 g d'actif, HLB 16. B : 1,5 g d'actif, HLB 9. C : 0,5 g d'actif, HLB 4. Calculer le HLB du mélange.
*Solution.* 2,0 × 16 = 32 ; 1,5 × 9 = 13,5 ; 0,5 × 4 = 2,0 ; total 47,5. Masse : 4,0 g. HLB = 47,5 ÷ 4,0 = **11,9**.

## 42. Atelier : préparer un balayage sur 100 g

**Objectif.** Préparer les pesées d'un balayage à cinq points, pour une émulsion de 100 g, avec un total de 10,0 g d'actif, A (HLB 14, actif 70 %) et B (HLB 4, actif 50 %).

**Données.** Phase grasse : rHLB 10,0. Les cinq HLB cibles sont 8, 9, 10, 11 et 12.

**Déroulement.**
1. Calculer x pour chaque cible (exercice 33).
2. Calculer la masse d'actif de A (10,0 × x) et de B (10,0 × (1 − x)).
3. Convertir chaque masse d'actif en masse de produit (÷ 0,70 pour A, ÷ 0,50 pour B).
4. Vérifier que le HLB obtenu avec les actifs redonne la cible.
5. Remplir la feuille de pesée et la faire contresigner avant fabrication.

**Résultat attendu.**

| HLB cible | x de A | Actif A (g) | Produit A (g) | Actif B (g) | Produit B (g) | Total produit (g) |
|---|---|---|---|---|---|---|
| 8 | 0,40 | 4,0 | 5,7 | 6,0 | 12,0 | 17,7 |
| 9 | 0,50 | 5,0 | 7,1 | 5,0 | 10,0 | 17,1 |
| 10 | 0,60 | 6,0 | 8,6 | 4,0 | 8,0 | 16,6 |
| 11 | 0,70 | 7,0 | 10,0 | 3,0 | 6,0 | 16,0 |
| 12 | 0,80 | 8,0 | 11,4 | 2,0 | 4,0 | 15,4 |

**Vérification.** Pour la ligne HLB 10 : 6,0 × 14 + 4,0 × 4 = 84 + 16 = 100 ; 100 ÷ 10,0 = 10,0. La cible est retrouvée.

**Point de vigilance.** Le total de produit change de 17,7 à 15,4 g d'une ligne à l'autre. Si la formule totale doit rester à 100 g, la différence est compensée par la phase aqueuse ou par la phase grasse, et ce choix modifie la fraction de phase. Il doit être décidé avant la série, pas pendant.

## 43. Cas de réflexion 9 : un HLB calculé qui ne tient pas

**Situation.** Une formule a été calculée à HLB 10,0 : 6,0 g de produit A (70 % d'actif) et 4,0 g de produit B (50 % d'actif). Elle se sépare à 7 jours, plus que le témoin.

**Analyse.** Le calcul doit être refait sur l'actif. A apporte 6,0 × 0,70 = 4,2 g d'actif ; B apporte 4,0 × 0,50 = 2,0 g. HLB = (4,2 × 14 + 2,0 × 4) ÷ 6,2 = (58,8 + 8,0) ÷ 6,2 = 66,8 ÷ 6,2 = **10,8**.

Le HLB réel est donc 10,8 et non 10,0 : l'écart de 0,8 vient d'une confusion entre produit et actif. La formule était donc plus hydrophile que prévu (un HLB plus élevé signifie un tensioactif plus hydrosoluble), et la séparation est cohérente avec un écart de cette taille, si la zone de stabilité est étroite.

**Démarche proposée.** Refaire la formule sur l'actif, puis réaliser un balayage autour de 10,0 pour retrouver la zone réelle. Ne pas corriger la séparation par une dose supplémentaire de tensioactif avant d'avoir corrigé le calcul.

**Question.** Quelle vérification, faite avant fabrication, aurait détecté l'erreur ?

## 44. Cas de réflexion 10 : le lot d'huile qui change

**Situation.** Une formule validée à rHLB 10,0 sur un lot de phase grasse est fabriquée avec un nouveau lot. La phase grasse est fournie avec la même désignation, mais la stabilité chute après une semaine.

**Analyse.** Le rHLB de la phase grasse a pu se déplacer, par exemple de 10,0 à 11,5, si la composition de l'huile a changé. La formule, dont le HLB de mélange est inchangé, est alors décalée de 1,5 unité par rapport au nouveau besoin. Le tensioactif n'a pas changé, mais le besoin, oui.

**Démarche proposée.** Demander au fournisseur la fiche du nouveau lot. Refaire un balayage court sur le nouveau lot, avec un témoin de l'ancien lot. Si le maximum de stabilité se déplace, adopter une nouvelle valeur de travail, et mettre à jour la fiche.

**Principe.** Une même désignation commerciale ne garantit pas un même rHLB. Le contrôle du lot de phase grasse fait partie de la validation.

## 45. Cas de réflexion 11 : une température qui change le système

**Situation.** Un système O/W stabilisé par un tensioactif polyéthoxylé est stable en fabrication à 25 °C. Après un stockage à 45 °C, la formule devient plus fluide et se sépare.

**Analyse.** Pour les tensioactifs polyéthoxylés, l'hydratation des chaînes diminue quand la température monte. Le tensioactif devient relativement plus lipophile, son HLB effectif diminue, et le système peut perdre sa structure O/W. Le HLB affiché à 25 °C ne décrit plus le système à 45 °C.

**Démarche proposée.** Réaliser le balayage à la température de stockage visée, et pas seulement à la température de fabrication. Choisir si nécessaire un tensioactif dont la sensibilité thermique est plus faible, ou un mélange qui élargit la zone de stabilité.

**Point de contrôle.** La fiche de formule doit indiquer la plage de température où le HLB retenu est valable.

## 46. Mesures et interprétation croisée

Le balayage HLB se lit avec plusieurs mesures, dont aucune ne suffit seule. Trois couples de mesures se complètent.

**Stabilité et taille de goutte.** Une séparation faible avec des gouttes grossières indique une stabilité apparente qui peut cacher une coalescence lente. À l'inverse, des gouttes fines avec une séparation élevée peuvent indiquer une couche interfaciale trop faible malgré une bonne dispersion.

**Viscosité et aspect.** Une viscosité stable avec un aspect dégradé peut signaler des grumeaux ou des gouttes de phase grasse en surface. Une viscosité qui baisse avec un aspect stable peut indiquer un début de rupture de structure.

**Résultat et témoin.** Un résultat n'a de sens que comparé au témoin de même lot de phase grasse, préparé dans les mêmes conditions. Un résultat meilleur que le témoin, mais dans une série où le témoin a aussi changé, n'est pas une preuve.

**Règle de présentation.** Un résultat est présenté avec la valeur, son incertitude (écart-type sur trois répétitions au minimum), la température, la méthode et le témoin.

## 47. Vocabulaire de la validation

Un vocabulaire fixe évite les malentendus entre opérateurs et entre services.

**Balayage.** Série d'émulsions qui ne diffèrent que par le HLB du mélange.

**Témoin.** Formule de référence, de comportement connu, préparée dans les mêmes conditions que la série.

**Plage de robustesse.** Intervalle de HLB autour du point retenu dans lequel la stabilité reste acceptable.

**Maximum net.** Forme de courbe où la stabilité culmine en un point précis.

**Plateau.** Forme de courbe où la stabilité reste voisine sur une plage de HLB.

**Séparation.** Volume de phase libérée après un temps et des conditions définis.

**Actif.** Quantité de matière active dans un produit, exprimée en masse ou en fraction.

## 48. Revendications de performance liées au HLB

Une fiche commerciale peut dire qu'un système est « équilibré », « adapté à toutes les peaux » ou « stable à vie ». Ces formulations ne sont pas démontrées par un calcul de HLB.

Une revendication de stabilité doit citer la durée, la température et le témoin. Une revendication de douceur doit renvoyer à une évaluation appropriée, pas à un HLB. Le HLB est un argument technique interne, pas un argument commercial à lui seul.

**Règle.** Toute affirmation de performance dérivée d'un calcul de HLB doit être reliée à un essai nommé, daté et reproductible.

## 49. Questions de discussion

1. Pourquoi une moyenne pondérée par la masse d'actif est-elle plus juste qu'une moyenne sur les produits bruts ?
2. Dans quelle situation le rHLB d'une phase grasse peut-il changer sans que le nom de la matière change ?
3. Quelle différence faites-vous entre un maximum net et un plateau, et laquelle est plus facile à reproduire d'un lot à l'autre ?
4. Un tensioactif polyéthoxylé à HLB 13 à 25 °C garde-t-il ce HLB à 45 °C ? Quelle conséquence pour le stockage ?
5. Un alcool gras associé au tensioactif modifie-t-il le HLB calculé ? Comment en tenir compte dans la fiche ?
6. Quelles données minimales doit contenir un rapport de balayage pour qu'un autre opérateur puisse le refaire ?

## 50. Glossaire

**Actif.** Part de matière active dans un produit commercial.

**Balayage HLB.** Essai à une variable, qui fait varier le HLB du mélange de tensioactifs.

**HLB.** Hydrophilic-lipophilic balance : échelle empirique du caractère hydrophile ou lipophile d'un tensioactif.

**HLB de mélange.** Moyenne pondérée par la masse d'actif des HLB des composants.

**Fraction x.** Fraction de l'actif total apportée par un composant donné, entre 0 et 1.

**Plage de robustesse.** Intervalle de HLB dans lequel la stabilité reste acceptable.

**rHLB.** HLB requis d'une phase grasse pour une émulsion d'un type donné.

**Témoin.** Formule de référence préparée dans les mêmes conditions que la série étudiée.

## 51. Carte de la partie

La partie se compose de quatre blocs. Le premier (sections 1 à 4) pose le HLB comme outil de calcul et ses limites. Le deuxième (sections 5 à 13) présente les calculs de mélange, de fraction et de rHLB. Le troisième (sections 14 à 25) traite le balayage, les critères d'acceptation et les erreurs. Le quatrième (sections 26 à 52) couvre l'histoire, les limites étendues, les exemples, les exercices, les cas, le vocabulaire et les questions.

## 52. Sources et réserves

Les références suivantes servent de cadre :

- Griffin WC, *Journal of the Society of Cosmetic Chemists*, 1949, 1 : 311–326 (échelle HLB, confirmée).
- Davies JT, 1957, méthode des contributions de groupes (pages et valeurs à vérifier dans la publication originale avant diffusion).
- Bancroft WD, règle de phase (date à vérifier avant diffusion).

**Réserves.** Les HLB, teneurs en actif, rHLB, séparations et masses de cette partie sont des exemples de calcul ou des valeurs indicatives. Ils ne remplacent ni la fiche fournisseur, ni le balayage sur le lot réel, ni le témoin. Les valeurs de séparation des tableaux sont pédagogiques.

## 53. Les limites de l'échelle HLB

L'échelle HLB est un outil de classement, construit à partir de la structure des tensioactifs. Elle n'est pas une mesure physique absolue, et elle ne décrit pas à elle seule le comportement d'une émulsion.

**Ce qu'elle ne prend pas en compte.** La concentration du tensioactif, la température, la présence d'électrolytes, la nature précise de la phase grasse, la présence d'alcools gras ou de co-émulsionnants, et le procédé de fabrication. Chacun de ces paramètres peut déplacer le besoin réel de la formule.

**Ce qu'elle suppose.** Qu'un HLB de mélange se calcule comme une moyenne pondérée par les masses d'actif. Cette hypothèse est pratique et couramment utilisée, mais elle reste une approximation : le comportement d'un mélange n'est pas toujours la simple somme des comportements de ses composants.

**Ce qu'elle ne couvre pas bien.** Les tensioactifs ioniques, et certains tensioactifs à structure complexe, pour lesquels l'échelle de Griffin n'a pas été établie. Pour ces produits, la méthode des contributions de groupes de Davies est une alternative, mais ses valeurs de contribution doivent être vérifiées dans la publication originale avant tout usage (voir la section 52).

**Règle.** Un HLB de mélange est une estimation de départ. C'est la validation expérimentale, le balayage, qui décide.

## 54. La sensibilité du calcul aux erreurs

Un calcul de HLB n'est précis que si les données d'entrée le sont. Trois sources d'erreur comptent le plus, et chacune peut être quantifiée.

**Erreur sur la teneur en actif.** C'est la plus fréquente. La formule de calcul sur l'actif donne, pour un mélange à deux composants :

ΔHLB = Δm_A,actif × (HLB_A − HLB_B) ÷ m_actif total

Exemple pédagogique : un produit A (HLB 14) de 8,6 g, supposé à 70 % d'actif, est en réalité à 65 %. L'actif réel est 8,6 × 0,65 = 5,59 g, au lieu de 6,02 g. Pour un total de 10,0 g d'actif, B étant à HLB 4, l'écart d'actif est de 0,43 g et le HLB est décalé de 0,43 × (14 − 4) ÷ 10,0 = **0,43 unité**. Une erreur de 5 points sur la teneur suffit donc à déplacer le HLB de plus de 0,4 unité, soit une fraction importante de la plage de robustesse.

**Erreur de pesée.** Une erreur de 0,1 g sur un produit A à 70 % d'actif représente 0,07 g d'actif. Pour 10,0 g d'actif total, l'effet est de 0,07 × 10 ÷ 10,0 = **0,07 unité de HLB**. Une balance au centième de gramme est donc suffisante pour cette formule, à condition que le protocole de pesée soit suivi.

**Erreur de HLB déclaré.** Si le HLB de A est déclaré 14 mais réel 13,5 (tolérance de fiche), l'effet sur le mélange à x = 0,6 est de 0,6 × 0,5 = **0,3 unité**. Une tolérance de fournisseur n'est pas négligeable dans une formule à plage étroite.

**Conséquence.** Pour une formule à plage de robustesse de ± 0,5 unité, les trois sources ensemble peuvent consommer toute la marge. C'est pourquoi le balayage et la vérification des teneurs sont deux étapes indissociables.

## 55. Le calcul inverse : partir du HLB visé

Dans la pratique, on connaît souvent le HLB visé et les tensioactifs disponibles, et l'on cherche les masses à peser. C'est le calcul inverse.

**Méthode.**
1. Calculer la fraction x de A : x = (HLB visé − HLB_B) ÷ (HLB_A − HLB_B).
2. Calculer la masse d'actif de A : m_A,actif = x × m_actif total ; celle de B : (1 − x) × m_actif total.
3. Convertir chaque masse d'actif en masse de produit (÷ teneur en actif).

**Exemple pédagogique.** HLB visé 9,0 ; A (HLB 14, actif 70 %) ; B (HLB 5, actif 60 %) ; total 8,0 g d'actif.
- x = (9,0 − 5) ÷ (14 − 5) = 4 ÷ 9 = 0,444.
- Actif A : 0,444 × 8,0 = 3,56 g ; actif B : 4,44 g.
- Produit A : 3,56 ÷ 0,70 = **5,08 g** ; produit B : 4,44 ÷ 0,60 = **7,41 g**.
- Vérification : (3,56 × 14 + 4,44 × 5) ÷ 8,0 = (49,84 + 22,20) ÷ 8,0 = 72,04 ÷ 8,0 = **9,0**.

**Piège.** La vérification doit se faire sur l'actif, jamais sur les masses de produit. C'est la vérification qui détecte l'erreur de la section 43.

## 56. Systèmes eau-dans-huile et phases internes élevées

Les émulsions eau-dans-huile (E/H) demandent des tensioactifs de HLB plus bas. Dans la convention de Griffin, les tensioactifs lipophiles, à HLB typiquement inférieur à 6, favorisent la formation d'une phase continue huileuse. Cette règle est une indication de départ, à confirmer sur les fiches et les essais.

**Exemple pédagogique W/E.** A (HLB 4, 3,0 g d'actif) et B (HLB 6, 2,0 g d'actif). HLB = (3,0 × 4 + 2,0 × 6) ÷ 5,0 = (12 + 12) ÷ 5,0 = **4,8**. Ce mélange se situe dans la zone habituelle des systèmes E/H, mais la décision reste celle du balayage.

**Phases internes élevées.** Dans les émulsions à phase interne très élevée (HIPE, voir partie 03), la fraction volumique de la phase dispersée est telle que les gouttes se déforment et se touchent. Le HLB ne suffit plus : la quantité de tensioactif, la structure de la couche interfaciale, la viscosité de la phase continue et la méthode de fabrication déterminent la stabilité. Un système HIPE avec un HLB correct peut s'effondrer si la dose est insuffisante.

**Règle.** Pour les systèmes E/H et les HIPE, le HLB reste un point de départ. Il est toujours accompagné d'une vérification de la dose et du procédé, et d'une évaluation de la texture (partie 06).

## 57. Traçabilité des calculs

Un calcul de HLB est une donnée de formule. Il doit donc être traçable comme les autres données de formule.

**Contenu minimal de la fiche de calcul.**
- Référence de la formule, version, date, auteur.
- Pour chaque matière : désignation, fournisseur, lot, HLB déclaré et sa source, teneur en actif et sa source.
- Les masses de produit pesées, les masses d'actif calculées, les fractions x.
- Le HLB de mélange calculé, avec la formule utilisée.
- La vérification sur l'actif, et sa valeur.
- Le rHLB de la phase grasse, sa source (table, mesure, lot), et son incertitude.
- Le statut : provisoire, validé par balayage, ou rejeté.

**Double contrôle.** Un second opérateur refait le calcul à partir des données sources, sans regarder le premier résultat. Tout écart de HLB entre les deux calculs est à expliquer avant validation ; le seuil d'acceptation est fixé par la fiche de contrôle.

**Révision.** Toute modification d'un lot de matière, d'une teneur ou d'une fiche fournisseur entraîne une nouvelle vérification. La fiche précédente est conservée, pas écrasée.

**Liste de contrôle avant fabrication.**
1. Les teneurs en actif viennent-elles de la fiche du lot utilisé ?
2. Le calcul porte-t-il sur l'actif ?
3. La vérification sur l'actif redonne-t-elle le HLB cible ?
4. Le rHLB utilisé correspond-il à la phase grasse du lot ?
5. Le témoin est-il disponible ?
6. Les masses indiquées sont-elles celles réellement pesées, et non seulement théoriques ?
7. La version de la fiche est-elle la version en vigueur ?
8. Le double contrôle est-il signé ?

## 58. Travaux dirigés

Les exercices suivants prolongent la partie 04. Ils se font sans calculatrice programmable, avec un tableau de calcul. Les corrigés suivent chaque série.

**TD 1. Mélange à deux composants.** A : HLB 15, 2,5 g d'actif. B : HLB 9, 1,5 g d'actif. Calculer le HLB.
*Corrigé.* (2,5 × 15 + 1,5 × 9) ÷ 4,0 = (37,5 + 13,5) ÷ 4,0 = 51 ÷ 4,0 = **12,75**.

**TD 2. Calcul inverse.** HLB visé 12,0 ; A : HLB 15 ; B : HLB 9 ; total 6,0 g d'actif. Calculer les masses d'actif.
*Corrigé.* x = (12 − 9) ÷ (15 − 9) = 0,5. Actif A = 3,0 g ; actif B = 3,0 g. Vérification : (3,0 × 15 + 3,0 × 9) ÷ 6,0 = 72 ÷ 6,0 = 12,0.

**TD 3. Produit et actif.** A : 5,0 g de produit à 60 % d'actif, HLB 16. B : 5,0 g de produit à 40 % d'actif, HLB 6. Calculer le HLB correct, puis le HLB obtenu si l'on pondère par le produit.
*Corrigé.* Actifs : A 3,0 g ; B 2,0 g. HLB correct = (3,0 × 16 + 2,0 × 6) ÷ 5,0 = 60 ÷ 5,0 = **12,0**. Pondération par le produit : (5,0 × 16 + 5,0 × 6) ÷ 10,0 = 110 ÷ 10,0 = **11,0**. Erreur : **1,0 unité**.

**TD 4. Propagation d'une erreur.** Dans une formule de total 10,0 g d'actif, A (HLB 14) est pesé comme 6,0 g de produit à 75 % d'actif, alors que sa teneur réelle est 70 %. B (HLB 4) fait le reste. Quel est l'écart de HLB ?
*Corrigé.* Actif supposé : 4,5 g ; actif réel : 4,2 g. Écart : 0,3 g. ΔHLB = 0,3 × (14 − 4) ÷ 10,0 = **0,30 unité**.

**TD 5. Système E/H.** A : HLB 4, 3,0 g d'actif. B : HLB 6, 2,0 g d'actif. Calculer le HLB.
*Corrigé.* (12 + 12) ÷ 5,0 = **4,8**.

**TD 6. rHLB d'une phase mixte.** 40 g d'une huile de rHLB 8, 20 g d'un corps gras de rHLB 11. Calculer le rHLB de la phase.
*Corrigé.* (40 × 8 + 20 × 11) ÷ 60 = (320 + 220) ÷ 60 = 540 ÷ 60 = **9,0**.

**TD 7. Relecture de fiche.** Une fiche de calcul indique : A, 10,0 g de produit à 80 % d'actif ; le calcul pose « 10,0 g d'actif de A ». Quelle est l'erreur, et quelle masse d'actif faut-il utiliser ?
*Corrigé.* Le calcul prend le produit pour l'actif. La masse d'actif est 10,0 × 0,80 = **8,0 g**. Le HLB et la fraction x doivent être recalculés.

**TD 8. Deux tensioactifs de même HLB.** Deux tensioactifs ont le même HLB déclaré, 15. Peut-on les substituer l'un à l'autre sans essai ?
*Corrigé.* Non. Le HLB est une valeur synthétique. Deux molécules de même HLB peuvent avoir des comportements différents selon leur structure, leur teneur en impuretés, leur sensibilité à la température et leur interaction avec l'huile. Une substitution demande un balayage ou, à défaut, un essai de comparaison.

## 59. Corrigé des questions de discussion

**Question 1.** La pondération par l'actif est juste parce que le HLB est une propriété de la molécule active, pas du produit commercial. Un produit à 50 % d'actif apporte deux fois moins de matière active que son poids ne le laisse croire.

**Question 2.** Le rHLB d'une phase grasse peut changer lors d'un changement de lot ou de fournisseur, parce que la composition de l'huile ou du corps gras varie, même si le nom commercial reste le même. Le contrôle du lot fait partie de la validation.

**Question 3.** Le maximum net est une forme de courbe étroite, sensible aux petits écarts de dosage. Le plateau est plus large, donc plus facile à reproduire d'un lot à l'autre. Pour une production régulière, le plateau est souvent plus favorable.

**Question 4.** Non, pas nécessairement. Les tensioactifs polyéthoxylés deviennent en général moins hydratés quand la température monte, et leur HLB effectif diminue. Le balayage doit être fait à la température de stockage visée.

**Question 5.** Oui, indirectement. Un alcool gras modifie l'empilement de la couche interfaciale. Le HLB calculé des seuls tensioactifs ne le prend pas en compte. Il faut donc le vérifier par balayage, et le noter dans la fiche.

**Question 6.** Un rapport de balayage doit contenir au minimum : les formules et leurs versions, les lots et teneurs, les masses pesées, les conditions de fabrication, les observations datées, le témoin, la conclusion et les écarts, avec le nom de l'opérateur.

## 60. Évaluation formative

Chaque question a une seule réponse exacte. Le corrigé est en section 61.

**Q1.** Un mélange contient 3,0 g d'actif à HLB 12 et 1,0 g d'actif à HLB 4. Le HLB du mélange est :
a) 8,0 ; b) 10,0 ; c) 11,0 ; d) 12,0.

**Q2.** Un produit de 10,0 g contient 40 % d'actif. La masse d'actif est :
a) 2,5 g ; b) 4,0 g ; c) 6,0 g ; d) 10,0 g.

**Q3.** Pour un HLB visé de 10,0, avec A (HLB 14) et B (HLB 6), la fraction x de A est :
a) 0,25 ; b) 0,40 ; c) 0,50 ; d) 0,60.

**Q4.** Avec A (HLB 14) et B (HLB 4), pour un total de 10,0 g d'actif, une erreur de 0,5 unité de HLB sur le mélange correspond à un déplacement de la fraction x de :
a) 0,01 ; b) 0,05 ; c) 0,10 ; d) 0,50.

**Q5.** Une fiche indique « HLB 9, 70 % d'actif ». Pour le calcul sur l'actif, il faut utiliser :
a) HLB 9 et la masse de produit ;
b) HLB 9 et la masse d'actif, obtenue en multipliant le produit par 0,70 ;
c) HLB 6,3 ;
d) HLB 9 et 70 g de produit.

**Q6.** Pour un balayage valide, il faut :
a) un seul lot de phase grasse ; b) un témoin ; c) une seule répétition ; d) des masses non vérifiées.

**Q7.** Le HLB d'une émulsion eau-dans-huile est typiquement :
a) supérieur à 12 ; b) compris entre 8 et 12 ; c) inférieur à 6 pour les tensioactifs ; d) sans rapport avec les tensioactifs.

**Q8.** Un maximum net de stabilité, comparé à un plateau :
a) est plus robuste ; b) est plus sensible au dosage ; c) n'existe pas ; d) se mesure sans témoin.

## 61. Corrigé de l'évaluation

**Q1 : b.** (3,0 × 12 + 1,0 × 4) ÷ 4,0 = (36 + 4) ÷ 4,0 = 10,0.

**Q2 : b.** 10,0 × 0,40 = 4,0 g.

**Q3 : c.** (10,0 − 6) ÷ (14 − 6) = 4 ÷ 8 = 0,50.

**Q4 : b.** ΔHLB = Δx × (14 − 4), donc Δx = 0,5 ÷ 10 = 0,05 (formule de la section 54).

**Q5 : b.** Le calcul se fait sur la masse d'actif, obtenue par la teneur. Le HLB seul ne suffit pas.

**Q6 : b.** Le témoin est nécessaire pour interpréter le résultat.

**Q7 : c.** Les tensioactifs de HLB inférieur à 6 favorisent en général la phase continue huileuse.

**Q8 : b.** Le maximum net est une forme de courbe étroite, donc plus sensible au dosage.

## 62. Ce qu'il faut retenir

1. Le HLB d'un mélange se calcule sur la masse d'actif, jamais sur la masse de produit.
2. La fraction x donne la répartition entre deux tensioactifs pour un HLB visé.
3. Le rHLB d'une phase grasse dépend du lot, pas seulement du nom.
4. Une erreur de teneur de quelques points peut déplacer le HLB de plus de 0,4 unité.
5. Le balayage est un essai à une variable, avec témoin et répétitions.
6. Le maximum net exige une précision de dosage ; le plateau tolère une marge.
7. Le HLB des systèmes E/H est plus bas ; celui des HIPE ne suffit pas à lui seul.
8. Un rapport de balayage traçable est la condition d'une décision de fabrication.

La partie suivante, la partie 05, traite du procédé d'émulsification. Le HLB retenu ici devient une donnée d'entrée pour cette étape.

## 63. Exemple guidé complet : une phase grasse à rHLB 11

Cet exemple reprend pas à pas la démarche, de la fiche de matière à la décision. Toutes les valeurs sont pédagogiques.

**Données.**
- Phase grasse de 25 g, rHLB estimé 11,0.
- Tensioactif A : HLB 15, teneur en actif 60 %.
- Tensioactif B : HLB 7, teneur en actif 40 %.
- Émulsion de 100 g, avec 8,0 g d'actif de tensioactif au total.

**Étape 1. Vérifier les données.** Les HLB et les teneurs viennent de la fiche du lot. Aucune donnée n'est tirée d'une table générale sans vérification.

**Étape 2. Calculer la fraction.** x = (11,0 − 7,0) ÷ (15,0 − 7,0) = 4,0 ÷ 8,0 = **0,50**.

**Étape 3. Calculer les masses d'actif.** Actif A : 0,50 × 8,0 = 4,0 g. Actif B : 4,0 g.

**Étape 4. Convertir en produit.** Produit A : 4,0 ÷ 0,60 = **6,67 g**. Produit B : 4,0 ÷ 0,40 = **10,0 g**.

**Étape 5. Vérifier sur l'actif.** (4,0 × 15 + 4,0 × 7) ÷ 8,0 = (60 + 28) ÷ 8,0 = 88 ÷ 8,0 = **11,0**. La cible est retrouvée.

**Étape 6. Préparer le balayage.** Autour de 11,0, cinq points : 10,0 ; 10,5 ; 11,0 ; 11,5 ; 12,0. Trois répétitions, témoin de l'ancien lot inclus.

**Étape 7. Décider.** La décision ne se prend pas sur le calcul seul. Elle se prend sur le balayage et sur la plage de robustesse (section 20).

**Point de contrôle.** Le total de produit (16,67 g) doit être compté dans les 100 g de formule, avec la phase grasse de 25 g et la phase aqueuse. Une formule dont la somme des masses ne fait pas 100 g est à corriger avant fabrication.

## 64. Interpréter un balayage : exemple chiffré

Un balayage à cinq points, centré sur rHLB 10,0, donne les volumes de phase séparée à sept jours suivants (valeurs pédagogiques, moyenne sur trois répétitions) :

| HLB | Volume séparé (mL) |
|---|---|
| 8,0 | 6,0 |
| 9,0 | 2,0 |
| 10,0 | 0,5 |
| 11,0 | 1,5 |
| 12,0 | 4,0 |

**Première lecture.** Le minimum de séparation est à 10,0. La courbe est nette. La stabilité chute de chaque côté.

**Deuxième lecture.** Les points à 9,0 et 11,0 n'indiquent pas la forme exacte de la courbe entre les points. Un balayage affiné à 9,5 et 10,5 est donc nécessaire :

| HLB | Volume séparé (mL) |
|---|---|
| 9,5 | 1,0 |
| 10,0 | 0,5 |
| 10,5 | 0,8 |

**Lecture finale.** Le maximum reste à 10,0, et la stabilité reste bonne sur la plage 9,5 à 10,5. Si la fiche de contrôle fixe une limite de 1,0 mL, la plage acceptable est 9,5 à 10,5, et le HLB retenu est 10,0. C'est le point le plus robuste.

**Ce qu'il faut consigner.** Le tableau complet, les trois répétitions avec leur dispersion, le témoin, la limite de la fiche, la plage acceptable, et le HLB retenu. Une valeur seule, sans la plage, ne permet pas de reproduire la décision.

## 65. Cas de réflexion 12 : un HLB juste, une plage trop étroite

**Situation.** Le balayage donne un minimum de séparation à HLB 10,0. Mais à 9,5 ou à 10,5, le volume séparé dépasse la limite de 1,0 mL. La plage acceptable est donc inférieure à 0,5 unité de chaque côté, ce qui est insuffisant pour une production régulière.

**Analyse.** Une plage étroite peut venir de la formule (dose de tensioactif trop faible pour la phase grasse), du procédé (cisaillement insuffisant, donc gouttes trop grosses et instables), ou de la phase grasse elle-même (rHLB variable d'un lot à l'autre).

**Démarche proposée.**
1. Vérifier la dispersion des répétitions : si elle est élevée, le problème est d'abord procédé ou pesée.
2. Tester une dose de tensioactif plus élevée à HLB constant, sur une petite série.
3. Si la plage reste étroite, envisager un co-émulsionnant ou un alcool gras, puis refaire un balayage complet.

**Décision.** Une plage étroite n'est pas un échec du calcul : c'est une information sur la robustesse. Elle se traite par la formule ou le procédé, pas par un HLB forcé.

## 66. Cas de réflexion 13 : le fournisseur change

**Situation.** Un fournisseur de tensioactif A propose un produit de même désignation, mais dont le HLB déclaré est 14,0 au lieu de 15,0. La teneur en actif est indiquée à 70 %, comme l'ancien.

**Analyse.** Le HLB déclaré de 14,0 change la valeur du mélange. Pour un mélange avec B (HLB 7,0) à x = 0,5, le HLB passe de (15,0 + 7,0) ÷ 2 = 11,0 à (14,0 + 7,0) ÷ 2 = 10,5. L'écart de 0,5 unité est égal à la marge de robustesse de la formule. Le produit peut donc sortir de sa plage sans qu'aucune pesée n'ait changé.

**Démarche proposée.**
1. Demander au fournisseur la fiche du nouveau lot, et une confirmation écrite du HLB et de la teneur.
2. Recalculer la formule avec les nouvelles valeurs, puis la vérifier sur l'actif.
3. Refaire un balayage court avec l'ancien témoin, et comparer.
4. Ne pas substituer sans cette vérification.

**Principe.** Un changement de fournisseur est un changement de formule, même lorsque les masses restent identiques.

## 67. Communiquer une décision de HLB

Une décision de HLB sert à plusieurs services : formulation, production, contrôle qualité, réglementaire, achats. Chacun a besoin d'une information différente.

**Pour la formulation.** La valeur retenue, la plage acceptable, la dose de tensioactif, le HLB calculé, le témoin, et la courbe.

**Pour la production.** Les masses de produit à peser, avec les teneurs à utiliser, l'ordre d'addition, la température et le temps de cisaillement, dans une fiche de fabrication.

**Pour le contrôle qualité.** Les critères d'acceptation, les méthodes de mesure de la séparation et de la taille de goutte, et les valeurs limites.

**Pour les achats.** Les HLB et teneurs acceptés pour chaque matière, les fournisseurs approuvés, et les conditions de changement.

**Règle.** Une décision n'est communiquée que si son statut est clair : provisoire, validée ou rejetée. Un HLB sans statut est une source d'erreurs.

## 68. Synthèse de référence

| Grandeur | Formule | Remarque |
|---|---|---|
| HLB de mélange | Σ(m_actif × HLB) ÷ Σ m_actif | Sur l'actif uniquement |
| Masse d'actif | m_produit × teneur | Teneur en fraction |
| Masse de produit | m_actif ÷ teneur | Pour la pesée |
| Fraction x de A | (HLB visé − HLB_B) ÷ (HLB_A − HLB_B) | Entre 0 et 1 |
| rHLB d'une phase | Σ(m × rHLB) ÷ Σ m | Par phase grasse |
| Effet d'une erreur d'actif | ΔHLB = Δm_actif × (HLB_A − HLB_B) ÷ m_actif total | Pour deux composants |

**Valeurs à retenir.** Une erreur de 5 points sur la teneur peut déplacer le HLB d'environ 0,4 unité dans l'exemple de la section 54. Une plage de robustesse de ± 0,5 unité est une exigence réaliste pour une formule de production, à confirmer par balayage.

**Rappel.** Les valeurs de HLB, de rHLB, de teneur et de séparation utilisées dans cette partie sont pédagogiques, sauf mention de source. Toute valeur de fiche fournisseur, ou de publication, doit être vérifiée avant usage.

## 69. Modèle de feuille de calcul

Une feuille de calcul bien construite évite la plupart des erreurs de la partie. Elle se compose de quatre blocs, dans cet ordre.

**Bloc 1. Données sources.** Une ligne par matière : désignation, fournisseur, lot, HLB déclaré, teneur en actif, rHLB si applicable, date de la fiche. Ce bloc n'est jamais recopié à la main dans les formules : il est référencé.

**Bloc 2. Actif.** Pour chaque matière, la masse d'actif est la masse de produit multipliée par la teneur. Cette colonne est la seule utilisée pour les calculs de HLB.

**Bloc 3. HLB et fractions.** Le HLB de mélange est la somme des produits « masse d'actif × HLB » divisée par la somme des masses d'actif. La fraction x est calculée pour chaque HLB cible.

**Bloc 4. Vérification.** Le HLB recalculé à partir des masses de produit, converties en actif, doit égaler la cible. Une cellule de contrôle affiche l'écart, et une mise en forme signale tout écart au-delà de la tolérance fixée.

**Règle de construction.** Les formules doivent être visibles, pas masquées. Un tableur dont les formules sont des valeurs recopiées n'est pas un outil de contrôle. Le fichier est versionné et son statut est indiqué en en-tête.

## 70. Passer du laboratoire au lot pilote

Un balayage fait en laboratoire, sur 100 g, doit être transposé avant un lot pilote de plusieurs kilogrammes. La transposition des masses est simple ; celle des conditions de procédé l'est moins.

**Masses.** Si les proportions sont conservées, toutes les masses sont multipliées par le même facteur. Un lot de 5 kg est donc 50 fois la formule de 100 g. Les HLB, les fractions x et les teneurs ne changent pas.

**Arrondis.** Les arrondis de pesée peuvent devenir significatifs à grande échelle. Une pesée arrondie au gramme sur un lot de 5 kg n'a pas la même incidence que sur 100 g. Le protocole de pesée doit donc être adapté à l'échelle.

**Procédé.** Le cisaillement, la vitesse de rotation, le temps de passage et la géométrie de la cuve ne se transposent pas par une simple multiplication. Ces paramètres sont traités dans la partie 05. Ici, la règle est simple : toute transposition est validée par un essai de contrôle sur le lot pilote, avec le témoin.

**Risque.** Un HLB correct à laboratoire peut donner une émulsion instable en pilote si la taille de goutte obtenue diffère. La stabilité relève alors du procédé, pas du calcul.

## 71. Balayage sur un système eau-dans-huile : exemple chiffré

Un système E/H est étudié avec deux tensioactifs : A (HLB 4,0, actif 100 %) et B (HLB 6,0, actif 100 %). Le total est 5,0 g d'actif dans une formule de 100 g. Le rHLB estimé de la phase grasse est 5,0.

**Série.** Cinq HLB cibles : 4,0 ; 4,5 ; 5,0 ; 5,5 ; 6,0. La fraction x de A est (HLB visé − 6,0) ÷ (4,0 − 6,0), soit 1,0 pour 4,0 et 0,0 pour 6,0.

| HLB visé | x de A | Actif A (g) | Actif B (g) |
|---|---|---|---|
| 4,0 | 1,00 | 5,0 | 0,0 |
| 4,5 | 0,75 | 3,75 | 1,25 |
| 5,0 | 0,50 | 2,5 | 2,5 |
| 5,5 | 0,25 | 1,25 | 3,75 |
| 6,0 | 0,00 | 0,0 | 5,0 |

**Vérification.** Pour HLB 4,5 : (3,75 × 4 + 1,25 × 6) ÷ 5,0 = (15 + 7,5) ÷ 5,0 = 22,5 ÷ 5,0 = **4,5**.

**Lecture.** Les tensioactifs étant à 100 % d'actif, aucune conversion de produit n'est nécessaire, ce qui simplifie la pesée. Le point le plus important est la lecture de la séparation : dans un système E/H, la mesure de la phase aqueuse séparée et l'observation de la continuité huileuse sont plus informatives que le seul volume libéré.

**Piège.** Les cinq points ne suffisent pas toujours : un système E/H peut se stabiliser par une gamme de HLB étroite, et l'hydratation des phases doit être contrôlée (température, sel). Un balayage affiné autour du meilleur point est recommandé.

## 72. Cas de réflexion 14 : les électrolytes

**Situation.** Une émulsion O/W stabilisée par un mélange de tensioactifs polyéthoxylés est stable à la fabrication. Après l'ajout d'une source de sel dans la phase aqueuse, la stabilité chute, alors que le HLB calculé n'a pas changé.

**Analyse.** Les électrolytes modifient l'hydratation des chaînes polyéthoxylées, et donc le HLB effectif du tensioactif. Le calcul sur l'actif, qui ne prend pas les électrolytes en compte, n'a donc pas de raison de changer, mais la réalité de l'émulsion, si. C'est l'une des limites de la section 53.

**Démarche proposée.** Réaliser le balayage avec la concentration réelle en sel de la formule finale. Ne pas valider un HLB sur une formule sans sel si la formule finale en contient. Si l'effet est fort, reconsidérer le choix du tensioactif, en privilégiant une structure moins sensible aux électrolytes, ou ajuster la dose.

**Point de contrôle.** La fiche de formule indique la composition complète de la phase aqueuse, pas seulement le sel principal.

## 73. Liens avec les autres parties

La partie 04 est un maillon. Les décisions qu'elle produit sont reprises dans les parties suivantes.

**Partie 02 : matières premières.** Les fiches fournisseurs, les identifiants et la teneur en actif sont ceux de la partie 02. Une erreur d'identification d'un tensioactif est une erreur de HLB.

**Partie 03 : rapports de phase et formules types.** Les rapports O/W, W/O et HIPE déterminent la plage de HLB et la dose visées, en particulier pour les systèmes à phase interne élevée.

**Partie 05 : procédé.** Le HLB retenu est une donnée d'entrée du procédé. Les conditions de cisaillement et de température sont fixées pour obtenir la taille de goutte pour laquelle le HLB a été validé.

**Partie 06 : taille de goutte, viscosité et texture.** La validation du HLB se confirme sur la taille de goutte, la viscosité et la texture. Un HLB qui stabilise une émulsion sans lui donner la texture attendue n'est pas une formule finie.

**Règle générale.** Toute décision de HLB est tracée dans le dossier de formule, et reprise dans les essais des parties suivantes. Une valeur qui n'est pas reprise n'a pas été validée.

## 74. Rappel pour la pratique

Le HLB est un outil de départ, qui réduit l'espace de recherche. Il ne garantit ni la stabilité, ni la texture, ni la sécurité d'une formule. Son usage rigoureux suppose trois habitudes : calculer sur l'actif, vérifier le résultat, et valider par un balayage avec témoin. Ces trois habitudes, plus que la connaissance de l'échelle elle-même, font la différence entre une formule reproductible et une formule qui ne tient qu'à un seul lot.

## 75. Cas de réflexion 15 : deux lots de corps gras, un même nom

**Situation.** Deux lots d'un même corps gras, désignés de la même façon, sont reçus à trois mois d'intervalle. Le premier lot a été caractérisé à rHLB 10,0. Avec le second, la formule validée se sépare légèrement plus vite, sans que le HLB des tensioactifs ait changé.

**Analyse.** Deux hypothèses sont possibles : une variation de composition du corps gras, qui déplace son rHLB, ou une variation de la pureté des tensioactifs utilisés pour la même formule. Le calcul de HLB ne permet pas de les distinguer, puisqu'il suppose les données sources exactes.

**Démarche proposée.** Demander les fiches des deux lots de corps gras. Comparer les indices physico-chimiques indiqués, puis réaliser un court balayage sur le second lot, avec le témoin du premier. Si la plage de stabilité se déplace, le rHLB du second lot est la cause probable.

**Principe.** Le contrôle de réception des matières premières est une partie de la méthode HLB. Une matière non caractérisée ne peut pas garantir un rHLB.

## 76. Foire aux questions

**Faut-il toujours faire un balayage ?** Oui, dès qu'une formule est nouvelle, qu'un tensioactif ou un corps gras change de lot ou de fournisseur, ou qu'une formule est transposée à une autre échelle. Un calcul seul ne valide rien.

**Peut-on se contenter de trois points de balayage ?** Pour un premier classement, oui, à condition de le présenter comme provisoire. Une décision de fabrication demande au minimum cinq points, avec un affinage autour du meilleur point.

**Peut-on utiliser le HLB d'une autre formule pour une formule nouvelle ?** Seulement comme point de départ. Le rHLB, la dose et le procédé sont propres à chaque formule.

**Faut-il recalculer après une modification de dose ?** Oui. Une modification de la masse totale de tensioactif ne change pas le HLB de mélange, si les proportions sont conservées, mais change la plage de robustesse et la quantité d'actif disponible à l'interface.

**Que faire si le HLB calculé et le HLB optimal expérimental diffèrent ?** Le HLB expérimental est retenu, puisqu'il tient compte de la phase grasse et du procédé. Le calcul est alors corrigé pour la formule, et l'écart est noté dans le rapport.

**Le HLB peut-il être mesuré directement ?** Il n'existe pas de mesure directe simple et universelle. Dans cette partie, le HLB est une valeur de fiche fournisseur ou une valeur calculée par une méthode de classement. Des méthodes expérimentales existent, mais elles dépassent le périmètre de cette partie et ne doivent pas être mélangées aux valeurs de fiche sans le préciser.

**Les valeurs de cette partie peuvent-elles être utilisées en production ?** Non. Elles sont pédagogiques. Toute valeur de production vient d'une fiche fournisseur vérifiée et d'un balayage sur le lot réel.

## 77. Plan type d'un rapport de balayage

Le plan suivant peut servir de modèle à tout rapport de balayage HLB. Les rubriques sont obligatoires, même lorsque la réponse est « sans objet ».

**1. Objet et périmètre.** Formule étudiée, version, phase grasse, objectif de l'essai, statut attendu (classement, validation, transposition).

**2. Matières et données sources.** Pour chaque matière : désignation, fournisseur, lot, HLB déclaré et source, teneur en actif et source, rHLB et source.

**3. Plan d'essai.** Nombre de points, valeurs de HLB visées, nombre de répétitions, ordre de fabrication, témoin, tolérance de pesée.

**4. Calculs.** Fractions x, masses d'actif, masses de produit, vérification sur l'actif, écart de vérification.

**5. Conditions de fabrication.** Température des phases, ordre d'addition, équipement, vitesse et durée de cisaillement, température finale.

**6. Observations.** Volume séparé, taille de goutte, aspect, viscosité, à 24 heures et à sept jours, pour chaque lot et répétition.

**7. Analyse.** Forme de la courbe (maximum net ou plateau), dispersion des répétitions, comparaison au témoin.

**8. Conclusion.** HLB retenu, plage acceptable, limite de robustesse, statut.

**9. Écarts.** Tout écart au plan, toute perte de matière, toute anomalie d'observation, avec son explication ou son statut ouvert.

**10. Signatures.** Opérateur, second opérateur ayant fait le double contrôle, responsable de la validation.

## 78. Compléments de vocabulaire

**Actif (teneur en).** Fraction massique de matière active dans un produit commercial. Elle est indiquée sur la fiche du lot.

**Fraction x.** Part de l'actif total apportée par le tensioactif A dans un mélange à deux composants, entre 0 et 1.

**Double contrôle.** Refaire un calcul ou une vérification à partir des données sources, par une seconde personne, sans lire le premier résultat.

**Répétition.** Lot préparé dans les mêmes conditions qu'un autre, pour estimer la dispersion de la mesure.

**Robustesse.** Capacité d'une formule à conserver une stabilité acceptable malgré de petites variations de ses paramètres.

**Témoin (lot témoin).** Lot de référence, fabriqué dans la même série, avec la matière de référence.

**Transposition d'échelle.** Passage d'une formule de laboratoire à un lot pilote ou industriel, avec validation des conditions de procédé.

## 79. Décider quand les données manquent

Il arrive qu'une fiche ne donne ni le HLB, ni la teneur en actif, ou que le rHLB de la phase grasse soit inconnu. Dans ce cas, la formule n'est pas calculable, et la règle est de ne pas combler le manque par une valeur supposée.

**Options acceptables.** Demander la donnée au fournisseur, ou la mesurer selon une méthode validée. Pour un essai de classement uniquement, il est possible de réaliser un balayage large, par pas de deux unités, pour trouver une zone de travail, à condition de présenter le résultat comme provisoire et sans valeur de HLB déclarée.

**Options à éviter.** Reprendre le HLB d'un autre nom commercial, ou estimer une teneur en actif à partir d'une moyenne de gamme. Ces substitutions produisent des décisions qui ne sont pas reproductibles.

**Consigne.** Une donnée manquante est un point ouvert dans la fiche, pas une valeur par défaut.

**Relecture finale.** Avant diffusion d'une partie, relire chaque calcul en partant du résultat : refaire la vérification sur l'actif, contrôler les unités, puis vérifier que chaque valeur de l'exemple est reprise de la même façon dans les exercices, les corrigés et la synthèse. Une incohérence entre deux sections est l'erreur la plus facile à éviter et la plus souvent trouvée par les lecteurs.
