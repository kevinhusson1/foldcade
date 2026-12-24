# Wooden prototype, full size / Prototype en bois, échelle 1

Licence: CERN-OHL-P-2.0 (model / modèle) · MIT (code). Attribution: FoldCade contributors.
Guide: [EN](../../../docs/wood-prototype.en.md) · [FR](../../../docs/wood-prototype.fr.md).

| File / Fichier | EN | FR |
|---|---|---|
| `proto_model.py` | Every board (outline, holes, position) and the motion, in real mm | Toutes les planches (contour, perçages, position) et le mouvement, en mm réels |
| `cables.py` | Path of the cables: channel, hollow hub, side; shape at every flip angle; about 10 s | Trajet des câbles : canal, moyeu creux, côté ; forme à chaque angle ; environ 10 s |
| `nesting.py` | Cut list and sheet layout | Liste de débit et plan de coupe |
| `plans.py` | Dimensioned drawings (SVG) | Plans cotés (SVG) |
| `check.py` | Paths, stops, locks, cables, what shows from ten viewpoints, forces, stability, sheets; about 1 min | Trajectoires, butées, verrous, câbles, ce qui se voit depuis dix points de vue, efforts, stabilité, débit ; environ 1 min |
| `build.py` | Exports; the PDF needs Edge, the 3MF needs Bambu Studio | Exports ; le PDF demande Edge, le 3MF Bambu Studio |
| `foldcade-wood-prototype.step` | Assembly export | Export de l'assemblage |

```
pip install -r ../scale-model-1-5/requirements.txt
python cables.py                # only if the cable route changes / seulement si le trajet des câbles change
python check.py
python build.py                 # everything / tout
python build.py viewer plans report
```

`build.py` targets / cibles : `viewer`, `plans`, `prints`, `step`, `report`. Run `check.py`
before `report`: the 3D view shows its results. / Lancez `check.py` avant `report` : la vue 3D
affiche ses résultats.
