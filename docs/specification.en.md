# Specification

| | |
|---|---|
| **Document** | FoldCade functional specification |
| **Version** | 0.2 (draft) |
| **Date** | 2026-12-23 |
| **Status** | To be validated by the project owner |
| **Sources** | [Concept](concept.md) · [Logbook 0001](journal/0001-reference-analysis.md) · [Logbook 0002](journal/0002-scoping.md) · [Safety](safety.md) · [Legal](legal.md) |

!!! info "How to read this document"
    The specification states **what the cabinet must do** and **to what level**,
    not how: solutions are chosen in the [design study](study-hybrid-concept.md)
    and recorded in ADRs. Numeric levels are **starting proposals**; they will be
    confirmed by the study, by calculation or by testing. Values taken from
    standards must be checked against the text of the standard.

## Revision history

| Version | Date | Change | Logbook |
|---|---|---|---|
| 0.2 | 2026-12-23 | 32-inch screen, lower; marquee hood with speakers and LED strip; sloped controls; shelves; no metal part to make | [0012](journal/0012-32-inch-sketches.md) |
| 0.1 | 2026-11-24 | First complete version: functional analysis, drawer control panel, animated 3D model, printed scale model | [0003](journal/0003-specification.md) |

## 1. Project overview

### 1.1 Context
A full arcade cabinet takes space and does not suit a living room. The two
references show opposite trade-offs: Swap Arcade offers a real arcade that turns
into a sideboard, at the cost of an industrial, closed, patent-pending mechanism;
Chappel's cabinet is simple to build but remains a smaller wall-mounted unit.
FoldCade aims for the intersection.

### 1.2 Goal
Design a 2-player arcade cabinet, **floor-standing and movable**, that:

1. offers an **authentic play experience**, both arcade and recent-console emulation;
2. **disappears** in cabinet mode: a credible sideboard, with no hint of what it hides;
3. stays **buildable** with basic tools and a 3D printer, and fully **open**.

The specification must make it possible to produce an **animated 3D digital
model** (opening and closing the cabinet, pulling out the control panel) and a
**3D-printed physical scale model** to handle the transformation before building.

### 1.3 Scope

| In scope | Out of scope |
|---|---|
| Cabinet, transformation mechanism, drawer control panel | Games, ROMs, BIOS, firmware, keys |
| Integration of PC, screen, sound, controls, motion sensor | Selling cabinets or kits by the project |
| Electrical wiring and diagrams | Emulator development |
| Software configuration (OS, frontend, mappings) | Mandating a single PC model |
| Digital model, animation, printed scale model | CNC or laser-cut version (later variant) |
| Bilingual documentation, BOM, build guide, logbook | |

**Budget:** not constrained during the concept phase (D6). Costs are recorded in
the BOM as we go.

### 1.4 Users and stakeholders

| Stakeholder | Main expectation |
|---|---|
| Players (adults, teenagers) | Play comfortably, standing at the panel or seated with a gamepad |
| Household (including children, visitors) | A nice, safe, quiet piece of furniture |
| Builder (DIYer) | Clear plans, doable with basic tools |
| Contributors | Open sources, readable history, open formats |
| Project owner | Traceable design, iteration by iteration |

## 2. Statement of need

### 2.1 Need diagram ("horned beast")

- **Who does it serve?** Players and their household.
- **What does it act on?** Play time and living space.
- **What for?** Play real arcade and console games, two at a time, without giving
  up a room or its look.

### 2.2 Use scenarios

| ID | Scenario |
|---|---|
| S1 | **Arcade night**: two players open the cabinet, pull out the panel and play standing for two hours. |
| S2 | **Console play**: one player, seated 2–3 m away, plays a PS3 or Switch game with a wireless gamepad; the panel stays in. |
| S3 | **Family Wii games**: four players use Wiimotes in front of the screen. |
| S4 | **Putting away**: at the end of the evening, one person closes the cabinet in under a minute; only a sideboard remains. |
| S5 | **Moving**: the closed cabinet is rolled from the living room to another room and crosses a door threshold. |
| S6 | **Maintenance**: clean the filters, replace a button or swap the PC without dismantling the cabinet. |
| S7 | **Building**: a contributor builds the cabinet with basic tools and a 3D printer, following the guide. |
| S8 | **Prototyping**: before cutting wood, the scale model is printed and the transformation handled. |

