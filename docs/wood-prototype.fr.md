# Prototype en bois, 32 pouces

La borne à l'échelle 1, à construire avec des planches, des vis, une vingtaine de petites pièces imprimées
et de la quincaillerie du commerce. **Aucune pièce en métal à fabriquer.** Une fois la borne ouverte, ni
les câbles, ni le vérin, ni les verrous, ni les glissières ne se voient.

!!! warning "Vérifié par calcul, pas encore construit"
    Les 34 vérifications passent sur le modèle, mais aucun exemplaire n'existe encore. Essayez
    d'abord **à vide et sans le vérin**, à deux, sans enfant ni animal à proximité. Lisez aussi la
    page [sécurité](safety.md).

![Le meuble s'ouvre, la borne se retourne, puis le pupitre sort](viewer/iter-0018/renders/sequence.gif)

<iframe src="../../viewer/iter-0018/index.html?lang=fr" title="Prototype en bois FoldCade, itération 0018" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Ouvrir la vue 3D en plein écran](viewer/iter-0018/index.html){ target="_blank" } : les boutons
**Côté droit**, **Côté gauche**, **Écran, de dos** et **Verrou caché** retirent des panneaux, le mode **Montage** montre les
14 étapes, l'onglet **Débit** repère chaque planche.

| | |
|---|---|
| Meuble fermé | 850 × 950 × 500 mm (largeur × hauteur × profondeur) |
| Borne ouverte | 1697 mm de haut, commandes à 927 mm |
| Place pour les portes | 42 cm de chaque côté |
| Poids à vide | Environ 51 kg |
| Partie qui bascule | 20 kg à vide, 28 kg avec l'écran et les enceintes |
| Effort pour la lever | Environ 6,5 kg avec le vérin, 10 kg sans |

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

![Le vérin pendant le retournement, peau retirée](viewer/iter-0018/renders/verin.gif)

L'axe est un **disque imprimé** de 80 mm qui tourne dans un trou rond de la joue. Un **seul vérin à gaz**,
court, est vissé dessus par une vis M8, à 30 mm du centre. Il ne sort jamais du meuble, même pendant la
rotation : rien ne s'ouvre et rien ne bouge sur le dessus.

### Et sur le dessus

![Le dessus du côté droit, pendant la rotation](viewer/iter-0018/renders/rotation-droite.jpg)

Le dessus du côté droit est fermé par une **baguette** de 3 mm, collée entre la joue et la peau. Un **joint
brosse** brun de 5 mm, en haut des deux joues, ferme le jeu autour de la borne. À gauche, un couvercle
imprimé ferme tout le canal des câbles ; pendant la rotation, on voit seulement le bord du moyeu creux
dépasser de 9 mm, puis disparaître. Peint couleur bois, il se remarque à peine.

## Le verrou caché

![Pupitre rentré : la fourchette orange retient la vis](viewer/iter-0017/renders/verrou-libre.jpg)

![Pupitre sorti : le ressort a poussé la vis dans le côté du meuble](viewer/iter-0017/renders/verrou-bloque.jpg)

Rien à enfiler, rien à perdre. **C'est le pupitre qui verrouille la borne.**

- **Vous sortez le pupitre** : de chaque côté, un ressort pousse une vis M12 à travers le flanc, jusque
  dans le côté du meuble. La borne est bloquée après 4 cm de sortie.
- **Vous le rentrez à fond** : une fourchette imprimée, vissée au pupitre, retire les deux vis. La borne
  peut tourner.
- **Les vis portent la charge**, pas le plastique : elles tiennent 75 kg appuyés au bord du pupitre.
- **De l'extérieur**, aucun trou : le perçage s'arrête dans l'épaisseur du côté.

!!! warning "Pupitre rentré, la borne n'est pas bloquée"
    Debout, moins de 2 kg de traction sur la casquette suffisent alors à la ramener. Sortez le pupitre dès qu'elle est
    droite, et ne la laissez pas debout pupitre rentré.

