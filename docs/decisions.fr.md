# Registre des décisions

Toutes les décisions du projet, dans l'ordre, avec leur raison et ce qu'elles sont devenues. Une
décision n'est jamais effacée : quand elle est remise en question, sa ligne le dit et renvoie vers
celle qui la remplace.

- Le **porteur** est la personne qui conçoit et construira la borne.
- L'**IA** est l'assistant (Claude) : il calcule, dessine, modélise et propose. Le porteur tranche.

Le récit complet de chaque étape est dans le [journal de bord](journal/index.fr.md), les images de
chaque version dans l'[évolution du projet](evolution.fr.md).

## Décisions

| N° | Décision | Raison | Origine | Étape | État |
|---|---|---|---|---|---|
| D1 | Meuble posé au sol et déplaçable, sans fixation murale | Pas de trous, la borne change de pièce | Porteur | [0002](journal/0002-scoping.fr.md) | En vigueur |
| D2 | Mini-PC ou PC compact puissant, pas de Raspberry Pi | Émuler les consoles récentes | Porteur | [0002](journal/0002-scoping.fr.md) | En vigueur |
| D3 | Émulation jusqu'à PS3, Xbox 360, Switch, et PS4 si possible | Une borne polyvalente | Porteur | [0002](journal/0002-scoping.fr.md) | En vigueur |
| D4 | Vraies Wiimotes et capteur de mouvement intégré | Un plus par rapport aux références | Porteur | [0002](journal/0002-scoping.fr.md) | En vigueur |
| D5 | Outils de base et impression 3D, pas de CNC | Constructible par le plus grand nombre | Porteur | [0002](journal/0002-scoping.fr.md) | Précisée par D39 |
| D6 | Budget libre pendant la phase concept | Chercher d'abord la meilleure solution | Porteur | [0002](journal/0002-scoping.fr.md) | En vigueur |
| D7 | Plans entièrement libres | Que d'autres puissent rejoindre le projet | Porteur | [0002](journal/0002-scoping.fr.md) | En vigueur |
| D8 | Journal de bord, toutes les itérations visibles | Traçabilité | Porteur | [0002](journal/0002-scoping.fr.md) | Renforcée par D28, D29 et D37 |
| D9 | Le pupitre sort comme un tiroir, très rigide | Amener les commandes au joueur | Porteur | [0003](journal/0003-specification.fr.md) | En vigueur |
| D10 | Une vue 3D avec l'animation de fermeture | Voir le fonctionnement avant de construire | Porteur | [0003](journal/0003-specification.fr.md) | En vigueur |
| D11 | Une maquette imprimée à manipuler | Valider le mouvement à la main | Porteur | [0003](journal/0003-specification.fr.md) | En vigueur |
| D12 | Modéliser l'ouverture et la fermeture à partir du cahier des charges | Voir avant de choisir | Porteur | [0004](journal/0004-digital-model.fr.md) | Réalisée |
| D13 | Vues 3D dans une page web, un dossier par itération | Consultables sans logiciel | IA | [0004](journal/0004-digital-model.fr.md) | Appliquée depuis, jamais contestée |
| D14 | Le concept C1 (la tête monte) est écarté | On perd l'aspect borne pendant le jeu | Porteur | [0005](journal/0005-flip-schematic.fr.md) | En vigueur |
| D15 | La borne entière se retourne par l'avant, autour d'un axe central | Le meuble reste contre le mur | Porteur | [0005](journal/0005-flip-schematic.fr.md) | En vigueur |
| D16 | Pupitre intégré au module, sur rails avec blocage | Agrandir la zone de jeu | Porteur | [0005](journal/0005-flip-schematic.fr.md) | Agrandi par D19 |
| D17 | Bloquer la position haute | Sécurité pendant la partie | Porteur | [0005](journal/0005-flip-schematic.fr.md) | En vigueur |
| D18 | Valider par des schémas avant toute 3D | Trancher vite | Porteur | [0005](journal/0005-flip-schematic.fr.md) | En vigueur, reprise par D35 |
| D19 | Module partagé : moitié écran, moitié pupitre, tiroir sur toute la profondeur | Plus de plateau, tiroir mieux guidé | Porteur | [0006](journal/0006-split-module.fr.md) | En vigueur |
| D20 | Refaire la 3D à partir du schéma validé | Se rendre compte du résultat | Porteur | [0007](journal/0007-c2-3d-model.fr.md) | Réalisée |
| D21 | Le pied anti-basculement ne gêne pas les joueurs | Confort et sécurité | Porteur | [0007](journal/0007-c2-3d-model.fr.md) | En vigueur |
| D22 | Un modèle imprimable sur Bambu Lab A1 | Une maquette de fonctionnement | Porteur | [0008](journal/0008-printed-scale-model.fr.md) | En vigueur |
| D23 | L'IA propose librement des améliorations | Faire avancer le concept | Porteur | [0008](journal/0008-printed-scale-model.fr.md) | En vigueur |
| D24 | Les portes font toute la hauteur du meuble | Le haut de la borne rangée était disgracieux | Porteur | [0009](journal/0009-full-height-doors.fr.md) | En vigueur |
| D25 | Portes d'une seule pièce | Aucun trait sur la façade | Porteur | [0009](journal/0009-full-height-doors.fr.md) | En vigueur |
| D26 | Un prototype en bois au mécanisme simplifié | Le mécanisme caché est trop complexe en menuiserie | Porteur | [0010](journal/0010-simple-wooden-prototype.fr.md) | En vigueur, plans à refaire en 32 pouces |
| D27 | Conserver le mécanisme complet pour la version finale | Il reste l'objectif | Porteur | [0010](journal/0010-simple-wooden-prototype.fr.md) | Remise en question par D39 |
| D28 | Chaque étape et chaque version est conservée | Montrer aussi ce qui a été essayé | Porteur | [0011](journal/0011-project-evolution.fr.md) | En vigueur |
| D29 | Le dépôt est organisé pour retracer l'évolution | Préparer des vidéos | Porteur | [0011](journal/0011-project-evolution.fr.md) | En vigueur |
| D30 | Tout le modèle est calculé pour un écran de 32 pouces | Une image plus grande | Porteur | [0012](journal/0012-32-inch-sketches.fr.md) | En vigueur, remplace le 27 pouces |
| D31 | Enceintes et bandeau LED au-dessus de l'écran, dans une casquette avancée | Le son et la lumière viennent du haut de la borne | Porteur | [0012](journal/0012-32-inch-sketches.fr.md) | En vigueur, remplace les enceintes sous l'écran |
| D32 | L'écran descend | Trop haut pour les enfants | Porteur | [0012](journal/0012-32-inch-sketches.fr.md) | En vigueur |
| D33 | Marche, reset et molette de volume sous l'écran | À portée de main, hors du pupitre | Porteur | [0012](journal/0012-32-inch-sketches.fr.md) | En vigueur |
| D34 | La partie des commandes est inclinée de 6° | Poignets plus confortables | Porteur, angle calculé par l'IA | [0012](journal/0012-32-inch-sketches.fr.md) | En vigueur |
| D35 | Valider des croquis avant de concevoir la nouvelle version | S'assurer du type de borne voulu | Porteur | [0012](journal/0012-32-inch-sketches.fr.md) | Réalisée |
| D36 | **Croquis C, « Grande casquette »** | Le son reste dans la zone de l'écran au lieu de partir dans la pièce : plus d'immersion | Porteur | [0012](journal/0012-32-inch-sketches.fr.md) | En vigueur |
| D37 | Un registre de toutes les décisions et remises en question ; toutes les vues 3D dans le dépôt | Traçabilité, et montrer en vidéo comment une IA a aidé à créer ce meuble | Porteur | [0012](journal/0012-32-inch-sketches.fr.md) | En vigueur : cette page |
| D38 | Des étagères dans le bas du meuble, qui ne gênent pas la fermeture | Y mettre un mini-PC, une console, des manettes USB | Porteur | [0013](journal/0013-32-inch-scale-model.fr.md) | Réalisée sur la maquette |
| D39 | Aucune pièce en métal à fabriquer | Le porteur travaille le bois, pas l'acier | Porteur | [0013](journal/0013-32-inch-scale-model.fr.md) | En vigueur |
| D40 | L'ordinateur va sur une étagère, il ne se retourne plus avec la borne | Moins lourd à lever, plus facile d'accès | IA | [0013](journal/0013-32-inch-scale-model.fr.md) | Proposée |
| D41 | L'écran est vissé sur une traverse en bois entre les deux flancs | Fixation VESA standard, sans métal à fabriquer | IA | [0013](journal/0013-32-inch-scale-model.fr.md) | Proposée, faite sur la maquette |
| D42 | Deux vérins à gaz du commerce, et des côtés en une seule planche avec 22 mm d'espace | Effort divisé par deux et demi, plus de double côté à creuser | IA | [0013](journal/0013-32-inch-scale-model.fr.md) | Validée le 2026-12-24, puis abandonnée le même jour : voir D45 |
| D43 | Prévoir le passage des câbles entre la partie qui bascule et le meuble | Les câbles doivent travailler sans souffrir pendant la rotation | Porteur | [0014](journal/0014-32-inch-wood-prototype.fr.md) | En vigueur |
| D44 | Une boucle de câbles libre dans l'espace de 22 mm, derrière une cloison | Rayon de 7 cm, loin du vérin | IA | [0014](journal/0014-32-inch-wood-prototype.fr.md) | Écartée |
| D45 | **Borne ouverte, ni câble ni vérin ne doit se voir** | Les pièces techniques apparentes sont laides | Porteur | [0014](journal/0014-32-inch-wood-prototype.fr.md) | En vigueur |
| D46 | Côtés doubles en sandwich : deux panneaux de 10 mm sur des lattes, sans rien creuser | Cacher le mécanisme avec des coupes simples | IA, validée par le porteur | [0015](journal/0015-hidden-mechanism.fr.md) | En vigueur, remplace D42 |
| D47 | **Les câbles passent dans l'axe, un tube creux** | Ils ne se voient plus et bougent très peu | Porteur | [0015](journal/0015-hidden-mechanism.fr.md) | En vigueur, remplace D44 |
| D48 | Un tube court à gauche, et non d'un côté à l'autre | Le tiroir du pupitre coulisse à la hauteur de l'axe | IA, validée par le porteur | [0015](journal/0015-hidden-mechanism.fr.md) | En vigueur |
| D49 | Un seul vérin de 800 N, caché à droite, au lieu de deux de 250 N | Un côté pour la force, un côté pour les câbles | IA, validée par le porteur | [0015](journal/0015-hidden-mechanism.fr.md) | En vigueur, course de 80 mm depuis D58 |
| D50 | Un volet et un joint brosse cachent la fente et le jeu, vus de dessus ; le demi-anneau reste derrière le flanc | On voyait encore le demi-anneau, borne dépliée | Demande du porteur, solution de l'IA | [0015](journal/0015-hidden-mechanism.fr.md) | Volet écarté par D58 ; joint brosse gardé |
| D51 | **Écran Samsung Odyssey G5 S32FG506EU** | Plat, 715 mm de large, 3,6 kg, alimentation externe, en vente en France | Porteur, parmi quatre modèles proposés par l'IA | [0016](journal/0016-samsung-monitor.fr.md) | En vigueur |
| D52 | Le PC et la console restent branchés ensemble : DisplayPort et HDMI, donc six câbles dans l'axe | L'écran n'a qu'une prise de chaque ; rien à rebrancher | IA, validée par le porteur | [0016](journal/0016-samsung-monitor.fr.md) | En vigueur |
| D53 | Le son part de la prise casque de l'écran vers l'ampli | Il marche pour le PC et la console, sans câble de plus dans l'axe | IA | [0016](journal/0016-samsung-monitor.fr.md) | Proposée |
| D54 | **Des verrous cachés dans la borne, commandés par le pupitre** | Les deux broches se voyaient sur les côtés, et on pouvait les oublier | Demande du porteur, solution de l'IA | [0017](journal/0017-hidden-lock.fr.md) | En vigueur, remplace les broches |
| D55 | Une joue de 3 mm, un joint brosse et un fond cachent les glissières et les fils du pupitre | Du métal se voyait de côté et d'en haut | Proposée par l'IA, validée par le porteur | [0017](journal/0017-hidden-lock.fr.md) | En vigueur |
| D56 | Les portes se bloquent avec deux vis cachées dans leur chant, levées par une clé aimantée | Sans broches, seules les portes retiennent la borne rangée | Principe validé par le porteur, solution de l'IA | [0017](journal/0017-hidden-lock.fr.md) | En vigueur, à essayer |
| D57 | Un bouton orange au milieu de la bande libère le pupitre ; la prise USB se décale de 11 cm | L'ancienne targette était inaccessible | IA, validée par le porteur | [0017](journal/0017-hidden-lock.fr.md) | En vigueur |
| D58 | **Rien ne s'ouvre ni ne bouge sur le dessus pendant la rotation** : le vérin est vissé sur un disque qui sert d'axe, à 30 mm du centre | Le volet avait un mouvement bizarre et compliquait l'ensemble | Demande du porteur, solution de l'IA | [0018](journal/0018-no-flap.fr.md) | En vigueur, remplace le volet de D50 |
| D59 | Un vérin à embouts plats, tenu par deux vis M8 ; le côté droit se ferme en dernier, sans trappe | Moins de pièces ; la trappe ne permettait pas d'atteindre le haut du vérin | IA | [0018](journal/0018-no-flap.fr.md) | En vigueur |
| D60 | **La maquette au 1:5 suit le prototype en bois** : mêmes cotes, même mécanisme caché | Celle de l'étape 0013 montrait un loquet et des leviers abandonnés depuis | Porteur | [0019](journal/0019-scale-model-update.fr.md) | En vigueur |
| D61 | Des pièces simplifiées à cette échelle : vérin factice, verrous sans ressort devant l'axe, gâche souple à la place de la clé aimantée | Trop petites pour être imprimées ou achetées | IA | [0019](journal/0019-scale-model-update.fr.md) | Proposée |

