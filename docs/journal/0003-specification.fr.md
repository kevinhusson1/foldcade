# 0003 — Cahier des charges complet

| | |
|---|---|
| **Date** | 2026-11-24 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Terminé (cahier des charges v0.1 à valider) |

## Objectif
Rédiger un cahier des charges complet qui serve de base à la maquette numérique 3D
animée et à la maquette imprimée, et y intégrer les nouvelles demandes du porteur.

## Nouvelles demandes du porteur

| ID | Décision | Raison |
|---|---|---|
| D9 | Le pupitre (joysticks, boutons) **sort comme un tiroir**, très rigide, sans basculement au niveau du pupitre. | Amener les commandes au joueur sans compromettre la stabilité. |
| D10 | Le cahier des charges doit permettre d'obtenir une **vue 3D du projet avec l'animation de fermeture du meuble**. | Visualiser et partager le fonctionnement avant de construire. |
| D11 | Pouvoir **imprimer une maquette simplifiée** en 3D pour manipuler le rabattement du meuble. | Valider la cinématique à la main, à faible coût. |

## Ce qui a été fait
- Rédaction du [cahier des charges](../specification.md) v0.1 (FR/EN), sur le modèle d'un
  cahier des charges fonctionnel : contexte, périmètre, bête à cornes, scénarios
  d'usage, situations de vie, analyse fonctionnelle (6 fonctions principales, 9
  fonctions contraintes), caractérisation avec critères, niveaux et flexibilité,
  livrables, essais de recette, risques, hypothèses, traçabilité, glossaire.
- Le pupitre-tiroir est caractérisé en **FP3** : course 150–300 mm, flèche ≤ 1 mm
  sous 2 × 150 N, aucun jeu perceptible, 750 N au bord avant sans dommage ni
  basculement, fermeture impossible tant qu'il est sorti.
- La maquette numérique est caractérisée en **FC8** : modèle paramétrique libre, six
  états (E0 à E5), animation de la séquence complète, vidéo et visionneuse 3D dans
  la documentation, contrôle des collisions, mannequins ergonomiques, niveaux de détail.
- La maquette imprimée est caractérisée en **FC9** : échelle 1:5 (variante 1:10),
  pièces tenant sur un plateau 220 × 220 mm, générée depuis le même modèle, valide
  la cinématique mais pas la résistance.
- Le concept passe à R1–R17 et D1–D11 ; l'étude, la sécurité, la feuille de route et
  l'accueil de la documentation renvoient au cahier des charges.

## Constats
- Les niveaux chiffrés sont des propositions de départ, à confirmer par l'étude, le
  calcul ou l'essai. Les références de normes (EN 16122, EN 14749, écarts anti-pincement)
  sont à vérifier sur les textes.
- Le pupitre-tiroir déplace le centre de gravité vers l'avant : rigidité et
  non-basculement deviennent des critères de choix majeurs de l'étude.
- Une façade de tiroir crédible peut renforcer l'aspect « buffet » en mode meuble.

## Fichiers produits ou modifiés
- `docs/specification.fr.md`, `docs/specification.en.md` (nouveaux).
- `docs/concept.*`, `docs/study-hybrid-concept.*`, `docs/safety.*`, `docs/roadmap.*`, `docs/index.*`.
- `docs/journal/index.*`, `mkdocs.yml`, `README*`, `CHANGELOG.md`.

## Questions ouvertes
- Validation du cahier des charges v0.1 par le porteur (niveaux et flexibilités).
- Hypothèses H1 à H4, questions Q1 à Q5 du cahier des charges.

## Étape suivante
Valider le cahier des charges, puis lancer l'étude : décomposition fonctionnelle et
tableau morphologique, avec une première maquette numérique LOD0 des concepts.
