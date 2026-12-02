"""
Render the Option A v2 left bracket on the front-left gantry corner (two views, PNG).
Usage: python3 -I render_bracket_v2_on_corner.py <walk_dir> <bracket_script.py> <out.png>
"""
import sys, json, struct, tempfile, importlib.util
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from build123d import *
from build123d.topology import Shape
from OCP.BRepTools import BRepTools
from OCP.TopoDS import TopoDS_Shape
from OCP.BRep import BRep_Builder
walk, script, out = sys.argv[1:4]
R = {r['i']: r for r in json.load(open(f'{walk}/bbs.json'))}
def load(i):
    s = TopoDS_Shape(); BRepTools.Read_s(s, R[i]['brep'], BRep_Builder()); return Shape.cast(s)
def find(pat): return [i for i, r in R.items() if 'brep' in r and pat in r['path']]
spec = importlib.util.spec_from_file_location('d', script); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
L = d.left_bracket(); bar = d.dock_bar() & Pos(-50, -77, 98)*Box(60, 30, 30)
def tris(shape, tol=0.3):
    f = tempfile.mktemp(suffix='.stl'); export_stl(shape, f, tolerance=tol)
    data = open(f, 'rb').read(); n = struct.unpack('<I', data[80:84])[0]
    a = np.frombuffer(data[84:84+n*50], dtype=np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))
    return a['v'].reshape(-1, 3, 3)
clip = Pos(-85, -50, 110)*Box(100, 100, 80)
ctx = [('Front Idler B Top', '#9aa0a6', .9), ('Tensioner B:1/=>', '#6b7280', .9), ('Tensioner B:1/M5x40', '#444', .9),
       ('Front Idler B:1/M5x16', '#444', .9), ('Z Belt (1) (2)', '#111', .9), ('HFSB5-2020-350 (1)', '#c0c4c8', .45),
       ('MGN9 - 300mm (3)(Mirror)(Mirror)(Mirror):1/=>', '#888', .45), ('HFSB5-2020-430-LCP-RCP (3)(Mirror)(Mirror)', '#b0b4b8', .45)]
meshes = []
for pat, c, a in ctx:
    for i in find(pat):
        s = load(i) & clip
        if s and s.volume > 0: meshes.append((tris(s, 0.4), c, a))
TL, TB = tris(L, 0.15), tris(bar)
fig = plt.figure(figsize=(12, 6.2), dpi=130)
for k, (el, az, title) in enumerate([(28, -130, 'Front-left corner, seen from front-left'), (60, -45, 'From above, inboard side')]):
    ax = fig.add_subplot(1, 2, k+1, projection='3d')
    for m, c, a in meshes: ax.add_collection3d(Poly3DCollection(m, facecolor=c, edgecolor='none', alpha=a))
    ax.add_collection3d(Poly3DCollection(TB, facecolor='#d0d4d8', edgecolor='none', alpha=.9))
    ax.add_collection3d(Poly3DCollection(TL, facecolor='#e8702a', edgecolor='#7a3410', linewidths=.05))
    ax.set_xlim(-130, -35); ax.set_ylim(-95, 0); ax.set_zlim(70, 165); ax.set_box_aspect((1, 1, 1))
    ax.view_init(el, az); ax.set_axis_off(); ax.set_title(title, fontsize=10)
fig.text(.5, .03, 'Orange: v2 left bracket. Dark grey: front idler, tensioner, M5 clamp screws. Black: Z belt. '
         'Light grey: gantry extrusion, frame vertical, Z rail, 2020 dock bar (cut).', ha='center', fontsize=8)
plt.savefig(out, bbox_inches='tight')
