# Cahier des charges

| | |
|---|---|
| **Document** | Cahier des charges fonctionnel de FoldCade |
| **Version** | 0.2 (brouillon) |
| **Date** | 2026-12-23 |
| **Statut** | À valider par le porteur du projet |
| **Sources** | [Concept](concept.md) · [Journal 0001](journal/0001-reference-analysis.md) · [Journal 0002](journal/0002-scoping.md) · [Sécurité](safety.md) · [Juridique](legal.md) |

!!! info "Comment lire ce document"
    Le cahier des charges dit **ce que la borne doit faire** et **à quel niveau**,
    pas comment le faire : les solutions sont choisies dans l'[étude de conception](study-hybrid-concept.md)
    et actées dans des ADR. Les niveaux chiffrés sont des **propositions de
    départ** ; ils seront confirmés par l'étude, le calcul ou l'essai. Les valeurs
    tirées de normes sont à vérifier sur le texte de la norme.

## Historique des révisions

| Version | Date | Changement | Journal |
|---|---|---|---|
| 0.2 | 2026-12-23 | Écran de 32 pouces, plus bas ; casquette avec enceintes et bandeau LED ; commandes inclinées ; étagères ; aucune pièce en métal à fabriquer | [0012](journal/0012-32-inch-sketches.md) |
| 0.1 | 2026-11-24 | Première version complète : analyse fonctionnelle, pupitre-tiroir, maquette 3D animée, maquette imprimée | [0003](journal/0003-specification.md) |

## 1. Présentation du projet

### 1.1 Contexte
Une borne d'arcade complète prend de la place et ne s'accorde pas avec un salon.
Les deux références analysées montrent deux compromis opposés : Swap Arcade offre
une vraie borne qui devient un buffet, mais au prix d'un mécanisme industriel,
fermé et breveté ; la borne de Chappel est simple à construire, mais reste un
meuble mural au format réduit. FoldCade cherche l'intersection.

### 1.2 Objectif
Concevoir une borne d'arcade 2 joueurs, **posée au sol et déplaçable**, qui :

1. offre une **expérience de jeu authentique**, en arcade comme en émulation de consoles récentes ;
2. **disparaît** en mode meuble : un buffet crédible, sans aucun indice ;
3. reste **constructible** avec des outils de base et une imprimante 3D, et entièrement **libre**.

Le cahier des charges doit permettre de produire une **maquette numérique 3D
animée** (ouverture et fermeture du meuble, sortie du pupitre) et une **maquette
physique imprimée en 3D** pour manipuler la transformation avant de construire.

### 1.3 Périmètre

| Inclus | Exclu |
|---|---|
| Meuble, mécanisme de transformation, pupitre-tiroir | Jeux, ROMs, BIOS, firmwares, clés |
| Intégration du PC, de l'écran, du son, des commandes, du capteur de mouvement | Vente de bornes ou de kits par le projet |
| Câblage électrique et schémas | Développement d'émulateurs |
| Configuration logicielle (système, frontend, mappages) | Choix imposé d'un modèle de PC unique |
| Maquette numérique, animation, maquette imprimée | Version CNC ou découpe laser (variante ultérieure) |
| Documentation bilingue, nomenclature, guide de montage, journal | |

**Budget :** non contraint pendant la phase concept (D6). Les coûts sont relevés
dans la nomenclature au fil de l'eau.

### 1.4 Utilisateurs et parties prenantes

| Partie prenante | Attente principale |
|---|---|
| Joueurs (adultes, adolescents) | Jouer confortablement, debout au pupitre ou assis à la manette |
| Foyer (y compris enfants, visiteurs) | Un beau meuble, sûr, silencieux |
| Constructeur (bricoleur) | Des plans clairs, réalisables avec des outils de base |
| Contributeurs | Des sources ouvertes, un historique lisible, des formats ouverts |
| Porteur du projet | Une conception traçable, itération par itération |

## 2. Expression du besoin

### 2.1 Bête à cornes

- **À qui rend-il service ?** Aux joueurs et à leur foyer.
- **Sur quoi agit-il ?** Sur le temps de jeu et sur l'espace de vie.
- **Dans quel but ?** Jouer à de vrais jeux d'arcade et de consoles, à deux, sans
  sacrifier une pièce ni son esthétique.

