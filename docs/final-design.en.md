# Final version: screen, shelves, lifting aid

How to build the 32-inch arcade for real, with wood, a 3D printer and off-the-shelf hardware.
**No metal part to make.**

!!! warning "Proposal to validate"
    The screen and the shelves are checked on the [scale model](scale-model.md). The lifting aid is
    a calculation, not a test yet. Nothing is built: do not buy the struts before weighing the
    flipping part.

## Who makes what

| Function | To make in wood | To print | To buy |
|---|---|---|---|
| Axle | | Two bushings | Two M12 screws |
| Screen | Crossbar and battens | | Four M4 screws |
| Shelves | Two boards | | Wood screws |
| Lifting aid | | | Two gas struts and their screw-on brackets |
| Stops | Blocks | | Wood screws |
| Floor plate | Plywood plate and levers | Rollers | Screws used as pivots |
| Latch | | Latch and button | One spring |

## Holding the 32-inch screen

![The screen from behind, on its crossbar](viewer/iter-0013/renders/fixation-ecran.jpg)

A 32-inch monitor weighs about 6 kg without its stand and has four threaded holes at the back,
100 mm apart: the **VESA** mount. It screws onto a board.

1. **The crossbar**: a 734 × 200 × 18 mm plywood board between the two flanks. It also stiffens the
   arcade.
2. **The battens**, glued and screwed to the flanks: one behind the bar, one below, one above. The
   upper one matters as much as the lower one, because **the screen is stowed upside down**.
3. **The screws**: four M4 screws, from behind, through the bar. Their length depends on the
   monitor: 18 mm of wood, plus the thread depth given by the manufacturer.
4. **The frame**: a 10 mm panel, fitted from the front, hides the edge of the monitor.

To change the monitor: open the back, remove four screws, take the monitor out from the front.

**Choosing the monitor**: at most 728 mm wide, 100 × 100 VESA mount, removable stand. An IPS panel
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

- Two 794 × 200 × 18 mm boards, screwed through the sides and the back: they strengthen the cabinet.
- A device may stick out up to 240 mm, plugs included, if it stays more than 4 cm from the sides.
- A **USB hub** under the upper shelf, to plug in and charge the gamepads.
- Vents in the back, behind the devices. **Switch everything off before closing.**
- Leave the space under the lower shelf empty: the marquee passes there.

The mini PC therefore leaves the flipping part: about 2.5 kg less to lift. Its cables to the screen
run near the axle, where they move the least.

## The lifting aid

![Position of the struts and force at the handle](viewer/iter-0013/renders/aide-levage.en.svg)

**Two gas struts**, like those of a car tailgate or a storage bed. They screw onto the wood with
their brackets.

| | No help | With two struts |
|---|---|---|
| Highest force at the handle | 113 N, about 11 kg | **44 N, about 4.5 kg** |
| Arcade upright | Barely stays up by itself | Firmly stays up by itself |
| Arcade stowed | Stays down | Stays down |

- **Strut**: 250 N, 585 mm extended, 250 mm stroke. One per side.
- **On the arcade**: ball stud 110 mm above the axle.
- **On the cabinet**: ball stud 450 mm below the axle and 120 mm in front.
- Placed this way, the strut passes 23 mm from the axle screw and never touches it.
- The calculation is in `hardware/cad/lift-assist/lift_assist.py`: weighed masses go there.

### What this changes in the sides
A strut needs about 22 mm between the arcade and the cabinet side. With this gap, **the hollow
double side is no longer needed**: a single 18 mm board is enough, and the strut, the blocks, the
plate lever and the cables are fixed flat on it, with nothing to hollow out. The cabinet would be
85 cm wide instead of 83.

### Precautions
- Weigh the flipping part, then choose the force: a strut that is too strong would raise the arcade
  by itself.
- A strut wears out. Without it, the force goes back to 11 kg: two people must still be able to
  move the arcade.
- Block the arcade before removing a strut.
- A 22 mm gap can pinch a finger: plan a soft seal at the front.

## To decide
Whether to adopt these single-board sides with a 22 mm gap and two struts. If so, the final mechanism
and the wooden prototype will be redrawn this way.