### Le loquet du pupitre

Le bouton orange, au milieu de la bande sous l'écran, libère le pupitre. Il tient aussi le pupitre rentré
pendant que la borne se retourne.

### Les glissières

![Le pupitre sorti, vu de côté : les glissières sont cachées](viewer/iter-0017/renders/cote.jpg)

Une **joue** de 3 mm est collée de chaque côté du pupitre. Elle sort avec lui et cache la glissière. Un
joint brosse de 10 mm ferme la fente, vue de dessus, et un fond de 3 mm cache les fils, vus de dessous. Une
bande de feutre de 2 mm, au bord avant des flancs, ferme le jeu de la joue. En s'accroupissant, on aperçoit
encore le bas des glissières.

### Les portes

Deux petites vis en acier sont cachées dans le chant du bas des portes, près du milieu. Porte fermée, elles
tombent dans une gâche vissée au socle. Pour ouvrir, on monte devant les portes une **clé** qui contient deux
aimants : elle soulève les vis à travers le bois. Rien ne se voit, et un enfant ne peut pas ouvrir sans la clé.

## Plans et fichiers

| Fichier, dans le dépôt | Usage |
|---|---|
| `hardware/cutting-plans/wood-prototype/foldcade-wood-prototype-plans.fr.pdf` | **À imprimer pour l'atelier** : 17 pages cotées, dont un gabarit à l'échelle 1 |
| `hardware/cutting-plans/wood-prototype/cut-list.fr.csv` | Liste de débit, pour la découpe en magasin |
| `hardware/cutting-plans/wood-prototype/hardware-list.fr.csv` | Liste de quincaillerie |
| `hardware/3d-prints/wood-prototype/` | Projet Bambu Lab A1 et STL des pièces imprimées |
| `hardware/cad/wood-prototype/foldcade-wood-prototype.step` | L'assemblage pour FreeCAD, Fusion ou SolidCraft |

![Verrou caché, loquet du pupitre et loquets des portes](viewer/iter-0018/plans/plan-13.fr.svg)

![Câbles et vérin dans les côtés](viewer/iter-0018/plans/plan-14.fr.svg)

![Plan de débit](viewer/iter-0018/plans/plan-02.fr.svg)

## Acheter

**L'écran d'abord** : le Samsung Odyssey G5 **S32FG506EU** (référence LS32FG506EUXEN), plat, vers 270 €
fin 2026. Vérifiez la référence : d'autres Odyssey G5 sont courbes.

!!! warning "Mesurez-le avant de couper le bois"
    Sa largeur, sa hauteur et son épaisseur viennent de la fiche du revendeur. La place de la fixation, des
    prises et du bouton est mesurée sur une photo, à 5 mm près. La page 10 des plans donne les cotes à
    contrôler.

**Bois.** Contreplaqué peuplier en panneaux de 2500 × 1220 : deux de 10 mm, bien remplis, et un de
18 mm. Il faut en plus une planche de 724 × 437 en 18 mm, et un petit panneau de
800 × 300 en 3 mm. Deux tasseaux 20 × 20 de 2 m.

**Quincaillerie.**

