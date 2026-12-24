# Simplified wooden prototype

A full-size version with a deliberately simple mechanism, to check the flip before building the
final version. Straight boards, screws, and three small printed parts.

!!! danger "Nothing to build yet"
    This page still describes the 27-inch version. The drawings in `hardware/` are those of the first 32-inch
    version, [set aside at step 0014](journal/0014-32-inch-wood-prototype.md). The next one hides the mechanism.

!!! warning "Checked by calculation, not built yet"
    The checks pass on the model, but no prototype exists yet. **Nothing holds the module during
    the flip**: try it empty first, with two people, and no child or pet nearby. Read the
    [safety](safety.md) page too.

![The prototype flips, then slides its panel out](viewer/iter-0010/renders/sequence.gif)

<iframe src="../viewer/iter-0010/index.html?lang=en" title="FoldCade wooden prototype, iteration 0010" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Open the 3D view full screen](viewer/iter-0010/index.html){ target="_blank" }: **Assembly**
shows the 11 steps, the **Cut list** tab locates each board.

## What differs from the final version

The [final version](scale-model.md) is kept. The prototype has the same height, depth, axle and
motion; only the mechanism hidden between the two skins is replaced.

| Function | Final version | Prototype |
|---|---|---|
| Cabinet sides | Hollow double skin | **One 18 mm board** |
| Axle | Crank journals | **Two M12 screws** in a printed bushing |
| Stops | Pins in a groove | **Six blocks** cut from offcuts |
| Locking | Automatic latch and detents | **Two pins** to push in |
| Floor plate | Pushed by a lever | **Pulled out by foot** |
| Lift assist | Balancing | None |
| Panel | Lock tied to the arcade | Off-the-shelf slides and a barrel bolt |

![The mechanism, wood shown see-through](viewer/iter-0010/renders/mecanisme.jpg)

## Drawings and files

| File, in the repository | Use |
|---|---|
| `hardware/cutting-plans/wood-prototype/foldcade-wood-prototype-plans.en.pdf` | **Print it for the workshop**: 10 dimensioned pages |
| `hardware/cutting-plans/wood-prototype/cut-list.en.csv` | Cut list, for the store's panel saw |
| `hardware/cutting-plans/wood-prototype/hardware-list.en.csv` | Hardware list |
| `hardware/3d-prints/wood-prototype/` | Bambu Lab A1 project and STL of the three printed parts |
| `hardware/cad/wood-prototype/foldcade-wood-prototype.step` | The assembly for FreeCAD, Fusion or SolidCraft |

![Cutting plan](viewer/iter-0010/plans/plan-02.en.svg)

## Buy

**Wood.** Poplar plywood, light and easy to cut: 18 mm (one 2500 × 1220 sheet and a half) and
10 mm (one sheet). Two 2 m lengths of 20 × 20 batten.

**Hardware.**

| Qty | Item |
|---|---|
| 4 | M12 × 50 countersunk screws, class 8.8 or 10.9 (2 fitted, 2 spare) |
| 2 | M12 thin nut and flat washer, threadlocker |
| 2 | M12 × 60 hex bolt: the pins |
| 6 | 60 mm flat hinge **opening to 270°** |
| 1 | Pair of 300 mm ball-bearing slides, 12.7 mm thick, full extension |
| 1 | Flat barrel bolt, 8 mm rod |
| 2 | Cupboard magnet |
| 4 | 3 mm felt or rubber pad |
| 100 | 4 × 50 wood screws, and 100 4 × 25 screws; wood glue |

For the hinges, fold one fully in the store and check that it opens well past flat, to 270°.
More discreet but recessed: the Hettich Selekta Pro 2000 exists in a 270° version.

**To print** in PETG, 3 h 30 and 107 g: 2 axle bushings, 2 pin handles, 1 drilling jig.

**Tools.** Jigsaw, drill-driver, clamps, square. 12, 13 and 20 mm bits, and a countersink to
bury the M12 screw heads.

## Cut and drill

1. Have the large rectangles cut at the store. Every cross panel of the module is **664 mm**
   wide: ask for them on the same setting.
2. Mark one flank with the 10 points of the drawing, cut it with the jigsaw, and use that first
   flank as a template for the second.
3. On both sides and both flanks, mark **a line 45 mm from the edge**: the top for the sides,
   the bottom for the flanks. The axle, pins and blocks are measured on it. The printed jig
   hooks onto that edge and gives the pilot holes.
4. Drill the axle: 20 mm in the sides, 12 mm in the flanks. Do **not** drill the pin holes yet.

## Assemble

![The right side slides onto the axle screw](viewer/iter-0010/renders/montage-cote.jpg)

1. **Module flanks.** Glue and screw the battens inside, 10 mm from the edge, and the moving
   block outside. Bury the axle screw head on the inner face; clamp it with its thin nut and
   threadlocker.
2. **Module box.** Screw the deck and the shelf between the flanks, then the 10 mm panels onto
   the battens. Leave the back for last.
3. **Floor plate.** Glue and screw its two bars and its nose, and lay it on the ground. It must
   be there before the base: its bars do not fit under the front rail.
4. **Base.** Screw both rails under the floor board and the four feet. Lower it over the plate.
5. **Left side.** Glue the two fixed blocks, press the bushing in, screw the side to the floor
   board.
6. **Module in place, two people.** Stand it upside down on **33 mm** shims: it is at the right
   height. Slide its screw into the bushing.
7. **Right side.** Slide it onto the other screw, then screw it down.
8. **Cabinet back.** Square it up, screw every 10 cm. Then drill the 13 mm pin holes **through
   side and flank in one go**, once with the module stowed and once upright.
9. **Doors.** Glue the top strip to the back, at the very top. Screw three hinges per door.
10. **Panel.** With the module upright and locked, screw the slides, fit the panel box, then the
    barrel bolt in the middle of the lower panel.
11. **Equipment and back**, only after the empty tests.

## Try it

**Open**: open the doors and fold them against the sides, pull the plate out with your foot until
it stops, remove both pins, pull the marquee towards you then up. Put both pins back **before
letting go**, then pull the panel out.

**Stow**: push the panel in and let the barrel bolt drop, remove the pins, guide the module all
the way down, put the pins back, push the plate in, close.

For each test, note:

| Measure | How | Expected |
|---|---|---|
| Force at the marquee | Luggage scale hooked to the marquee | About 4 kgf empty, 8 kgf fitted out |
| Duration | Stopwatch, from closed to ready to play | 60 s at most (FP2.5) |
| Clearances | Shim between module and cabinet | At least 5 mm during the flip |
| Control height | Tape measure, then players' opinion | 95 cm |
| Room | Doors open | 38 cm free on each side |

## Limits to respect

- **Two people** for every flip until the motion is familiar. Released halfway, the module falls
  back into the cabinet.
- **Never without the pins** in arcade position, and never with the panel out while flipping.
- **Fingers**: the 12 mm gap between the module and the sides pinches. Hold the marquee, not the
  edges.
- **Panel**: do not lean on it with your full weight; off-the-shelf slides carry 35 to 45 kg per
  pair.
- **Mains unplugged** while flipping. Leave the wiring to a competent person.

## Change the prototype

Everything comes from `hardware/cad/wood-prototype/proto_model.py`: change a dimension, run
`check.py` then `build.py`, and the drawings, cut list and 3D view follow. Model licence:
CERN-OHL-P-2.0; code: MIT.
