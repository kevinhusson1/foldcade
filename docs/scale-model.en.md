# Printable 1:5 scale model

The 32-inch arcade in miniature, and it really works: it flips, locks, slides out its floor plate
and control panel, and stows in front of its shelves. It prints in PLA on a Bambu Lab A1, with no supports and no AMS.

This is [sketch C](journal/0012-32-inch-sketches.md), chosen at step 0012, with its complete mechanism. For a first wooden build that
is easier to make, see the [simplified prototype](wood-prototype.md).

!!! warning "Checked by calculation, not printed yet"
    All 26 checks pass and Bambu Studio slices every plate without a warning, but no model
    has been made yet. Print **plate 0** first (50 min, 22 g): it lets you tune the fits on
    your machine before the next 22 hours.

![The model flips, then slides its panel out](viewer/iter-0013/renders/sequence.gif)

<iframe src="../viewer/iter-0013/index.html?lang=en" title="FoldCade printable model, iteration 0013" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Open the 3D view full screen](viewer/iter-0013/index.html){ target="_blank" }: **How it
works** plays the sequence, **Assembly** shows the 13 steps below.

| | |
|---|---|
| Closed size | 190 × 167 × 100 mm (real: 950 × 834 × 500 mm) |
| Height as an arcade | 339 mm (real: 1,697 mm) |
| Doors | Full height, opening 270° against the sides |
| Printing | 10 plates, 22.1 h, 847 g of PLA, plus the test plate |
| Parts | 58 printed parts, 4 filament pins and 4 filament screws |

## Files

In the repository, folder `hardware/3d-prints/scale-model-1-5/`:

| File | Use |
|---|---|
| `FoldCade-maquette-1-5_BambuLab-A1.3mf` | **Open this in Bambu Studio.** The 11 plates are ready: oriented parts, settings, times. |
| `stl/` | One file per part, already oriented, for another printer (bed of at least 220 mm). |
| `step/foldcade-maquette-1-5.step` | The assembly for FreeCAD, Fusion or SolidCraft. |
| `gltf/foldcade-maquette-1-5.glb` | The animated model, for Blender or a glTF viewer. |

Part names are in French in the files; `bois` is wood, `anthracite` is charcoal.

## What you need

- Three PLA filaments: **wood** (matte beige or light brown) 507 g, **charcoal** 314 g,
  **orange** 26 g. Avoid wood-filled PLA with a 0.4 mm nozzle: it clogs easily.
- 7 cm of 1.75 mm filament: four door pins and four screen screws.
- Gel superglue, flush cutters, a fine file.
- Ballast: for example three 5-cent euro coins per base cell, 12 g per cell.

## Print

Project settings: A1 profile, 0.4 mm nozzle, 0.2 mm layers, textured PEI plate, no supports.
Each plate uses a single filament. Mechanism parts get 4 walls.

| Plate | Filament | Time | Weight |
|---|---|---|---|
| **0 Test pieces, print first** | any | 0 h 50 | 22 g |
| 1 Sides and hinge brackets | wood | 2 h 20 | 91 g |
| 2 Outer skins | wood | 1 h 12 | 63 g |
| 3 Back, screen crossbar, player 2 controls | wood | 2 h 06 | 79 g |
| 4 Doors and wooden part of the panel | wood | 2 h 01 | 92 g |
| 5 Deck, module back, shelves | wood | 2 h 34 | 119 g |
| 6 Base and lid | wood | 1 h 26 | 63 g |
| 7 Arcade body and devices | charcoal | 5 h 40 | 177 g |
| 8 Panel and plate | charcoal | 2 h 05 | 74 g |
| 9 Monitor, frame and masks | charcoal | 1 h 41 | 63 g |
| 10 The whole mechanism | orange | 0 h 58 | 26 g |

For a timelapse, film plate 7: the arcade body rises to 15 cm, in 758 layers.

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

![The mechanism with the outer skin removed](viewer/iter-0013/renders/mecanisme.jpg)

1. **Base.** Glue the four feet. Ballast the two rear rows. Leave the **front middle cell
   empty**: the door catches must be able to bend into it. Glue the lid.
2. **Carcass and shelves.** Glue both sides and the back to the base, grooves inwards. Check it is
   square before the glue sets, then glue both shelves into the slots of the back.
3. **Arcade body.** Glue the right flank onto the body walls, then the wooden deck under both
   flanks. No glue on the two flexible tongues.
4. **Screen.** Fit the crossbar from the front, against the battens. Glue the orange backing, then the
   mask, onto the monitor. Fix the monitor to the bar, from behind, with four 7 mm bits of filament:
   these are the VESA screws. Add the frame.
5. **Marquee, buttons and back.** Glue the orange backing of the marquee, then its mask. Glue the power
   button. The volume knob turns: do not glue it. Clip the back on.
6. **Module into the cabinet.** Lower it, upright, between the sides.
7. **Journals and pins.** From outside: push the journals in, **crank to the rear**, then the
   pins through the hole at the front end of the groove.
8. **Plate and levers.** Glue the nose. Bring the plate in from below, then fit each lever:
   fork on the crank, hole on the pivot, pin in the plate's lug.
9. **Latch and detents.** On the right, the latch and the rear detent; on the left, the front
   detent. The foot of each blade is a slightly forced fit: that is what tensions it.
10. **Hinges and skins.** Slide the brackets in, clip the skins on.
11. **Doors.** Glue the catch, at the bottom, and the top strip, at the top, to the back of each
    door. Cut four pins from the filament, two 10 mm long for the top and two 6 mm long for the
    bottom, then push them in from above with the doors in place.
12. **Panel.** Glue the trim. Slide both button combs under the top, then clip both tops onto
    the drawer box.
13. **Panel and devices.** With the arcade upright, push the panel in from the front until it clicks.
    Put the console, mini PC, hub and gamepads on the shelves: they can stay there when you close.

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
nothing about **strength** or **forces**: they do not carry over to scale. The lifting aid is
not reproduced, while on the real arcade the flipping part would weigh about 30 kg: see the
[final version](final-design.md).

## Change the model

A Python script makes the parts from the dimensions of sketch C
(`params.json`). How to use it: `hardware/cad/scale-model-1-5/README.md`.
Model licence: CERN-OHL-P-2.0; code: MIT.
