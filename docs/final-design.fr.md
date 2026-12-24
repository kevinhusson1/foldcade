# Version finale : écran, étagères, aide au levage

Comment construire la borne de 32 pouces en vrai, avec du bois, une imprimante 3D et de la
quincaillerie du commerce. **Aucune pièce en métal à fabriquer.**

!!! warning "Calculé, pas encore construit"
    Ces solutions sont dessinées en détail dans le [prototype en bois](wood-prototype.md), à construire
    d'abord. N'achetez pas le vérin avant d'avoir pesé la partie qui bascule.

## Qui fabrique quoi

| Fonction | À faire en bois | À imprimer | À acheter |
|---|---|---|---|
| Axe | | Un moyeu creux pour les câbles, un disque | Vis à bois |
| Écran | Traverse et tasseaux | | Quatre vis M4 |
| Étagères | Deux planches | | Vis à bois |
| Côtés du meuble | Deux panneaux sur des lattes | | Vis à bois |
| Aide au levage | | Un cache d'écrou | Un vérin à gaz, deux vis M8 |
| Câbles | Un canal dans le flanc | Couvercle et sortie | Collier, gaine tressée |
| Butées | Traverse et tampons | | Vis à bois, feutre |
| Plaque au sol | Plaque et leviers en contreplaqué, montrés par la [maquette 0013](journal/0013-32-inch-scale-model.md) | Galets | Vis servant d'axes |
| Verrou caché | | Fourchettes, boîtiers, coulisseaux | Deux vis M12, deux ressorts |
| Pupitre | Caisson, joues et fond de 3 mm | Loquet, cales | Glissières, une vis M8, un ressort |
| Portes | | Gâche, bagues, clé | Deux vis M5, deux aimants |

## Tenir l'écran de 32 pouces

![L'écran vu de l'arrière, sur sa traverse](viewer/iter-0016/renders/ecran.jpg)

L'écran choisi, un Samsung S32FG506EU, pèse 3,6 kg sans son pied et porte quatre trous filetés au dos, à
100 mm d'écart : la fixation **VESA**. Il se visse sur une planche.

1. **La traverse** : une planche de contreplaqué de 724 × 200 × 18 mm, posée entre les deux flancs.
   Elle rigidifie aussi la borne.
2. **Les tasseaux**, collés et vissés sur les flancs : un derrière la traverse, un dessous, un
   dessus. Celui du dessus compte autant que celui du dessous, car **l'écran se range tête en bas**.
3. **Les vis** : quatre M4, par l'arrière, à travers la traverse. Leur longueur dépend de l'écran :
   18 mm de bois, plus la profondeur du filetage indiquée par le fabricant.
4. **Le cadre** : un panneau de 10 mm, posé par l'avant, cache le bord de l'écran.

Pour changer d'écran : ouvrez le dos, retirez quatre vis, sortez l'écran par l'avant.

**Pour un autre écran** : 718 mm de large au plus, fixation VESA 100 × 100, pied démontable. Une dalle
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

- Deux planches de 770 × 200 × 18 mm, vissées par les côtés et par le dos : elles renforcent le
  meuble.
- Un appareil peut dépasser jusqu'à 240 mm, prises comprises, s'il reste à plus de 4 cm des côtés.
- Un **hub USB** sous l'étagère haute, pour brancher et recharger les manettes.
- Des ouïes dans le dos, derrière les appareils. **On éteint tout avant de refermer.**
- Sous l'étagère basse, laissez vide : c'est là que passe la casquette.

Le mini-PC quitte ainsi la partie qui bascule : environ 2,5 kg de moins à soulever. Ses câbles vers
l'écran passent dans l'axe, là où ils bougent le moins.

## Les côtés cachent tout

![Le vérin dans le côté droit, à mi-course, peau retirée](viewer/iter-0018/renders/verin-mi-course.jpg)

Une fois la borne ouverte, on ne doit voir ni câble ni vérin. Chaque côté du meuble est donc un sandwich
de 40 mm : une joue, des lattes, une peau. Le mécanisme est dans le creux de 20 mm.

- **À gauche, les câbles.** L'axe est un tube imprimé de 80 mm. Les câbles le traversent et se balancent
  dans le creux pendant la rotation. Au plus serré, ils tournent avec un rayon de 6 cm.
- **À droite, l'aide au levage.** Un seul vérin à gaz, court, vissé sur le disque imprimé qui sert d'axe. Il
  ne sort jamais du meuble : pas de fente, pas de volet, rien qui bouge sur le dessus.

## L'aide au levage

| | Sans aide | Avec le vérin |
|---|---|---|
| Effort maximal à la casquette | 97 N, environ 10 kg | **64 N, environ 6,5 kg** |
| Borne droite | Tient seule | Tient seule, mais moins de 2 kg de traction la ramènent : le pupitre sorti la bloque |
| Borne rangée | Reste en bas | Reste en bas, retenue par les portes |

- **Vérin** : 800 N, 80 mm de course, 245 mm d'axe en axe, tube de 18 mm au plus, embouts plats percés.
- **Sur la borne** : vis M8 à 25 mm derrière l'axe et 17 mm au-dessus.
- **Sur le meuble** : vis M8 à 185 mm devant l'axe et 107 mm au-dessous.
- Plus près de l'axe, le vérin aide un peu moins : 1,2 kg de plus à la main, pour un dessus qui ne bouge pas.
- Le calcul complet est dans `hardware/cad/wood-prototype/check.py` : on y mettra les masses pesées. Le
  premier calcul, avec deux vérins, reste dans `hardware/cad/lift-assist/`.

### Précautions
- Pesez la partie qui bascule, puis choisissez la force : un vérin trop fort ferait remonter la borne
  toute seule.
- Pupitre sorti avant de poser ou de retirer le vérin : la borne est alors bloquée. Il pousse avec 80 kg.
- Un vérin s'use. Sans lui, l'effort revient à 10 kg : la borne doit rester manœuvrable à deux.

## Le verrouillage

![Le verrou caché, pupitre sorti](viewer/iter-0017/renders/verrou-bloque.jpg)

Le pupitre commande deux verrous cachés dans la borne : il les libère en sortant et les retire en rentrant. Les
côtés du meuble n'ont ni trou ni poignée. Les portes se bloquent seules et s'ouvrent avec une clé aimantée. Le
détail est dans le [prototype en bois](wood-prototype.md#le-verrou-cache).

## Ce qui reste à décider
- Le bandeau : un logo lumineux fixe, ou un affichage animé.
