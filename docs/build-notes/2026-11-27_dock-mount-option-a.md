# Build note: where to mount the YUDX docks on a Voron 2.4 350 (2026-11-27)

**Phase:** 2 (Source) → feeds Phase 3 (Print) and 4 (Mechanical assembly)
**Status:** design done (draft v1), test print pending

## Problem
YUDX docks have to stay at nozzle height through a whole print, because a tool change has no Z move (RRF tool files and the Klipper template default `dock_fixed_to_gantry: True`). On a V2.4 the gantry moves in Z, so frame-mounted docks would sit at a different height every layer. The assembly PDF and BOM don't say where the dock bar mounts on a V2.4, and Discord had no answer.

## Cause
The designer's open-frame V2.4 lays the 2020 dock bar on top of the gantry Y extrusions, in front of the X beam (video, and the Discord `parking_rack_corner_bracket`). On a stock V2.4 the front idlers sit exactly on those extrusion tops, so the designer's layout can't be copied.

## Fix
- **Option A (chosen):** dock bar at the front, fixed to the gantry, held by two printed brackets that bolt to the stock front Z-belt clamps. The bar bottom sits level with the gantry extrusion tops, as in the designer's layout.
- Uses the 400 mm 2020 already on hand, uncut. 336 mm free on the bar: 4 docks now, room for 8.
- Bed moves back about 10 mm (flex-sheet tab turned to the side or rear). A 16–18 mm door spacer is needed (not designed yet).
- Usable Y on the 350: about 338 mm, about 310 mm in front of the docks. Rear-dock alternatives give 268–280 mm.
- All numbers are inferred from CAD until the test fit.

Checked and rejected: wmac001 reverse fork (rear docks), hartk1213 INDX reverse gantry, Monolith gantry, Discord corner bracket, frame-fixed docks. Reasons in `../project-notes/yudx-dock-cad-study.md`.

## Files
- `cad/option-a-brackets/v1/` — left/right bracket STEP + STL, parametric build123d source
- `drawings/current/` — side section, top view, bracket on corner, usable-Y chart
- `docs/project-notes/yudx-optionA-bracket-design.md` — full design notes
- `docs/yudx-build-guide.md` — Dock decision section

## Next
1. Measure the front Z-belt clamp: M5 screw spacing (CAD 15.6 mm) and extrusion-top-to-clamp-top height (CAD 10.4 mm).
2. Measure the real bar length.
3. Test print the left bracket and trial-fit with the gantry on supports.