### 2.2 Scénarios d'usage

| ID | Scénario |
|---|---|
| S1 | **Soirée arcade** : deux joueurs ouvrent la borne, sortent le pupitre et jouent debout pendant deux heures. |
| S2 | **Jeu console** : un joueur, assis à 2–3 m, joue à un jeu PS3 ou Switch avec une manette sans fil ; le pupitre reste rentré. |
| S3 | **Jeu Wii en famille** : quatre joueurs utilisent des Wiimotes face à l'écran. |
| S4 | **Rangement** : en fin de soirée, une personne seule referme la borne en moins d'une minute ; il ne reste qu'un buffet. |
| S5 | **Déplacement** : la borne fermée est roulée du salon vers une autre pièce et franchit un seuil de porte. |
| S6 | **Maintenance** : on nettoie les filtres, remplace un bouton ou change de PC sans démonter le meuble. |
| S7 | **Construction** : un contributeur construit la borne avec des outils de base et une imprimante 3D, en suivant le guide. |
| S8 | **Prototypage** : avant de couper le bois, on imprime la maquette à l'échelle et on manipule la transformation. |

## 3. Situations de vie

| Situation | Exigences principales concernées |
|---|---|
| Conception (CAO, animation, maquette imprimée) | FC8, FC9, FC7 |
| Fabrication (découpe, impression, assemblage) | FC3 |
| Mise en service (câblage, logiciel) | FC4, FC1 |
| Utilisation en mode meuble | FP2, FC2 |
| Transformation (ouverture, fermeture, tiroir) | FP2, FP3, FC1 |
| Utilisation en mode borne | FP1, FP3, FP4, FC2 |
| Rangement des accessoires | FP5 |
| Déplacement | FP6, FC1 |
| Maintenance et évolution | FC5, FC4 |
| Fin de vie (démontage, recyclage) | FC5 |

**Environnement d'utilisation :** intérieur domestique, 15–30 °C, 30–70 %
d'humidité relative, sol plat (parquet, carrelage, moquette rase), pas d'exposition
à l'eau.

## 4. Analyse fonctionnelle

### 4.1 Milieux extérieurs
Joueurs · enfants et visiteurs · pièce et sol · réseau électrique · PC et
émulateurs · manettes, Wiimotes et Joy-Con · ambiance (chaleur, poussière, bruit) ·
constructeur et ses outils · imprimante 3D · cadre juridique (licences, brevets,
droits des jeux) · contributeurs et documentation.

### 4.2 Liste des fonctions

| ID | Fonction |
|---|---|
| **FP1** | Permettre à deux joueurs de jouer à des jeux d'arcade et de consoles émulées dans une posture confortable |
| **FP2** | Se transformer, à la main et en sécurité, d'un meuble d'apparence ordinaire en borne, et inversement |
| **FP3** | Présenter le pupitre de commandes au joueur en le sortant comme un tiroir, de façon rigide et stable |
| **FP4** | Permettre le jeu à la manette et le jeu à détection de mouvement (Wiimotes, gyroscope) |
| **FP5** | Ranger et recharger manettes et accessoires |
| **FP6** | Pouvoir être déplacé d'une pièce à l'autre par une personne |
| **FC1** | Assurer la sécurité des personnes (pincement, basculement, électricité, chaleur) |
| **FC2** | S'intégrer à un intérieur (aspect, bruit, lumière, consommation) |
| **FC3** | Être constructible avec des outils de base et une imprimante 3D |
| **FC4** | Héberger, alimenter et refroidir un PC puissant et ses périphériques |
| **FC5** | Être maintenable, réparable et évolutif |
| **FC6** | Respecter le cadre juridique |
| **FC7** | Être documenté ouvertement et permettre la collaboration |
| **FC8** | Disposer d'une maquette numérique 3D paramétrique et animée |
| **FC9** | Pouvoir être reproduit en maquette imprimée 3D manipulable |

### 4.3 Caractérisation des fonctions

