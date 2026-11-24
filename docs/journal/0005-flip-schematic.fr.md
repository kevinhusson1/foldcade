# 0005 — Retournement par l'avant : schéma cinématique

| | |
|---|---|
| **Date** | 2026-11-24 |
| **Jalon** | v0.0 Étude de conception |
| **Auteurs** | Porteur du projet · assistant IA (Claude) |
| **Statut** | Terminé (schéma à valider) |

## Objectif
Après le retour sur le concept C1, valider par un **schéma 2D**, avant toute nouvelle 3D,
une borne complète qui se range dans un meuble en basculant, comme le projet Kickstarter
de référence.

## Retour et décisions du porteur

| ID | Décision | Raison |
|---|---|---|
| D14 | Le concept C1 (tête qui monte) est écarté. | On perd l'aspect borne d'arcade visible au moment de jouer. |
| D15 | Borne complète qui bascule dans le meuble, comme le Kickstarter, avec un **retournement par l'avant autour d'un axe central**. | Meuble posé contre un mur : rien ne doit passer derrière. |
| D16 | Pupitre quasi comme le Kickstarter (intégré au module), mais monté sur **rails avec blocage automatique** pour sortir comme un tiroir. | Agrandir la zone de jeu. |
| D17 | Étudier le **blocage de la position haute** : le meuble ne doit pas pouvoir basculer en cours de partie. | Sécurité. |
| D18 | **Valider le concept par schémas** avant de refaire un modèle 3D. | Trancher vite et à moindre coût. |

## Ce qui a été fait
- Trois familles de mécanismes présentées en vue de côté (retournement, bascule et
  descente, quadrilatère) ; le porteur a retenu le retournement par l'avant : **concept C2**.
- [Schéma cinématique](../schematic.md) 2D paramétré (itération 0005) : séquence E0 à E4,
  positions tous les 30°, trajectoires, cercle balayé, centre de gravité, 15 paramètres et
  17 vérifications recalculées en direct.
- Rendus des états dans `docs/viewer/iter-0005/renders/`.
- Recherche rapide de brevet : aucune demande publiée trouvée pour le projet Kickstarter.
  La presse décrit un cadre pivotant en aluminium, équilibré.

## Géométrie de départ

| Grandeur | Valeur |
|---|---|
| Axe | 905 mm, au milieu de la profondeur intérieure |
| Plateau du module | 45 mm sous l'axe en mode borne ; devient le dessus du meuble une fois retourné |
| Meuble fermé | 950 × 500 mm (hauteur × profondeur) |
| Borne ouverte | 1 717 mm |
| Pupitre | 950 mm, 300 mm de profondeur, sortie 200 mm |
| Écran | 27", centre à 1 376 mm, incliné de 12° |
| Masses estimées | module 36 kg, meuble 32 kg, total 68 kg |

![Retournement (E2)](../viewer/iter-0005/renders/e2-retournement.png)

## Constats
1. **L'axe doit être sous le plateau.** Avec l'axe au ras du dessus, le module (environ
   800 mm) ne tient pas tête en bas dans un meuble de moins de 1 100 mm tout en gardant le
   pupitre sous 1 000 mm et l'écran au-dessus de 1 350 mm. Avec le plateau 45 mm sous
   l'axe, le module passe, avec 33 mm de garde au fond.
2. **Fond du meuble bas** : 60 mm, ce qui impose des roulettes basses (environ 40 mm).
3. **Rien ne passe derrière** : 8 mm de marge au dos pendant la manœuvre, le meuble reste
   contre le mur. Il faut 567 mm libres devant, portes ouvertes.
4. **Le module est instable debout.** Son centre de gravité est environ 50 mm derrière
   l'axe : 81 N (8 kg) au bord du pupitre sorti suffisent à le faire basculer vers
   l'avant. Le verrouillage de la position haute est obligatoire.
5. **Effort sur le verrou avant** : environ 1 400 N avec 750 N au bord du pupitre sorti de
   200 mm (bras de levier 203 mm). Les efforts doivent passer dans des verrous
   dimensionnés, jamais dans l'axe seul.
6. **Butées et verrous sont dans la zone balayée** vue de côté : une butée fixe sous le
   plateau gêne la fin du retournement. Ils doivent être escamotables, ou placés entre le
   flanc du module et le flanc du meuble, sur des ergots qui ne repassent pas devant.
7. **Basculement du meuble** : sans stabilisateur, 750 N au bord le font basculer
   (coefficient 0,95) ; avec un pied sorti de 150 mm, 9,7.
8. **Effort de manœuvre** : 125 N au fronton sans compensation ; il faut au moins 20 %
   de compensation pour rester sous 100 N (FP2.6).
9. **Câbles** : écran, pupitre et PC voyagent dans le module ; seul le câble secteur
   passe par l'axe (FP2.10).
10. **PC** : le logement derrière le pupitre fait 127 × 303 mm en coupe. Un PC compact de
    13–15 L (160 × 260 mm en coupe) ne tient que si le pupitre fait au plus 265 mm de
    profondeur ; sinon, un mini-PC.
11. **Regard vers l'écran** : -4° pour le 5e centile femme, -24° pour le 95e centile homme.

## Pistes de blocage de la position haute
Verrous automatiques à pêne de chaque côté, verrou actionné par la sortie du pupitre,
indexage à l'axe, témoin visible : détail dans la page
[schéma cinématique](../schematic.md#bloquer-la-position-haute). Il faudra au moins deux
blocages indépendants en mode borne (FP2.8). Les rails du pupitre seront des glissières à
verrouillage ouvert et fermé, avec un doigt d'indexage pour supprimer le jeu.

## Brevet
Le retournement autour d'un axe reste proche du « cadre pivotant » du projet Kickstarter,
dont le brevet est annoncé en attente. Le sens diffère (sur les photos, le module part
vers l'arrière), mais une recherche d'antériorité et de revendications est nécessaire
avant de publier des plans (FC6.3). Étudier un mécanisme n'est pas le contrefaire.

## Décisions
- C2 est le concept en cours de validation. C1 reste consultable (itération 0004) ; il est
  écarté parce qu'il perd l'aspect borne en jeu.
- À reporter dans le cahier des charges v0.2 une fois le schéma validé : pupitre dans le
  module (FP3), taille du PC (FC4.1), effort de verrouillage (FP2.8), place devant le meuble.

## Fichiers produits ou modifiés
- `docs/viewer/iter-0005/index.html`, `docs/viewer/iter-0005/renders/*.png` (nouveaux).
- `docs/schematic.fr.md`, `docs/schematic.en.md` (nouveaux).
- `docs/journal/index.*`, `docs/study-hybrid-concept.*`, `docs/model.*`, `docs/index.*`, `mkdocs.yml`, `CHANGELOG.md`.

## Questions ouvertes
- Axe sous le plateau, meuble de 950 mm et borne de 1 717 mm : à valider.
- PC compact de 15 L (pupitre de 265 mm au plus) ou mini-PC ?
- Stabilisateur au pied : couplé au pupitre ou indépendant ?
- Compensation : vérins à gaz ou ressorts de torsion à l'axe ?
- Quelle combinaison de verrous pour la position haute ?

## Étape suivante
Maquette en carton au 1:10 des profils (impression papier, attaches parisiennes à l'axe)
pour manipuler le retournement ; puis choix du verrouillage, et seulement ensuite la 3D
LOD0 du concept C2.
