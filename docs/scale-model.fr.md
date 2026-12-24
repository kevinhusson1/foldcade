# Maquette imprimable au 1:5

La borne de 32 pouces en réduction, qui fonctionne vraiment : elle se retourne, se verrouille,
sort sa plaque au sol et son pupitre, et se range devant ses étagères. Elle s'imprime en PLA sur une Bambu Lab A1, sans support et sans AMS.

Elle a les mêmes cotes et le même mécanisme caché que le [prototype en bois](wood-prototype.md) de
l'[étape 0018](journal/0018-no-flap.md). Quelques pièces, trop petites à cette échelle, sont simplifiées :
la [liste est plus bas](#ce-que-la-maquette-montre-et-ce-quelle-ne-montre-pas).

!!! warning "Vérifiée par calcul, pas encore imprimée"
    Les 31 vérifications passent et Bambu Studio tranche tous les plateaux sans alerte, mais
    aucune maquette n'a encore été fabriquée. Imprimez d'abord le **plateau 0** (1 h 11,
    18 g) : il sert à régler les jeux sur votre machine avant les 23 heures suivantes.

![La maquette se retourne, puis sort son pupitre](viewer/iter-0019/renders/sequence.gif)

<iframe src="../../viewer/iter-0019/index.html?lang=fr" title="Maquette imprimable FoldCade, itération 0019" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Ouvrir la vue 3D en plein écran](viewer/iter-0019/index.html){ target="_blank" } : le mode
**Fonctionnement** joue la séquence, le mode **Montage** montre les 13 étapes ci-dessous. Les boutons
**Côté droit** et **Côté gauche** retirent les peaux.

| | |
|---|---|
| Taille fermée | 190 × 170 × 100 mm (réel : 950 × 850 × 500 mm) |
| Hauteur en borne | 339 mm (réel : 1 697 mm) |
| Portes | Toute la hauteur, ouverture à 270° contre les côtés |
| Impression | 10 plateaux, 22,7 h, 865 g de PLA, plus l'éprouvette |
| Pièces | 51 pièces imprimées, 4 axes et 4 vis en filament |

## Fichiers

Dans le dépôt, dossier `hardware/3d-prints/scale-model-1-5/` :

