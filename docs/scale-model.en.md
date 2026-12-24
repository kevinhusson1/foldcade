# Printable 1:5 scale model

The 32-inch arcade in miniature, and it really works: it flips, locks, slides out its floor plate
and control panel, and stows in front of its shelves. It prints in PLA on a Bambu Lab A1, with no supports and no AMS.

It has the same dimensions and the same hidden mechanism as the [wooden prototype](wood-prototype.md) of
[step 0018](journal/0018-no-flap.md). A few parts, too small at this scale, are simplified: see the
[list below](#what-the-model-shows-and-what-it-does-not).

!!! warning "Checked by calculation, not printed yet"
    All 31 checks pass and Bambu Studio slices every plate without a warning, but no model
    has been made yet. Print **plate 0** first (1 h 11, 18 g): it lets you tune the fits on
    your machine before the next 23 hours.

![The model flips, then slides its panel out](viewer/iter-0019/renders/sequence.gif)

<iframe src="../viewer/iter-0019/index.html?lang=en" title="FoldCade printable model, iteration 0019" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Open the 3D view full screen](viewer/iter-0019/index.html){ target="_blank" }: **How it
works** plays the sequence, **Assembly** shows the 13 steps below. **Right side** and **Left side** take the
skins off.

| | |
|---|---|
| Closed size | 190 × 170 × 100 mm (real: 950 × 850 × 500 mm) |
| Height as an arcade | 339 mm (real: 1,697 mm) |
| Doors | Full height, opening 270° against the sides |
| Printing | 10 plates, 22.7 h, 865 g of PLA, plus the test plate |
| Parts | 51 printed parts, 4 filament pins and 4 filament screws |

## Files

In the repository, folder `hardware/3d-prints/scale-model-1-5/`:

| File | Use |
|---|---|
| `FoldCade-maquette-1-5_BambuLab-A1.3mf` | **Open this in Bambu Studio.** The 11 plates are ready: oriented parts, settings, times. |
| `stl/` | One file per part, already oriented, for another printer (bed of at least 220 mm). |
| `step/foldcade-maquette-1-5.step` | The assembly for FreeCAD, Fusion or SolidCraft. |
| `gltf/foldcade-maquette-1-5.glb` | The animated model, for Blender or a glTF viewer. |

Part names are in French in the files; `bois` is wood, `anthracite` is charcoal.

The first 32-inch model, with its levers and the latch on its side, stays in
[step 0013](journal/0013-32-inch-scale-model.md).

## What you need

- Three PLA filaments: **wood** (matte beige or light brown) 537 g, **charcoal** 310 g,
  **orange** 18 g. Avoid wood-filled PLA with a 0.4 mm nozzle: it clogs easily.
- 7 cm of 1.75 mm filament: four door pins and four screen screws.
- Gel superglue, flush cutters, a fine file.
- Ballast: for example three 5-cent euro coins per base cell, 12 g per cell.
- To show the cable route: 40 cm of soft wire, 1.5 mm at most.

## Print

Project settings: A1 profile, 0.4 mm nozzle, 0.2 mm layers, textured PEI plate, no supports.
Each plate uses a single filament. The small mechanism parts get 4 walls.

| Plate | Filament | Time | Weight |
|---|---|---|---|
| **0 Test pieces, print first** | any | 1 h 11 | 18 g |
| 1 Sides and hinge brackets | wood | 2 h 35 | 97 g |
| 2 Skins | wood | 1 h 40 | 77 g |
| 3 Back, screen crossbar, player 2 controls, keeper | wood | 2 h 16 | 89 g |
| 4 Doors and wooden part of the panel | wood | 2 h 02 | 94 g |
| 5 Deck, module back, shelves | wood | 2 h 31 | 117 g |
| 6 Base and lid | wood | 1 h 27 | 63 g |
| 7 Arcade body, hubs and devices | charcoal | 5 h 29 | 166 g |
| 8 Panel, plate and runners | charcoal | 2 h 18 | 85 g |
| 9 Monitor, frame and masks | charcoal | 1 h 38 | 60 g |
| 10 Controls, latch, strut, artwork | orange | 0 h 41 | 18 g |

For a timelapse, film plate 7: the arcade body rises to 15 cm, in 748 layers.

### Tune the fits with the test plate

Plate 0 holds real pieces of the parts. Check five points:

1. The disc turns freely in the hole of the side.
2. The disc pushes by hand, firmly, into the arcade flank.
3. The strut rod slides in its channel, and both eyes turn on their posts.
4. The latch goes behind the piece of strip, with its neck in the slot. Lift it by 3 mm: it comes back down by itself.
5. The hinge bracket drops into its slot, and the door turns on a piece of filament.

