# 0007 — Maquette 3D du concept C2 et plaque anti-basculement

| | |
|---|---|
| **Date** | 2026-11-24 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Terminé (concept à relire) |

## Objectif
Revenir à la 3D pour voir le résultat du concept C2 validé en schéma (itération 0006), et
trouver comment intégrer le pied anti-basculement sans gêner les joueurs.

## Demandes du porteur

| ID | Demande | Raison |
|---|---|---|
| D20 | Refaire la maquette 3D animée à partir du schéma validé. | Se rendre compte du résultat. |
| D21 | Le pied anti-basculement ne doit pas gêner pendant la partie. | Confort et sécurité des joueurs. |

## Ce qui a été fait
- [Maquette numérique](../model.md) 3D, itération 0007 : meuble, module qui se retourne
  par l'avant, pupitre-tiroir sur toute la profondeur, portes, verrous, plaque au sol,
  joueurs 5e–95e centile, coupe, transparence, FR/EN.
- La géométrie de côté reprend exactement celle du schéma 0006 (même fonction de calcul) ;
  21 vérifications sont recalculées en direct, dont trois nouvelles : jeu entre module et
  flancs, plaque en retrait du bord du pupitre, passage de porte.
- Rendus des états E0 à E4, d'une vue de profil avec les joueurs et d'une coupe dans
  `docs/viewer/iter-0007/renders/`.
- La maquette publiée a été mise à jour au même lien que la première (itération 0004).

![Pupitre sorti (E4)](../viewer/iter-0007/renders/e4-pupitre-sorti.png)

## La plaque anti-basculement
- **Où** : une plaque métallique de 10 mm d'épaisseur et 560 mm de large, au ras du sol.
  En mode meuble, elle est cachée 58 mm en retrait sous le meuble.
- **Jusqu'où** : elle sort de 200 mm et s'arrête **8 mm en retrait du bord du pupitre**.
  Elle reste sous le pupitre ; les pointes de pied des joueurs sont environ 5 cm plus loin.
- **Comment** : elle sort **toute seule dans les 60 derniers degrés du retournement**,
  tirée par un câble enroulé sur une poulie de l'axe, et un ressort la ramène au
  rangement. On ne peut donc pas l'oublier. Variante à étudier : pédale au pied et verrou
  qui empêche de sortir le pupitre tant que la plaque est rentrée.
- **Efficacité** : avec 750 N au bord du pupitre, la marge au basculement passe de 0,82
  (la borne bascule) à 14,6.

![Profil : joueurs au pupitre, plaque sous le pupitre](../viewer/iter-0007/renders/profil-joueurs.png)

## Constats
1. **L'aspect borne est retrouvé en jeu** : module complet de 1 717 mm, fronton, écran,
   pupitre à 950 mm, sur un meuble en bois.
2. **En mode meuble**, le dessus est le plateau du module retourné (en bois) ; au-dessus
   des portes, la bande de façade est le dos du module, comme une façade de tiroir. Les
   flancs du module (foncés) restent visibles dans les deux angles de cette bande : à
   traiter en finition.
3. **Portes** : elles s'ouvrent à 100° pendant le retournement et forment deux ailes
   devant le meuble ; elles sont refermées en mode borne.
4. **Jeu de 5 mm** entre les flancs du module et ceux du meuble : sous le seuil de
   pincement de 8 mm. C'est aussi là que se logent les verrous, ce qui est très étroit :
   à revoir en LOD1 (encoches ou ergots).
5. **Valeurs inchangées par rapport au schéma 0006** : verrou avant 1 550 N, 4 kg au bord
   suffisent à basculer le module sans verrou, 143 N au fronton sans compensation, 70 kg.
6. **Regard** : -5° pour le 5e centile femme, -31° pour le 95e centile homme : l'écran est
   bas pour les grands gabarits. À arbitrer avec le jeu assis (FP1.14).

## Fichiers produits ou modifiés
- `docs/viewer/iter-0007/index.html`, `docs/viewer/iter-0007/renders/*.png` (nouveaux).
- `docs/model.*` (réécrite pour C2), `docs/schematic.*`, `docs/safety.*`, `docs/index.*`, `docs/journal/index.*`, `mkdocs.yml`, `CHANGELOG.md`.

## Questions ouvertes
- Plaque : entraînement par l'axe (câble et poulie) ou pédale avec verrou ?
- Hauteur d'écran pour les grands gabarits : remonter l'écran (axe ou fronton) ou
  l'incliner davantage ?
- Finition des flancs du module visibles en mode meuble.
- Questions toujours ouvertes : verrous, compensation, PC de 15 L.

## Étape suivante
Maquette en carton au 1:10 des profils pour manipuler le retournement, puis choix des
verrous et de la compensation, avant l'ADR 0004.
