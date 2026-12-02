<!-- Exported 2026-11-27 from the Claude doc "YUDX Tool Changer — Research Dossier" (https://claude.ai/artifact/UjD1sAbv8oz54vWzoJhhjs), rev 34. The live doc is the source of truth; this is a snapshot. -->

# YUDX Tool Changer — Research Dossier

Nov 25, 2026 · @Mike Wilson

## Key findings that change the build plan

YUDX is not a Stealthburner-style tool changer: it is one shared extruder on the X carriage plus hotend-only tools, and official Klipper macros now exist (added 2026-10-25). Several project assumptions need updating.

1. **Klipper macros exist.** `Gcode/Klipper/` holds `macros.cfg`, `toolhead.cfg`, `tool_0.cfg`, `tool_1.cfg`, `tool_X.cfg` and a Readme, contributed by whyme12 and merged as PR #5. Phase 6 becomes "adapt and fix", not "write from scratch". The README still says you must write your own.
2. **The official macros have bugs.** Verified against Klipper source: the new tool's G-code offset is overwritten by the old tool's on `RESTORE_GCODE_STATE`, and the extruder open/close moves run in absolute E mode unless `M83` is active. There is also no temperature check before pickup. Details and fixes in the Firmware section.
3. **Tools use Bambu Lab hotends, not your Revo.** BOM #218 is a Bambu hotend, one per tool. Your Panda Revo and Stealthburner are not reused.
4. **Voron Tap comes off.** The YUDX carriage part screws to the MGN12H block and carries its own microswitch Z probe. Tap is incompatible (inferred from BOM #201/#401 and PDF p.23).
5. **One extruder motor for all tools.** A NEMA14 (BOM: Flashforge AD5X extruder motor, 36 mm long shaft) feeds filament and also opens the gears for a change. Retracting more than about 3 mm opens the gears.
6. **Slicer retraction must stay small.** Any retract or unload beyond the open threshold releases the filament. The Klipper config warns that `retract_dist` above the threshold opens the gears.
7. **Docs lag the hardware.** The assembly PDF (dated 2026-08-13) predates the 2026.10 redesign: heat-set inserts replaced square nuts, the latch moved 3 mm, and the CNC parts got lighter. UPDATE.md says the BOM and PDF were not updated yet.
8. **Three parts need non-FDM fabrication:** CNC metal plates, SLS-printed gears, and a wire-EDM M0.5 gear rack. You bought the all-inclusive kit, which supplies these assembled (next section).
9. **The dock location is decided: Option A.** Docks go at the front, fixed to the gantry, on your 400 mm 2020 bar. Two printed brackets on the front Z-belt clamps hold the bar. A CAD study of the 350 showed this keeps the most print area. Draft v1 brackets are ready to test print (Dock decision section).

## Your build: kit, scope and buy list

You bought the all-inclusive kit ($310, AliExpress) on 2026-11-26 and are building 4 tools first; tools 5–8 come later on the spare BTT Octopus. The kit covers every CNC, SLS and wire-EDM part plus all BOM electronics and consumables for 8 tools. Phase 1 (Review) is done; you are in Phase 2 (Source), with the Option A dock brackets in test print.

**Kit contents vs BOM** (quantities needed at 4 and 8 tools)

| BOM | Item | Need at 4 | Need at 8 | Kit | Status |
| --- | --- | --- | --- | --- | --- |
| Extruder group | Assembled extruder (motor, CNC plates, SLS gears, rack, bearings, #406–#409) | 1 | 1 | 1 | Covered; confirm the NEMA14 is attached |
| 221 | Push latch | 8 | 16 | 32 | Surplus |
| 223 | 4.5 mm silicone sleeve | 4 | 8 | 24 | Surplus |
| 107 | Hotend screws | 8 | 16 | 48 (M3×14) | Covered; matches PDF p.34, BOM says M3×16 |
| 219 | 4 mm ball | 16 | 32 | 100 | Surplus |
| 217 | Magnet 15×5×3 | 16 (+4 carriage) | 32 (+4) | 50 | Covered |
| 225 | M3 heat-set insert | 63 | 95 | 100 | Covered at 4; only 5 spare at 8 |
| 218 | Bambu hotend + ceramic heater/thermistor kit | 4 | 8 | 8 | Covered |
| 222 / 215 / 213 | 3010 / 5020 / 2510 fans | 4 / 1 / 1 | 8 / 1 / 1 | 8 / 1 / 1 | Covered |
| 216 | Microswitch probe | 1 | 1 | 1 | Covered |

**Heater channels:** M8P HE0–HE3 run tools 1–4. For tools 5–8, add the spare BTT Octopus as a second Klipper MCU over USB; it has 4 heater outputs and a separate hotend power input that can take the spare 400–500 W PSU (inferred from BTT's spec). Use the plain Octopus and keep the Octopus Pro as a spare.

**Screws and hardware to source (4 tools)** — the extruder's internal screws (#108, #111, #112) are already fitted (inferred).

| BOM | Screw | Qty | Use |
| --- | --- | --- | --- |
| 101 | M3×10 countersunk (ISO 10642) | 20 | Carriage mount to MGN12H; nozzle cleaner to dock |
| 102 | M3×10 SHCS | 3 | Throat-fan mount to carriage mount |
| 103 | M3×12 button head | 4 | 2510 fan |
| 104 | M3×8 button head | 8 | Part-fan mount; extruder to carriage mount |
| 105 | M2×12 SHCS | 2 | D2F probe switch |
| 106 | M3×6 button head | 22 | Tool front to back (16); covers (6) |
| 109 | M3×20 SHCS | 16 | Air guide and 3010 fan to dock |
| 110 | M3×8 SHCS | 8 | Dock to 2020 extrusion |
| 224 | M3 T-nut for 2020 | 8 | Dock mounting |
| — | M5×25 BHCS | 4 | Dock-bar brackets to front Z-belt clamps (replace stock M5×16) |
| — | M5×12 BHCS + M5 T-nut for 2020 | 6 each | Dock bar to brackets |

**Dock bar:** use your 400 mm 2020, uncut; the v1 brackets are sized for it. **Still on hold:** 4 tool cables (length depends on routing).

**Parts to print:** carriage #401–#405 once each; per tool and dock, 4 each of #410–#414 (STL map in the Fabrication section).

## Dock decision

Decision (2026-11-27): Option A. The docks mount at the front, fixed to the gantry, on your 400 mm 2020 bar held by two printed brackets on the front Z-belt clamps. The bar lies level with the tops of the gantry Y extrusions, which is the designer's layout. Fit 4 docks at a 40 mm pitch, with room for 8. A build123d study of the Voron 2.4 350 CAD showed this keeps the most print area of any option. Draft v1 brackets are designed and ready to test print; the measurements still to confirm are listed at the end of this section.

**The rule that decides it.** Docks must stay fixed relative to the plane the nozzle moves in. On a Prusa XL the bed moves in Z, so frame docks work there. On a Voron 2.4 the gantry carries the nozzle up and down, so a frame dock is at a different height every layer.

**Evidence from YUDX itself**

- The RRF tool files have no Z moves. They approach at Y20 and push to Y−13, beyond Y0. So the designer's docks sit in front of the print area and stay at nozzle height (inferred: they ride with the gantry).
- The Klipper template defaults to `dock_fixed_to_gantry: True` (“dock is always at the same height as the gantry”). `False` makes the gantry move to `dock_position_z` on every change.
- Dock size from the STLs: `tool_head_seat` is 39.8 mm wide (X), 31 mm deep (Y) and 103 mm tall. The RRF example spaces docks at X40, so a 40 mm pitch is the minimum: 160 mm of bar for 4 tools, 320 mm for 8.
- Each dock fixes to the bar with 2 × M3×8 screws into T-nuts (BOM #110/#224).
- The parked nozzle sits in the silicone sleeve and nozzle cleaner, so the dock reaches down to nozzle height.

**Options compared**

| Option | Z move per change | Usable Y on the 350 (inferred) | What it takes | Main risk |
| --- | --- | --- | --- | --- |
| **A. Front, on the gantry (chosen)** | None | About 338 mm; about 310 mm in front of the docks | 400 mm 2020, 2 printed brackets, bed moved back about 10 mm, 16–18 mm door spacer | Untested brackets; dock height depends on the real Z-belt clamp height |
| B. Rear, on the gantry ([reverse fork](https://github.com/wmac001/YUDX-tool-changer-reverse)) | None | About 280 mm (about 75 mm lost at the front) | Reversed toolhead parts and a rear bar | Large print-area loss |
| C. Front, on the frame (StealthChanger style) | Gantry travels to dock height every change | About 20 mm of Y lost, plus Z at the front | Frame crossbar and a macro rewrite (`dock_fixed_to_gantry: False`) | Tens of seconds of Z travel per change |
| D. On the bed frame (bed-rail dock) | Down to bed level | Small loss | — | Impossible mid-print once the part is taller than the docks |
| E. hartk1213 INDX reverse gantry with a YUDX head | None | About 268 mm | New XY joints, A/B drives, 1515 rear rail | Biggest rebuild; never shown with YUDX |

**Lessons from other changers**

- **Bondtech INDX** (named by the designer as the inspiration): the dock must be on a rigid bar, not free-standing. Docks in ASA or ABS, not PLA. A parked tool should sit 2 mm higher than when held. Worst-case loss is 28.5 mm of Y. Home Y before X so the head never runs into the docks at speed. Bundle or fix the PTFE tubes once you run four or more tools; loose tubes can knock a parked tool out. ([INDX knowledge base](https://gitee.com/lulendi/INDX))
- **Prusa XL** (the designer's first approach): the dock fixes to the frame with one screw, and owners report it working loose; one owner said a second threaded hole should have been part of the design ([Prusa forum](https://forum.prusa3d.com/forum/original-prusa-xl-tool-changer-hardware-firmware-and-software-help/dock-fixing-bolt-becoming-loose)). YUDX already uses two screws per dock. Use Loctite and check them after the first 100 changes.
- **StealthChanger** (Voron 2.4): docks on a front frame crossbar or printed door buffer, about 20 mm of Y lost and the gantry moves to the dock ([docs](https://sdylewski.github.io/StealthChanger/Docks)). That works because its tool change already includes a Z move; YUDX's would not.
- **Klicky / Euclid probe docks** (Voron 2.4): gantry-mounted docks exist on the V2.4 and keep a fixed Z relative to the toolhead ([Klicky](https://jlas1.github.io/Klicky-Probe/Printers/Voron/v1.8_v2.4_Legacy_Trident)). That supports option A.

**From the designer's videos (viewed 2026-11-26)**

- [August 2026 video](https://www.youtube.com/watch?v=Vm4MIgcpSWI), about 0:35–1:05, shows his open-frame Voron 2.4 with 8 tools. The docks are in one row on a black extrusion parallel to the X beam, directly in front of it and at the same height as the toolhead. The toolhead pushes forward (Y−) into them. That matches option A.
- Each tool has a PTFE tube and a white heater/thermistor lead that arc upward and back from the top of the tool, so there is no cable chain per tool. The carriage has one cable chain looping above the bed.
- The footage does not show where the dock bar bolts on. The RRF moves (no Z) and a corner bracket posted on Discord both point to the bar lying on top of the gantry Y extrusions (inferred).
- The [December 2025 prototype video](https://www.youtube.com/watch?v=G3__Ysn6-TI) shows an earlier, non-Voron machine with docks high across the back; it predates the V2.4 adaptation.
- A Voron Facebook post (Nicholas Sparks, 2026-10-03) adapts the YUDX extruder with a servo-cam opener and a RedLizard HF hotend. It is an extruder derivative and has no dock information.

**From Discord photos (2026-11-26)**

- SV08 (Wisco Dave): the dock height is set from the linear-rail carriage as the reference. The docking rail sits 7.56 mm below the top face of the stock gantry tensioners on that machine. He suggests mounting docks as low as possible, close to the bed. He found 59 mm free behind the bed and is printing a 2020 gantry mount for a reverse (rear) layout.
- Ender 5 Plus (PickleCannon87): a row of eight docks on one 2020 rail running across the frame, with the toolhead facing them. That bed moves in Z, so frame docks suit it; it does not transfer to the V2.4.
- why\_me proposed contact pads so one fan output drives either the dock fan (tool parked) or the toolhead fan (tool picked up). It is a concept only, not in the released parts.

**Bracket test print and fit, in order**

1. At the front-left gantry corner, measure the centre-to-centre spacing of the two M5 screws on the Z-belt clamp (CAD: 15.6 mm), and the height from the gantry extrusion top to the clamp top (CAD: 10.4 mm). If both are within about 0.5 mm, print.
2. Measure the real length of the 400 mm bar. The brackets allow 0.5 mm at each end.
3. Test print one left bracket. Trial-fit it with the gantry resting on supports: swap one clamp screw at a time to M5×25, then check the bar end stop, the Z-belt clearance and the XY joint at its front stop.
4. Print the right bracket, then fit both brackets and the bar without docks. Move the gantry by hand through full X and Y travel and check nothing rubs.
5. Measure from the front face of the X rail to the bed's front edge with the gantry pushed fully forward (CAD: 41 mm), and from the bed's front edge to the door's inner face (CAD: 32 mm). Then move the bed back about 10 mm.
6. Fit one dock and check the parked nozzle height in its sleeve before printing the other docks.

### Option A bracket design (draft v1, for test print)

Status: designed in build123d from the Voron 2.4 r2 350 CAD and the YUDX `Dock.step`. Not printed and not verified on the printer, so every number below is inferred from CAD. Your photos of the front corners (2026-11-27) show stock 2.4r2 front idlers and Z-belt clamps, which is what the bracket is built for.

**Layout**

- **Parked nozzle:** Y +4 behind the stock bed front edge, 1 mm before the XY-joint hard stop. No extra forward travel is needed.
- **Dock bar:** your 400 mm 2020, uncut, centred on the gantry (Voron CAD X −73 to 327). It sits at Y −37 to −17, with its bottom level with the gantry Y extrusion tops, and runs between the front idlers above the belts.
- **Docks:** the bar fits the pocket under each dock's top flange, with the M3 T-nuts in the bar's top slot (BOM #110/#224). 336 mm of bar is free between the brackets; 4 docks centred take 160 mm.
- **Bed:** move it back about 10 mm with the flex-sheet tab turned to the side or rear, or about 18 mm with the tab at the front. The dock's rear edge is at Y +8 and its bottom is 5.5 mm below the nozzle tip, so the bed must start behind Y +9.
- **Door:** the docks reach Y −46, about 14 mm past the door's inner face. A 16–18 mm door spacer is needed; it is not designed yet.
- **Print area:** about 338 mm of Y outside the dock X range. In front of the docks it is about 310 mm, because a parked tool sticks out about 22 mm behind its nozzle and the carried tool must pass behind it.

**Bracket (left; the right is a mirror)**

- Sits on top of the stock front Z-belt clamp. The clamp's two M5×16 BHCS are replaced by M5×25 BHCS, which keeps the stock thread engagement.
- Reaches inboard in front of the Z belt, over the belt tensioner, then forward to the bar. Holds the bar with 2 × M5×12 in the top slot and 1 × M5×12 in the rear slot, on T-nuts, with an end stop 0.5 mm from each bar end.
- Checked by boolean intersection against the 350 CAD: front idler, Z joint, Z belt, frame vertical, gantry extrusion, A/B belts, XY joint at its front stop and Z idler. The only overlap is the two stock screw heads it replaces.
- Files: `yudx_optA_dock_bar_bracket_left_v1_400bar` and `..._right_v1_400bar` (STEP and STL), plus `yudx_optA_brackets_build123d.py`, the parametric source (bar length is the `BAR_LEN` parameter). Sent in chat on 2026-11-27; notes in the project doc `claude/yudx-optionA-bracket-design.md`.

**Hardware for the brackets**

| Item | Qty | Use |
| --- | --- | --- |
| 2020 extrusion, 400 mm (owned) | 1 | Dock bar |
| M5×25 BHCS | 4 | Brackets to Z-belt clamps |
| M5×12 BHCS | 6 | Bar to brackets |
| M5 T-nut for 2020 | 6 | Bar to brackets |

**Test print settings (inferred):** ASA or ABS, top face down, no supports, at least 4 walls and 40% infill. About 31 cm³ each.

**Known risks**

- The neck that passes in front of the Z belt is about 7.8 × 12.8 mm. Estimated stress is 4–8 MPa at a 50 N dock push; untested.
- Dock height is set mechanically, because a tool change has no Z move. The bar bottom must sit level with the gantry extrusion top, and that depends on the real clamp height.
- Only valid for stock 2.4r2 front idlers and Z-belt clamps: not for BFI, CNC idlers or a Monolith gantry.
- Swapping the clamp screws loosens the Z-belt clamp. Do one screw at a time with the gantry resting on supports.

**Drawings**

![Option A v1 side section at the dock row](../drawings/current/option-a-v1_side-section.png)

Figure 1. Side section at the dock row (Y–Z), v1 layout.

![Option A v1 top view of the front](../drawings/current/option-a-v1_top-view.png)

Figure 2. Top view of the front, v1 layout with 4 docks and room for 8.

![v1 left bracket on the front-left gantry corner](../drawings/current/option-a-v1_bracket-on-corner.png)

Figure 3. The v1 left bracket on the front-left gantry corner of the 350 CAD.

![Usable Y print length by dock option](../drawings/current/usable-y-by-option_v1.png)

Figure 4. Usable Y print length for each dock option.

### Dock CAD study (2026-11-27)

Method: build123d read the Voron 2.4 r2 assembly STEP (the 250 model, then hartk1213's 350 model), the YUDX `Dock`, `Tool` and `Toolhead` STEP files, wmac001's reverse toolhead STEP, hartk1213's INDX reverse gantry STEP and a Monolith gantry export. It took global bounding boxes of every part and ran boolean intersections for clearance. Y is measured behind the stock bed-plate front edge; Z = 0 is the bed top.

- The front geometry is identical in the 250 and 350 models. The 350 model is the 250 resized; the bed heater and X carriage were not updated, but no dock number depends on them.
- Flex-sheet tab: Y −8 to 0. Front frame extrusion: Y −38 to −18. Door inner face: Y −32. Front idlers: Y −36 to +20, at the X ends only.
- The XY joints stop against the front idlers. With the YUDX head the nozzle's stock front reach is about Y +3.
- On the 350, the front top extrusion is at Z 452 and the B drives start at Y 414, leaving 60 mm behind the bed.
- The bar sits 65.6 to 85.6 mm above the nozzle tip. An earlier estimate of 83 to 103 mm, and the extra 15 mm of forward travel and 30 mm door overhang that came with it, were wrong.

### Alternatives checked and rejected

- **Rear docks with the [wmac001 reverse fork](https://github.com/wmac001/YUDX-tool-changer-reverse) (option B).** The fork has Voron 2.4 MGN12 reverse parts. The nozzle ends up about 34 mm behind the rail face, so about 75 mm at the front of the bed is lost.
- **[hartk1213 INDX reverse gantry](https://www.printables.com/model/1762005-bondtech-indx-reverse-mounted-gantry-for-voron-v24) (option E).** It moves the X rail to the back of the beam and uses deeper XY joints, so nozzle Y travel drops to about 334 mm; a YUDX head would lose about 86 mm at the front. The BFI idlers it recommends add strength, not travel.
- **Monolith gantry.** It removes the stock Z-belt clamps the bracket bolts to. The AWD front motors leave about 380 mm between them, so a 400 mm bar won't fit. Y travel is about 332 mm, and the front-rail version flips the belts, which limits toolhead compatibility. A full gantry swap is out of scope for this build.
- **Discord `parking_rack_corner_bracket`.** It joins two perpendicular 2020s 20 mm apart, which matches the bar lying on the gantry extrusion tops. On a stock V2.4 the front idlers cover those spots, so it can't be used (Figure 5).

![Discord parking rack corner bracket with inferred 2020 positions](../drawings/current/discord-corner-bracket_analysis.png)

Figure 5. The Discord corner bracket (red) with the two 2020 positions inferred from its faces and slots.

## How the mechanism works

The carriage holds the only motor; each tool is a Bambu hotend in a printed body that stays loaded with its own filament when parked. Sources: the designer's teardown video and the assembly PDF.

**Extruder (on the carriage).** Two mirrored "metamorphic gear sets" grip the filament. Each drive wheel has an HF0306 one-way (sprag) bearing inside. Driving forward feeds filament. Retracting under about 3 mm retracts normally. Retracting further locks the one-way bearing, a 10-tooth M0.5 pinion meshes with the wire-cut rack, and both gear sets swing apart against a spring. Extruding again closes them.

**Tool.** A Bambu hotend in a printed front/back body. Four 4 mm steel balls and 15×5×3 mm magnets locate it against the carriage (UPDATE.md calls this the Maxwell locating point; the 2026.10 change makes higher extrusion force clamp it tighter). The extruder gears reach into windows in the tool body to grip the filament.

**Dock.** A printed seat on 2020 extrusion with two mini push-to-latch door latches, a 3010 fan and air guide cooling the parked hotend, a 4.5 mm silicone sleeve and a nozzle cleaner. The PDF shows seven docks in a row.

**Tool-change sequence** (from the Klipper macro and RRF files):

1. Z-hop and small retract.
2. Move in front of the current tool's dock, push in so the latch catches.
3. Retract past the threshold to open the gears, then back out; the latch keeps the tool.
4. Extrude to close the gears.
5. Move in front of the new tool's dock, retract to open the gears, push in (latch releases on push), extrude to close the gears on the new tool's filament, back out.
6. Apply the new tool's offsets and return.

The designer reports 2,000 consecutive tool changes plus stringing and cylinder tests, all successful ([video](https://www.youtube.com/watch?v=Vm4MIgcpSWI)). Not independently verified.

## Repo state and documentation drift

The current hardware is version 2026.10; the assembly PDF still describes the August 2026 version. The repo has 19 commits on `main`, no tags or releases, and is GPL-3.0. Last commit 2026-10-25. GitHub showed 342 stars, 52 forks and 2 open issues; the issue text could not be retrieved.

| Date | Commit | Change |
| --- | --- | --- |
| 2026-10-25 | 52e8ef6 / 7bd0377 / fe1c352 | First Klipper macros and config; `PARK_TOOL` added (whyme12, PR #5) |
| 2026-10-25 | 857d552 | Parts library with part IDs (#101–#601); BOM rebuilt to match (whyme12) |
| 2026-10-02 | 9b0f1b3 | **New version 2026.10**: new extruder STEP, lightweight bottom plate, new dock/tool/carriage STLs, tool front now printed vertically, UPDATE.md added |
| 2026-09-12 | several | Folders reorganized: `CAD/`, `CNC Parts/`, `STLs/` by group, `Gcode/` by firmware (whyme12) |
| 2026-08-14 | ef70cae | BOM added |
| 2026-08-13 | 88c96c1 | STEP files, STLs and assembly PDF published |
| 2026-08-06 | f994f13 | Initial commit |

**What changed in 2026.10 (UPDATE.md):**

- Locating point redesigned so more extrusion force clamps the tool tighter; the tool no longer slips under high flow or skipped steps.
- Square nuts replaced with heat-set inserts, including several former self-tapping screw points.
- Push-latch switch moved up 3 mm to clear screws during tool removal.
- Silicone plug position re-centred.
- CNC parts lightened.
- The Hall-sensor tool-change check from the earlier whyme12 version was removed; the designer plans to restore it on a separate branch.

**Known drift to watch for:**

- PDF p.33 says drop in M3 square nuts; the current design uses heat-set inserts (BOM #225: 31 + 8 per tool).
- PDF p.12 says M3×5 countersunk screws for the motor; BOM lists only M3×6 button-head (#106) for the motor. Check against CAD.
- PDF p.34 says M3×14 for the hotend; BOM #107 says M3×16.
- BOM still lists the optional Hall sensor (#226 A1104LUA-T) and 4×2 mm magnet (#220), but no current macro uses them.
- Several Discord invite links circulate (see Sources); the README link is the canonical one.

## Compatibility with your Voron 2.4 350

The X rail and Klipper fit; the toolhead, Tap and hotend do not carry over, and power and heater outputs set your practical tool count. "Inferred" marks conclusions the YUDX docs do not state.

| Item | Status | What to do |
| --- | --- | --- |
| MGN12 X rail | Supported. Printer-specific STLs are in `STLs/Printer specific/Voron2.4 MGN12/` | Use those five parts |
| Voron Tap | Not compatible (inferred). YUDX bolts to the MGN12H block and uses its own Omron D2F-01 microswitch probe (BOM #216, PDF p.24) | Remove Tap; wire the D2F switch as `[probe]` |
| Stealthburner + Panda Revo | Not reused. Tools are Bambu hotends (BOM #218) | Kit supplies 8 Bambu hotends with heater/thermistor kits |
| Klipper | Supported via community macros (work in progress) | Fix the bugs listed in the Firmware section before first use |
| BTT Manta M8P | 4 heater outputs HE0–HE3 (5.5 A each), 4 thermistor inputs TH0–TH3; total heater + driver + fan current under 12 A ([BTT](https://global.bttwiki.com/M8P.html)) | Up to 4 tools direct from the board (fewer if an HE port drives your bed SSR). Tools 5–8 go on your spare BTT Octopus as a second MCU |
| 320 W PSU | Tight (inferred). Each Bambu heater is 24 V / 48 W ([listing](https://printer-hub.ru/en/components/bambu-lab-p1p-thermistor-p1s-ceramic-cartridge-heater)); 4 tools heating together draw \~192 W before motors, fans and the CM4/CB1 | Put tool heaters on your spare 24 V 400–500 W PSU, or limit how many tools preheat at once |
| Spare EBB SB2209 ×2 | Not required by the design (inferred). Tool heaters cannot sit on a carriage board because tools detach | Not needed for heaters now that the Octopus covers tools 5–8; optional as a carriage board (extruder motor, fans, probe) |
| Spare BTT Eddy ×2 | No YUDX mount exists (inferred) | Not needed for this phase |
| Galileo 2, Tapchanger kit | Not used by YUDX | Out of scope |
| Docks on a flying gantry | Docks slide onto 2020 extrusion; the Klipper default assumes docks move with the gantry (`dock_fixed_to_gantry: True`). The PDF does not say which extrusion on a V2.4 | Open question for Discord before printing docks |
| Build volume | The RRF example parks at Y −13, beyond Y0 (inferred: docks sit at the front, outside normal travel) | Check your Y travel and front clearance before mounting docks |

## BOM breakdown and sourcing

The BOM (updated 2026-10-25) has 60 lines; quantities scale with N, the tool count. The last column works N = 4 as an example, the most the M8P can heat directly. The BOM's AliExpress column is empty, so sourcing notes below are from my searches.

**Bought parts**

| ID | Part | Qty formula | Qty at N=4 | Sourcing notes |
| --- | --- | --- | --- | --- |
| 201 | MGN12H rail block | 1 | 1 | Already on your X rail |
| 202/203 | HGX-Lite drive wheels + 3×5×7 needle bearings | 2 each | 1 HGX-Lite gear kit | HGX-Lite hardened gear kits are widely sold |
| 204 | HF0306 one-way needle bearing, 3×6.5×6 mm | 2 | 2 (buy spares) | INA HF0306-KF \~£10 each ([RS](https://uk.rs-online.com/web/p/sprag-clutch-bearings/1741068)); generic 5-packs \~$7 |
| 205 | 3 mm axle, 24 mm, 8 mm flat (1/3 D-shaft) | 2 | 2 | BOM alternative: round shaft and glue the gear |
| 206 | M0.5 10T gear, 3 mm D bore, 5 mm tall | 2 | 2 | Alternative: round bore, glued |
| 207 | MF74ZZ flange bearing 4×7×2.5 | 6 | 6 |  |
| 208 | MF63ZZ flange bearing 3×6×2.5 | 4 | 4 |  |
| 209 | 4 mm axle, 32 mm | 2 | 2 |  |
| 210 | NEMA14, 36 mm, long shaft | 1 | 1 | BOM names the Flashforge AD5X extruder motor (\~$25–$36 as a spare). Shaft length is not given; compare against CAD |
| 211 | Dowel pin 1.5×4 mm | 6 | 6 | Glued into the top plate (PDF p.18) |
| 212 | MF84ZZ flange bearing 4×8×3 | 2 | 2 |  |
| 213 | 2510 fan | 1 | 1 | Hotend/throat fan on carriage |
| 214 | Spring 0.8×7×30 mm | 1 | 1 |  |
| 215 | 5020 blower | 1 | 1 | Part cooling on carriage |
| 216 | Omron D2F-01 microswitch | 1 | 1 | Z probe |
| 217 | Magnet 15×5×3 mm | 4 + 4N | 20 |  |
| 218 | Bambu Lab hotend | N | 4 | Largest cost item per press coverage |
| 219 | 4 mm steel ball | 4N | 16 |  |
| 220 | Magnet Ø4×2 mm (optional) | N | 0 | Only with Hall sensor |
| 221 | Mini push-to-latch door latch | 2N | 8 |  |
| 222 | 3010 fan | N | 4 | Dock cooling |
| 223 | 4.5 mm silicone sleeve | N | 4 |  |
| 224 | M3 T-nut (2020) | 2N | 8 |  |
| 225 | M3×5×4 heat-set insert (Voron style) | 31 + 8N | 63 |  |
| 226 | Hall sensor A1104LUA-T, through-hole (optional) | 1 | 0 | Unsupported by macros |

**Screws** (N = 4): M3×10 FHCS 20 (#101); M3×10 SHCS 3; M3×12 BHCS 4; M3×8 BHCS 8; M2×12 SHCS 2; M3×6 BHCS 22; M3×16 SHCS 8; M3×30 BHCS 8; M3×20 SHCS 16; M3×8 SHCS 8; M3×8 FHCS 4; M3×6 SHCS 2.

**Kit option.** A finished YUDX extruder kit is listed on AliExpress (item 1005013316279157); it does not ship to the EU, and buyers can also order by Discord DM via `#order-support` ([forum thread](https://forum.drucktipps3d.de/forum/thread/49606-yudx-toolchanger-offene-diskussion-links-wissenswertes-etc/)). PDF p.2 confirms kit buyers skip Part 1. US availability and price are unknown.

## Fabrication: CNC, SLS, wire EDM and printed parts

Eight non-FDM part types (12 pieces) make up the extruder; the repo gives geometry but no material, tolerance or finish for any of them. The two SLS gears have no file in `CNC Parts/` or `STLs/`; use their STEP files in `CAD/Parts library/#500_SLS_printed/`.

**Non-FDM parts (one extruder)**

| ID | Part | Qty | Process | File |
| --- | --- | --- | --- | --- |
| 301 | Gear container metal part | 2 | CNC | `CNC Parts/2x_gear_container_metal_part.step` |
| 302 | Gear container metal part, mirror | 2 | CNC | `CNC Parts/2x_gear_container_metal_part_mirror.step` |
| 303 | Extruder base plate | 1 | CNC | `extruder_bottom_metal_part(standard).step` or `(Lightweight).STEP` |
| 304/305 | Extruder front plate left/right | 1 each | CNC | `extruder_top_metal_part.step` / `_mirror.step` |
| 501 | Double-layer gear 46/21 T | 2 | SLS | `CAD/Parts library/#500_SLS_printed/#501_…step` |
| 502 | HGX-Lite custom gear 24 T | 2 | SLS | `#502_…step` |
| 601 | Gear rack, M0.5 | 1 | Wire EDM (BOM: M0.5 teeth need wire cutting) | `CNC Parts/line_cut_rack.step` |

Notes:

- In August these gears were CNC parts; 2026.10 moved them to SLS. PDF p.4 calls the 24 T gear a "nylon extrude gear" (inferred: SLS PA12).
- The CNC plates carry the extruder loads and hold the dowel pins and magnets. Inferred material: 6061 aluminium; confirm on Discord.
- One online service that does CNC, SLS and wire EDM from STEP files would avoid three orders (inferred; no vendor is named in the repo).
- Printing the CNC plates in plastic is not described anywhere. Treat it as untested.

**FDM parts and STL map**

| ID | BOM name | STL | Qty |
| --- | --- | --- | --- |
| 401 | toolchanger\_mount | `Printer specific/Voron2.4 MGN12/voron_connecting_part.stl` | 1 |
| 402 | toolchanger\_front\_cover | `…/front_cover.stl` | 1 |
| 403 | toolchanger\_back\_cover | `…/back_cover.stl` | 1 |
| 404 | part\_cooling\_mount | `…/model_cooling_fan_seat.stl` | 1 |
| 405 | hotend\_cooling\_fan\_mount | `…/throat_cooling_fan_seat.stl` | 1 |
| 406 | extruder\_housing | `Extruder/outer_shell_of_extruder.stl` | 1 |
| 407/408 | gear\_container\_spacer (+ mirror) | `Extruder/gear_container_plastic_part(_mirrored).stl` | 1 each |
| 409 | extruder\_gear\_rack\_spacer | `Extruder/rack_below_part.STL` | 1 |
| 410 | tool\_front | `Toolhead/Tool_head_front_part(printed_vertically).STL` | N |
| 411 | tool\_back | `Toolhead/Tool_head_back_part.stl` | N |
| 412 | dock\_mount | `Dock/tool_head_seat.stl` | N |
| 413 | dock\_air\_guide | `Dock/air_guide.stl` | N |
| 414 | dock\_nozzle\_cleaner | `Dock/nozzle_cleaning_part.stl` | N |

- The repo gives no material or print settings. Inferred default: ABS or ASA at Voron standard settings (0.2 mm layers, 4 walls, 40% infill), since parts sit in a heated chamber next to hotends.
- `tool_front` is named for vertical printing, but a Trident builder got poor results that way and used another orientation with painted supports. Expect every part to need supports.
- The extruder STLs (#406–#408) were not touched in the 2026.10 commit while the extruder STEP was. Check them against `CAD/Extruder.step` before printing (inferred risk).
- Both your SV08 and Mercury One can print these; ASA on the enclosed machine.

## Assembly guide digest and gotchas

The 42-page PDF has four parts; the errors it warns about are mostly orientation errors in the mirrored gear sets and magnet polarity. Page numbers refer to the PDF.

| Part | Pages | Covers |
| --- | --- | --- |
| 1. Extruder | 2–20 | Two mirrored gear sets, motor, bearings, spring, shell, rack, pins and magnets, front plates |
| 2. Print head | 21–30 | Carriage mount on the X rail, 5020 fan + probe switch, 2510 throat fan, extruder, covers |
| 3. Tool head | 31–35 | Steel balls, magnets, inserts, Bambu hotend, back plate, wire extension |
| 4. Dock ("storage seat") | 36–42 | 3010 fan, air guide, mounting on extrusion, silicone sleeve, nozzle cleaner, push latch |

**Gotchas, in build order**

1. **One-way bearing direction (p.4).** One side of each HF0306 has text. One drive gear gets the text side pressed in, the other the plain side. Build both mirrored gear sets together (p.3).
2. **Gear lever orientation (p.6, p.10).** Plastic and metal parts each have small locating holes; they must be on the same side.
3. **Direction test (p.9).** Pinch the small pinion and turn the drive wheel: it must spin freely only in the direction shown. Positioning holes face inward on both sets (p.11, p.14).
4. **Motor (p.12).** Mount with wiring facing down.
5. **Spring (p.15).** Spread the gear sets fully, compress the spring into its slot, then fit the two M3 screws that retain it. The spring is hand-drawn in the PDF; it is not modelled.
6. **Rack (p.17).** If the rack sits crooked, turn the drive wheel a couple of turns to seat it.
7. **Carriage magnets (p.19).** Top-left and bottom-right share a pole; top-right and bottom-left share the other. This closes the magnetic loop.
8. **Tool magnets (p.32).** Diagonal corners have opposite poles and must attract the carriage magnets. Mark polarity before gluing any magnet.
9. **Steel balls (p.32).** A drop of CA glue, then press each ball to the bottom of its seat with a hard object.
10. **Belt path (p.23).** Thread the X belt through the side hole to the front, as on the Stealthburner carriage.
11. **Probe switch (p.24).** Solder the D2F switch leads before mounting.
12. **Back cover last (p.30).** Finish wiring and a print test before closing it.
13. **Hotend wires (p.35).** The stock Bambu heater and thermistor leads are too short; extend them.
14. **Docks (p.38).** Slide onto the extrusion with screws and T-nuts in the two upper holes; leave loose for later alignment.
15. **Silicone sleeve (p.40).** Tight fit; push it home with a hex key.
16. **Superseded step (p.33).** Square nuts in the tool are now heat-set inserts (2026.10).

## Electronics and wiring

Each tool needs its own permanent heater and thermistor cable, because tools detach; the carriage needs four connections and each dock one fan. The repo has no wiring diagram or cable-routing guide; this list is assembled from the BOM and Klipper config.

| Location | Device | Klipper section | Connection |
| --- | --- | --- | --- |
| Carriage | NEMA14 extruder motor (shared) | `[extruder]` (+ `[tmc2209 extruder]`) | Stepper driver |
| Carriage | 5020 part-cooling blower | `[fan]` | PWM fan output |
| Carriage | 2510 throat fan | `[heater_fan hotend_fan]`, heater list = every extruder | PWM fan output |
| Carriage | Omron D2F-01 probe | `[probe]` | Endstop input |
| Each tool | Bambu 24 V 48 W ceramic heater | `[extruderN]` | Heater output (M8P HE0–HE3) |
| Each tool | NTC 100K thermistor (config uses `Generic 3950`) | `[extruderN]` | Thermistor input (TH0–TH3) |
| Each dock | 3010 fan | `[heater_fan dock_fan_tN]`, on above 50 °C of that tool | PWM fan output |
| Each dock | Hall sensor (optional, unsupported) | `[gcode_button dock_hall_sensor_tN]` | GPIO input |

**Issues to plan for**

- **Fan outputs run out.** At N = 4 you need 6 controlled fans for YUDX alone (part, throat, 4 docks), plus your existing controller and exhaust fans. The M8P V2 has 7 PWM fan ports ([BTT](https://bttwiki.com/M8P-V2_0.html)). A spare EBB SB2209 adds fan outputs (inferred).
- **Example dock-fan pins are GPIOs.** `tool_0.cfg` uses `EXP1_3` and `EXP1_4`, which are logic pins, not fan MOSFETs. A 24 V fan needs a fan port (inferred from board design; treat the example pins as placeholders).
- **Tool cable routing is undocumented.** Each tool cable must reach from its dock to every print position. Plan an umbilical per tool, or a cable chain, before final dock placement. Ask on Discord how the designer routes them.
- **Thermistor type.** Third-party Bambu replacement sets list NTC 100K 3950 ([listing](https://printer-hub.ru/en/components/24v-40w60w-ceramic-cartridge-heater-bambu-lab-x1x1cp1pp1s)), matching the config. Run a temperature check against a reference before trusting `max_temp: 270`.
- **P1 vs X1 hotend wiring differs.** P1-series hotends use a combined heater/thermistor module with one connector; X1 uses separate parts ([BIQU](https://www.biqu.equipment/collections/all/products/ceramic-heater-thermistor-48w-upgrade-kit-300-high-temperature-sensor-with-2pc-fixing-clip-compatible-with-bambu-lab-x1-carbon-x1-carbon-combo-3d-printer-hotend-parts)). Pick one style for all tools so cables are interchangeable.
- **Power.** See the PSU row in Compatibility. A per-tool fuse (3 A) on each heater line is cheap protection when cables flex every change (inferred).

## Firmware: official Klipper config, bugs found, RRF reference

The official Klipper config is a usable skeleton, but as written `T0` fails without the dummy extruder and every tool prints with the previous tool's offset. Bugs 1–3 were confirmed against current Klipper source (`klippy/extras/gcode_move.py`, `klippy/kinematics/extruder.py`); the fixes are proposed and untested. dylan9z\_ posted tested fixes for bugs 1–3 on Discord (see Discord findings); start from his files.

**What the config provides**

- Install: copy `macros.cfg`, `toolhead.cfg`, `tool_0.cfg`, `tool_1.cfg` into `config/toolchanger/`, add `[include toolchanger/*.cfg]`, enable `[save_variables]`. Keep `tool_X.cfg` out of that folder or rename it `.example`.
- Commands: `T0`…`Tn`, `CHANGE_TOOL TOOL=n`, `PARK_TOOL` (= `TOOL=-1`), `SET_CURRENT_TOOL TOOL=n` (records state only, no motion).
- One `[extruder]` owns the shared stepper and T0's heater; `[extruder1]`… are heater-only and get the stepper via `SYNC_EXTRUDER_MOTION`.
- A startup check (`_TOOLCHANGER_CONFIG_CHECK`, 2 s after boot) validates sections and prints `Toolchanger: Error: …` lines; then it restores the last tool from `variables.cfg`.
- Optional dummy extruder `[extruderN]` (N = tool count) with `min_extrude_temp: 0`, so the gears can open and close with no tool loaded.
- Not implemented: Hall-sensor checks, calibration helpers, purge/wipe, temperature handling.

**Bugs and gaps**

| # | Problem | Effect | Fix |
| --- | --- | --- | --- |
| 1 | Without the dummy extruder, `new_tool_name` for T0 becomes `extruder0` (macros.cfg line 166) | `SYNC_EXTRUDER_MOTION … MOTION_QUEUE=extruder0` errors after T0 is already picked up; macro aborts mid-change | Use `"extruder" if new_tool_id <= 0 else "extruder" ~ new_tool_id` (same for `current_tool_name`, line 165) |
| 2 | `RESTORE_GCODE_STATE` restores the saved `homing_position`, i.e. the old tool's G-code offset | New tool prints with the old tool's X/Y/Z offset; return move ignores the new offset | Restore with `MOVE=0`, then set the new tool's offset and move back (snippet below) |
| 3 | Gear open/close moves (`G0 E-5`, `G0 E6`) run after `G90`; Klipper treats E as absolute unless `M83` is set, and absolute is its default | From the console after a restart, E moves to −5 / 6 absolute instead of relative: wrong open/close distance | Add `M83` after `G90` in `CHANGE_TOOL` (the saved state restores your mode afterwards) |
| 4 | No temperature checks. E moves are blocked below `min_extrude_temp` (170 °C). Pickup E moves run before `ACTIVATE_EXTRUDER`, so they are checked against the old tool, not the new one | A cold tool aborts the macro half-docked; a cold new tool can be gripped and pulled while its filament is solid | Before docking, require the current tool ≥ min temp; before pickup, `TEMPERATURE_WAIT SENSOR=<new> MINIMUM=<min>`. Consider activating and syncing the new extruder before the pickup moves (inferred; test first) |
| 5 | No sensor confirmation; tool state is restored from `variables.cfg` at boot | After a crash or E-stop, Klipper may believe the wrong tool is mounted | After any fault, check by eye and run `SET_CURRENT_TOOL` before moving |
| 6 | Example geometry disagrees with RRF: `dock_direction: 'Y+'`, docks at Y 0, X 10/50; RRF parks at Y −13, X 40 | Copying defaults sends the carriage the wrong way | Measure and set direction and positions for your docks; Y− docks need a negative `position_min` on Y (inferred) |
| 7 | No purge, prime or wipe after pickup; no standby/active temperatures | Ooze and under-extrusion at the start of each tool | Add to `cmd_after_docking` or a print-start/tool-change wrapper; RRF example uses standby 205 °C, active 220 °C |
| 8 | Moves are sequential (travel, then E) | Slower than the 1 s claim | After it works, combine motion and E as RRF does (`G1 Y-9 E-4`) |

**Proposed fix for bug 2** (end of `CHANGE_TOOL`, replacing the existing `RESTORE_GCODE_STATE` line):

```
# at the top of CHANGE_TOOL, with the other sets:
{% set pos = printer.gcode_move.gcode_position %}

# at the end, replacing RESTORE_GCODE_STATE ... MOVE=1:
RESTORE_GCODE_STATE NAME=toolchange MOVE=0
{% if new_tool_id >= 0 %}
  {% set nv = printer["gcode_macro _VARS_T" ~ new_tool_id] %}
  SET_GCODE_OFFSET X={nv.nozzle_offset_x} Y={nv.nozzle_offset_y} Z={nv.nozzle_offset_z} MOVE=0
{% else %}
  SET_GCODE_OFFSET X=0 Y=0 Z=0 MOVE=0
{% endif %}
_YUDX_RETURN X={pos.x} Y={pos.y} Z={pos.z} F={config.travel_speed * 60}

[gcode_macro _YUDX_RETURN]
gcode:
  SAVE_GCODE_STATE NAME=yudx_ret
  G90
  G0 X{params.X} Y{params.Y} F{params.F}
  G0 Z{params.Z} F{params.F}
  RESTORE_GCODE_STATE NAME=yudx_ret MOVE=0
```

**Temperature guard for bug 4:**

```
[gcode_macro _YUDX_CHECK_TEMP]
gcode:
  {% set h = params.HEATER %}
  {% set min_t = printer.configfile.settings[h].min_extrude_temp|float %}
  {% if printer[h].temperature < min_t %}
    {action_raise_error("YUDX: " ~ h ~ " below " ~ min_t ~ " C, heat before tool change")}
  {% endif %}
```

**RRF reference, line by line**

RRF runs `tfree` on the old tool, then `tpost` on the new one; there is no `tpre`. Only tool 0 files exist; the X value is per tool.

| File | RRF line | What it does | Klipper equivalent |
| --- | --- | --- | --- |
| tfree0 | `M98 P"disoffest"` | Zero offsets of tools 0–7 (`G10 Pn X0 Y0 Z0`) | `SET_GCODE_OFFSET X=0 Y=0 Z=0 MOVE=0` |
| tfree0 | `G1 Y20 F18000` | Clear the docks at 300 mm/s | `G0 Y20 F18000` |
| tfree0 | `G1 X40 F18000` | Line up with this tool's dock | `G0 X<dock_x> F18000` |
| tfree0 | `G1 Y-9 E-4 F12000` | Drive toward the dock while retracting 4 mm | `G1 Y-9 E-4 F12000` (relative E) |
| tfree0 | `G1 Y-13 E-3 F5000` | Final push into the latch; 7 mm total retract opens the gears | `G1 Y-13 E-3 F5000` |
| tfree0 | `G1 Y30 F18000` | Pull away; tool stays latched | `G0 Y30 F18000` |
| tfree0 | `G10 R205` | Set this tool's standby temperature to 205 °C | `SET_HEATER_TEMPERATURE HEATER=extruderN TARGET=205` |
| tpost0 | `G10 S200` | Set active temperature 200 °C | `SET_HEATER_TEMPERATURE … TARGET=200` |
| tpost0 | `G1 Y30 F18000` / `G1 X40 F18000` | Move in front of the dock | `G0 Y30` / `G0 X<dock_x>` |
| tpost0 | `M109 S180` | Wait until this tool reaches 180 °C (above min extrude) | `TEMPERATURE_WAIT SENSOR=extruderN MINIMUM=180` |
| tpost0 | `G10 S220` | Raise active temperature to 220 °C | `SET_HEATER_TEMPERATURE … TARGET=220` |
| tpost0 | `G1 Y0 E8 F18000` | Approach while extruding 8 mm, closing the gears left open by `tfree` | `G1 Y0 E8 F18000` |
| tpost0 | `G1 Y-11 E-8 F10000` | Enter the dock while retracting 8 mm, opening the gears around the tool | `G1 Y-11 E-8 F10000` |
| tpost0 | `G1 Y-13 F3000` | Push to release the latch | `G1 Y-13 F3000` |
| tpost0 | `G1 Y20 E7 F10000` | Leave with the tool while extruding 7 mm, closing the gears on its filament | `G1 Y20 E7 F10000` |
| tpost0 | `M98 P"offest"` | Apply tool offsets (all zero placeholders) | `SET_GCODE_OFFSET` with that tool's values |

The temperatures and E distances in these files are the designer's working values, not documented requirements.

## Values to calibrate

Eighteen values in the config are placeholders or need measuring on your machine; the gear open threshold is the one everything else depends on.

| Value | Where | Example default | How to set it |
| --- | --- | --- | --- |
| Gear open threshold | Physical | \~3 mm retract (video) | Unloaded test: retract in 0.5 mm steps, note when the gears swing open |
| `extruder_open_dist` / `extruder_close_dist` | `toolhead.cfg` | 5 / 6 mm | Threshold + margin; close must fully clamp. RRF uses 7 open, 7–8 close |
| `retract_dist` | `toolhead.cfg` | 1 mm | Must stay below the threshold |
| Slicer retraction length | Slicer | — | Below the threshold, with margin (inferred: ≤ 1.5 mm) |
| `rotation_distance` | `[extruder]` | 10.0 (placeholder) with `gear_ratio: 46:10, 21:24` | Standard 100 mm extrude test |
| `microsteps`, `run_current` | `[extruder]`, `[tmc2209 extruder]` | 32 / 0.60 A | Match the NEMA14 rating |
| `dock_direction` | `toolhead.cfg` | `'Y+'` | From where your docks sit |
| `dock_position` X/Y per tool | `_VARS_Tn` | T0 (10, 0), T1 (50, 0) | Jog to each dock; RRF example spacing 40 mm |
| `dock_clearance` | `toolhead.cfg` | 50 mm | Distance that clears parked tools |
| `push_distance` | `toolhead.cfg` | 1 mm | Just enough to latch and release the push latch |
| `docking_speed` / `travel_speed` / `extruder_speed` | `toolhead.cfg` | 60 / 120 / 30 mm/s | Start at a quarter, raise after 100 clean changes |
| `z_hop_dist` | `toolhead.cfg` | 5 mm | Clear the print and dock |
| `dock_fixed_to_gantry` / `dock_position_z` | `toolhead.cfg` | True / 0 | True if docks ride the V2.4 gantry |
| Nozzle offsets X/Y/Z per tool | `_VARS_Tn` | 0.0 | Relative to T0; no helper macro yet. Z first with the probe, then X/Y with a print test or nozzle camera |
| `[probe]` offsets | `toolhead.cfg` | x 3, y 12, z 3 | Measure; calibrate Z with T0 |
| Heater PID per tool | `[extruderN]` | Placeholder values | `PID_CALIBRATE HEATER=extruderN TARGET=220` |
| Standby / active temperatures | Your macros | RRF: 205 / 220 °C | Per filament |
| Dock fan on-temperature | `[heater_fan dock_fan_tN]` | 50 °C | Default is fine |

## Open questions to ask on Discord

None of these are answered in the repo, PDF, BOM or public sources; the first three block Phase 1 purchasing.

- [ ] Answered: kit supplies them; community prefers X1C-style for the straight JST heater leads. Confirm which style your kit has.
- [ ] Answered: bought the all-inclusive kit ($310); contents in "Your build".
- [ ] Materials for the CNC plates, rack and SLS gears (now only matters for spares).
- [ ] Answered (2026-11-27): front, on the gantry (Option A). Printed brackets on the front Z-belt clamps hold a 2020 bar level with the gantry extrusion tops; draft v1 in the Dock decision section.
- [ ] How are tool cables routed: one umbilical per tool, a chain, something else?
- [ ] NEMA14 shaft length and motor spec if not using the AD5X motor.
- [ ] Recommended print material and settings for the tool bodies and docks.
- [ ] Is a 2026.10 assembly PDF or updated BOM coming, and what changed in assembly order?
- [ ] Answered: bugs 1–3 fixed by dylan9z\_ in help-forum files (2026-10-25), not yet in the repo. No V2.4 run reported yet.
- [ ] Where is the Hall-sensor branch, and the toolhead control PCB mentioned on Discord?

## Discord findings (read 2026-11-26)

The biggest finding: a community member, dylan9z\_, independently found and fixed the same Klipper bugs 1–3 and posted the fixed files, but they are not in the GitHub repo yet. Read from the YUDX server: announcement, news, faq, help-forum, firmware-suport and order-support. Not read in full: general and diy-builds, which are mostly chat and SV08 work.

**Klipper (help-forum “Klipper config and macros \[WIP\]”, 40 replies)**

- whyme12 started the config on 2026-10-19 and merged it into the repo as PR #5 on 2026-10-25. He says the macros are not fully tested and every value is a placeholder.
- On 2026-10-25 dylan9z\_ posted a merged and fixed set: `macros.cfg` (16 KB), `toolhead.cfg`, `tools_calibrate.cfg` and `tool_X.cfg`. Fixes he lists:
  - Offsets applied after `RESTORE_GCODE_STATE`; moves back XY first, then Z (our bug 2).
  - T0 resolves to `extruder` without the dummy extruder (our bug 1).
  - `M83` added in the dock macro (our bug 3).
  - `SET_CURRENT_TOOL` now activates and syncs the extruder and applies offsets. Before, after a reboot with T1 mounted, Klipper heated and extruded T0.
  - `CHANGE_TOOL` refuses to run unless homed, and checks the tool and extruder sections exist before any motion.
  - Mainsail/Fluidd tool buttons with colours and Spoolman spool per tool.
  - `[probe]` removed from `toolhead.cfg`, so it belongs in your own config.
- He set `min_extrude_temp: 0` in the tool template so cold tools can dock. whyme12 instead wants a temperature check that heats the tool first (our bug 4). Prefer the temperature check; a 0 °C limit lets the gears pull on solid filament.
- `tools_calibrate.cfg` measures tool offsets with a nozzle-contact probe pin on the bed. `TOOL_LOCATE_SENSOR` finds the pin with T0, then `TOOL_CALIBRATE_TOOL_OFFSET` measures each tool against it. You need a probe-pin sensor for this (not in the kit).
- The Hall-sensor check is prepared in the config but not in the macros or the printed parts.
- `klipper-toolchanger-easy` (a StealthChanger extension) was judged unable to drive the YUDX retract-to-open mechanism.

**Hardware**

- **Z probe:** the designer confirms a microswitch at the bottom of the head is the Z probe and bed-mesh probe, Klicky-style. A community CPAP + eddy-coil carriage (eric, EBB36 Gen2, 9 mm belts) and a V3 Cartographer mount concept exist but are not released.
- **Belt width:** the stock carriage takes 6 mm belts; builders with 9 or 10 mm belts are modifying it. Your printer runs 6 mm belts, so the stock carriage parts fit.
- **Hotends:** X1C-style hotends have straight standard JST heater leads; P1-series have a small 90° PCB connector that damages more easily. Either way the leads need extending. The thermistor is a generic 3950 100K (why\_me).
- **Nozzles:** the designer says V6 nozzles do not fit the Bambu hotend. Phaetus Conch M6 is a community-suggested clone that takes V6 nozzles.
- **Magnets:** the designer uses ordinary magnets, not a specific grade such as N35.
- **Dock depth:** about 60 mm from the front of the nozzle stop to the back (SV08 thread). Fixed front docks cost roughly 20 mm of Y on that machine.
- **Preheat:** handled by the slicer’s tool-change preheat time, not by the firmware.
- **Electronics:** the designer runs a FLY Super8 on RRF plus his own 8-tool expansion board on EXP2. Pulsar3D’s Hydra board (STM32F446, 8 heaters, 9 fan sets, 8 RGB, 8 endstops, USB or CAN, target about $60, shipping from mid-November) is a dedicated option. Your spare Octopus remains the no-cost route for tools 5–8.

**Kit and ordering**

- Kit listing: AliExpress item 1005013316279157. It does not sell to the EU; Taobao via Superbuy is the workaround. One US buyer reports no extra import fees.
- Package about 12 × 14 × 25 cm, 1.1 kg.
- A news-channel user saw $348 + $22 shipping for the all-inclusive kit on 2026-11-03.

**Kit instructions:** the PDF that came with the kit is byte-identical to the repo’s `YUDX Assembly Instruction.pdf` (42 pages, 2026-08-13). There is no newer kit-specific guide.

**Build logs and forks**

- [Team FDM: YUDX on Trident 300](https://www.teamfdm.com/forums/topic/11252-yudx-on-trident-300/) (mvdveer, from 2026-11-15). Same all-in-one kit; extruder arrived fully assembled.
  - All printed parts needed supports; he painted them on where needed.
  - Printing the tool front vertically, as its file name says, gave “terrible” results. Another orientation with painted supports worked.
  - He fitted heat-set inserts in every blind hole. The kit inserts are M3 but smaller in diameter than standard Voron inserts.
  - Belts enter the printhead from the back through a slot and exit at the centre. The microswitch wires run up the centre slot. The other wires go through the right-hand channel and up behind the hotend fan, before the extruder is mounted.
  - Discord advice he followed: build one tool first. He plans a Beacon later.
  - The manual does not cover wiring routing.
- [Team FDM: YUDX unboxing](https://www.teamfdm.com/forums/topic/11184-yudx-toolchanger-unboxing/) (mvdveer, 2026-11-05). He ordered on 2026-10-22 and it arrived in Australia on 2026-11-04. He confirms the extruder includes the stepper motor, and each hotend is packed with its thermistor. He reports 27 kits sold on AliExpress at that point.
- [wmac001/YUDX-tool-changer-reverse](https://github.com/wmac001/YUDX-tool-changer-reverse) (fork, 2026-11-15 to 2026-11-17). It adds a reverse-mount set of STLs and a STEP file in which the toolhead faces the rear, with docks behind the gantry (inferred). Extra parts: a Beacon cut-out part-fan seat (4.5 mm), an EBB42 connector strain relief for the carriage, and a per-tool USB strain relief, which suggests one USB-C cable per tool for the heater and thermistor. There is no README describing it; read it before choosing front or rear docks.

**Still unanswered on Discord:** how tool cables are routed. Dock mounting is settled by the CAD study (Option A).

## Community, links and sources

The project is one designer (dumpling, a university student in Shanghai) plus contributor whyme12, who wrote the Klipper config and parts library. Press coverage is light; no independent build logs turned up.

**Primary**

- [dumplinglab/YUDX-tool-changer](https://github.com/dumplinglab/YUDX-tool-changer) — repo, cloned and read in full (README, UPDATE.md, BOM.xlsx, Gcode, file tree, commit log)
- YUDX Assembly Instruction.pdf (42 pages, 2026-08-13) — in the repo and in this project
- [whyme12/YUDX-tool-changer](https://github.com/whyme12/YUDX-tool-changer) — contributor fork; identical to upstream as of 2026-11-25
- [What's Inside the YUDX Extruder?](https://www.youtube.com/watch?v=Vm4MIgcpSWI) — designer's teardown, 2026-08-13 (transcript read)
- [I made a tool changer called YUDX](https://www.youtube.com/watch?v=G3__Ysn6-TI) — first reveal, 2025-12-02
- Discord: README link `discord.gg/huHw8kzNXp`; others in circulation `4y8G8eyaZp` (PDF), `vE4ExaVR3`, `nTdjFM92z`. Kit orders via `#order-support`

**Secondary**

- [Chiptron.eu write-up](https://chiptron.eu/university-student-builds-3d-printer-with-diy-indx-instructions-and-files-are-open-source/) — mechanism summary, 8 tools on the designer's machine, 2,000-change test. It also mentions a dock microswitch, which the current BOM does not include
- [3D-Druck Forum thread](https://forum.drucktipps3d.de/forum/thread/49606-yudx-toolchanger-offene-diskussion-links-wissenswertes-etc/) — AliExpress kit, EU shipping block, early complaints about missing threads and shaft length, a mention of a Reddit patent-infringement claim (Reddit thread could not be opened here)
- Klipper source, [Klipper3d/klipper](https://github.com/Klipper3d/klipper) — used to verify bugs 1–3
- [BTT Manta M8P](https://global.bttwiki.com/M8P.html), [M8P V2](https://bttwiki.com/M8P-V2_0.html) — heater and fan outputs
- [Bambu heater/thermistor 24 V 48 W](https://printer-hub.ru/en/components/bambu-lab-p1p-thermistor-p1s-ceramic-cartridge-heater), [BIQU P1/X1 heater kit](https://www.biqu.equipment/collections/all/products/ceramic-heater-thermistor-48w-upgrade-kit-300-high-temperature-sensor-with-2pc-fixing-clip-compatible-with-bambu-lab-x1-carbon-x1-carbon-combo-3d-printer-hotend-parts)
- [INA HF0306-KF at RS](https://uk.rs-online.com/web/p/sprag-clutch-bearings/1741068) — one-way bearing spec

**Not reachable:** GitHub issues pages (blocked to this tool) and the Reddit thread. The two open issues are unread.
