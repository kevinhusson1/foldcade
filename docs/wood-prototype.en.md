# Wooden prototype, 32 inches

The full-size arcade, built with boards, screws, a dozen small printed parts and off-the-shelf hardware.
**No metal part to make.** Once the arcade is open, neither the cables nor the strut show: they are
inside the thickness of the sides.

!!! warning "Checked by calculation, not built yet"
    All 29 checks pass on the model, but no prototype exists yet. Try it first **empty and without the
    strut**, with two people, and no child or pet nearby. Read the [safety](safety.md) page too.

![The cabinet opens, the arcade flips, then the panel slides out](viewer/iter-0016/renders/sequence.gif)

<iframe src="../viewer/iter-0016/index.html?lang=en" title="FoldCade wooden prototype, iteration 0016" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Open the 3D view full screen](viewer/iter-0016/index.html){ target="_blank" }: the **Right side**,
**Left side** and **Monitor, from behind** buttons remove panels, **Assembly** shows the 13 steps, the **Cut list** tab
locates each board.

| | |
|---|---|
| Closed cabinet | 850 × 950 × 500 mm (width × height × depth) |
| Open arcade | 1697 mm high, controls at 927 mm |
| Room for the doors | 42 cm on each side |
| Weight, empty | About 50 kg |
| Flipping part | 19 kg empty, 27 kg with monitor and speakers |
| Force to lift it | About 5 kgf with the strut, 10 kgf without |

## Where the cables and the strut went

![Before and after: everything is hidden](viewer/iter-0015/renders/avant-apres.jpg)

Each side of the cabinet is a 40 mm **sandwich**: a lining inside, two layers of strips, a skin outside.
Nothing to carve. Between the strips there is a 20 mm hollow.

| Part | Thickness | Role |
|---|---|---|
| Lining, inside | 10 mm | Carries the axle and all the weight |
| Two layers of strips, glued | 20 mm | Stiffen the side and hold the screws |
| Skin, outside | 10 mm | Screwed, no glue: unscrew it to reach everything |

### On the left, the cables

![The cables during the flip, skin removed](viewer/iter-0015/renders/cables.gif)

1. Behind the monitor, the cables enter a **channel** cut in the thickness of the flank.
2. They run through the axle, which is a hollow 80 mm **printed tube**.
3. They hang in the hollow of the side. During the flip they swing from front to back, like a pendulum.
4. They come out level with the shelf, behind the mini PC.

- **Six cables, 5 mm at most**, 2 m long: DisplayPort for the PC, HDMI for the console, USB for the
  controls, 12 V for the LEDs and the amplifier, the low-voltage lead of the monitor, and four thin wires
  for power and reset.
- **The sound does not cross**: it goes from the monitor's headphone jack to the amplifier, inside the
  arcade, whether you play on the PC or on the console.
- **46 cm of cable** between the tube and the fixed clip, within 2 cm. At the tightest they turn with
  a 6 cm radius.
- **Nothing to unplug** to stow the arcade. To replace a cable, tie the new one to the old one and pull.

Why not a tube from one side to the other? The panel drawer slides exactly at axle height: a full tube
would block it.

### On the right, the strut

![The strut, arcade upright, skin removed](viewer/iter-0015/renders/verin-borne.jpg)

A **single short gas strut**: 700 N, 120 mm stroke. Its ball stud stays below the cabinet edge, both
stowed and upright. It only shows during the flip.

### And on top

![The top of the right side, arcade open: the flap is closed](viewer/iter-0015/renders/dessus.jpg)

The ball stud passes through a 14 cm slot at the top of the right side. A small **flap** closes it: the ball
stud lifts it on its way, and it drops back by itself. A brown 5 mm **brush seal**, stuck to the top of both
linings, closes the gap around the arcade. The half ring cut in the lining stays behind the flank.

## Drawings and files

| File, in the repository | Use |
|---|---|
| `hardware/cutting-plans/wood-prototype/foldcade-wood-prototype-plans.en.pdf` | **Print it for the workshop**: 17 dimensioned pages, including two full-size templates |
| `hardware/cutting-plans/wood-prototype/cut-list.en.csv` | Cut list, for the store's panel saw |
| `hardware/cutting-plans/wood-prototype/hardware-list.en.csv` | Hardware list |
| `hardware/3d-prints/wood-prototype/` | Bambu Lab A1 project and STL of the printed parts |
| `hardware/cad/wood-prototype/foldcade-wood-prototype.step` | The assembly for FreeCAD, Fusion or SolidCraft |

