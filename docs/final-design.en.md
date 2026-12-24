# Final version: screen, shelves, lifting aid

How to build the 32-inch arcade for real, with wood, a 3D printer and off-the-shelf hardware.
**No metal part to make.**

!!! warning "Calculated, not built yet"
    These solutions are drawn in detail in the [wooden prototype](wood-prototype.md), to be built first.
    Do not buy the strut before weighing the flipping part.

## Who makes what

| Function | To make in wood | To print | To buy |
|---|---|---|---|
| Axle | | A hollow hub for the cables, a disc | Wood screws |
| Screen | Crossbar and battens | | Four M4 screws |
| Shelves | Two boards | | Wood screws |
| Cabinet sides | Two panels on strips | | Wood screws |
| Lifting aid | | One nut cap | One gas strut, two M8 screws |
| Cables | A channel in the flank | Cover and outlet | Clip, braided sleeve |
| Stops | Rail and pads | | Wood screws, felt |
| Floor plate | Plywood plate and levers, shown by [scale model 0013](journal/0013-32-inch-scale-model.md) | Rollers | Screws used as pivots |
| Hidden lock | | Forks, housings, sliders | Two M12 screws, two springs |
| Panel | Box, 3 mm cheeks and bottom | Latch, spacers | Slides, one M8 screw, one spring |
| Doors | | Keeper, rings, key | Two M5 screws, two magnets |

## Holding the 32-inch screen

![The screen from behind, on its crossbar](viewer/iter-0016/renders/ecran.jpg)

The chosen monitor, a Samsung S32FG506EU, weighs 3.6 kg without its stand and has four threaded holes at the back,
100 mm apart: the **VESA** mount. It screws onto a board.

1. **The crossbar**: a 724 × 200 × 18 mm plywood board between the two flanks. It also stiffens the
   arcade.
2. **The battens**, glued and screwed to the flanks: one behind the bar, one below, one above. The
   upper one matters as much as the lower one, because **the screen is stowed upside down**.
3. **The screws**: four M4 screws, from behind, through the bar. Their length depends on the
   monitor: 18 mm of wood, plus the thread depth given by the manufacturer.
4. **The frame**: a 10 mm panel, fitted from the front, hides the edge of the monitor.

To change the monitor: open the back, remove four screws, take the monitor out from the front.

**For another monitor**: at most 718 mm wide, 100 × 100 VESA mount, removable stand. An IPS panel
keeps its colours seen from above or below, so for an adult and for a child. **Buy it before cutting
the wood**: its thickness sets the position of the battens.

## The shelves

![Stowed arcade, section view: the shelves fit in front of the screen](viewer/iter-0013/renders/etageres-rangees.jpg)

Once stowed, the arcade fills almost the whole cabinet. But the screen then faces the back and leaves
a hollow that nothing crosses during the movement. The shelves sit in this hollow.

| | Top of the board | Free height | Depth |
|---|---|---|---|
| Upper shelf | 518 mm from the floor | 147 mm | 200 mm |
| Lower shelf | 343 mm from the floor | 157 mm | 200 mm |

- Two 770 × 200 × 18 mm boards, screwed through the sides and the back: they strengthen the cabinet.
- A device may stick out up to 240 mm, plugs included, if it stays more than 4 cm from the sides.
- A **USB hub** under the upper shelf, to plug in and charge the gamepads.
- Vents in the back, behind the devices. **Switch everything off before closing.**
- Leave the space under the lower shelf empty: the marquee passes there.

The mini PC therefore leaves the flipping part: about 2.5 kg less to lift. Its cables to the screen
run through the axle, where they move the least.

## The sides hide everything

![The strut inside the right side, halfway, skin removed](viewer/iter-0018/renders/verin-mi-course.jpg)

Once the arcade is open, no cable and no strut may show. Each side of the cabinet is therefore a 40 mm
sandwich: a lining, strips, a skin. The mechanism lives in the 20 mm hollow.

- **On the left, the cables.** The axle is an 80 mm printed tube. The cables run through it and swing in
  the hollow during the flip. At the tightest they turn with a 6 cm radius.
- **On the right, the lifting aid.** A single short gas strut, screwed to the printed disc that serves as the
  axle. It never comes out of the cabinet: no slot, no flap, nothing that moves on top.

## The lifting aid

| | No help | With the strut |
|---|---|---|
| Highest force at the marquee | 97 N, about 10 kgf | **64 N, about 6.5 kgf** |
| Arcade upright | Stays up by itself | Stays up by itself, but a pull of less than 2 kgf brings it down: the panel, once out, locks it |
| Arcade stowed | Stays down | Stays down, held by the doors |

- **Strut**: 800 N, 80 mm stroke, 245 mm between eyes, tube 18 mm at most, flat ends with holes.
- **On the arcade**: M8 screw 25 mm behind the axle and 17 mm above it.
- **On the cabinet**: M8 screw 185 mm in front of the axle and 107 mm below it.
- Closer to the axle, the strut helps a little less: 1.2 kgf more by hand, for a top that does not move.
- The full calculation is in `hardware/cad/wood-prototype/check.py`: weighed masses go there. The first
  one, with two struts, stays in `hardware/cad/lift-assist/`.

### Precautions
- Weigh the flipping part, then choose the force: a strut that is too strong would raise the arcade by
  itself.
- Panel out before fitting or removing the strut: the arcade is then locked. It pushes with 80 kgf.
- A strut wears out. Without it, the force goes back to 10 kgf: two people must still be able to move the
  arcade.

## Locking

![The hidden lock, panel out](viewer/iter-0017/renders/verrou-bloque.jpg)

The panel drives two bolts hidden in the arcade: it releases them on its way out and pulls them back on its way
in. The sides of the cabinet have no hole and no handle. The doors lock by themselves and open with a magnetic
key. Details are in the [wooden prototype](wood-prototype.md#the-hidden-lock).

## Still to decide
- The marquee: a fixed light-up logo, or an animated display.
