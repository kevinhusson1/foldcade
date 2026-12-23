# Maquette imprimable au 1:5

Une maquette qui fonctionne vraiment : elle se retourne, se verrouille, sort sa plaque au
sol et son pupitre. Elle s'imprime en PLA sur une Bambu Lab A1, sans support et sans AMS.

C'est la version **finale** visée, avec tout son mécanisme. Pour un premier exemplaire en bois
plus facile à fabriquer, voir le [prototype simplifié](wood-prototype.md).

!!! danger "Version 27 pouces, à ne pas construire"
    La borne passe à un écran de 32 pouces ([étape 0012](journal/0012-32-inch-sketches.md)). La maquette sera refaite à ces
    cotes ; cette page décrit encore la version précédente.

!!! warning "Vérifiée par calcul, pas encore imprimée"
    Les 23 vérifications passent et Bambu Studio tranche tous les plateaux sans alerte, mais
    aucune maquette n'a encore été fabriquée. Imprimez d'abord le **plateau 0** (50 min,
    21 g) : il sert à régler les jeux sur votre machine avant les 19 heures suivantes.

![La maquette se retourne, puis sort son pupitre](viewer/iter-0009/renders/sequence.gif)

<iframe src="../../viewer/iter-0009/index.html?lang=fr" title="Maquette imprimable FoldCade, itération 0009" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Ouvrir la vue 3D en plein écran](viewer/iter-0009/index.html){ target="_blank" } : le mode
**Fonctionnement** joue la séquence, le mode **Montage** montre les 12 étapes ci-dessous.

| | |
|---|---|
| Taille fermée | 190 × 155,6 × 100 mm (réel : 950 × 778 × 500 mm) |
| Hauteur en borne | 343 mm (réel : 1 717 mm) |
| Portes | Toute la hauteur, ouverture à 270° contre les côtés |
| Impression | 9 plateaux, 18,7 h, 713 g de PLA, plus l'éprouvette |
| Pièces | 47 pièces imprimées, 4 axes en filament |

## Fichiers

Dans le dépôt, dossier `hardware/3d-prints/scale-model-1-5/` :

