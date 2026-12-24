# Prototype simplifié en bois

Une version à l'échelle 1, avec un mécanisme volontairement simple, pour vérifier le
retournement avant de construire la version finale. Des planches droites, des vis, et trois
petites pièces imprimées.

!!! danger "Rien à construire pour l'instant"
    Cette page décrit encore la version 27 pouces. Les plans rangés dans `hardware/` sont ceux de la première
    version 32 pouces, [écartée à l'étape 0014](journal/0014-32-inch-wood-prototype.md). La suivante cache le mécanisme.

!!! warning "Vérifié par calcul, pas encore construit"
    Les vérifications passent sur le modèle, mais aucun exemplaire n'existe encore.
    **Rien ne retient le module pendant le retournement** : essayez d'abord à vide, à deux, sans
    enfant ni animal à proximité. Lisez aussi la page [sécurité](safety.md).

![Le prototype se retourne, puis sort son pupitre](viewer/iter-0010/renders/sequence.gif)

<iframe src="../../viewer/iter-0010/index.html?lang=fr" title="Prototype en bois FoldCade, itération 0010" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Ouvrir la vue 3D en plein écran](viewer/iter-0010/index.html){ target="_blank" } : le mode
**Montage** montre les 11 étapes, l'onglet **Débit** repère chaque planche.

## Ce qui change par rapport à la version finale

La [version finale](scale-model.md) est conservée. Le prototype en reprend la hauteur, la
profondeur, l'axe et le mouvement ; seul le mécanisme caché entre les deux parois est remplacé.

| Fonction | Version finale | Prototype |
|---|---|---|
| Côtés du meuble | Double paroi évidée | **Une planche de 18 mm** |
| Axe | Tourillons à maneton | **Deux vis M12** dans une bague imprimée |
| Butées | Pions dans une rainure | **Six cales** tirées des chutes |
| Blocage | Loquet et crans automatiques | **Deux broches** à enfiler |
| Plaque au sol | Poussée par un levier | **Tirée au pied** |
| Aide au levage | Équilibrage | Aucune |
| Pupitre | Verrou lié à la borne | Coulisses du commerce et targette |

![Le mécanisme, bois en transparence](viewer/iter-0010/renders/mecanisme.jpg)

## Plans et fichiers

| Fichier, dans le dépôt | Usage |
|---|---|
| `hardware/cutting-plans/wood-prototype/foldcade-wood-prototype-plans.fr.pdf` | **À imprimer pour l'atelier** : 10 pages cotées |
| `hardware/cutting-plans/wood-prototype/cut-list.fr.csv` | Liste de débit, pour la découpe en magasin |
| `hardware/cutting-plans/wood-prototype/hardware-list.fr.csv` | Liste de quincaillerie |
| `hardware/3d-prints/wood-prototype/` | Projet Bambu Lab A1 et STL des trois pièces imprimées |
| `hardware/cad/wood-prototype/foldcade-wood-prototype.step` | L'assemblage pour FreeCAD, Fusion ou SolidCraft |

![Plan de débit](viewer/iter-0010/plans/plan-02.fr.svg)

## Acheter

**Bois.** Contreplaqué peuplier, léger et facile à couper : 18 mm (un panneau de 2500 × 1220
et un demi) et 10 mm (un panneau). Deux tasseaux 20 × 20 de 2 m.

**Quincaillerie.**

| Nb | Article |
|---|---|
| 4 | Vis M12 × 50 à tête fraisée, classe 8.8 ou 10.9 (2 posées, 2 de rechange) |
| 2 | Écrou bas M12 et rondelle plate, frein-filet |
| 2 | Boulon M12 × 60 à tête hexagonale : les broches |
| 6 | Charnière à ailes plates de 60 mm **ouvrant à 270°** |
| 1 | Paire de coulisses à billes de 300 mm, 12,7 mm d'épaisseur, sortie totale |
| 1 | Targette plate, tige de 8 mm |
| 2 | Aimant de placard |
| 4 | Patin feutre ou caoutchouc de 3 mm |
| 100 | Vis à bois 4 × 50, et 100 vis 4 × 25 ; colle à bois |

Pour les charnières, pliez-en une à fond en magasin et vérifiez qu'elle s'ouvre bien au-delà
du plat, jusqu'à 270°. Plus discret mais à encastrer : la Hettich Selekta Pro 2000 existe en
version 270°.

**À imprimer** en PETG, 3 h 30 et 107 g : 2 bagues d'axe, 2 poignées de broche, 1 gabarit de
perçage.

