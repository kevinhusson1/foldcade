# Kinematic schematic

!!! warning "Concept being validated"
    This schematic validates the **principle** of concept C2 before any new 3D. Side view
    only, estimated masses, ideal balancing. Do not build from this schematic.

<iframe src="../viewer/iter-0006/index.html?lang=en" title="FoldCade kinematic schematic, iteration 0006" loading="lazy" style="width:100%; height:780px; border:1px solid rgba(0,0,0,.15); border-radius:6px"></iframe>

[Open the schematic full screen](viewer/iter-0006/index.html){ target="_blank" } ·
iteration 0006 · [logbook entry](journal/0006-split-module.md)

## Concept C2

A full arcade cabinet, like the reference Kickstarter project, that stows inside a low
cabinet. The **arcade module** (screen, marquee, control panel, PC) rotates 180° around a
**central axis** and stows upside down inside the cabinet, **through the front**: nothing
goes behind, the cabinet stays against the wall.

| Element | Principle |
|---|---|
| Axis | At mid inner depth, 905 mm high. In arcade mode, the underside of the module's plate is 45 mm below the axis. |
| Cabinet top | Once flipped, the module's plate becomes the cabinet top, at 950 mm. |
| Doors | Open during the flip, closed in both modes. Above the doors, the front band is the control panel (arcade mode) or the back of the module (furniture mode). |
| Module split | **Rear half for the screen, front half for the control panel** (225 mm each). The bottom of the screen sits right above the axis. |
| Control panel | A drawer over the **full depth** of the module: the front half carries the controls, the rear half in solid wood is hidden under the screen. It slides out 220 mm, the depth of the zone under the screen, on self-locking rails (lock-in and lock-out slides, indexing plunger against play). Out, it stays guided over half its length and gives 445 mm in front of the screen. |
| Axis and drawer | The axis falls at drawer height: it is carried by stub axles in the module's sides, and the drawer passes between them. |
| Electronics | Screen, panel and PC are in the module: only the mains cable goes through the axis. |
| Balancing | Gas struts or springs at the axis keep the operating force under 100 N. |
| Stabiliser | A floor-level plate slides out under the panel at the end of the flip and stays behind its edge: see the [digital model](model.md#why-the-plate-does-not-get-in-the-way). |

Starting values: cabinet **950 × 500 mm** (height × depth), arcade **1,717 mm**, panel at
**950 mm**, screen centre at **1,376 mm**, 27" screen tilted 12°, estimated mass **70 kg**
of which 38 kg for the module. **564 mm** must be free in front of the cabinet during
the move.

## Locking the high position

Upright, the module is unstable: its centre of gravity is just behind the axis, and
**4 kg placed on the edge of the pulled-out panel is enough to flip it** forward. With
750 N at the edge, the front lock must take about **1,550 N**. Loads must go through rated
locks, never through the axis alone.

In side view, a fixed stop under the plate lies in the area swept by the module at the
end of the flip. Stops and locks must therefore **retract**, or sit **between the module's
side and the cabinet's side**, on lugs that do not pass in front of them again.

| Option | Principle | To check |
|---|---|---|
| Automatic latches | A spring latch on each side snaps onto a lug of the module when it arrives upright; each takes the full load; deliberate two-step release. | Lug size (shear), lever access |
| Drawer-driven lock | Pulling the panel out pushes a bar into the cabinet: in play position the module is locked once more. The panel only comes out when the latches are engaged. | Bar travel, play |
| Indexing at the axis | A disc fixed to the axis, with a spring plunger dropping into a notch at 0° and 180°. | Load on the plunger |
| Visible indicator | Red or green mark near the lever: you can see whether the cabinet is locked. | Readability |

The study will keep a combination with **at least two independent locks** in arcade mode
(FP2.8).

## How to use it

- **Open**, **Stow** and **Loop** play the sequence E0 to E4; the slider stops anywhere.
- **Intermediate positions** shows the module every 30°, **Paths** the travel of the
  marquee and of the panel edge, and the swept circle as a dashed line.
- **Parameters**: 15 dimensions and settings, including the screen / panel split; the
  drawing and the 19 checks follow.
  Green means lock engaged, red lock open. The triangle marks the rear stop, point G
  the module's centre of gravity.

## Renders of iteration 0006

| | |
|---|---|
| ![E0 closed cabinet](viewer/iter-0006/renders/e0-meuble-ferme.png) | ![E2 flipping](viewer/iter-0006/renders/e2-retournement.png) |
| ![E3 arcade](viewer/iter-0006/renders/e3-borne.png) | ![E4 panel out](viewer/iter-0006/renders/e4-pupitre-sorti.png) |

![Envelope swept during the flip](viewer/iter-0006/renders/enveloppe-bascule.png)

The renders carry the French captions of the schematic; switch it to EN for English.

## Iterations

| Iteration | Date | Type | Content | Logbook |
|---|---|---|---|---|
| [0006](viewer/iter-0006/index.html) | 2026-11-24 | 2D schematic | Module half screen, half panel; full-depth drawer | [0006](journal/0006-split-module.md) |
| [0005](viewer/iter-0005/index.html) | 2026-11-24 | 2D schematic | Concept C2: forward flip, drawer panel in the module | [0005](journal/0005-flip-schematic.md) |

The previous concept (C1, rising head) stays viewable in the [digital model](model.md),
iteration 0004.

## Limits

- Side view: width, sides and lateral position of the locks not covered.
- Estimated masses, balancing assumed ideal (it follows the weight exactly).
- Eye height at 93.3% of stature (5th percentile woman 1,530 mm, 95th percentile man
  1,880 mm), to verify.
- Static stability in the side plane only; no strength calculation.