| Fichier | Usage |
|---|---|
| `FoldCade-maquette-1-5_BambuLab-A1.3mf` | **À ouvrir dans Bambu Studio.** Les 11 plateaux sont prêts : pièces orientées, réglages, durées. |
| `stl/` | Les pièces une par une, déjà orientées, pour une autre imprimante (plateau d'au moins 220 mm). |
| `step/foldcade-maquette-1-5.step` | L'assemblage pour FreeCAD, Fusion ou SolidCraft. |
| `gltf/foldcade-maquette-1-5.glb` | La maquette animée, pour Blender ou un lecteur glTF. |

La première maquette de 32 pouces, avec ses leviers et son loquet sur le côté, reste dans
l'[étape 0013](journal/0013-32-inch-scale-model.md).

## Ce qu'il faut

- Trois PLA : **bois** (beige ou brun clair, mat) 537 g, **anthracite** 310 g, **orange** 18 g.
  Évitez le PLA chargé en bois avec une buse de 0,4 mm : il la bouche facilement.
- 7 cm de filament de 1,75 mm : quatre axes de porte et quatre vis d'écran.
- De la colle cyanoacrylate en gel, une pince coupante, une lime fine.
- Du lest : par exemple trois pièces de 5 centimes par case du socle, soit 12 g par case.
- Si vous voulez montrer le passage des câbles : 40 cm de fil souple de 1,5 mm au plus.

## Imprimer

Réglages du projet : profil A1, buse 0,4 mm, couche 0,2 mm, plateau PEI texturé, aucun
support. Chaque plateau n'utilise qu'un filament. Les petites pièces du mécanisme ont 4 parois.

| Plateau | Filament | Durée | Masse |
|---|---|---|---|
| **0 Éprouvette, à imprimer d'abord** | au choix | 1 h 11 | 18 g |
| 1 Côtés et paumelles | bois | 2 h 35 | 97 g |
| 2 Peaux | bois | 1 h 40 | 77 g |
| 3 Dos, traverse d'écran, commandes du joueur 2, gâche | bois | 2 h 16 | 89 g |
| 4 Portes et partie bois du pupitre | bois | 2 h 02 | 94 g |
| 5 Plateau, dos du module, étagères | bois | 2 h 31 | 117 g |
| 6 Socle et couvercle | bois | 1 h 27 | 63 g |
| 7 Corps de la borne, moyeux et appareils | anthracite | 5 h 29 | 166 g |
| 8 Pupitre, plaque et patins | anthracite | 2 h 18 | 85 g |
| 9 Écran, cadre et masques | anthracite | 1 h 38 | 60 g |
| 10 Commandes, loquet, vérin, décors | orange | 0 h 41 | 18 g |

Pour un timelapse, filmez le plateau 7 : le corps de la borne monte à 15 cm, en 748 couches.

### Régler les jeux avec l'éprouvette

Le plateau 0 contient de vrais morceaux des pièces. Vérifiez cinq points :

1. Le disque tourne librement dans le trou du côté.
2. Le disque entre en forçant à la main dans le flanc de la borne.
3. La tige du vérin coulisse dans sa gouttière, et leurs deux œillets tournent sur leurs plots.
4. Le loquet passe derrière le morceau de bande, son col dans la fente. Levez-le de 3 mm : il redescend seul.
5. La paumelle se pose dans son logement, et la porte tourne sur un bout de filament.

Si tout est trop serré, mettez dans Bambu Studio *Qualité → Précision → Compensation
X-Y des trous* à +0,05 mm, puis +0,10 mm. Si tout est trop lâche, faites l'inverse. Pour un seul ajustement,
changez `fit` (serré) ou `slide` (glissant) dans `params.json` et relancez `build.py`.

## Monter

Les peaux, le dos de la borne et les dessus du pupitre se clipsent sans colle, pour pouvoir tout rouvrir.

![Le côté droit pendant la rotation, peau retirée](viewer/iter-0019/renders/cote-droit.jpg)

1. **Socle et plaque.** Remplissez les cases de lest et collez le couvercle. Collez la gâche à l'avant, dans sa
   fente, sans coller ses deux bras. Collez les deux patins dessous. Glissez la plaque par l'arrière, jusqu'au clic.
2. **Caisse et étagères.** Collez les deux côtés sur le socle, puis le dos dans leurs encoches. Vérifiez
   l'équerrage avant la prise, puis collez les deux étagères dans les fentes du dos.
3. **Corps de la borne.** Collez le flanc droit sur les parois du corps, puis le plateau en
   bois sous les deux flancs. Pas de colle sur les deux languettes flexibles. Par l'arrière, descendez le loquet derrière
   la bande des boutons, passez son col dans la fente, puis collez-y le bouton orange. Il doit remonter et redescendre.
4. **Écran.** Posez la traverse par l'avant, contre les tasseaux. Collez le fond orange puis le
   masque sur l'écran. Fixez l'écran à la traverse, par l'arrière, avec quatre bouts de filament de
   7 mm : ce sont les vis VESA. Posez le cadre.
5. **Casquette, boutons et dos.** Collez le fond orange du bandeau, puis son masque. Collez le bouton
   de marche. La molette de volume tourne : ne la collez pas. Clipsez le dos.
6. **Borne dans le meuble.** Descendez-la, droite, entre les côtés, jusqu'à ce qu'elle repose sur la traverse du dos.
7. **Axe.** Par l'extérieur : enfoncez le disque plein à droite, le moyeu creux à gauche. Leur forme donne le bon sens.
8. **Vérin factice.** À droite, posez la gouttière sur le plot du meuble, puis la tige sur celui du disque. Sans colle.
9. **Fil, si vous le voulez.** Dos de la borne ouvert : canal du flanc gauche, moyeu, entre les deux plots, puis la
   sortie, au ras de l'étagère. Laissez-le un peu lâche.
10. **Paumelles et peaux.** Posez les quatre paumelles dans leur logement, clipsez les peaux.
11. **Portes.** Collez le couvre-joint au dos de chaque porte. Coupez quatre axes de 9 mm dans le filament et
    enfilez-les par le haut, portes en place.
12. **Pupitre.** Collez le liseré. Glissez les deux peignes de boutons sous le dessus, puis
    clipsez les deux dessus sur le caisson.
13. **Pupitre et appareils.** Borne droite, levez le bouton orange et poussez le pupitre par l'avant jusqu'au clic.
    Posez la console, le mini-PC, le hub et les manettes sur les étagères : ils n'ont pas à être retirés pour
    refermer.

![Le loquet du pupitre, vu de derrière : son pêne et ses deux lames](viewer/iter-0019/renders/loquet.jpg)

## Utiliser

**Ouvrir** : tirez les portes par le bas et rabattez-les contre les côtés. Tirez la plaque, puis tirez la casquette
vers vous et vers le haut. Levez le bouton orange et sortez le pupitre jusqu'au clic.

**Ranger** : levez le bouton orange et rentrez le pupitre jusqu'au clic. Tirez la casquette, accompagnez la
borne jusqu'en bas, rentrez la plaque, puis refermez les portes.

Essayez de tirer la casquette avec le pupitre sorti : rien ne bouge. Essayez de sortir le
pupitre pendant le retournement : il est bloqué. Lâchée à mi-course, la borne retombe, comme la vraie.

## Si ça coince

| Problème | À regarder |
|---|---|
| La borne force au début du retournement | Le pupitre n'est pas rentré à fond |
| Le bouton orange ne redescend pas | Colle dans la fente, ou bavures au bout des deux lames |
| Le pupitre n'entre pas | Le bouton orange n'est pas levé |
| Le vérin accroche | Bavures dans la gouttière : un coup de lime |
| Une porte ne tient pas fermée | Colle sous un bras de la gâche : il doit plier |
| La plaque ressort par l'arrière | Le petit cran des patins est usé : une goutte de colle dessus, puis un coup de lime |
| La maquette penche pendant la manœuvre | Lestez les rangées arrière du socle, tenez le meuble d'une main |

## Ce que la maquette montre, et ce qu'elle ne montre pas

Elle montre la cinématique, l'ordre des gestes, l'encombrement, l'aspect, et la place de chaque chose dans l'épaisseur des côtés.

| Sur le prototype | Sur la maquette | Pourquoi |
|---|---|---|
| Un vérin à gaz porte une partie du poids | Un vérin factice qui coulisse sans pousser | Aucun vérin n'existe à cette taille |
| Deux vis M12 à ressort, derrière l'axe | Deux languettes poussées par le pupitre, devant l'axe | Un ressort de 2 mm serait fragile ; le geste est le même |
| Un ressort rappelle le bouton orange | Deux lames souples | Une seule pièce |
| Glissières à billes, joues et joints brosse | Le pupitre glisse dans la borne | Rien à cacher |
| Vis cachées et clé aimantée sur les portes | Une gâche souple sous les portes | Un simple clic suffit |
| Moyeu creux de 70 mm, six câbles | Moyeu de 10 mm, deux ou trois fils fins | Il faut garder des parois imprimables |

Pupitre sorti, on voit l'encoche du loquet dans le dessus des commandes. Le prototype a la même, de 13 mm.

Elle ne dit rien de la **résistance** ni des **efforts** : ils ne se transposent pas à l'échelle. Pour cela, il faut le
[prototype en bois](wood-prototype.md).

## Modifier la maquette

Les pièces sont produites par un script Python à partir des cotes du prototype en bois
(`params.json`). Mode d'emploi : `hardware/cad/scale-model-1-5/README.md`.
Licence du modèle : CERN-OHL-P-2.0 ; code : MIT.