## 3. Life-cycle situations

| Situation | Main requirements involved |
|---|---|
| Design (CAD, animation, printed scale model) | FC8, FC9, FC7 |
| Manufacturing (cutting, printing, assembly) | FC3 |
| Commissioning (wiring, software) | FC4, FC1 |
| Use in cabinet mode | FP2, FC2 |
| Transformation (opening, closing, drawer) | FP2, FP3, FC1 |
| Use in arcade mode | FP1, FP3, FP4, FC2 |
| Accessory storage | FP5 |
| Moving | FP6, FC1 |
| Maintenance and upgrades | FC5, FC4 |
| End of life (dismantling, recycling) | FC5 |

**Operating environment:** domestic indoor, 15–30 °C, 30–70 % relative humidity,
flat floor (wood, tiles, short carpet), no exposure to water.

## 4. Functional analysis

### 4.1 External environment
Players · children and visitors · room and floor · mains supply · PC and
emulators · gamepads, Wiimotes and Joy-Cons · ambient conditions (heat, dust,
noise) · builder and tools · 3D printer · legal framework (licences, patents, game
rights) · contributors and documentation.

### 4.2 Function list

| ID | Function |
|---|---|
| **FP1** | Let two players play arcade and emulated console games in a comfortable posture |
| **FP2** | Transform, by hand and safely, from an ordinary-looking piece of furniture into an arcade, and back |
| **FP3** | Present the control panel to the player by pulling it out like a drawer, rigidly and stably |
| **FP4** | Support gamepad play and motion play (Wiimotes, gyroscope) |
| **FP5** | Store and charge gamepads and accessories |
| **FP6** | Be movable from room to room by one person |
| **FC1** | Ensure people's safety (pinching, tipping, electricity, heat) |
| **FC2** | Fit into a home (look, noise, light, power use) |
| **FC3** | Be buildable with basic tools and a 3D printer |
| **FC4** | House, power and cool a powerful PC and its peripherals |
| **FC5** | Be maintainable, repairable and upgradable |
| **FC6** | Comply with the legal framework |
| **FC7** | Be openly documented and support collaboration |
| **FC8** | Have a parametric, animated 3D digital model |
| **FC9** | Be reproducible as a handleable 3D-printed scale model |

FP = primary function (why the product exists); FC = constraint function (an imposed limit).

### 4.3 Function characterisation

**Flexibility:** **F0** mandatory · **F1** hardly negotiable · **F2** negotiable · **F3** very negotiable (wish).

#### FP1 — Play

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FP1.1 | Simultaneous players at the panel | 2 | F0 |
| FP1.2 | Controls per player | 1 8-way joystick, 6 to 8 action buttons (count set by the study), start, coin/select | F1 |
| FP1.3 | Shared function buttons | ≥ 2 (menu/hotkey, volume or pause) | F2 |
| FP1.4 | Screen | 16:9, 32" diagonal (body no wider than 728 mm), 100 × 100 VESA mount, HDMI or DisplayPort input | F1 |
| FP1.5 | Control panel top height (standing play) | 900–1,000 mm from the floor at the back; control area sloped 5 to 7° towards the player | F1 |
| FP1.6 | Screen centre height | 1,200–1,300 mm from the floor: readable by a 1.28 m child, top of the picture visible to a 1.88 m adult | F1 |
| FP1.7 | Screen tilt | 5–15° backwards | F2 |
| FP1.8 | Usable panel width | ≥ 700 mm for two players side by side | F1 |
| FP1.9 | Usable panel depth | 250–350 mm | F1 |
| FP1.10 | Sound | Stereo, speakers under the marquee, above the screen and facing the players; volume knob below the screen | F2 |
| FP1.11 | Emulation | Retro consoles at full speed; PS3, Xbox 360 and Switch: test game list (to be drawn up) playable at 1080p; PS4: best effort | F1 |
| FP1.12 | Panel input latency | USB encoder polled at 1,000 Hz (≤ 1 ms) | F2 |
| FP1.13 | Start-up and shutdown | Menu shown ≤ 60 s after pressing; clean shutdown by button, no keyboard | F2 |
| FP1.14 | Seated play | Screen readable from a sofa 2–3 m away, panel pushed in | F2 |
| FP1.15 | Arcade controls | Power, reset protected against accidental presses, and volume, below the screen | F1 |
| FP1.16 | Light-up marquee | LED, above the screen, facing the players | F2 |