If everything is too tight, set *Quality → Precision → X-Y hole compensation* to +0.05 mm
in Bambu Studio, then +0.10 mm. If everything is too loose, do the opposite. To change one
fit only, edit `fit` (tight) or `slide` (sliding) in `params.json` and run `build.py` again.

## Assemble

The skins, the arcade back and the panel tops clip on without glue, so everything can be opened again.

![The right side during the flip, skin removed](viewer/iter-0019/renders/cote-droit.jpg)

1. **Base and plate.** Fill the cells with ballast and glue the lid. Glue the keeper into its slot at the front, but not
   its two arms. Glue both runners underneath. Slide the plate in from the back until it clicks.
2. **Carcass and shelves.** Glue both sides to the base, then the back into their notches. Check it is
   square before the glue sets, then glue both shelves into the slots of the back.
3. **Arcade body.** Glue the right flank onto the body walls, then the wooden deck under both
   flanks. No glue on the two flexible tongues. From the back, lower the latch behind the button strip, pass its neck
   through the slot, then glue the orange knob on it. It must go up and come back down.
4. **Screen.** Fit the crossbar from the front, against the battens. Glue the orange backing, then the
   mask, onto the monitor. Fix the monitor to the bar, from behind, with four 7 mm bits of filament:
   these are the VESA screws. Add the frame.
5. **Marquee, buttons and back.** Glue the orange backing of the marquee, then its mask. Glue the power
   button. The volume knob turns: do not glue it. Clip the back on.
6. **Arcade into the cabinet.** Lower it, upright, between the sides, until it rests on the rail of the back.
7. **Axle.** From outside: push the solid disc in on the right, the hollow hub on the left. Their shape sets the right way round.
8. **Dummy strut.** On the right, fit the channel on the cabinet post, then the rod on the disc post. No glue.
9. **Wire, if you like.** With the arcade back open: channel of the left flank, hub, between the two posts, then the
   outlet, level with the shelf. Leave it a little slack.
10. **Hinges and skins.** Drop the four brackets into their slots, clip the skins on.
11. **Doors.** Glue the top strip to the back of each door. Cut four 9 mm pins from the filament and push them in from
    above with the doors in place.
12. **Panel.** Glue the trim. Slide both button combs under the top, then clip both tops onto
    the drawer box.
13. **Panel and devices.** With the arcade upright, lift the orange knob and push the panel in from the front until it clicks.
    Put the console, mini PC, hub and gamepads on the shelves: they can stay there when you close.

![The panel latch from behind: its bolt and its two blades](viewer/iter-0019/renders/loquet.jpg)

## Use

**Open**: pull the doors from below and fold them against the sides. Pull the plate out, then pull the marquee
towards you and up. Lift the orange knob and pull the panel out until it clicks.

**Stow**: lift the orange knob and push the panel in until it clicks. Pull the marquee, guide the arcade all the way
down, push the plate in, then close the doors.

Try pulling the marquee with the panel out: nothing moves. Try pulling the panel during the
flip: it is locked. Released half-way, the arcade falls back, like the real one.

## If something sticks

| Problem | Look at |
|---|---|
| The arcade resists at the start of the flip | The panel is not fully in |
| The orange knob does not come back down | Glue in the slot, or burrs at the tips of the two blades |
| The panel does not go in | The orange knob is not lifted |
| The strut catches | Burrs in the channel: file them off |
| A door does not stay closed | Glue under one arm of the keeper: it must bend |
| The plate comes out at the back | The small notch of the runners is worn: a drop of glue on it, then file it |
| The model leans during the move | Ballast the rear rows of the base, hold the cabinet with one hand |

## What the model shows, and what it does not

It shows the motion, the order of the gestures, the size, the look, and where everything sits inside the sides.

| On the prototype | On the model | Why |
|---|---|---|
| A gas strut carries part of the weight | A dummy strut that slides without pushing | No strut exists at this size |
| Two spring-loaded M12 screws, behind the axle | Two tongues pushed by the panel, in front of the axle | A 2 mm spring would be fragile; the gesture is the same |
| A spring returns the orange knob | Two flexible blades | A single part |
| Ball-bearing slides, cheeks and brush seals | The panel slides in the arcade | Nothing to hide |
| Hidden screws and a magnetic key on the doors | A flexible keeper under the doors | A simple click is enough |
| 70 mm hollow hub, six cables | 10 mm hub, two or three thin wires | The walls must stay printable |

With the panel out, the latch notch shows in the controls top. The prototype has the same one, 13 mm wide.

It says nothing about **strength** or **forces**: they do not carry over to scale. For that, build the
[wooden prototype](wood-prototype.md).

## Change the model

A Python script makes the parts from the dimensions of the wooden prototype
(`params.json`). How to use it: `hardware/cad/scale-model-1-5/README.md`.
Model licence: CERN-OHL-P-2.0; code: MIT.
