# 0004 — Animated digital model (LOD0)

| | |
|---|---|
| **Date** | 2026-11-24 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Done (working concept to review) |

## Goal
Produce, from [specification](../specification.md) v0.1, a 3D model that animates the
opening and closing of the cabinet (FC8.4), including the drawer control panel (FP3).

## Owner's request

| ID | Request | Reason |
|---|---|---|
| D12 | Generate a 3D model that animates the opening and closing of the cabinet, from the specification. | See the transformation before choosing and building. |

## What was done
- The specification does not fix the mechanism. To animate something, a **working
  concept C1** was defined: the head rises vertically out of the sideboard, the control
  panel slides out as a drawer, a stabiliser slides out at floor level.
- **Parametric web viewer** ([digital model](../model.md)), a single HTML file using
  three.js: single parameter table (FC8.2), states E0 to E5 (FC8.3), full animation
  closed ↔ open ↔ panel out ↔ maintenance (FC8.4), views, mid section, see-through,
  5th–95th percentile manikins (FC8.7), labels, EN/FR.
- **Live checks** of 20 specification criteria: envelope, heights, screen, panel,
  gaps, anti-pinch, collisions over 251 positions of the sequence (FC8.6), tipping
  under 750 N (FP3.7), mass, door passage, gaze angle.
- **Renders** of states E0, E2, E3, E4, E5, the section and the ergonomics, stored with
  the model in `docs/viewer/iter-0004/renders/`.
- Collision detection tested on a deliberately wrong case (panel at 1,000 mm): the
  joysticks enter the top and the check turns red.

## Working concept C1

| Sub-assembly | Principle |
|---|---|
| Head | 27" screen, speakers, IR bar, marquee; stored upright behind the drawer; rises by 718 mm; its roof is the rear of the sideboard top |
| Guiding | Fixed rails hidden in the cabinet, rollers on the head's skirt, 160 mm engagement in arcade mode |
| Balancing | Constant-force springs, counterweight or electric actuator: to choose |
| Locks | Two side bolts, low and high positions |
| Drawer panel | Top at 930 mm, 720 × 300 mm usable, 250 mm travel, 99 mm flap folding down in front of the drawer |
| Stabiliser | Front plinth on two steel arms, slides out 200 mm at floor level before the drawer |
| Storage | Lower doors: PC ≤ 15 L on a sliding tray, shelf for gamepads and charging |
| Maintenance | Panel top lifts to 55°, doors open, PC tray out |

Default values: closed 1,050 × 760 × 500 mm; open 1,768 mm; screen centre 1,417 mm;
10° tilt; estimated mass 97.7 kg.

![Panel out (E4)](../viewer/iter-0004/renders/e4-pupitre-sorti.png)

![Mid section, panel out, 5th percentile manikin](../viewer/iter-0004/renders/coupe-e4.png)

## Findings
1. **Why a rising head rather than a folding head.** With a drawer panel at
   900–1,000 mm in a sideboard of at most 1,100 mm, less than 200 mm remains above the
   panel: the head can only be stored upright, behind the drawer. A pivoting head would
   need a taller sideboard, room behind the cabinet, or a panel that is not a drawer.
   Rising vertically reuses the old principle of pop-up TV cabinets, which keeps it away
   from Swap Arcade's patent-pending pivoting kinematics (FC6.3, to verify). This is a
   working finding, not a decision.
2. **The stabiliser is essential.** Without it, 750 N at the front edge tips the
   cabinet (factor 0.67). With 200 mm of reach, the factor rises to 4.5.
3. **Mass is at the limit.** 97.7 kg estimated against 100 kg allowed (FP6.4): a
   counterweight for the head (about 18 kg more) is therefore unlikely; springs or an
   actuator are preferred.
4. **Pinch at the joystick.** With the panel at 940 mm, the joystick ↔ top gap fell
   to 20 mm, inside the 8–25 mm risk zone (FC1.1). At 930 mm it becomes 30 mm.
5. **Drawer travel.** At 250 mm, every control is in front of the fixed top (15 mm
   margin). Below 235 mm, the start and coin buttons end up under the top.
6. **Gaze to the screen.** 5th percentile woman: -1° at 0.75 m. 95th percentile man:
   -24° at 0.84 m. The screen height favours small users; to be balanced with seated play.
7. **Guiding.** Telescopic slides on the head would leave about 340 mm of metal visible
   in arcade mode: hence rails hidden in the cabinet and rollers on the head's skirt.
8. **No collision** over the whole sequence, smallest gap 3 mm (head ↔ fixed top,
   flap ↔ top).
9. **Limits**: LOD0, estimated masses, approximate manikins (average proportions, to
   check against ISO 7250 / DINED), static stability in the side plane, no strength
   calculation. The video and glTF export required by FC8.5 are not produced yet.

## Decisions
- **Proposal D13**: LOD0 models as a parametric web viewer (three.js, parameter table in
  the file), one iteration per `docs/viewer/iter-NNNN/` folder; FreeCAD remains the target
  for LOD1 (panels, plans). Partly answers Q4 and Q5 of the specification. **To be
  validated by the owner.**
- C1 is a working concept. The mechanism choice stays with the study and ADR 0004.

## Files produced or changed
- `docs/viewer/iter-0004/index.html` (model and viewer), `docs/viewer/iter-0004/renders/*.png` (new).
- `docs/model.fr.md`, `docs/model.en.md` (new).
- `docs/journal/index.*`, `docs/index.*`, `docs/study-hybrid-concept.*`, `docs/safety.*`, `mkdocs.yml`, `CHANGELOG.md`.

## Open questions
- Does the "rising head" principle suit you, or should other concepts be animated
  (a folding head, for example) for comparison?
- Head balancing: constant-force springs, counterweight or electric actuator?
- Stabiliser: mechanical coupling with the drawer, or an interlock? Tripping risk at floor level.
- Screen height for mixed standing and seated use.
- MP4/GIF video and glTF export (FC8.5).

## Next step
Have C1 reviewed by the owner, then add two or three alternative concepts to the same
viewer for the study's morphological chart, and prepare the 1:10 printed model of the
finalist(s).