![Cables and strut inside the sides](viewer/iter-0016/plans/plan-13.en.svg)

![Cutting plan](viewer/iter-0016/plans/plan-02.en.svg)

## Buy

**The monitor first**: the Samsung Odyssey G5 **S32FG506EU** (reference LS32FG506EUXEN), flat, around
€270 in late 2026. Check the reference: other Odyssey G5 models are curved.

!!! warning "Measure it before cutting any wood"
    Its width, height and depth come from the retailer's sheet. The position of the mount, the sockets and
    the button is measured on a photo, within 5 mm. Page 10 of the drawings lists the dimensions to check.

**Wood.** Poplar plywood in 2500 × 1220 sheets: two of 10 mm, well filled, and one of 18 mm. You also
need one 724 × 437 board in 18 mm. Two 2 m lengths of 20 × 20 batten.

**Hardware.**

| Qty | Item |
|---|---|
| 1 | 700 N (650 to 750) gas strut, 120 mm stroke, about 326 mm between ball centres, tube 18 mm at most |
| 2 | M8 ball stud and nut, plus one M8 tee nut for the hatch |
| 1 | M10 × 30 countersunk screw and nut |
| 2 | M12 × 80 hex bolt: the pins |
| 6 | 60 mm flat hinge **opening to 270°** |
| 1 | Pair of 300 mm ball-bearing slides, 12.7 mm thick, full extension |
| 1 | Flat barrel bolt, 8 mm rod |
| 1 | Cable clip, 14 mm braided sleeve (1 m), brown 5 mm self-adhesive brush seal (1 m), Ø 3 × 30 nail or rod |
| 4 | M4 screws and 1 mm washers for the monitor, often 25 to 30 mm |
| 4 | Small 20 × 20 angle bracket; 2 cupboard magnets; 2 and 3 mm felt pads |
| | 120 4 × 50 wood screws, 140 4 × 25, 9 4 × 16; wood glue; epoxy for the hubs |

!!! tip "Do not buy the strut yet"
    Its force depends on the real weight. Build, fit everything, then measure the force at the marquee
    with a luggage scale. If it is far from 10 kgf, the strut must be recalculated.

For the hinges, fold one fully in the store and check that it opens to 270°.

**To print** in PETG, 6 h 15 and 198 g: the hollow hub, the solid hub, the ball stud spacer, two pin
handles, the channel cover, the cable outlet frame, the flap and its two holders, one drilling jig. Paint or
veneer the flap and the cover to match the wood.

**Tools.** Jigsaw, drill-driver, clamps, square, sandpaper. 8, 10 and 13 mm bits, 40, 70 and 80 mm hole
saws (or the jigsaw, carefully), a countersink.

## Cut and drill

1. Have the large rectangles cut at the store. Every cross panel of the arcade is **724 mm** wide: ask
   for them on the same setting. The strips are 60, 40, 30 and 25 mm wide.
2. Mark one flank with the nine points of the drawing, cut it with the jigsaw, and use it as a template
   for the other.
3. On both linings and both flanks, mark **a line 45 mm from the edge**: the top for the linings, the
   bottom for the flanks. The axle and the pins sit on it. The printed jig hooks onto that edge and
   gives the pilot holes.
4. **Linings**: an 80 mm hole on the left, a 40 mm one on the right. Print the hubs first and adjust the
   holes to them: they must turn freely, without play.
5. **Curved cuts**: stick on the templates of pages 16 and 17, printed at 100%. The cable channel is cut
   in the left flank, the half ring for the ball stud and the flap notch in the right lining. Round the channel edges.
6. Do **not** drill the pin holes yet.

## Assemble

![The left side: lining, strips and cable outlet](viewer/iter-0015/renders/montage-cote.jpg)

1. **Arcade flanks.** Glue and screw the battens inside. Epoxy and screw one hub outside each flank,
   with the flats of the hollow hub at the top and bottom. On the right, clamp the ball stud onto its
   spacer.
2. **Arcade box.** Screw the deck, the inner shelf and the screen crossbar between the flanks, then the
   10 mm panels onto the battens. Leave the back for later.
3. **Floor plate.** Glue and screw its two bars and its nose, and lay it on the ground. It must be there
   before the base.
4. **Base.** Screw both rails under the floor board and the four feet. Lower it over the plate.
5. **Left side, without its skin.** Glue the strips onto the lining, in two layers. Push the cable
   outlet in, screw the clip. Screw the lining to the floor board, from the hollow.