| Nb | Article |
|---|---|
| 1 | Vérin à gaz 800 N, course 80 mm, 245 mm d'axe en axe sorti, tige de 8 mm, tube de 18 mm au plus, **embouts plats percés à 8,2 mm** (« chapes ») |
| 2 | Vis M8 à tête hexagonale, une de 50 mm et une de 20 mm, avec pour chacune un écrou, une rondelle et un écrou à griffes M8 |
| 2 | Vis M12 × 60 à tête hexagonale, acier 8.8 : les verrous |
| 3 | Ressort souple : deux de Ø 13 à 16 et 45 mm de long, un de Ø 8 à 10 et 35 mm. Un assortiment suffit |
| 1 | Vis M8 × 60 à tête hexagonale : le loquet du pupitre |
| 2 | Vis M5 × 20 à tête hexagonale en acier zingué, **pas en inox** : les loquets des portes |
| 2 | Aimant néodyme rond de 20 × 10 mm : la clé |
| 6 | Charnière à ailes plates de 60 mm **ouvrant à 270°** |
| 1 | Paire de coulisses à billes de 300 mm, 12,7 mm d'épaisseur, **45 mm de haut**, sortie totale |
| 1 | Collier de câbles, gaine tressée de 14 mm (1 m), joint brosse adhésif brun de 5 mm (1 m) et de 10 mm (0,5 m) |
| 4 | Vis M4 et rondelle de 1 mm pour l'écran, souvent de 25 à 30 mm |
| 4 | Petite équerre 20 × 20 ; 2 aimants de placard ; patins de feutre de 2 et 3 mm, dont deux bandes de 9 × 63 en 2 mm |
| | 120 vis à bois 4 × 50, 140 vis 4 × 25, 26 vis 4 × 16, 8 vis 4 × 20, 4 vis 3 × 12 ; colle à bois ; colle époxy pour les moyeux |