## Remises en question

Ce qui a changé en route, et ce qui a fait changer d'avis.

| Étape | Ce qui était prévu | Ce qui l'a remis en cause | Ce qui a changé |
|---|---|---|---|
| 0002 | Un meuble mural qui s'ouvre en basculant, comme la référence de Chappel | Le porteur veut un meuble au sol, déplaçable | Option murale écartée (D1) |
| 0005 | La tête de la borne monte hors du meuble (C1) | On ne reconnaît plus une borne d'arcade | La borne entière se retourne (D14, D15) |
| 0005 | L'axe au ras du dessus du meuble | Le calcul : la borne ne tient pas tête en bas | Axe 45 mm plus bas |
| 0006 | Un pupitre court devant l'écran | Trop peu de place pour jouer | Tiroir sur toute la profondeur (D19) |
| 0008 | Un câble et une poulie pour sortir la plaque au sol, **proposés par l'IA** en 0007 | Le calcul : il faudrait une poulie de 458 mm. L'idée était fausse | Un levier caché dans le côté |
| 0009 | Des portes sous une bande de 9 cm | Le haut du meuble fermé était disgracieux | Portes toute hauteur (D24, D25) |
| 0010 | Construire directement le mécanisme final | Trop complexe en menuiserie | Un prototype simplifié d'abord (D26) |
| 0011 | Remplacer les fichiers à chaque version | L'étape 0008 allait devenir introuvable | Une étiquette par étape (D28) |
| 0012 | Écran de 27 pouces, centre à 138 cm, enceintes dessous | Écran trop haut pour les enfants, son mal placé | 32 pouces, centre à 127 cm, casquette (D30 à D32) |
| 0012 | Largeur limitée à 80 cm | Un écran de 32 pouces mesure déjà 71 à 73 cm | Limite portée à 85 cm |
| 0012 | Croquis B, **conseillé par l'IA** pour les enfants | Le porteur préfère un son enveloppant, tenu sous la casquette | Croquis C (D36) |
| 0012 | Garder le mécanisme final tel quel (D27) | Aucune pièce en acier ne peut être fabriquée | Mécanisme final à repenser en bois, impression 3D et quincaillerie du commerce (D39) |
| 0013 | Le PC logé dans la borne, derrière l'écran | Des étagères sont possibles dans le bas du meuble | Le PC va sur une étagère (D40) |
| 0013 | Des vérins qui ramènent l'effort à 11 N, **premier calcul de l'IA** | Le vérin traversait la vis d'axe : le calcul était faux | Vérins écartés de l'axe, effort réaliste de 44 N (D42) |
| 0014 | Vérins et câbles dans un espace ouvert de 22 mm (D42, D44), **proposés par l'IA** et d'abord validés | Vus en 3D, ils sont laids borne ouverte. L'IA avait vérifié les efforts, pas l'aspect | Tout cacher dans les côtés, retour à l'idée d'un tube pour les câbles (D45) |
| 0015 | Des côtés en une seule planche, pour simplifier (D42) | Sans épaisseur, rien ne peut être caché | Retour à des côtés doubles, mais assemblés à plat avec des lattes (D46) |
| 0015 | Un joint balai noir pour fermer la fente du vérin, **proposé par l'IA** | Le porteur voit encore le demi-anneau, borne dépliée | Volet couleur bois, joint brosse, découpe raccourcie (D50) |
| 0017 | Deux broches à enfiler par les côtés (D26), **proposées par l'IA** pour simplifier | Le porteur trouve dommage de les voir | Retour au verrou par le pupitre de l'étape 0008, simplifié (D54) |
| 0017 | Une targette derrière la bande des boutons, **erreur de l'IA** depuis l'étape 0010 | On ne pouvait pas l'attraper, et elle touchait la prise USB | Un loquet imprimé, avec un bouton (D57) |
| 0017 | Un loquet magnétique du commerce sur les portes, **proposé par l'IA** | Il se visse sur la face intérieure, qui se retrouve dehors quand la porte est rabattue | Des vis cachées dans le chant (D56) |
| 0018 | Un volet qui se soulève pendant la rotation (D50), **proposé par l'IA** | Le porteur trouve ce mouvement bizarre, et de trop | Le vérin se rapproche de l'axe : plus de fente à cacher (D58) |
| 0018 | Le vérin posé par une trappe, **erreur de l'IA** depuis l'étape 0015 | Il aurait fallu le comprimer de 16 mm à la main, alors qu'il pousse avec 70 kg | Trou percé à la place réelle du vérin détendu, côté ouvert (D59) |
| 0019 | Imprimer la maquette de l'étape 0013 | Elle ne ressemblait plus au prototype : l'IA l'a signalé avant l'impression | Maquette redessinée d'après l'étape 0018 (D60) |

