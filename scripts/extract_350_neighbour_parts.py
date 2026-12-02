import sys, time, gc
from build123d import *
t=time.time()
asm=import_step('/home/claude/cad350/unz/2.4r2-350.step'); print('loaded',round(time.time()-t),flush=True)
want=['Front_Idler_B','Front_Idler_A','ZJoint_Mirror___1_','Z_Belt__1___2_','Z_Belt__1___1___1_','HFSB5-2020-430-LCP-RCP__3__Mirror__Mirror_',
      'HFSB5-2020-350__1_','XY_Joint_-_Left','Z_Idler_B__2_','A_Belt','B_Belt','Front_Door_Left']
done=set()
def walk(n,d):
    if n.label in want and n.label not in done:
        L=n.parent.global_location
        export_brep(Compound(n.wrapped).moved(L),f'nb/{n.label}.brep'); done.add(n.label); print('saved',n.label,flush=True); return
    if d<5:
        for c in n.children or []: walk(c,d+1)
walk(asm,0); print('missing',set(want)-done)
