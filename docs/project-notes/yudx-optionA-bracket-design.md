# YUDX Option A: dock-bar bracket design (v1 2026-11-27, v2 2026-12-01)

Status: **v2 is the current draft. Not printed, not verified on the printer.** Built in build123d from the Voron 2.4 r2 350 CAD (hartk1213/MISC, 2.4r2-350.step) and the YUDX Dock.step. Everything here is inferred from CAD.

Coordinates: X = Voron CAD X. Y = mm behind the **stock** bed plate's front edge (CAD Y + 50). Z = CAD Z with the gantry in its CAD pose (gantry Y extrusions at Z 68 to 88). The v2 script itself uses raw CAD Y (bed front edge at CAD Y −50).

## v2: integrated upper Z belt clamp (2026-12-01)
Idea taken from Tyler Krick's INDX adapter mod (Printables 1801616): the bracket replaces the stock Z belt clamp instead of sitting on it.

**What changed from v1**
- The bracket **replaces "Z Belt Clamp Upper"**. Its base reproduces the stock clamp: a 20 × 28 × 5.2 mm plate with two 5.4 mm holes 15.5 mm apart and the 0.6 mm belt recess. The recess is opened through at the outboard end because the CAD belt tail sticks out past the stock recess.
- The **stock M5x16 BHCS are reused**. They sit in 10.5 mm counterbores, and their heads seat at the stock height (Z 98.4), so thread engagement is the same as stock. No M5x25 needed.
- Bar height now depends on the front idler top (Z 93.2), not on the stock clamp's height. That removes v1 to-verify item 3.
- The arm is a 12 mm deck (Z 102 to 114) over the front-idler tensioner, 32 mm wide in Y. The smallest section along the arm is about **340 mm²**, against about **100 mm²** for the v1 neck (7.8 × 12.8). Sections at X −104 to −78: about 427 mm².
- The bar holder is unchanged: 2 × M5x12 into the top slot, 1 × M5x12 into the rear slot, end stop 0.5 mm from the bar end, bar free from X −41.
- Volume is about 34.5 cm³ per bracket. Print top face (Z 114) down with no supports, in ABS or ASA.

**Clearance checks (v2, left bracket, boolean intersection against the 350 CAD)**
- Gantry parts in the CAD pose: front idler, tensioner (1.0 mm), tensioner axle head (1.6 mm), gantry extrusion, Z joint, Z belt (0.01 mm³ edge contact, same as the stock clamp). No overlap.
- XY joint at its front stop: 14.9 mm.
- Frame parts swept over the gantry's Z travel: Z MGN9 rail (1.0 mm), rail screw heads (2.0 mm), frame vertical (1.0 mm), door hinges, Z carriage. No overlap.
- The right bracket is a mirror and was **not checked separately**. The right side has the Y cable chain and its bridge on the XY joint. Inferred: the chain loop front reaches about CAD Y +6.5 at the front stop, about 36 mm behind the bracket.

**New finding: top Z idler limits Z travel (applies to v1 too)**
- The top Z idler's pulley block (frame-fixed, front-left top corner) sits directly above the front-idler tensioner. In stock form, the tensioner axle head is what touches it first: the gantry can rise **327.6 mm** above the CAD pose.
- Any arm that crosses over the tensioner touches the pulley block first. v2 with a 114 mm top: **314.1 mm**, so about 13.5 mm less.
- v1's neck crosses the same spot at about the same height, so v1 almost certainly has the same loss (inferred; the v1 geometry wasn't re-checked).
- A version that keeps full stock travel was tried. The only route is a 5.5 × 6 mm column between the Z rail and the pulley block, which is no stronger than v1's neck. Rejected. The ceiling map is in `data/checks/2026-12-01_top-z-idler-ceiling-map.txt`.
- Inferred: with the YUDX nozzle at Z 22.4 in the CAD pose, the new limit puts the nozzle at about Z 336. Check `position_max` in [stepper_z] in printer.cfg. If it's above about 330, lower it, or lower TOP_Z in the script and accept a thinner deck.

**Installing v2**
- Removing the stock clamp releases that Z belt end. Support the gantry first, mark the belt tooth at the clamp edge, and clamp it back on the same tooth. Do one corner at a time, then run QUAD_GANTRY_LEVEL.

**Hardware (v2, per printer)**
| Item | Qty |
|---|---|
| 2020 extrusion, 400 mm (owned) | 1 |
| M5x16 BHCS (stock clamp screws, reused) | 4 |
| M5x12 BHCS | 6 |
| M5 T-nut for 2020 | 6 |

