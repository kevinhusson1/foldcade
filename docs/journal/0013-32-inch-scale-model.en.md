# 0013 — Printable scale model of the 32-inch arcade

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Done digitally; printing to do |

## Goal
Go from [sketch C](0012-32-inch-sketches.md) to a printable scale model, and answer three
construction questions: the shelves, how the screen is held, the lifting aid.

## Requests from the owner

| ID | Request | Reason |
|---|---|---|
| D38 | Shelves in the lower cabinet that do not get in the way of closing. | Hold a mini PC, a console, USB gamepads. |
| D39 | No metal part to make. | The owner works with wood, not steel. |

## What was done
- **1:5 model** of 58 parts, to the dimensions of sketch C: `hardware/cad/scale-model-1-5/`.
- **Print files** for the Bambu Lab A1: 11 sliced plates, STL, STEP, animated glTF.
- **[3D view](../viewer/iter-0013/index.html)**: how it works, assembly in 13 steps, and a view of the
  screen mount.
- **[Guide](../scale-model.md)** redone, and a **[final version](../final-design.md)** page for the
  real construction.

![The 32-inch arcade flips, then slides its panel out](../viewer/iter-0013/renders/sequence.gif)

## The answers

### The shelves
Once stowed, the arcade fills almost the whole cabinet. But the screen then faces the back and leaves
a hollow that nothing crosses. Two 20 cm deep shelves fit there, with the devices in place.

![Stowed arcade, section view](../viewer/iter-0013/renders/etageres-rangees.jpg)

### The screen
A plywood crossbar between the two flanks, four VESA screws, and battens below, above and behind,
because the screen is stowed upside down. A frame hides its edge.

![Fitting the screen](../viewer/iter-0013/renders/montage-ecran.jpg)

### The lifting aid
Two off-the-shelf gas struts, screwed onto the wood. By calculation, the force at the handle goes
from 113 to 44 N, so from about 11 to 4.5 kg. It is not reproduced on the scale model.

![Struts and force](../viewer/iter-0013/renders/aide-levage.en.svg)

## Decisions

| ID | Decision | From | Status |
|---|---|---|---|
| D40 | The computer goes on a shelf and no longer flips with the arcade. | AI | Suggested |
| D41 | The screen is screwed onto a wooden crossbar between the two flanks. | AI | Suggested |
| D42 | Two gas struts, and single-board sides with a 22 mm gap. | AI | To validate |

## Findings
1. **No collision** over 110 positions. At its closest, the arcade passes 14 mm (real size) from the
   loaded shelves.
2. **26 checks out of 26**, three of them new: passing in front of the shelves, room for the devices,
   screen between the flanks.
3. **Printing**: 22.1 h and 847 g, below the 24 h and 1 kg limits (FC9.7).
4. **The balance is good despite the marquee**: upright, the module rests on its stop by itself.
5. **The first strut calculation was wrong.** The AI had found 11 N, but the strut went through the
   axle screw. Moved 23 mm away, the realistic result is 44 N.
6. **With a 22 mm gap, the hollow double side is no longer needed.** That is precisely the part judged
   too complex at step 0010.

## What the model does not show
- The struts, the cables and the forces, which do not carry over to scale (FC9.9).
- The single-board sides of the final version: it keeps the double sides of the previous steps.

## Files produced or changed
- `docs/viewer/iter-0013/`, `docs/final-design.*`, `hardware/cad/lift-assist/` (new).
- `hardware/cad/scale-model-1-5/`, `hardware/3d-prints/scale-model-1-5/`, `docs/scale-model.*`.
- `docs/decisions.*`, `docs/evolution.*`, `docs/index.*`, `docs/journal/index.*`, `README*.md`,
  `hardware/README.md`, `mkdocs.yml`, `CHANGELOG.md`.

## Open questions
- Adopt the single-board sides and the struts (D42)?
- LED marquee: a fixed light-up logo, or an animated display?
- Exact monitor model: its thickness sets the position of the battens.

## Next step
Print the test pieces, then the scale model. Then redo the wooden prototype drawings for 32 inches,
with or without struts depending on D42.
