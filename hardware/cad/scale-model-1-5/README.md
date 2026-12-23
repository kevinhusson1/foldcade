# Scale model 1:5 / Maquette au 1:5

Licence: CERN-OHL-P-2.0 (model / modèle) · MIT (code). Attribution: FoldCade contributors.

| File / Fichier | EN | FR |
|---|---|---|
| `params.json` | Dimension table: `concept` (real mm, same as sketch C of viewer 0012) and `model` (printed mm: walls, fits) | Table de cotes : `concept` (mm réels, comme le croquis C de la vue 0012) et `model` (mm imprimés : parois, jeux) |
| `foldcade_model.py` | The 58 parts and the motion laws | Les 58 pièces et les lois de mouvement |
| `meshes.py` | Meshes (cached) and kinematics shared by the scripts | Maillages (en cache) et cinématique communs aux scripts |
| `check.py` | 26 checks, about 30 s; exits with an error if one fails | 26 vérifications, environ 30 s ; sort en erreur si l'une échoue |
| `build.py`, `bambu.py` | Exports; the 3MF needs Bambu Studio installed | Exports ; le 3MF demande Bambu Studio installé |
| `renders.py` | Stills and GIFs of the docs, from the 3D views: `renders.py 0013` or `0010` (Edge or Chrome) | Images et GIF de la documentation, tirés des vues 3D : `renders.py 0013` ou `0010` (Edge ou Chrome) |

```
pip install -r requirements.txt
python check.py
python build.py                 # everything / tout
python build.py stl 3mf report  # after a fit change / après un réglage de jeu
```

`build.py` targets / cibles : `stl`, `step`, `viewer`, `glb`, `3mf`, `report`. Run `check.py`
before `report`: the 3D view shows its results. / Lancez `check.py` avant `report` : la vue 3D
affiche ses résultats.

**Fits / Jeux** — `fit`: tight, per side / serré, par côté · `slide`: sliding, per side /
glissant, par côté.
