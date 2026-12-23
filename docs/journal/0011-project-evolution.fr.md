# 0011 — Retracer l'évolution du projet

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Terminé |

## Objectif
Pouvoir raconter tout le projet plus tard, notamment en vidéo : la conception, le prototype,
puis la version finale.

## Demandes du porteur

| ID | Demande | Raison |
|---|---|---|
| D28 | Chaque étape et chaque version est conservée, idées écartées comprises. | Montrer ce qui a été essayé, pas seulement le résultat. |
| D29 | Le dépôt GitHub est organisé pour retracer cette évolution. | Préparer des vidéos de présentation. |

## Ce qui a été fait
- **[Évolution du projet](../evolution.md)** : les versions côte à côte en images, le résumé
  des étapes, les idées écartées et ce qu'il faut filmer sur le moment.
- **Une étiquette Git par étape**, `iter-0001` à `iter-0011` : on rouvre le dépôt tel qu'il
  était, avec ses fichiers d'impression et ses plans.
- **Règles du [journal](index.md)** complétées : étiquettes, photos, variantes écartées.
- Page d'accueil du dépôt : une animation et un lien direct vers l'évolution.

## Constats
1. **Une version était menacée.** Les fichiers d'impression de l'étape 0008 ont été remplacés
   par ceux de la 0009, au même endroit. Ils restaient dans l'historique Git, mais sans repère
   pour les retrouver. L'étiquette `iter-0008` les rend accessibles en un clic.
2. **Les deux façades de l'étape 0009** n'existaient que dans des fichiers temporaires. Elles
   sont maintenant dans `docs/viewer/iter-0009/facade-options/`.
3. **Les étapes 0001 et 0002** ont été enregistrées ensemble : leurs deux étiquettes désignent la
   même version du dépôt.
4. **Pas de copie de dossiers.** Dupliquer les fichiers de fabrication à chaque étape alourdirait
   le dépôt et ferait courir le risque d'imprimer une vieille version.

## Fichiers produits ou modifiés
- `docs/evolution.*` (nouveau), `docs/journal/index.*`, `docs/index.*`, `mkdocs.yml`,
  `README.md`, `README.fr.md`, `hardware/README.md`, `assets/README.md` (nouveau), `CHANGELOG.md`.

## Étape suivante
Imprimer l'éprouvette de la maquette et construire le prototype, en photographiant chaque
étape.