#### FP2 — Transform

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FP2.1 | Concealment in cabinet mode | No screen, button, joystick, logo or LED visible; fronts with no visible screws | F0 |
| FP2.2 | Envelope in cabinet mode | H 900–1,100 mm · W ≤ 850 mm · D ≤ 500 mm (for comparison, Swap Arcade: 91 × 74 × 34 cm) | F1 |
| FP2.3 | Height in arcade mode | ≤ 1,850 mm | F1 |
| FP2.4 | Operation | By one person, without tools | F0 |
| FP2.5 | Transformation time | ≤ 60 s (opening or closing, drawer included) | F2 |
| FP2.6 | Operating force at the handle | ≤ 100 N over the full travel | F1 |
| FP2.7 | Controlled motion | Releasing the moving part at any position causes no fall and no dangerous acceleration (counterweight, damper or brake) | F0 |
| FP2.8 | Locking | Closed and open positions lock automatically; redundant locking in arcade mode; deliberate two-step release | F0 |
| FP2.9 | Order of operations | Closing is impossible while the panel is pulled out (mechanical interlock) | F1 |
| FP2.10 | Cables | No unplugging needed to transform; cables guided, never pinched or sharply bent | F0 |
| FP2.11 | Endurance | ≥ 5,000 open/close cycles without perceptible play | F2 |
| FP2.12 | Automatic standby | Closed-position sensing to shut down or sleep | F3 |

#### FP3 — Drawer control panel

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FP3.1 | Principle | The control panel (joysticks, buttons) slides out of the cabinet towards the player like a drawer | F0 |
| FP3.2 | Travel | 150–300 mm, set by ergonomics (FP1.5, FP1.9) | F1 |
| FP3.3 | Positions | In and out, each locked; intermediate positions optional | F1 |
| FP3.4 | Stiffness in use | Front-edge deflection ≤ 1 mm under 2 × 150 N applied at the joystick areas | F1 |
| FP3.5 | Play | No perceptible vertical or lateral play (≤ 0.5 mm) while playing | F1 |
| FP3.6 | Strength | 750 N at the middle of the front edge (an adult leaning): no breakage, no permanent deformation, no slide disengagement | F0 |
| FP3.7 | No tipping | Panel out and loaded per FP3.6, casters locked: the cabinet does not tip | F0 |
| FP3.8 | Pull-out and push-in force | ≤ 50 N | F2 |
| FP3.9 | Look in cabinet mode | The panel front blends into the cabinet (e.g. a credible drawer front), visible gaps ≤ 3 mm | F1 |
| FP3.10 | Wiring | Panel cables follow the travel without strain (service loop or cable chain) | F0 |
| FP3.11 | Maintenance | The panel top opens or lifts off to reach the buttons without removing the drawer | F1 |

