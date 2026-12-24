# Prototype en bois, 32 pouces

La borne à l'échelle 1, à construire avec des planches, des vis, une douzaine de petites pièces imprimées
et de la quincaillerie du commerce. **Aucune pièce en métal à fabriquer.** Une fois la borne ouverte, ni
les câbles ni le vérin ne se voient : ils sont dans l'épaisseur des côtés.

!!! warning "Vérifié par calcul, pas encore construit"
    Les 29 vérifications passent sur le modèle, mais aucun exemplaire n'existe encore. Essayez
    d'abord **à vide et sans le vérin**, à deux, sans enfant ni animal à proximité. Lisez aussi la
    page [sécurité](safety.md).

![Le meuble s'ouvre, la borne se retourne, puis le pupitre sort](viewer/iter-0016/renders/sequence.gif)

<iframe src="../../viewer/iter-0016/index.html?lang=fr" title="Prototype en bois FoldCade, itération 0016" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Ouvrir la vue 3D en plein écran](viewer/iter-0016/index.html){ target="_blank" } : les boutons
**Côté droit**, **Côté gauche** et **Écran, de dos** retirent des panneaux, le mode **Montage** montre les
13 étapes, l'onglet **Débit** repère chaque planche.

| | |
|---|---|
| Meuble fermé | 850 × 950 × 500 mm (largeur × hauteur × profondeur) |
| Borne ouverte | 1697 mm de haut, commandes à 927 mm |
| Place pour les portes | 42 cm de chaque côté |
| Poids à vide | Environ 50 kg |
| Partie qui bascule | 19 kg à vide, 27 kg avec l'écran et les enceintes |
| Effort pour la lever | Environ 5 kg avec le vérin, 10 kg sans |

## Où sont passés les câbles et le vérin

![Avant et après : tout est caché](viewer/iter-0015/renders/avant-apres.jpg)

Chaque côté du meuble est un **sandwich** de 40 mm : une joue à l'intérieur, deux couches de lattes,
une peau à l'extérieur. Rien à creuser. Entre les lattes, il reste un creux de 20 mm.

| Pièce | Épaisseur | Rôle |
|---|---|---|
| Joue, à l'intérieur | 10 mm | Elle porte l'axe et tout le poids |
| Deux couches de lattes, collées | 20 mm | Elles raidissent le côté et tiennent les vis |
| Peau, à l'extérieur | 10 mm | Vissée, sans colle : dévissée, elle donne accès à tout |

### À gauche, les câbles

![Les câbles pendant le retournement, peau retirée](viewer/iter-0015/renders/cables.gif)

1. Derrière l'écran, les câbles entrent dans un **canal** découpé dans l'épaisseur du flanc.
2. Ils traversent l'axe : c'est un **tube imprimé** de 80 mm, creux.
3. Ils pendent dans le creux du côté. Pendant la rotation, ils passent de l'avant à l'arrière, comme
   un balancier.
4. Ils ressortent au ras de l'étagère, derrière le mini-PC.

- **Six câbles de 5 mm au plus**, de 2 m : DisplayPort pour le PC, HDMI pour la console, USB pour les
  commandes, 12 V pour les LED et l'ampli, le fil basse tension de l'écran, et quatre fils fins pour la
  marche et le reset.
- **Le son ne traverse pas** : il va de la prise casque de l'écran à l'ampli, dans la borne, que vous
  jouiez sur le PC ou sur la console.
- **46 cm de câble** entre le tube et le collier fixe, à 2 cm près. Au plus serré, ils tournent avec
  un rayon de 6 cm.
- **Rien à débrancher** pour ranger la borne. Pour changer un câble, attachez le neuf à l'ancien et
  tirez.

Pourquoi pas un tube d'un côté à l'autre ? Le tiroir du pupitre coulisse exactement à la hauteur de
l'axe : un tube complet le bloquerait.

### À droite, le vérin

![Le vérin, borne debout, peau retirée](viewer/iter-0015/renders/verin-borne.jpg)

Un **seul vérin à gaz**, court : 700 N, 120 mm de course. Sa rotule reste sous le bord du meuble,
borne rangée comme borne debout. On ne l'aperçoit que pendant la rotation.

