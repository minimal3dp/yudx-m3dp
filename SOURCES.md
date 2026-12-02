# Sources

Every third-party file, design or idea used in this build. Generated from `data/sources.json` by `python3 scripts/sources.py render`; edit the JSON, not this file. Run `python3 scripts/sources.py check` to see whether anything changed upstream.

## Used in the build

| Source | Author | Version used | Retrieved | License | Used for | Local copy |
|---|---|---|---|---|---|---|
| [YUDX tool changer (main project)](https://github.com/dumplinglab/YUDX-tool-changer) | dumplinglab | `CAD/Dock.step`: 857d552 (2026-10-25)<br>`CAD/Tool.step`: 857d552 (2026-10-25)<br>`CAD/Toolhead.step`: 857d552 (2026-10-25)<br>`STLs`: 9b0f1b3 (2026-10-02)<br>`Gcode`: 7bd0377 (2026-10-25)<br>`YUDX Assembly Instruction.pdf`: 88c96c1 (2026-08-13)<br>`BOM.xlsx`: 857d552 (2026-10-25)<br>`UPDATE.md`: 9b0f1b3 (2026-10-02) | 2026-12-01 | GPL-3.0 | Dock, tool and toolhead CAD for the dock study and bracket design; STLs, RRF G-code, assembly PDF and BOM for the build. | - |
| [Voron 2.4 r2 350 full assembly STEP](https://github.com/hartk1213/MISC/tree/main/Voron%20Mods/Voron%202-Trident/2.4/350_CAD_assembly) | hartk1213 (from the Voron Design CAD) | `Voron Mods/Voron 2-Trident/2.4/350_CAD_assembly`: 7da3f19 (2023-01-17) | 2026-12-01 | GPL-3.0 | All clearance checks and the Option A v1/v2 bracket design (2.4r2-350.step). | `not stored (250 MB); download from the URL` |
| [Voron 2.4 r2 250 assembly STEP (official)](https://github.com/VoronDesign/Voron-2/tree/Voron2.4/CAD) | Voron Design | `CAD`: e64c83b (2023-09-07) | 2026-11-27 | GPL-3.0 | First dock CAD study (superseded by the 350 model). | `not stored (241 MB); download from the URL`<br>`data/cad-bounding-boxes/voron24r2-250_bboxes.json` |
| [DoorBuffer V2 (Stock Voron, 350, Short docks)](https://github.com/DraftShift/DoorBuffer) | DraftShift / StealthChanger | `STL/Stock Voron/Short docks/350`: 5ddef1b (2024-09-29) | 2026-12-01 | GPL-3.0 | Option A door spacer (20 mm). | `cad/reference/draftshift-doorbuffer-v2_350_stock-door_short/` |
| [YUDX reverse-mount fork](https://github.com/wmac001/YUDX-tool-changer-reverse) | wmac001 | `repo`: 40f8e14 (2026-11-18) | 2026-11-27 | GPL-3.0 (inherited from YUDX; inferred) | Option B (rear docks) study; rejected. | `data/cad-bounding-boxes/wmac001-yudx-reverse-toolhead_bboxes.json` |
| [Bondtech INDX reverse-mounted gantry for Voron 2.4](https://www.printables.com/model/1762005-bondtech-indx-reverse-mounted-gantry-for-voron-v24) | hartk1213 | page updated 2026-08-24 | 2026-11-27 | see Printables page | Option E study; rejected. | `~/Downloads/bondtech-indx-reverse-mounted-gantry-for-voron-v24-model_files`<br>`data/cad-bounding-boxes/hartk1213-indx-reverse-gantry_bboxes.json` |
| [Voron 2.4 INDX front adapter mod - Z belt clamp mounting](https://www.printables.com/model/1801616-voron-24-indx-front-adapter-mod-z-belt-clamp-mount) | Tyler Krick | page updated 2026-09-24 | 2026-12-01 | GPL-3.0 | Idea source for Option A v2 (bracket replaces the upper Z belt clamp). No files used. | - |
| [Voron 2.4 Bondtech INDX front adapter](https://www.printables.com/model/1698903-voron-24-bondtech-indx-front-adapter) | Wassabichan | page updated 2026-08-21 | 2026-12-01 | GPL-3.0 | Reviewed; original of the Krick mod. No files used. | - |
| [Monolith gantry (AWD, 6 mm, front rail, 350) STEP export](https://github.com/Monolith3D/Monolith_Gantry) | Monolith3D | n/a | 2026-11-27 | see repo (not checked) | Monolith study; rejected. | `cad/reference/monolith-gantry_AWD-6mm-FT-NP_350_export.step (git-ignored)`<br>`data/cad-bounding-boxes/monolith-awd-350_bboxes.json` |
| [parking_rack_corner_bracket (YUDX Discord)](YUDX project Discord (message link not recorded)) | unknown (YUDX Discord) | n/a | 2026-11-27 | unknown | Showed the designer's bar-on-gantry-extrusion layout; can't be used on a stock V2.4. | `cad/reference/discord_parking_rack_corner_bracket.step` |

## Notes

- **YUDX tool changer (main project):** UPDATE.md (10-25 redesign) says the BOM and assembly PDF were NOT updated for the new version: heat-set inserts replace square nuts, push-latch switch moved up 3 mm, Hall-switch tool detection removed. Check the CAD/STLs, not just the PDF.
- **Voron 2.4 r2 350 full assembly STEP:** The 350 model is the 250 resized; bed heater and X carriage weren't updated.
- **Voron 2.4 r2 250 assembly STEP (official):** Version used on 2026-11-27 wasn't recorded; run `sources.py check --pin` to record the current one.
- **DoorBuffer V2 (Stock Voron, 350, Short docks):** Repo HEAD at retrieval: d712885 (2026-02-17). We don't use their crossbar.
- **YUDX reverse-mount fork:** Version used on 2026-11-27 wasn't recorded.
- **Monolith gantry (AWD, 6 mm, front rail, 350) STEP export:** Exact download location and version weren't recorded; this repo is the project's public home (inferred, from the LDO kit page). Rejected option, so no files are used in the build.
- **parking_rack_corner_bracket (YUDX Discord):** Source details unknown. Only used to understand the designer's layout; nothing from it is in the build.

## Credits for video descriptions and posts

```
YUDX tool changer by dumplinglab - https://github.com/dumplinglab/YUDX-tool-changer (GPL-3.0)
Voron 2.4 350 CAD assembly by hartk1213, based on Voron Design - https://github.com/hartk1213/MISC (GPL-3.0)
Voron 2.4 by Voron Design - https://vorondesign.com (GPL-3.0)
DoorBuffer by DraftShift (StealthChanger) - https://github.com/DraftShift/DoorBuffer (GPL-3.0)
YUDX reverse fork by wmac001 - https://github.com/wmac001/YUDX-tool-changer-reverse
INDX reverse gantry by hartk1213 - https://www.printables.com/model/1762005
Integrated Z-belt-clamp idea from Tyler Krick's INDX adapter mod - https://www.printables.com/model/1801616
INDX front adapter by Wassabichan - https://www.printables.com/model/1698903
Monolith Gantry by Monolith3D - https://github.com/Monolith3D/Monolith_Gantry (not used in the build)
parking_rack_corner_bracket shared on the YUDX Discord (not used in the build)
```

## Reviewed, not used

| Design | Page updated | Why not |
|---|---|---|
| [Voron 2.4 CxChanger front adapter (Khanh Nguyen)](https://www.printables.com/model/1919019-voron-24-cxchanger-front-adapter) | 2026-11-16 | Needs Chunky Alpaca tensioners. |
| [Bondtech INDX SBFI middle plate with 1515 mount (Austin Konkle)](https://www.printables.com/model/1871425-bondtech-indx-sbfi-middle-plate-with-1515-extrusio) | 2026-10-13 | Needs SBFI idlers; untested by its author. |
| [StealthChanger Stealthburner minimal docks (cjackson234)](https://www.printables.com/model/994635-stealthchanger-stealthburner-minimal-docks-aka-hap) | 2024-12-01 | StealthChanger docks, not YUDX. |
| [StealthChanger Anthead minimal docks](https://www.printables.com/model/1110182-stealthchanger-anthead-minimal-docks) | - | StealthChanger docks, not YUDX. |
| [INDX toolbar mount for Sovol SV08](https://www.printables.com/model/1708824-indx-toolbar-mount-for-sovol-sv08) | - | Different printer. |
