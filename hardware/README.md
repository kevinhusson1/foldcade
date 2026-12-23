# Hardware / Matériel

Licence: **CERN-OHL-P-2.0** — attribution required, see [../ATTRIBUTION.md](../ATTRIBUTION.md).

| Folder / Dossier | EN | FR |
|---|---|---|
| `cad/` | Sources (FreeCAD preferred) + STEP exports | Sources (FreeCAD de préférence) + exports STEP |
| `cutting-plans/` | DXF/SVG/PDF panel layouts | Plans de découpe DXF/SVG/PDF |
| `3d-prints/` | STL + sources | STL + sources |
| `electronics/` | Wiring diagrams, KiCad if needed | Schémas de câblage, KiCad si besoin |
| `bom/` | Bill of materials (CSV) | Nomenclature (CSV) |

Available / Disponible: `cad/scale-model-1-5/` + `3d-prints/scale-model-1-5/`, printable 1:5 working model /
maquette fonctionnelle imprimable au 1:5 ([EN](../docs/scale-model.en.md) · [FR](../docs/scale-model.fr.md)).

`cad/wood-prototype/` + `cutting-plans/wood-prototype/` + `3d-prints/wood-prototype/`, simplified full-size wooden
prototype / prototype simplifié en bois, échelle 1 ([EN](../docs/wood-prototype.en.md) · [FR](../docs/wood-prototype.fr.md)).

Rules / Règles: always export open formats (STEP, DXF, SVG, PDF, STL) next to
native files; units in millimetres; add the title block with the attribution line.
Large binaries use Git LFS (see `.gitattributes`).
