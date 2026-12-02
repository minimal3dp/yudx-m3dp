import time, sys, json, itertools
from build123d import import_step, Vector, Location
t=time.time()
asm = import_step(sys.argv[1]); print('loaded', time.time()-t, flush=True)
out={}
def gbb(node):
    bb=node.bounding_box(optimal=False)
    p=node.parent
    if p is None: return bb.min, bb.max
    L=p.global_location
    pts=[(L*Location((x,y,z))).position for x,y,z in itertools.product((bb.min.X,bb.max.X),(bb.min.Y,bb.max.Y),(bb.min.Z,bb.max.Z))]
    # L*Vector may return Location; handle
    vs=[]
    for q in pts:
        vs.append(q)
    mn=Vector(min(v.X for v in vs),min(v.Y for v in vs),min(v.Z for v in vs)); mx=Vector(max(v.X for v in vs),max(v.Y for v in vs),max(v.Z for v in vs))
    return mn,mx
def walk(node, path, depth):
    mn,mx=gbb(node)
    out['/'.join(path)]=[round(v,2) for v in (mn.X,mn.Y,mn.Z,mx.X,mx.Y,mx.Z)]
    if depth<4:
        for ch in node.children or []:
            walk(ch, path+[ch.label or '?'], depth+1)
    if len(out)%50==0:
        json.dump(out, open('bbs5.json','w')); print(len(out), time.time()-t, flush=True)
walk(asm,['root'],0)
json.dump(out, open('bbs5.json','w'))
print('done', time.time()-t, len(out), flush=True)
