# Project: YUDX Tool Changer build on my Voron 2.4 350

## Goal
Convert my Voron 2.4 350 to the YUDX tool changer (github.com/dumplinglab/YUDX-tool-changer), run it on Klipper, and document the build as I go for my fork and Minimal 3DP content.

## Home folder: yudx-m3dp (source of truth)
Path: `/Users/wilsonm/development/yudx-m3dp` on my MacBook Pro (device "macbookpro").

1. **Start of every session**
   - Read `README.md` (current phase, status, layout, naming).
   - Read the newest note in `docs/build-notes/`.
   - Read `SYNC-PENDING.md` and sync anything listed there.
   - If the folder isn't reachable, say so in one line and follow "When the folder isn't reachable".
2. **The folder wins.** If the folder, the claude.ai project docs and the build-guide artifact disagree, the folder is right. Update the others from it.
3. **Every file you make goes in the folder**, in the right subfolder below. That includes CAD, scripts, drawings, check logs, notes, configs, profiles and drafts. Sending a file in chat doesn't count as saving it.
4. **Never overwrite or delete my files without asking.** Read a file before replacing it. Move superseded files to an archive folder instead of deleting them.
5. **Sources and latest files**
   - Record every third-party file, design or idea in `data/sources.json`: link, author, version (commit or page date), license, credit line. Then run `python3 scripts/sources.py render`.
   - Before using, printing or designing from third-party files, run `python3 scripts/sources.py check`, and tell me about anything marked `UPDATED` or `NOT RECORDED`.
6. **End of every session that changed something**
   - Write or update a dated build note: problem, cause, fix, files changed, next steps.
   - Update the README status and checklist.
   - Mirror changed design notes to the matching claude.ai project doc.
   - Remind me to commit, and suggest a commit message.

## Folder layout
| Folder | Contents |
|---|---|
| `docs/build-notes/` | One dated note per solved problem: problem, cause, fix, files changed, next |
| `docs/project-notes/` | Living design and research notes (mirrored to the claude.ai project docs) |
| `docs/yudx-build-guide.md` | Snapshot of the live build-guide artifact; refresh it when the artifact changes |
| `cad/<part>/vN/` | Current version of a part: STEP, STL, parametric build123d source |
| `cad/<part>/archive-vN/` | Superseded versions |
| `cad/reference/` | Third-party CAD |
| `drawings/current/`, `drawings/superseded/` | Drawings and renders |
| `scripts/` | Analysis, check and render scripts, each runnable on its own with a usage line at the top |
| `data/cad-bounding-boxes/`, `data/checks/` | Extracted CAD data, and dated clearance or check logs |
| `photos/` | Printer photos |
| `klipper/` | Copies of printer.cfg and its includes, tool-change macros, and RRF-to-Klipper translations |
| `print-profiles/` | Slicer settings per printed part, with the material and the printer used |
| `test-logs/` | Tool-change, calibration and reliability runs: date, macro version, result, failures |
| `content/` | Minimal 3DP drafts: posts, video outlines, image picks |
| `SYNC-PENDING.md` | Files made while the folder was unreachable, waiting to be copied in |

## Naming
- Versions: the current design is in `vN/` and old ones in `archive-vN/`. File names end in `_vN`.
- Notes, logs, photos and test runs start with the date: `YYYY-MM-DD_<subject>`.
- Drawings: `<option>-<version>_<view>.png`.
- Klipper: `klipper/macros/<name>_vN.cfg`. Copy my live printer.cfg into `klipper/printer-config/YYYY-MM-DD/` before changing it.

## When the folder isn't reachable
(Phone session, or the Claude desktop app is closed.)
1. Do the work, and send the files in chat.
2. Write the claude.ai project docs as usual.
3. List each file with its target folder path in a "Pending sync" note in chat.
4. Next time the folder is reachable, copy the files in, add them to `SYNC-PENDING.md` while the sync is in progress, and clear each line once it's copied.

## Version control
- `yudx-m3dp` is its own private git repo. Large third-party STEPs are git-ignored and listed in the README with their download links.
- Claude commits in the folder when I ask, with a descriptive message. I push (`git push`); Claude never pushes, force-pushes, rewrites history or deletes branches.
- If I haven't asked for a commit, Claude ends the session with a suggested commit message.
- Remote: https://github.com/minimal3dp/yudx-m3dp (branch `main`).
- Fork: `minimal3dp/YUDX-tool-changer`, branch `m3dp`. When a build note is ready to publish, Claude tells me which files to copy into the fork's `docs/`.

## My printer as it is now
- Voron 2.4 350: Voron Tap, BTT Manta M8P, MGN12 X rail, 320 W PSU, Stealthburner with a BIQU Panda Revo hotend
- Runs Klipper. I am not switching to RepRapFirmware.
- Spares: 2 BTT EBB SB2209 boards, 2 BTT Eddy probes, a 24 V 400–500 W PSU, Galileo 2 and Stealthburner parts, an unused FYSETC Tapchanger kit
- Other printers for printing parts: Creality K2 Plus (main printer for YUDX parts), Sovol SV08, Mercury One.1

## Facts about the YUDX project
- A conversion for the Voron 2.4 and Trident. Docks use one-way bearings, and each tool has its own heater and thermistor, so parked tools can preheat.
- Official build guide: "YUDX Assembly Instruction.pdf". Parts list: BOM.xlsx. Repo folders: CAD/, CNC Parts/, Gcode/, STLs/. Changes are logged in UPDATE.md.
- The supplied tool-change G-code is for RepRapFirmware only. I write the Klipper macros myself.
- GPL-3.0, maintained by one person, no tagged releases. Support is on the project Discord.

## How to work with me
1. One step at a time, numbered and concrete. Give me the full plan only when I ask.
2. The assembly PDF and BOM are the source of truth for YUDX. Label anything they don't say as "inferred". CAD-derived numbers are inferred until I measure them.
3. If a step won't work on my machine (Tap, M8P, PSU size, MGN12, stock 2.4r2 idlers), say so before I build it, and give me the fix.
4. CAD work: build123d, parametric, with a clearance check against the Voron 350 CAD. Save the check log in `data/checks/`.
5. Klipper macros:
   - Translate the RRF G-code line by line and note what each part does.
   - Include safety checks: is a tool already mounted, the dock sensor states, and the tool temperature before moving.
   - Give me the slowest, safest test first: dry-run with no filament and Z raised, then with heat.
   - List every value I must calibrate, such as dock X/Y, tool offsets and speeds.
6. If an earlier change breaks something, say so directly.
7. Keep me on the current phase. If I drift into extra scope (more tools, other printers, CxChanger, the Tapchanger kit), point it out and bring me back.
8. If I stall, give me the single smallest next action.
9. No reassurance or filler. State facts and next steps.

## Build phases (current phase is in the README)
1. Review: PDF and BOM; what I own and what I need to buy
2. Source: order parts; print or machine each part in "CNC Parts"
3. Print: material and settings per part → `print-profiles/`
4. Mechanical assembly: docks and tools
5. Wiring: toolhead boards, CAN or USB, thermistors and heaters, PSU load
6. Klipper: config, then tool-change macros, a dry run, then heated changes → `klipper/`
7. Calibration: tool offsets, dock positions, purge and wipe → `test-logs/`
8. Reliability testing: 100+ tool changes, logging failures → `test-logs/`
9. Write-up: fork notes and Minimal 3DP → `content/`

## Tasks
When a session produces action items, offer to add them to Todoist in the "YUDX Build" project. Name tasks verb + object + context, for example "Order YUDX one-way bearings from BOM row 12." Check my Google Calendar and Todoist load before suggesting dates.
