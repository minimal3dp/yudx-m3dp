"""YUDX Option A dock-bar brackets for a stock Voron 2.4 r2 (350). DRAFT v0.
Frame: X = Voron CAD X (bed X0..350 -> CAD -50..300 on the 350 model... kept as CAD X),
       Y = mm behind the STOCK bed-plate front edge (CAD Y + 50), Z = CAD Z (gantry in CAD pose).
All values marked MEASURE must be confirmed on the real printer."""
from build123d import *

# ---- parameters -------------------------------------------------------------
X_CENTRE      = 127.0    # gantry centre line in CAD X
CLAMP_TOP_Z   = 98.4     # top of Z_Belt_Clamp_Upper                      MEASURE
EXTR_TOP_Z    = 88.0     # top of gantry Y extrusions = bar bottom (designer's layout)
M5_X          = -118.0   # idler M5 screws (through clamp into gantry extrusion)
M5_Y          = (-1.8, 13.8)                                             # MEASURE (15.6 apart)
PAD_X         = (-128.0, -108.5)
PAD_Y         = (-7.5, 20.0)
BELT_Y        = (1.5, 10.5)   # Z belt strand rising at clamp inner edge  MEASURE
TENSIONER_TOP = 100.5
VERTICAL_X    = -108.0   # inner face of front frame vertical
IDLER_IN_X    = -81.0    # inboard face of front idler
PARK_Y        = 4.0      # parked nozzle Y (1 mm before the XY-joint hard stop at +3) MEASURE
BAR_C_FROM_NOZ= 31.0     # bar centre is 31 mm in front of the parked nozzle (YUDX Dock.step)
BAR           = 20.0
BAR_LEN       = 400.0    # stock length of the 2020 you have; bar is centred on the gantry
SEAT_T        = 9.0      # material under M5 heads -> M5x25 gives stock thread engagement
TOP_T         = 6.8      # tongue thickness over the bar
TONGUE_LEN    = 32.0
LIP_T         = 6.0
HOLE          = 5.6
CBORE         = 10.5

bar_y0 = PARK_Y - BAR_C_FROM_NOZ - BAR/2      # front face of bar
bar_y1 = bar_y0 + BAR                         # rear face
bar_z0, bar_z1 = EXTR_TOP_Z, EXTR_TOP_Z + BAR
bar_x0 = X_CENTRE - BAR_LEN/2                 # bar end
assert bar_x0 >= IDLER_IN_X + 3.0, 'bar too long: hits the front idlers'
top_z  = bar_z1 + TOP_T
arm_z0 = TENSIONER_TOP + 1.5
arm_x0 = VERTICAL_X + 1.5

def box(x,y,z):
    return Box(x[1]-x[0], y[1]-y[0], z[1]-z[0], align=Align.MIN).moved(Location((x[0],y[0],z[0])))

def bracket_left():
    neck_y1 = BELT_Y[0] - 1.2
    p  = box(PAD_X, PAD_Y, (CLAMP_TOP_Z, top_z))
    p += box((PAD_X[1], arm_x0), (PAD_Y[0], neck_y1), (arm_z0, top_z))                 # neck
    p += box((arm_x0, bar_x0-0.5), (bar_y0, neck_y1), (arm_z0, top_z))                 # arm + bar end stop
    p += box((bar_x0-0.5, bar_x0+TONGUE_LEN), (bar_y0, bar_y1), (bar_z1, top_z))       # tongue on bar top
    p += box((bar_x0-0.5, bar_x0+TONGUE_LEN), (bar_y1, bar_y1+LIP_T), (bar_z0+2, top_z))  # lip behind bar
    # Z-belt relief at the clamp's inner edge
    p -= box((PAD_X[1]-2.5, PAD_X[1]), (neck_y1, BELT_Y[1]+2), (CLAMP_TOP_Z, top_z))
    seat = CLAMP_TOP_Z + SEAT_T
    for y in M5_Y:
        p -= Cylinder(HOLE/2, 60).moved(Location((M5_X, y, CLAMP_TOP_Z)))
        p -= Cylinder(CBORE/2, 40, align=(Align.CENTER,Align.CENTER,Align.MIN)).moved(Location((M5_X, y, seat)))
    for dx in (10.0, 24.0):                                                            # bar top slot
        p -= Cylinder(HOLE/2, 60).moved(Location((bar_x0+dx, (bar_y0+bar_y1)/2, top_z)))
    p -= Cylinder(HOLE/2, 40, rotation=(90,0,0)).moved(Location((bar_x0+17.0, bar_y1, bar_z0+BAR/2)))  # bar rear slot
    return p

def bar():
    return box((bar_x0, 2*X_CENTRE-bar_x0), (bar_y0, bar_y1), (bar_z0, bar_z1))

def bracket_right():
    return mirror(bracket_left(), Plane.YZ.offset(X_CENTRE))

if __name__ == "__main__":
    L, R, B = bracket_left(), bracket_right(), bar()
    print("bar length", B.bounding_box().size.X)
    print("bar Y", bar_y0, bar_y1, "Z", bar_z0, bar_z1, "X", bar_x0, 2*X_CENTRE-bar_x0)
    for n,s in (("left",L),("right",R)):
        bb=s.bounding_box(); print(n, bb.min, bb.max, "vol cm3", round(s.volume/1000,1), "solids", len(s.solids()))
        export_step(s, f"out/yudx_optA_dock_bar_bracket_{n}_v1_400bar.step")
        # print orientation: flat top face on the bed
        pr = s.rotate(Axis.X, 180); pb=pr.bounding_box(); pr = pr.moved(Location((-pb.min.X,-pb.min.Y,-pb.min.Z)))
        export_stl(pr, f"out/yudx_optA_dock_bar_bracket_{n}_v1_400bar.stl", tolerance=0.02, angular_tolerance=0.2)
