# Build note: Option A v2, dock-bar bracket with the Z belt clamp built in (2026-12-01)

**Phase:** 2 (Source) → feeds Phase 3 (Print) and 4 (Mechanical assembly)
**Status:** design done (draft v2), test print pending. Supersedes v1.

## Problem
The v1 bracket stacked on top of the stock upper Z belt clamp. That had three costs:
- Bar height depended on the real clamp height (CAD 10.4 mm above the extrusion), which hadn't been measured.
- The clamp screws had to be swapped for M5x25.
- The arm crossing in front of the Z belt was only 7.8 × 12.8 mm (about 100 mm²).

Reviewing front-bar designs on Printables turned up Tyler Krick's INDX adapter mod (Printables 1801616). It replaces the Z belt clamp instead of stacking on it.

## Cause
In v1, the bracket and the stock clamp were two separate printed parts in the height stack, joined by a thin neck. The neck had to fit between the Z belt and the front-idler tensioner.

## Fix
- The bracket base is now a copy of the stock "Z Belt Clamp Upper": 20 × 28 × 5.2 mm, two 5.4 mm holes 15.5 mm apart, 0.6 mm belt recess (opened through at the outboard end).
- The stock M5x16 BHCS are reused. Their heads seat at the stock height in 10.5 mm counterbores, so thread engagement is unchanged.
- Bar height now depends only on the front idler top.
- The arm is a 12 mm deck over the tensioner, 32 mm wide. Its smallest section is about 340 mm².
- Bar holder, bar position and dock layout are unchanged from v1.

## New finding: top Z idler limits Z travel (v1 too)
- The top Z idler's pulley block sits above the front-idler tensioner. In stock form, the tensioner axle head touches it first: the gantry can rise 327.6 mm above the CAD pose.
- v2 reaches 314.1 mm, about 13.5 mm less. v1 crosses the same spot, so it almost certainly loses about the same (inferred).
- A version that keeps full stock travel only has room for a 5.5 × 6 mm link, which is no stronger than v1. Rejected.
- Inferred: the nozzle is then capped at about Z 336. Check `position_max` in `[stepper_z]`.

## Install note
Removing the stock clamp releases that Z belt end. Support the gantry, mark the belt tooth at the clamp edge, and re-clamp on the same tooth. Do one corner at a time, then run QUAD_GANTRY_LEVEL.

## Files changed
- `cad/option-a-brackets/v2/`: left/right STEP + STL and `yudx_optA_brackets_v2_build123d.py` (new, current)
- `cad/option-a-brackets/archive-v1/`: v1 moved here
- `drawings/current/option-a-v2_bracket-on-corner.png` (new); `drawings/superseded/option-a-v1_bracket-on-corner.png` (moved)
- `scripts/cad_walk_leaf_breps.py`, `scripts/bracket_v2_clearance_and_headroom_check.py`, `scripts/zidler_ceiling_map.py`, `scripts/render_bracket_v2_on_corner.py` (new)
- `data/checks/2026-12-01_*` (check log and ceiling map, new)
- `docs/project-notes/yudx-optionA-bracket-design.md` (v2 section, front-bar review)

## Next
1. Read `position_max` in `[stepper_z]` in printer.cfg.
2. Compare the 2026-11-27 corner photos against the CAD clamp (20 × 28 mm, screws 15.5 mm apart).
3. Measure the real bar length.
4. Test print the left bracket in ASA, top face down, and trial-fit with the gantry on supports.
