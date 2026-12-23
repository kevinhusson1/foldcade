# 0009 — Portes sur toute la hauteur

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Terminé en numérique ; impression à faire |

## Objectif
Cacher aussi le haut du meuble fermé. Sur l'itération 0008, les portes s'arrêtaient 9 cm
sous le dessus et laissaient voir le dos du module.

## Demandes du porteur

| ID | Demande | Raison |
|---|---|---|
| D24 | Les portes font toute la hauteur du meuble. | Le haut de la borne rangée était disgracieux. |
| D25 | Portes d'une seule pièce, plutôt que portes et bandeau assorti. | Aucun trait sur la façade fermée. |

## Le choix à faire
En jeu, le pupitre sort par les 9 cm du haut, là où passent maintenant les portes : elles ne
peuvent plus se refermer pendant qu'on joue. Deux façades ont été maquettées et montrées au
porteur.

| | A. Portes d'une seule pièce (**retenue**) | B. Portes et bandeau fixé au module |
|---|---|---|
| Meuble fermé | Aucun trait | Un trait à 9 cm du haut |
| En jeu | Portes rabattues contre les côtés, intérieur visible | Portes refermées |
| Charnières | 270°, à l'angle du meuble | Ordinaires |
| Place nécessaire | 39 cm libres de chaque côté | Aucune |

![Les deux façades, fermées et en jeu](../viewer/iter-0009/facade-options/comparaison.jpg)

Les deux esquisses 3D sont conservées : [façade A](../viewer/iter-0009/facade-options/a-portes-une-piece/index.html)
et [façade B](../viewer/iter-0009/facade-options/b-bandeau-assorti/index.html), écartée à cause de
son trait horizontal. Seule leur façade est à jour, le reste vient de l'itération 0008.

## Ce qui a été fait
- Portes d'une seule pièce, qui montent de 163 à 182 mm et arrivent au ras du dessus (908 mm
  réels).
- Axe de charnière déplacé à l'angle avant extérieur. Les portes tournent de **270°** et se
  plaquent à 0,3 mm des côtés.
- **Couvre-joint** collé au dos de chaque porte, en haut : il ferme la fente entre la façade
  et le dessus du meuble.
- Taquet de fermeture séparé, pour imprimer les portes à plat sans support.
- [Vue 3D](../viewer/iter-0009/index.html), fichiers d'impression, notice et vérifications
  refaits. L'itération [0008](../viewer/iter-0008/index.html) reste consultable.

![Séquence complète, portes toute hauteur](../viewer/iter-0009/renders/sequence.gif)

| Fermé | Portes en cours d'ouverture |
|---|---|
| ![Meuble fermé](../viewer/iter-0009/renders/meuble.jpg) | ![Portes en cours d'ouverture](../viewer/iter-0009/renders/portes.jpg) |

## Constats
1. **Aucune collision** sur 110 positions, portes comprises, de 0 à 270°.
2. **23 vérifications** sur 23, dont deux nouvelles : portes sur toute la façade, et portes à
   plat contre les côtés.
3. **Impression** : 18,7 h et 713 g pour 9 plateaux (+ 0,2 h et 9 g). 47 pièces au lieu de 43.
4. **Un geste de moins** : on ne referme plus les portes avant de jouer.
5. **Contrepartie** : en jeu, l'intérieur du meuble reste ouvert et le bouton du loquet se
   voit, sur le chant du côté droit. La largeur en jeu passe à 163 mm (815 mm réels).

## Fichiers produits ou modifiés
- `hardware/cad/scale-model-1-5/`, `hardware/3d-prints/scale-model-1-5/`,
  `docs/viewer/iter-0009/` (nouveau), `docs/scale-model.*`.
- `docs/model.*`, `docs/journal/index.*`, `mkdocs.yml`, `CHANGELOG.md`.

## Questions ouvertes
- L'espace ouvert sous le pupitre : le laisser libre pour les jambes, ou y prévoir du
  rangement ?
- Bouton du loquet accessible pendant le jeu : à protéger d'un appui accidentel (FC1.5).

## Étape suivante
Un prototype en bois au mécanisme simplifié, à l'échelle 1.
