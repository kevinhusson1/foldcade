# Version finale : écran, étagères, aide au levage

Comment construire la borne de 32 pouces en vrai, avec du bois, une imprimante 3D et de la
quincaillerie du commerce. **Aucune pièce en métal à fabriquer.**

!!! warning "Proposition à valider"
    L'écran et les étagères sont vérifiés sur la [maquette](scale-model.md). L'aide au levage est
    un calcul, pas encore un essai. Rien n'est construit : n'achetez pas les vérins avant d'avoir
    pesé la partie qui bascule.

## Qui fabrique quoi

| Fonction | À faire en bois | À imprimer | À acheter |
|---|---|---|---|
| Axe | | Deux bagues | Deux vis M12 |
| Écran | Traverse et tasseaux | | Quatre vis M4 |
| Étagères | Deux planches | | Vis à bois |
| Aide au levage | | | Deux vérins à gaz et leurs platines à visser |
| Butées | Cales | | Vis à bois |
| Plaque au sol | Plaque et leviers en contreplaqué | Galets | Vis servant d'axes |
| Loquet | | Loquet et bouton | Un ressort |

## Tenir l'écran de 32 pouces

![L'écran vu de l'arrière, sur sa traverse](viewer/iter-0013/renders/fixation-ecran.jpg)

Un écran de 32 pouces pèse environ 6 kg sans son pied et porte quatre trous filetés au dos, à
100 mm d'écart : la fixation **VESA**. Il se visse sur une planche.

1. **La traverse** : une planche de contreplaqué de 734 × 200 × 18 mm, posée entre les deux flancs.
   Elle rigidifie aussi la borne.
2. **Les tasseaux**, collés et vissés sur les flancs : un derrière la traverse, un dessous, un
   dessus. Celui du dessus compte autant que celui du dessous, car **l'écran se range tête en bas**.
3. **Les vis** : quatre M4, par l'arrière, à travers la traverse. Leur longueur dépend de l'écran :
   18 mm de bois, plus la profondeur du filetage indiquée par le fabricant.
4. **Le cadre** : un panneau de 10 mm, posé par l'avant, cache le bord de l'écran.

Pour changer d'écran : ouvrez le dos, retirez quatre vis, sortez l'écran par l'avant.

**Choisir l'écran** : 728 mm de large au plus, fixation VESA 100 × 100, pied démontable. Une dalle
IPS garde ses couleurs vue d'en haut comme d'en bas, donc pour un adulte et pour un enfant.
**Achetez-le avant de couper le bois** : son épaisseur fixe la place des tasseaux.

## Les étagères

![Borne rangée, en coupe : les étagères tiennent devant l'écran](viewer/iter-0013/renders/etageres-rangees.jpg)

Rangée, la borne remplit presque tout le meuble. Mais l'écran regarde alors le dos et laisse un
creux que rien ne traverse pendant le mouvement. Les étagères sont dans ce creux.

| | Dessus de la planche | Hauteur libre | Profondeur |
|---|---|---|---|
| Étagère haute | 518 mm du sol | 147 mm | 200 mm |
| Étagère basse | 343 mm du sol | 157 mm | 200 mm |

- Deux planches de 794 × 200 × 18 mm, vissées par les côtés et par le dos : elles renforcent le
  meuble.
- Un appareil peut dépasser jusqu'à 240 mm, prises comprises, s'il reste à plus de 4 cm des côtés.
- Un **hub USB** sous l'étagère haute, pour brancher et recharger les manettes.
- Des ouïes dans le dos, derrière les appareils. **On éteint tout avant de refermer.**
- Sous l'étagère basse, laissez vide : c'est là que passe la casquette.

Le mini-PC quitte ainsi la partie qui bascule : environ 2,5 kg de moins à soulever. Ses câbles vers
l'écran passent près de l'axe, là où ils bougent le moins.

## L'aide au levage

![Place des vérins et effort à la poignée](viewer/iter-0013/renders/aide-levage.fr.svg)

**Deux vérins à gaz**, comme ceux d'un hayon de voiture ou d'un lit coffre. Ils se vissent sur le
bois avec leurs platines.

| | Sans aide | Avec deux vérins |
|---|---|---|
| Effort maximal à la poignée | 113 N, environ 11 kg | **44 N, environ 4,5 kg** |
| Borne droite | Tient seule, à peine | Tient seule, franchement |
| Borne rangée | Reste en bas | Reste en bas |

- **Vérin** : 250 N, 585 mm sorti, 250 mm de course. Un par côté.
- **Sur la borne** : rotule 110 mm au-dessus de l'axe.
- **Sur le meuble** : rotule 450 mm sous l'axe et 120 mm devant.
- Ainsi placé, le vérin passe à 23 mm de la vis d'axe, sans jamais la toucher.
- Le calcul est dans `hardware/cad/lift-assist/lift_assist.py` : on y mettra les masses pesées.

### Ce que cela change dans les côtés
Un vérin a besoin d'environ 22 mm entre la borne et le côté du meuble. Avec cet espace, **le double
côté creux n'est plus nécessaire** : une seule planche de 18 mm suffit, et le vérin, les cales, le
levier de la plaque et les câbles se fixent à plat dessus, sans rien creuser. Le meuble ferait
85 cm de large au lieu de 83.

### Précautions
- Pesez la partie qui bascule, puis choisissez la force : un vérin trop fort ferait remonter la
  borne toute seule.
- Un vérin s'use. Sans lui, l'effort revient à 11 kg : la borne doit rester manœuvrable à deux.
- Bloquez la borne avant de démonter un vérin.
- Un espace de 22 mm peut pincer un doigt : prévoir un joint souple sur le devant.

## À décider
Adopter ou non ces côtés simples avec 22 mm d'espace et deux vérins. Si oui, le mécanisme final et
le prototype en bois seront redessinés ainsi.