| Fichier | Usage |
|---|---|
| `FoldCade-maquette-1-5_BambuLab-A1.3mf` | **À ouvrir dans Bambu Studio.** Les 10 plateaux sont prêts : pièces orientées, réglages, durées. |
| `stl/` | Les pièces une par une, déjà orientées, pour une autre imprimante (plateau d'au moins 220 mm). |
| `step/foldcade-maquette-1-5.step` | L'assemblage pour FreeCAD, Fusion ou SolidCraft. |
| `gltf/foldcade-maquette-1-5.glb` | La maquette animée, pour Blender ou un lecteur glTF. |

## Ce qu'il faut

- Trois PLA : **bois** (beige ou brun clair, mat) 442 g, **anthracite** 248 g, **orange** 23 g.
  Évitez le PLA chargé en bois avec une buse de 0,4 mm : il la bouche facilement.
- 4 cm de filament de 1,75 mm pour les quatre axes de porte.
- De la colle cyanoacrylate en gel, une pince coupante, une lime fine.
- Du lest : par exemple trois pièces de 5 centimes par case du socle, soit 12 g par case.

## Imprimer

Réglages du projet : profil A1, buse 0,4 mm, couche 0,2 mm, plateau PEI texturé, aucun
support. Chaque plateau n'utilise qu'un filament. Les pièces du mécanisme ont 4 parois.

| Plateau | Filament | Durée | Masse |
|---|---|---|---|
| **0 Éprouvette, à imprimer d'abord** | au choix | 0 h 50 | 21 g |
| 1 Flancs et paumelles | bois | 2 h 20 | 91 g |
| 2 Parements | bois | 1 h 12 | 63 g |
| 3 Dos et commandes du joueur 2 | bois | 1 h 29 | 62 g |
| 4 Portes et partie bois du pupitre | bois | 1 h 54 | 86 g |
| 5 Plateau et dos du module | bois | 1 h 44 | 80 g |
| 6 Socle et couvercle | bois | 1 h 22 | 59 g |
| 7 Corps de la borne | anthracite | 4 h 58 | 164 g |
| 8 Pupitre, plaque et masques | anthracite | 2 h 40 | 84 g |
| 9 Tout le mécanisme | orange | 0 h 56 | 23 g |

### Régler les jeux avec l'éprouvette

Le plateau 0 contient de vrais morceaux des pièces. Vérifiez cinq points :

1. Le tourillon tourne librement dans le flanc du meuble.
2. Le tourillon et le pion entrent en forçant à la main dans le flanc du module.
3. Le pion glisse sans accrocher dans la rainure en arc.
4. Le loquet entre dans son logement et revient tout seul quand on relâche le bouton.
5. La paumelle coulisse dans le flanc, et la porte tourne sur un bout de filament.

Si tout est trop serré, mettez dans Bambu Studio *Qualité → Précision → Compensation
X-Y des trous* à +0,05 mm, puis +0,10 mm. Si tout est trop lâche, faites l'inverse. Pour un seul ajustement,
changez `fit` (serré) ou `slide` (glissant) dans `params.json` et relancez `build.py`.

## Monter

Tout ce qui est orange fait partie du mécanisme. Les parements, le dos du module et les
dessus du pupitre se clipsent sans colle, pour pouvoir tout rouvrir.

![Le mécanisme, parement retiré](viewer/iter-0009/renders/mecanisme.jpg)

1. **Socle.** Collez les quatre patins. Lestez les deux rangées arrière. Laissez **vide la
   case centrale avant** : les crans de porte doivent pouvoir y fléchir. Collez le couvercle.
2. **Caisse.** Collez les deux flancs et le dos sur le socle, rainures vers l'intérieur.
   Vérifiez l'équerrage avant la prise.
3. **Corps de la borne.** Collez le flanc droit sur les parois du corps, puis le plateau en
   bois sous les deux flancs. Pas de colle sur les deux languettes flexibles.
4. **Décors, PC et dos.** Collez les fonds orange, puis les masques. Glissez le PC sur son
   plancher. Clipsez le dos.
5. **Module dans le meuble.** Descendez-le, droit, entre les flancs.
6. **Tourillons et pions.** Par l'extérieur : enfoncez les tourillons, **maneton vers
   l'arrière**, puis les pions par le trou au bout avant de la rainure.
7. **Plaque et leviers.** Collez le nez. Présentez la plaque par-dessous, puis posez chaque
   levier : fourche sur le maneton, trou sur l'axe, pion dans la patte de la plaque.
8. **Loquet et crans.** À droite, le loquet et le cran arrière ; à gauche, le cran avant. Le
   pied de chaque lame entre en forçant un peu : c'est ce qui la met en tension.
9. **Paumelles et parements.** Glissez les paumelles, clipsez les parements.
10. **Portes.** Collez au dos de chaque porte son taquet, en bas, et son couvre-joint, en haut.
    Coupez quatre axes dans le filament, deux de 10 mm pour le haut et deux de 6 mm pour le
    bas, puis enfilez-les par le haut, portes en place.
11. **Pupitre.** Collez le liseré. Glissez les deux peignes de boutons sous le dessus, puis
    clipsez les deux dessus sur le caisson.
12. **Pupitre dans la borne.** Borne droite, poussez le pupitre par l'avant jusqu'au clic.

## Utiliser

**Ouvrir** : ouvrez les portes et rabattez-les contre les côtés, tirez le fronton vers vous
puis vers le haut jusqu'au clic, tirez le pupitre. Les portes restent ouvertes pendant le jeu :
le pupitre passe là où elles se ferment.

**Ranger** : rentrez le pupitre, poussez le bouton orange sur le bord du côté droit et tirez
le fronton en même temps. Accompagnez le module jusqu'en bas, puis refermez les portes.

Essayez de tirer le fronton avec le pupitre sorti : rien ne bouge. Essayez de sortir le
pupitre pendant le retournement : il est bloqué. En tirant fort sur le pupitre borne droite,
il se sépare complètement, comme prévu pour l'entretien.

## Si ça coince

| Problème | À regarder |
|---|---|
| Le module force au début du retournement | Le pupitre n'est pas rentré à fond, ou le bouton n'est pas poussé |
| La plaque sort de travers | Un levier n'est pas dans la fourche de son maneton, ou un maneton est tourné vers l'avant |
| Le loquet ne claque pas | Bavures sur la dent ou au fond du logement : un coup de lime |
| Une porte ne tient pas fermée | Case centrale avant du socle remplie de lest ou de colle |
| La maquette penche vers l'avant pendant la manœuvre | Lestez les rangées arrière du socle, tenez le meuble d'une main |

## Ce que la maquette montre, et ce qu'elle ne montre pas

Elle montre la cinématique, l'ordre des gestes, les verrouillages, l'encombrement et
l'aspect. Elle ne dit rien de la **résistance** ni des **efforts** : ils ne se transposent
pas à l'échelle. La compensation du poids du module n'est pas reproduite, alors que sur la
vraie borne il pèserait environ 38 kg.

## Modifier la maquette

Les pièces sont produites par un script Python à partir de la même table de cotes que la
[maquette numérique](model.md). Mode d'emploi : `hardware/cad/scale-model-1-5/README.md`.
Licence du modèle : CERN-OHL-P-2.0 ; code : MIT.
