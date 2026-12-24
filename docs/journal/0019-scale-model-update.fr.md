# 0019 — La maquette à jour

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Prête à imprimer, vérifiée par le calcul ; rien n'est encore imprimé |

## Objectif
Le porteur veut lancer l'impression de la maquette. L'IA l'a prévenu : le fichier datait de l'étape 0013. On y
voyait encore le bouton de verrouillage orange sur le côté, écarté depuis. Réponse du porteur : « oui, mets la
maquette à jour avec la dernière version ».

## Avant, après

![À gauche l'étape 0013, à droite l'étape 0019](../viewer/iter-0019/renders/avant-apres.jpg)

| | Étape 0013 | Étape 0019 |
|---|---|---|
| Cotes | Croquis C | Celles du prototype en bois 0018 |
| Côtés | Pleins, avec leviers et loquets | Une joue, un creux de 4 mm, une peau clipsée |
| Axe | Deux tourillons à maneton | Un disque plein à droite, un moyeu creux à gauche |
| Blocage | Un loquet, deux crans et deux ergots | Deux verrous cachés, poussés par le pupitre |
| Pupitre | Tenu par un cran | Tenu par le bouton orange |
| Plaque au sol | Poussée par deux leviers | Tirée à la main |
| Portes | Deux taquets collés à leur dos | Une gâche sous leur chant, rien au dos |
| Butées | Deux pions dans des rainures | Le dos du meuble |
| Pièces | 58 | 51 |

## Le côté droit

![Le vérin factice pendant le retournement](../viewer/iter-0019/renders/verin.gif)

Le vérin coulisse comme le vrai, mais il ne pousse pas : il montre sa place et sa course.

## Le côté gauche

![Le fil dans le moyeu creux, peau retirée](../viewer/iter-0019/renders/cote-gauche.jpg)

Un fil de 1,5 mm passe de l'écran à l'étagère par le moyeu creux, comme les câbles de la vraie borne.

## Le bouton orange

![Le loquet vu de derrière](../viewer/iter-0019/renders/loquet.jpg)

Il marche : il lève un pêne qui tient le pupitre, rentré comme sorti. Deux lames souples, imprimées avec lui,
le font redescendre.

## Décisions

| ID | Décision | Origine | État |
|---|---|---|---|
| D60 | La maquette au 1:5 suit le prototype en bois : mêmes cotes, même mécanisme caché. | Porteur | En vigueur |
| D61 | À cette échelle, des pièces sont simplifiées : vérin factice, verrous sans ressort placés devant l'axe, gâche souple à la place de la clé aimantée. | IA | Proposée |

## Constats
1. **31 vérifications sur 31.** Trois sont nouvelles : 56 cotes comparées à celles du prototype, le passage d'un fil
   de 1,5 mm à trois angles, et le vérin factice qui reste dans le côté.
2. **Le premier calcul en laissait six en échec.** Deux étaient de vrais défauts : un plot barrait la route du fil, et
   le loquet ne pouvait pas entrer à sa place. Ils sont corrigés. Les autres venaient de réglages du contrôle.
3. **Le loquet se voyait par une fente de 0,6 mm** sous la bande des boutons. La bande descend maintenant un peu plus bas.
4. **Impression** : 10 plateaux, 22,7 h et 865 g, plus l'éprouvette (1 h 11, 18 g). Aucun support.

## Ce qui n'est pas sûr
- Les jeux : seule l'éprouvette dira s'ils conviennent à l'imprimante du porteur.
- Les lames du loquet et de la gâche : la force est calculée, pas essayée.
- Dans la fente de 1 mm autour de la borne, on peut deviner le bord des moyeux. Ils sont donc anthracite, comme elle.
- Pupitre sorti, l'encoche du loquet se voit dans le dessus des commandes. Le prototype a la même, de 13 mm.

## Fichiers produits ou modifiés
- `docs/viewer/iter-0019/` (nouveau), `hardware/cad/scale-model-1-5/`, `hardware/3d-prints/scale-model-1-5/`.
- `docs/scale-model.*`, `docs/final-design.*`, `docs/decisions.*`, `docs/evolution.*`, `docs/model.*`.
- La maquette précédente reste dans [`iter-0013`](https://github.com/kevinhusson1/foldcade/tree/iter-0013), fichiers
  d'impression compris.

## Étape suivante
Imprimer le plateau 0, essayer les cinq points de la [notice](../scale-model.md#regler-les-jeux-avec-leprouvette), et
noter ce qui force ou ce qui flotte. Filmer cette première impression.
