# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/) · Versioning: [SemVer](https://semver.org/).

## [Unreleased]

### Added / Ajouté
- Initial repository structure, bilingual docs skeleton, licences (CERN-OHL-P-2.0, MIT, CC BY 4.0).
- Structure initiale du dépôt, squelette de documentation bilingue, licences.
- Logbook (`docs/journal/`) with entries 0001 (reference analysis) and 0002 (scoping).
- Journal de bord (`docs/journal/`) avec les entrées 0001 (analyse des références) et 0002 (cadrage).
- Specification v0.1 (`docs/specification`): functional analysis, drawer control panel, animated 3D model, 3D-printed scale model, acceptance tests; logbook entry 0003.
- Cahier des charges v0.1 (`docs/specification`) : analyse fonctionnelle, pupitre-tiroir, maquette 3D animée, maquette imprimée, essais de recette ; entrée de journal 0003.
- Digital model iteration 0004 (`docs/viewer/iter-0004/`, `docs/model`): parametric 3D viewer animating working concept C1 (states E0–E5), 20 live specification checks, renders; logbook entry 0004.
- Maquette numérique, itération 0004 (`docs/viewer/iter-0004/`, `docs/model`) : visionneuse 3D paramétrique animant le concept de travail C1 (états E0–E5), 20 vérifications en direct, rendus ; entrée de journal 0004.
- Kinematic schematic iteration 0005 (`docs/viewer/iter-0005/`, `docs/schematic`): concept C2, forward flip around a central axis with the drawer panel in the module, 17 live checks, high-position locking options; C1 set aside; logbook entry 0005.
- Schéma cinématique, itération 0005 (`docs/viewer/iter-0005/`, `docs/schematic`) : concept C2, retournement par l'avant autour d'un axe central avec le pupitre-tiroir dans le module, 17 vérifications en direct, pistes de verrouillage de la position haute ; C1 écarté ; entrée de journal 0005.
- Kinematic schematic iteration 0006 (`docs/viewer/iter-0006/`): module split half screen, half control panel, full-depth drawer whose solid-wood rear part comes out from under the screen; logbook entry 0006.
- Schéma cinématique, itération 0006 (`docs/viewer/iter-0006/`) : module partagé moitié écran, moitié pupitre, tiroir sur toute la profondeur dont la partie arrière en bois plein sort de sous l'écran ; entrée de journal 0006.
- Digital model iteration 0007 (`docs/viewer/iter-0007/`, `docs/model` rewritten for concept C2): 3D forward flip, full-depth drawer panel, floor-level anti-tip plate driven by the flip and kept under the panel, 21 live checks; logbook entry 0007.
- Maquette numérique, itération 0007 (`docs/viewer/iter-0007/`, `docs/model` réécrite pour le concept C2) : retournement par l'avant en 3D, pupitre-tiroir pleine profondeur, plaque anti-basculement au sol sortie par le retournement et gardée sous le pupitre, 21 vérifications en direct ; entrée de journal 0007.
- Printable 1:5 scale model, iteration 0008 (`hardware/cad/scale-model-1-5/`, `hardware/3d-prints/scale-model-1-5/`, `docs/viewer/iter-0008/`, `docs/scale-model`): 43 parametric parts, sliced Bambu Lab A1 project, STL/STEP/glTF, 3D view with assembly steps, 21 automatic checks; logbook entry 0008. Not printed yet.
- Maquette imprimable au 1:5, itération 0008 (`hardware/cad/scale-model-1-5/`, `hardware/3d-prints/scale-model-1-5/`, `docs/viewer/iter-0008/`, `docs/scale-model`) : 43 pièces paramétriques, projet Bambu Lab A1 tranché, STL/STEP/glTF, vue 3D avec étapes de montage, 21 vérifications automatiques ; entrée de journal 0008. Pas encore imprimée.
- Scale model iteration 0009 (`docs/viewer/iter-0009/`): one-piece full-height doors on corner hinges, opening 270° flat against the sides, with a top strip; 47 parts, 23 checks, print files redone; logbook entry 0009. Not printed yet.
- Maquette imprimable, itération 0009 (`docs/viewer/iter-0009/`) : portes d'une seule pièce sur toute la hauteur, charnières d'angle, ouverture à 270° à plat contre les côtés, couvre-joint en haut ; 47 pièces, 23 vérifications, fichiers d'impression refaits ; entrée de journal 0009. Pas encore imprimée.
- Simplified full-size wooden prototype, iteration 0010 (`hardware/cad/wood-prototype/`, `hardware/cutting-plans/wood-prototype/`, `hardware/3d-prints/wood-prototype/`, `docs/viewer/iter-0010/`, `docs/wood-prototype`): single-board sides, M12 screw axle, stop blocks, hand pins, foot-pulled plate; dimensioned PDF drawings, cut and hardware lists, 3D view with assembly steps, 20 checks; logbook entry 0010. Not built yet.
- Prototype simplifié en bois à l'échelle 1, itération 0010 (`hardware/cad/wood-prototype/`, `hardware/cutting-plans/wood-prototype/`, `hardware/3d-prints/wood-prototype/`, `docs/viewer/iter-0010/`, `docs/wood-prototype`) : côtés en une planche, axe en vis M12, cales de butée, broches à la main, plaque tirée au pied ; plans PDF cotés, listes de débit et de quincaillerie, vue 3D avec montage, 20 vérifications ; entrée de journal 0010. Pas encore construit.
- Project evolution page (`docs/evolution`): every version side by side, ideas set aside, what to film; one Git tag per step (`iter-0001` to `iter-0011`), logbook rules completed, animation on the front page; logbook entry 0011.
- Page d'évolution du projet (`docs/evolution`) : toutes les versions côte à côte, idées écartées, ce qu'il faut filmer ; une étiquette Git par étape (`iter-0001` à `iter-0011`), règles du journal complétées, animation en page d'accueil ; entrée de journal 0011.
- Sketches of the 32-inch arcade, iteration 0012 (`docs/viewer/iter-0012/`): three outlines compared, C chosen (deep marquee with speakers and LEDs above a lower screen); decision register (`docs/decisions`); specification v0.2; logbook entry 0012.
- Croquis de la borne 32 pouces, itération 0012 (`docs/viewer/iter-0012/`) : trois silhouettes comparées, C retenue (grande casquette, enceintes et LED au-dessus d'un écran plus bas) ; registre des décisions (`docs/decisions`) ; cahier des charges v0.2 ; entrée de journal 0012.
- Printable 1:5 model of the 32-inch arcade, iteration 0013 (`docs/viewer/iter-0013/`): 58 parts, 11 sliced plates, shelves behind the stowed screen, VESA crossbar, sloped controls, 26 checks; final version page (`docs/final-design`) with a gas strut study; logbook entry 0013. Not printed yet.
- Maquette imprimable au 1:5 de la borne 32 pouces, itération 0013 (`docs/viewer/iter-0013/`) : 58 pièces, 11 plateaux tranchés, étagères derrière l'écran rangé, traverse VESA, commandes inclinées, 26 vérifications ; page version finale (`docs/final-design`) avec étude de vérins à gaz ; entrée de journal 0013. Pas encore imprimée.
- 32-inch wooden prototype, iteration 0014 (`docs/viewer/iter-0014/`), set aside by the owner: two gas struts and a simulated cable loop in an open 22 mm gap, 144 parts, 12 pages of drawings, 26 checks; logbook entry 0014.
- Prototype en bois 32 pouces, itération 0014 (`docs/viewer/iter-0014/`), écarté par le porteur : deux vérins à gaz et une boucle de câbles simulée dans un espace ouvert de 22 mm, 144 pièces, 12 pages de plans, 26 vérifications ; entrée de journal 0014.
- 32-inch wooden prototype, iteration 0015 (`docs/viewer/iter-0015/`): sandwich sides hiding the mechanism, 80 mm hollow printed axle for the cables, a single short 800 N gas strut, a flap over its slot, 174 parts, 16 pages of drawings with two full-size templates, 29 checks; `docs/wood-prototype` and `docs/final-design` rewritten; logbook entry 0015. Not built yet.
- Prototype en bois 32 pouces, itération 0015 (`docs/viewer/iter-0015/`) : côtés en sandwich qui cachent le mécanisme, axe creux imprimé de 80 mm pour les câbles, un seul vérin court de 800 N, un volet sur sa fente, 174 pièces, 16 pages de plans dont deux gabarits à l'échelle 1, 29 vérifications ; `docs/wood-prototype` et `docs/final-design` réécrits ; entrée de journal 0015. Pas encore construit.
- Wooden prototype adapted to the Samsung Odyssey G5 S32FG506EU monitor, iteration 0016 (`docs/viewer/iter-0016/`): crossbar moved forward and lowered mount, frame opening fitted to the picture, 700 N strut, six cables (PC and console), 17 pages of drawings with a monitor check page; logbook entry 0016.
- Prototype en bois adapté à l'écran Samsung Odyssey G5 S32FG506EU, itération 0016 (`docs/viewer/iter-0016/`) : traverse avancée et fixation plus basse, fenêtre du cadre ajustée à l'image, vérin de 700 N, six câbles (PC et console), 17 pages de plans dont une page de contrôle de l'écran ; entrée de journal 0016.

### Changed / Modifié
- Concept: Swap Arcade public specs, decisions D1–D8, requirements R1–R14 (floor-standing movable cabinet, powerful PC, motion controls, basic tools + 3D printing).
- Concept : spécifications publiques de Swap Arcade, décisions D1–D8, exigences R1–R14 (meuble au sol déplaçable, PC puissant, commandes de mouvement, outils de base + impression 3D).
- ADR 0003 verified against the video transcript; wall-mounted option ruled out as is. Study, safety and legal pages updated.
- ADR 0003 recoupé avec la transcription de la vidéo ; option murale écartée telle quelle. Étude, sécurité et juridique mis à jour.
- Anti-tip plate: driven by a hidden lever instead of a cable and pulley; cabinet width 760 → 778 mm (double sides).
- Plaque anti-basculement : entraînée par un levier caché au lieu d'un câble et d'une poulie ; largeur du meuble 760 → 778 mm (flancs doubles).
