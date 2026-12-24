# Maquette numérique

!!! warning "Concept en cours de validation, pas un plan"
    Cette maquette anime le concept **C2** validé en [schéma cinématique](schematic.md) :
    une borne complète qui se retourne par l'avant dans un meuble. Volumes simplifiés
    (LOD0), masses estimées, verrous et câble de la plaque figurés seulement. Le mécanisme
    sera acté dans l'ADR 0004. Ne construisez pas d'après ce modèle.

<iframe src="../../viewer/iter-0007/index.html?lang=fr" title="Maquette 3D FoldCade, itération 0007" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Ouvrir la maquette en plein écran](viewer/iter-0007/index.html){ target="_blank" } ·
itération 0007 · [entrée de journal](journal/0007-c2-3d-model.md)

## Utilisation

- **Ouvrir**, **Ranger** et **Boucle** jouent la séquence ; le curseur s'arrête n'importe
  où. Les pastilles **E0 à E4** sont les états : meuble fermé, portes ouvertes,
  retournement, borne, pupitre sorti.
- Glisser pour tourner, molette ou pincement pour zoomer, clic droit pour déplacer. Les
  boutons **3/4**, **Face**, **Profil** et **Dessus** replacent la caméra.
- **Coupe médiane** montre le profil intérieur, **Transparence** les mécanismes,
  **Joueurs** place un 5e centile femme et un 95e centile homme au pupitre sorti.
- **Paramètres** : 12 réglages ; le modèle se reconstruit et les 21 vérifications suivent.
  La géométrie de côté est la même que celle du schéma 0006.

## Le concept C2 en 3D

| Élément | Principe |
|---|---|
| Meuble | 950 × 760 × 500 mm, deux portes, roulettes basses cachées par les flancs. Pas de dessus : c'est le plateau du module retourné qui le forme. |
| Module | Écran 27" et fronton sur la moitié arrière, pupitre sur la moitié avant. Il tourne de 180° autour d'un axe porté par des tourillons dans les flancs, à 905 mm. |
| Pupitre-tiroir | Sur toute la profondeur du module ; il sort de 220 mm, sa partie en bois plein sort de sous l'écran. |
| Verrous | Verrous de position haute à l'avant, butées arrière, entre le flanc du module et celui du meuble (5 mm de jeu de chaque côté). |
| Plaque anti-basculement | Plaque métallique de 10 mm au ras du sol, 560 mm de large, cachée sous le meuble en mode meuble. Elle **sort toute seule dans les 60 derniers degrés du retournement**, tirée par un câble enroulé sur l'axe, et rentre au rangement. Elle s'arrête **8 mm en retrait du bord du pupitre** : elle reste dans l'espace sous le pupitre, là où les pieds ne vont pas. |

En mode borne : 1 717 mm de haut, pupitre à 950 mm, centre de l'écran à 1 376 mm.

## Pourquoi la plaque ne gêne pas

Debout, un joueur se place avec la pointe des pieds environ 5 cm devant le bord du
pupitre. La plaque s'arrête juste avant ce bord : elle est sous le pupitre, jamais sous
les pieds, et personne ne marche à cet endroit pour passer. Elle fait 10 mm d'épaisseur,
avec un nez orange visible et des patins en caoutchouc. Elle suffit à la stabilité : avec
750 N au bord du pupitre, la marge passe de 0,82 (la borne bascule) à 14,6.

Pour qu'on ne puisse pas l'oublier, elle est entraînée par le retournement lui-même :
une poulie sur l'axe enroule un câble qui tire la plaque quand le module arrive debout ;
un ressort la ramène au rangement. Variante plus simple à étudier : une pédale au pied,
avec un verrou qui empêche de sortir le pupitre tant que la plaque est rentrée.

## Rendus de l'itération 0007

| | |
|---|---|
| ![E0 meuble fermé](viewer/iter-0007/renders/e0-meuble-ferme.png) | ![E1 portes ouvertes](viewer/iter-0007/renders/e1-portes-ouvertes.png) |
| ![E2 retournement](viewer/iter-0007/renders/e2-retournement.png) | ![E3 borne](viewer/iter-0007/renders/e3-borne.png) |
| ![E4 pupitre sorti](viewer/iter-0007/renders/e4-pupitre-sorti.png) | ![Profil, joueurs au pupitre et plaque au sol](viewer/iter-0007/renders/profil-joueurs.png) |

## Ce que la maquette imprimable a changé (itération 0008)

La [maquette imprimable au 1:5](scale-model.md) dessine les vraies pièces du mécanisme. Trois
points de cette page y sont corrigés : la plaque est poussée par un **levier** caché dans le
flanc (le câble demanderait une poulie de 458 mm), elle avance pendant tout le retournement,
et les flancs doubles portent la largeur à **778 mm**.
Détails dans l'[entrée 0008](journal/0008-printed-scale-model.md).

