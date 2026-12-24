# Hardware / Matériel

Licence: **CERN-OHL-P-2.0** — attribution required, see [../ATTRIBUTION.md](../ATTRIBUTION.md).

| Folder / Dossier | EN | FR |
|---|---|---|
| `cad/` | Sources (FreeCAD preferred) + STEP exports | Sources (FreeCAD de préférence) + exports STEP |
| `cutting-plans/` | DXF/SVG/PDF panel layouts | Plans de découpe DXF/SVG/PDF |
| `3d-prints/` | STL + sources | STL + sources |
| `electronics/` | Wiring diagrams, KiCad if needed | Schémas de câblage, KiCad si besoin |
| `bom/` | Bill of materials (CSV) | Nomenclature (CSV) |

Available / Disponible: `cad/scale-model-1-5/` + `3d-prints/scale-model-1-5/`, printable 1:5 working model of the 32-inch arcade /
maquette fonctionnelle imprimable au 1:5 de la borne 32 pouces ([EN](../docs/scale-model.en.md) · [FR](../docs/scale-model.fr.md)).

`cad/wood-prototype/` + `cutting-plans/wood-prototype/` + `3d-prints/wood-prototype/`, simplified full-size wooden
prototype; current files are the 32-inch version set aside at step 0014, do not build / prototype simplifié en bois, échelle 1 ; fichiers actuels : version 32 pouces écartée à l'étape 0014, ne pas construire ([EN](../docs/wood-prototype.en.md) · [FR](../docs/wood-prototype.fr.md)).

Earlier versions / Versions précédentes: these folders hold the current files; pick a tag `iter-NNNN` to get the files of
an earlier step / ces dossiers contiennent les fichiers à jour ; choisissez une étiquette `iter-NNNN` pour ceux d'une
étape passée ([EN](../docs/evolution.en.md) · [FR](../docs/evolution.fr.md)).

Rules / Règles: always export open formats (STEP, DXF, SVG, PDF, STL) next to
native files; units in millimetres; add the title block with the attribution line.
Large binaries use Git LFS (see `.gitattributes`).
