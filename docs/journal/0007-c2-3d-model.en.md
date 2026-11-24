# 0007 — 3D model of concept C2 and anti-tip plate

| | |
|---|---|
| **Date** | 2026-11-24 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Done (concept to review) |

## Goal
Go back to 3D to see the result of concept C2 validated as a schematic (iteration 0006),
and find how to fit the anti-tip foot without getting in the players' way.

## Owner's requests

| ID | Request | Reason |
|---|---|---|
| D20 | Remake the animated 3D model from the validated schematic. | See what the result looks like. |
| D21 | The anti-tip foot must not get in the way during a game. | Player comfort and safety. |

## What was done
- 3D [digital model](../model.md), iteration 0007: cabinet, module flipping forward,
  full-depth drawer panel, doors, locks, floor plate, 5th–95th percentile players, section,
  see-through, EN/FR.
- The side geometry is exactly that of schematic 0006 (same calculation function); 21
  checks are recomputed live, including three new ones: module-to-sides gap, plate behind
  the panel edge, door passage.
- Renders of states E0 to E4, a side view with players and a section in
  `docs/viewer/iter-0007/renders/`.
- The published model was updated at the same link as the first one (iteration 0004).

![Panel out (E4)](../viewer/iter-0007/renders/e4-pupitre-sorti.png)

## The anti-tip plate
- **Where**: a 10 mm thick, 560 mm wide metal plate at floor level. In furniture mode it
  is hidden 58 mm back under the cabinet.
- **How far**: it slides out 200 mm and stops **8 mm behind the panel's edge**. It stays
  under the panel; the players' toes are about 5 cm further out.
- **How**: it slides out **by itself in the last 60 degrees of the flip**, pulled by a
  cable wound on a pulley on the axis, and a spring brings it back when stowing. So it
  cannot be forgotten. Variant to study: a foot pedal and a lock that prevents pulling the
  panel out while the plate is in.
- **Effect**: with 750 N on the panel's edge, the tipping margin goes from 0.82 (the
  arcade tips) to 14.6.

![Side view: players at the panel, plate under the panel](../viewer/iter-0007/renders/profil-joueurs.png)

## Findings
1. **The arcade look is back while playing**: a full 1,717 mm module, marquee, screen,
   panel at 950 mm, on a wooden cabinet.
2. **In furniture mode**, the top is the flipped module's plate (wood); above the doors,
   the front band is the module's back, like a drawer front. The module's (dark) sides
   remain visible in both corners of that band: to handle in the finish.
3. **Doors**: they open to 100° during the flip and form two wings in front of the
   cabinet; they are closed in arcade mode.
4. **5 mm gap** between the module's sides and the cabinet's sides: under the 8 mm
   pinching threshold. The locks also sit there, which is very tight: to revisit at LOD1
   (notches or lugs).
5. **Values unchanged from schematic 0006**: front lock 1,550 N, 4 kg on the edge is
   enough to flip the module without a lock, 143 N at the marquee without balancing, 70 kg.
6. **Gaze**: -5° for the 5th percentile woman, -31° for the 95th percentile man: the
   screen is low for tall users. To balance with seated play (FP1.14).

## Files produced or changed
- `docs/viewer/iter-0007/index.html`, `docs/viewer/iter-0007/renders/*.png` (new).
- `docs/model.*` (rewritten for C2), `docs/schematic.*`, `docs/safety.*`, `docs/index.*`, `docs/journal/index.*`, `mkdocs.yml`, `CHANGELOG.md`.

## Open questions
- Plate: driven by the axis (cable and pulley) or a pedal with a lock?
- Screen height for tall users: raise the screen (axis or marquee) or tilt it more?
- Finish of the module sides visible in furniture mode.
- Still open: locks, balancing, 15 L PC.

## Next step
1:10 cardboard model of the profiles to handle the flip, then choose the locks and the
balancing, before ADR 0004.
