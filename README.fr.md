<div align="center">

# FoldCade

**Une borne d'arcade open source qui se fond dans votre salon.**
**An open-source arcade cabinet that disappears into your living room.**

[🇬🇧 English](README.md) · 🇫🇷 Français

![statut](https://img.shields.io/badge/statut-concept-orange)
![matériel](https://img.shields.io/badge/mat%C3%A9riel-CERN--OHL--P--2.0-blue)
![logiciel](https://img.shields.io/badge/logiciel-MIT-green)
![docs](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey)

![Le meuble s'ouvre, se retourne et devient une borne d'arcade](docs/viewer/iter-0015/renders/sequence.gif)

**[Voir toute l'évolution du projet, version par version →](docs/evolution.fr.md)**

</div>

## Qu'est-ce que FoldCade ?

FoldCade est une borne d'arcade 2 joueurs, entièrement documentée, constructible
et **modifiable**. Son idée phare : le module d'arcade **se replie** et repose sur
un meuble de rangement en bois. Une fois la partie finie, il ne reste dans la
pièce qu'un joli meuble : une borne *cachée à la vue de tous*.

C'est un **mélange assumé de deux inspirations** :

1. une **borne moderne et refermable** (arcade verticale sur un meuble de rangement
   à double porte, avec de la place pour une console et ses câbles) ;
2. une réalisation **maison de « borne cachée »** qui montre comment fabriquer
   ce type de machine avec des outils courants.

L'objectif est une **proposition propre et originale**, pas une copie : plans
ouverts, nomenclature honnête et guide de montage accessible à tous.

> **Statut : concept / pré-v0.1.** Rien n'est encore validé. Voir la
> [feuille de route](docs/roadmap.fr.md). Ne construisez pas à partir de plans
> non publiés.

## Objectifs

- ✅ 2 joueurs, 1 joystick et 6 à 8 boutons chacun, boutons start / crédit
- ✅ Meuble **posé au sol et déplaçable**, sans fixation murale
- ✅ **PC puissant** : toutes les consoles rétro, PS3, Xbox 360, Switch, voire PS4
- ✅ **Commandes de mouvement** : vraies Wiimotes et capteur intégré
- ✅ Écran, haut-parleurs et ordinateur masqués ou protégés une fois replié
- ✅ Rangement et recharge des manettes dans le meuble
- ✅ **Pupitre-tiroir** rigide qui amène les commandes au joueur
- ✅ **Maquette 3D animée** et **maquette imprimable** pour manipuler la transformation
- ✅ Réalisable avec des **outils de base et une imprimante 3D**, sans CNC
- ✅ Documentation bilingue (FR / EN), nomenclature avec alternatives et prix
- ✅ Sécurité d'abord : secteur, chaleur, stabilité, points de pincement documentés
- ✅ **Journal de bord** public : chaque itération reste visible

## Plan du dépôt

| Dossier | Contenu |
|---|---|
| [`docs/evolution.fr.md`](docs/evolution.fr.md) | **À lire en premier** : toutes les versions, côte à côte |
| [`docs/decisions.fr.md`](docs/decisions.fr.md) | Toutes les décisions, qui les a prises, et les remises en question |
| [`docs/journal/`](docs/journal/index.fr.md) | Journal de bord : le récit et les décisions, étape par étape |
| [`docs/viewer/`](docs/viewer/) | Vues 3D, images et animations de chaque itération |
| [`docs/`](docs/index.fr.md) | Site de documentation (MkDocs, FR + EN) |
| [`hardware/`](hardware/) | CAO, plans de découpe, impressions 3D, électronique, nomenclature, à jour |
| [`software/`](software/) | Notes sur l'image système, configuration, scripts |
| [`assets/`](assets/) | Rendus et photos |
| [`.github/`](.github/) | Modèles d'issues, CI |

Chaque étape a son étiquette, à partir de `iter-0001` : choisissez-la dans le menu des
branches pour voir le dépôt tel qu'il était.

## Pour commencer

1. Lisez le [concept](docs/concept.fr.md), le [cahier des charges](docs/specification.fr.md), le [journal de bord](docs/journal/index.fr.md) et les [règles de sécurité](docs/safety.fr.md).
2. Suivez la [feuille de route](docs/roadmap.fr.md) et choisissez une *good first issue* dans l'onglet Issues.
3. À la sortie : téléchargez le paquet v0.x dans **Releases** (plans de découpe, nomenclature, STL).

## Contribuer

Toutes les compétences sont bienvenues : menuiserie, CAO, électronique,
logiciel, traduction, photo. Voir [CONTRIBUTING.md](CONTRIBUTING.md) et le
[Code de conduite](CODE_OF_CONDUCT.md).

## Licence et attribution

Libre et ouvert, **usage commercial autorisé — à condition de citer la source.**
Détails dans [LICENSE.md](LICENSE.md) et [ATTRIBUTION.md](ATTRIBUTION.md).

| Matériel | Logiciel | Docs et médias |
|---|---|---|
| CERN-OHL-P-2.0 | MIT | CC BY 4.0 |

Ce projet **ne fournit ni jeux ni ROMs**. Voir les [notes juridiques](docs/legal.fr.md).