### Et sur le dessus

![Le dessus du côté droit, borne ouverte : le volet est fermé](viewer/iter-0015/renders/dessus.jpg)

La rotule du vérin passe par une fente de 14 cm en haut du côté droit. Un petit **volet** la ferme : la
rotule le soulève en passant, il retombe tout seul. Un **joint brosse** brun de 5 mm, collé en haut des
deux joues, ferme le jeu autour de la borne. Le demi-anneau découpé dans la joue reste derrière le flanc.

## Plans et fichiers

| Fichier, dans le dépôt | Usage |
|---|---|
| `hardware/cutting-plans/wood-prototype/foldcade-wood-prototype-plans.fr.pdf` | **À imprimer pour l'atelier** : 17 pages cotées, dont deux gabarits à l'échelle 1 |
| `hardware/cutting-plans/wood-prototype/cut-list.fr.csv` | Liste de débit, pour la découpe en magasin |
| `hardware/cutting-plans/wood-prototype/hardware-list.fr.csv` | Liste de quincaillerie |
| `hardware/3d-prints/wood-prototype/` | Projet Bambu Lab A1 et STL des pièces imprimées |
| `hardware/cad/wood-prototype/foldcade-wood-prototype.step` | L'assemblage pour FreeCAD, Fusion ou SolidCraft |

![Câbles et vérin dans les côtés](viewer/iter-0016/plans/plan-13.fr.svg)

![Plan de débit](viewer/iter-0016/plans/plan-02.fr.svg)

## Acheter

**L'écran d'abord** : le Samsung Odyssey G5 **S32FG506EU** (référence LS32FG506EUXEN), plat, vers 270 €
fin 2026. Vérifiez la référence : d'autres Odyssey G5 sont courbes.

!!! warning "Mesurez-le avant de couper le bois"
    Sa largeur, sa hauteur et son épaisseur viennent de la fiche du revendeur. La place de la fixation, des
    prises et du bouton est mesurée sur une photo, à 5 mm près. La page 10 des plans donne les cotes à
    contrôler.

**Bois.** Contreplaqué peuplier en panneaux de 2500 × 1220 : deux de 10 mm, bien remplis, et un de
18 mm. Il faut en plus une planche de 724 × 437 en 18 mm. Deux tasseaux 20 × 20 de 2 m.

**Quincaillerie.**

| Nb | Article |
|---|---|
| 1 | Vérin à gaz 700 N (de 650 à 750), course 120 mm, environ 326 mm entre rotules, tube de 18 mm au plus |
| 2 | Rotule à vis M8 et écrou, plus un écrou à griffes M8 pour la trappe |
| 1 | Vis M10 × 30 à tête fraisée et écrou |
| 2 | Boulon M12 × 80 à tête hexagonale : les broches |
| 6 | Charnière à ailes plates de 60 mm **ouvrant à 270°** |
| 1 | Paire de coulisses à billes de 300 mm, 12,7 mm d'épaisseur, sortie totale |
| 1 | Targette plate, tige de 8 mm |
| 1 | Collier de câbles, gaine tressée de 14 mm (1 m), joint brosse adhésif brun de 5 mm (1 m), clou ou tige Ø 3 × 30 |
| 4 | Vis M4 et rondelle de 1 mm pour l'écran, souvent de 25 à 30 mm |
| 4 | Petite équerre 20 × 20 ; 2 aimants de placard ; patins de feutre de 2 et 3 mm |
| | 120 vis à bois 4 × 50, 140 vis 4 × 25, 9 vis 4 × 16 ; colle à bois ; colle époxy pour les moyeux |

!!! tip "N'achetez pas le vérin tout de suite"
    Sa force dépend du poids réel. Construisez, équipez, puis pesez l'effort à la casquette avec un
    pèse-bagage. S'il est loin de 10 kg, on recalcule.

Pour les charnières, pliez-en une à fond en magasin et vérifiez qu'elle s'ouvre jusqu'à 270°.

