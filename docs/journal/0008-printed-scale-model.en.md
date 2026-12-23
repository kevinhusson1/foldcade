# 0008 — Printable 1:5 working scale model

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Done digitally; printing still to do |

## Goal
Go from concept C2 in simplified volumes to a model you can hold: parts printable on a Bambu
Lab A1 that reproduce the whole transformation (FC9).

## Owner's requests

| ID | Request | Reason |
|---|---|---|
| D22 | A 3D view and a model printable on a Bambu Lab A1. | Have a working scale model of the arcade cabinet. |
| D23 | Freely suggest improvements to the concept and the look. | Move the concept forward along with the model. |

## What was done
- **Parametric model** of 43 parts, in Python (build123d), from the same dimension table as
  model 0007: `hardware/cad/scale-model-1-5/`.
- **Print files**: a Bambu Studio project with 10 plates already sliced, STL, STEP and
  animated glTF, in `hardware/3d-prints/scale-model-1-5/`.
- **[3D view](../viewer/iter-0008/index.html)** showing the actual parts from the STL files:
  how it works, assembly in 12 steps, bare mechanism, parts list, plates and checks, EN/FR.
- **[Print and assembly guide](../scale-model.md)**.
- **21 automatic checks** on the printed meshes, including 99 positions of the sequence and
  the path each part takes to its place.

![Full sequence](../viewer/iter-0008/renders/sequence.gif)

## Improvements to the concept
1. **A lever instead of the cable.** The cable of iteration 0007 does not work: sliding
   240 mm out over 60° would take a pulley 458 mm in diameter. A crank on the journal drives a
   lever hidden in the side, whose lower end pushes the plate. It also brings it back, with no
   spring.
2. **Stops inside a groove.** One pin per side runs in a half-circle groove cut in the cabinet
   side. Its two ends stop the module at 0° and 180°, with nothing sticking out into the swept
   area.
3. **Locked by the panel.** Pulling the panel out pushes a stud into each side: the arcade can
   no longer flip. Conversely, the panel only slides out when the arcade is upright (FP2.9).
4. **Automatic push-button latch.** It closes by itself. The button is on the front edge of
   the side, hidden by the right door. Unlocking takes two gestures: push and pull (FP2.8).
   With the doors closed, the stowed module cannot come out.
5. **Module back as the front band.** It covers the module's dark sides: the dark corners seen
   in 0007 are gone. It is also the maintenance hatch.
6. **Double sides.** A removable skin hides the lever, latch and screws. The real width goes
   from 760 to **778 mm** (FP2.3 limit: 800 mm).
7. **Colour code**: everything orange is mechanism. The marquee and screen get two colours
   from a charcoal mask laid over an orange backing, with no AMS.

![The mechanism with the outer skin removed](../viewer/iter-0008/renders/mecanisme.jpg)

## Findings
1. **No collision** over the sequence; the smallest gap between moving parts is 0.4 mm, or
   2 mm in real size, which is **under the 3 mm of FC8.6**: to widen on the real cabinet.
2. **Printing**: 18.5 h and 704 g for 9 plates, plus 49 min and 21 g of test pieces (FC9.7
   limits: 24 h and 1 kg). No supports, widest bridge 6.2 mm.
3. **Flexible blades** (latch, detents, tongues): 0.77 % strain at most, under the 1 % limit
   chosen for PLA.
4. **Balance**: when upright, the module rests on its stop by itself (centre of gravity 14 mm
   behind the axis). During the flip, the model keeps 12 mm of front margin at worst, with no
   ballast and without counting the plate. The base and the PC are ballast trays (FC9.8).
5. **The plate moves out during the whole flip**, no longer in the last 60 degrees: it is
   halfway out when the module is horizontal, so while the person moving it still stands in
   front.
6. **Bambu Studio** sliced every plate without a warning. **Nothing has been printed yet**:
   the fits still have to be tuned with the test pieces.

## Not reproduced
- Balancing of the module's weight (FP2.6, FP2.7): the marquee is guided by hand.
- Strength and forces, which do not carry over to scale (FC9.9).
- Wiring, hardware and casters.

## Files produced or changed
- `hardware/cad/scale-model-1-5/`, `hardware/3d-prints/scale-model-1-5/`,
  `docs/viewer/iter-0008/`, `docs/scale-model.*` (new).
- `docs/model.*`, `docs/index.*`, `docs/journal/index.*`, `mkdocs.yml`, `CHANGELOG.md`,
  `hardware/README.md`, `.gitattributes`.

## Open questions
- Plate and the feet of the person moving the module: soft edge, gesture made from the side,
  or a cam that delays the plate until the end of the flip?
- Do we accept 778 mm of width, or use thinner panels to get back to 760 mm?
- Real forces in the lever, crank and studs: to calculate for 38 kg.
- Still open: weight balancing, screen height for tall users, 15 L PC.

## Next step
Print the test pieces, tune the fits, print and assemble the model, then write down what
handling it teaches before ADR 0004.
