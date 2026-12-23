# Printable 1:5 scale model

A model that really works: it flips, locks, and slides out its floor plate and control
panel. It prints in PLA on a Bambu Lab A1, with no supports and no AMS.

This is the intended **final** version, with its complete mechanism. For a first wooden build that
is easier to make, see the [simplified prototype](wood-prototype.md).

!!! danger "27-inch version, do not build"
    The arcade is moving to a 32-inch screen ([step 0012](journal/0012-32-inch-sketches.md)). The model will be redone to these
    dimensions; this page still describes the previous version.

!!! warning "Checked by calculation, not printed yet"
    All 23 checks pass and Bambu Studio slices every plate without a warning, but no model
    has been made yet. Print **plate 0** first (50 min, 21 g): it lets you tune the fits on
    your machine before the next 19 hours.

![The model flips, then slides its panel out](viewer/iter-0009/renders/sequence.gif)

<iframe src="../viewer/iter-0009/index.html?lang=en" title="FoldCade printable model, iteration 0009" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Open the 3D view full screen](viewer/iter-0009/index.html){ target="_blank" }: **How it
works** plays the sequence, **Assembly** shows the 12 steps below.

| | |
|---|---|
| Closed size | 190 × 155.6 × 100 mm (real: 950 × 778 × 500 mm) |
| Height as an arcade | 343 mm (real: 1,717 mm) |
| Doors | Full height, opening 270° against the sides |
| Printing | 9 plates, 18.7 h, 713 g of PLA, plus the test plate |
| Parts | 47 printed parts, 4 filament pins |

## Files

In the repository, folder `hardware/3d-prints/scale-model-1-5/`:

| File | Use |
|---|---|
| `FoldCade-maquette-1-5_BambuLab-A1.3mf` | **Open this in Bambu Studio.** The 10 plates are ready: oriented parts, settings, times. |
| `stl/` | One file per part, already oriented, for another printer (bed of at least 220 mm). |
| `step/foldcade-maquette-1-5.step` | The assembly for FreeCAD, Fusion or SolidCraft. |
| `gltf/foldcade-maquette-1-5.glb` | The animated model, for Blender or a glTF viewer. |

Part names are in French in the files; `bois` is wood, `anthracite` is charcoal.

## What you need

- Three PLA filaments: **wood** (matte beige or light brown) 442 g, **charcoal** 248 g,
  **orange** 23 g. Avoid wood-filled PLA with a 0.4 mm nozzle: it clogs easily.
- 4 cm of 1.75 mm filament for the four door pins.
- Gel superglue, flush cutters, a fine file.
- Ballast: for example three 5-cent euro coins per base cell, 12 g per cell.

## Print

Project settings: A1 profile, 0.4 mm nozzle, 0.2 mm layers, textured PEI plate, no supports.
Each plate uses a single filament. Mechanism parts get 4 walls.

| Plate | Filament | Time | Weight |
|---|---|---|---|
| **0 Test pieces, print first** | any | 0 h 50 | 21 g |
| 1 Sides and hinge brackets | wood | 2 h 20 | 91 g |
| 2 Outer skins | wood | 1 h 12 | 63 g |
| 3 Back and player 2 controls | wood | 1 h 29 | 62 g |
| 4 Doors and wooden part of the panel | wood | 1 h 54 | 86 g |
| 5 Deck and module back | wood | 1 h 44 | 80 g |
| 6 Base and lid | wood | 1 h 22 | 59 g |
| 7 Arcade body | charcoal | 4 h 58 | 164 g |
| 8 Panel, plate and masks | charcoal | 2 h 40 | 84 g |
| 9 The whole mechanism | orange | 0 h 56 | 23 g |

### Tune the fits with the test plate

Plate 0 holds real pieces of the parts. Check five points:

1. The journal turns freely in the cabinet side.
2. The journal and the pin push by hand, firmly, into the module side.
3. The pin slides along the curved groove without catching.
4. The latch goes into its pocket and springs back when you release the button.
5. The hinge bracket slides into the side, and the door turns on a piece of filament.

If everything is too tight, set *Quality → Precision → X-Y hole compensation* to +0.05 mm
in Bambu Studio, then +0.10 mm. If everything is too loose, do the opposite. To change one
fit only, edit `fit` (tight) or `slide` (sliding) in `params.json` and run `build.py` again.

## Assemble

Everything orange is part of the mechanism. The outer skins, the module back and the panel
tops clip on without glue, so everything can be opened again.

![The mechanism with the outer skin removed](viewer/iter-0009/renders/mecanisme.jpg)

1. **Base.** Glue the four feet. Ballast the two rear rows. Leave the **front middle cell
   empty**: the door catches must be able to bend into it. Glue the lid.
2. **Carcass.** Glue both sides and the back to the base, grooves inwards. Check it is square
   before the glue sets.
3. **Arcade body.** Glue the right flank onto the body walls, then the wooden deck under both
   flanks. No glue on the two flexible tongues.
4. **Graphics, PC and back.** Glue the orange backings, then the masks. Slide the PC onto its
   shelf. Clip the back on.
5. **Module into the cabinet.** Lower it, upright, between the sides.
6. **Journals and pins.** From outside: push the journals in, **crank to the rear**, then the
   pins through the hole at the front end of the groove.
7. **Plate and levers.** Glue the nose. Bring the plate in from below, then fit each lever:
   fork on the crank, hole on the pivot, pin in the plate's lug.
8. **Latch and detents.** On the right, the latch and the rear detent; on the left, the front
   detent. The foot of each blade is a slightly forced fit: that is what tensions it.
9. **Hinges and skins.** Slide the brackets in, clip the skins on.
10. **Doors.** Glue the catch, at the bottom, and the top strip, at the top, to the back of each
    door. Cut four pins from the filament, two 10 mm long for the top and two 6 mm long for the
    bottom, then push them in from above with the doors in place.
11. **Panel.** Glue the trim. Slide both button combs under the top, then clip both tops onto
    the drawer box.
12. **Panel into the arcade.** With the arcade upright, push the panel in from the front until
    it clicks.

## Use

**Open**: open the doors and fold them against the sides, pull the marquee towards you then up
until it clicks, pull the panel out. The doors stay open during play: the panel comes out where
they close.

**Stow**: push the panel in, push the orange button on the edge of the right side and pull the
marquee at the same time. Guide the module all the way down, then close the doors.

Try pulling the marquee with the panel out: nothing moves. Try pulling the panel during the
flip: it is locked. With the arcade upright, a strong pull takes the panel right out, as
intended for maintenance.

## If something sticks

| Problem | Look at |
|---|---|
| The module resists at the start of the flip | The panel is not fully in, or the button is not pushed |
| The plate comes out crooked | A lever is not on its crank, or one crank points to the front |
| The latch does not click | Burrs on the tooth or in the pocket: file them off |
| A door does not stay closed | The front middle base cell is full of ballast or glue |
| The model leans forward during the move | Ballast the rear rows of the base, hold the cabinet with one hand |

## What the model shows, and what it does not

It shows the motion, the order of the gestures, the locks, the size and the look. It says
nothing about **strength** or **forces**: they do not carry over to scale. The balancing of
the module's weight is not reproduced, while on the real cabinet it would weigh
about 38 kg.

## Change the model

A Python script makes the parts from the same dimension table as the
[digital model](model.md). How to use it: `hardware/cad/scale-model-1-5/README.md`.
Model licence: CERN-OHL-P-2.0; code: MIT.