#### FP4 — Gamepads and motion

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FP4.1 | Modern wireless gamepads | ≥ 4 XInput-compatible gamepads usable at the same time | F1 |
| FP4.2 | Real Wiimotes | Built-in IR sensor bar, centred above or below the screen, invisible in cabinet mode | F1 |
| FP4.3 | Motion for Switch emulation | Gyroscope of Joy-Cons or compatible controllers supported | F1 |
| FP4.4 | Bluetooth range | Stable link 3 m in front of the cabinet for ≥ 4 devices; receiver away from metal masses | F1 |
| FP4.5 | IR light guns | IR LED frame around the screen, compatible with off-the-shelf guns | F3 |

#### FP5 — Store and charge

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FP5.1 | Storage capacity | 4 gamepads, 4 Wiimotes with nunchuks, 2 pairs of Joy-Cons, cables | F2 |
| FP5.2 | Charging | Built-in USB charging, fed by the main power supply | F2 |
| FP5.3 | Storage access | Also accessible in cabinet mode (an improvement over Swap Arcade) | F2 |
| FP5.4 | Shelves | In the lower cabinet, for a mini PC, a console and USB gamepads, with nothing to empty before closing | F1 |

#### FP6 — Move

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FP6.1 | Mobility | Casters, at least two with brakes; moved by one person on a flat floor | F0 |
| FP6.2 | Push force | ≤ 150 N to start on a hard floor | F2 |
| FP6.3 | Thresholds | Crosses a 15 mm threshold | F2 |
| FP6.4 | Total mass | ≤ 100 kg, PC and screen included | F2 |
| FP6.5 | Doorways | Fits through a 700 mm clear doorway, closed | F1 |
| FP6.6 | Floors | Non-marking wheels | F2 |
| FP6.7 | Concealment | Casters hidden by the plinth in cabinet mode | F3 |

#### FC1 — Safety

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FC1.1 | Pinching and shearing | Variable gaps between moving parts < 8 mm or > 25 mm (common furniture-standard rule, to be checked) | F0 |
| FC1.2 | Stability | No tipping when closed, open, during transformation, or with the panel out and loaded; test methods based on EN 16122 and EN 14749 (to be checked) | F0 |
| FC1.3 | Electricity | Single mains inlet (IEC inlet with fuse and switch), earth connected, minimal and protected mains wiring | F0 |
| FC1.4 | Temperatures | Accessible surfaces ≤ 48 °C at 30 °C ambient; components within manufacturer limits; no PLA near hot parts | F0 |
| FC1.5 | Children | No small part removable without tools; locks that cannot be released by accident | F1 |
| FC1.6 | Materials | Low-formaldehyde panels; finishes suited to indoor furniture | F1 |

#### FC2 — Fitting into a home

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FC2.1 | Noise while playing | ≤ 40 dB(A) at 1 m, PC under load | F2 |
| FC2.2 | Idle noise | ≤ 30 dB(A) at 1 m, menu shown | F2 |
| FC2.3 | Light | No visible light in cabinet mode | F1 |
| FC2.4 | Power use | Full cut-off possible with the main switch | F1 |
| FC2.5 | Finishes | Several colours possible; customisable arcade artwork (vinyl) in arcade mode | F3 |

#### FC3 — Manufacturing

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FC3.1 | Tooling | Basic tools (assumption H1: drill-driver, jigsaw, circular saw with guide rail, sander, clamps); no CNC; panels may be cut to size at the store | F0 |
| FC3.2 | 3D printing | Consumer printer (assumption H2: 220 × 220 × 250 mm bed), PLA, PETG or ASA depending on the part | F0 |
| FC3.3 | Accuracy | Printed jigs for critical drilling and assembly | F1 |
| FC3.4 | Panels | Standard sizes, 16–19 mm thick; sheet count minimised | F2 |
| FC3.5 | Hardware | Standard parts, available in DIY stores or online, at least one alternative each | F1 |
| FC3.6 | Skills | Experienced DIYer; mains wiring by a competent person | F1 |
| FC3.7 | Build time | ≤ 4 weekends excluding printing | F3 |
| FC3.8 | Metal | No metal part to make: only off-the-shelf hardware, screwed on | F0 |

