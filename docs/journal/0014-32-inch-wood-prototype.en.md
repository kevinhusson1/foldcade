# 0014 — 32-inch wooden prototype, exposed mechanism (set aside)

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Drawings finished, **set aside by the owner**: do not build |

## Goal
Redo the wooden prototype for the 32-inch screen, with single-board sides and two struts (D42), and
solve how the cables run between the flipping part and the lower cabinet.

## Owner's requests

| ID | Request | Reason |
|---|---|---|
| D42 | Single-board sides and gas struts: approved. | Simpler to make. |
| D43 | Plan the cable passage, and how the cables behave during the rotation. | A constraint forgotten until now. |

## What was done
- **Full-size model** of 144 parts, 12 pages of drawings, lists, printed parts, 3D view.
- **Cables**: a slot in the left flank, 64 cm of free cable, a fixed clip on the side. Their shape is
  computed at every angle of the flip (`cables.py`).
- **26 checks out of 26**. Force at the marquee: 48 N (5 kgf) instead of 109 N (11 kgf).

![The cables during the flip, left side removed](../viewer/iter-0014/renders/cables.gif)

## Why this version is set aside
The owner found it ugly as soon as they saw it open: **the cables and the struts stay visible** in the
lower cabinet, and the rod sticks out 6 cm above the sides. They recalled their original idea:
running the cables through a tube.

![Arcade open: struts and cables exposed](../viewer/iter-0014/renders/borne.jpg)

## Decisions

| ID | Decision | Origin | Status |
|---|---|---|---|
| D44 | A cable loop in the 22 mm gap, behind a divider. | AI | Set aside |
| D45 | With the arcade open, no cable and no strut may show. | Owner | In force |

## Findings
1. **A mechanism can pass every calculation and still be wrong.** The AI checked collisions and forces,
   but did not look at what shows when the arcade is open.
2. **Without the divider, the cables were fragile**: 3 cm too long, and they jumped over the strut.
3. **The limit of single-board sides**: the strut and the cables live in a gap open to the inside.

## Files produced or changed
- `docs/viewer/iter-0014/` (new), `hardware/cad/wood-prototype/` including `cables.py`,
  `hardware/cutting-plans/wood-prototype/`, `hardware/3d-prints/wood-prototype/`.
- Everything stays available at tag `iter-0014`.

## Next step
Hide the cables and the strut inside the thickness of the sides, with a hollow axle.
