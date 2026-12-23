# 0010 — Wooden prototype with a simplified mechanism

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Drawings done; construction to do |

## Goal
Check the motion for real, at full size, with woodworking the owner can do.

## Requests from the owner

| ID | Request | Reason |
|---|---|---|
| D26 | A prototype with a simpler mechanism, even without lift assist or automatic plate. | The mechanism hidden between two boards is too complex to make in a home workshop. |
| D27 | Keep the current version for the final build. | It remains the target. |

## What was done
- **[Prototype guide](../wood-prototype.md)**: shopping, cutting, assembly, tests, limits.
- **Full-size model** of 53 wooden parts: `hardware/cad/wood-prototype/`. The drawings, cut
  list, 3D view and checks all come from it.
- **Dimensioned drawings** in PDF, 10 pages, FR and EN:
  `hardware/cutting-plans/wood-prototype/`.
- **Three small printed parts**: axle bushing, pin handle, drilling jig.
- **[3D view](../viewer/iter-0010/index.html)**: how it works, and assembly in 11 steps.

![The prototype flips, then slides its panel out](../viewer/iter-0010/renders/sequence.gif)

## What is simplified

| Function | Final version | Prototype |
|---|---|---|
| Cabinet sides | Hollow double skin | One 18 mm board |
| Axle | Crank journals | Two M12 screws in a printed bushing |
| Stops | Pins in a half-circle groove | Six blocks cut from offcuts |
| Locking | Automatic latch and detents | Two pins pushed in by hand |
| Floor plate | Pushed by a lever | Pulled out by foot |
| Lift assist | Balancing | None |
| Panel | Lock tied to the arcade position | Off-the-shelf slides and a barrel bolt |

Height, depth, axle position and motion are those of the final version: what the prototype
teaches will carry over directly. With single-board sides, the width goes back to 764 mm
instead of 778.

## Findings
1. **A single marking line.** Axle, pins and blocks are measured on one line 45 mm from the
   edge, on the side as on the flank. The same printed jig serves both.
2. **A single width.** Every cross panel of the module is 664 mm wide: one saw setting.
3. **Three sheets** of 2500 × 1220 at most: two of 18 mm, the second barely used, and one of
   10 mm.
4. **Lift assist is not essential for the test.** In poplar, the module weighs about 15 kg
   empty and 25 kg fitted out. At the marquee, the peak force is about 42 N (4 kgf) empty and
   78 N (8 kgf) fitted out, below the 100 N limit (FP2.6).
5. **No collision** over 87 positions, and at least 6.9 mm of clearance during the flip: enough
   to absorb a few millimetres of cutting error.
6. **The plate is still useful.** Without it, about 49 kg leaning on the edge of the open panel
   tips the cabinet. With the plate out, the load falls inside the base.
7. **Upside-down assembly.** Standing upside down on 33 mm shims, the module is at the right
   height by itself: both sides simply slide onto the axle screws.

## What the prototype does not do
- It does not hold the module if released on the way (FP2.7): operate it with two people.
- It does not lock by itself (FP2.8), nor prevent stowing with the panel out (FP2.9).
- The 12 mm gap between module and sides can pinch a finger (FC1.1).
- Off-the-shelf slides carry 35 to 45 kg per pair, less than the 750 N of FP3.6.

## Files produced or changed
- `hardware/cad/wood-prototype/`, `hardware/cutting-plans/wood-prototype/`,
  `hardware/3d-prints/wood-prototype/`, `docs/viewer/iter-0010/`, `docs/wood-prototype.*` (new).
- `docs/index.*`, `docs/model.*`, `docs/scale-model.*`, `docs/journal/index.*`, `mkdocs.yml`,
  `CHANGELOG.md`, `hardware/README.md`.

## Open questions
- Flat hinge opening to 270°: exact model to pick in the store.
- With such a light module, can the balancing of the final version be simpler?
- Does the final version keep the double skin, or borrow ideas from the prototype?

## Next step
Build the prototype empty, measure the force and duration of the flip, then decide on the final
mechanism (ADR 0004).
