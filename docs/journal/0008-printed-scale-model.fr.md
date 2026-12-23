# 0008 — Maquette fonctionnelle imprimable au 1:5

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Terminé en numérique ; impression à faire |

## Objectif
Passer du concept C2 en volumes simplifiés à une maquette que l'on tient en main : pièces
imprimables sur une Bambu Lab A1, qui reproduisent toute la transformation (FC9).

## Demandes du porteur

| ID | Demande | Raison |
|---|---|---|
| D22 | Une vue 3D et un modèle imprimable sur Bambu Lab A1. | Disposer d'une maquette de fonctionnement de la borne. |
| D23 | Proposer librement des améliorations de concept et d'aspect. | Faire avancer le concept en même temps que la maquette. |

## Ce qui a été fait
- **Modèle paramétrique** de 43 pièces, en Python (build123d), à partir de la même table de
  cotes que la maquette 0007 : `hardware/cad/scale-model-1-5/`.
- **Fichiers d'impression** : projet Bambu Studio de 10 plateaux déjà tranchés, STL, STEP et
  glTF animé, dans `hardware/3d-prints/scale-model-1-5/`.
- **[Vue 3D](../viewer/iter-0008/index.html)** qui affiche les pièces réelles des fichiers
  STL : fonctionnement, montage en 12 étapes, mécanisme à nu, liste des pièces, plateaux et
  vérifications, FR/EN.
- **[Notice d'impression et de montage](../scale-model.md)**.
- **21 vérifications** automatiques sur les maillages imprimés, dont 99 positions de la
  séquence et le trajet de mise en place de chaque pièce.

![Séquence complète](../viewer/iter-0008/renders/sequence.gif)

## Améliorations apportées au concept
1. **Levier au lieu du câble.** Le câble de l'itération 0007 ne marche pas : sortir 240 mm en
   60° demanderait une poulie de 458 mm de diamètre. Un maneton sur le tourillon entraîne un
   levier caché dans le flanc, dont le bas pousse la plaque. Il la rentre aussi, sans ressort.
2. **Butées dans une rainure.** Un pion par côté court dans une rainure en demi-cercle creusée
   dans le flanc du meuble. Ses deux bouts arrêtent le module à 0° et 180°, sans rien qui
   dépasse dans la zone balayée.
3. **Verrou par le pupitre.** Sortir le pupitre pousse un ergot dans chaque flanc : la borne
   ne peut plus basculer. À l'inverse, le pupitre ne sort que borne droite (FP2.9).
4. **Loquet automatique à bouton.** Il se ferme seul. Le bouton est sur le chant du flanc,
   caché par la porte droite. Pour déverrouiller, il faut deux gestes : pousser et tirer
   (FP2.8). Portes fermées, le module rangé ne peut pas sortir.
5. **Dos du module en façade.** Il recouvre les flancs foncés du module : les angles sombres
   vus en 0007 disparaissent. Il sert aussi de trappe de maintenance.
6. **Flancs doubles.** Une peau démontable cache levier, loquet et vis. La largeur réelle
   passe de 760 à **778 mm** (limite FP2.3 : 800 mm).
7. **Code couleur** : tout ce qui est orange est du mécanisme. Le fronton et l'écran sont en
   deux couleurs grâce à un masque anthracite posé sur un fond orange, sans AMS.

![Le mécanisme, parement retiré](../viewer/iter-0008/renders/mecanisme.jpg)

## Constats
1. **Aucune collision** sur la séquence ; jeu minimal de 0,4 mm entre pièces mobiles, soit
   2 mm en vrai, donc **sous les 3 mm de FC8.6** : à élargir sur la borne réelle.
2. **Impression** : 18,5 h et 704 g pour 9 plateaux, plus 49 min et 21 g d'éprouvette
   (limites FC9.7 : 24 h et 1 kg). Aucun support, pont le plus large de 6,2 mm.
3. **Lames flexibles** (loquet, crans, languettes) : déformation maximale de 0,77 %, sous la
   limite de 1 % retenue pour le PLA.
4. **Équilibre** : borne droite, le module repose seul sur sa butée (centre de gravité 14 mm
   derrière l'axe). Pendant le retournement, la maquette garde 12 mm de marge vers l'avant au
   pire, sans lest et sans compter la plaque. Le socle et le PC servent de bacs à lest (FC9.8).
5. **La plaque avance pendant tout le retournement**, et non plus dans les 60 derniers
   degrés : elle est à mi-course quand le module est à l'horizontale, donc quand la personne
   qui manœuvre est encore devant.
6. **Bambu Studio** a tranché tous les plateaux sans alerte. **Rien n'a encore été imprimé** :
   les jeux restent à régler avec l'éprouvette.

## Non reproduit
- La compensation du poids du module (FP2.6, FP2.7) : on accompagne le fronton à la main.
- La résistance et les efforts, qui ne se transposent pas à l'échelle (FC9.9).
- Le câblage, la quincaillerie et les roulettes.

## Fichiers produits ou modifiés
- `hardware/cad/scale-model-1-5/`, `hardware/3d-prints/scale-model-1-5/`,
  `docs/viewer/iter-0008/`, `docs/scale-model.*` (nouveaux).
- `docs/model.*`, `docs/index.*`, `docs/journal/index.*`, `mkdocs.yml`, `CHANGELOG.md`,
  `hardware/README.md`, `.gitattributes`.

## Questions ouvertes
- Plaque et pieds de la personne qui manœuvre : bord souple, geste fait de côté, ou came qui
  retarde la sortie jusqu'à la fin du retournement ?
- Retient-on 778 mm de largeur, ou des panneaux plus fins pour revenir à 760 mm ?
- Efforts réels dans le levier, le maneton et les ergots : à calculer pour 38 kg.
- Toujours ouvertes : compensation du poids, hauteur d'écran pour les grands gabarits, PC de
  15 L.

## Étape suivante
Imprimer l'éprouvette, régler les jeux, imprimer et monter la maquette, puis noter ce que la
manipulation apprend avant l'ADR 0004.
