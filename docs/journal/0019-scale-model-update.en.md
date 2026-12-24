# 0019 — The scale model, up to date

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Ready to print, checked by calculation; nothing printed yet |

## Goal
The owner wants to start printing the scale model. The AI warned them: the file dated from step 0013. It still
showed the orange locking button on the side, dropped since then. The owner's answer: "yes, bring the scale model
up to date with the latest version".

## Before, after

![Step 0013 on the left, step 0019 on the right](../viewer/iter-0019/renders/avant-apres.jpg)

| | Step 0013 | Step 0019 |
|---|---|---|
| Dimensions | Sketch C | Those of wooden prototype 0018 |
| Sides | Solid, with levers and latches | A lining, a 4 mm hollow, a clip-on skin |
| Axle | Two crank journals | A solid disc on the right, a hollow hub on the left |
| Locking | One latch, two detents and two studs | Two hidden bolts pushed by the panel |
| Panel | Held by a detent | Held by the orange knob |
| Floor plate | Pushed by two levers | Pulled by hand |
| Doors | Two catches glued to their backs | A keeper under their edge, nothing on the backs |
| Stops | Two pins in grooves | The cabinet back |
| Parts | 58 | 51 |

## The right side

![The dummy strut during the flip](../viewer/iter-0019/renders/verin.gif)

The strut slides like the real one, but it does not push: it shows its place and its travel.

## The left side

![The wire in the hollow hub, skin removed](../viewer/iter-0019/renders/cote-gauche.jpg)

A 1.5 mm wire runs from the screen to the shelf through the hollow hub, like the cables of the real arcade.

## The orange knob

![The latch from behind](../viewer/iter-0019/renders/loquet.jpg)

It works: it lifts a bolt that holds the panel, both in and out. Two flexible blades, printed with it, bring it back down.

## Decisions

| ID | Decision | Origin | Status |
|---|---|---|---|
| D60 | The 1:5 scale model follows the wooden prototype: same dimensions, same hidden mechanism. | Owner | In force |
| D61 | At this scale some parts are simplified: dummy strut, bolts without springs placed in front of the axle, flexible keeper instead of the magnetic key. | AI | Suggested |

## Findings
1. **31 checks out of 31.** Three are new: 56 dimensions compared with the prototype, the route of a 1.5 mm wire at
   three angles, and the dummy strut staying inside the side.
2. **The first run left six failing.** Two were real defects: a post blocked the wire, and the latch could not reach its
   place. They are fixed. The others came from the settings of the checks.
3. **The latch showed through a 0.6 mm slit** under the button strip. The strip now reaches a little lower.
4. **Printing**: 10 plates, 22.7 h and 865 g, plus the test plate (1 h 11, 18 g). No supports.

## What is not certain
- The fits: only the test plate will tell whether they suit the owner's printer.
- The blades of the latch and of the keeper: their force is calculated, not tried.
- In the 1 mm gap around the arcade, the edge of the hubs can be glimpsed. They are therefore charcoal, like the arcade.
- With the panel out, the latch notch shows in the controls top. The prototype has the same one, 13 mm wide.

## Files produced or changed
- `docs/viewer/iter-0019/` (new), `hardware/cad/scale-model-1-5/`, `hardware/3d-prints/scale-model-1-5/`.
- `docs/scale-model.*`, `docs/final-design.*`, `docs/decisions.*`, `docs/evolution.*`, `docs/model.*`.
- The previous scale model stays in [`iter-0013`](https://github.com/kevinhusson1/foldcade/tree/iter-0013), print files
  included.

## Next step
Print plate 0, try the five points of the [guide](../scale-model.md#tune-the-fits-with-the-test-plate), and note what is
tight or loose. Film this first print.
