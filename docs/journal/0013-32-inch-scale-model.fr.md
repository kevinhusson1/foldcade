# 0013 — Maquette imprimable de la borne 32 pouces

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Terminé en numérique ; impression à faire |

## Objectif
Passer du [croquis C](0012-32-inch-sketches.md) à une maquette imprimable, et répondre à trois
questions de construction : les étagères, la tenue de l'écran, l'aide au levage.

## Demandes du porteur

| ID | Demande | Raison |
|---|---|---|
| D38 | Des étagères dans le bas du meuble, qui ne gênent pas la fermeture. | Y mettre un mini-PC, une console, des manettes USB. |
| D39 | Aucune pièce en métal à fabriquer. | Le porteur travaille le bois, pas l'acier. |

## Ce qui a été fait
- **Modèle au 1:5** de 58 pièces, aux cotes du croquis C : `hardware/cad/scale-model-1-5/`.
- **Fichiers d'impression** pour Bambu Lab A1 : 11 plateaux déjà tranchés, STL, STEP, glTF animé.
- **[Vue 3D](../viewer/iter-0013/index.html)** : fonctionnement, montage en 13 étapes, et une vue de la
  fixation de l'écran.
- **[Notice](../scale-model.md)** refaite, et une page **[version finale](../final-design.md)** pour la
  construction en vrai.

![La borne de 32 pouces se retourne, puis sort son pupitre](../viewer/iter-0013/renders/sequence.gif)

## Les réponses

### Les étagères
Rangée, la borne remplit presque tout le meuble. Mais l'écran regarde alors le dos et laisse un
creux que rien ne traverse. Deux étagères de 20 cm de profondeur y tiennent, appareils en place.

![Borne rangée, en coupe](../viewer/iter-0013/renders/etageres-rangees.jpg)

### L'écran
Une traverse en contreplaqué entre les deux flancs, quatre vis VESA, et des tasseaux dessous,
dessus et derrière, car l'écran se range tête en bas. Un cadre cache son bord.

![Montage de l'écran](../viewer/iter-0013/renders/montage-ecran.jpg)

### L'aide au levage
Deux vérins à gaz du commerce, vissés sur le bois. Par le calcul, l'effort à la poignée passe de
113 à 44 N, soit de 11 à 4,5 kg environ. Elle n'est pas reproduite sur la maquette.

![Vérins et effort](../viewer/iter-0013/renders/aide-levage.fr.svg)

## Décisions

| ID | Décision | Origine | État |
|---|---|---|---|
| D40 | L'ordinateur va sur une étagère, il ne se retourne plus avec la borne. | IA | Proposée |
| D41 | L'écran est vissé sur une traverse en bois, entre les deux flancs. | IA | Proposée |
| D42 | Deux vérins à gaz, et des côtés en une seule planche avec 22 mm d'espace. | IA | À valider |

## Constats
1. **Aucune collision** sur 110 positions. La borne passe au plus près à 14 mm réels des étagères
   chargées.
2. **26 vérifications sur 26**, dont trois nouvelles : passage devant les étagères, place pour les
   appareils, écran entre les flancs.
3. **Impression** : 22,1 h et 847 g, sous les limites de 24 h et 1 kg (FC9.7).
4. **L'équilibre est bon malgré la casquette** : borne droite, le module repose seul sur sa butée.
5. **Le premier calcul des vérins était faux.** L'IA avait trouvé 11 N, mais le vérin traversait la
   vis d'axe. En l'écartant de 23 mm, le résultat réaliste est de 44 N.
6. **Avec 22 mm d'espace, plus besoin de double côté creux.** C'est justement la partie jugée trop
   complexe à l'étape 0010.

## Ce que la maquette ne montre pas
- Les vérins, les câbles et les efforts, qui ne se transposent pas à l'échelle (FC9.9).
- Les côtés simples de la version finale : elle garde les côtés doubles des étapes précédentes.

## Fichiers produits ou modifiés
- `docs/viewer/iter-0013/`, `docs/final-design.*`, `hardware/cad/lift-assist/` (nouveaux).
- `hardware/cad/scale-model-1-5/`, `hardware/3d-prints/scale-model-1-5/`, `docs/scale-model.*`.
- `docs/decisions.*`, `docs/evolution.*`, `docs/index.*`, `docs/journal/index.*`, `README*.md`,
  `hardware/README.md`, `mkdocs.yml`, `CHANGELOG.md`.

## Questions ouvertes
- Adopter les côtés simples et les vérins (D42) ?
- Bandeau LED : logo lumineux fixe, ou affichage animé ?
- Modèle exact de l'écran : son épaisseur fixe la place des tasseaux.

## Étape suivante
Imprimer l'éprouvette, puis la maquette. Refaire ensuite les plans du prototype en bois en
32 pouces, avec ou sans vérins selon D42.