#### FC4 — Electronics and PC

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FC4.1 | PC bay | Fits either a mini PC or a compact PC up to 15 L (Mini-ITX with a dual-slot graphics card) | F1 |
| FC4.2 | Heat load | Designed for 350 W continuous dissipation | F1 |
| FC4.3 | Ventilation | Airflow with filtered low intake, high exhaust; internal air ≤ ambient + 15 °C under load | F1 |
| FC4.4 | Power | Power-on from a panel button; clean shutdown; accessory charging cut with the main switch | F1 |
| FC4.5 | Panel encoder | XInput at minimum; multi-mode (DInput, Switch) desired; open firmware preferred | F1 |
| FC4.6 | Discreet front ports | ≥ 2 USB ports reachable without opening the cabinet | F2 |
| FC4.7 | Network | Wi-Fi, or a pass-through for an Ethernet cable | F2 |
| FC4.8 | Upgradability | PC replaceable without modifying the cabinet (universal mounting plate) | F1 |

#### FC5 — Maintenance

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FC5.1 | Technical access | PC, power supply and filters reachable in ≤ 10 min, without special tools or removing a heavy panel | F1 |
| FC5.2 | Filters | Cleanable without tools | F1 |
| FC5.3 | Wear parts | Standard, replaceable buttons, joysticks, slides, struts or springs | F0 |
| FC5.4 | Labelling | Complete wiring diagram, labelled connectors | F0 |
| FC5.5 | End of life | Dismantlable by material (wood, metal, electronics) | F2 |

#### FC6 — Legal framework

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FC6.1 | Licences | Hardware CERN-OHL-P-2.0, software MIT, docs CC BY 4.0, attribution required | F0 |
| FC6.2 | Content | No games, ROMs, BIOS, firmware or keys, and no links to obtain them | F0 |
| FC6.3 | Patent | No reproduction of Swap Arcade's patent-pending kinematics; check before publishing a similar mechanism | F0 |
| FC6.4 | Trademarks | No brand logos or artwork in supplied renders and decals | F0 |

#### FC7 — Documentation and collaboration

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FC7.1 | Languages | All documentation in French and English | F0 |
| FC7.2 | Open formats | STEP, DXF/SVG, PDF, STL/3MF, glTF next to the sources | F0 |
| FC7.3 | Logbook | One entry per step; iterations kept | F0 |
| FC7.4 | BOM | Quantities, dated prices, suppliers, alternatives | F1 |
| FC7.5 | Build guide | Step by step, illustrated with 3D views and photos | F1 |

#### FC8 — 3D digital model and animation

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FC8.1 | Model | Complete 3D model (cabinet, mechanisms, panel, electronics volumes), sourced in free software (FreeCAD preferred) | F1 |
| FC8.2 | Parameters | Master dimensions driven by a single parameter table (heights, width, thicknesses, drawer travel, screen size) | F1 |
| FC8.3 | Modelled states | E0 cabinet closed · E1 unlocked · E2 transformation (intermediate positions) · E3 arcade open, panel in · E4 panel out · E5 maintenance access | F1 |
| FC8.4 | 3D view and animation | Viewable 3D model and animation of the full sequence closed ↔ open ↔ panel out | F0 |
| FC8.5 | Publishing | Video (MP4 or GIF) embedded in the documentation; interactive 3D viewer in the browser (glTF: rotate, zoom, sequence slider), no installation | F1 |
| FC8.6 | Collisions | No interference over the full travel; ≥ 3 mm clearance between moving wooden parts | F1 |
| FC8.7 | Ergonomics | 5th percentile female and 95th percentile male manikins to check heights and reach, standing and seated | F2 |
| FC8.8 | Levels of detail | LOD0 volumes (study) · LOD1 panels and mechanism (v0.1) · LOD2 hardware and electronics (v0.2) | F2 |
| FC8.9 | Versions | Every model iteration kept and linked to a logbook entry | F0 |

#### FC9 — 3D-printed scale model

