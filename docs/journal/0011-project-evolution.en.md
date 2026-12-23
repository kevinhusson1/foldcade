# 0011 — Retracing the project's evolution

| | |
|---|---|
| **Date** | 2026-12-23 |
| **Milestone** | v0.0 Design study |
| **Authors** | Project owner · AI assistant (Claude) |
| **Status** | Done |

## Goal
Be able to tell the whole story later, notably in videos: the design, the prototype, then the
final version.

## Requests from the owner

| ID | Request | Reason |
|---|---|---|
| D28 | Every step and every version is kept, including the ideas set aside. | Show what was tried, not only the result. |
| D29 | The GitHub repository is organised to retrace this evolution. | Prepare presentation videos. |

## What was done
- **[Project evolution](../evolution.md)**: the versions side by side in images, a summary of
  the steps, the ideas set aside, and what to film at the time.
- **One Git tag per step**, `iter-0001` to `iter-0011`: the repository reopens as it was, with
  its print files and drawings.
- **[Logbook](index.md) rules** completed: tags, photos, variants set aside.
- Repository front page: an animation and a direct link to the evolution.

## Findings
1. **One version was at risk.** The print files of step 0008 were replaced by those of 0009, in
   the same place. They were still in the Git history, but with no marker to find them. The
   `iter-0008` tag makes them one click away.
2. **The two fronts of step 0009** only existed as temporary files. They are now in
   `docs/viewer/iter-0009/facade-options/`.
3. **Steps 0001 and 0002** were saved together: their two tags point to the same version of the
   repository.
4. **No copied folders.** Duplicating the fabrication files at each step would weigh the
   repository down, and someone could print an old version by mistake.

## Files produced or changed
- `docs/evolution.*` (new), `docs/journal/index.*`, `docs/index.*`, `mkdocs.yml`, `README.md`,
  `README.fr.md`, `hardware/README.md`, `assets/README.md` (new), `CHANGELOG.md`.

## Next step
Print the test plate of the scale model and build the prototype, photographing each step.
