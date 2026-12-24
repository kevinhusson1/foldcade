# 0015 — Prototype en bois : câbles et vérin cachés dans les côtés

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Plans prêts, vérifiés par le calcul ; construction à faire |

## Objectif
Reprendre le prototype de l'[étape 0014](0014-32-inch-wood-prototype.md), jugé laid borne ouverte,
pour que ni les câbles ni le vérin ne se voient (D45).

## Demande du porteur
> « N'aurais-tu pas une autre solution pour cacher tout ça ? C'est pour ça qu'à la base l'idée
> d'avoir un tube traversant où les câbles passaient n'était pas forcément une mauvaise idée. »

![Avant et après](../viewer/iter-0015/renders/avant-apres.jpg)

## Ce qui a été fait
- **Côtés en sandwich** de 40 mm : une joue, deux couches de lattes, une peau vissée. Le mécanisme est
  dans le creux de 20 mm.
- **Axe creux à gauche** : un tube imprimé de 80 mm. Les câbles le traversent, puis se balancent dans
  le creux du côté.
- **Un seul vérin**, court, dans le côté droit. Sa rotule reste sous le bord du meuble dans les deux
  positions de repos.
- **Plus de cales visibles** : une traverse derrière et deux tampons au bas du dos.
- Modèle de 174 pièces, **16 pages de plans** dont deux gabarits à l'échelle 1, listes, pièces
  imprimées (6 h 15, 198 g), [vue 3D](../viewer/iter-0015/index.html) et
  [notice](../wood-prototype.md) refaites.

Pendant le travail, le porteur a remarqué que **le demi-anneau** découpé pour la rotule restait visible,
borne dépliée. Vérification faite, trois détails dépassaient encore. Corrigés :

- le demi-anneau a des bouts arrondis et reste entièrement derrière le flanc ;
- un **volet** ferme la fente du dessus : la rotule le soulève en passant, il retombe seul ;
- un **joint brosse** ferme le jeu de 5 mm autour de la borne.

![Le dessus du côté droit, borne ouverte](../viewer/iter-0015/renders/dessus.jpg)

![Ce qui se passe dans les côtés](../viewer/iter-0015/renders/dans-les-cotes.jpg)

![Les câbles pendant le retournement](../viewer/iter-0015/renders/cables.gif)

## Décisions

| ID | Décision | Origine | État |
|---|---|---|---|
| D46 | Côtés doubles en sandwich, sans rien creuser. | IA, validée par le porteur | En vigueur, remplace D42 |
| D47 | Les câbles passent dans l'axe, un tube creux. | Porteur | En vigueur, remplace D44 |
| D48 | Tube court à gauche, et non d'un côté à l'autre. | IA, validée par le porteur | En vigueur |
| D49 | Un seul vérin de 800 N, à droite, au lieu de deux de 250 N. | IA, validée par le porteur | En vigueur |
| D50 | Un volet et un joint brosse cachent la fente et le jeu, vus de dessus. | Demande du porteur, solution de l'IA | En vigueur |

## Constats
1. **29 vérifications sur 29**, dont deux nouvelles : borne droite ou rangée, tout le mécanisme reste sous
   le bord et dans l'épaisseur des côtés.
2. **L'effort reste proche** : 58 N à la casquette (5,9 kg), contre 48 N avec les deux vérins visibles
   et 110 N sans aide.
3. **Un tube complet était impossible** : le tiroir du pupitre coulisse à la hauteur de l'axe.
4. **Les câbles vont bien** : 61 mm de rayon au plus serré, 56 mm si on les coupe 2 cm trop court.
5. **Pas plus de bois** : quatre panneaux, comme à l'étape 0014. Mais plus de pièces à couper, surtout
   des lattes.
6. **L'espace qui pinçait a disparu** : 5 mm entre la borne et les côtés, au lieu de 22.

## Ce que cela coûte
- L'écran doit faire 718 mm de large au plus, au lieu de 728.
- Environ 3 kg de plus, et deux découpes arrondies à la scie sauteuse.
- Le vérin pousse fort et d'un seul côté : broches enfilées avant toute intervention.

## Fichiers produits ou modifiés
- `docs/viewer/iter-0015/` (nouveau), `hardware/cad/wood-prototype/`,
  `hardware/cutting-plans/wood-prototype/`, `hardware/3d-prints/wood-prototype/`.
- `docs/wood-prototype.*`, `docs/final-design.*`, `docs/safety.*`, `docs/decisions.*`,
  `docs/evolution.*`, `docs/model.*`, `docs/index.*`, `README*.md`, `hardware/README.md`.

## Questions ouvertes
- Modèle exact de l'écran : sa largeur et son alimentation comptent.
- Bandeau LED : logo lumineux fixe, ou affichage animé ?
- 6 ou 8 boutons par joueur ?

## Étape suivante
Choisir l'écran, imprimer les moyeux et vérifier qu'ils tournent dans une chute de contreplaqué, puis
couper le bois.
