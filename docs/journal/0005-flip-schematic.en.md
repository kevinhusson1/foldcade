# 0005 — Forward flip: kinematic schematic

| | |
|---|---|
| **Date** | 2026-11-24 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Done (schematic to validate) |

## Goal
After the feedback on concept C1, validate with a **2D schematic**, before any new 3D, a
full arcade cabinet that stows inside a cabinet by flipping, like the reference
Kickstarter project.

## Owner's feedback and decisions

| ID | Decision | Reason |
|---|---|---|
| D14 | Concept C1 (rising head) is set aside. | The arcade look is lost while playing. |
| D15 | Full arcade that flips into the cabinet, like the Kickstarter, with a **forward flip around a central axis**. | Cabinet against a wall: nothing may go behind. |
| D16 | Control panel almost like the Kickstarter (built into the module), but on **self-locking rails** so it slides out like a drawer. | Enlarge the play area. |
| D17 | Study **locking the high position**: the cabinet must not flip during a game. | Safety. |
| D18 | **Validate the concept with schematics** before making a new 3D model. | Decide fast and cheaply. |

## What was done
- Three mechanism families shown in side view (flip, tilt and drop, four-bar); the owner
  chose the forward flip: **concept C2**.
- Parametric 2D [kinematic schematic](../schematic.md) (iteration 0005): sequence E0 to
  E4, positions every 30°, paths, swept circle, centre of gravity, 15 parameters and 17
  checks recomputed live.
- Renders of the states in `docs/viewer/iter-0005/renders/`.
- Quick patent search: no published application found for the Kickstarter project. The
  press describes a balanced aluminium pivot frame.

## Starting geometry

| Quantity | Value |
|---|---|
| Axis | 905 mm, at mid inner depth |
| Module plate | 45 mm below the axis in arcade mode; becomes the cabinet top once flipped |
| Closed cabinet | 950 × 500 mm (height × depth) |
| Arcade open | 1,717 mm |
| Control panel | 950 mm, 300 mm deep, 200 mm travel |
| Screen | 27", centre at 1,376 mm, tilted 12° |
| Estimated masses | module 36 kg, cabinet 32 kg, total 68 kg |

![Flipping (E2)](../viewer/iter-0005/renders/e2-retournement.png)

## Findings
1. **The axis must sit below the plate.** With the axis flush with the top, the module
   (about 800 mm) does not fit upside down in a cabinet under 1,100 mm while keeping the
   panel below 1,000 mm and the screen above 1,350 mm. With the plate 45 mm below the
   axis, the module fits, with 33 mm of floor clearance.
2. **Low cabinet floor**: 60 mm, which calls for low casters (about 40 mm).
3. **Nothing goes behind**: 8 mm margin at the back during the move, the cabinet stays
   against the wall. 567 mm must be free in front, doors open.
4. **The module is unstable upright.** Its centre of gravity is about 50 mm behind the
   axis: 81 N (8 kg) on the edge of the pulled-out panel is enough to flip it forward.
   Locking the high position is mandatory.
5. **Load on the front lock**: about 1,400 N with 750 N on the edge of the panel pulled
   out by 200 mm (203 mm lever arm). Loads must go through rated locks, never through
   the axis alone.
6. **Stops and locks sit in the swept area** in side view: a fixed stop under the plate
   blocks the end of the flip. They must retract, or sit between the module's side and
   the cabinet's side, on lugs that do not pass in front of them again.
7. **Cabinet tipping**: without a stabiliser, 750 N at the edge tips the cabinet (factor
   0.95); with a foot pulled out by 150 mm, 9.7.
8. **Operating force**: 125 N at the marquee without balancing; at least 20% balancing
   keeps it under 100 N (FP2.6).
9. **Cables**: screen, panel and PC travel inside the module; only the mains cable goes
   through the axis (FP2.10).
10. **PC**: the bay behind the panel is 127 × 303 mm in section. A 13–15 L compact PC
    (160 × 260 mm in section) only fits if the panel is at most 265 mm deep; otherwise,
    a mini PC.
11. **Gaze to the screen**: -4° for the 5th percentile woman, -24° for the 95th percentile man.

## Options to lock the high position
Automatic spring latches on each side, a lock driven by pulling out the panel, indexing
at the axis, a visible indicator: details on the
[kinematic schematic](../schematic.md#locking-the-high-position) page. At least two
independent locks are needed in arcade mode (FP2.8). The panel rails will be lock-in and
lock-out slides, with an indexing plunger to remove play.

## Patent
Flipping around an axis stays close to the Kickstarter project's "pivot frame", whose
patent is announced as pending. The direction differs (in the photos, the module goes
backwards), but a prior-art and claims search is needed before publishing plans (FC6.3).
Studying a mechanism is not infringing it.

## Decisions
- C2 is the concept being validated. C1 stays viewable (iteration 0004); it is set aside
  because it loses the arcade look while playing.
- To carry into specification v0.2 once the schematic is validated: panel in the module
  (FP3), PC size (FC4.1), lock load (FP2.8), room in front of the cabinet.

## Files produced or changed
- `docs/viewer/iter-0005/index.html`, `docs/viewer/iter-0005/renders/*.png` (new).
- `docs/schematic.fr.md`, `docs/schematic.en.md` (new).
- `docs/journal/index.*`, `docs/study-hybrid-concept.*`, `docs/model.*`, `docs/index.*`, `mkdocs.yml`, `CHANGELOG.md`.

## Open questions
- Axis below the plate, 950 mm cabinet and 1,717 mm arcade: to validate.
- 15 L compact PC (panel at most 265 mm deep) or mini PC?
- Floor stabiliser: coupled to the panel or independent?
- Balancing: gas struts or torsion springs at the axis?
- Which combination of locks for the high position?

## Next step
1:10 cardboard model of the profiles (paper print, split pins at the axis) to handle
the flip; then choose the locking, and only then the LOD0 3D model of concept C2.
