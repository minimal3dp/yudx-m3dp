# yudx-m3dp

Working files for converting a Voron 2.4 350 to the [YUDX tool changer](https://github.com/dumplinglab/YUDX-tool-changer) on Klipper, documented for Minimal 3DP.

- **Live build guide (published view, updated from this folder):** https://claude.ai/artifact/UjD1sAbv8oz54vWzoJhhjs — `docs/yudx-build-guide.md` is a snapshot (rev 34, 2026-11-27).
- **Current phase:** 2 (Source). Option A **v2** dock brackets (integrated Z belt clamp) ready to test print after the checks below.
- **Latest build notes:** `docs/build-notes/2026-12-01_option-a-v2-integrated-z-clamp.md`, `docs/build-notes/2026-12-01_door-buffer-selection.md`
- **This folder is the source of truth.** The claude.ai project docs and the build-guide artifact are updated from it.
- Version control: this folder is its own private git repo (large third-party STEPs are git-ignored). Fork target: `minimal3dp/YUDX-tool-changer`, branch `m3dp`; finished build notes are copied into the fork's `docs/`.

## Layout

| Folder | Contents |
|---|---|
| `docs/yudx-build-guide.md` | Snapshot of the full build guide (dossier) |
| `docs/build-notes/` | Dated notes per solved problem: problem, cause, fix, files changed |
| `docs/project-notes/` | Research findings, 4-tool buy list, dock CAD study, Option A bracket design |
| `cad/option-a-brackets/v2/` | **Current** dock-bar brackets: replace the stock upper Z belt clamp, 400 mm 2020 bar. STEP, STL, parametric build123d source |
| `cad/option-a-brackets/archive-v1/` | Superseded v1 brackets (sat on top of the stock clamp, M5x25 screws) |
| `cad/option-a-brackets/archive-v0/` | Superseded v0 brackets (bar cut to 409 mm) |
| `cad/reference/` | Third-party CAD: Discord corner bracket, Monolith gantry export, DraftShift DoorBuffer V2 STLs (350, stock door, chosen door spacer) |
| `drawings/current/` | Drawings that match the current design. Layout sheets (side section, top view, usable Y) are still valid for v2; bracket render is `option-a-v2_bracket-on-corner.png` |
| `drawings/superseded/` | Earlier sheets kept for the write-up (v0 and 250-model sheets have wrong bar height and travel numbers; v1 bracket render) |
| `scripts/` | build123d / matplotlib scripts that produced the analysis and drawings |
| `data/cad-bounding-boxes/` | Global part bounding boxes extracted from each STEP (JSON) |
| `data/checks/` | Dated clearance and Z-headroom check logs (`YYYY-MM-DD_<subject>.txt`) |
| `photos/` | Printer photos (front-left gantry corner, 2026-11-27) |
| `klipper/` | printer.cfg snapshots (`printer-config/YYYY-MM-DD/`) and tool-change macros (`macros/<name>_vN.cfg`) — Phase 6 |
| `print-profiles/` | Slicer settings per printed part — Phase 3 |
| `test-logs/` | Tool-change, calibration and reliability runs — Phases 7–8 |
| `content/` | Minimal 3DP drafts — Phase 9 |
| `SOURCES.md` | Every third-party source: link, version used, license, credit lines for videos. Generated from `data/sources.json` |
| `SYNC-PENDING.md` | Files made while this folder was unreachable, waiting to be copied in |
| `docs/project-instructions.md` | Text of the claude.ai project instructions that make this folder the source of truth |

## Not stored here (large, re-downloadable)
- Voron 2.4 r2 250 assembly STEP (241 MB): https://github.com/VoronDesign/Voron-2/tree/Voron2.4/CAD
- Voron 2.4 r2 350 assembly STEP (hartk1213): https://github.com/hartk1213/MISC/tree/main/Voron%20Mods/Voron%202-Trident/2.4/350_CAD_assembly
- hartk1213 INDX reverse gantry: `~/Downloads/bondtech-indx-reverse-mounted-gantry-for-voron-v24-model_files` (Printables 1762005)
- YUDX repo and wmac001 reverse fork: `~/development/YUDX-tool-changer`, https://github.com/wmac001/YUDX-tool-changer-reverse

## Sources and latest files
- Every third-party file, design or idea gets an entry in `data/sources.json` (link, author, version, license, credit line). Then run `python3 scripts/sources.py render`.
- Before using or printing third-party files, run `python3 scripts/sources.py check`. It reports `OK` or `UPDATED` per file and whether `~/development/YUDX-tool-changer` is behind upstream. After pulling new files: `python3 scripts/sources.py accept <id>`.
- Video descriptions: copy the credit block from `SOURCES.md`.

## Naming
- Versions: `cad/<part>/vN/` is current, `archive-vN/` is superseded. File names end in `_vN`.
- Notes, logs and photos start with the date: `YYYY-MM-DD_<subject>`.
- Drawings: `<option>-<version>_<view>.png`; move them to `drawings/superseded/` when a design changes.

## Bracket status
Draft **v2**, inferred from CAD, **not yet test printed**. Before printing:
1. Check `position_max` in `[stepper_z]`. v2 (and v1) cut about 13.5 mm of mechanical Z headroom under the top Z idler; the nozzle is capped at about Z 336 (inferred).
2. Compare the 2026-11-27 corner photos with the CAD clamp: 20 × 28 mm, M5 screws 15.5 mm apart.
3. Measure the bar's real length.
4. Installing v2 releases each Z belt end: support the gantry, mark the tooth, re-clamp on the same tooth, then QGL.
5. Door spacer: DraftShift DoorBuffer V2 (20 mm), `cad/reference/draftshift-doorbuffer-v2_350_stock-door_short/`. Confirm the printer has the stock Voron door.
Details: `docs/project-notes/yudx-optionA-bracket-design.md`.
