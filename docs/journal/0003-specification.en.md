# 0003 — Complete specification

| | |
|---|---|
| **Date** | 2026-11-24 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Done (specification v0.1 to be validated) |

## Goal
Write a complete specification that serves as the basis for the animated 3D digital
model and the printed scale model, and add the project owner's new requests.

## Project owner's new requests

| ID | Decision | Reason |
|---|---|---|
| D9 | The control panel (joysticks, buttons) **slides out like a drawer**, very rigid, with no tipping at the panel. | Bring the controls to the player without compromising stability. |
| D10 | The specification must lead to a **3D view of the project with the cabinet closing animation**. | Visualise and share how it works before building. |
| D11 | Be able to **print a simplified scale model** to handle the cabinet folding. | Validate the kinematics by hand, at low cost. |

## What was done
- Wrote the [specification](../specification.md) v0.1 (EN/FR), following the structure
  of a functional specification: context, scope, need diagram, use scenarios,
  life-cycle situations, functional analysis (6 primary functions, 9 constraint
  functions), characterisation with criteria, levels and flexibility, deliverables,
  acceptance tests, risks, assumptions, traceability, glossary.
- The drawer panel is characterised as **FP3**: 150–300 mm travel, ≤ 1 mm deflection
  under 2 × 150 N, no perceptible play, 750 N at the front edge with no damage or
  tipping, closing impossible while it is out.
- The digital model is characterised as **FC8**: open parametric model, six states
  (E0 to E5), animation of the full sequence, video and 3D viewer in the
  documentation, collision check, ergonomic manikins, levels of detail.
- The printed model is characterised as **FC9**: 1:5 scale (1:10 variant), parts that
  fit a 220 × 220 mm bed, generated from the same model, validates kinematics but not
  strength.
- The concept moves to R1–R17 and D1–D11; the study, safety, roadmap and docs home
  page point to the specification.

## Findings
- Numeric levels are starting proposals, to be confirmed by the study, calculation
  or testing. Standard references (EN 16122, EN 14749, anti-pinch gaps) must be
  checked against the texts.
- The drawer panel moves the centre of gravity forward: stiffness and no-tipping
  become major selection criteria in the study.
- A credible drawer front can strengthen the "sideboard" look in cabinet mode.

## Files produced or changed
- `docs/specification.fr.md`, `docs/specification.en.md` (new).
- `docs/concept.*`, `docs/study-hybrid-concept.*`, `docs/safety.*`, `docs/roadmap.*`, `docs/index.*`.
- `docs/journal/index.*`, `mkdocs.yml`, `README*`, `CHANGELOG.md`.

## Open questions
- Validation of specification v0.1 by the project owner (levels and flexibility).
- Assumptions H1 to H4, questions Q1 to Q5 of the specification.

## Next step
Validate the specification, then start the study: functional breakdown and
morphological chart, with a first LOD0 digital model of the concepts.
