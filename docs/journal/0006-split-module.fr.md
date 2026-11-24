# 0006 — Module moitié écran, moitié pupitre

| | |
|---|---|
| **Date** | 2026-11-24 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Terminé (schéma à valider) |

## Objectif
Intégrer au schéma cinématique du concept C2 une nouvelle répartition du module
proposée par le porteur, et en mesurer les effets.

## Décision du porteur

| ID | Décision | Raison |
|---|---|---|
| D19 | Dans le module qui bascule, l'écran occupe **la moitié arrière** et le pupitre **la moitié avant**. Le pupitre devient un tiroir sur toute la profondeur : sa partie arrière, **en bois plein, est cachée sous l'écran**, et il sort de la largeur de la zone sous l'écran. | Agrandir la zone de jeu tout en gardant un tiroir bien guidé. |

## Ce qui a été fait
- Nouvelle itération du [schéma cinématique](../schematic.md) (0006), l'itération 0005
  étant conservée. Ajout d'un réglage « part écran / pupitre » et de deux vérifications :
  la répartition des profondeurs et le guidage du tiroir sorti.
- Le PC est désormais placé dans la zone écran, sur un plancher au-dessus du tiroir,
  sous et derrière l'écran.
- Rendus des états dans `docs/viewer/iter-0006/renders/`. Le schéma publié a été mis à jour.

![Pupitre sorti (E4), itération 0006](../viewer/iter-0006/renders/e4-pupitre-sorti.png)

## Constats
1. **Répartition** : 225 mm pour l'écran, 225 mm pour le pupitre ; le bas de l'écran
   tombe au droit de l'axe. Les hauteurs ne changent pas : meuble 950 mm, borne 1 717 mm,
   pupitre 950 mm, centre de l'écran 1 376 mm.
2. **Zone de jeu** : 225 mm de commandes et, pupitre sorti de 220 mm, 445 mm de plateau
   devant l'écran (contre 300 mm de pupitre dans l'itération 0005).
3. **Guidage** : sorti, le tiroir reste engagé sur 220 mm, la moitié de sa longueur. Les
   rails courent sur toute la profondeur du module.
4. **L'axe tombe à la hauteur du tiroir** (remarque du porteur sur le schéma) : il doit être
   porté par des tourillons dans les flancs du module, et le tiroir passe entre eux. Les
   paliers se montent côté extérieur des flancs, les glissières côté intérieur.
5. **Verrou de la position haute** : le centre de gravité se rapproche de l'axe ; 43 N
   (4 kg) au bord du pupitre sorti suffisent à faire basculer le module, et le verrou avant
   reprend environ 1 550 N. Le verrouillage reste obligatoire.
6. **Stabilité du meuble** : 0,82 sans stabilisateur (basculement), 6,3 avec 150 mm de pied.
7. **Manœuvre** : 143 N au fronton sans compensation, au moins 30 % de compensation pour
   rester sous 100 N. Masse estimée 70 kg, dont 38 kg pour le module.
8. **PC** : un PC compact de 13–15 L (160 × 260 mm en coupe) manque de 9 mm sous et
   derrière l'écran. Un léger ajustement suffit (fronton, inclinaison ou part de l'écran),
   sinon un mini-PC.
9. **Regard** : -4° pour le 5e centile femme, -26° pour le 95e centile homme.

## Fichiers produits ou modifiés
- `docs/viewer/iter-0006/index.html`, `docs/viewer/iter-0006/renders/*.png` (nouveaux).
- `docs/schematic.*`, `docs/journal/index.*`, `mkdocs.yml`, `CHANGELOG.md`.

## Questions ouvertes
- Garder exactement 50 / 50, ou ajuster pour loger un PC de 15 L ?
- Panneau du pupitre : la partie bois sortie sert-elle d'appui des poignets, ou faut-il y
  prévoir un revêtement ?
- Questions de l'entrée 0005 toujours ouvertes : verrouillage, compensation, stabilisateur.

## Étape suivante
Maquette en carton au 1:10 des profils de l'itération 0006 pour manipuler le
retournement et la sortie du tiroir.
