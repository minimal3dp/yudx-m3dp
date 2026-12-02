"""
YUDX Option A dock-bar brackets, v2: integrated upper Z belt clamp.
Voron 2.4r2 350, stock front idlers, 400 mm 2020 dock bar.

Coordinates = hartk1213 2.4r2-350 CAD (gantry in its CAD pose):
  X  = CAD X (bed X -50..304, centre 127)
  Y  = CAD Y. Project-doc Y = CAD Y + 50 (bed front edge at CAD Y -50)
  Z  = CAD Z (bed top ~0, gantry Y extrusions Z 68..88)

What changed from v1:
  - The stock "Z Belt Clamp Upper" is replaced. Its exact 20 x 28 x 5.2 mm plate,
    belt recess and two 5.4 mm holes are reproduced as the base of this part, so
    the Z belt end is clamped exactly as stock.
  - The stock M5x16 BHCS are reused. Their heads seat at the stock height (Z 98.4)
    at the bottom of 10.5 mm counterbores, so thread engagement is unchanged.
  - Bar height is now referenced to the front idler top (Z 93.2), one printed
    part fewer in the height stack than v1.
  - The arm over the tensioner is a 12 mm deck instead of a 7.8 x 12.8 mm neck.
"""
from build123d import *

# ---------------- parameters ----------------
BAR_LEN   = 400.0           # 2020 dock bar length
X_CENTRE  = 127.0           # gantry centre (mirror plane)
BAR_Y0, BAR_Y1 = -87.0, -67.0
BAR_Z0, BAR_Z1 = 88.0, 108.0   # bar bottom level with gantry extrusion top
END_GAP   = 0.5             # end stop gap to bar end

# stock upper Z belt clamp (from CAD)
CL_X0, CL_X1 = -128.0, -108.0
CL_Y0, CL_Y1 = -58.0, -30.0
CL_Z0, CL_Z1 = 93.2, 98.4      # seats on idler top at Z 93.2
CL_R      = 3.0
CL_HOLES  = [(-118.0, -51.8), (-118.0, -36.3)]   # M5, 15.5 mm pitch
CL_HOLE_D = 5.4
BELT_RECESS = dict(x0=-129.0, x1=-108.0, y0=-50.0, y1=-38.1, depth=0.6)

CBORE_D   = 10.5            # M5 BHCS head 9.5 mm + clearance
TOP_Z     = 114.0           # flat top (print face). Sets Z headroom under the top Z idler: see notes.
DECK_Z0   = 102.0           # deck underside over the front-idler tensioner (axle head top Z 100.4)
DECK_Z0_FRONT = 98.4        # deck underside in front of Y -70 (front idler top Z 96.1)
TENS_Y_FRONT  = -70.0
SLIDE_X_MIN  = -112.5       # Z MGN9 rail on the frame vertical ends at X -113.5 (frame-fixed)
VERT_Y_MAX   = -67.0        # frame vertical inner face Y -68 for X < -108
RISER_Y0     = -60.5        # Z rail screw heads reach Y -62 for X -121..-115
BELT_X       = -108.5       # Z belt drop at X -107.9..-106.6, Y -48.5..-39.5
BELT_FRONT_Y = -50.0
TONGUE_T  = 6.0             # bar holder plate thickness
TONGUE_X1 = -41.0           # inboard end of holder (free bar starts here)
M5_CLR    = 5.5

bar_x0 = X_CENTRE - BAR_LEN / 2          # -73
stop_x = bar_x0 - END_GAP                 # -73.5
stop_x0 = stop_x - 4.0                    # 4 mm end stop wall

def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0+x1)/2, (y0+y1)/2, (z0+z1)/2) * Box(x1-x0, y1-y0, z1-z0)

def rounded_plate(x0, x1, y0, y1, z0, z1, r):
    sk = Pos((x0+x1)/2, (y0+y1)/2) * RectangleRounded(x1-x0, y1-y0, r)
    return Pos(0, 0, z0) * extrude(sk, z1-z0)

def prism(pts, z0, z1):
    return Pos(0, 0, z0) * extrude(Polygon(*pts, align=None), z1-z0)

