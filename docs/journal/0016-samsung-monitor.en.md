# 0016 — Monitor chosen: Samsung Odyssey G5 S32FG506EU

| | |
|---|---|
| **Date** | 2026-12-24 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Drawings adapted, checked by calculation; monitor to be measured on delivery |

## Goal
Choose a 32-inch monitor that fits the arcade, then adapt the drawings to its real dimensions.

## How the monitor was chosen
Criteria: flat, 718 mm wide at most, VESA 100 × 100 mount, IPS panel, and an external power supply if
possible, to keep 230 V out of the axle. Prices noted the same day, in France.

| Model | Without stand (mm) | Weight | Power supply | Price | Verdict |
|---|---|---|---|---|---|
| **Samsung S32FG506EU** | 715 × 418 × 46 | 3.6 kg | External | €270, in stock | **Chosen** |
| LG 32G620B-B | 714 × 419 × 41 | 4.7 kg | External | €300, out of stock | Good alternative |
| LG 32GS75Q-B | 714 × 428 × 54 | 5.6 kg | External | €330 to 350 | Being phased out |
| iiyama GB3272QSU-B1 | 717 × 423 × 56 | Not found | Internal | €260, in stock | 230 V in the axle, too tight |

## What changed in the drawings

![The monitor from behind: the crossbar leaves the button and the sockets free](../viewer/iter-0016/renders/ecran.jpg)

- **Crossbar**: 50 mm behind the frame instead of 90, because the monitor is thin. Its holes are lower,
  because the mount sits 2.5 cm below the middle of the monitor. It can be adjusted by 2 cm.
- **Frame**: the opening becomes 702 × 397 mm, the picture plus 2 mm all around. The previous one hid
  5 mm of picture on each side.
- **Strut**: 700 N instead of 800, because the flipping part now weighs only 27 kg.
- **Six cables** instead of five: the PC and the console both stay plugged in.
- **Shelves**: a 40 mm hole at the rear left, to bring the cables up to the outlet.
- **One more page**: the monitor from behind, with the dimensions to check.

## Decisions

| ID | Decision | Origin | Status |
|---|---|---|---|
| D51 | Samsung Odyssey G5 S32FG506EU monitor. | Owner | In force |
| D52 | PC on DisplayPort and console on HDMI, plugged in together. | AI | Suggested |
| D53 | The sound leaves from the monitor's headphone jack to the amplifier. | AI | Suggested |

## Findings
1. **29 checks out of 29.** The bundle of six cables fits, with the same 61 mm radius.
2. **Force**: 52 N at the marquee (5.3 kgf), instead of 97 N (10 kgf) without the strut.
3. **A lighter arcade stays put less firmly**: a 1 kgf pull is enough to bring it down. The pins are
   therefore essential.
4. **An error of step 0015 is fixed**: the frame opening was smaller than the picture.

## What is not certain
The sheet gives neither the position of the mount nor that of the sockets and the button. The AI measured
them on a photo of the back, within 5 mm. **Measure the monitor before cutting the crossbar and the frame.**

## Files produced or changed
- `docs/viewer/iter-0016/` (new), `hardware/cad/wood-prototype/`,
  `hardware/cutting-plans/wood-prototype/`.
- `docs/wood-prototype.*`, `docs/final-design.*`, `docs/safety.*`, `docs/decisions.*`,
  `docs/evolution.*`, `docs/model.*`, `README*.md`.
- The printed parts do not change.

## Next step
Buy the monitor, measure it with page 10 of the drawings, and correct the dimensions if needed. Print both
hubs and try them in an offcut.