**Flexibilité :** **F0** impératif · **F1** peu négociable · **F2** négociable · **F3** très négociable (souhait).

#### FP1 — Jouer

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FP1.1 | Joueurs simultanés au pupitre | 2 | F0 |
| FP1.2 | Commandes par joueur | 1 joystick 8 directions, 6 à 8 boutons d'action (nombre fixé par l'étude), start, crédit/select | F1 |
| FP1.3 | Boutons de fonction partagés | ≥ 2 (menu/raccourci, volume ou pause) | F2 |
| FP1.4 | Écran | 16:9, diagonale 32" (corps de 728 mm de large au plus), fixation VESA 100 × 100, entrée HDMI ou DisplayPort | F1 |
| FP1.5 | Hauteur du dessus du pupitre (jeu debout) | 900–1 000 mm du sol à l'arrière ; partie des commandes inclinée de 5 à 7° vers le joueur | F1 |
| FP1.6 | Hauteur du centre de l'écran | 1 200–1 300 mm du sol : lisible par un enfant de 1,28 m, haut de l'image visible par un adulte de 1,88 m | F1 |
| FP1.7 | Inclinaison de l'écran | 5–15° vers l'arrière | F2 |
| FP1.8 | Largeur utile du pupitre | ≥ 700 mm pour deux joueurs côte à côte | F1 |
| FP1.9 | Profondeur utile du pupitre | 250–350 mm | F1 |
| FP1.10 | Son | Stéréo, enceintes sous la casquette, au-dessus de l'écran et tournées vers les joueurs ; molette de volume sous l'écran | F2 |
| FP1.11 | Émulation | Consoles rétro à pleine vitesse ; PS3, Xbox 360 et Switch : liste de jeux de test (à établir) jouable en 1080p ; PS4 : au mieux | F1 |
| FP1.12 | Latence des commandes du pupitre | Encodeur USB interrogé à 1 000 Hz (≤ 1 ms) | F2 |
| FP1.13 | Démarrage et extinction | Menu affiché ≤ 60 s après appui ; extinction propre par bouton, sans clavier | F2 |
| FP1.14 | Jeu assis | Écran lisible depuis un canapé à 2–3 m, pupitre rentré | F2 |
| FP1.15 | Commandes de la borne | Marche, reset protégé d'un appui accidentel et volume, sous l'écran | F1 |
| FP1.16 | Bandeau lumineux | À LED, au-dessus de l'écran, face aux joueurs | F2 |

#### FP2 — Se transformer

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FP2.1 | Discrétion en mode meuble | Aucun écran, bouton, joystick, logo ou LED visible ; façades sans vis apparente | F0 |
| FP2.2 | Enveloppe en mode meuble | H 900–1 100 mm · L ≤ 850 mm · P ≤ 500 mm (pour comparaison, Swap Arcade : 91 × 74 × 34 cm) | F1 |
| FP2.3 | Hauteur en mode borne | ≤ 1 850 mm | F1 |
| FP2.4 | Manœuvre | Par une personne seule, sans outil | F0 |
| FP2.5 | Durée d'une transformation | ≤ 60 s (ouverture ou fermeture, tiroir compris) | F2 |
| FP2.6 | Effort de manœuvre à la poignée | ≤ 100 N sur toute la course | F1 |
| FP2.7 | Mouvement contrôlé | Lâcher la partie mobile à n'importe quelle position ne provoque ni chute ni accélération dangereuse (contrepoids, amortisseur ou frein) | F0 |
| FP2.8 | Verrouillage | Positions fermée et ouverte verrouillées automatiquement ; verrouillage redondant en mode borne ; déverrouillage volontaire en deux gestes | F0 |
| FP2.9 | Ordre des opérations | Fermeture impossible tant que le pupitre est sorti (détrompage mécanique) | F1 |
| FP2.10 | Câbles | Aucun débranchement pour transformer ; câbles guidés, sans pincement ni pliage serré | F0 |
| FP2.11 | Endurance | ≥ 5 000 cycles ouverture/fermeture sans jeu perceptible | F2 |
| FP2.12 | Mise en veille automatique | Détection de la position fermée pour éteindre ou mettre en veille | F3 |

