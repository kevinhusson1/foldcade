# Maquette imprimable au 1:5

La borne de 32 pouces en réduction, qui fonctionne vraiment : elle se retourne, se verrouille,
sort sa plaque au sol et son pupitre, et se range devant ses étagères. Elle s'imprime en PLA sur une Bambu Lab A1, sans support et sans AMS.

C'est le [croquis C](journal/0012-32-inch-sketches.md) choisi à l'étape 0012, avec tout son mécanisme. Pour un premier exemplaire en bois
plus facile à fabriquer, voir le [prototype simplifié](wood-prototype.md).

!!! warning "Vérifiée par calcul, pas encore imprimée"
    Les 26 vérifications passent et Bambu Studio tranche tous les plateaux sans alerte, mais
    aucune maquette n'a encore été fabriquée. Imprimez d'abord le **plateau 0** (50 min,
    22 g) : il sert à régler les jeux sur votre machine avant les 22 heures suivantes.

![La maquette se retourne, puis sort son pupitre](viewer/iter-0013/renders/sequence.gif)

<iframe src="../../viewer/iter-0013/index.html?lang=fr" title="Maquette imprimable FoldCade, itération 0013" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Ouvrir la vue 3D en plein écran](viewer/iter-0013/index.html){ target="_blank" } : le mode
**Fonctionnement** joue la séquence, le mode **Montage** montre les 13 étapes ci-dessous.

| | |
|---|---|
| Taille fermée | 190 × 167 × 100 mm (réel : 950 × 834 × 500 mm) |
| Hauteur en borne | 339 mm (réel : 1 697 mm) |
| Portes | Toute la hauteur, ouverture à 270° contre les côtés |
| Impression | 10 plateaux, 22,1 h, 847 g de PLA, plus l'éprouvette |
| Pièces | 58 pièces imprimées, 4 axes et 4 vis en filament |

## Fichiers

Dans le dépôt, dossier `hardware/3d-prints/scale-model-1-5/` :

