"""
Clearance and Z-headroom check for the Option A v2 left bracket (2026-12-01).

Inputs:
  - cad/bbs.json + cad/brep/*.brep from scripts/cad_walk_leaf_breps.py (run on 2.4r2-350.step)
  - cad/option-a-brackets/v2/yudx_optA_brackets_v2_build123d.py

Checks:
  1. Gantry-mounted parts at the CAD pose: 3D boolean intersection.
  2. XY joints moved to their front stop (min Y -30, against the front idler rear face).
  3. Frame-fixed parts: intersection with the bracket footprint swept over the gantry's Z travel (Z 60..450).
  4. Z headroom: how far the gantry corner can rise before touching the top Z idler, stock vs v2.
Usage: python3 -I bracket_v2_clearance_and_headroom_check.py <walk_dir> <bracket_script.py>
"""
import sys, json, importlib.util
from build123d import *
from build123d.topology import Shape, Compound
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
from OCP.BRepExtrema import BRepExtrema_DistShapeShape

walk_dir, script = sys.argv[1], sys.argv[2]
R = {r['i']: r for r in json.load(open(f'{walk_dir}/bbs.json'))}
def load(i):
    s = TopoDS_Shape(); BRepTools.Read_s(s, R[i]['brep'], BRep_Builder()); return Shape.cast(s)
def dist(a, b): return BRepExtrema_DistShapeShape(a.wrapped, b.wrapped).Value()
def find(pat): return [i for i, r in R.items() if 'brep' in r and pat in r['path']]

spec = importlib.util.spec_from_file_location('d', script); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
L = d.left_bracket()
bb = L.bounding_box(); M = 3
def near(b, dy=0, sweep=False):
    return (b[0] < bb.max.X+M and b[3] > bb.min.X-M and b[1]+dy < bb.max.Y+M and b[4]+dy > bb.min.Y-M and
            (sweep or (b[2] < bb.max.Z+M and b[5] > bb.min.Z-M)))

prism = None
for f in L.faces():
    if f.geom_type == GeomType.PLANE and abs(f.normal_at().Z) > 0.99:
        p = extrude(Pos(0, 0, 60-f.center().Z)*f, 390 if f.normal_at().Z > 0 else -390)
        prism = p if prism is None else prism + p

CLAMP_UPPER = find('Front Idler B:1/Z Belt Clamp Upper')   # replaced by the bracket
DY = -30.0 - 144.4
print('== interference (mm3); parts with no overlap are not listed ==')
for i, r in R.items():
    if 'brep' not in r or i in CLAMP_UPPER: continue
    p, b = r['path'], r['bb']
    gantry = p.startswith('Gantry') or 'Gantry Extrusions' in p
    zbelt = 'Z Belt (' in p
    if 'XY Joint' in p and near(b, DY): x = load(i).moved(Location((0, DY, 0))) & L; tag = 'joint@front'
    elif gantry and near(b): x = load(i) & L; tag = 'gantry'
    elif zbelt and near(b): x = load(i) & L; tag = 'zbelt@pose'
    elif not gantry and not zbelt and near(b, sweep=True): x = load(i) & prism; tag = 'frame swept'
    else: continue
    v = x.volume if x else 0.0
    if v > 1e-3: print(f'{v:9.2f}  {tag:12s} {i:5d} {p[-80:]}')

T = Compound([load(i) for i in find('Z Idler B (2)')])
def clear_z(shape):
    lo, hi = 0.0, 400.0
    for _ in range(40):
        m = (lo+hi)/2
        if dist(shape.moved(Location((0, 0, m))), T) > 1e-3: lo = m
        else: hi = m
    return lo
stock_ids = find('Front Idler B:1/Front Idler B') + find('Tensioner B:1/=>') + find('Tensioner B:1/M5x40') + CLAMP_UPPER + find('Front Idler B:1/M5x16')
print('\n== Z headroom above the CAD pose before touching the top Z idler ==')
print('stock gantry corner:', round(clear_z(Compound([load(i) for i in stock_ids])), 1), 'mm')
print('v2 bracket         :', round(clear_z(L), 1), 'mm')
print('\n== minimum distances (mm) ==')
for pat in ('Tensioner B:1/=>', 'Tensioner B:1/M5x40', 'Front Idler B:1/M5x16', 'Front Idler B Top', 'Z Belt (1) (2)',
            'MGN9 - 300mm (3)(Mirror)(Mirror)(Mirror):1/=>', 'M3x8 SHCS (146)', 'HFSB5-2020-430-LCP-RCP (3)(Mirror)(Mirror)'):
    for i in find(pat):
        print(f'{dist(load(i), L):6.2f}  {R[i]["path"].split("/")[-1][:50]}')
for i in find('XY Joint - Left:1/=>'):
    print(f'{dist(load(i).moved(Location((0, DY, 0))), L):6.2f}  XY joint left at front stop')
