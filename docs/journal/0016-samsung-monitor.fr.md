# 0016 — Écran choisi : Samsung Odyssey G5 S32FG506EU

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Plans adaptés, vérifiés par le calcul ; écran à mesurer à la réception |

## Objectif
Choisir un écran de 32 pouces qui rentre dans la borne, puis adapter les plans à ses vraies dimensions.

## Comment l'écran a été choisi
Critères : plat, 718 mm de large au plus, fixation VESA 100 × 100, dalle IPS, et si possible une
alimentation externe, pour ne pas faire passer du 230 V dans l'axe. Prix relevés le jour même.

| Modèle | Sans pied (mm) | Poids | Alimentation | Prix | Avis |
|---|---|---|---|---|---|
| **Samsung S32FG506EU** | 715 × 418 × 46 | 3,6 kg | Externe | 270 €, en stock | **Retenu** |
| LG 32G620B-B | 714 × 419 × 41 | 4,7 kg | Externe | 300 €, en rupture | Bonne alternative |
| LG 32GS75Q-B | 714 × 428 × 54 | 5,6 kg | Externe | 330 à 350 € | En fin de vie |
| iiyama GB3272QSU-B1 | 717 × 423 × 56 | Non trouvé | Interne | 260 €, en stock | 230 V dans l'axe, trop juste |

## Ce qui a changé dans les plans

![L'écran vu de dos : la traverse laisse libres le bouton et les prises](../viewer/iter-0016/renders/ecran.jpg)

- **Traverse** : 50 mm derrière le cadre au lieu de 90, car l'écran est mince. Ses trous sont plus bas,
  car la fixation est 2,5 cm sous le milieu de l'écran. Elle se règle de 2 cm.
- **Cadre** : la fenêtre passe à 702 × 397 mm, soit l'image plus 2 mm tout autour. L'ancienne cachait
  5 mm d'image de chaque côté.
- **Vérin** : 700 N au lieu de 800, car la partie qui bascule ne pèse plus que 27 kg.
- **Six câbles** au lieu de cinq : le PC et la console restent branchés.
- **Étagères** : un trou de 40 mm au fond à gauche, pour monter les câbles vers la sortie.
- **Une page de plus** : l'écran vu de dos, avec les cotes à contrôler.

## Décisions

| ID | Décision | Origine | État |
|---|---|---|---|
| D51 | Écran Samsung Odyssey G5 S32FG506EU. | Porteur | En vigueur |
| D52 | PC sur DisplayPort et console sur HDMI, branchés ensemble. | IA | Proposée |
| D53 | Le son part de la prise casque de l'écran vers l'ampli. | IA | Proposée |

## Constats
1. **29 vérifications sur 29.** Le faisceau de six câbles passe, avec le même rayon de 61 mm.
2. **Effort** : 52 N à la casquette (5,3 kg), au lieu de 97 N (10 kg) sans vérin.
3. **Une borne plus légère tient moins bien toute seule** : 1 kg de traction suffit à la ramener. Les
   broches sont donc indispensables.
4. **Une erreur de l'étape 0015 est corrigée** : la fenêtre du cadre était plus petite que l'image.

## Ce qui n'est pas sûr
La fiche ne donne ni la place de la fixation, ni celle des prises et du bouton. L'IA les a mesurées sur
une photo de dos, à 5 mm près. **L'écran doit être mesuré avant de couper la traverse et le cadre.**

## Fichiers produits ou modifiés
- `docs/viewer/iter-0016/` (nouveau), `hardware/cad/wood-prototype/`,
  `hardware/cutting-plans/wood-prototype/`.
- `docs/wood-prototype.*`, `docs/final-design.*`, `docs/safety.*`, `docs/decisions.*`,
  `docs/evolution.*`, `docs/model.*`, `README*.md`.
- Les pièces imprimées ne changent pas.

## Étape suivante
Acheter l'écran, le mesurer avec la page 10 des plans, et corriger les cotes si besoin. Imprimer les deux
moyeux et les essayer dans une chute.