| Fichier | Usage |
|---|---|
| `FoldCade-maquette-1-5_BambuLab-A1.3mf` | **À ouvrir dans Bambu Studio.** Les 11 plateaux sont prêts : pièces orientées, réglages, durées. |
| `stl/` | Les pièces une par une, déjà orientées, pour une autre imprimante (plateau d'au moins 220 mm). |
| `step/foldcade-maquette-1-5.step` | L'assemblage pour FreeCAD, Fusion ou SolidCraft. |
| `gltf/foldcade-maquette-1-5.glb` | La maquette animée, pour Blender ou un lecteur glTF. |

## Ce qu'il faut

- Trois PLA : **bois** (beige ou brun clair, mat) 507 g, **anthracite** 314 g, **orange** 26 g.
  Évitez le PLA chargé en bois avec une buse de 0,4 mm : il la bouche facilement.
- 7 cm de filament de 1,75 mm : quatre axes de porte et quatre vis d'écran.
- De la colle cyanoacrylate en gel, une pince coupante, une lime fine.
- Du lest : par exemple trois pièces de 5 centimes par case du socle, soit 12 g par case.

## Imprimer

Réglages du projet : profil A1, buse 0,4 mm, couche 0,2 mm, plateau PEI texturé, aucun
support. Chaque plateau n'utilise qu'un filament. Les pièces du mécanisme ont 4 parois.

| Plateau | Filament | Durée | Masse |
|---|---|---|---|
| **0 Éprouvette, à imprimer d'abord** | au choix | 0 h 50 | 22 g |
| 1 Flancs et paumelles | bois | 2 h 20 | 91 g |
| 2 Parements | bois | 1 h 12 | 63 g |
| 3 Dos, traverse d'écran, commandes du joueur 2 | bois | 2 h 06 | 79 g |
| 4 Portes et partie bois du pupitre | bois | 2 h 01 | 92 g |
| 5 Plateau, dos du module, étagères | bois | 2 h 34 | 119 g |
| 6 Socle et couvercle | bois | 1 h 26 | 63 g |
| 7 Corps de la borne et appareils | anthracite | 5 h 40 | 177 g |
| 8 Pupitre et plaque | anthracite | 2 h 05 | 74 g |
| 9 Écran, cadre et masques | anthracite | 1 h 41 | 63 g |
| 10 Tout le mécanisme | orange | 0 h 58 | 26 g |

Pour un timelapse, filmez le plateau 7 : le corps de la borne monte à 15 cm, en 758 couches.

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

![Le mécanisme, parement retiré](viewer/iter-0013/renders/mecanisme.jpg)

1. **Socle.** Collez les quatre patins. Lestez les deux rangées arrière. Laissez **vide la
   case centrale avant** : les crans de porte doivent pouvoir y fléchir. Collez le couvercle.
2. **Caisse et étagères.** Collez les deux flancs et le dos sur le socle, rainures vers l'intérieur.
   Vérifiez l'équerrage avant la prise, puis collez les deux étagères dans les fentes du dos.
3. **Corps de la borne.** Collez le flanc droit sur les parois du corps, puis le plateau en
   bois sous les deux flancs. Pas de colle sur les deux languettes flexibles.
4. **Écran.** Posez la traverse par l'avant, contre les tasseaux. Collez le fond orange puis le
   masque sur l'écran. Fixez l'écran à la traverse, par l'arrière, avec quatre bouts de filament de
   7 mm : ce sont les vis VESA. Posez le cadre.
5. **Casquette, boutons et dos.** Collez le fond orange du bandeau, puis son masque. Collez le bouton
   de marche. La molette de volume tourne : ne la collez pas. Clipsez le dos.
6. **Module dans le meuble.** Descendez-le, droit, entre les flancs.
7. **Tourillons et pions.** Par l'extérieur : enfoncez les tourillons, **maneton vers
   l'arrière**, puis les pions par le trou au bout avant de la rainure.
8. **Plaque et leviers.** Collez le nez. Présentez la plaque par-dessous, puis posez chaque
   levier : fourche sur le maneton, trou sur l'axe, pion dans la patte de la plaque.
9. **Loquet et crans.** À droite, le loquet et le cran arrière ; à gauche, le cran avant. Le
   pied de chaque lame entre en forçant un peu : c'est ce qui la met en tension.
10. **Paumelles et parements.** Glissez les paumelles, clipsez les parements.
11. **Portes.** Collez au dos de chaque porte son taquet, en bas, et son couvre-joint, en haut.
    Coupez quatre axes dans le filament, deux de 10 mm pour le haut et deux de 6 mm pour le
    bas, puis enfilez-les par le haut, portes en place.
12. **Pupitre.** Collez le liseré. Glissez les deux peignes de boutons sous le dessus, puis
    clipsez les deux dessus sur le caisson.
13. **Pupitre et appareils.** Borne droite, poussez le pupitre par l'avant jusqu'au clic. Posez la
    console, le mini-PC, le hub et les manettes sur les étagères : ils n'ont pas à être retirés pour
    refermer.

## Utiliser

**Ouvrir** : ouvrez les portes et rabattez-les contre les côtés, tirez la casquette vers vous
puis vers le haut jusqu'au clic, tirez le pupitre. Les portes restent ouvertes pendant le jeu :
le pupitre passe là où elles se ferment.

**Ranger** : rentrez le pupitre, poussez le bouton orange sur le bord du côté droit et tirez
la casquette en même temps. Accompagnez le module jusqu'en bas, puis refermez les portes.

Essayez de tirer la casquette avec le pupitre sorti : rien ne bouge. Essayez de sortir le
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
pas à l'échelle. L'aide au levage n'est pas reproduite, alors que sur la vraie
borne la partie qui bascule pèserait environ 30 kg : voir la [version finale](final-design.md).

## Modifier la maquette

Les pièces sont produites par un script Python à partir des cotes du croquis C
(`params.json`). Mode d'emploi : `hardware/cad/scale-model-1-5/README.md`.
Licence du modèle : CERN-OHL-P-2.0 ; code : MIT.