**À imprimer** en PETG, 6 h 15 et 198 g : le moyeu creux, le moyeu plein, l'entretoise de rotule,
deux poignées de broche, le couvercle du canal, le cadre de sortie des câbles, le volet et ses deux
supports, un gabarit de perçage. Le volet et le couvercle se peignent ou se plaquent couleur bois.

**Outils.** Scie sauteuse, perceuse-visseuse, serre-joints, équerre, papier de verre. Mèches de 8, 10
et 13 mm, scies cloches de 40, 70 et 80 mm (ou la scie sauteuse, avec soin), fraise conique.

## Débiter et percer

1. Faites couper les grands rectangles en magasin. Toutes les traverses de la borne font **724 mm** :
   demandez-les avec le même réglage. Les lattes sont des bandes de 60, 40, 30 et 25 mm.
2. Tracez un flanc avec les neuf points du plan, coupez-le à la scie sauteuse, et servez-vous-en comme
   modèle pour l'autre.
3. Sur les deux joues et les deux flancs, tracez **une ligne à 45 mm du bord** : le haut pour les
   joues, le bas pour les flancs. L'axe et les broches sont dessus. Le gabarit imprimé se cale sur ce
   bord et donne les avant-trous.
4. **Joues** : trou de 80 mm à gauche, de 40 mm à droite. Imprimez les moyeux avant, et ajustez les
   trous dessus : ils doivent tourner librement, sans jeu.
5. **Découpes arrondies** : collez les gabarits des pages 16 et 17, imprimés à 100 %. Le canal des
   câbles se découpe dans le flanc gauche, le demi-anneau de la rotule et l'encoche du volet dans la joue
   droite.
   Arrondissez les bords du canal.
6. Ne percez **pas encore** les trous de broche.

## Monter

![Le côté gauche : la joue, les lattes, la sortie des câbles](viewer/iter-0015/renders/montage-cote.jpg)

1. **Flancs de la borne.** Collez et vissez les tasseaux à l'intérieur. Collez à l'époxy et vissez un
   moyeu à l'extérieur de chaque flanc, méplats du moyeu creux en haut et en bas. À droite, serrez la
   rotule sur son entretoise.
2. **Caisse de la borne.** Vissez le plateau, la tablette et la traverse de l'écran entre les flancs,
   puis les panneaux de 10 mm sur les tasseaux. Laissez le dos pour plus tard.
3. **Plaque au sol.** Collez et vissez ses deux barres et son nez, posez-la à terre. Elle doit être là
   avant le socle.
4. **Socle.** Vissez les deux traverses sous le fond et les quatre patins. Posez-le sur la plaque.
5. **Côté gauche, sans sa peau.** Collez les lattes sur la joue, en deux couches. Emboîtez la sortie
   des câbles, vissez le collier. Vissez la joue sur le fond, depuis le creux.
6. **Borne en place, à deux.** Posez-la tête en bas sur des cales de **53 mm** et engagez son moyeu
   dans la joue.
7. **Côté droit, sans sa peau.** Même travail, avec la trappe. Présentez la joue sur le moyeu plein,
   puis vissez-la.
8. **Étagères, butées et dos.** Percez un trou de 40 mm au fond à gauche de chaque
   étagère, pour les câbles. Vissez-les depuis le creux des côtés, puis la traverse de
   butée, les deux tampons et le dos.
9. **Câbles.** Passez-les dans le canal, le tube, le collier et la sortie. Retournez la borne à la
   main, lentement, en les regardant bouger. Puis vissez le dos de la borne et collez le couvercle du
   canal.
10. **Peaux et broches.** Vissez les peaux, sans les coller. Percez les trous de broche de 13 mm **à
    travers tout, en une seule fois**, borne rangée puis borne droite. Posez le volet et le joint
    brosse.
11. **Portes.** Collez le couvre-joint au dos, tout en haut. Vissez trois charnières par porte.
12. **Pupitre.** Borne droite et bloquée, vissez les coulisses, posez le caisson, puis la targette
    derrière la bande des boutons.
13. **Écran, appareils, puis vérin.** Le vérin vient en tout dernier : broches enfilées, passez-le par
    la trappe, clipsez la rotule du haut, puis celle de la trappe, et revissez la trappe.

