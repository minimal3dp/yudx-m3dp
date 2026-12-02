# YUDX research findings (2026-11-25, dock note updated 2026-11-27)

Full dossier: https://claude.ai/artifact/UjD1sAbv8oz54vWzoJhhjs (snapshot: `../yudx-build-guide.md`)

## Kit purchased (2026-11-26) — All-inclusive kit, $310 (AliExpress)
Contents per listing: YUDX Extruder x1 (assembled, motor included), push latch x32, 4.5 mm silicone sleeve x24, M3x14 hotend screws x48, 4 mm balls x100, microswitch x1, M3 heat-set inserts x100, magnets 15x5x3 x50, Bambu hotend x8, ceramic heater + thermistor x8, 3010 fan x8, 5020 blower x1, 2510 fan x1.
Kit instruction PDF is byte-identical to the repo's assembly PDF (2026-08-13).
Covers all non-FDM parts (CNC, SLS gears, rack) and all BOM electronics/consumables for up to 8 tools.
Not in kit: printed parts (#401-405 carriage, #410-414 per tool/dock), BOM screws #101-#112 (except hotend screws), M3 2020 T-nuts (#224), 2020 extrusion for docks, tool cable/extension wire and connectors.
Heat-set inserts: 100 supplied vs 31 + 8N needed -> 95 at N=8 (5 spare). Kit inserts are smaller diameter than standard Voron inserts (Team FDM Trident build).

## Corrections to project instructions
- Official Klipper macros now exist in Gcode/Klipper/ (whyme12, PR #5, 2026-10-25). Phase 6 = adapt and fix, not write from scratch.
- Tools are Bambu Lab hotends (BOM #218), one per tool. Panda Revo and Stealthburner are not reused.
- One shared NEMA14 extruder on the carriage (BOM #210, Flashforge AD5X motor). Retract past ~3 mm opens the gears.
- Voron Tap is removed: YUDX mounts to the MGN12H block and uses a microswitch under the head as Z probe and bed-mesh probe (designer confirmed on Discord).
- Assembly PDF (2026-08-13) predates version 2026.10: square nuts -> heat-set inserts, latch moved up 3 mm.

## Klipper macro bugs (verified against Klipper source)
1. Without dummy extruder, T0 resolves to "extruder0" -> SYNC_EXTRUDER_MOTION errors after pickup (macros.cfg lines 165-166).
2. RESTORE_GCODE_STATE restores the old tool's G-code offset over the new tool's.
3. Gear open/close E moves run after G90 without M83 -> absolute E if M82 (Klipper default).
4. No temperature checks; pickup E moves are checked against the old tool's temperature.
Discord: dylan9z_ fixed 1-3 and posted macros.cfg (16 KB), toolhead.cfg, tools_calibrate.cfg, tool_X.cfg in help-forum "Klipper config and macros [WIP]" (2026-10-25). Not in GitHub repo. He set min_extrude_temp 0; prefer a temperature check instead.

## Hardware for heaters (Mike also has spare BTT Octopus and Octopus Pro)
- M8P: 4 heater outputs (HE0-HE3), 4 thermistor inputs -> tools 1-4.
- Spare Octopus or Octopus Pro as second Klipper MCU over USB: 4 more heater outputs -> tools 5-8, plus dock fans. Separate hotend power input can take the 400-500 W PSU.
- 8 heaters x 48 W = 384 W if all heat at once; keep simultaneous preheat limited.
- EBB SB2209 spares no longer needed for heater channels.

## Other community findings (2026-11-26)
- Stock carriage takes 6 mm belts; check Voron A/B belt width before printing carriage parts.
- Thermistor: generic 3950 100K. X1C-style hotends preferred (straight JST heater leads). V6 nozzles do not fit.
- Dock depth ~60 mm. Preheat is set in the slicer.
- Printing: all parts need supports; tool_front printed vertically gave poor results (Team FDM Trident build) — use another orientation with painted supports. Build one tool first.
- Wiring: microswitch wires up the centre slot; other wires through the right-hand channel behind the hotend fan, before mounting the extruder.
- Fork wmac001/YUDX-tool-changer-reverse: rear-facing (reverse) mount STLs/STEP, Beacon cut-out fan seat, EBB42 strain relief, per-tool USB strain relief.
- Dock mounting on a Voron 2.4: **settled 2026-11-27 by CAD study — Option A** (front, on the gantry; see `yudx-optionA-bracket-design.md`).
- Still unanswered: tool cable routing (USB-C per tool is one community approach).
