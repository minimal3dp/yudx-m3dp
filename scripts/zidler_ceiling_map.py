"""
Height map under the top Z idler (front-left top corner of the frame), expressed as the
highest point a gantry part may reach at the CAD pose without cutting into stock Z travel.
Stock limit = 327.6 mm of gantry rise (the front-idler tensioner axle head touches first).
Usage: python3 -I zidler_ceiling_map.py <walk_dir>      (walk_dir from cad_walk_leaf_breps.py)
"""
import sys, json
from build123d.topology import Shape, Compound
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
from OCP.gp import gp_Lin, gp_Pnt, gp_Dir
R = {r['i']: r for r in json.load(open(f'{sys.argv[1]}/bbs.json'))}
def load(i):
    s = TopoDS_Shape(); BRepTools.Read_s(s, R[i]['brep'], BRep_Builder()); return Shape.cast(s)
T = Compound([load(i) for i, r in R.items() if 'brep' in r and 'Z Idler B (2)' in r['path']])
si = IntCurvesFace_ShapeIntersector(); si.Load(T.wrapped, 1e-4)
STOCK = 327.6
xs, ys = range(-130, -70, 2), range(-90, -26, 2)
print('CAD Y down, CAD X across. "." = nothing above.')
print('      ' + ''.join(f'{x:>5d}' for x in xs))
for y in ys:
    row = []
    for x in xs:
        si.Perform(gp_Lin(gp_Pnt(x, y, 0), gp_Dir(0, 0, 1)), 0, 1000)
        zs = [si.Pnt(k).Z() for k in range(1, si.NbPnt()+1)]
        row.append(f'{min(zs)-STOCK:5.0f}' if zs else '    .')
    print(f'{y:5d} ' + ''.join(row))
