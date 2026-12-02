import sys, numpy as np, matplotlib; matplotlib.use('Agg')
sys.path.insert(0,'/home/claude/optA')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from build123d import *
import optA_parts as P
sh=Location((0,-50,0))
br=P.bracket_left().moved(sh); idl=import_brep('nb/Front_Idler_B.brep')
for ps in []:
    for s in idl.solids():
        r=ps & s
        if r is not None and r.solids():
            for x in r.solids(): b=x.bounding_box(); print('overlap piece', [round(v,1) for v in (*b.min,*b.max)], round(x.volume,1))
def tris(shape,tol=0.3):
    out=[]
    for s in shape.solids():
        try: v,t=s.tessellate(tol,0.4)
        except Exception: continue
        if len(t): V=np.array([[p.X,p.Y+50,p.Z] for p in v]); out.append(V[np.array(t)])
    return np.concatenate(out)
dk=Compound(import_step('/home/claude/yudx_src/repo/CAD/Dock.step').solids())
items=[(br,'#e06666',1),(P.bar().moved(sh)&Box(160,60,60).moved(Location((-40,-75,98))),'#bbbbbb',.9),
       (idl,'#f6b26b',.9),(import_brep('nb/Z_Belt__1___2_.brep')&Box(80,40,110).moved(Location((-110,-45,95))),'#222222',1),
       (import_brep('nb/HFSB5-2020-430-LCP-RCP__3__Mirror__Mirror_.brep')&Box(40,40,150).moved(Location((-118,-78,75))),'#9fc5e8',.35),
       (import_brep('nb/HFSB5-2020-350__1_.brep')&Box(40,90,40).moved(Location((-118,-20,78))),'#9fc5e8',.6),
       (dk.rotate(Axis.Y,180).moved(Location((-20,-96,99.4))),'#93c47d',.5)]
T=[(tris(s),c,a) for s,c,a in items]
fig=plt.figure(figsize=(15,6.2))
for i,(el,az,t) in enumerate([(28,-55,'from front-right, above'),(30,125,'from behind (bed side)'),(89,-90,'top view')]):
    ax=fig.add_subplot(1,3,i+1,projection='3d')
    for tr,c,a in T: ax.add_collection3d(Poly3DCollection(tr,facecolor=c,edgecolor='none',alpha=a))
    ax.set_xlim(-135,5); ax.set_ylim(-70,70); ax.set_zlim(20,160); ax.view_init(el,az); ax.set_title(t,fontsize=9)
    ax.set_xlabel('X'); ax.set_ylabel('Y (0 = stock bed front edge)'); ax.set_zlabel('Z')
fig.suptitle('Option A, front-left gantry corner (350 CAD). Red = new bracket, grey = 2020 dock bar, green = first YUDX dock,\norange = stock front idler, black = Z belt, blue = frame vertical + gantry extrusion',fontsize=9)
fig.tight_layout(); fig.savefig('out/optA_bracket_corner.png',dpi=120)
