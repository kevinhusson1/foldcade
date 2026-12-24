# 0014 — Prototype en bois 32 pouces, mécanisme apparent (écarté)

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Plans terminés, **écartés par le porteur** : ne pas construire |

## Objectif
Refaire le prototype en bois pour l'écran de 32 pouces, avec des côtés simples et deux vérins
(D42), et régler le passage des câbles entre la partie qui bascule et le bas du meuble.

## Demandes du porteur

| ID | Demande | Raison |
|---|---|---|
| D42 | Côtés en une planche et vérins à gaz : validés. | Plus simple à fabriquer. |
| D43 | Prévoir le passage des câbles, et la façon dont ils travaillent pendant la rotation. | Une contrainte oubliée jusqu'ici. |

## Ce qui a été fait
- **Modèle à l'échelle 1** de 144 pièces, plans de 12 pages, listes, pièces imprimées, vue 3D.
- **Câbles** : une fente dans le flanc gauche, 64 cm de câble libre, une attache fixe sur le côté.
  Leur forme est calculée à chaque angle du retournement (`cables.py`).
- **26 vérifications sur 26**. Effort à la casquette : 48 N (5 kg) au lieu de 109 N (11 kg).

![Les câbles pendant le retournement, côté gauche retiré](../viewer/iter-0014/renders/cables.gif)

## Pourquoi cette version est écartée
Le porteur l'a jugée laide dès qu'il l'a vue ouverte : **les câbles et les vérins restent visibles**
dans le bas du meuble, et la tige dépasse de 6 cm au-dessus des côtés. Il a rappelé son idée de
départ : faire passer les câbles dans un tube.

![Borne ouverte : vérins et câbles apparents](../viewer/iter-0014/renders/borne.jpg)

## Décisions

| ID | Décision | Origine | État |
|---|---|---|---|
| D44 | Une boucle de câbles dans l'espace de 22 mm, derrière une cloison. | IA | Écartée |
| D45 | Borne ouverte, ni câble ni vérin ne doit se voir. | Porteur | En vigueur |

## Constats
1. **Un mécanisme peut passer tous les calculs et ne pas convenir.** L'IA a vérifié les collisions et
   les efforts, mais n'a pas regardé ce qui se voit borne ouverte.
2. **Sans cloison, les câbles étaient fragiles** : 3 cm de trop, et ils sautaient par-dessus le vérin.
3. **Le verrou des côtés simples** : le vérin et les câbles occupent un espace ouvert sur l'intérieur.

## Fichiers produits ou modifiés
- `docs/viewer/iter-0014/` (nouveau), `hardware/cad/wood-prototype/` dont `cables.py`,
  `hardware/cutting-plans/wood-prototype/`, `hardware/3d-prints/wood-prototype/`.
- Tout reste disponible à l'étiquette `iter-0014`.

## Étape suivante
Cacher les câbles et le vérin dans l'épaisseur des côtés, avec un axe creux.