!!! tip "N'achetez pas le vérin tout de suite"
    Sa force dépend du poids réel. Construisez, équipez, puis pesez l'effort à la casquette avec un
    pèse-bagage. S'il est loin de 10 kg, on recalcule. Le modèle prévu existe, par exemple au
    [catalogue Buisard](https://www.buisard-distribution.fr/img/cms/BROCHURE%20VERINS%20BD.pdf), référence
    787189. Vérifiez le diamètre du tube : le catalogue ne le donne pas.

Pour les charnières, pliez-en une à fond en magasin et vérifiez qu'elle s'ouvre jusqu'à 270°.

**À imprimer** en PETG, 10 h 25 et 347 g, sur deux plateaux :

1. le moyeu creux et le disque de l'axe, le couvercle du canal, la sortie des câbles, le cache d'écrou, le
   gabarit de perçage ;
2. pour chaque verrou, une fourchette, un boîtier et un coulisseau ; deux cales de coulisse ; le loquet du
   pupitre, son guide et son bouton ; pour les portes, la gâche, deux bagues, la clé et un guide de perçage.

Le couvercle, la bride du moyeu creux, le cache et la gâche se peignent couleur bois.

**Outils.** Scie sauteuse, perceuse-visseuse, serre-joints, équerre, lime, papier de verre. Mèches de 8, 10
et 13 mm, scies cloches de 70 et 80 mm (ou la scie sauteuse, avec soin), fraise conique.

## Débiter et percer

1. Faites couper les grands rectangles en magasin. Toutes les traverses de la borne font **724 mm** :
   demandez-les avec le même réglage. Les lattes sont des bandes de 60, 40, 30, 25 et 22 mm.
2. Tracez un flanc avec les neuf points du plan, coupez-le à la scie sauteuse, et servez-vous-en comme
   modèle pour l'autre.
3. Sur les deux joues et les deux flancs, tracez **une ligne à 45 mm du bord** : le haut pour les
   joues, le bas pour les flancs. L'axe et le verrou sont dessus. Le gabarit imprimé se cale sur ce
   bord et donne les avant-trous, à 185 mm l'un de l'autre.
4. **Joues** : un trou de 80 mm dans chacune, le même à gauche et à droite. Imprimez les moyeux avant, et ajustez
   les trous dessus : ils doivent tourner librement, sans jeu.
5. **Canal des câbles** : collez le gabarit de la page 17, imprimé à 100 %, sur le flanc gauche. C'est la
   seule découpe arrondie. Arrondissez les bords.
6. **Trou du verrou** : 13 mm, dans les deux flancs seulement. Ne percez **pas encore** les joues.
7. **Portes** : un trou de 10 mm, profond de 30 mm, dans le chant du bas, avec le guide imprimé. Essayez
   d'abord dans une chute, avec la vis M5 et la clé aimantée.

## Monter

![Le côté gauche : la joue, les lattes, la sortie des câbles](viewer/iter-0015/renders/montage-cote.jpg)

1. **Flancs de la borne.** Collez et vissez les tasseaux à l'intérieur. Collez à l'époxy et vissez un
   moyeu à l'extérieur de chaque flanc : le tube à gauche, méplats en haut et en bas, le disque à droite. Un
   clou au centre le place juste. Frappez l'écrou à griffes du vérin à l'intérieur du flanc droit.
2. **Caisse de la borne.** Vissez le plateau, la tablette et la traverse de l'écran entre les flancs,
   puis les panneaux de 10 mm sur les tasseaux. Laissez le dos pour plus tard.
3. **Plaque au sol.** Collez et vissez ses deux barres et les deux morceaux de son nez, posez-la à terre. Elle doit être là
   avant le socle.
4. **Socle.** Vissez les deux traverses sous le fond, les quatre patins, et la gâche des portes devant, au
   milieu. Posez-le sur la plaque.
5. **Côté gauche, sans sa peau.** Collez les lattes sur la joue, en deux couches. Emboîtez la sortie
   des câbles, vissez le collier. Vissez la joue sur le fond, depuis le creux.
6. **Borne en place, à deux.** Posez-la tête en bas sur des cales de **53 mm** et engagez son moyeu
   dans la joue.
7. **Côté droit, sans sa peau.** Même travail, avec la baguette de 3 mm sur le dessus. Présentez la joue sur
   le disque, puis vissez-la.
8. **Étagères, butées et dos.** Percez un trou de 40 mm au fond à gauche de chaque
   étagère, pour les câbles. Vissez-les depuis le creux des côtés, puis la traverse de
   butée, les deux tampons et le dos.
9. **Câbles.** Passez-les dans le canal, le tube, le collier et la sortie. Retournez la borne à la
   main, lentement, en les regardant bouger. Puis vissez le dos de la borne et collez le couvercle du
   canal.
10. **Peau gauche.** Vissez-la, sans la coller, et posez le joint brosse en haut des deux joues. **Laissez le
    côté droit ouvert** : le vérin passe par là.
11. **Porte gauche.** Dans les deux portes, glissez la vis M5 dans son trou, tête en haut, et collez la bague.
    Collez les couvre-joints au dos, tout en haut. Vissez les trois charnières de la porte gauche.
12. **Verrous.** Borne droite, bien appuyée sur sa butée, une personne la tient. Depuis l'intérieur, passez
    la mèche de 13 mm dans le trou du flanc et percez la joue. **Repère au ruban à 40 mm** : la mèche
    s'arrête dans la latte, jamais dans la peau. Montez la vis, le coulisseau, le ressort et le boîtier.
    Sans pupitre, la borne se bloque alors toute seule.
13. **Pupitre.** Vissez les coulisses à l'arrière, à travers leur cale. Assemblez le caisson, les joues, le
    fond et les deux fourchettes. Posez-le, puis le loquet derrière la bande des boutons. Rentrez-le
    doucement : les deux vis doivent reculer ensemble.
14. **Écran et appareils.** Montez-les, puis pesez l'effort à la casquette, pour choisir le vérin.
15. **Vérin, peau et porte droites.** Borne debout, **pupitre sorti**. Vissez le haut du vérin sur le disque :
    tête de vis, embout, écrou, rondelle. Vérin détendu, marquez son trou du bas sur la joue, percez à 10 mm,
    1 mm plus près de l'axe, et vissez de la même façon. À chaque bout, serrez l'écrou contre le bois et
    laissez l'embout tourner librement. Avec une règle posée sur les lattes, vérifiez que rien ne dépasse.
    S'il manque de la place, glissez un carton de 1 mm entre les lattes et la peau. Puis vissez la peau droite
    et la porte droite.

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

![Le pupitre : joues, fond, fourchettes et verrous](viewer/iter-0017/renders/montage-pupitre.jpg)

![Passage des câbles, dos de la borne ouvert](viewer/iter-0015/renders/montage-cables.jpg)

## Essayer

**Ouvrir** : montez la clé aimantée devant le bas des portes et tirez-les par leur chant du bas. Rabattez-les,
tirez la plaque du pied jusqu'à la butée, tirez la casquette vers vous puis vers le haut. **Sans la lâcher**,
levez le bouton orange et sortez le pupitre jusqu'au clic. Tirez un peu la casquette : elle ne doit pas
bouger.

**Ranger** : une main sur la casquette, levez le bouton orange et rentrez le pupitre à fond, jusqu'au clic.
Accompagnez la borne jusqu'en bas, rentrez la plaque, fermez les portes : elles se bloquent seules.

| À mesurer | Comment | Attendu |
|---|---|---|
| Effort à la casquette, sans vérin | Pèse-bagage | 6 à 7 kg à vide, 10 kg équipée |
| Le même, avec le vérin | Pèse-bagage | Environ 6,5 kg |
| Câbles | Vingt retournements, puis tout tester | Aucun faux contact, gaine intacte |
| Verrous | Vingt sorties du pupitre, puis tirer la casquette | Deux clics à chaque fois, aucun mouvement |
| Effort pour rentrer le pupitre | Pèse-bagage | 2 kg au plus sur les derniers centimètres |
| Clé des portes | Vingt ouvertures | Les deux vis se lèvent à chaque fois |
| Ce qui se voit | Photos de face, de côté et d'en haut, borne ouverte | Ni câble, ni vérin, ni verrou, ni glissière |
| Durée | Chronomètre, de fermé à prêt à jouer | 60 s au plus (FP2.5) |
| Jeu | Cale entre la borne et les joues | 5 mm |

## Limites à respecter

- **À deux** tant que le mouvement n'est pas maîtrisé. Lâchée à mi-course, la borne retombe.
- **Le vérin pousse avec 80 kg.** Pupitre sorti avant de le poser ou de le retirer, et jamais
  d'écran démonté tant qu'il est en place : la borne pourrait bouger seule.
- **Un vérin s'use.** S'il faiblit, l'effort remonte vers 10 kg : la borne reste manœuvrable à deux.
- **Jamais debout pupitre rentré** : la borne n'est pas bloquée, et moins de 2 kg de traction sur la casquette suffisent à
  la ramener. Un enfant peut le faire.
- **Rangée, seules les portes la retiennent.** Gardez-les fermées et rangez la clé aimantée hors de portée,
  loin des cartes bancaires et des stimulateurs cardiaques. Pour déplacer le meuble, ajoutez une sangle.
- **Doigts** : tenez la casquette, pas les bords.
- **Pupitre** : les coulisses portent 35 à 45 kg par paire, ne vous y appuyez pas de tout votre poids.
- **Tout éteindre** avant de refermer. Le câblage 230 V est l'affaire d'une personne compétente.

## Modifier le prototype

Tout sort de `hardware/cad/wood-prototype/proto_model.py` : changez une cote, relancez `cables.py`,
`check.py` puis `build.py`, et les plans, les listes et la vue 3D suivent. Licence du modèle :
CERN-OHL-P-2.0 ; code : MIT.

Pour un autre écran, changez les cotes de `MON` : il doit faire 718 mm de large au plus, et 46 mm
d'épaisseur pour garder la même traverse. La version avec un volet sur le dessus
est à l'[étape 0017](journal/0017-hidden-lock.md), celle avec deux broches à la main à l'[étape 0016](journal/0016-samsung-monitor.md), celle d'avant le choix de l'écran à
l'[étape 0015](journal/0015-hidden-mechanism.md). Celle avec deux vérins et des câbles apparents est gardée à
l'[étape 0014](journal/0014-32-inch-wood-prototype.md).
