# Schéma cinématique

!!! warning "Concept en cours de validation"
    Ce schéma valide le **principe** du concept C2 avant toute nouvelle 3D. Vue de côté
    seulement, masses estimées, compensation idéale. Ne construisez pas d'après ce schéma.

<iframe src="../../viewer/iter-0006/index.html?lang=fr" title="Schéma cinématique FoldCade, itération 0006" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Ouvrir le schéma en plein écran](viewer/iter-0006/index.html){ target="_blank" } ·
itération 0006 · [entrée de journal](journal/0006-split-module.md)

## Le concept C2

Une borne complète, comme le projet Kickstarter de référence, qui se range dans un
meuble bas. Le **module d'arcade** (écran, fronton, pupitre, PC) tourne de 180° autour
d'un **axe central** et se range tête en bas dans le meuble, **par l'avant** : rien ne
passe derrière, le meuble reste contre le mur.

| Élément | Principe |
|---|---|
| Axe | Au milieu de la profondeur intérieure, à 905 mm. En mode borne, le dessous du plateau du module est 45 mm sous l'axe. |
| Dessus du meuble | Une fois retourné, le plateau du module devient le dessus du meuble, à 950 mm. |
| Portes | Ouvertes pendant le retournement, fermées dans les deux modes. Au-dessus des portes, la bande de façade est le pupitre (mode borne) ou le dos du module (mode meuble). |
| Partage du module | **Moitié arrière pour l'écran, moitié avant pour le pupitre** (225 mm chacune). Le bas de l'écran est au droit de l'axe. |
| Pupitre | Un tiroir sur **toute la profondeur** du module : la moitié avant porte les commandes, la moitié arrière en bois plein est cachée sous l'écran. Il sort de 220 mm, la largeur de la zone sous l'écran, sur des rails à blocage automatique (glissières à verrouillage ouvert et fermé, doigt d'indexage contre le jeu). Sorti, il reste guidé sur la moitié de sa longueur et offre 445 mm devant l'écran. |
| Axe et tiroir | L'axe tombe à la hauteur du tiroir : il est porté par des tourillons dans les flancs du module, et le tiroir passe entre eux. |
| Électronique | Écran, pupitre et PC sont dans le module : seul le câble secteur passe par l'axe. |
| Compensation | Vérins à gaz ou ressorts à l'axe pour que l'effort de manœuvre reste sous 100 N. |
| Stabilisateur | Une plaque au ras du sol sort sous le pupitre à la fin du retournement et reste en retrait de son bord : voir la [maquette numérique](model.md#pourquoi-la-plaque-ne-gene-pas). |

Valeurs de départ : meuble **950 × 500 mm** (hauteur × profondeur), borne **1 717 mm**,
pupitre à **950 mm**, centre de l'écran à **1 376 mm**, écran 27" incliné de 12°, masse
estimée **70 kg** dont 38 kg pour le module. Il faut **564 mm** libres devant le meuble
pendant la manœuvre.

## Bloquer la position haute

Debout, le module est instable : son centre de gravité est juste derrière l'axe, et
**4 kg posés au bord du pupitre sorti suffisent à le faire basculer** vers l'avant. Avec
750 N au bord, le verrou avant doit reprendre environ **1 550 N**. Les efforts doivent
passer dans des verrous dimensionnés, jamais dans l'axe seul.

Vu de côté, une butée fixe sous le plateau se trouve dans la zone balayée par le module
en fin de retournement. Butées et verrous doivent donc être **escamotables**, ou placés
**entre le flanc du module et le flanc du meuble**, sur des ergots qui ne repassent pas
devant eux.

| Piste | Principe | À vérifier |
|---|---|---|
| Verrous automatiques | Un pêne à ressort de chaque côté s'enclenche seul sur un ergot du module quand il arrive debout ; chacun reprend tout l'effort ; déverrouillage volontaire en deux gestes. | Dimension des ergots (cisaillement), accès au levier |
| Verrou par le tiroir | Sortir le pupitre pousse une barre dans le meuble : en position de jeu, le module est verrouillé une fois de plus. Le pupitre ne sort que si les verrous sont engagés. | Course de la barre, jeu |
| Indexage à l'axe | Un disque fixé à l'axe, avec un doigt à ressort qui tombe dans une encoche à 0° et à 180°. | Effort repris par le doigt |
| Témoin visible | Repère rouge ou vert près du levier : on voit si la borne est verrouillée. | Lisibilité |

L'étude retiendra une combinaison avec **au moins deux blocages indépendants** en mode
borne (FP2.8).

## Utilisation

- **Ouvrir**, **Ranger** et **Boucle** jouent la séquence E0 à E4 ; le curseur s'arrête
  n'importe où.
- **Positions intermédiaires** montre le module tous les 30°, **Trajectoires** la course
  du fronton et du bord du pupitre, et le cercle balayé en pointillé.
- **Paramètres** : 15 cotes et réglages, dont la part écran / pupitre ; le schéma et les
  19 vérifications suivent.
  Le vert indique le verrou engagé, le rouge le verrou ouvert. Le triangle marque la
  butée arrière, le point G le centre de gravité du module.

## Rendus de l'itération 0006

| | |
|---|---|
| ![E0 meuble fermé](viewer/iter-0006/renders/e0-meuble-ferme.png) | ![E2 retournement](viewer/iter-0006/renders/e2-retournement.png) |
| ![E3 borne](viewer/iter-0006/renders/e3-borne.png) | ![E4 pupitre sorti](viewer/iter-0006/renders/e4-pupitre-sorti.png) |

![Enveloppe balayée pendant le retournement](viewer/iter-0006/renders/enveloppe-bascule.png)

## Itérations

| Itération | Date | Type | Contenu | Journal |
|---|---|---|---|---|
| [0006](viewer/iter-0006/index.html) | 2026-11-24 | Schéma 2D | Module moitié écran, moitié pupitre ; tiroir sur toute la profondeur | [0006](journal/0006-split-module.md) |
| [0005](viewer/iter-0005/index.html) | 2026-11-24 | Schéma 2D | Concept C2 : retournement par l'avant, pupitre-tiroir dans le module | [0005](journal/0005-flip-schematic.md) |

Le concept précédent (C1, tête qui monte) reste consultable dans la
[maquette numérique](model.md), itération 0004.

## Limites

- Vue de côté : largeur, flancs et position des verrous en largeur non traités.
- Masses estimées, compensation supposée idéale (elle suit exactement le poids).
- Hauteur des yeux à 93,3 % de la stature (5e centile femme 1 530 mm, 95e centile homme
  1 880 mm), à vérifier.
- Stabilité statique dans le plan de côté ; aucun calcul de résistance.
