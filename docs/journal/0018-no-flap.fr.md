# 0018 — Le volet supprimé

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Plans prêts, vérifiés par le calcul ; construction à faire |

## Objectif
Le porteur, devant la vue 3D en mouvement : « qu'est-ce que le petit morceau là qui s'ouvre et qui descend
au niveau de l'axe de rotation ? C'est bizarre comme comportement et rajoute encore de la complexité
supplémentaire à l'ensemble ». Supprimer ce morceau.

## D'où venait ce volet
Le vérin était accroché à 48 mm de l'axe. Pendant la rotation, son attache dépassait du dessus du meuble :
il fallait une fente, et un volet pour la cacher. À 30 mm de l'axe, l'attache reste dans l'épaisseur du
côté. La fente et le volet n'ont plus de raison d'être.

## La proposition validée

![Avec et sans volet](../viewer/iter-0018/renders/croquis-sans-volet.jpg)

L'IA a annoncé le prix à payer : 6,5 kg à la main au lieu de 5,3 kg. Réponse du porteur : « oui, vas-y ».

## Ce qui a changé

![Le vérin pendant le retournement](../viewer/iter-0018/renders/verin.gif)

- **Axe droit** : un disque imprimé de 80 mm tourne dans un trou rond. Le vérin est vissé dessus.
- **Vérin** : 800 N et 80 mm de course, avec des embouts plats percés. Deux vis M8 ordinaires remplacent
  les rotules.
- **Dessus du côté droit** : une baguette fixe de 3 mm. Rien ne s'ouvre, rien ne bouge.
- **Plus de trappe** : le côté droit reste ouvert pendant le montage. Le vérin se pose en dernier, puis la
  peau et la porte.
- **À gauche**, le couvercle imprimé ferme maintenant tout le canal des câbles.
- **Glissières** : une bande de feutre au bord des flancs ferme un jeu de 2 mm.

En moins : quatre pièces imprimées, deux rotules, la vis M10, la trappe et ses lattes, le demi-anneau à
découper et son gabarit.

## Décisions

| ID | Décision | Origine | État |
|---|---|---|---|
| D57 | Bouton orange pour libérer le pupitre. | IA, validée par le porteur | En vigueur |
| D58 | Rien ne s'ouvre ni ne bouge sur le dessus pendant la rotation. | Porteur (demande), IA (solution) | En vigueur, remplace le volet de D50 |
| D59 | Vérin à embouts plats, deux vis M8, pas de trappe. | IA | En vigueur |

## Constats
1. **34 vérifications sur 34**, dont deux nouvelles : le vérin reste 5 mm sous le bord à tous les angles, et le
   bois tient autour du disque.
2. **L'effort monte de 52 à 64 N** (6,5 kg). L'IA s'était fixé 60 N : elle a relevé cette limite à 65 N pour
   accepter l'échange.
3. **Le contrôle de visibilité de l'étape 0017 avait un défaut.** Une personne assise pouvait voir un filet de
   glissière, par un jeu de 2 mm. Les points regardés étaient tirés au hasard et l'avaient manqué. Ils sont
   maintenant plus nombreux, et propres à chaque pièce.
4. **Une erreur de l'IA depuis l'étape 0015** : pour poser le vérin par la trappe, il aurait fallu le comprimer
   de 16 mm à la main, alors qu'il pousse avec 70 kg. Son trou se perce maintenant à sa place réelle, vérin
   détendu.
5. **Le vérin existe** : 800 N, 80 mm de course, 245 mm d'axe en axe, au
   [catalogue Buisard](https://www.buisard-distribution.fr/img/cms/BROCHURE%20VERINS%20BD.pdf), référence
   787189.

## Ce qui n'est pas sûr
- Le catalogue ne donne pas le diamètre du tube. Avec 18 mm, il reste moins de 1 mm avant la peau : à
  contrôler à la règle avant de fermer.
- La force du vérin se choisit après avoir pesé la borne.
- À gauche, le bord du moyeu creux dépasse encore de 9 mm pendant la rotation. Il se peint couleur bois.
- Accroupi, on aperçoit toujours le bas des glissières, pupitre sorti.

## Fichiers produits ou modifiés
- `docs/viewer/iter-0018/` (nouveau), `hardware/cad/wood-prototype/`, `hardware/cutting-plans/wood-prototype/`
  (17 pages), `hardware/3d-prints/wood-prototype/` (deux plateaux, 10 h 25, 347 g).
- `docs/wood-prototype.*`, `docs/final-design.*`, `docs/safety.*`, `docs/decisions.*`, `docs/evolution.*`,
  `docs/model.*`, `README*.md`.

## Étape suivante
Imprimer un verrou complet et un loquet de porte, et les essayer dans des chutes. Imprimer aussi les deux
moyeux, et les essayer dans un trou de 80 mm.
