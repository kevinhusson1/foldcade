# 0017 — Locks, slides and latches hidden

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Drawings ready, checked by calculation; to be tried in an offcut before building |

## Goal
The owner, looking at the 3D view: "what I find a pity is seeing the two locking parts on the outside of the
cabinet". Find a solution that hides them.

## The approved sketch

![The sides of the cabinet, before and after (labels in French)](../viewer/iter-0017/renders/croquis-dehors.jpg)

![The lock in section, panel in then out (labels in French)](../viewer/iter-0017/renders/croquis-coupe.jpg)

The AI pointed out what is lost: the arcade is no longer locked when upright with the panel in, nor when
stowed. It also suggested closing the doors with a magnetic child lock and hiding the slides. The owner's
answer: "yes, I approve, adopt the hidden lock and hide the slides".

## What changed

![The panel out, seen from the side](../viewer/iter-0017/renders/cote.jpg)

- **Bolts**: an M12 × 60 screw in each flank, 185 mm behind the axle. A spring pushes it 11 mm into the side
  of the cabinet when the panel comes out; a printed fork pulls it back when the panel goes in. No hole left in
  the outer skins.
- **Slides**: a 3 mm cheek comes out with the panel and covers them. They now rest on the deck and are only
  screwed at the rear, to let the cheek through.
- **Top and bottom of the panel**: a 10 mm brush seal closes the slot, a 3 mm bottom hides the wires.
- **Panel latch**: a printed part with an orange knob, in the middle of the strip.
- **Doors**: an M5 screw drops from the bottom edge into a keeper. A key with two magnets lifts it through the
  wood.
- **Strut hatch**: a cap hides the screw, which still showed inside the cabinet.

## Decisions

| ID | Decision | Origin | Status |
|---|---|---|---|
| D54 | Hidden bolts, driven by the panel. | Owner (request), AI (solution) | In force |
| D55 | Cheek, brush seal and bottom around the panel. | AI, approved by the owner | In force |
| D56 | Doors held by two hidden screws, magnetic key. | Principle approved by the owner | In force, to be tried |
| D57 | Orange knob to release the panel, USB port moved. | AI | Suggested |

## Findings
1. **33 checks out of 33**, including a new one: about 3,200 points of the mechanism are viewed from ten places,
   adult, child, front, sides and above. None of them shows.
2. **That check found three flaws** the AI had missed: the screw of the hatch, the slot of the latch and a
   sliver of slide.
3. **An old mistake is fixed**: since step 0010, the panel's barrel bolt was screwed behind the button strip,
   with no way to reach it, in the same place as the USB port.
4. **A first attempt pinched the cables** at 150°: a strip widened to house the bolt touched them. The bolt
   moved back by 7 mm.
5. **The off-the-shelf magnetic latch does not suit**: it screws to the inner face of the door, which ends up
   outside when the door is folded back. The model consulted is the
   [Revalock](https://www.legallais.com/produit/loqueteau-revalock/41969), for doors from 13 to 40 mm.
6. **The printed parts of the lock** were tried together on the model, panel from 0 to 200 mm: nothing catches.

## What is not certain
- The force of the springs and the lifting of the M5 screws by the magnet are estimates. **Try them in an
  offcut.**
- If you crouch, the lower edge of the slides still shows with the panel out.
- The slides must be 45 mm high: check when buying.

## Files produced or changed
- `docs/viewer/iter-0017/` (new), `hardware/cad/wood-prototype/`, `hardware/cutting-plans/wood-prototype/`
  (18 pages), `hardware/3d-prints/wood-prototype/` (two plates, 10 h 30, 345 g).
- `docs/wood-prototype.*`, `docs/final-design.*`, `docs/safety.*`, `docs/decisions.*`, `docs/evolution.*`,
  `docs/model.*`, `README*.md`.

## Next step
Print one complete lock (fork, housing, slider) and one door latch, and try them in offcuts. Buy the monitor and
measure it with page 10 of the drawings.
