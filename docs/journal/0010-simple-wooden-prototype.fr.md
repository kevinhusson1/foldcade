# 0010 — Prototype en bois à mécanisme simplifié

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Plans terminés ; construction à faire |

## Objectif
Pouvoir vérifier le fonctionnement en vrai, à l'échelle 1, avec une menuiserie à la portée du
porteur.

## Demandes du porteur

| ID | Demande | Raison |
|---|---|---|
| D26 | Un prototype au mécanisme plus simple, même sans aide au levage ni sortie automatique de la plaque. | Le mécanisme caché entre deux planches est trop complexe à réaliser en menuiserie. |
| D27 | Conserver la version actuelle pour la version finale. | Elle reste l'objectif. |

## Ce qui a été fait
- **[Guide du prototype](../wood-prototype.md)** : achats, débit, montage, essais, limites.
- **Modèle en cotes réelles** de 53 pièces de bois : `hardware/cad/wood-prototype/`. Les
  plans, la liste de débit, la vue 3D et les vérifications en sortent tous.
- **Plans cotés** en PDF, 10 pages, FR et EN : `hardware/cutting-plans/wood-prototype/`.
- **Trois petites pièces imprimées** : bague d'axe, poignée de broche, gabarit de perçage.
- **[Vue 3D](../viewer/iter-0010/index.html)** : fonctionnement et montage en 11 étapes.

![Le prototype se retourne, puis sort son pupitre](../viewer/iter-0010/renders/sequence.gif)

## Ce qui est simplifié

| Fonction | Version finale | Prototype |
|---|---|---|
| Côtés du meuble | Double paroi évidée | Une planche de 18 mm |
| Axe | Tourillons à maneton | Deux vis M12 dans une bague imprimée |
| Butées | Pions dans une rainure en demi-cercle | Six cales tirées des chutes |
| Blocage | Loquet et crans automatiques | Deux broches enfilées à la main |
| Plaque au sol | Poussée par un levier | Tirée au pied |
| Aide au levage | Équilibrage | Aucune |
| Pupitre | Verrou lié à la position de la borne | Coulisses du commerce et targette |

La hauteur, la profondeur, la position de l'axe et le mouvement restent ceux de la version
finale : ce que le prototype apprendra servira directement. Avec des côtés simples, la largeur
revient à 764 mm au lieu de 778.

## Constats
1. **Une seule ligne de traçage.** Axe, broches et cales se mesurent sur une ligne à 45 mm du
   bord, sur le côté comme sur le flanc. Le même gabarit imprimé sert aux deux.
2. **Une seule largeur.** Toutes les traverses du module font 664 mm : un seul réglage de scie.
3. **Trois panneaux** de 2500 × 1220 au plus : deux en 18 mm, le second à peine entamé, et un
   en 10 mm.
4. **L'aide au levage n'est pas indispensable pour l'essai.** En peuplier, le module pèse
   environ 15 kg à vide et 25 kg équipé. Au fronton, l'effort maximal est d'environ 42 N
   (4 kg) à vide et 78 N (8 kg) équipé, sous la limite de 100 N (FP2.6).
5. **Aucune collision** sur 87 positions, et 6,9 mm de jeu au moins pendant le retournement :
   de quoi absorber quelques millimètres d'erreur de coupe.
6. **La plaque reste utile.** Sans elle, un appui d'environ 49 kg au bord du pupitre sorti
   fait basculer le meuble. Plaque tirée, l'appui tombe à l'intérieur.
7. **Montage retourné.** Posé tête en bas sur des cales de 33 mm, le module se trouve à la
   bonne hauteur tout seul : les deux côtés se présentent sur les vis d'axe.

## Ce que le prototype ne fait pas
- Il ne retient pas le module s'il est lâché en route (FP2.7) : à manœuvrer à deux.
- Il ne se verrouille pas seul (FP2.8) et n'interdit pas de ranger pupitre sorti (FP2.9).
- Le jeu de 12 mm entre module et côtés peut pincer un doigt (FC1.1).
- Les coulisses du commerce portent 35 à 45 kg par paire, moins que les 750 N de FP3.6.

## Fichiers produits ou modifiés
- `hardware/cad/wood-prototype/`, `hardware/cutting-plans/wood-prototype/`,
  `hardware/3d-prints/wood-prototype/`, `docs/viewer/iter-0010/`, `docs/wood-prototype.*`
  (nouveaux).
- `docs/index.*`, `docs/model.*`, `docs/scale-model.*`, `docs/journal/index.*`, `mkdocs.yml`,
  `CHANGELOG.md`, `hardware/README.md`.

## Questions ouvertes
- Charnière à ailes plates ouvrant à 270° : modèle exact à choisir en magasin.
- Avec un module aussi léger, l'équilibrage de la version finale peut-il être plus simple ?
- La version finale garde-t-elle la double paroi, ou reprend-elle des idées du prototype ?

## Étape suivante
Construire le prototype à vide, mesurer l'effort et la durée du retournement, puis décider du
mécanisme final (ADR 0004).