## Ce que l'IA a proposé

| Étape | Proposition | Réponse du porteur |
|---|---|---|
| 0004 | Concept C1, la tête qui monte | Écartée |
| 0005 | Trois familles de mécanismes en schéma | Retournement par l'avant retenu |
| 0007 | Plaque au sol cachée sous le pupitre | Retenue ; le câble qui la tirait a été abandonné |
| 0008 | Levier caché, verrou par le pupitre, loquet à bouton, code couleur orange | Retenus : « globalement parfait », sauf les portes |
| 0009 | Façade A, d'une pièce, ou B, à bandeau assorti | A retenue |
| 0010 | Côtés en une planche, axe en vis M12, cales et broches | Plans faits, pas encore construits |
| 0012 | Trois silhouettes : A Classique, B Famille, C Grande casquette | C retenue |
| 0012 | Deux prises USB sous l'écran, reset à tenir 3 secondes | En attente |
| 0013 | PC sur une étagère, traverse d'écran en bois, vérins à gaz avec côtés simples | Validés, puis côtés simples abandonnés à l'étape 0014 |
| 0014 | Boucle de câbles à l'air libre, avec cloison | Écartée : « c'est moche » |
| 0015 | Axe creux de 80 mm, un vérin court dans le côté droit, côtés en sandwich | Validés : « ok, je valide » |
| 0016 | Quatre écrans de 32 pouces : Samsung S32FG506EU, LG 32G620B, LG 32GS75Q, iiyama GB3272QSU | Samsung retenu |
| 0017 | Verrou commandé par le pupitre, sécurité magnétique sur les portes, glissières cachées | Validés : « oui je valide » |
| 0018 | Attache du vérin sur un disque, sans fente ni volet, pour 1,2 kg d'effort de plus | Validée : « oui, vas-y » |
| 0019 | Mettre la maquette à jour avant de l'imprimer, avec des pièces cachées simplifiées | Validée : « oui, mets la maquette à jour » |

## Questions ouvertes

- Bandeau LED : un logo lumineux fixe, ou un affichage animé ?
- 6 ou 8 boutons par joueur ?
- Son par la prise casque de l'écran (D53) ?
- L'écran passe-t-il seul du PC à la console ? À essayer avant de fermer le dos
- Le vérin choisi laisse-t-il assez de place dans le creux de 20 mm ? À mesurer avant de fermer le côté
