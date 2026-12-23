# 0012 — Croquis de la borne 32 pouces

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Terminé : croquis C retenu |

## Objectif
Revoir la borne elle-même, pas son mécanisme : écran plus grand et plus bas, son au-dessus de
l'écran, commandes plus confortables. Choisir la silhouette sur croquis avant de concevoir.

## Demandes du porteur

| ID | Demande | Raison |
|---|---|---|
| D30 | Tout calculer pour un écran de 32 pouces. | Une image plus grande. |
| D31 | Enceintes et bandeau LED au-dessus de l'écran, dans une partie haute plus avancée. | Le son et la lumière viennent du haut de la borne. |
| D32 | Descendre l'écran. | Trop haut pour des enfants, surtout incliné. |
| D33 | Sous l'écran : bouton d'allumage, reset, molette de volume. | À portée de main. |
| D34 | Incliner légèrement les commandes. | Confort. |
| D35 | Valider des croquis avant la conception. | S'assurer du type de borne voulu. |

## Ce qui a été fait
Trois silhouettes calculées et dessinées, avec le même mécanisme : [croquis interactifs](../viewer/iter-0012/index.html),
à tourner, fermer et ouvrir.

![Les trois croquis](../viewer/iter-0012/renders/comparaison.jpg)

| | Étape 0010 | A. Classique | B. Famille | **C. Grande casquette** |
|---|---|---|---|---|
| Hauteur en jeu | 1 717 mm | 1 690 mm | 1 613 mm | **1 697 mm** |
| Centre de l'écran | 1 376 mm | 1 282 mm | 1 207 mm | **1 267 mm** |
| Pupitre, à l'avant | 950 mm | 927 mm | 877 mm | **927 mm** |
| Un enfant de 1,28 m lève les yeux de | 18° | 10° | 3° | **8°** |
| Un adulte de 1,75 m baisse les yeux de | 20° | 26° | 31° | **27°** |
| Enceintes | Sous l'écran | Sous la casquette | De face | **Sous la casquette, plus grandes** |

![Sous l'écran, pupitre incliné, borne rangée](../viewer/iter-0012/renders/details.jpg)

## Décisions

| ID | Décision | Raison |
|---|---|---|
| D36 | **Croquis C.** L'IA conseillait le B, plus bas pour les enfants. | Le son reste dans la zone de l'écran au lieu de partir dans la pièce : plus d'immersion. |
| D37 | Tenir un [registre des décisions](../decisions.md) et des remises en question, et garder toutes les vues 3D dans le dépôt. | Traçabilité, et montrer en vidéo comment une IA a aidé à créer ce meuble. |

Les croquis A et B sont conservés dans la même page.

## Constats
1. **La casquette tient dans le meuble.** Borne retournée, elle se loge au fond, dans un espace
   vide jusqu'ici. Il reste 24 mm au-dessus du fond pendant le mouvement.
2. **L'inclinaison de l'écran gêne surtout quand il est au-dessus des yeux.** Le descendre règle
   le problème ; il passe aussi de 12° à 10°.
3. **Un adulte de 1,88 m voit encore le haut de l'image** sous la casquette, mais de justesse.
4. **Commandes inclinées de 6°.** À partir de 8°, les joysticks touchent la planche du dessous.
   Le dessus du meuble reste plat.
5. **Largeur.** Les écrans de 32 pouces relevés mesurent 71 à 73 cm. Le meuble passe à 83 cm,
   au-delà des 80 cm du cahier des charges, dont la limite est portée à 85 cm.
6. **Poids.** La partie qui bascule passerait de 25 à 30 kg environ, et l'effort au fronton de
   82 à 107 N, juste au-dessus de la limite de 100 N (FP2.6).
7. **Le pupitre reste haut pour les plus petits.** Un marchepied d'environ 15 cm les aidera.
8. **Un PC compact de 15 litres ne tient plus derrière l'écran.** Un mini-PC, oui.

## Conséquence sur les étapes précédentes
La maquette (0009) et les plans du prototype en bois (0010) sont en 27 pouces : **ne pas les
construire en l'état.** Ils restent accessibles par leurs étiquettes.

## Fichiers produits ou modifiés
- `docs/viewer/iter-0012/`, `docs/decisions.*` (nouveaux).
- `docs/specification.*` (version 0.2), `docs/evolution.*`, `docs/wood-prototype.*`,
  `docs/scale-model.*`, `docs/index.*`, `docs/journal/index.*`, `README*.md`, `mkdocs.yml`,
  `CHANGELOG.md`.

## Questions ouvertes
- Bandeau LED : logo lumineux fixe, ou affichage animé ?
- Garder les deux prises USB proposées sous l'écran ?

## Étape suivante
Refaire la maquette imprimable au 1:5 à partir du croquis C. Y prévoir des étagères dans le bas du
meuble (D38), la fixation de l'écran, et une aide au levage sans pièce en métal à fabriquer (D39).