def left_bracket():
    # 1. clamp base: replica of the stock Z Belt Clamp Upper (belt recess open at the outboard end)
    clamp = rounded_plate(CL_X0, CL_X1, CL_Y0, CL_Y1, CL_Z0, CL_Z1, CL_R)
    br = BELT_RECESS
    clamp -= box(br['x0'], br['x1']+1, br['y0'], br['y1'], CL_Z0-1, CL_Z0+br['depth'])

    # 2. riser over the clamp, outboard of the Z belt drop, forward to the Z rail screw line
    riser = rounded_plate(CL_X0, BELT_X, RISER_Y0, CL_Y1, CL_Z1-0.01, TOP_Z, CL_R)
    # 3. web between the Z rail and the frame vertical, tying the deck front into the riser
    web = box(SLIDE_X_MIN, BELT_X+0.5, VERT_Y_MAX, RISER_Y0+1, CL_Z1-0.01, TOP_Z)

    # 4. deck: in front of the Z belt, over the front-idler tensioner, to the bar end
    deck_pts = [(BELT_X, RISER_Y0), (BELT_X, VERT_Y_MAX), (-107.0, VERT_Y_MAX), (-107.0, -82.0),
                (stop_x, -82.0), (stop_x, BELT_FRONT_Y), (BELT_X, BELT_FRONT_Y)]
    deck  = prism(deck_pts, DECK_Z0, TOP_Z)
    deck += box(-107.0, stop_x, -82.0, TENS_Y_FRONT, DECK_Z0_FRONT, TOP_Z)

    # 5. bar holder: end stop, top plate, rear plate
    y_front = BAR_Y0 + 0.5
    endstop = box(stop_x0, stop_x, y_front, BELT_FRONT_Y, BAR_Z0, TOP_Z)
    top     = box(stop_x0, TONGUE_X1, y_front, BAR_Y1 + TONGUE_T, BAR_Z1, BAR_Z1 + TONGUE_T)
    rear    = box(stop_x0, TONGUE_X1, BAR_Y1, BAR_Y1 + TONGUE_T, BAR_Z0, BAR_Z1 + TONGUE_T)

    part = clamp + riser + web + deck + endstop + top + rear

    # clamp screws: stock M5x16 BHCS, heads seat at the stock height Z 98.4
    for (x, y) in CL_HOLES:
        part -= Pos(x, y, (CL_Z0+TOP_Z)/2) * Cylinder(CL_HOLE_D/2, TOP_Z-CL_Z0+2)
        part -= Pos(x, y, (CL_Z1+TOP_Z+2)/2) * Cylinder(CBORE_D/2, TOP_Z-CL_Z1+2)
    # bar screws: 2 x M5x12 into the top slot, 1 x M5x12 into the rear slot
    bar_yc = (BAR_Y0+BAR_Y1)/2
    for x in (bar_x0 + 8.0, TONGUE_X1 - 8.0):
        part -= Pos(x, bar_yc, BAR_Z1 + TONGUE_T/2) * Cylinder(M5_CLR/2, TONGUE_T+2)
    rx = (bar_x0 + TONGUE_X1)/2
    part -= Pos(rx, BAR_Y1 + TONGUE_T/2, (BAR_Z0+BAR_Z1)/2) * Rot(90, 0, 0) * Cylinder(M5_CLR/2, TONGUE_T+2)
    return part

def right_bracket(left):
    return mirror(left, about=Plane.YZ.offset(X_CENTRE))

def dock_bar():
    return box(bar_x0, bar_x0 + BAR_LEN, BAR_Y0, BAR_Y1, BAR_Z0, BAR_Z1)

if __name__ == "__main__":
    import os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    os.makedirs(out, exist_ok=True)
    L = left_bracket(); Rt = right_bracket(L)
    print("left volume cm3", round(L.volume/1000, 1), "valid", L.is_valid)
    print("left bbox", L.bounding_box())
    print("right bbox", Rt.bounding_box())
    for name, p in (("left", L), ("right", Rt)):
        export_step(p, f"{out}/yudx_optA_dock_bar_bracket_{name}_v2.step")
        export_stl(p, f"{out}/yudx_optA_dock_bar_bracket_{name}_v2.stl")
    export_step(dock_bar(), f"{out}/dock_bar_400.step")