**Monter l'écran.** Couchez-le sur une couverture et retirez son pied. Posez la traverse dessus, marquez les
quatre trous, percez à 5 mm. Vissez l'écran sur la traverse, puis la traverse sur ses tasseaux : elle se
règle de 2 cm vers le haut ou le bas. Branchez, puis faites les réglages **avant de fermer le dos** :
entrée automatique, et mise en veille quand le PC s'éteint. Le bouton de l'écran n'est plus accessible
ensuite.

**Passer du PC à la console.** Les deux restent branchés. Samsung annonce que cet écran change d'entrée tout
seul (« Auto Source Switch+ »), mais des utilisateurs de modèles proches signalent des ratés. Essayez-le
dos ouvert, dans les deux sens : allumez la console, puis éteignez-la. S'il ne suit pas, posez un petit
commutateur HDMI à bouton sur l'étagère : le PC et la console s'y branchent, et un seul câble d'image passe
dans l'axe. Rien ne change dans le bois.

![L'écran vu de dos : la traverse laisse libres le bouton et les prises](viewer/iter-0016/renders/ecran.jpg)

![Passage des câbles, dos de la borne ouvert](viewer/iter-0015/renders/montage-cables.jpg)

## Essayer

**Ouvrir** : ouvrez les portes et rabattez-les, tirez la plaque du pied jusqu'à la butée, retirez les
deux broches, tirez la casquette vers vous puis vers le haut. Remettez les broches **avant de
lâcher**, puis sortez le pupitre.

**Ranger** : rentrez le pupitre et laissez tomber la targette, retirez les broches, accompagnez la
borne jusqu'en bas, remettez les broches, rentrez la plaque, fermez.

| À mesurer | Comment | Attendu |
|---|---|---|
| Effort à la casquette, sans vérin | Pèse-bagage | 6 à 7 kg à vide, 10 kg équipée |
| Le même, avec le vérin | Pèse-bagage | Environ 5 kg |
| Câbles | Vingt retournements, puis tout tester | Aucun faux contact, gaine intacte |
| Ce qui se voit | Photo de face, borne ouverte | Ni câble, ni vérin |
| Durée | Chronomètre, de fermé à prêt à jouer | 60 s au plus (FP2.5) |
| Jeu | Cale entre la borne et les joues | 5 mm |

## Limites à respecter

- **À deux** tant que le mouvement n'est pas maîtrisé. Lâchée à mi-course, la borne retombe.
- **Le vérin pousse avec 70 kg.** Broches enfilées avant de le poser ou de le retirer, et jamais
  d'écran démonté tant qu'il est en place : la borne pourrait bouger seule.
- **Un vérin s'use.** S'il faiblit, l'effort remonte vers 10 kg : la borne reste manœuvrable à deux.
- **Jamais sans broches** en jeu : sans elles, 1 kg de traction sur la casquette suffit à la ramener.
  Un enfant peut le faire. Jamais non plus sans broches une fois rangée, et jamais pupitre sorti pendant la manœuvre.
- **Doigts** : tenez la casquette, pas les bords. Ne glissez rien sous le volet.
- **Pupitre** : les coulisses portent 35 à 45 kg par paire, ne vous y appuyez pas de tout votre poids.
- **Tout éteindre** avant de refermer. Le câblage 230 V est l'affaire d'une personne compétente.

## Modifier le prototype

Tout sort de `hardware/cad/wood-prototype/proto_model.py` : changez une cote, relancez `cables.py`,
`check.py` puis `build.py`, et les plans, les listes et la vue 3D suivent. Licence du modèle :
CERN-OHL-P-2.0 ; code : MIT.

Pour un autre écran, changez les cotes de `MON` : il doit faire 718 mm de large au plus, et 46 mm
d'épaisseur pour garder la même traverse. La version avant le choix de l'écran est à
l'[étape 0015](journal/0015-hidden-mechanism.md). Celle avec deux vérins et des câbles apparents est gardée à
l'[étape 0014](journal/0014-32-inch-wood-prototype.md).
