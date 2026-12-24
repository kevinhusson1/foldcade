# Journal de bord

Le journal trace **chaque étape** du travail sur FoldCade, dans l'ordre, pour que
toutes les itérations restent visibles : ce qui a été essayé, décidé, abandonné, et
pourquoi. Il sert de mémoire au projet et de point d'entrée pour toute personne
qui veut nous rejoindre.

## Entrées

| N° | Date | Titre | Jalon | Résultat |
|---|---|---|---|---|
| [0001](0001-reference-analysis.md) | 2026-11-24 | Analyse des références | v0.0 | Spécifications de Swap Arcade et mécanisme de Chappel établis |
| [0002](0002-scoping.md) | 2026-11-24 | Cadrage du besoin | v0.0 | Meuble posé au sol et déplaçable, mini-PC puissant, commandes de mouvement, outils de base + impression 3D |
| [0003](0003-specification.md) | 2026-11-24 | Cahier des charges complet | v0.0 | Cahier des charges v0.1 : pupitre-tiroir rigide, maquette 3D animée, maquette imprimée 1:5 |
| [0004](0004-digital-model.md) | 2026-11-24 | Maquette numérique animée (LOD0) | v0.0 | Concept de travail C1 animé E0–E5, 20 vérifications en direct, stabilisateur indispensable |
| [0005](0005-flip-schematic.md) | 2026-11-24 | Retournement par l'avant : schéma cinématique | v0.0 | C1 écarté ; concept C2 (retournement autour d'un axe central) validé en schéma 2D ; verrou haut obligatoire |
| [0006](0006-split-module.md) | 2026-11-24 | Module moitié écran, moitié pupitre | v0.0 | Tiroir sur toute la profondeur, 445 mm de plateau devant l'écran, axe sur tourillons dans les flancs |
| [0007](0007-c2-3d-model.md) | 2026-11-24 | Maquette 3D du concept C2 et plaque anti-basculement | v0.0 | Aspect borne retrouvé ; plaque au sol sous le pupitre, sortie par le retournement |
| [0008](0008-printed-scale-model.md) | 2026-12-23 | Maquette fonctionnelle imprimable au 1:5 | v0.0 | 43 pièces pour Bambu Lab A1, vue 3D du montage ; levier au lieu du câble, verrou par le pupitre |
| [0009](0009-full-height-doors.md) | 2026-12-23 | Portes sur toute la hauteur | v0.0 | Portes d'une seule pièce, rabattues à 270° contre les côtés ; bandeau assorti écarté |
| [0010](0010-simple-wooden-prototype.md) | 2026-12-23 | Prototype en bois à mécanisme simplifié | v0.0 | Côtés en une planche, axe en vis M12, cales et broches ; plans cotés, 3 panneaux ; version finale conservée |
| [0011](0011-project-evolution.md) | 2026-12-23 | Retracer l'évolution du projet | v0.0 | Page d'évolution en images, une étiquette par étape, idées écartées conservées |
| [0012](0012-32-inch-sketches.md) | 2026-12-23 | Croquis de la borne 32 pouces | v0.0 | Trois silhouettes comparées ; C retenue : grande casquette, son et LED au-dessus de l'écran ; registre des décisions |
| [0013](0013-32-inch-scale-model.md) | 2026-12-23 | Maquette imprimable de la borne 32 pouces | v0.0 | 58 pièces, 11 plateaux ; étagères derrière l'écran rangé, traverse VESA ; vérins à gaz proposés |
| [0014](0014-32-inch-wood-prototype.md) | 2026-12-24 | Prototype en bois 32 pouces, mécanisme apparent | v0.0 | Plans complets, puis **écarté** : câbles et vérins visibles borne ouverte |
| [0015](0015-hidden-mechanism.md) | 2026-12-24 | Câbles et vérin cachés dans les côtés | v0.0 | Axe creux pour les câbles, un vérin dans le côté droit ; 16 pages de plans, 29 vérifications |
| [0016](0016-samsung-monitor.md) | 2026-12-24 | Écran choisi : Samsung S32FG506EU | v0.0 | Traverse, cadre et vérin adaptés ; six câbles, PC et console ; 17 pages de plans |
| [0017](0017-hidden-lock.md) | 2026-12-24 | Verrous, glissières et loquets cachés | v0.0 | Le pupitre verrouille la borne ; joues sur les glissières ; clé aimantée pour les portes ; 18 pages de plans |
| [0018](0018-no-flap.md) | 2026-12-24 | Le volet supprimé | v0.0 | Le vérin est vissé sur un disque ; plus de fente, de volet ni de trappe ; 17 pages de plans |
| [0019](0019-scale-model-update.md) | 2026-12-24 | La maquette à jour | v0.0 | Maquette au 1:5 redessinée d'après le prototype 0018 : 51 pièces, 11 plateaux, mécanisme caché |

## Règles

1. **Une entrée par étape** terminée (ou séance de travail significative), numérotée
   `NNNN`. Un numéro n'est jamais réattribué.
2. **On ne réécrit pas une entrée publiée.** Une correction de fond se fait dans une
   nouvelle entrée, ou dans une note « Mise à jour (date) » ajoutée en bas. Les
   coquilles peuvent être corrigées.
3. **Chaque entrée** donne l'objectif, ce qui a été fait, les constats, les décisions,
   les fichiers produits ou modifiés et l'étape suivante.
4. **Les itérations de conception ne s'écrasent pas** : croquis, rendus, maquettes et
   fichiers CAO restent accessibles par itération. Les maquettes numériques, leurs rendus
   et les variantes rejetées vont dans `docs/viewer/iter-NNNN/`, les photos dans
   `docs/media/NNNN/`, avec la raison du rejet dans l'entrée. `hardware/` contient la
   version à jour ; les précédentes se retrouvent par leur étiquette (règle 8).
5. **Les décisions structurantes deviennent des ADR** (`docs/design-decisions/`). Un
   ADR remplacé prend le statut « Remplacé par ADR XXXX » ; il n'est jamais supprimé.
6. **Bilingue** FR/EN, comme le reste de la documentation.
7. **Git** : un commit (ou une pull request) par entrée, par exemple
   `docs(journal): 0003 décomposition fonctionnelle`. L'historique Git reste la
   trace complète ; le journal en est le résumé lisible.
8. **Une étiquette Git par entrée**, `iter-NNNN`, posée sur son commit et jamais déplacée.
   Chaque nouvelle entrée ajoute aussi sa ligne à la page [Évolution du projet](../evolution.md).
9. **Chaque décision a sa ligne** dans le [registre des décisions](../decisions.md), avec son
   numéro, son origine et son état. Une décision remise en question garde sa ligne et renvoie
   vers celle qui la remplace.

## Modèle d'entrée

```markdown
# NNNN — Titre

| | |
|---|---|
| **Date** | AAAA-MM-JJ |
| **Jalon** | v0.x |
| **Auteurs** | … |
| **Statut** | En cours / Terminé |

## Objectif
## Ce qui a été fait
## Constats
## Décisions
## Fichiers produits ou modifiés
## Questions ouvertes
## Étape suivante
```