| ID | Criterion | Level | Flex. |
|---|---|---|---|
| FC9.1 | Purpose | Simplified, hand-operated model reproducing the cabinet transformation and the drawer | F0 |
| FC9.2 | Scale | 1:5 (quick variant 1:10) | F1 |
| FC9.3 | Part size | Every part fits a 220 × 220 × 250 mm bed | F0 |
| FC9.4 | Reproduced functions | Full kinematics, stops, locked closed and open positions, drawer | F1 |
| FC9.5 | Joints | Pins made of 1.75 mm filament, 2–3 mm steel rod or M3 screws; simplified drawer slides (printed rails) | F2 |
| FC9.6 | Origin | Generated from the same parametric model (scale parameter, walls ≥ 2 mm, 0.3 mm functional clearances) | F1 |
| FC9.7 | Printing | PLA, 0.4 mm nozzle, 0.2 mm layers, support-free where possible; ≤ 24 h and ≤ 1 kg of filament in total | F2 |
| FC9.8 | Ballast | Pockets to weight the model (nuts, balls) to visualise counterbalance and tipping | F3 |
| FC9.9 | Limit | The model validates kinematics, not strength: forces do not scale | F0 |

## 5. Decisions already taken

| ID | Decision ([logbook 0002](journal/0002-scoping.md), [0003](journal/0003-specification.md)) | Functions involved |
|---|---|---|
| D1 | Floor-standing, movable cabinet, no wall fixing | FP6, FC1.2 |
| D2 | Mini PC or powerful compact PC, no Raspberry Pi | FC4 |
| D3 | Emulation up to PS3, Xbox 360, Switch, PS4 if possible | FP1.11 |
| D4 | Real Wiimotes, motion sensor, gyroscope for Switch | FP4 |
| D5 | Basic tools, 3D printing in the loop, no CNC | FC3 |
| D6 | No budget constraint during the concept | 1.3 |
| D7 | Fully open plans | FC6, FC7 |
| D8 | Logbook, visible iterations | FC7.3, FC8.9 |
| D9 | Control panel that slides out like a drawer, very rigid, no tipping | FP3 |
| D10 | 3D digital model with closing animation | FC8 |
| D11 | Simplified printable scale model to handle the transformation | FC9 |

## 6. Expected deliverables

| Milestone | Specification-related deliverables |
|---|---|
| v0.0 Study | Sketched concepts, scoring, ADR 0004 (mechanism), PC platform ADR; LOD0 digital model and 1:10 printed model of the finalist concepts |
| v0.1 Concept | Validated specification (v1.0); LOD1 digital model with animation and 3D viewer; 1:5 printed model; preliminary BOM; safety checklist |
| v0.2 Plans | LOD2 model, cutting plans, STL of the real parts, wiring diagram, draft build guide |
| v0.3 Prototype | Built prototype, acceptance tests (section 7), actual costs |
| v1.0 Release | Reviewed plans, full guide, software image, release package |

## 7. Validation and acceptance

| ID | Test | Method | Functions verified | Milestone |
|---|---|---|---|---|
| T1 | Collision-free animation | Model analysis over the full travel | FC8.4, FC8.6, FC1.1 | v0.1 |
| T2 | Handling the 1:5 model | Three people open and close the model without explanation | FC9, FP2.9 | v0.1 |
| T3 | Panel stiffness calculation | Deflection and stability calculation | FP3.4, FP3.7 | v0.1 |
| T4 | Panel load test | 2 × 150 N then 750 N at the front edge, deflection measured | FP3.4–FP3.7 | v0.3 |
| T5 | Stability test | Loads and forces per the chosen methods (FC1.2), in every state | FC1.2, FP3.7 | v0.3 |
| T6 | Thermal test | 1 h of PC load at 30 °C ambient, temperatures recorded | FC1.4, FC4.2, FC4.3 | v0.3 |
| T7 | Noise measurement | Sound level meter at 1 m, idle and under load | FC2.1, FC2.2 | v0.3 |
| T8 | Timed transformation | Three people, duration and force measured | FP2.4–FP2.6 | v0.3 |
| T9 | Endurance | Open/close cycles and panel in/out cycles | FP2.11 | v0.3 |
| T10 | Moving | Push force, 15 mm threshold, doorway | FP6 | v0.3 |
| T11 | Play | Test game list per console, Wiimotes, gyroscope, 4 gamepads | FP1.11, FP4 | v0.3 |
| T12 | Concealment | Photo of the closed cabinet shown to uninformed people | FP2.1, FP3.9 | v0.3 |

