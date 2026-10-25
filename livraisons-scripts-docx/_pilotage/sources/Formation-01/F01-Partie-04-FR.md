# Matrice d'incompatibilités : mécanismes, risques et vérification expérimentale

[@SCREEN: Deux matières reliées par un point d'interrogation ; puis la formule complète avec plusieurs interactions possibles figurées par des flèches.]

## Ouverture : une matrice de compatibilité est une carte d'hypothèses

Bienvenue dans la quatrième partie de la Formation 01. Nous disposons maintenant de trois acquis : un profil qualité cible avec des attributs mesurables, des matières identifiées avec leurs documents, et une carte fonctionnelle qui situe chaque matière dans le système. Il nous manque ce qui relie les matières entre elles : leurs interactions.

Une matrice d'incompatibilités n'est pas une liste de couples interdits trouvée sur internet. C'est un document de travail qui recense, pour un système donné, les interactions plausibles, leur mécanisme supposé, le risque associé et l'essai qui permettra de trancher. Son objectif n'est pas de déclarer ce qui est impossible, mais d'organiser ce qui mérite d'être vérifié avant de dépenser du temps et de la matière.

Nous allons donc apprendre à distinguer une incompatibilité réelle d'une interaction bénéfique, à comprendre les quatre grands mécanismes en jeu, et à construire un plan d'essais hiérarchisé.

## 1. Ce qu'est une incompatibilité, et ce que le mot ne signifie pas

### 1.1 Trois définitions à séparer

Une incompatibilité physique se manifeste par une séparation de phase, une précipitation, une cristallisation, une perte de texture ou une hétérogénéité visible. Une incompatibilité chimique se manifeste par une réaction entre composants : hydrolyse, oxydation, estérification, dégradation d'un actif, changement de couleur. Une incompatibilité fonctionnelle se manifeste par la perte d'une fonction sans signe visible : un conservateur devient inefficace, un épaississant perd sa tenue, un actif perd son activité.

La troisième catégorie est la plus dangereuse, parce qu'elle ne se voit pas. Un produit peut être parfaitement homogène, de couleur normale, et ne plus protéger contre les microorganismes.

### 1.2 Interaction n'est pas synonyme de défaut

Deux matières peuvent interagir de manière bénéfique. Un tensioactif anionique et un tensioactif amphotère forment souvent un complexe qui améliore la douceur et la mousse. Un polymère et un tensioactif peuvent former un complexe qui épaissit le système. Un actif et un véhicule peuvent former un système qui améliore la pénétration.

La question correcte n'est donc pas « ces deux matières sont-elles compatibles ? », mais « l'interaction attendue entre ces deux matières produit-elle l'effet que je recherche, dans les conditions de mon produit ? ». C'est une question d'usage, pas de classification.

### 1.3 Le statut à écrire dans chaque case

Chaque case de la matrice doit porter un statut explicite, et non une simple croix. Nous proposons cinq statuts : documenté compatible, documenté incompatible, hypothèse à tester, sans interaction attendue, inconnu. Le statut « inconnu » est le plus utile, car il identifie précisément ce que l'équipe ne sait pas.

| Statut | Signification | Action associée |
|---|---|---|
| Documenté compatible | Source ou historique de lots | Aucun essai supplémentaire |
| Documenté incompatible | Source ou essai antérieur | Éviter ou tester une Parade |
| Hypothèse à tester | Mécanisme plausible, aucune donnée | Essai ciblé prioritaire |
| Sans interaction attendue | Mécanismes disjoints | Surveillance en stabilité |
| Inconnu | Ni donnée, ni mécanisme évalué | Analyse bibliographique d'abord |

## 2. Construire une matrice utile : quatre colonnes et un statut

### 2.1 La structure minimale

Une matrice exploitable comporte quatre colonnes de contenu, en plus des deux matières concernées.

| Colonne | Contenu | Exemple de rédaction |
|---|---|---|
| Mécanisme supposé | Nature de l'interaction | Complexation électrostatique |
| Effet attendu | Conséquence observable | Perte de viscosité, précipité |
| Gravité | Conséquence pour le produit | Perte de tenue, risque de rejet |
| Essai prévu | Méthode et échéance | Rhéologie à J1 et J7, microscopie |

### 2.2 L'ordre de construction

Il est plus efficace de construire la matrice par mécanisme que par couple. On commence par lister les mécanismes possibles dans le système, puis on identifie les couples concernés. Cette approche évite l'explosion combinatoire : avec douze matières, il existe soixante-six couples, dont la plupart sont sans intérêt.

| Mécanisme | Question à poser | Matières concernées |
|---|---|---|
| Électrostatique | Charges opposées ? | Polymères, tensioactifs, actifs ionisés |
| Électrolytique | Présence de sels ? | Polymères hydrosolubles, argiles |
| Acido-basique | pH et pKa compatibles ? | Acides, bases, conservateurs, actifs |
| Chélatation | Ions métalliques et chélatants ? | EDTA, actifs, extraits, colorants |
| Oxydo-réduction | Oxydants, réducteurs, traces ? | Huiles, antioxydants, actifs |
| Partage | Migration entre phases ? | Actifs, parfums, conservateurs |
| Stérique | Encombrement, adsorption ? | Polymères, particules, protéines |

## 3. Charges opposées : une possibilité de complexe, pas une condamnation

### 3.1 Le mécanisme

Deux espèces de charges opposées s'attirent. Lorsqu'elles sont macromoléculaires, leur association peut produire un coacervat, un précipité, ou un complexe soluble. Le résultat dépend du rapport de charges, de la concentration, du pH et de la force ionique.

Le rapport de charges n'est pas le rapport massique. Il faut calculer la charge nette apportée par chaque espèce, en tenant compte du taux d'ionisation. Un polymère cationique à 20 % de motifs chargés n'apporte pas la même charge par gramme qu'un polymère à 100 %.

### 3.2 Le calcul de charge

Prenons un polymère cationique fictif, de masse molaire moyenne par motif de 200 g·mol⁻¹, dont 25 % des motifs portent une charge positive. La charge spécifique est de 0,25 / 200 = 1,25 × 10⁻³ mol de charges par gramme, soit 1,25 mmol·g⁻¹.

Prenons un tensioactif anionique de masse molaire 350 g·mol⁻¹, entièrement ionisé au pH considéré. Sa charge spécifique est de 1 / 350 = 2,86 × 10⁻³ mol·g⁻¹, soit 2,86 mmol·g⁻¹.

Pour neutraliser 1,00 g de polymère, il faut 1,25 / 2,86 = 0,44 g de tensioactif, si l'on raisonne en équivalents. Au-delà de cette quantité, l'excès de tensioactif peut former des micelles libres et modifier la texture ; en dessous, le complexe peut rester soluble ou former un coacervat.

Ce calcul est une approximation : la disponibilité réelle des charges dépend du pH, de la conformation et de la compétition avec les autres ions. Il a néanmoins une vertu : il remplace une intuition par une grandeur, et il indique dans quelle zone chercher expérimentalement.

### 3.3 Le cas bénéfique du complexe

Dans un shampooing, l'association d'un tensioactif anionique et d'un polymère cationique peut produire un complexe qui améliore la douceur au toucher et la facilité de démêlage. Le même couple, dans une formule trop concentrée, produit une séparation de phase. La différence n'est pas la nature des matières, mais le rapport et le milieu.

C'est pourquoi la matrice doit indiquer, pour ces couples, une plage de ratio et pas seulement un statut. Écrire « incompatible » serait faux et conduirait à écarter une solution utile.

## 4. Électrolytes et polymères ionisables : le grade et le milieu changent tout

### 4.1 L'effet des sels sur l'hydratation

Un polymère hydrosoluble s'hydrate parce que l'eau établit des interactions favorables avec ses groupes fonctionnels. La présence d'électrolytes modifie ces interactions : les ions mobilisent l'eau, écrantent les répulsions entre charges portées par la chaîne, et peuvent réduire l'hydratation. Le résultat macroscopique est une chute de viscosité, parfois une séparation.

Tous les polymères ne sont pas également sensibles. Un polymère réticulé, comme un carbomère, résiste mieux qu'une gomme linéaire, parce que sa structure tridimensionnelle ne dépend pas uniquement de l'extension des chaînes. Un polymère associatif, porteur de segments hydrophobes, peut au contraire voir sa viscosité augmenter en présence de tensioactifs, par formation d'un réseau physique.

### 4.2 Le cas du carbomère

Un carbomère doit être neutralisé pour développer sa viscosité : les groupes carboxyliques passent de la forme acide à la forme carboxylate, ce qui provoque l'expansion du gel par répulsion électrostatique entre charges. Deux conséquences en découlent.

Première conséquence : l'ordre d'introduction compte. Si l'on ajoute un électrolyte avant la neutralisation, le gel se développe mal et la viscosité finale est inférieure. Deuxième conséquence : le choix du contre-ion compte. La triéthanolamine, la soude et l'aminométhylpropanol ne donnent pas exactement la même rhéologie, ni le même pH final, ni la même tolérance aux électrolytes.

| Neutralisant | Effet sur la viscosité | Effet sur le pH | Remarque |
|---|---|---|---|
| Hydroxyde de sodium | Élevé | Basique franc | Peu volatil, pH stable |
| Triéthanolamine | Moyen | Basique | Peut interagir avec actifs acides |
| Aminométhylpropanol | Élevé | Basique | Souvent utilisé pour les gels |
| Solution d'ammoniaque | Élevé | Basique, volatile | pH qui dérive au stockage |

### 4.3 La réponse de formulation

Trois réponses existent face à une sensibilité électrolytique. Choisir un polymère plus tolérant. Réduire la concentration en électrolytes, en sélectionnant des matières premières moins chargées en sels. Modifier l'ordre du procédé, pour que le réseau soit formé avant l'ajout des sels.

La deuxième réponse est souvent la plus efficace et la plus négligée. Deux lots d'une même matière peuvent différer par leur teneur en sels résiduels, ce qui explique des comportements différents à formule identique. C'est une raison supplémentaire de spécifier les matières au-delà du nom INCI.

## 5. pH, ionisation et solubilité : une relation mesurée, pas une consigne aveugle

### 5.1 La relation de Henderson-Hasselbalch

Pour un acide faible, le rapport entre forme dissociée et forme non dissociée dépend du pH : pH = pKa + log([A⁻]/[HA]). Lorsque le pH est égal au pKa, les deux formes sont à parts égales. Un écart d'une unité de pH déplace le rapport d'un facteur dix.

Cette relation a des conséquences directes sur trois propriétés : la solubilité, car la forme ionisée est généralement plus soluble dans l'eau ; la perméabilité, car la forme non ionisée traverse mieux les membranes lipidiques ; et la stabilité, car certaines formes sont plus sensibles à l'hydrolyse.

### 5.2 Exemple de l'acide salicylique

L'acide salicylique a un pKa d'environ 2,97. À pH 3, le rapport [A⁻]/[HA] vaut 10^(3 − 2,97) = 1,07, soit environ 52 % de forme dissociée. À pH 5, le rapport vaut 10^2,03 ≈ 107, soit plus de 99 % de forme dissociée.

La forme non dissociée est celle qui pénètre la couche cornée et qui exerce l'action kératolytique. À pH 5, la proportion non dissociée est inférieure à 1 %, ce qui réduit fortement l'efficacité attendue. C'est pourquoi une formule à base d'acide salicylique doit être pensée à un pH compatible avec sa forme active, tout en respectant les contraintes de stabilité et de tolérance.

Le même raisonnement s'applique aux acides de fruits, à l'acide benzoïque et à de nombreux conservateurs. La matrice d'incompatibilités doit donc inclure le pH comme axe, et pas seulement comme une valeur de contrôle.

### 5.3 Le pH comme source de réactions

Un pH élevé favorise l'hydrolyse des esters, y compris ceux utilisés comme émollients ou comme actifs. Un pH bas favorise l'hydrolyse de certains amides et la déstabilisation de polymères. Un pH extrême peut dissoudre un contenant en verre traité, ou attaquer un revêtement interne.

La conséquence pratique est que la stabilité d'un produit se teste à sa valeur de pH cible, mais aussi à des valeurs légèrement décalées, pour connaître la sensibilité du système. Un produit dont la stabilité s'effondre à 0,3 unité de pH de sa cible est un produit fragile, même si le lot de libération est conforme.

## 6. Ions métalliques, chélation et oxydation

### 6.1 Le rôle catalytique des traces

Le fer et le cuivre, même à l'état de traces de l'ordre du millionième, catalysent la décomposition des hydroperoxydes et accélèrent l'oxydation des lipides. Ils peuvent aussi provoquer des colorations : le fer avec les phénols donne des complexes colorés, souvent bruns ou verts.

Les sources sont multiples : l'eau de process, les matières premières d'origine naturelle, les équipements en acier non passivé, les pigments, et parfois le contenant.

### 6.2 La chélation comme réponse

Un chélatant séquestre les ions en formant un complexe stable. L'EDTA est le plus courant. Sa constante de complexation avec le calcium est d'environ 10,7 en logarithme décimal, ce qui signifie qu'il déplace efficacement le calcium de nombreux complexes.

L'efficacité dépend de la stabilité du complexe formé et de la compétition avec les autres espèces. Trois précautions sont nécessaires. D'abord, le chélatant doit être ajouté avant que les ions ne rencontrent les espèces sensibles, donc tôt dans le procédé. Ensuite, la dose doit être suffisante mais pas excessive, car un excès peut modifier la solubilité de certains actifs. Enfin, l'effet sur le conservateur doit être vérifié : la chélation peut augmenter l'activité antimicrobienne de certaines molécules, ce qui est souvent favorable mais doit être démontré.

### 6.3 Les antioxydants et leur place

Un antioxydant primaire, comme le tocophérol, intercepte les radicaux libres. Un antioxydant secondaire, comme l'ascorbyl palmitate, régénère l'antioxydant primaire ou piège l'oxygène. Leur efficacité dépend de leur localisation : un antioxydant lipophile agit dans la phase huileuse, un antioxydant amphiphile agit à l'interface.

L'erreur fréquente consiste à ajouter un antioxydant sans vérifier sa solubilité dans le système. Un antioxydant insoluble dans la phase à protéger reste inactif, même à dose élevée.

## 7. Partage entre phases, HLB et disponibilité d'un composant

### 7.1 Le coefficient de partage

Pour un composé distribué entre une phase aqueuse et une phase huileuse, le coefficient de partage P décrit le rapport des concentrations à l'équilibre : P = [composé]_huile / [composé]_eau. On utilise couramment son logarithme décimal, log P.

Un composé très lipophile, de log P élevé, migre préférentiellement dans la phase huileuse. Un composé très hydrophile reste dans la phase aqueuse. Cette distribution détermine où le composé est disponible pour agir, pour s'oxyder, ou pour être attaqué par les microorganismes.

### 7.2 Conséquences sur la conservation

Un conservateur lipophile se concentre dans la phase huileuse et peut être indisponible pour agir dans la phase aqueuse, où se trouvent les microorganismes. Un conservateur hydrophile reste dans l'eau, mais peut être piégé par des polymères ou des tensioactifs, par adsorption ou par solubilisation micellaire.

C'est pourquoi le concept de concentration nominale est insuffisant : il faut raisonner en concentration disponible. Les essais de challenge test mesurent l'effet réel, ce qui intègre implicitement cette notion.

### 7.3 Conséquences sur les actifs

Un actif très lipophile dans une émulsion H/E se répartit préférentiellement dans les gouttelettes huileuses. Sa libération vers la peau dépendra alors de la rupture de l'émulsion et de la migration. Un actif hydrophile reste dans la phase continue et peut être lessivé plus rapidement.

Ces considérations ne relèvent pas seulement de la performance : elles conditionnent aussi la stabilité. Un actif qui migre vers l'interface peut déstabiliser le film émulsionnant, ou s'y dégrader plus vite.

## 8. Quels essais choisir pour une hypothèse d'incompatibilité

### 8.1 La hiérarchie des essais

Tous les essais ne se valent pas. Certains sont rapides et peu coûteux, d'autres lents et lourds. La hiérarchie recommandée comporte quatre niveaux.

Niveau 1, l'observation : mélanger les deux matières dans les proportions prévues, dans le milieu prévu, et observer immédiatement et à 24 heures. Aspect, séparation, précipité, changement de couleur, dégagement de chaleur. Cet essai coûte quelques grammes et quelques heures.

Niveau 2, la mesure physico-chimique : pH, viscosité, turbidité, taille de particules. Ces mesures quantifient l'effet observé.

Niveau 3, la mesure fonctionnelle : efficacité du conservateur, activité de l'actif, tenue de la mousse, performance sensorielle.

Niveau 4, la stabilité : suivi dans le temps, en conditions accélérées et réelles, avec les mêmes mesures.

| Niveau | Objet | Durée typique | Coût relatif |
|---|---|---|---|
| 1 | Observation | Heures | Très faible |
| 2 | Physico-chimie | Jours | Faible |
| 3 | Fonctionnel | Semaines | Moyen |
| 4 | Stabilité | Mois | Élevé |

### 8.2 Le principe d'économie

L'erreur la plus fréquente consiste à passer directement au niveau 4, en lançant une étude de stabilité complète sur une formule dont une incompatibilité majeure n'a pas été détectée. Le résultat est un échec coûteux et tardif.

La règle est simple : chaque hypothèse de niveau élevé doit avoir été précédée d'un essai de niveau inférieur qui ne l'a pas écartée. Cette discipline, écrite dans le plan d'expériences, évite des mois de travail inutile.

### 8.3 Le cas des incompatibilités invisibles

Certaines incompatibilités ne se voient pas mais se mesurent. Une perte de 30 % de la teneur d'un actif après quatre semaines à 40 °C n'est pas visible à l'œil. Un conservateur dont l'efficacité passe sous le seuil n'est pas visible non plus. C'est pourquoi le plan d'essais doit inclure, pour les attributs critiques identifiés en partie 01, une mesure analytique et non seulement une observation.

## 9. Déroulé d'analyse d'un cas : une crème qui perd de la viscosité

### 9.1 Les faits

Une crème H/E fictive, contenant un polymère réticulé neutralisé, une gomme, un électrolyte issu d'un actif, et un tampon citrate, présente une viscosité de 18 000 mPa·s à la fabrication et de 9 000 mPa·s après trois semaines à 40 °C. Aucune séparation visible. Le pH est passé de 5,8 à 5,4.

### 9.2 Les hypothèses

Hypothèse 1, dégradation du polymère réticulé par cisaillement. Hypothèse 2, désactivation du réseau par les électrolytes. Hypothèse 3, hydrolyse d'un composant. Hypothèse 4, interaction entre la gomme et l'actif cationique. Hypothèse 5, dérive du pH hors de la zone d'ionisation optimale du polymère.

### 9.3 Le raisonnement

Le pH a baissé de 0,4 unité, ce qui suggère une réaction consommant des ions hydroxyde ou libérant des acides. Cette dérive, combinée à la présence d'un tampon citrate, indique que le tampon a été dépassé ou qu'une réaction l'a consommé.

L'hypothèse 5 est donc prioritaire : si le pH descend sous le pKa des groupes carboxyliques du polymère, une partie des charges est protonée et le réseau se contracte. Cette hypothèse est testable immédiatement : mesurer la viscosité à pH contrôlé, sur une plage de 5,0 à 6,2.

L'hypothèse 2 est également plausible : les électrolytes écrantent les charges. Elle se teste en augmentant la force ionique à pH constant.

L'hypothèse 1 se teste en comparant un lot agité fortement à un lot non agité, sur une courte durée.

| Test | Hypothèse visée | Résultat attendu si vraie | Décision |
|---|---|---|---|
| Courbe viscosité / pH | 5 | Chute marquée sous pH 5,5 | Augmenter le tampon |
| Ajout de sel à pH constant | 2 | Chute proportionnelle | Changer de polymère |
| Comparaison agitation | 1 | Chute seulement si agitée | Revoir le procédé |
| Dosage de l'actif | 4 | Actif consommé | Reformuler |

### 9.4 La décision documentée

La décision ne consiste pas à « corriger » en ajoutant du polymère. Elle consiste à choisir l'action qui traite la cause, à la documenter, et à vérifier par un essai de confirmation. Dans ce cas fictif, l'analyse montre que le tampon citrate était insuffisant face à l'acidité apportée par l'actif et par l'hydrolyse, ce qui conduit à renforcer le tampon et à revoir l'ordre d'introduction.

## 10. Atelier guidé : compléter une matrice sans transformer l'hypothèse en certitude

### 10.1 Le matériel

Chaque participant reçoit une liste de huit matières et une matrice vierge. La consigne est de remplir les cases uniquement lorsque le mécanisme est justifié, et d'écrire « inconnu » partout ailleurs.

### 10.2 Les critères d'évaluation

Trois critères permettent d'évaluer le travail. La pertinence du mécanisme invoqué, avec une justification en une phrase. La cohérence entre le statut et la source : une case « documenté » doit citer une source ou un essai antérieur. La qualité du plan d'essais, avec une méthode et un critère de décision.

### 10.3 Ce que l'atelier révèle

L'atelier révèle systématiquement que les participants remplissent trop de cases. Ils attribuent des incompatibilités sur la base d'une intuition ou d'une rumeur de laboratoire. Réduire la matrice à ce qui est justifié est l'exercice le plus formateur de cette séance.

## 11. Échelle des essais : du document à la formule complète

La matrice se construit à trois échelles. L'échelle du couple, avec deux matières dans un solvant simple, qui donne une réponse mécanistique. L'échelle du système simplifié, avec la phase aqueuse et la phase huileuse sans actif, qui donne une réponse structurelle. L'échelle de la formule complète, qui donne la réponse réelle, avec toutes les interactions simultanées.

| Échelle | Ce que l'on apprend | Ce que l'on ne peut pas conclure |
|---|---|---|
| Couple | Mécanisme direct | Comportement dans le système |
| Système simplifié | Effet de structure | Effet des actifs et du pH réel |
| Formule complète | Comportement réel | Robustesse sur le long terme |

Un résultat négatif à l'échelle du couple n'élimine pas l'hypothèse à l'échelle de la formule : d'autres composants peuvent modifier le milieu. Inversement, un résultat positif à l'échelle du couple ne se transpose pas automatiquement.

## 12. Classer le signal observé avant de choisir une correction

Face à un défaut, la tentation est d'agir vite. La méthode consiste à classer le signal avant d'agir.

| Signal observé | Nature probable | Première action |
|---|---|---|
| Séparation nette en deux couches | Physique | Microscopie, rhéologie |
| Trouble croissant | Physique ou chimique | Taille de goutte, turbidité |
| Précipité | Chimique ou physique | Analyse du précipité |
| Changement de couleur | Chimique | Spectrophotométrie, dosage |
| Odeur | Oxydation ou contamination | Indices d'oxydation, microbiologie |
| Baisse de viscosité | Structurel | Rhéologie à pH et force ionique contrôlés |
| Perte d'efficacité conservatrice | Fonctionnel | Challenge test |
| Odeur + bulles + pH qui baisse | Microbiologique | Dénombrement, identification |

Ce tableau a une fonction de tri : il évite de traiter un problème microbien par un ajout d'épaississant, erreur observée dans des laboratoires réels.

## 13. De la matrice à une décision reproductible

### 13.1 Ce que doit contenir le document final

Le document final n'est pas un tableau de croix. Il contient : la liste des matières avec leur version, les mécanismes retenus avec leur justification, les statuts avec leur source, les essais réalisés avec leurs conditions, les résultats, les décisions et leurs dates, et les essais de confirmation.

### 13.2 La notion de preuve suffisante

Une incompatibilité est considérée comme établie lorsque trois conditions sont réunies : le mécanisme est identifié, l'effet est reproduit au moins deux fois, et l'effet est mesuré dans des conditions représentatives du produit. Une observation unique dans un bécher ne suffit pas à écrire une règle dans un dossier.

### 13.3 Le lien avec les parties suivantes

La partie 05 utilisera la matrice pour construire le tableau de formule et la feuille de lot. La partie 06 déterminera, dans le protocole de fabrication, l'ordre d'introduction qui évite les interactions identifiées. La partie 07 vérifiera, par les essais de contrainte, que les hypothèses restantes sont écartées.

## 14. Dix pièges fréquents

1. Écrire une croix sans mécanisme ni source.
2. Confondre interaction et incompatibilité.
3. Raisonner en rapport massique alors que la charge se calcule en équivalents.
4. Ignorer le pH dans l'analyse d'une interaction.
5. Oublier les électrolytes apportés par les matières premières.
6. Ajouter un chélatant sans vérifier son effet sur le conservateur.
7. Tester à l'échelle de la formule complète une hypothèse déjà réfutable à l'échelle du couple.
8. Conclure sur une observation unique.
9. Confondre défaut visible et défaut fonctionnel.
10. Corriger un symptôme sans identifier le mécanisme.

## 15. Auto-évaluation

**1. Une matrice de compatibilité doit-elle contenir toutes les cases remplies ?** Non : les cases « inconnu » sont utiles, car elles identifient les zones à documenter.

**2. Deux matières de charges opposées sont-elles toujours incompatibles ?** Non : elles peuvent former un complexe bénéfique, selon le ratio, le pH et la concentration.

**3. Comment calcule-t-on un rapport de charges ?** En moles de charges par gramme, en tenant compte du taux d'ionisation, puis en comparant les équivalents.

**4. Pourquoi l'ordre d'introduction d'un électrolyte compte-t-il pour un carbomère ?** Parce que la neutralisation doit précéder l'ajout des sels pour que le gel se développe.

**5. À pH très supérieur au pKa d'un acide faible, quelle forme domine ?** La forme dissociée.

**6. Pourquoi un conservateur lipophile peut-il être inefficace ?** Parce qu'il se concentre dans la phase huileuse et reste indisponible dans la phase aqueuse.

**7. Quel est l'intérêt de la chélation dans une formule contenant des huiles insaturées ?** Elle séquestre les traces métalliques qui catalysent l'oxydation.

**8. Quelle hiérarchie d'essais est recommandée ?** Observation, physico-chimie, fonctionnel, puis stabilité.

**9. Que faut-il pour considérer une incompatibilité comme établie ?** Mécanisme identifié, effet reproduit, conditions représentatives.

**10. Un défaut de viscosité est-il toujours d'origine structurale ?** Non : il peut être microbien, chimique ou lié à une dérive de pH.

## 16. Glossaire

**Coacervat** : phase riche en polymère formée par association de charges opposées.
**Force ionique** : mesure de la concentration en ions d'une solution.
**Henderson-Hasselbalch** : relation entre pH, pKa et rapport des formes acido-basiques.
**log P** : logarithme du coefficient de partage octanol/eau.
**Chélatant** : molécule formant un complexe stable avec un ion métallique.
**Hydroperoxyde** : produit primaire de l'oxydation des lipides.
**Statut** : qualification d'une case de matrice, de « documenté » à « inconnu ».

## Conclusion et transition

Nous avons transformé une intuition en document : une matrice où chaque case porte un mécanisme, un effet attendu, une gravité et un essai. Nous avons vu que les charges opposées, les électrolytes, le pH, les ions métalliques et le partage entre phases sont les cinq grands mécanismes à examiner, et que la hiérarchie des essais protège du travail inutile.

Dans la partie 05, nous passerons du raisonnement à la quantité : construire un tableau de formule qui ferme, calculer une mise à l'échelle vers 500 grammes, choisir une balance adaptée à chaque pesée, préparer des prédilutions, et distinguer les différentes notions de lot.

## Références vérifiées

1. Barel, A. O.; Paye, M.; Maibach, H. I., eds. *Handbook of Cosmetic Science and Technology*, 4e éd., CRC Press, 2014.
2. Tadros, T. F. *Emulsion Formation and Stability*. Wiley-VCH, 2013.
3. Israelachvili, J. N. *Intermolecular and Surface Forces*, 3e éd., Academic Press, 2011.
4. Holmberg, K.; Jönsson, B.; Kronberg, B.; Lindman, B. *Surfactants and Polymers in Aqueous Solution*, 2e éd., Wiley, 2002.
5. Mollet, H.; Grubenmann, A. *Formulation Technology*, Wiley-VCH, 2001.
6. Parlement européen et Conseil. Règlement (CE) n° 1223/2009 relatif aux produits cosmétiques.
7. Scientific Committee on Consumer Safety. SCCS Notes of Guidance, 12e révision, SCCS/1647/22, 2023.
8. ISO 11930:2019. Évaluation de la protection antimicrobienne d'un produit cosmétique.
9. ISO/TR 18811:2018. Lignes directrices sur les essais de stabilité des produits cosmétiques.
10. IEC 60812:2018. Analyse des modes de défaillance et de leurs effets.

## 17. Le cas des tensioactifs et des protéines : une interaction souvent ignorée

Les protéines hydrolysées, très utilisées dans les soins capillaires, sont amphotères : leur charge dépend du pH par rapport à leur point isoélectrique. Au point isoélectrique, leur charge nette est nulle, ce qui favorise l'agrégation et la précipitation. En dessous, elles sont globalement cationiques ; au-dessus, anioniques.

La conséquence pour la matrice est importante. Une protéine placée dans une formule à pH proche de son point isoélectrique peut former un dépôt au fond du flacon, ou un trouble persistant. Le même ingrédient, à un pH éloigné du point isoélectrique, reste limpide.

Deuxième conséquence : l'association avec un tensioactif anionique produit souvent un complexe. Dans un shampooing, ce complexe peut améliorer la douceur et la résistance de la mousse. Dans une formule trop concentrée en tensioactif, il peut produire une séparation de phase ou une baisse de la mousse.

Troisième conséquence : la température modifie la conformation de la protéine, donc sa charge accessible et son comportement. Un essai réalisé à 25 °C ne prédit pas nécessairement le comportement à 40 °C.

| Situation | Effet probable | Essai recommandé |
|---|---|---|
| pH proche du point isoélectrique | Trouble, dépôt | Turbidité sur plage de pH |
| Excès de tensioactif anionique | Complexe, séparation | Turbidité, microscopie |
| Chauffage prolongé | Dénaturation, agrégation | Suivi de taille, aspect |
| Présence d'électrolytes | Écrantage, agrégation | Turbidité en force ionique croissante |

## 18. Oxydation et métaux : un exemple de calcul de dose de chélatant

Prenons une formule fictive contenant 0,05 % d'ions ferreux apportés par une matière première, et un chélatant dont la constante de complexation avec le fer divalent est de 14,3 en logarithme décimal. La masse molaire du fer est de 55,85 g·mol⁻¹, celle du chélatant de 372 g·mol⁻¹.

Étape 1, quantité de fer dans 1 kg de produit : 0,05 % de 1 000 g = 0,5 g.
Étape 2, moles de fer : 0,5 / 55,85 = 8,95 × 10⁻³ mol.
Étape 3, masse de chélatant nécessaire pour un rapport 1:1 : 8,95 × 10⁻³ × 372 = 3,33 g, soit 0,333 %.
Étape 4, avec un excès de 50 % pour déplacer l'équilibre : 0,50 %.

Ce calcul montre qu'une dose « habituelle » de 0,05 à 0,1 % ne suffit pas à séquestrer 0,05 % de fer : elle en séquestre moins du cinquième. Il ne conclut pas pour autant qu'il faut utiliser 0,5 %, car une telle dose peut avoir d'autres effets, et surtout parce que la présence de 0,05 % de fer dans une matière première est déjà un défaut à corriger à la source.

La bonne conclusion est double : vérifier la spécification de la matière première pour les métaux, et dimensionner le chélatant sur la teneur réelle constatée, pas sur une valeur par défaut.

## 19. Trois questions à poser avant de conclure à une incompatibilité

Première question : l'effet observé apparaît-il aussi en l'absence de l'une des deux matières ? C'est le test du témoin, souvent oublié. Une séparation observée dans un mélange peut venir du pH, de la température, ou d'une troisième matière.

Deuxième question : l'effet est-il reproductible sur un second lot de chaque matière ? Les matières naturelles varient ; une observation unique sur un lot peut ne pas se reproduire.

Troisième question : l'effet est-il dépendant du temps ? Une incompatibilité immédiate et une incompatibilité différée n'ont pas les mêmes conséquences. La première se voit à la fabrication, la seconde se découvre chez l'utilisateur.

Ces trois questions suffisent à éviter la majorité des conclusions hâtives. Elles coûtent une journée d'essais et évitent des mois d'errance.

## 20. Le lien entre incompatibilités et profil qualité

Chaque incompatibilité retenue doit être reliée à un attribut du profil qualité cible. Une incompatibilité qui ne menace aucun attribut n'a pas à être traitée en priorité, même si elle est réelle. Inversement, une interaction qui menace un attribut critique doit être traitée avant toute autre considération.

Ce lien transforme la matrice en outil de priorisation. Il évite deux excès symétriques : traiter toutes les interactions avec la même urgence, ou n'en traiter aucune parce qu'aucune ne produit de défaut visible.

## 21. Déroulé minuté de la séance

| Temps | Séquence | Contenu | Support |
|---|---|---|---|
| 0 – 5 min | Ouverture | Matrice = carte d'hypothèses | Deux matières, un point d'interrogation |
| 5 – 18 min | Exposé 1 | Trois définitions, statuts, mécanismes | Tableau des statuts |
| 18 – 32 min | Exposé 2 | Charges opposées, calcul en équivalents | Calcul de charge |
| 32 – 45 min | Exposé 3 | Électrolytes, carbomère, ordre d'introduction | Tableau des neutralisants |
| 45 – 58 min | Exposé 4 | pH, pKa, solubilité, chélation | Calcul de l'acide salicylique |
| 58 – 70 min | Cas pratique | Crème qui perd sa viscosité | Tableau des tests |
| 70 – 75 min | Synthèse | Hiérarchie des essais, pièges | Schéma des quatre niveaux |

## 22. Antioxydants : deux modes d'action qu'il faut distinguer

Un antioxydant primaire interrompt la chaîne radicalaire en cédant un hydrogène au radical peroxyle. Les tocophérols et le BHT appartiennent à cette famille. Un antioxydant secondaire ne piège pas les radicaux : il décompose les hydroperoxydes en produits non radicalaires, ou séquestre les métaux qui catalysent la décomposition. Les phosphites et l'acide citrique agissent ainsi.

Cette distinction a une conséquence pratique décisive. Un antioxydant primaire seul finit par s'épuiser ; quand il est consommé, l'oxydation reprend à la vitesse non inhibée, parfois plus vite qu'en son absence, parce que les hydroperoxydes accumulés sont prêts à se décomposer. C'est le phénomène de la période d'induction suivie d'une reprise brutale.

L'association d'un primaire et d'un secondaire est donc souvent plus performante que l'augmentation de dose du primaire. Le secondaire maintient la concentration d'hydroperoxydes suffisamment basse pour que le primaire ne soit pas saturé.

| Association | Mécanisme complémentaire | Situation d'usage |
|---|---|---|
| Tocophérol + acide citrique | Primaires + séquestration | Huiles végétales |
| Tocophérol + ascorbyl palmitate | Primaire + régénération | Émulsions H/E |
| BHT + phosphite | Primaire + décomposition | Corps gras techniques |
| Ascorbate + chélatant | Réduction + métaux | Sérums aqueux |

Attention à un piège documenté : l'acide ascorbique et ses sels sont des antioxydants en milieu aqueux, mais peuvent devenir pro-oxydants en présence de métaux de transition à faible concentration, parce qu'ils réduisent le fer ferrique en fer ferreux, plus réactif dans la décomposition des hydroperoxydes. La présence d'un chélatant n'est donc pas facultative dans ces systèmes.

## 23. Conservateurs et tensioactifs : les interactions à tester en priorité

Les conservateurs sont parmi les ingrédients les plus sensibles aux interactions, pour une raison simple : ils agissent à faible dose, souvent en surface des phases, et leur efficacité dépend de leur forme libre non liée.

Trois interactions dominent. La première est l'adsorption sur les tensioactifs : une partie du conservateur se partage dans les micelles, ce qui réduit la concentration libre disponible pour la protection antimicrobienne. La deuxième est la complexation avec des polymères ou des protéines. La troisième est la modification de la forme ionisée par le pH, qui change la répartition entre forme active et forme inactive.

| Conservateur | Forme active privilégiée | Facteur d'affaiblissement |
|---|---|---|
| Acide benzoïque | Forme non dissociée | pH élevé, micelles |
| Acide sorbique | Forme non dissociée | pH élevé |
| Benzalkonium | Cation | Tensioactifs anioniques |
| Parabènes | Forme libre | Agents complexants, PEG |
| Phénoxyéthanol | Forme libre | Micelles, huiles |

La conséquence opérationnelle est claire : le test de conservation ne se conclut pas sur la base de la concentration introduite, mais sur la base de l'essai réalisé sur la formule complète. Une formule dont le conservateur est affaibli par la matrice peut échouer alors que le même conservateur réussit dans une formule plus simple.

## 24. Parfums : un ingrédient à part dans la matrice

Un parfum est lui-même un mélange de plusieurs dizaines de molécules, avec des polarités, des volatilités et des seuils de solubilité différents. Son introduction dans une émulsion peut produire trois effets.

Le premier est un effet sur la stabilité physique : certains composés aromatiques sont des solvants partiels des cristaux liquides de l'émulsifiant, ce qui peut déstabiliser la phase lamellaire. Le deuxième est un effet sur la couleur : les aldéhydes aromatiques réagissent avec les amines, y compris les traces issues de certains polymères, en formant des bases de Schiff colorées. Le troisième est un effet sur l'odeur : l'oxydation des terpènes produit des composés à seuil olfactif bas, perçus comme une odeur de « vieux ».

Le protocole de contrôle doit donc inclure une évaluation olfactive et une évaluation colorimétrique, pas seulement un contrôle de stabilité physique.

## 25. Emballage : une incompatibilité souvent découverte trop tard

Le produit n'est pas seul : il est en contact avec un matériau. Trois phénomènes sont à considérer.

L'adsorption : certains actifs lipophiles migrent vers les parois en polyoléfine et disparaissent partiellement de la formule. La migration : des additifs du matériau (plastifiants, antioxydants, résidus de catalyseur) passent dans le produit. La perméation : l'oxygène et la vapeur d'eau traversent la paroi et alimentent l'oxydation ou l'évaporation.

La conséquence sur les essais est directe : un test de stabilité réalisé en récipient de laboratoire ne prédit pas forcément le comportement en récipient commercial. Les essais de compatibilité contenu-contenant doivent donc être menés sur le matériau réel, ou sur un matériau de même nature.

| Phénomène | Manifestation | Essai |
|---|---|---|
| Adsorption | Perte de teneur en actif | Dosage avant/après contact |
| Migration | Odeur, couleur, teneur | Dosage des migrants |
| Perméation | Oxydation, perte de masse | Suivi de masse et d'indice de peroxyde |

## 26. Hiérarchie documentée des essais : quatre niveaux

| Niveau | Objet | Exemple | Coût relatif |
|---|---|---|---|
| 1 | Observation visuelle | Séparation au repos | Très faible |
| 2 | Mesure simple | pH, viscosité, turbidité | Faible |
| 3 | Essai ciblé | Microscopie, rhéologie | Moyen |
| 4 | Essai de vieillissement | 12 semaines à 40 °C | Élevé |

La règle d'emploi est séquentielle : on ne passe au niveau suivant qu'après lecture du précédent, et chaque niveau doit être capable d'infirmer l'hypothèse. Un niveau 3 qui confirme un niveau 1 n'apporte rien ; un niveau 3 qui distingue deux mécanismes apporte beaucoup.

## 27. Plan de criblage : trois facteurs, huit essais

Un plan factoriel complet à trois facteurs à deux niveaux demande huit essais. Appliqué par exemple à la teneur en gélifiant (0,4 / 0,6 %), à la teneur en électrolyte (0 / 0,5 %) et au pH (5,0 / 6,0), il permet d'estimer les trois effets principaux et les interactions.

L'intérêt principal n'est pas le nombre d'essais, mais la capacité à distinguer un effet principal d'une interaction. Un plan « un facteur à la fois » ne détecte jamais une interaction : si la viscosité chute seulement lorsque le sel est présent et le pH élevé, l'approche classique conclura que ni le sel ni le pH n'ont d'effet.

| Essai | Gélifiant | Électrolyte | pH | Lecture attendue |
|---|---|---|---|---|
| 1 | 0,4 | 0 | 5,0 | référence |
| 2 | 0,6 | 0 | 5,0 | effet gélifiant |
| 3 | 0,4 | 0,5 | 5,0 | effet électrolyte |
| 4 | 0,6 | 0,5 | 5,0 | interaction |
| 5 | 0,4 | 0 | 6,0 | effet pH |
| 6 | 0,6 | 0 | 6,0 | interaction |
| 7 | 0,4 | 0,5 | 6,0 | interaction double |
| 8 | 0,6 | 0,5 | 6,0 | interaction triple |

## 28. Méthode de dosage : un prérequis pour parler d'incompatibilité

On ne peut pas affirmer qu'un actif a disparu sans méthode de dosage. Trois critères rendent une méthode utilisable. La spécificité : la méthode distingue l'actif de ses produits de dégradation et des excipients. La linéarité : la réponse est proportionnelle à la concentration dans l'intervalle d'usage. La justesse : la valeur trouvée est proche de la valeur vraie, vérifiée par ajout connu.

Sans spécificité, une perte apparente peut être une superposition de signaux. Sans justesse, une diminution de 5 % peut être un biais de méthode. C'est une des raisons pour lesquelles les conclusions d'incompatibilité doivent toujours mentionner la méthode employée.

## 29. Lien avec la stabilité réglementaire

Le règlement (CE) n° 1223/2009 exige que le produit soit stable dans des conditions raisonnablement prévisibles. Le rapport de sécurité doit évaluer la stabilité de la formulation, et le dossier d'information produit comporte les données correspondantes. Une incompatibilité non détectée n'est donc pas seulement un problème technique : c'est un défaut de constitution du dossier.

Les essais de stabilité ne sont pas normalisés dans leur détail pour les cosmétiques, contrairement à d'autres secteurs, mais les principes sont stables : conditions définies, durée suffisante, méthodes décrites, critères d'acceptation posés avant l'essai. C'est ce dernier point qui manque le plus souvent : un essai sans critère préalable ne peut pas échouer, et donc ne peut pas alerter.

## 30. Synthèse opérationnelle en six règles

Première règle : toute interaction retenue doit être décrite par un mécanisme, pas seulement par une observation.

Deuxième règle : la charge et le pH expliquent la majorité des incompatibilités aqueuses ; commencez par là.

Troisième règle : les électrolytes sont les ennemis silencieux des systèmes gélifiés par neutralisation.

Quatrième règle : une petite pesée sans prédilution n'est pas une petite pesée, c'est une approximation.

Cinquième règle : l'ordre d'introduction fait partie de la formulation, pas de la logistique.

Sixième règle : aucun essai sans critère d'acceptation posé avant l'essai.

## 31. Cas guidé : une crème qui jaunit en trois semaines

Une émulsion H/E à 12 % de phase huileuse contenant un ester d'acide gras insaturé jaunit progressivement. Le pH reste stable, la viscosité ne varie pas, l'odeur évolue légèrement vers le « rance ». L'analyse des indices de peroxyde et d'anisidine montre une augmentation conjointe : l'indice de peroxyde passe de 4 à 26 meq O₂·kg⁻¹, l'indice d'anisidine de 3 à 19.

L'augmentation conjointe des deux indices oriente vers une oxydation secondaire déjà engagée : les hydroperoxydes formés se décomposent en aldéhydes, dont certains sont colorés après réaction avec des amines présentes dans la formule. Le TOTOX, somme de l'indice de peroxyde et du double de l'indice d'anisidine, passe de 10 à 64.

Trois causes sont testées successivement. La première est la qualité de l'huile à réception : un lot présente un indice de peroxyde initial de 9, au-dessus de la spécification fixée à 5. La deuxième est l'absence d'antioxydant secondaire. La troisième est la présence de traces de fer, à 3 ppm, apportées par le colorant.

La correction combine les trois niveaux : spécification d'achat avec contrôle à réception, ajout de 0,05 % d'un chélatant et de 0,1 % d'un antioxydant secondaire, et remplacement du colorant par une qualité à teneur en fer contrôlée. L'essai de vieillissement accéléré confirme l'absence de reprise sur douze semaines.

La leçon méthodologique est importante : il n'y avait pas une cause, mais trois causes additives. Un raisonnement qui aurait cherché « la » cause aurait conclu à tort après avoir corrigé la première.

## 32. Cas guidé : un test de conservation qui échoue malgré un conservateur « correct »

Une formule contient 0,8 % d'un mélange conservateur dont la dose d'usage recommandée est de 0,5 à 1,0 %. Le test de conservation selon ISO 11930 échoue sur *Pseudomonas aeruginosa* avec une réduction inférieure au critère A à 14 jours.

Trois hypothèses sont examinées. La première est une sous-dosage réel : elle est écartée, la teneur mesurée est de 0,78 %. La deuxième est une inactivation par le tensioactif : la formule contient 2 % d'un tensioactif non ionique à chaîne éthoxylée, connu pour solubiliser les conservateurs lipophiles. La troisième est un pH défavorable : le conservateur contient un acide faible dont la forme active est non dissociée, et le pH mesuré est de 6,4 alors que la plage favorable est inférieure à 5,5.

Les essais discriminants consistent à mesurer la concentration de conservateur libre, par dialyse à l'équilibre, dans la formule et dans un témoin sans tensioactif. La fraction libre est de 41 % dans la formule contre 88 % dans le témoin. La conclusion est double : l'affaiblissement vient majoritairement de la liaison au tensioactif, et le pH aggrave la situation.

La correction retenue associe un ajustement de pH à 5,2 et un changement de système conservateur, vers un mélange dont la forme active ne dépend pas du pH. Un second essai valide le critère A sur les quatre souches.

Ce cas illustre une règle générale : la dose introduite n'est pas la dose active. Tant que la fraction libre n'est pas mesurée, le débat sur la dose reste un débat d'opinion.

## 33. Ce qu'il faut retenir en une page

Une incompatibilité est une interaction entre deux matières ou entre une matière et son environnement, qui dégrade un attribut du produit. Elle se décrit par un mécanisme, se mesure par un essai discriminant, et se décide par rapport à un critère posé avant l'essai.

Les mécanismes dominants sont la charge, le pH, la solubilité, la complexation, l'oxydation et l'adsorption. La charge se calcule en milliéquivalents par gramme, le pH se lit avec un pKa, la solubilité se rapporte à la concentration d'usage, la complexation se lit avec une constante de stabilité, l'oxydation se suit par deux indices, l'adsorption se mesure sur le matériau réel.

Les essais se hiérarchisent en quatre niveaux, du plus simple au plus lourd, et chaque niveau doit pouvoir infirmer l'hypothèse. Les plans factoriels permettent de détecter les interactions qu'une approche séquentielle ne verra jamais.

Enfin, trois causes additives produisent souvent un défaut unique. Chercher une cause unique est la première erreur de diagnostic.

## Annexe : dix questions supplémentaires pour l'auto-évaluation

**1. Pourquoi un antioxydant primaire seul peut-il produire une reprise d'oxydation plus brutale ?** Parce que les hydroperoxydes s'accumulent pendant la période d'induction et se décomposent rapidement lorsque l'antioxydant est épuisé.

**2. Quel indicateur révèle une oxydation secondaire ?** L'indice d'anisidine, qui mesure les aldéhydes issus de la décomposition des hydroperoxydes.

**3. Pourquoi l'acide ascorbique peut-il devenir pro-oxydant ?** Parce qu'il réduit le fer ferrique en fer ferreux, plus réactif dans la décomposition des hydroperoxydes.

**4. Qu'est-ce que la fraction libre d'un conservateur ?** La part non liée aux tensioactifs, polymères ou phases huileuses, donc disponible pour l'action antimicrobienne.

**5. Pourquoi un test de conservation ne se conclut-il jamais sur la dose introduite ?** Parce que la matrice peut réduire fortement la fraction active.

**6. Citons deux effets d'un parfum sur une émulsion.** Déstabilisation de la phase lamellaire et coloration par réaction avec des amines.

**7. Quel essai distingue adsorption et migration dans l'emballage ?** Le dosage de l'actif dans le produit avant et après contact, complété par l'analyse des migrants dans le matériau.

**8. Quel est l'intérêt d'un plan factoriel complet à trois facteurs ?** Il estime les effets principaux et les interactions, ce qu'une approche séquentielle ne permet pas.

**9. Pourquoi un essai sans critère préalable est-il inutile ?** Parce qu'il ne peut pas échouer, donc ne peut pas alerter.

**10. Combien de causes peut avoir un défaut unique ?** Plusieurs, souvent additives : la recherche d'une cause unique est la première erreur de diagnostic.
