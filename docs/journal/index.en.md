# Logbook

The logbook records **every step** of the work on FoldCade, in order, so that all
iterations stay visible: what was tried, decided, dropped, and why. It is the
project's memory and the entry point for anyone who wants to join.

## Entries

| No. | Date | Title | Milestone | Outcome |
|---|---|---|---|---|
| [0001](0001-reference-analysis.md) | 2026-11-24 | Reference analysis | v0.0 | Swap Arcade specs and Chappel's mechanism established |
| [0002](0002-scoping.md) | 2026-11-24 | Scoping the need | v0.0 | Floor-standing movable cabinet, powerful mini PC, motion controls, basic tools + 3D printing |
| [0003](0003-specification.md) | 2026-11-24 | Complete specification | v0.0 | Specification v0.1: rigid drawer panel, animated 3D model, 1:5 printed model |
| [0004](0004-digital-model.md) | 2026-11-24 | Animated digital model (LOD0) | v0.0 | Working concept C1 animated E0–E5, 20 live checks, stabiliser essential |
| [0005](0005-flip-schematic.md) | 2026-11-24 | Forward flip: kinematic schematic | v0.0 | C1 set aside; concept C2 (flip around a central axis) checked in a 2D schematic; high lock mandatory |
| [0006](0006-split-module.md) | 2026-11-24 | Module half screen, half control panel | v0.0 | Full-depth drawer, 445 mm of surface in front of the screen, axis on stub axles in the sides |
| [0007](0007-c2-3d-model.md) | 2026-11-24 | 3D model of concept C2 and anti-tip plate | v0.0 | Arcade look back; floor plate under the panel, driven by the flip |
| [0008](0008-printed-scale-model.md) | 2026-12-23 | Printable 1:5 working scale model | v0.0 | 43 parts for a Bambu Lab A1, 3D assembly view; lever instead of the cable, locked by the panel |
| [0009](0009-full-height-doors.md) | 2026-12-23 | Full-height doors | v0.0 | One-piece doors folding 270° against the sides; matching band set aside |
| [0010](0010-simple-wooden-prototype.md) | 2026-12-23 | Wooden prototype with a simplified mechanism | v0.0 | Single-board sides, M12 screw axle, blocks and pins; dimensioned drawings, 3 sheets; final version kept |
| [0011](0011-project-evolution.md) | 2026-12-23 | Retracing the project's evolution | v0.0 | Evolution page in images, one tag per step, ideas set aside are kept |
| [0012](0012-32-inch-sketches.md) | 2026-12-23 | Sketches of the 32-inch arcade | v0.0 | Three outlines compared; C chosen: deep marquee, sound and LEDs above the screen; decision register |
| [0013](0013-32-inch-scale-model.md) | 2026-12-23 | Printable scale model of the 32-inch arcade | v0.0 | 58 parts, 11 plates; shelves behind the stowed screen, VESA crossbar; gas struts suggested |
| [0014](0014-32-inch-wood-prototype.md) | 2026-12-24 | 32-inch wooden prototype, exposed mechanism | v0.0 | Full drawings, then **set aside**: cables and struts show when the arcade is open |
| [0015](0015-hidden-mechanism.md) | 2026-12-24 | Cables and strut hidden inside the sides | v0.0 | Hollow axle for the cables, one strut in the right side; 16 pages of drawings, 29 checks |
| [0016](0016-samsung-monitor.md) | 2026-12-24 | Monitor chosen: Samsung S32FG506EU | v0.0 | Crossbar, frame and strut adapted; six cables, PC and console; 17 pages of drawings |
| [0017](0017-hidden-lock.md) | 2026-12-24 | Locks, slides and latches hidden | v0.0 | The panel locks the arcade; cheeks over the slides; magnetic key for the doors; 18 pages of drawings |
| [0018](0018-no-flap.md) | 2026-12-24 | The flap removed | v0.0 | The strut is screwed to a disc; no slot, no flap, no hatch; 17 pages of drawings |
| [0019](0019-scale-model-update.md) | 2026-12-24 | The scale model, up to date | v0.0 | 1:5 scale model redrawn from prototype 0018: 51 parts, 11 plates, hidden mechanism |

## Rules

1. **One entry per completed step** (or significant work session), numbered `NNNN`.
   A number is never reused.
2. **A published entry is not rewritten.** A substantive correction goes into a new
   entry, or into a dated "Update" note appended at the bottom. Typos may be fixed.
3. **Each entry** gives the goal, what was done, findings, decisions, files produced
   or changed, and the next step.
4. **Design iterations are never overwritten**: sketches, renders, mock-ups and CAD
   files stay available per iteration. Digital models, their renders and rejected variants
   go into `docs/viewer/iter-NNNN/`, photos into `docs/media/NNNN/`, with the reason for
   the rejection in the entry. `hardware/` holds the current version; earlier ones are
   found through their tag (rule 8).
5. **Structural decisions become ADRs** (`docs/design-decisions/`). A superseded ADR
   gets the status "Superseded by ADR XXXX"; it is never deleted.
6. **Bilingual** EN/FR, like the rest of the documentation.
7. **Git**: one commit (or pull request) per entry, e.g.
   `docs(journal): 0003 functional breakdown`. Git history remains the complete
   record; the logbook is its readable summary.
8. **One Git tag per entry**, `iter-NNNN`, set on its commit and never moved. Each new
   entry also adds its line to the [Project evolution](../evolution.md) page.
9. **Every decision has its line** in the [decision register](../decisions.md), with its number,
   origin and status. A challenged decision keeps its line and points to the one that replaces it.

## Entry template

```markdown
# NNNN — Title

| | |
|---|---|
| **Date** | YYYY-MM-DD |
| **Milestone** | v0.x |
| **Authors** | … |
| **Status** | In progress / Done |

## Goal
## What was done
## Findings
## Decisions
## Files produced or changed
## Open questions
## Next step
```
