import sys, glob, os
sys.path.insert(0,'/home/claude/optA')
from build123d import *
import optA_parts as P
nb={os.path.basename(f)[:-5]:import_brep(f) for f in glob.glob('nb/*.brep')}
nb['XY_Joint_-_Left']=nb['XY_Joint_-_Left'].moved(Location((0,-174.38,0)))   # joint pushed to its front stop
for k,v in nb.items(): bb=v.bounding_box(); print('NB',k,[round(x,1) for x in (*bb.min,*bb.max)])
zb=nb['Z_Belt__1___2_']
# where do the Z-belt strands sit just above the clamp?
sl=zb & Box(200,200,6).moved(Location((-100,-45,106)))
if sl is not None:
    for s in sl.solids(): b=s.bounding_box(); print('Z belt strand @Z103-109: X',round(b.min.X,1),round(b.max.X,1),'Y(bed-rel)',round(b.min.Y+50,1),round(b.max.Y+50,1))
sh=Location((0,-50,0))
parts={'bracket_L':P.bracket_left().moved(sh),'bar':P.bar().moved(sh)}
dk=Compound(import_step('/home/claude/yudx_src/repo/CAD/Dock.step').solids())
parts['dock@X-58']=dk.rotate(Axis.Y,180).moved(Location((-58,-96,99.4)))   # worst case: left-most dock position on the bar
def ov(a,b):
    v=0
    A=a.bounding_box()
    for s in b.solids():
        B=s.bounding_box()
        if A.min.X>B.max.X or B.min.X>A.max.X or A.min.Y>B.max.Y or B.min.Y>A.max.Y or A.min.Z>B.max.Z or B.min.Z>A.max.Z: continue
        for ps in a.solids():
            r=ps & s
            if r is not None: v+=sum(x.volume for x in r.solids())
    return v
for pn,p in parts.items():
    for nn,n in nb.items():
        if nn.endswith('A') or '1___1___1_' in nn or pn.startswith('dock'): continue
        print(f'{pn:10s} vs {nn:42s} overlap mm3 = {ov(p,n):.1f}')
