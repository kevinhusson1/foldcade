# 0009 — Full-height doors

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Done digitally; printing to do |

## Goal
Hide the top of the closed cabinet too. In iteration 0008 the doors stopped 9 cm below the top
and left the back of the module visible.

## Requests from the owner

| ID | Request | Reason |
|---|---|---|
| D24 | The doors cover the full height of the cabinet. | The top of the stowed arcade looked ungainly. |
| D25 | One-piece doors, rather than doors plus a matching band. | No line on the closed front. |

## The choice to make
In play, the panel comes out through the top 9 cm, where the doors now pass: they can no longer
be closed while playing. Two fronts were mocked up and shown to the owner.

| | A. One-piece doors (**chosen**) | B. Doors plus a band fixed to the module |
|---|---|---|
| Closed cabinet | No line | One line 9 cm from the top |
| In play | Doors folded against the sides, inside visible | Doors closed |
| Hinges | 270°, at the cabinet corner | Ordinary |
| Room needed | 39 cm free on each side | None |

![Both fronts, closed and in play](../viewer/iter-0009/facade-options/comparaison.jpg)

Both 3D sketches are kept: [front A](../viewer/iter-0009/facade-options/a-portes-une-piece/index.html)
and [front B](../viewer/iter-0009/facade-options/b-bandeau-assorti/index.html), set aside because of
its horizontal line. Only their front is up to date; the rest comes from iteration 0008.

## What was done
- One-piece doors, growing from 163 to 182 mm, level with the cabinet top (908 mm real).
- Hinge axis moved to the outer front corner. The doors swing **270°** and lie 0.3 mm from the
  sides.
- **Top strip** glued to the back of each door: it closes the slot between the front and the
  cabinet top.
- Separate door catch, so the doors print flat with no supports.
- [3D view](../viewer/iter-0009/index.html), print files, guide and checks redone. Iteration
  [0008](../viewer/iter-0008/index.html) stays viewable.

![Full sequence, full-height doors](../viewer/iter-0009/renders/sequence.gif)

| Closed | Doors opening |
|---|---|
| ![Closed cabinet](../viewer/iter-0009/renders/meuble.jpg) | ![Doors opening](../viewer/iter-0009/renders/portes.jpg) |

## Findings
1. **No collision** over 110 positions, doors included, from 0 to 270°.
2. **23 checks** out of 23, two of them new: doors over the whole front, and doors flat against
   the sides.
3. **Printing**: 18.7 h and 713 g for 9 plates (+0.2 h and 9 g). 47 parts instead of 43.
4. **One gesture less**: the doors are no longer closed before playing.
5. **Trade-off**: in play, the inside of the cabinet stays open and the latch button shows, on
   the edge of the right side. The width in play becomes 163 mm (815 mm real).

## Files produced or changed
- `hardware/cad/scale-model-1-5/`, `hardware/3d-prints/scale-model-1-5/`,
  `docs/viewer/iter-0009/` (new), `docs/scale-model.*`.
- `docs/model.*`, `docs/journal/index.*`, `mkdocs.yml`, `CHANGELOG.md`.

## Open questions
- The open space under the panel: keep it free for the legs, or plan storage there?
- Latch button within reach during play: protect it from accidental presses (FC1.5).

## Next step
A full-size wooden prototype with a simplified mechanism.
