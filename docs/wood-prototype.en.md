# Wooden prototype, 32 inches

The full-size arcade, built with boards, screws, about twenty small printed parts and off-the-shelf
hardware. **No metal part to make.** Once the arcade is open, neither the cables, nor the strut, nor the
locks, nor the slides show.

!!! warning "Checked by calculation, not built yet"
    All 34 checks pass on the model, but no prototype exists yet. Try it first **empty and without the
    strut**, with two people, and no child or pet nearby. Read the [safety](safety.md) page too.

![The cabinet opens, the arcade flips, then the panel slides out](viewer/iter-0018/renders/sequence.gif)

<iframe src="../viewer/iter-0018/index.html?lang=en" title="FoldCade wooden prototype, iteration 0018" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Open the 3D view full screen](viewer/iter-0018/index.html){ target="_blank" }: the **Right side**,
**Left side**, **Monitor, from behind** and **Hidden lock** buttons remove panels, **Assembly** shows the 14 steps, the **Cut list** tab
locates each board.

| | |
|---|---|
| Closed cabinet | 850 × 950 × 500 mm (width × height × depth) |
| Open arcade | 1697 mm high, controls at 927 mm |
| Room for the doors | 42 cm on each side |
| Weight, empty | About 51 kg |
| Flipping part | 20 kg empty, 28 kg with monitor and speakers |
| Force to lift it | About 6.5 kgf with the strut, 10 kgf without |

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

![The strut during the flip, skin removed](viewer/iter-0018/renders/verin.gif)

The axle is an 80 mm **printed disc** that turns in a round hole of the lining. A **single short gas strut**
is screwed to it with an M8 screw, 30 mm from the centre. It never comes out of the cabinet, even during the
flip: nothing opens and nothing moves on top.

### And on top

![The top of the right side, during the flip](viewer/iter-0018/renders/rotation-droite.jpg)

A 3 mm **strip**, glued between lining and skin, closes the top of the right side. A brown 5 mm **brush
seal**, at the top of both linings, closes the gap around the arcade. On the left, a printed cover closes the
whole cable channel; during the flip, only the edge of the hollow hub rises by 9 mm, then goes away. Painted
to match the wood, it is hardly noticeable.

## The hidden lock

![Panel in: the orange fork holds the screw back](viewer/iter-0017/renders/verrou-libre.jpg)

![Panel out: the spring has pushed the screw into the side of the cabinet](viewer/iter-0017/renders/verrou-bloque.jpg)

Nothing to push in, nothing to lose. **The panel locks the arcade.**

- **You pull the panel out**: on each side, a spring pushes an M12 screw through the flank and into the side
  of the cabinet. The arcade is locked after 4 cm of travel.
- **You push it fully in**: a printed fork, screwed to the panel, pulls both screws back. The arcade can flip.
- **The screws carry the load**, not the plastic: they hold 75 kg leaning on the edge of the panel.
- **From outside**, no hole: the drilling stops inside the thickness of the side.

!!! warning "With the panel in, the arcade is not locked"
    Upright, a pull of less than 2 kgf on the marquee is then enough to bring it down. Pull the panel out as soon as the
    arcade is upright, and do not leave it standing with the panel in.

### The panel latch

The orange knob, in the middle of the strip below the screen, releases the panel. It also holds the panel in
while the arcade flips.

### The slides

![The panel out, seen from the side: the slides are hidden](viewer/iter-0017/renders/cote.jpg)

A 3 mm **cheek** is glued to each side of the panel. It comes out with it and covers the slide. A 10 mm brush
seal closes the slot, seen from above, and a 3 mm bottom hides the wires, seen from below. A 2 mm felt strip,
at the front edge of the flanks, closes the gap of the cheek. If you crouch, you can still see the lower edge
of the slides.

### The doors

Two small steel screws are hidden in the bottom edge of the doors, near the middle. With the doors closed,
they drop into a keeper screwed to the base. To open, slide a **key** holding two magnets up in front of the
doors: it lifts the screws through the wood. Nothing shows, and a child cannot open the doors without the key.

