# 0018 — The flap removed

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Drawings ready, checked by calculation; to be built |

## Goal
The owner, watching the 3D view in motion: "what is that little piece that opens and comes down next to the
rotation axis? It behaves oddly and adds even more complexity to the whole". Remove that piece.

## Where the flap came from
The strut was attached 48 mm from the axle. During the flip, its attachment rose above the top of the
cabinet: it needed a slot, and a flap to hide the slot. At 30 mm from the axle, the attachment stays inside
the thickness of the side. The slot and the flap have no reason to exist any more.

## The approved proposal

![With and without the flap](../viewer/iter-0018/renders/croquis-sans-volet.jpg)

(Labels in French: today on the left, the proposal on the right.) The AI stated the price to pay: 6.5 kgf by
hand instead of 5.3 kgf. The owner's answer: "yes, go ahead".

## What changed

![The strut during the flip](../viewer/iter-0018/renders/verin.gif)

- **Right axle**: a printed 80 mm disc turns in a round hole. The strut is screwed to it.
- **Strut**: 800 N and 80 mm stroke, with flat drilled ends. Two ordinary M8 screws replace the ball studs.
- **Top of the right side**: a fixed 3 mm strip. Nothing opens, nothing moves.
- **No more hatch**: the right side stays open during assembly. The strut goes in last, then the skin and the
  door.
- **On the left**, the printed cover now closes the whole cable channel.
- **Slides**: a felt strip at the edge of the flanks closes a 2 mm gap.

Gone: four printed parts, two ball studs, the M10 screw, the hatch and its strips, the half ring to cut and
its template.

## Decisions

| ID | Decision | Origin | Status |
|---|---|---|---|
| D57 | Orange knob to release the panel. | AI, approved by the owner | In force |
| D58 | Nothing opens or moves on top during the flip. | Owner (request), AI (solution) | In force, replaces the flap of D50 |
| D59 | Strut with flat ends, two M8 screws, no hatch. | AI | In force |

## Findings
1. **34 checks out of 34**, two of them new: the strut stays 5 mm below the edge at every angle, and the wood
   holds around the disc.
2. **The effort rises from 52 to 64 N** (6.5 kgf). The AI had set itself 60 N: it raised that limit to 65 N to
   accept the trade.
3. **The visibility check of step 0017 had a flaw.** A seated person could see a sliver of slide, through a
   2 mm gap. The points looked at were drawn at random and had missed it. There are now more of them, drawn
   for each part separately.
4. **A mistake by the AI since step 0015**: fitting the strut through the hatch would have meant compressing it
   by 16 mm by hand, while it pushes with 70 kgf. Its hole is now drilled at its actual place, with the strut
   extended.
5. **The strut exists**: 800 N, 80 mm stroke, 245 mm between eyes, in the
   [Buisard catalogue](https://www.buisard-distribution.fr/img/cms/BROCHURE%20VERINS%20BD.pdf) (in French),
   reference 787189.

## What is not certain
- The catalogue does not give the tube diameter. With 18 mm, less than 1 mm is left before the skin: check it
  with a ruler before closing.
- The force of the strut is to be chosen after weighing the arcade.
- On the left, the edge of the hollow hub still rises by 9 mm during the flip. Paint it to match the wood.
- If you crouch, the lower edge of the slides still shows, with the panel out.

## Files produced or changed
- `docs/viewer/iter-0018/` (new), `hardware/cad/wood-prototype/`, `hardware/cutting-plans/wood-prototype/`
  (17 pages), `hardware/3d-prints/wood-prototype/` (two plates, 10 h 25, 347 g).
- `docs/wood-prototype.*`, `docs/final-design.*`, `docs/safety.*`, `docs/decisions.*`, `docs/evolution.*`,
  `docs/model.*`, `README*.md`.

## Next step
Print one complete lock and one door latch, and try them in offcuts. Print both hubs too, and try them in an
80 mm hole.
