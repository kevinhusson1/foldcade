# 0015 — Wooden prototype: cables and strut hidden inside the sides

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Drawings ready, checked by calculation; still to be built |

## Goal
Rework the prototype of [step 0014](0014-32-inch-wood-prototype.md), found ugly with the arcade open, so
that neither the cables nor the strut show (D45).

## Owner's request
> "Don't you have another way to hide all this? That is why the original idea of a through-tube for the
> cables was not necessarily a bad one." (translated from French)

![Before and after](../viewer/iter-0015/renders/avant-apres.jpg)

## What was done
- **Sandwich sides**, 40 mm thick: a lining, two layers of strips, a screwed skin. The mechanism lives in
  the 20 mm hollow.
- **Hollow axle on the left**: an 80 mm printed tube. The cables run through it, then swing in the hollow
  of the side.
- **A single short strut** in the right side. Its ball stud stays below the cabinet edge in both rest
  positions.
- **No more visible stop blocks**: a rail behind and two pads low on the back.
- 174-part model, **16 pages of drawings** including two full-size templates, lists, printed parts
  (6 h 15, 198 g), new [3D view](../viewer/iter-0015/index.html) and [guide](../wood-prototype.md).

While this was in progress, the owner noticed that **the half ring** cut for the ball stud still showed with
the arcade open. A closer look found three details sticking out. Fixed:

- the half ring has rounded ends and stays fully behind the flank;
- a **flap** closes the slot on top: the ball stud lifts it on its way, it drops back by itself;
- a **brush seal** closes the 5 mm gap around the arcade.

![The top of the right side, arcade open](../viewer/iter-0015/renders/dessus.jpg)

![What happens inside the sides](../viewer/iter-0015/renders/dans-les-cotes.jpg)

![The cables during the flip](../viewer/iter-0015/renders/cables.gif)

## Decisions

| ID | Decision | Origin | Status |
|---|---|---|---|
| D46 | Double sandwich sides, with nothing to carve. | AI, approved by the owner | In force, replaces D42 |
| D47 | The cables run through the axle, a hollow tube. | Owner | In force, replaces D44 |
| D48 | A short tube on the left, not one from side to side. | AI, approved by the owner | In force |
| D49 | A single 800 N strut, on the right, instead of two 250 N ones. | AI, approved by the owner | In force |
| D50 | A flap and a brush seal hide the slot and the gap from above. | Owner's request, AI's solution | In force |

## Findings
1. **29 checks out of 29**, including two new ones: arcade upright or stowed, the whole mechanism stays below
   the edge and inside the thickness of the sides.
2. **The force stays close**: 58 N at the marquee (5.9 kgf), against 48 N with the two visible struts and
   110 N with no help.
3. **A full tube was impossible**: the panel drawer slides at axle height.
4. **The cables are fine**: 61 mm radius at the tightest, 56 mm if cut 2 cm too short.
5. **No extra wood**: four sheets, as at step 0014. But more parts to cut, mostly strips.
6. **The pinching gap is gone**: 5 mm between the arcade and the sides, instead of 22.

## What it costs
- The monitor must be 718 mm wide at most, instead of 728.
- About 3 kg more, and two curved jigsaw cuts.
- The strut pushes hard, and on one side only: pins in before touching anything.

## Files produced or changed
- `docs/viewer/iter-0015/` (new), `hardware/cad/wood-prototype/`,
  `hardware/cutting-plans/wood-prototype/`, `hardware/3d-prints/wood-prototype/`.
- `docs/wood-prototype.*`, `docs/final-design.*`, `docs/safety.*`, `docs/decisions.*`,
  `docs/evolution.*`, `docs/model.*`, `docs/index.*`, `README*.md`, `hardware/README.md`.

## Open questions
- Exact monitor model: its width and its power supply matter.
- LED marquee: a fixed light-up logo, or an animated display?
- 6 or 8 buttons per player?

## Next step
Choose the monitor, print the hubs and check that they turn in a plywood offcut, then cut the wood.