Depuis l'itération 0009, les portes couvrent **toute la hauteur** et s'ouvrent à 270° contre les
côtés ; elles restent ouvertes en jeu. Détails dans l'[entrée 0009](journal/0009-full-height-doors.md).

**La borne actuelle a changé** : écran de 32 pouces, casquette, étagères. Voir la
[maquette imprimable](scale-model.md), itération 0019. Cette page garde le concept d'origine en 27 pouces.

## Itérations

Chaque itération reste consultable ; une nouvelle itération crée un nouveau dossier
`docs/viewer/iter-NNNN/` et une entrée de journal.

| Itération | Date | Niveau | Contenu | Journal |
|---|---|---|---|---|
| [0019](viewer/iter-0019/index.html) | 2026-12-24 | Pièces, 1:5 | [Maquette imprimable](scale-model.md) à jour : mécanisme caché, mêmes cotes que le prototype 0018 | [0019](journal/0019-scale-model-update.md) |
| [0018](viewer/iter-0018/index.html) | 2026-12-24 | Plans, 1:1 | [Prototype en bois](wood-prototype.md) 32 pouces : volet supprimé, vérin sur un disque | [0018](journal/0018-no-flap.md) |
| [0017](viewer/iter-0017/index.html) | 2026-12-24 | Plans, 1:1 | [Prototype en bois](wood-prototype.md) 32 pouces : verrous, glissières et loquets cachés | [0017](journal/0017-hidden-lock.md) |
| [0016](viewer/iter-0016/index.html) | 2026-12-24 | Plans, 1:1 | [Prototype en bois](wood-prototype.md) 32 pouces, dessiné autour du Samsung S32FG506EU | [0016](journal/0016-samsung-monitor.md) |
| [0015](viewer/iter-0015/index.html) | 2026-12-24 | Plans, 1:1 | [Prototype en bois](wood-prototype.md) 32 pouces : câbles et vérin cachés dans les côtés | [0015](journal/0015-hidden-mechanism.md) |
| [0014](viewer/iter-0014/index.html) | 2026-12-24 | Plans, 1:1 | Prototype en bois 32 pouces, vérins et câbles apparents (écarté) | [0014](journal/0014-32-inch-wood-prototype.md) |
| [0013](viewer/iter-0013/index.html) | 2026-12-23 | LOD1, 1:5 | [Maquette imprimable](scale-model.md) de la borne 32 pouces : grande casquette, étagères | [0013](journal/0013-32-inch-scale-model.md) |
| [0012](viewer/iter-0012/index.html) | 2026-12-23 | Croquis | Trois silhouettes de borne 32 pouces | [0012](journal/0012-32-inch-sketches.md) |
| [0010](viewer/iter-0010/index.html) | 2026-12-23 | Plans, 1:1 | [Prototype en bois](wood-prototype.md) : mécanisme simplifié, plans cotés, montage pas à pas | [0010](journal/0010-simple-wooden-prototype.md) |
| [0009](viewer/iter-0009/index.html) | 2026-12-23 | LOD1, 1:5 | Maquette imprimable : portes sur toute la hauteur, ouvertes à 270° | [0009](journal/0009-full-height-doors.md) |
| [0008](viewer/iter-0008/index.html) | 2026-12-23 | LOD1, 1:5 | Maquette imprimable : pièces réelles, mécanisme complet, montage pas à pas | [0008](journal/0008-printed-scale-model.md) |
| [0007](viewer/iter-0007/index.html) | 2026-11-24 | LOD0 | Concept C2 : retournement par l'avant, module moitié écran moitié pupitre, plaque anti-basculement | [0007](journal/0007-c2-3d-model.md) |
| [0004](viewer/iter-0004/index.html) | 2026-11-24 | LOD0 | Concept C1, **écarté** : tête qui monte (perd l'aspect borne en jeu) | [0004](journal/0004-digital-model.md) |

Les schémas 2D (itérations 0005 et 0006) sont sur la page [schéma cinématique](schematic.md).

## Limites

- LOD0 : volumes simplifiés, pas de quincaillerie ni de câblage ; poulie et câble de la
  plaque non dessinés.
- Masses estimées ; compensation du poids supposée idéale.
- Collisions vérifiées en vue de côté (schéma) ; la largeur est traitée par construction
  (module entre les flancs, 5 mm de jeu).
- Joueurs approximatifs (proportions moyennes), à vérifier avec ISO 7250 ou DINED.
- Vidéo (GIF) et export glTF prévus par FC8.5 : produits pour la [maquette imprimable](scale-model.md), pas pour celle-ci.

La maquette est un fichier HTML unique (three.js 0.160 chargé depuis jsDelivr). Licence du
modèle : CERN-OHL-P-2.0 ; code : MIT.
