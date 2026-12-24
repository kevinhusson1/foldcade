# Digital model

!!! warning "Concept being validated, not a plan"
    This model animates concept **C2**, validated as a [kinematic schematic](schematic.md):
    a full arcade cabinet that flips forward into a cabinet. Simplified volumes (LOD0),
    estimated masses, locks and plate cable only shown schematically. The mechanism will be
    settled in ADR 0004. Do not build from this model.

<iframe src="../viewer/iter-0007/index.html?lang=en" title="FoldCade 3D model, iteration 0007" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Open the model full screen](viewer/iter-0007/index.html){ target="_blank" } ·
iteration 0007 · [logbook entry](journal/0007-c2-3d-model.md)

## How to use it

- **Open**, **Stow** and **Loop** play the sequence; the slider stops anywhere. Chips
  **E0 to E4** are the states: closed cabinet, doors open, flipping, arcade, panel out.
- Drag to orbit, wheel or pinch to zoom, right-click to pan. The **3/4**, **Front**,
  **Side** and **Top** buttons reset the camera.
- **Mid section** shows the inside profile, **See-through** the mechanisms, **Players**
  puts a 5th percentile woman and a 95th percentile man at the pulled-out panel.
- **Parameters**: 12 settings; the model rebuilds and the 21 checks follow. The side
  geometry is the same as in schematic 0006.

## Concept C2 in 3D

| Element | Principle |
|---|---|
| Cabinet | 950 × 760 × 500 mm, two doors, low casters hidden by the sides. No top: the flipped module's plate forms it. |
| Module | 27" screen and marquee on the rear half, control panel on the front half. It rotates 180° around an axis carried by stub axles in the sides, at 905 mm. |
| Drawer panel | Over the full depth of the module; it slides out 220 mm, its solid-wood part comes out from under the screen. |
| Locks | High-position locks at the front, rear stops, between the module's side and the cabinet's side (5 mm gap each side). |
| Anti-tip plate | 10 mm metal plate at floor level, 560 mm wide, hidden under the cabinet in furniture mode. It **slides out by itself in the last 60 degrees of the flip**, pulled by a cable wound on the axis, and retracts when stowing. It stops **8 mm behind the panel's edge**: it stays in the space under the panel, where feet do not go. |

In arcade mode: 1,717 mm tall, panel at 950 mm, screen centre at 1,376 mm.

## Why the plate does not get in the way

A standing player places their toes about 5 cm in front of the panel's edge. The plate
stops just before that edge: it is under the panel, never under the feet, and nobody walks
there to get past. It is 10 mm thick, with a visible orange nose and rubber pads. It is
enough for stability: with 750 N on the panel's edge, the margin goes from 0.82 (the
arcade tips) to 14.6.

So it cannot be forgotten, the flip itself drives it: a pulley on the axis winds a cable
that pulls the plate out as the module comes upright; a spring brings it back when
stowing. A simpler variant to study: a foot pedal, with a lock that prevents pulling out
the panel while the plate is in.

## Renders of iteration 0007

| | |
|---|---|
| ![E0 closed cabinet](viewer/iter-0007/renders/e0-meuble-ferme.png) | ![E1 doors open](viewer/iter-0007/renders/e1-portes-ouvertes.png) |
| ![E2 flipping](viewer/iter-0007/renders/e2-retournement.png) | ![E3 arcade](viewer/iter-0007/renders/e3-borne.png) |
| ![E4 panel out](viewer/iter-0007/renders/e4-pupitre-sorti.png) | ![Side view, players at the panel and floor plate](viewer/iter-0007/renders/profil-joueurs.png) |

The renders carry the French captions of the model; switch it to EN for English.

## What the printable model changed (iteration 0008)

The [printable 1:5 scale model](scale-model.md) draws the actual parts of the mechanism. It
corrects three points of this page: a **lever** hidden in the side pushes the plate (the cable
would need a 458 mm pulley), the plate moves out during the whole flip, and the double sides
bring the width to **778 mm**. Details in [entry 0008](journal/0008-printed-scale-model.md).

Since iteration 0009 the doors cover the **full height** and open 270° against the sides; they
stay open during play. Details in [entry 0009](journal/0009-full-height-doors.md).

