# Walk a Voron assembly STEP: global bbox per leaf part -> bbs.json, and BREPs of the front-left corner parts.
# Usage: python3 -I cad_walk_leaf_breps.py 2.4r2-350.step <out_dir>   (about 90 s, 7 GB RAM is plenty)
# Walk the 350 STEP, record global bbox per leaf part, and save BREPs of parts near the front-left corner.
import sys, json, os
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_Label
from OCP.collections import Sequence_TDF_Label as TDF_LabelSequence
from OCP.TDataStd import TDataStd_Name
from OCP.TopLoc import TopLoc_Location
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepTools import BRepTools
from OCP.IFSelect import IFSelect_RetDone
path, out = sys.argv[1], sys.argv[2]
os.makedirs(out+'/brep', exist_ok=True)
doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
r = STEPCAFControl_Reader(); r.SetNameMode(True)
assert r.ReadFile(path) == IFSelect_RetDone
r.Transfer(doc)
st = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
def name(l):
    n = TDataStd_Name()
    return n.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(), n) else '?'
recs=[]; k=[0]
def walk(lab, loc, pth):
    if st.IsReference_s(lab):
        ref=TDF_Label(); st.GetReferredShape_s(lab, ref)
        walk(ref, loc.Multiplied(st.GetLocation_s(lab)), pth+[name(lab)]); return
    if st.IsAssembly_s(lab):
        seq=TDF_LabelSequence(); st.GetComponents_s(lab, seq)
        for i in range(1, seq.Length()+1): walk(seq.Value(i), loc, pth)
        return
    s = st.GetShape_s(lab).Moved(loc)
    b=Bnd_Box(); BRepBndLib.Add_s(s,b,False)
    if b.IsVoid(): return
    p,q=b.CornerMin(),b.CornerMax(); bb=(p.X(),p.Y(),p.Z(),q.X(),q.Y(),q.Z()); k[0]+=1
    rec={'i':k[0],'path':'/'.join(pth+[name(lab)]),'bb':bb}
    # front-left region (filled in after first pass if needed): save everything with xmin<0 and near front
    if bb[0] < -30 and bb[3] < 80:
        f=f"{out}/brep/{k[0]}.brep"; BRepTools.Write_s(s,f); rec['brep']=f
    recs.append(rec)
top=TDF_LabelSequence(); st.GetFreeShapes(top)
for i in range(1, top.Length()+1): walk(top.Value(i), TopLoc_Location(), [])
json.dump(recs, open(out+'/bbs.json','w'))
print(len(recs), sum('brep' in r for r in recs))