## Drawings and files

| File, in the repository | Use |
|---|---|
| `hardware/cutting-plans/wood-prototype/foldcade-wood-prototype-plans.en.pdf` | **Print it for the workshop**: 17 dimensioned pages, including one full-size template |
| `hardware/cutting-plans/wood-prototype/cut-list.en.csv` | Cut list, for the store's panel saw |
| `hardware/cutting-plans/wood-prototype/hardware-list.en.csv` | Hardware list |
| `hardware/3d-prints/wood-prototype/` | Bambu Lab A1 project and STL of the printed parts |
| `hardware/cad/wood-prototype/foldcade-wood-prototype.step` | The assembly for FreeCAD, Fusion or SolidCraft |

![Hidden lock, panel latch and door latches](viewer/iter-0018/plans/plan-13.en.svg)

![Cables and strut inside the sides](viewer/iter-0018/plans/plan-14.en.svg)

![Cutting plan](viewer/iter-0018/plans/plan-02.en.svg)

## Buy

**The monitor first**: the Samsung Odyssey G5 **S32FG506EU** (reference LS32FG506EUXEN), flat, around
€270 in late 2026. Check the reference: other Odyssey G5 models are curved.

!!! warning "Measure it before cutting any wood"
    Its width, height and depth come from the retailer's sheet. The position of the mount, the sockets and
    the button is measured on a photo, within 5 mm. Page 10 of the drawings lists the dimensions to check.

**Wood.** Poplar plywood in 2500 × 1220 sheets: two of 10 mm, well filled, and one of 18 mm. You also
need one 724 × 437 board in 18 mm, and a small 800 × 300 panel in 3 mm. Two 2 m lengths of 20 × 20 batten.

**Hardware.**

| Qty | Item |
|---|---|
| 1 | 800 N gas strut, 80 mm stroke, 245 mm between eyes extended, 8 mm rod, tube 18 mm at most, **flat ends with 8.2 mm holes** (eyelets) |
| 2 | M8 hex screw, one 50 mm and one 20 mm long, each with a nut, a washer and an M8 tee nut |
| 2 | M12 × 60 hex screw, 8.8 steel: the bolts of the lock |
| 3 | Soft spring: two Ø 13 to 16, 45 mm long, one Ø 8 to 10, 35 mm long. An assortment box will do |
| 1 | M8 × 60 hex screw: the panel latch |
| 2 | M5 × 20 hex screw in zinc-plated steel, **not stainless**: the door latches |
| 2 | Round 20 × 10 mm neodymium magnet: the key |
| 6 | 60 mm flat hinge **opening to 270°** |
| 1 | Pair of 300 mm ball-bearing slides, 12.7 mm thick, **45 mm high**, full extension |
| 1 | Cable clip, 14 mm braided sleeve (1 m), brown self-adhesive brush seal, 5 mm (1 m) and 10 mm (0.5 m) |
| 4 | M4 screws and 1 mm washers for the monitor, often 25 to 30 mm |
| 4 | Small 20 × 20 angle bracket; 2 cupboard magnets; 2 and 3 mm felt pads, including two 9 × 63 strips in 2 mm |
| | 120 4 × 50 wood screws, 140 4 × 25, 26 4 × 16, 8 4 × 20, 4 3 × 12; wood glue; epoxy for the hubs |

