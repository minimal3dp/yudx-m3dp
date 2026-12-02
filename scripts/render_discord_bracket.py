import sys, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from build123d import import_step, Box, Location
s=import_step(sys.argv[1])
def tris(shape):
    v,t=shape.tessellate(0.2,0.3); V=np.array([[p.X,p.Y,p.Z] for p in v]); return V[np.array(t)]
ex1=Box(20,20,70).locate(Location((20,-10,-10)))   # inferred 2020 #1 along Z
ex2=Box(60,20,20).locate(Location((-20,10,2.5)))   # inferred 2020 #2 along X
fig=plt.figure(figsize=(12,5))
for i,(el,az,title) in enumerate([(25,-60,'iso'),(90,-90,'top (look down Z)'),(0,-90,'front (look along Y)')]):
    ax=fig.add_subplot(1,3,i+1,projection='3d')
    ax.add_collection3d(Poly3DCollection(tris(s),facecolor='#e06666',edgecolor='none',alpha=1))
    for e,c in ((ex1,'#9fc5e8'),(ex2,'#b6d7a8')):
        ax.add_collection3d(Poly3DCollection(tris(e),facecolor=c,edgecolor='none',alpha=.35))
    ax.set_xlim(-45,45);ax.set_ylim(-45,45);ax.set_zlim(-45,45);ax.view_init(el,az);ax.set_title(title,fontsize=9)
    ax.set_xlabel('X');ax.set_ylabel('Y');ax.set_zlabel('Z')
fig.suptitle('parking_rack_corner_bracket.STEP (red, 65×45×45 mm). Blue/green = 2020 positions inferred from its contact faces and M5 slots',fontsize=9)
fig.tight_layout(); fig.savefig('bracket.png',dpi=130)
