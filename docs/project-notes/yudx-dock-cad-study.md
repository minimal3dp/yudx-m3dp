# YUDX dock CAD study (build123d, 2026-11-27)

> **Partly superseded.** The bar height (83–103 mm above the nozzle), the "15 mm more forward travel" and the "30 mm past the door" figures in the Option A section below were wrong. See `yudx-optionA-bracket-design.md` for the corrected v1 layout: bar 65.6–85.6 mm above the nozzle tip, no extra travel, bed moved back about 10 mm, docks about 14 mm past the door. The usable-Y figures for options B and D (E in the build guide) still stand.

Inputs:
- Voron 2.4 r2 assembly STEP: the 250 model, and the **350 model** (hartk1213/MISC, 2.4r2-350.step).
- YUDX repo CAD: Toolhead, Dock, Tool.
- wmac001 reverse fork CAD (`CAD/Reverse Mount/YUDX - Toolhead - Reverse.step`, plus STLs in `STLs/Reverse Mount/Printer specific/Voron2.4 MGN12 Reverse/`).
- hartk1213 "Bondtech INDX Reverse mounted Gantry for Voron V2.4" STEP (Printables 1762005, updated 2026-08-24). It is modelled in the same coordinates as hartk's 350 CAD.

Coordinates: Y = 0 at the bed plate's front edge, Z = 0 at the bed top.

The 350 model looks like the 250 model resized. Some parts were not updated: the bed heater, the "10in_Bed" part name, and the X carriage. The frame, gantry, bed plate, idlers, B drives and panels are all at their 350 positions.

## Front geometry (identical in the 250 and 350 models)
- Flex-sheet tab: Y −8 to 0.
- Front frame extrusion: Y −38 to −18.
- Door inner face: Y −32.
- Front idlers: Y −36 to +20, Z +34 to +80 above the nozzle tip, at the X ends only.
- XY joints:
  - Front face is about 20.6 mm in front of the X rail face, and they stop against the idler rear face at Y +20.
  - The YUDX nozzle sits about 38 mm in front of the rail face, so its stock front reach is about Y +3.
- 350 only:
  - Front top extrusion bottom is at Z 452. Front verticals are 470 mm apart on the inside.
  - B drives start at Y 414. Bed rear edge is at Y 354, leaving a 60 mm gap.
  - Rear reach of the forward toolhead is about Y 348 (inferred).

## Usable Y print length by option (350, inferred, ±5 mm) — corrected
| Option | Nozzle can print | Usable Y |
|---|---|---|
| A v1: front docks, bed moved back 10 mm, outside dock X range | 10–348 | about 338 mm |
| A v1: in front of the docks | 40–348 | about 310 mm |
| B: wmac001 reversed toolhead, stock gantry, rear docks | 75–354 | about 280 mm |
| E: hartk1213 INDX gantry with a YUDX head on its rear rail | 86–354 | about 268 mm |

## Option B: rear docks with the reversed toolhead (wmac001)
- The fork's carriage mounts on the stock V2.4 front-face MGN12 rail. The hotend wraps under the X beam and the nozzle sits about 34 mm behind the rail face, about 6 mm behind the beam's rear face.
- The nozzle reaches about Y 75 to 420. That **loses about 75 mm at the front of the bed**.
- The docks fit in the 60 mm gap behind the bed. The parked nozzle needs to be at about Y 358 to 364.
- Rejected.

## Option E: hartk1213 INDX reverse gantry
- Replaces both XY joints, the A/B drive frames, and the rear 2020 (becomes 1515 and doubles as the dock rail).
- The X rail moves to the **rear** face of the X extrusion. Docks sit between the A and B drives, about Y 436 to 470.
- The new joints are deeper (62.9 mm against 48.7), so total nozzle Y travel is about 334 mm, less than the 354 mm bed.
- BFI idlers are a strength mod (belt tension compresses the printed layers). They do not add travel.
- A YUDX head on the rear rail would reach about Y 86 to 420. Rejected: biggest rebuild, smallest print area, unproven with YUDX.

## Option C: frame-fixed docks
- Needs a Z move on every tool change and a rewrite of the macros. Fallback only.

## Monolith gantry (checked 2026-11-27, rejected)
- Removes the stock Z-belt clamps the Option A bracket bolts to.
- AWD front motors leave about 380 mm between them, so a 400 mm bar won't fit.
- Y travel about 332 mm; the front-rail version flips the belts, which limits toolhead compatibility. Out of scope.

## Discord "parking_rack_corner_bracket.STEP" (source unknown)
- 65×45×45 mm. Joins two 2020s at 90°, about 20 mm apart centre to centre. Two M5 slots with 12 mm counterbores per extrusion, giving about 5 mm of adjustment.
- Not in the official repo as of the 2026-10-25 commit.
- Fits the designer's layout (bar lying on the gantry extrusion tops); can't be used on a stock V2.4 because the front idlers cover those spots.
