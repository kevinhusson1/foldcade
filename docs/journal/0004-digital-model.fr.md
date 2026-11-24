# 0004 — Maquette numérique animée (LOD0)

| | |
|---|---|
| **Date** | 2026-11-24 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Terminé (concept de travail à relire) |

## Objectif
Produire, à partir du [cahier des charges](../specification.md) v0.1, une modélisation 3D
qui anime l'ouverture et la fermeture de la borne (FC8.4), pupitre-tiroir compris (FP3).

## Demande du porteur

| ID | Demande | Raison |
|---|---|---|
| D12 | Générer une modélisation 3D permettant l'animation de l'ouverture et de la fermeture de la borne, à partir du cahier des charges. | Voir la transformation avant de choisir et de construire. |

## Ce qui a été fait
- Le cahier des charges ne fixe pas le mécanisme. Pour pouvoir animer quelque chose,
  un **concept de travail C1** a été défini : la tête monte verticalement hors du buffet,
  le pupitre sort en tiroir, un stabilisateur sort au pied.
- **Visionneuse web paramétrique** ([maquette numérique](../model.md)), un seul fichier
  HTML avec three.js : table de paramètres unique (FC8.2), états E0 à E5 (FC8.3),
  animation complète fermé ↔ ouvert ↔ pupitre sorti ↔ maintenance (FC8.4), vues,
  coupe médiane, transparence, mannequins 5e–95e centile (FC8.7), étiquettes, FR/EN.
- **Vérifications en direct** de 20 critères du cahier des charges : enveloppe,
  hauteurs, écran, pupitre, jeux, anti-pincement, collisions sur 251 positions de la
  séquence (FC8.6), basculement sous 750 N (FP3.7), masse, passage de porte, angle de regard.
- **Rendus** des états E0, E2, E3, E4, E5, de la coupe et de l'ergonomie, rangés avec
  la maquette dans `docs/viewer/iter-0004/renders/`.
- Contrôle de la détection de collision sur un cas volontairement faux (pupitre à
  1 000 mm) : les joysticks entrent dans le plateau, la vérification passe au rouge.

## Le concept de travail C1

| Sous-ensemble | Principe |
|---|---|
| Tête | Écran 27", haut-parleurs, barre IR, fronton ; rangée debout derrière le tiroir ; monte de 718 mm ; son toit est l'arrière du plateau du buffet |
| Guidage | Rails fixes cachés dans le meuble, galets sur la jupe de la tête, 160 mm d'engagement en mode borne |
| Compensation | Ressorts à force constante, contrepoids ou vérin électrique : à choisir |
| Verrous | Deux pênes latéraux, positions basse et haute |
| Pupitre-tiroir | Dessus à 930 mm, 720 × 300 mm utiles, course 250 mm, abattant de 99 mm qui se rabat devant la façade |
| Stabilisateur | Plinthe avant montée sur deux bras acier, sort de 200 mm au sol avant le tiroir |
| Rangement | Portes basses : PC ≤ 15 L sur plateau coulissant, étagère manettes et recharge |
| Maintenance | Dessus du pupitre relevable à 55°, portes ouvertes, plateau PC sorti |

Valeurs par défaut : fermé 1 050 × 760 × 500 mm ; ouvert 1 768 mm ; centre de l'écran
1 417 mm ; inclinaison 10° ; masse estimée 97,7 kg.

![Pupitre sorti (E4)](../viewer/iter-0004/renders/e4-pupitre-sorti.png)

![Coupe médiane, pupitre sorti, mannequin 5e centile](../viewer/iter-0004/renders/coupe-e4.png)

## Constats
1. **Pourquoi une tête qui monte plutôt qu'une tête qui se rabat.** Avec un pupitre-tiroir
   à 900–1 000 mm dans un buffet de 1 100 mm au plus, il reste moins de 200 mm au-dessus
   du pupitre : la tête ne peut se ranger que debout, derrière le tiroir. Une tête
   pivotante demanderait un buffet plus haut, de la place derrière le meuble ou un
   pupitre qui ne soit pas un tiroir. La montée verticale reprend le principe ancien
   des meubles TV à écran escamotable, ce qui l'éloigne de la cinématique pivotante
   brevetée de Swap Arcade (FC6.3, à vérifier). C'est un constat de travail, pas une décision.
2. **Le stabilisateur est indispensable.** Sans lui, 750 N au bord avant font basculer
   la borne (coefficient 0,67). Avec 200 mm de sortie, le coefficient monte à 4,5.
3. **La masse est à la limite.** 97,7 kg estimés pour 100 kg admis (FP6.4) : un
   contrepoids pour la tête (environ 18 kg de plus) est donc peu probable ; ressorts ou
   vérin sont à privilégier.
4. **Pincement au joystick.** Avec le pupitre à 940 mm, l'écart joystick ↔ plateau
   tombait à 20 mm, dans la zone à risque 8–25 mm (FC1.1). À 930 mm il passe à 30 mm.
5. **Course du tiroir.** À 250 mm, toutes les commandes sont devant le plateau fixe
   (15 mm de marge). En dessous de 235 mm, les boutons start et crédit passent sous le plateau.
6. **Regard vers l'écran.** 5e centile femme : -1° à 0,75 m. 95e centile homme : -24°
   à 0,84 m. La hauteur d'écran favorise les petits gabarits ; à arbitrer avec le jeu assis.
7. **Guidage.** Des glissières télescopiques sur la tête laisseraient environ 340 mm de
   métal visible en mode borne : d'où des rails cachés dans le meuble et des galets sur
   la jupe de la tête.
8. **Aucune collision** sur toute la séquence, jeu mini 3 mm (tête ↔ plateau fixe,
   abattant ↔ plateau).
9. **Limites** : LOD0, masses estimées, mannequins approximatifs (proportions moyennes,
   à vérifier ISO 7250 / DINED), stabilité statique dans le plan de côté, aucun calcul
   de résistance. La vidéo et l'export glTF demandés par FC8.5 ne sont pas encore produits.

## Décisions
- **Proposition D13** : maquettes LOD0 en visionneuse web paramétrique (three.js, table
  de paramètres dans le fichier), une itération par dossier `docs/viewer/iter-NNNN/` ;
  FreeCAD reste la cible pour LOD1 (panneaux, plans). Répond en partie à Q4 et Q5 du
  cahier des charges. **À valider par le porteur.**
- C1 est un concept de travail. Le choix du mécanisme reste à l'étude et à l'ADR 0004.

## Fichiers produits ou modifiés
- `docs/viewer/iter-0004/index.html` (modèle et visionneuse), `docs/viewer/iter-0004/renders/*.png` (nouveaux).
- `docs/model.fr.md`, `docs/model.en.md` (nouveaux).
- `docs/journal/index.*`, `docs/index.*`, `docs/study-hybrid-concept.*`, `docs/safety.*`, `mkdocs.yml`, `CHANGELOG.md`.

## Questions ouvertes
- Le principe « tête qui monte » convient-il, ou faut-il animer d'autres concepts
  (tête qui se rabat, par exemple) pour comparer ?
- Compensation de la tête : ressorts à force constante, contrepoids ou vérin électrique ?
- Stabilisateur : couplage mécanique avec le tiroir ou verrou ? Risque de trébuchement au sol.
- Hauteur d'écran pour un usage mixte debout et assis.
- Vidéo MP4/GIF et export glTF (FC8.5).

## Étape suivante
Faire relire C1 par le porteur, puis ajouter à la même visionneuse deux ou trois concepts
alternatifs pour le tableau morphologique de l'étude, et préparer la maquette imprimée
1:10 du ou des finalistes.
