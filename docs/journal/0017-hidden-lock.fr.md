# 0017 — Verrous, glissières et loquets cachés

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Plans prêts, vérifiés par le calcul ; à essayer dans une chute avant de construire |

## Objectif
Le porteur, devant la vue 3D : « ce que je trouve dommage c'est de voir les deux éléments de verrouillage à
l'extérieur du meuble ». Trouver une solution qui les cache.

## Le croquis validé

![Les côtés du meuble, avant et après](../viewer/iter-0017/renders/croquis-dehors.jpg)

![Le verrou en coupe, pupitre rentré puis sorti](../viewer/iter-0017/renders/croquis-coupe.jpg)

L'IA a signalé ce qu'on perd : la borne n'est plus bloquée debout pupitre rentré, ni rangée. Elle a aussi
proposé de fermer les portes avec une sécurité magnétique et de cacher les glissières. Réponse du porteur :
« oui je valide, adopte le verrou caché et cache les glissières ».

## Ce qui a changé

![Le pupitre sorti, vu de côté](../viewer/iter-0017/renders/cote.jpg)

- **Verrous** : une vis M12 × 60 dans chaque flanc, à 185 mm derrière l'axe. Un ressort la pousse de 11 mm
  dans le côté du meuble quand le pupitre sort ; une fourchette imprimée la retire quand il rentre. Plus
  aucun trou dans les panneaux extérieurs.
- **Glissières** : une joue de 3 mm sort avec le pupitre et les masque. Elles reposent maintenant sur le
  plateau et ne se vissent qu'à l'arrière, pour laisser passer la joue.
- **Dessus et dessous du pupitre** : un joint brosse de 10 mm ferme la fente, un fond de 3 mm cache les fils.
- **Loquet du pupitre** : une pièce imprimée avec un bouton orange, au milieu de la bande.
- **Portes** : une vis M5 tombe du chant du bas dans une gâche. Une clé à deux aimants la soulève à travers
  le bois.
- **Trappe du vérin** : une pastille cache la vis, encore visible à l'intérieur du meuble.

## Décisions

| ID | Décision | Origine | État |
|---|---|---|---|
| D54 | Verrous cachés, commandés par le pupitre. | Porteur (demande), IA (solution) | En vigueur |
| D55 | Joue, joint brosse et fond autour du pupitre. | IA, validée par le porteur | En vigueur |
| D56 | Portes tenues par deux vis cachées, clé aimantée. | Principe validé par le porteur | En vigueur, à essayer |
| D57 | Bouton orange pour libérer le pupitre, prise USB décalée. | IA | Proposée |

## Constats
1. **33 vérifications sur 33**, dont une nouvelle : 3 200 points de la mécanique environ sont regardés depuis
   dix places, adulte, enfant, de face, de côté et d'en haut. Aucun ne se voit.
2. **Ce contrôle a trouvé trois défauts** que l'IA n'avait pas vus : la vis de la trappe, la fente du loquet et
   un filet de glissière.
3. **Une erreur ancienne est corrigée** : depuis l'étape 0010, la targette du pupitre était vissée derrière la
   bande des boutons, sans moyen de l'attraper, au même endroit que la prise USB.
4. **Un premier essai pinçait les câbles** à 150° : une latte élargie pour loger le verrou les touchait. Le
   verrou a reculé de 7 mm.
5. **Le loquet magnétique du commerce ne convient pas** : il se visse sur la face intérieure de la porte, qui
   se retrouve dehors, porte rabattue. Le modèle consulté est le
   [Revalock](https://www.legallais.com/produit/loqueteau-revalock/41969), pour des portes de 13 à 40 mm.
6. **Les pièces imprimées du verrou** ont été essayées ensemble sur le modèle, pupitre de 0 à 200 mm : rien
   n'accroche.

## Ce qui n'est pas sûr
- La force des ressorts et la levée des vis M5 par l'aimant sont estimées. **À essayer dans une chute.**
- Accroupi, on aperçoit encore le bas des glissières, pupitre sorti.
- Les glissières doivent mesurer 45 mm de haut : à vérifier à l'achat.

## Fichiers produits ou modifiés
- `docs/viewer/iter-0017/` (nouveau), `hardware/cad/wood-prototype/`, `hardware/cutting-plans/wood-prototype/`
  (18 pages), `hardware/3d-prints/wood-prototype/` (deux plateaux, 10 h 30, 345 g).
- `docs/wood-prototype.*`, `docs/final-design.*`, `docs/safety.*`, `docs/decisions.*`, `docs/evolution.*`,
  `docs/model.*`, `README*.md`.

## Étape suivante
Imprimer un verrou complet (fourchette, boîtier, coulisseau) et un loquet de porte, et les essayer dans des
chutes. Acheter l'écran et le mesurer avec la page 10 des plans.