**Outils.** Scie sauteuse, perceuse-visseuse, serre-joints, équerre. Mèches de 12, 13 et 20 mm,
fraise conique pour noyer la tête des vis M12.

## Débiter et percer

1. Faites couper les grands rectangles en magasin. Toutes les traverses du module font
   **664 mm** de large : demandez-les avec le même réglage.
2. Tracez un flanc avec les 10 points du plan, coupez-le à la scie sauteuse, et servez-vous
   de ce premier flanc comme modèle pour le second.
3. Sur les deux côtés et les deux flancs, tracez **une ligne à 45 mm du bord** : le haut pour
   les côtés, le bas pour les flancs. L'axe, les broches et les cales se mesurent dessus. Le
   gabarit imprimé se cale sur ce bord et donne les avant-trous.
4. Percez l'axe : 20 mm dans les côtés, 12 mm dans les flancs. Ne percez **pas encore** les
   trous de broche.

## Monter

![Le côté droit se présente sur la vis d'axe](viewer/iter-0010/renders/montage-cote.jpg)

1. **Flancs du module.** Collez et vissez les tasseaux à l'intérieur, à 10 mm du bord, et la
   cale mobile à l'extérieur. Noyez la tête de la vis d'axe côté intérieur ; serrez-la avec
   son écrou bas et du frein-filet.
2. **Caisse du module.** Vissez le plateau et la tablette entre les flancs, puis les panneaux
   de 10 mm sur les tasseaux. Laissez le dos pour la fin.
3. **Plaque au sol.** Collez et vissez ses deux barres et son nez, posez-la à terre. Elle doit
   être là avant le socle : ses barres ne passent pas sous la traverse avant.
4. **Socle.** Vissez les deux traverses sous le fond et les quatre patins. Posez-le par-dessus
   la plaque.
5. **Côté gauche.** Collez les deux cales fixes, enfoncez la bague, vissez le côté sur le fond.
6. **Module en place, à deux.** Posez-le tête en bas sur des cales de **33 mm** : il se trouve
   à la bonne hauteur. Engagez sa vis dans la bague.
7. **Côté droit.** Présentez-le sur l'autre vis, puis vissez-le.
8. **Dos du meuble.** Mettez d'équerre, vissez tous les 10 cm. Percez ensuite les trous de
   broche de 13 mm **à travers le côté et le flanc en une seule fois**, module rangé puis
   module droit.
9. **Portes.** Collez le couvre-joint au dos, tout en haut. Vissez trois charnières par porte.
10. **Pupitre.** Module droit et bloqué, vissez les coulisses, posez le caisson, puis la
    targette au milieu du panneau bas.
11. **Équipement et dos**, seulement après les essais à vide.

## Essayer

**Ouvrir** : ouvrez les portes et rabattez-les contre les côtés, tirez la plaque du pied
jusqu'à la butée, retirez les deux broches, tirez le fronton vers vous puis vers le haut.
Remettez les deux broches **avant de lâcher**, puis sortez le pupitre.

**Ranger** : rentrez le pupitre et laissez tomber la targette, retirez les broches,
accompagnez le module jusqu'en bas, remettez les broches, rentrez la plaque, fermez.

Notez pour chaque essai :

| À mesurer | Comment | Attendu |
|---|---|---|
| Effort au fronton | Pèse-bagage accroché au fronton | Environ 4 kg à vide, 8 kg équipé |
| Durée | Chronomètre, de fermé à prêt à jouer | 60 s au plus (FP2.5) |
| Jeux | Cale entre module et meuble | Au moins 5 mm pendant le retournement |
| Hauteur des commandes | Mètre, puis avis des joueurs | 95 cm |
| Place | Portes ouvertes | 38 cm libres de chaque côté |

## Limites à respecter

- **À deux** pour chaque retournement tant que le mouvement n'est pas maîtrisé. Lâché à
  mi-course, le module retombe dans le meuble.
- **Jamais sans broches** en position borne, et jamais pupitre sorti pendant la manœuvre.
- **Doigts** : le jeu de 12 mm entre le module et les côtés pince. Tenez le fronton, pas les
  bords.
- **Pupitre** : ne vous appuyez pas dessus de tout votre poids, les coulisses du commerce
  portent 35 à 45 kg par paire.
- **Secteur débranché** pendant la manœuvre. Le câblage est l'affaire d'une personne compétente.

## Modifier le prototype

Tout sort de `hardware/cad/wood-prototype/proto_model.py` : changez une cote, relancez
`check.py` puis `build.py`, et les plans, la liste de débit et la vue 3D suivent. Licence du
modèle : CERN-OHL-P-2.0 ; code : MIT.