!!! tip "Do not buy the strut yet"
    Its force depends on the real weight. Build, fit everything, then measure the force at the marquee
    with a luggage scale. If it is far from 10 kgf, the strut must be recalculated. The planned model
    exists, for example in the
    [Buisard catalogue](https://www.buisard-distribution.fr/img/cms/BROCHURE%20VERINS%20BD.pdf) (in French),
    reference 787189. Check the tube diameter: the catalogue does not give it.

For the hinges, fold one fully in the store and check that it opens to 270°.

**To print** in PETG, 10 h 25 and 347 g, on two plates:

1. the hollow hub and the axle disc, the channel cover, the cable outlet, the nut cap, the drilling jig;
2. for each lock, a fork, a housing and a slider; two slide spacers; the panel latch, its guide and its knob;
   for the doors, the keeper, two rings, the key and a drilling guide.

Paint the cover, the flange of the hollow hub, the cap and the keeper to match the wood.

**Tools.** Jigsaw, drill-driver, clamps, square, file, sandpaper. 8, 10 and 13 mm bits, 70 and 80 mm hole
saws (or the jigsaw, carefully), a countersink.

## Cut and drill

1. Have the large rectangles cut at the store. Every cross panel of the arcade is **724 mm** wide: ask
   for them on the same setting. The strips are 60, 40, 30, 25 and 22 mm wide.
2. Mark one flank with the nine points of the drawing, cut it with the jigsaw, and use it as a template
   for the other.
3. On both linings and both flanks, mark **a line 45 mm from the edge**: the top for the linings, the
   bottom for the flanks. The axle and the bolt sit on it. The printed jig hooks onto that edge and
   gives the pilot holes, 185 mm apart.
4. **Linings**: an 80 mm hole in each, the same on the left and on the right. Print the hubs first and adjust
   the holes to them: they must turn freely, without play.
5. **Cable channel**: stick the template of page 17, printed at 100%, on the left flank. It is the only curved
   cut. Round the edges.
6. **Bolt hole**: 13 mm, in both flanks only. Do **not** drill the linings yet.
7. **Doors**: a 10 mm hole, 30 mm deep, in the bottom edge, with the printed guide. Try it in an offcut first,
   with the M5 screw and the magnetic key.

## Assemble

![The left side: lining, strips and cable outlet](viewer/iter-0015/renders/montage-cote.jpg)

1. **Arcade flanks.** Glue and screw the battens inside. Epoxy and screw one hub outside each flank,
   the tube on the left, flats at the top and bottom, the disc on the right. A nail in its centre sets it in
   place. Hammer the tee nut of the strut into the inner face of the right flank.
2. **Arcade box.** Screw the deck, the inner shelf and the screen crossbar between the flanks, then the
   10 mm panels onto the battens. Leave the back for later.
3. **Floor plate.** Glue and screw its two bars and the two pieces of its nose, and lay it on the ground. It must be there
   before the base.
4. **Base.** Screw both rails under the floor board, the four feet, and the door keeper at the front, in the
   middle. Lower it over the plate.
5. **Left side, without its skin.** Glue the strips onto the lining, in two layers. Push the cable
   outlet in, screw the clip. Screw the lining to the floor board, from the hollow.
6. **Arcade in place, two people.** Stand it upside down on **53 mm** shims and slide its hub into the
   lining.
7. **Right side, without its skin.** Same work, with the 3 mm strip on top. Bring the lining over the
   disc, then screw it down.
8. **Shelves, stops and back.** Drill a 40 mm hole at the rear left of each shelf, for the
   cables. Screw them from the hollow of the sides, then the stop rail, both
   pads and the back.
9. **Cables.** Run them through the channel, the tube, the clip and the outlet. Flip the arcade slowly
   by hand while watching them move. Then screw the arcade back on and glue the channel cover.
10. **Left skin.** Screw it on, without glue, and fit the brush seal to the top of both linings. **Leave the
    right side open**: the strut goes in there.
11. **Left door.** In both doors, slide the M5 screw into its hole, head up, and glue the ring. Glue the top
    strips to the back, at the very top. Screw the three hinges of the left door.
12. **Bolts.** With the arcade upright, resting against its stop, one person holds it. From inside, pass the
    13 mm drill through the hole of the flank and drill the lining. **Mark it with tape at 40 mm**: the drill
    stops in the strip, never in the skin. Fit the screw, the slider, the spring and the housing. With no
    panel, the arcade then locks by itself.
13. **Panel.** Screw the slides at the rear, through their spacer. Assemble the box, the cheeks, the bottom
    and both forks. Fit it, then the latch behind the button strip. Push it in slowly: both screws must move
    back together.
14. **Monitor and devices.** Fit them, then weigh the effort at the marquee, to choose the strut.
15. **Strut, right skin, right door.** Arcade upright, **panel out**. Screw the top of the strut to the disc:
    screw head, eyelet, nut, washer. With the strut extended, mark its lower hole on the lining, drill at
    10 mm, 1 mm closer to the axle, and screw it the same way. At each end, tighten the nut against the wood
    and let the eyelet turn freely. With a ruler laid across the strips, check that nothing sticks out. If
    it is too tight, slip a 1 mm cardboard between the strips and the skin. Then screw the right skin and the
    right door.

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

![The panel: cheeks, bottom, forks and bolts](viewer/iter-0017/renders/montage-pupitre.jpg)

![Running the cables, arcade back removed](viewer/iter-0015/renders/montage-cables.jpg)

## Try it

**Open**: slide the magnetic key up in front of the bottom of the doors and pull them by their bottom edge.
Fold them back, pull the plate out with your foot until it stops, pull the marquee towards you then up.
**Without letting go**, lift the orange knob and pull the panel out until it clicks. Tug the marquee gently:
it must not move.

**Stow**: with one hand on the marquee, lift the orange knob and push the panel fully in, until it clicks.
Guide the arcade all the way down, push the plate in, close the doors: they lock by themselves.

| Measure | How | Expected |
|---|---|---|
| Force at the marquee, no strut | Luggage scale | 6 to 7 kgf empty, 10 kgf fitted out |
| The same, with the strut | Luggage scale | About 6.5 kgf |
| Cables | Twenty flips, then test everything | No bad contact, sleeve intact |
| Bolts | Pull the panel out twenty times, then tug the marquee | Two clicks every time, no movement |
| Force to push the panel in | Luggage scale | 2 kgf at most over the last centimetres |
| Door key | Open twenty times | Both screws lift every time |
| What shows | Photos from the front, the side and above, arcade open | No cable, no strut, no bolt, no slide |
| Duration | Stopwatch, from closed to ready to play | 60 s at most (FP2.5) |
| Clearance | Shim between the arcade and the linings | 5 mm |

## Limits to respect

- **Two people** until the motion is familiar. Released halfway, the arcade falls back.
- **The strut pushes with 80 kgf.** Panel out before fitting or removing it, and never remove the monitor
  while it is in place: the arcade could move by itself.
- **Struts wear out.** If it weakens, the force climbs back towards 10 kgf: two people can still handle
  the arcade.
- **Never upright with the panel in**: the arcade is not locked, and pulling the marquee with less than 2 kgf is enough
  to bring it down. A child can do that.
- **Once stowed, only the doors hold it.** Keep them closed and keep the magnetic key out of reach, away from
  bank cards and pacemakers. To move the cabinet, add a strap.
- **Fingers**: hold the marquee, not the edges.
- **Panel**: the slides carry 35 to 45 kg per pair, do not lean on it with your full weight.
- **Switch everything off** before closing. Leave 230 V wiring to a competent person.

## Change the prototype

Everything comes from `hardware/cad/wood-prototype/proto_model.py`: change a dimension, run `cables.py`,
`check.py`, then `build.py`, and the drawings, lists and 3D view follow. Model licence: CERN-OHL-P-2.0;
code: MIT.

For another monitor, change the `MON` dimensions: it must be 718 mm wide at most, and 46 mm deep to keep the
same crossbar. The version with a flap on top is at
[step 0017](journal/0017-hidden-lock.md), the one with two hand pins at [step 0016](journal/0016-samsung-monitor.md), the one
before the monitor was chosen at [step 0015](journal/0015-hidden-mechanism.md). The one with two struts and exposed cables is kept at
[step 0014](journal/0014-32-inch-wood-prototype.md).