**To verify before printing v2**
1. Compare `photos/2026-11-27_front-left-corner_*` against the CAD (idler type, clamp, Z belt position).
2. X rail face to bed front edge with the gantry pushed forward (CAD: 41 mm).
3. Spacing of the two M5 screws on the clamp (CAD: 15.5 mm) and the clamp footprint (CAD: 20 × 28 mm).
4. `position_max` in [stepper_z].
5. Y cable chain or umbilical on the right side.
6. Actual length of the 400 mm bar.

Files: `cad/option-a-brackets/v2/` (STEP, STL, `yudx_optA_brackets_v2_build123d.py`), `drawings/current/option-a-v2_bracket-on-corner.png`, check log and ceiling map in `data/checks/2026-12-01_*`, scripts in `scripts/`. v1 files are in `cad/option-a-brackets/archive-v1/`.

## v1 (superseded by v2)
Revision history:
- v0: bar cut to 409 mm.
- v1: brackets lengthened 5 mm each so Mike's existing **400 mm** 2020 fits uncut. `BAR_LEN` is a parameter in the script.

### Corrections to claude/yudx-dock-cad-study.md
- **Bar height.** A section through the dock mount shows the 2020 sits in a pocket under the dock's top flange, with the M3 T-nuts in the bar's top slot. The bar is 65.6 to 85.6 mm above the nozzle tip, not 83 to 103. That puts the bar bottom level with the top of the gantry Y extrusions (Z 88). This is the designer's layout: the bar lies on the gantry extrusions.
- **Door.** With the bed moved back instead of the gantry reaching further forward, the docks' front face is at Y −46. The door's inner face is at Y −32, so the docks pass the door plane by about 14 mm, not 30. A door spacer of about 16 to 18 mm is needed. **Chosen (2026-12-01): DraftShift DoorBuffer V2, Stock Voron 350 "Short docks" set, 20 mm deep.** Clearance to the dock front: about 6 mm at the latch, 12 mm at the door panel (inferred). See `docs/build-notes/2026-12-01_door-buffer-selection.md`.
- **Bed shift.** The dock's rear edge is at Y +8 and its bottom is 5.5 mm below the nozzle tip, so the bed must start behind Y +9. Move the bed back about 10 mm with the flex-sheet tab turned to the side or rear, or about 18 mm with the tab at the front. No new parts are needed for this.
- **Front band lost to parked tools.** A parked tool's mating face is about 22 mm behind its nozzle (Y +26). A carried tool needs to pass behind it, so in the X range of the docks the nozzle can't print in front of about Y +37 to +40. The Option A usable Y in the earlier table (about 333 mm) is about 310 mm in front of the docks. Options B and D stay smaller.
- **Discord "parking_rack_corner_bracket".** It joins two perpendicular 2020s stacked 20 mm apart. That matches the designer's layout (bar on top of the gantry extrusions). It can't be used on a stock V2.4 because the front idlers cover the extrusion tops where the bar has to sit.

### Layout (same in v2)
- Parked nozzle: Y +4 (1 mm before the XY-joint hard stop at +3).
- Dock bar: 2020, **400 mm, uncut**, X −73 to 327, Y −37 to −17, Z 88 to 108. It runs between the two front idlers, just above the belts. Each bracket has an end stop 0.5 mm from the bar end.
- Free bar between the bracket tongues: X −41 to 295 (336 mm). 8 docks need 320 mm, so 8 still fit with 8 mm to spare each side. 4 docks centred take X 47 to 207.

### v1 bracket
- Sat on top of the stock Z belt clamp; the two stock M5x16 BHCS were replaced by M5x25 BHCS.
- Neck in front of the Z belt about 7.8 mm wide by 12.8 mm tall.
- Depended on the real height of the Z belt clamp (CAD: 10.4 mm above the extrusion).
- Assumes stock 2.4r2 front idlers and Z belt clamps. Not valid for BFI or CNC idlers (v2 has the same limit).

## Front-bar designs reviewed (2026-12-01)
None fits as-is. The YUDX dock needs a 2020 bar with its bottom level with the gantry extrusion top.
- Printables 1801616 (Tyler Krick, INDX adapter, Z belt clamp mount): same mounting spot as Option A, but 1515 bar at INDX height. Source of the v2 integrated-clamp idea.
- Printables 1698903 (Wassabichan, INDX front adapter): 1515, made for CNC gantry parts, needs DoorBuffer, warns Y cable chains collide.
- Printables 1919019 (CxChanger front adapter): needs Chunky Alpaca tensioners instead of stock idlers.
- Printables 1871425 (SBFI middle plate + 1515): needs SBFI, untested by its author.
- StealthChanger docks (994635, 1110182) and the SV08 toolbar (1708824): not relevant.
