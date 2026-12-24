<div align="center">

# FoldCade

**An open-source arcade cabinet that disappears into your living room.**
**Une borne d'arcade open source qui se fond dans votre salon.**

🇬🇧 English · [🇫🇷 Français](README.fr.md)

![status](https://img.shields.io/badge/status-concept-orange)
![hardware](https://img.shields.io/badge/hardware-CERN--OHL--P--2.0-blue)
![software](https://img.shields.io/badge/software-MIT-green)
![docs](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey)

![The cabinet opens, flips and becomes an arcade](docs/viewer/iter-0018/renders/sequence.gif)

**[See the whole project evolve, version by version →](docs/evolution.en.md)**

</div>

## What is FoldCade?

FoldCade is a fully documented, buildable and **hackable** 2-player arcade
cabinet. Its signature idea: the arcade unit **folds away** and sits on a wooden
storage cabinet, so that when you are done playing, the room just shows a nice
piece of furniture — an arcade machine *hidden in plain sight*.

It is a deliberate **mix of two inspirations**:

1. a **modern, closable cabinet** (stand-up arcade on a storage base with double
   doors, room for a console and cables inside), and
2. a **homemade "hidden arcade" build** that shows how to make such a machine with
   common tools.

The goal is a **clean, original proposal** — not a copy: open plans, an honest
bill of materials and a build guide anyone can follow.

> **Status: concept / pre-v0.1.** Nothing here is validated yet. See the
> [roadmap](docs/roadmap.en.md). Do not build from unreleased plans.

## Goals

- ✅ 2 players, 1 joystick and 6 to 8 buttons each, start/coin buttons
- ✅ **Floor-standing, movable** cabinet, no wall fixing
- ✅ **Powerful PC**: all retro consoles, PS3, Xbox 360, Switch, maybe PS4
- ✅ **Motion controls**: real Wiimotes and a built-in sensor
- ✅ Screen, speakers and computer hidden or protected when folded
- ✅ Gamepad storage and charging inside the cabinet
- ✅ Rigid **drawer control panel** that brings the controls to the player
- ✅ **Animated 3D model** and **printable scale model** to handle the transformation
- ✅ Buildable with **basic tools and a 3D printer**, no CNC
- ✅ Bilingual documentation (EN / FR), BOM with alternatives and prices
- ✅ Safety-first: mains power, heat, stability, pinch points are documented
- ✅ Public **logbook**: every iteration stays visible

## Repository map

| Path | Content |
|---|---|
| [`docs/evolution.en.md`](docs/evolution.en.md) | **Start here**: every version, side by side |
| [`docs/decisions.en.md`](docs/decisions.en.md) | Every decision, who made it, and the changes of mind |
| [`docs/journal/`](docs/journal/index.en.md) | Logbook: the story and decisions, step by step |
| [`docs/viewer/`](docs/viewer/) | 3D views, images and animations of each iteration |
| [`docs/`](docs/index.en.md) | Documentation site (MkDocs, EN + FR) |
| [`hardware/`](hardware/) | Current CAD, cutting plans, 3D prints, electronics, BOM |
| [`software/`](software/) | System image notes, configuration, scripts |
| [`assets/`](assets/) | Renders and photos |
| [`.github/`](.github/) | Issue templates, CI |

Each step has its own tag, from `iter-0001` on: pick one in the branch menu to see the
repository as it was.

## Get started

1. Read the [concept](docs/concept.en.md), the [specification](docs/specification.en.md), the [logbook](docs/journal/index.en.md) and the [safety rules](docs/safety.en.md).
2. Follow the [roadmap](docs/roadmap.en.md) and pick a *good first issue* in the Issues tab.
3. When released: download the v0.x package from **Releases** (cutting plans, BOM, STL).

## Contributing

All skills are welcome: woodworking, CAD, electronics, software, translation,
photography. See [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md).

## License & attribution

Free and open, **commercial use allowed — as long as you credit the source.**
Details in [LICENSE.md](LICENSE.md) and [ATTRIBUTION.md](ATTRIBUTION.md).

| Hardware | Software | Docs & media |
|---|---|---|
| CERN-OHL-P-2.0 | MIT | CC BY 4.0 |

This project ships **no games and no ROMs**. See the [legal notes](docs/legal.en.md).