#### FP3 — Pupitre-tiroir

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FP3.1 | Principe | Le pupitre (joysticks, boutons) sort du meuble vers le joueur comme un tiroir | F0 |
| FP3.2 | Course de sortie | 150–300 mm, fixée par l'ergonomie (FP1.5, FP1.9) | F1 |
| FP3.3 | Positions | Rentrée et sortie, chacune verrouillée ; positions intermédiaires facultatives | F1 |
| FP3.4 | Rigidité en service | Flèche au bord avant ≤ 1 mm sous 2 × 150 N appliqués aux zones des joysticks | F1 |
| FP3.5 | Jeu | Aucun jeu perceptible, vertical ou latéral (≤ 0,5 mm), pendant le jeu | F1 |
| FP3.6 | Résistance | 750 N au milieu du bord avant (appui d'un adulte) : ni rupture, ni déformation permanente, ni sortie des glissières | F0 |
| FP3.7 | Non-basculement | Pupitre sorti et chargé selon FP3.6, roulettes freinées : la borne ne bascule pas | F0 |
| FP3.8 | Effort de sortie et de rentrée | ≤ 50 N | F2 |
| FP3.9 | Aspect en mode meuble | La façade du pupitre se confond avec le meuble (par exemple une façade de tiroir crédible), jeux d'aspect ≤ 3 mm | F1 |
| FP3.10 | Câblage | Les câbles du pupitre suivent la course sans contrainte (boucle de service ou chaîne porte-câbles) | F0 |
| FP3.11 | Maintenance | Le dessus du pupitre s'ouvre ou se dépose pour accéder aux boutons sans démonter le tiroir | F1 |

#### FP4 — Manettes et mouvement

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FP4.1 | Manettes sans fil modernes | ≥ 4 manettes compatibles XInput utilisables simultanément | F1 |
| FP4.2 | Wiimotes réelles | Barre capteur IR intégrée, centrée au-dessus ou au-dessous de l'écran, invisible en mode meuble | F1 |
| FP4.3 | Mouvement pour l'émulation Switch | Gyroscope des Joy-Con ou de manettes compatibles pris en charge | F1 |
| FP4.4 | Portée Bluetooth | Liaison stable à 3 m devant la borne pour ≥ 4 appareils ; récepteur éloigné des masses métalliques | F1 |
| FP4.5 | Pistolets IR | Cadre de LED IR autour de l'écran, compatible avec des pistolets du commerce | F3 |

#### FP5 — Ranger et recharger

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FP5.1 | Capacité de rangement | 4 manettes, 4 Wiimotes avec nunchuks, 2 paires de Joy-Con, câbles | F2 |
| FP5.2 | Recharge | Recharge USB intégrée, alimentée par l'alimentation générale | F2 |
| FP5.3 | Accès au rangement | Accessible aussi en mode meuble (amélioration par rapport à Swap Arcade) | F2 |
| FP5.4 | Étagères | Dans le bas du meuble, pour un mini-PC, une console et des manettes USB, sans rien à vider pour refermer | F1 |

#### FP6 — Déplacer

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FP6.1 | Mobilité | Roulettes, dont au moins deux à frein ; déplacement par une personne sur sol plat | F0 |
| FP6.2 | Effort de poussée | ≤ 150 N au démarrage sur sol dur | F2 |
| FP6.3 | Seuils | Franchit un seuil de 15 mm | F2 |
| FP6.4 | Masse totale | ≤ 100 kg, PC et écran compris | F2 |
| FP6.5 | Passage de porte | Passe une porte de 700 mm de passage libre, borne fermée | F1 |
| FP6.6 | Sols | Roues qui ne marquent pas les sols | F2 |
| FP6.7 | Discrétion | Roulettes masquées par le socle en mode meuble | F3 |

#### FC1 — Sécurité

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FC1.1 | Pincement et cisaillement | Écarts variables entre pièces mobiles < 8 mm ou > 25 mm (règle usuelle des normes mobilier, à vérifier) | F0 |
| FC1.2 | Stabilité | Pas de basculement fermé, ouvert, pendant la transformation, pupitre sorti chargé ; méthodes d'essai inspirées de l'EN 16122 et de l'EN 14749 (à vérifier) | F0 |
| FC1.3 | Électricité | Une seule entrée secteur (embase IEC avec fusible et interrupteur), terre raccordée, câblage secteur minimal et protégé | F0 |
| FC1.4 | Températures | Surfaces accessibles ≤ 48 °C à 30 °C ambiants ; composants dans les limites du fabricant ; pas de PLA près des sources chaudes | F0 |
| FC1.5 | Enfants | Pas de petite pièce démontable sans outil ; verrous non actionnables par accident | F1 |
| FC1.6 | Matériaux | Panneaux à faible émission de formaldéhyde ; finitions adaptées au mobilier intérieur | F1 |

#### FC2 — Intégration à l'intérieur

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FC2.1 | Bruit en jeu | ≤ 40 dB(A) à 1 m, PC en charge | F2 |
| FC2.2 | Bruit au repos | ≤ 30 dB(A) à 1 m, menu affiché | F2 |
| FC2.3 | Lumière | Aucune lumière visible en mode meuble | F1 |
| FC2.4 | Consommation | Coupure totale possible par l'interrupteur général | F1 |
| FC2.5 | Finitions | Plusieurs teintes possibles ; décor arcade personnalisable (vinyle) en mode borne | F3 |

#### FC3 — Fabrication

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FC3.1 | Outillage | Outils de base (hypothèse H1 : perceuse-visseuse, scie sauteuse, scie circulaire avec guide, ponceuse, serre-joints) ; pas de CNC ; débit des panneaux en magasin possible | F0 |
| FC3.2 | Impression 3D | Imprimante grand public (hypothèse H2 : plateau 220 × 220 × 250 mm), PLA, PETG ou ASA selon la pièce | F0 |
| FC3.3 | Précision | Gabarits imprimés pour les perçages et assemblages critiques | F1 |
| FC3.4 | Panneaux | Formats standard, épaisseurs 16–19 mm ; nombre de plaques minimisé | F2 |
| FC3.5 | Quincaillerie | Références standard, disponibles en grande surface ou en ligne, au moins une alternative chacune | F1 |
| FC3.6 | Compétences | Bricoleur confirmé ; câblage secteur par une personne compétente | F1 |
| FC3.7 | Temps de construction | ≤ 4 week-ends hors impression | F3 |
| FC3.8 | Métal | Aucune pièce en métal à fabriquer : seulement de la quincaillerie du commerce, à visser | F0 |

#### FC4 — Électronique et PC

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FC4.1 | Compartiment PC | Accueille au choix un mini-PC ou un PC compact jusqu'à 15 L (Mini-ITX avec carte graphique double épaisseur) | F1 |
| FC4.2 | Dissipation | Conçu pour 350 W dissipés en continu | F1 |
| FC4.3 | Ventilation | Flux d'air entrée basse filtrée, sortie haute ; air interne ≤ ambiant + 15 °C en charge | F1 |
| FC4.4 | Alimentation | Mise sous tension par un bouton du pupitre ; extinction propre ; recharge des accessoires coupée avec l'interrupteur général | F1 |
| FC4.5 | Encodeur du pupitre | XInput au minimum ; multi-mode (DInput, Switch) souhaité ; firmware libre préféré | F1 |
| FC4.6 | Ports en façade discrète | ≥ 2 USB accessibles sans ouvrir le meuble | F2 |
| FC4.7 | Réseau | Wi-Fi, ou passage prévu pour un câble Ethernet | F2 |
| FC4.8 | Évolutivité | Remplacement du PC sans modifier le meuble (platine de fixation universelle) | F1 |

#### FC5 — Maintenance

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FC5.1 | Accès technique | PC, alimentation et filtres accessibles en ≤ 10 min, sans outil spécial ni dépose d'un panneau lourd | F1 |
| FC5.2 | Filtres | Nettoyables sans outil | F1 |
| FC5.3 | Pièces d'usure | Boutons, joysticks, glissières, vérins ou ressorts standard et remplaçables | F0 |
| FC5.4 | Repérage | Schéma de câblage complet, connecteurs repérés | F0 |
| FC5.5 | Fin de vie | Démontable par matériau (bois, métal, électronique) | F2 |

#### FC6 — Cadre juridique

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FC6.1 | Licences | Matériel CERN-OHL-P-2.0, logiciel MIT, docs CC BY 4.0, attribution obligatoire | F0 |
| FC6.2 | Contenus | Aucun jeu, ROM, BIOS, firmware ni clé, ni lien pour en obtenir | F0 |
| FC6.3 | Brevet | Pas de reproduction de la cinématique brevetée de Swap Arcade ; vérification avant publication d'un mécanisme proche | F0 |
| FC6.4 | Marques | Aucun logo ni visuel de marque sur les rendus et décors fournis | F0 |

#### FC7 — Documentation et collaboration

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FC7.1 | Langues | Toute la documentation en français et en anglais | F0 |
| FC7.2 | Formats ouverts | STEP, DXF/SVG, PDF, STL/3MF, glTF à côté des sources | F0 |
| FC7.3 | Journal de bord | Une entrée par étape ; itérations conservées | F0 |
| FC7.4 | Nomenclature | Quantités, prix datés, fournisseurs, alternatives | F1 |
| FC7.5 | Guide de montage | Pas à pas, illustré par des vues 3D et des photos | F1 |

#### FC8 — Maquette numérique 3D et animation

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FC8.1 | Modèle | Modèle 3D complet (meuble, mécanismes, pupitre, volumes de l'électronique), source dans un logiciel libre (FreeCAD de préférence) | F1 |
| FC8.2 | Paramétrage | Cotes maîtresses pilotées par une table de paramètres unique (hauteurs, largeur, épaisseurs, course du tiroir, taille d'écran) | F1 |
| FC8.3 | États modélisés | E0 meuble fermé · E1 déverrouillé · E2 transformation (positions intermédiaires) · E3 borne ouverte, pupitre rentré · E4 pupitre sorti · E5 accès maintenance | F1 |
| FC8.4 | Vue 3D et animation | Vue 3D consultable et animation de la séquence complète fermé ↔ ouvert ↔ pupitre sorti | F0 |
| FC8.5 | Diffusion | Vidéo (MP4 ou GIF) intégrée à la documentation ; visionneuse 3D interactive dans le navigateur (glTF : rotation, zoom, curseur de la séquence), sans installation | F1 |
| FC8.6 | Collisions | Aucune interférence sur toute la course ; jeu ≥ 3 mm entre pièces mobiles en bois | F1 |
| FC8.7 | Ergonomie | Mannequins 5e centile femme et 95e centile homme pour vérifier hauteurs et portées, debout et assis | F2 |
| FC8.8 | Niveaux de détail | LOD0 volumes (étude) · LOD1 panneaux et mécanisme (v0.1) · LOD2 quincaillerie et électronique (v0.2) | F2 |
| FC8.9 | Versions | Chaque itération du modèle conservée et rattachée à une entrée du journal | F0 |

#### FC9 — Maquette imprimée en 3D

| ID | Critère | Niveau | Flex. |
|---|---|---|---|
| FC9.1 | But | Maquette simplifiée, manipulable à la main, qui reproduit la transformation du meuble et la sortie du pupitre | F0 |
| FC9.2 | Échelle | 1:5 (variante rapide 1:10) | F1 |
| FC9.3 | Taille des pièces | Chaque pièce tient sur un plateau 220 × 220 × 250 mm | F0 |
| FC9.4 | Fonctions reproduites | Cinématique complète, butées, positions verrouillées fermée et ouverte, tiroir | F1 |
| FC9.5 | Articulations | Axes en filament 1,75 mm, tige acier 2–3 mm ou vis M3 ; glissières du tiroir simplifiées (rails imprimés) | F2 |
| FC9.6 | Origine | Générée à partir du même modèle paramétrique (paramètre d'échelle, parois ≥ 2 mm, jeux fonctionnels 0,3 mm) | F1 |
| FC9.7 | Impression | PLA, buse 0,4 mm, couche 0,2 mm, sans supports si possible ; ≤ 24 h et ≤ 1 kg de filament au total | F2 |
| FC9.8 | Lest | Emplacements pour lester la maquette (écrous, billes) afin de visualiser contrepoids et basculement | F3 |
| FC9.9 | Limite | La maquette valide la cinématique, pas la résistance : les efforts ne se transposent pas à l'échelle | F0 |

## 5. Contraintes déjà décidées

| ID | Décision ([journal 0002](journal/0002-scoping.md), [0003](journal/0003-specification.md)) | Fonctions concernées |
|---|---|---|
| D1 | Meuble posé au sol et déplaçable, sans fixation murale | FP6, FC1.2 |
| D2 | Mini-PC ou PC compact puissant, pas de Raspberry Pi | FC4 |
| D3 | Émulation jusqu'à PS3, Xbox 360, Switch, PS4 si possible | FP1.11 |
| D4 | Vraies Wiimotes, capteur de mouvement, gyroscope pour la Switch | FP4 |
| D5 | Outils de base, impression 3D dans la boucle, pas de CNC | FC3 |
| D6 | Budget non contraint pendant le concept | 1.3 |
| D7 | Plans entièrement libres | FC6, FC7 |
| D8 | Journal de bord, itérations visibles | FC7.3, FC8.9 |
| D9 | Pupitre sortant comme un tiroir, très rigide, sans basculement | FP3 |
| D10 | Maquette numérique 3D avec animation de fermeture | FC8 |
| D11 | Maquette simplifiée imprimable pour manipuler la transformation | FC9 |

## 6. Livrables attendus

| Jalon | Livrables liés au cahier des charges |
|---|---|
| v0.0 Étude | Concepts croqués, notation, ADR 0004 (mécanisme), ADR plateforme PC ; maquette numérique LOD0 et maquette imprimée 1:10 des concepts finalistes |
| v0.1 Concept | Cahier des charges validé (v1.0) ; maquette numérique LOD1 avec animation et visionneuse 3D ; maquette imprimée 1:5 ; nomenclature préliminaire ; liste de contrôle sécurité |
| v0.2 Plans | Modèle LOD2, plans de débit, STL des pièces réelles, schéma de câblage, guide de montage brouillon |
| v0.3 Prototype | Prototype construit, essais de recette (section 7), coûts réels |
| v1.0 Release | Plans relus, guide complet, image logicielle, paquet de release |

## 7. Validation et recette

| ID | Essai | Méthode | Fonctions vérifiées | Jalon |
|---|---|---|---|---|
| T1 | Animation sans collision | Analyse du modèle sur toute la course | FC8.4, FC8.6, FC1.1 | v0.1 |
| T2 | Manipulation de la maquette 1:5 | Trois personnes ouvrent et ferment la maquette sans explication | FC9, FP2.9 | v0.1 |
| T3 | Calcul de rigidité du pupitre | Calcul de flèche et de stabilité | FP3.4, FP3.7 | v0.1 |
| T4 | Essai de charge du pupitre | 2 × 150 N puis 750 N au bord avant, mesure de flèche | FP3.4–FP3.7 | v0.3 |
| T5 | Essai de stabilité | Charges et efforts selon les méthodes retenues (FC1.2), dans chaque état | FC1.2, FP3.7 | v0.3 |
| T6 | Essai thermique | 1 h de charge PC à 30 °C ambiants, relevé des températures | FC1.4, FC4.2, FC4.3 | v0.3 |
| T7 | Mesure de bruit | Sonomètre à 1 m, au repos et en charge | FC2.1, FC2.2 | v0.3 |
| T8 | Transformation chronométrée | Trois personnes, mesure de durée et d'effort | FP2.4–FP2.6 | v0.3 |
| T9 | Endurance | Cycles ouverture/fermeture et sortie/rentrée du pupitre | FP2.11 | v0.3 |
| T10 | Déplacement | Effort de poussée, seuil de 15 mm, passage de porte | FP6 | v0.3 |
| T11 | Jeu | Liste de jeux de test par console, Wiimotes, gyroscope, 4 manettes | FP1.11, FP4 | v0.3 |
| T12 | Discrétion | Photo du meuble fermé montrée à des personnes non averties | FP2.1, FP3.9 | v0.3 |

## 8. Risques

| Risque | Effet | Parade envisagée |
|---|---|---|
| Mécanisme trop complexe pour des outils de base | Projet non reproductible | Gabarits imprimés, quincaillerie standard, maquette avant découpe |
| Masse élevée (PC, écran, bois) | Déplacement et basculement difficiles | Centre de gravité bas, budget de masse suivi dans la nomenclature |
| Rigidité du pupitre-tiroir insuffisante | Jeu désagréable, risque de basculement | Glissières dimensionnées, calcul T3, essai T4 |
| Chaleur et bruit du PC | Inconfort, panne | Compartiment ventilé dédié, essais T6 et T7 |
| Brevet Swap Arcade | Litige | Principes génériques, vérification avant publication |
| Émulation Switch juridiquement sensible | Retrait de contenus | Documentation limitée à la configuration d'émulateurs libres |
| Bluetooth gêné par le métal | Wiimotes instables | Récepteur placé à l'extérieur des masses métalliques, essai T11 |
| Hauteur d'écran mal adaptée à un usage mixte | Inconfort debout ou assis | Mannequins (FC8.7), maquette, décision dans l'étude |

## 9. Hypothèses et questions ouvertes

| ID | Point | Statut |
|---|---|---|
| H1 | Liste des outils de base | À confirmer |
| H2 | Volume d'impression 220 × 220 × 250 mm | À confirmer |
| H3 | Une seule personne déplace et transforme la borne | À confirmer |
| H4 | Écran 16:9 de 32" | Confirmé (D30) ; modèle exact à choisir |
| Q1 | 6 ou 8 boutons par joueur ? | Ouvert |
| Q2 | Posture principale : debout, assis, les deux ? | Ouvert |
| Q3 | Roulettes visibles ou escamotables ? | Ouvert |
| Q4 | Logiciel 3D pour l'animation : FreeCAD seul, ou FreeCAD puis rendu dans un autre outil ? | Ouvert (proposition D13 au [journal 0004](journal/0004-digital-model.md)) |
| Q5 | Visionneuse 3D : quelle technologie dans la documentation MkDocs ? | Ouvert (proposition D13 au [journal 0004](journal/0004-digital-model.md)) |

## 10. Traçabilité avec les exigences du concept

| Exigence ([concept](concept.md)) | Fonctions |
|---|---|
| R1 commandes | FP1.2, FP1.3 |
| R2 écran | FP1.4, FP1.6, FP1.7 |
| R3 discrétion | FP2.1, FP3.9 |
| R4 mécanisme sûr | FP2.7, FP2.8, FC1 |
| R5 compartiment PC | FC4, FC5.1 |
| R6 outils de base, impression 3D | FC3 |
| R7 budget | 1.3 |
| R8 débit optimisé | FC3.4 |
| R9 câblage | FC5.4, FC7 |
| R10 posé au sol, déplaçable | FP6, FC1.2 |
| R11 émulation | FP1.11 |
| R12 mouvement | FP4 |
| R13 rangement des manettes | FP5 |
| R14 plans libres, journal | FC6, FC7 |
| R15 pupitre-tiroir | FP3 |
| R16 maquette numérique animée | FC8 |
| R17 maquette imprimée | FC9 |

## Glossaire

| Terme | Définition |
|---|---|
| ADR | Architecture Decision Record : fiche qui acte une décision de conception |
| Flexibilité (F0–F3) | Marge de négociation d'un niveau, de impératif (F0) à souhait (F3) |
| FP / FC | Fonction principale (raison d'être) / fonction contrainte (limite imposée) |
| glTF | Format ouvert de scène 3D pour le web, qui peut contenir des animations |
| Gyroscope | Capteur de rotation des Joy-Con et de certaines manettes |
| LOD | Niveau de détail d'un modèle 3D |
| Barre capteur IR | Rangée de LED infrarouges que la caméra de la Wiimote utilise comme repère |
| STEP | Format ouvert d'échange de modèles CAO |
| XInput | Interface standard des manettes sous Windows, reconnue par la plupart des émulateurs |