## 8. Risks

| Risk | Effect | Planned mitigation |
|---|---|---|
| Mechanism too complex for basic tools | Not reproducible | Printed jigs, standard hardware, scale model before cutting |
| High mass (PC, screen, wood) | Hard to move, tipping | Low centre of gravity, mass budget tracked in the BOM |
| Drawer panel not stiff enough | Unpleasant play, tipping risk | Rated slides, calculation T3, test T4 |
| PC heat and noise | Discomfort, failure | Dedicated ventilated bay, tests T6 and T7 |
| Swap Arcade patent | Dispute | Generic principles, check before publishing |
| Switch emulation legally sensitive | Content takedown | Documentation limited to configuring open-source emulators |
| Bluetooth hindered by metal | Unstable Wiimotes | Receiver outside metal masses, test T11 |
| Screen height poorly suited to mixed use | Discomfort standing or seated | Manikins (FC8.7), scale model, decision in the study |

## 9. Assumptions and open questions

| ID | Item | Status |
|---|---|---|
| H1 | List of basic tools | To confirm |
| H2 | 220 × 220 × 250 mm print volume | To confirm |
| H3 | One person moves and transforms the cabinet | To confirm |
| H4 | 32" 16:9 screen | Confirmed (D30); exact model to choose |
| Q1 | 6 or 8 buttons per player? | Open |
| Q2 | Main stance: standing, seated, both? | Open |
| Q3 | Visible or retractable casters? | Open |
| Q4 | 3D software for the animation: FreeCAD alone, or FreeCAD then rendering in another tool? | Open (proposal D13 in [logbook 0004](journal/0004-digital-model.md)) |
| Q5 | 3D viewer: which technology inside the MkDocs documentation? | Open (proposal D13 in [logbook 0004](journal/0004-digital-model.md)) |

## 10. Traceability with the concept requirements

| Requirement ([concept](concept.md)) | Functions |
|---|---|
| R1 controls | FP1.2, FP1.3 |
| R2 screen | FP1.4, FP1.6, FP1.7 |
| R3 concealment | FP2.1, FP3.9 |
| R4 safe mechanism | FP2.7, FP2.8, FC1 |
| R5 PC bay | FC4, FC5.1 |
| R6 basic tools, 3D printing | FC3 |
| R7 budget | 1.3 |
| R8 optimised cut list | FC3.4 |
| R9 wiring | FC5.4, FC7 |
| R10 floor-standing, movable | FP6, FC1.2 |
| R11 emulation | FP1.11 |
| R12 motion | FP4 |
| R13 gamepad storage | FP5 |
| R14 open plans, logbook | FC6, FC7 |
| R15 drawer control panel | FP3 |
| R16 animated digital model | FC8 |
| R17 printed scale model | FC9 |

## Glossary

| Term | Definition |
|---|---|
| ADR | Architecture Decision Record: a note that records a design decision |
| Flexibility (F0–F3) | Room for negotiation on a level, from mandatory (F0) to wish (F3) |
| FP / FC | Primary function (reason to exist) / constraint function (imposed limit) |
| glTF | Open 3D scene format for the web, able to carry animations |
| Gyroscope | Rotation sensor in Joy-Cons and some gamepads |
| LOD | Level of detail of a 3D model |
| IR sensor bar | Row of infrared LEDs the Wiimote camera uses as a reference |
| STEP | Open CAD exchange format |
| XInput | Standard gamepad interface on Windows, recognised by most emulators |
