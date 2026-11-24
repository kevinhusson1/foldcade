# 0006 — Module half screen, half control panel

| | |
|---|---|
| **Date** | 2026-11-24 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Done (schematic to validate) |

## Goal
Bring into the concept C2 kinematic schematic a new layout of the module proposed by the
owner, and measure its effects.

## Owner's decision

| ID | Decision | Reason |
|---|---|---|
| D19 | In the flipping module, the screen takes **the rear half** and the control panel **the front half**. The panel becomes a full-depth drawer: its rear part, **in solid wood, is hidden under the screen**, and it slides out by the depth of the zone under the screen. | Enlarge the play area while keeping a well-guided drawer. |

## What was done
- New iteration of the [kinematic schematic](../schematic.md) (0006); iteration 0005 is
  kept. Added a "screen / panel split" setting and two checks: the depth split and the
  guiding of the pulled-out drawer.
- The PC now sits in the screen zone, on a floor above the drawer, below and behind the screen.
- Renders of the states in `docs/viewer/iter-0006/renders/`. The published schematic was updated.

![Panel out (E4), iteration 0006](../viewer/iter-0006/renders/e4-pupitre-sorti.png)

## Findings
1. **Split**: 225 mm for the screen, 225 mm for the panel; the bottom of the screen sits
   right above the axis. Heights do not change: cabinet 950 mm, arcade 1,717 mm, panel
   950 mm, screen centre 1,376 mm.
2. **Play area**: 225 mm of controls and, with the panel out by 220 mm, 445 mm of surface
   in front of the screen (against a 300 mm panel in iteration 0005).
3. **Guiding**: out, the drawer stays engaged over 220 mm, half its length. The rails run
   over the full depth of the module.
4. **The axis falls at drawer height** (owner's remark on the schematic): it must be
   carried by stub axles in the module's sides, and the drawer passes between them. The
   bearings go on the outer face of the sides, the slides on the inner face.
5. **High-position lock**: the centre of gravity moves closer to the axis; 43 N (4 kg) on
   the edge of the pulled-out panel is enough to flip the module, and the front lock takes
   about 1,550 N. Locking remains mandatory.
6. **Cabinet stability**: 0.82 without a stabiliser (tips), 6.3 with a 150 mm foot.
7. **Operation**: 143 N at the marquee without balancing, at least 30% balancing to stay
   under 100 N. Estimated mass 70 kg, of which 38 kg for the module.
8. **PC**: a 13–15 L compact PC (160 × 260 mm in section) is 9 mm short below and behind
   the screen. A small adjustment is enough (marquee, tilt or screen share), otherwise a
   mini PC.
9. **Gaze**: -4° for the 5th percentile woman, -26° for the 95th percentile man.

## Files produced or changed
- `docs/viewer/iter-0006/index.html`, `docs/viewer/iter-0006/renders/*.png` (new).
- `docs/schematic.*`, `docs/journal/index.*`, `mkdocs.yml`, `CHANGELOG.md`.

## Open questions
- Keep exactly 50 / 50, or adjust to house a 15 L PC?
- Panel: does the pulled-out wood part act as a wrist rest, or does it need a covering?
- Questions from entry 0005 still open: locking, balancing, stabiliser.

## Next step
1:10 cardboard model of the iteration 0006 profiles to handle the flip and the drawer
travel.