**The current arcade has changed**: 32-inch screen, marquee hood, shelves. See the
[printable model](scale-model.md), iteration 0019. This page keeps the original 27-inch concept.

## Iterations

Every iteration stays viewable; a new iteration creates a new `docs/viewer/iter-NNNN/`
folder and a logbook entry.

| Iteration | Date | Level | Content | Logbook |
|---|---|---|---|---|
| [0019](viewer/iter-0019/index.html) | 2026-12-24 | Parts, 1:5 | [Printable model](scale-model.md) up to date: hidden mechanism, same dimensions as prototype 0018 | [0019](journal/0019-scale-model-update.md) |
| [0018](viewer/iter-0018/index.html) | 2026-12-24 | Drawings, 1:1 | 32-inch [wooden prototype](wood-prototype.md): flap removed, strut on a disc | [0018](journal/0018-no-flap.md) |
| [0017](viewer/iter-0017/index.html) | 2026-12-24 | Drawings, 1:1 | 32-inch [wooden prototype](wood-prototype.md): locks, slides and latches hidden | [0017](journal/0017-hidden-lock.md) |
| [0016](viewer/iter-0016/index.html) | 2026-12-24 | Drawings, 1:1 | 32-inch [wooden prototype](wood-prototype.md), drawn around the Samsung S32FG506EU | [0016](journal/0016-samsung-monitor.md) |
| [0015](viewer/iter-0015/index.html) | 2026-12-24 | Drawings, 1:1 | 32-inch [wooden prototype](wood-prototype.md): cables and strut hidden inside the sides | [0015](journal/0015-hidden-mechanism.md) |
| [0014](viewer/iter-0014/index.html) | 2026-12-24 | Drawings, 1:1 | 32-inch wooden prototype, exposed struts and cables (set aside) | [0014](journal/0014-32-inch-wood-prototype.md) |
| [0013](viewer/iter-0013/index.html) | 2026-12-23 | LOD1, 1:5 | [Printable model](scale-model.md) of the 32-inch arcade: deep marquee, shelves | [0013](journal/0013-32-inch-scale-model.md) |
| [0012](viewer/iter-0012/index.html) | 2026-12-23 | Sketches | Three outlines of the 32-inch arcade | [0012](journal/0012-32-inch-sketches.md) |
| [0010](viewer/iter-0010/index.html) | 2026-12-23 | Drawings, 1:1 | [Wooden prototype](wood-prototype.md): simplified mechanism, dimensioned drawings, step-by-step assembly | [0010](journal/0010-simple-wooden-prototype.md) |
| [0009](viewer/iter-0009/index.html) | 2026-12-23 | LOD1, 1:5 | Printable model: full-height doors, opening 270° | [0009](journal/0009-full-height-doors.md) |
| [0008](viewer/iter-0008/index.html) | 2026-12-23 | LOD1, 1:5 | Printable model: actual parts, complete mechanism, step-by-step assembly | [0008](journal/0008-printed-scale-model.md) |
| [0007](viewer/iter-0007/index.html) | 2026-11-24 | LOD0 | Concept C2: forward flip, module half screen half panel, anti-tip plate | [0007](journal/0007-c2-3d-model.md) |
| [0004](viewer/iter-0004/index.html) | 2026-11-24 | LOD0 | Concept C1, **set aside**: rising head (loses the arcade look while playing) | [0004](journal/0004-digital-model.md) |

The 2D schematics (iterations 0005 and 0006) are on the [kinematic schematic](schematic.md) page.

## Limits

- LOD0: simplified volumes, no hardware or wiring; the plate's pulley and cable are not drawn.
- Estimated masses; weight balancing assumed ideal.
- Collisions checked in side view (schematic); the width is handled by construction
  (module between the sides, 5 mm gap).
- Approximate players (average proportions), to check against ISO 7250 or DINED.
- Video (GIF) and glTF export required by FC8.5: produced for the [printable model](scale-model.md), not for this one.

The model is a single HTML file (three.js 0.160 loaded from jsDelivr). Model licence:
CERN-OHL-P-2.0; code: MIT.