6. **Arcade in place, two people.** Stand it upside down on **53 mm** shims and slide its hub into the
   lining.
7. **Right side, without its skin.** Same work, with the hatch. Bring the lining over the solid hub,
   then screw it down.
8. **Shelves, stops and back.** Drill a 40 mm hole at the rear left of each shelf, for the
   cables. Screw them from the hollow of the sides, then the stop rail, both
   pads and the back.
9. **Cables.** Run them through the channel, the tube, the clip and the outlet. Flip the arcade slowly
   by hand while watching them move. Then screw the arcade back on and glue the channel cover.
10. **Skins and pins.** Screw the skins on, without glue. Drill the 13 mm pin holes **through
    everything, in one go**, once with the arcade stowed and once upright. Fit the flap and the
    brush seal.
11. **Doors.** Glue the top strip to the back, at the very top. Screw three hinges per door.
12. **Panel.** With the arcade upright and locked, screw the slides, fit the panel box, then the barrel
    bolt behind the button strip.
13. **Monitor, devices, then strut.** The strut comes last of all: with the pins in, pass it through the
    hatch, clip the upper ball, then the one on the hatch, and screw the hatch back.

**Fitting the monitor.** Lay it on a blanket and remove its stand. Put the crossbar on it, mark the four
holes, drill them at 5 mm. Screw the monitor to the crossbar, then the crossbar to its battens: it can be
set 2 cm higher or lower. Plug everything in, then do the settings **before closing the back**: automatic
input, and standby when the PC turns off. The monitor button is out of reach afterwards.

**Going from the PC to the console.** Both stay plugged in. Samsung says this monitor changes input by
itself ("Auto Source Switch+"), but users of similar models report failures. Try it with the back open, both
ways: turn the console on, then off. If it does not follow, put a small HDMI switch with a button on the
shelf: the PC and the console plug into it, and a single picture cable runs through the axle. Nothing changes
in the wood.

![The monitor from behind: the crossbar leaves the button and the sockets free](viewer/iter-0016/renders/ecran.jpg)

![Running the cables, arcade back removed](viewer/iter-0015/renders/montage-cables.jpg)

## Try it

**Open**: open the doors and fold them back, pull the plate out with your foot until it stops, remove
both pins, pull the marquee towards you then up. Put the pins back **before letting go**, then pull the
panel out.

**Stow**: push the panel in and let the barrel bolt drop, remove the pins, guide the arcade all the way
down, put the pins back, push the plate in, close.

| Measure | How | Expected |
|---|---|---|
| Force at the marquee, no strut | Luggage scale | 6 to 7 kgf empty, 10 kgf fitted out |
| The same, with the strut | Luggage scale | About 5 kgf |
| Cables | Twenty flips, then test everything | No bad contact, sleeve intact |
| What shows | Front photo, arcade open | No cable, no strut |
| Duration | Stopwatch, from closed to ready to play | 60 s at most (FP2.5) |
| Clearance | Shim between the arcade and the linings | 5 mm |

## Limits to respect

- **Two people** until the motion is familiar. Released halfway, the arcade falls back.
- **The strut pushes with 70 kgf.** Pins in before fitting or removing it, and never remove the monitor
  while it is in place: the arcade could move by itself.
- **Struts wear out.** If it weakens, the force climbs back towards 10 kgf: two people can still handle
  the arcade.
- **Never without the pins** during play: without them, pulling the marquee with 1 kgf is enough to
  bring it down. A child can do that. Never without the pins once stowed either, and never with the panel out while flipping.
- **Fingers**: hold the marquee, not the edges. Slip nothing under the flap.
- **Panel**: the slides carry 35 to 45 kg per pair, do not lean on it with your full weight.
- **Switch everything off** before closing. Leave 230 V wiring to a competent person.

## Change the prototype

Everything comes from `hardware/cad/wood-prototype/proto_model.py`: change a dimension, run `cables.py`,
`check.py`, then `build.py`, and the drawings, lists and 3D view follow. Model licence: CERN-OHL-P-2.0;
code: MIT.

For another monitor, change the `MON` dimensions: it must be 718 mm wide at most, and 46 mm deep to keep the
same crossbar. The version before the monitor was chosen is at
[step 0015](journal/0015-hidden-mechanism.md). The one with two struts and exposed cables is kept at
[step 0014](journal/0014-32-inch-wood-prototype.md).
