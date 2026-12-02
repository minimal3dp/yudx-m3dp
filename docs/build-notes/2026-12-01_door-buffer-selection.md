# Build note: door spacer for Option A, DraftShift DoorBuffer V2 (2026-12-01)

**Phase:** 2 (Source) → Phase 3 (Print)
**Status:** chosen, not printed

## Problem
With Option A, the docks reach about 14 mm past the inside of the stock front door. The furthest-in door feature is the latch, at CAD Y −82. A 16–18 mm door spacer was needed and hadn't been designed.

## Cause
The docks hang in front of the gantry and move with it in Z. The front of a parked dock is at CAD Y −96, which is 8 mm in front of the frame's front face (CAD Y −88).

## Fix
Use the DraftShift DoorBuffer V2: Stock Voron, 350, "Short docks" set.
- Every part is 20 mm deep, so the door moves 20 mm forward. Latch to dock front: about 6 mm. Door panel to dock front: about 12 mm. (Inferred from the CAD and the STL thickness.)
- It's an L-shaped frame over the front frame extrusions and doesn't reach into the door opening (corner footprint ~3,500 mm², consistent with 20 mm legs). So it stays out of the docks' path as the gantry moves:
  - Docks use X 47–207 (4 tools) or −33–287 (8 tools). The opening is X −108–362.
  - Dock Z ranges from about −5 to 426 over the full travel. The latches are at Z −55 to −45 and 459 to 469.
- We don't use DraftShift's crossbar, because the YUDX bar is on the gantry. Skip the 2 × M3x20 crossbar screws.
- I picked "Short docks" because its corners are smaller (120 × 130 mm against 160 × 170 mm). Both sets are 20 mm deep. The corner size only matters for DraftShift's own crossbar (inferred).

## Hardware
22 × M3 T-nut, 20 × M3x8 SHCS, 8 × M3 heat-set inserts.

## Files changed
- `cad/reference/draftshift-doorbuffer-v2_350_stock-door_short/` (8 STLs, LICENSE, README)
- `docs/project-notes/yudx-optionA-bracket-design.md` (door section)
- `data/sources.json`, `SOURCES.md` (source link, version and license)

## Next
1. Confirm you have the stock Voron door (not ClickyClack or another mod). Other doors need a different STL set.
2. Print on the Creality K2 Plus (350 mm bed fits the 276 mm parts). Calibrate shrinkage first, then print in ABS or ASA.
