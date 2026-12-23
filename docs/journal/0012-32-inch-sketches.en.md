# 0012 — Sketches of the 32-inch arcade

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Done: sketch C chosen |

## Goal
Rework the arcade itself, not its mechanism: a larger and lower screen, sound above the screen,
more comfortable controls. Choose the outline from sketches before designing.

## Requests from the owner

| ID | Request | Reason |
|---|---|---|
| D30 | Design everything around a 32-inch screen. | A larger picture. |
| D31 | Speakers and LED marquee above the screen, in a top part that comes further forward. | Sound and light come from the top of the arcade. |
| D32 | Lower the screen. | Too high for children, especially when tilted. |
| D33 | Below the screen: power button, reset, volume knob. | Within reach. |
| D34 | Slope the controls slightly. | Comfort. |
| D35 | Validate sketches before designing. | Make sure of the type of arcade wanted. |

## What was done
Three outlines, calculated and drawn, with the same mechanism: [interactive sketches](../viewer/iter-0012/index.html)
that can be turned, closed and opened.

![The three sketches (captions in French)](../viewer/iter-0012/renders/comparaison.jpg)

| | Step 0010 | A. Classic | B. Family | **C. Deep marquee** |
|---|---|---|---|---|
| Height in play | 1,717 mm | 1,690 mm | 1,613 mm | **1,697 mm** |
| Screen centre | 1,376 mm | 1,282 mm | 1,207 mm | **1,267 mm** |
| Panel, at the front | 950 mm | 927 mm | 877 mm | **927 mm** |
| A 1.28 m child looks up by | 18° | 10° | 3° | **8°** |
| A 1.75 m adult looks down by | 20° | 26° | 31° | **27°** |
| Speakers | Below the screen | Under the marquee | Facing the players | **Under the marquee, larger** |

![Below the screen, sloped panel, stowed arcade (captions in French)](../viewer/iter-0012/renders/details.jpg)

## Decisions

| ID | Decision | Reason |
|---|---|---|
| D36 | **Sketch C.** The AI advised B, lower for children. | The sound stays in the screen area instead of spreading into the room: more immersion. |
| D37 | Keep a [register of decisions](../decisions.md) and changes of mind, and keep every 3D view in the repository. | Traceability, and showing on video how an AI helped create this cabinet. |

Sketches A and B are kept on the same page.

## Findings
1. **The marquee fits in the cabinet.** Once flipped, it sits at the back, in space that was empty
   until now. 24 mm remain above the floor during the movement.
2. **Screen tilt is mostly a problem when the screen is above eye level.** Lowering it solves
   this; the tilt also goes from 12° to 10°.
3. **A 1.88 m adult still sees the top of the picture** under the marquee, but only just.
4. **Controls sloped by 6°.** From 8°, the joysticks touch the board below. The cabinet top stays
   flat.
5. **Width.** The 32-inch screens we looked up are 71 to 73 cm wide. The cabinet grows to 83 cm,
   beyond the 80 cm of the specification, whose limit is raised to 85 cm.
6. **Weight.** The flipping part would go from about 25 to 30 kg, and the force at the marquee from
   82 to 107 N, just above the 100 N limit (FP2.6).
7. **The panel remains high for the youngest.** A step of about 15 cm will help them.
8. **A 15-litre compact PC no longer fits behind the screen.** A mini PC does.

## Effect on earlier steps
The scale model (0009) and the wooden prototype drawings (0010) are for 27 inches: **do not build
them as they are.** They remain available through their tags.

## Files produced or changed
- `docs/viewer/iter-0012/`, `docs/decisions.*` (new).
- `docs/specification.*` (version 0.2), `docs/evolution.*`, `docs/wood-prototype.*`,
  `docs/scale-model.*`, `docs/index.*`, `docs/journal/index.*`, `README*.md`, `mkdocs.yml`,
  `CHANGELOG.md`.

## Open questions
- LED marquee: a fixed light-up logo, or an animated display?
- Keep the two suggested USB ports below the screen?

## Next step
Redo the printable 1:5 scale model from sketch C, with shelves in the lower cabinet (D38), the
screen mounting, and a lifting aid with no metal part to make (D39).
