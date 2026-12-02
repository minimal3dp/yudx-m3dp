import sys
from build123d import import_step, GeomType
s=import_step(sys.argv[1])
bb=s.bounding_box(); print('bbox',bb.min,bb.max,'size',bb.size)
print('volume',round(s.volume,1))
from collections import Counter
c=Counter()
for f in s.faces():
    if f.geom_type==GeomType.CYLINDER:
        r=round(f.radius,2); ax=f.axis_of_rotation if hasattr(f,'axis_of_rotation') else None
        cen=f.center()
        print('cyl r',r,'d',round(2*r,2),'center',tuple(round(v,1) for v in cen), 'axis', ax.direction if ax else '')
    c[str(f.geom_type)]+=1
print(c)
for f in s.faces():
    if f.geom_type==GeomType.PLANE and f.area>200:
        print('plane area',round(f.area,1),'normal',tuple(round(v,2) for v in f.normal_at()),'center',tuple(round(v,1) for v in f.center()))
