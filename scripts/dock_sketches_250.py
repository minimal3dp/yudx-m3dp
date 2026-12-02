import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
OUT='/home/claude/dockstudy/sketches/'
def R(ax,x0,y0,x1,y1,fc='none',ec='k',lw=1,ls='-',hatch=None,alpha=1,label=None,z=1):
    ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fc=fc,ec=ec,lw=lw,ls=ls,hatch=hatch,alpha=alpha,zorder=z))
    if label: ax.text((x0+x1)/2,(y0+y1)/2,label,ha='center',va='center',fontsize=7,zorder=5)
def T(ax,x,y,s,**k):
    k.setdefault('fontsize',7.5); ax.text(x,y,s,zorder=6,**k)
def dim(ax,x0,x1,y,s,c='crimson'):
    ax.annotate('',(x0,y),(x1,y),arrowprops=dict(arrowstyle='<->',color=c,lw=1))
    ax.text((x0+x1)/2,y+2,s,color=c,ha='center',va='bottom',fontsize=7.5,zorder=6)
GREY='#d9d9d9'; BLUE='#cfe2f3'; ORG='#fce5cd'; RED='#f4cccc'; GRN='#d9ead3'

# ---------- Sheet 1: Option A, side section (Y-Z), front region ----------
fig,ax=plt.subplots(figsize=(11,7.5))
nz=0  # nozzle at print height Z=0 (bed top) for the collision case; geometry relative to nozzle
# bed
R(ax,0,-10.1,254,-0.1,GREY,label='bed plate (Y 0 → 254 in 250 model; → 350 on yours)')
R(ax,-8,-0.84,0,-0.09,'k')
T(ax,30,-24,'flex-sheet tab Y−8 → 0',color='k')
# front frame
R(ax,-38,-58,-18,-38,GREY,label='frame')
R(ax,-38,352-0,-18,372,GREY,label='frame')
R(ax,-49,-58,-32,372,'none','#6fa8dc',lw=1.5,ls='--')
T(ax,-48,300,'door\n(inner\nface\nY−32)',color='#3d85c6')
# front idler (at X sides) relative to gantry. Gantry rides so that nozzle sits 40-66 below gantry ext.
# place gantry for nozzle at Z=0 : model nozzle Z21.9 -> offset -21.9
o=-21.9
R(ax,-36.1,55.4+o,20,101.8+o,ORG,ls='--',label='front idler\n(at X ends)')
R(ax,-8,61.4+o,254,88+o,'none','gray',ls=':')
T(ax,120,88+o+2,'gantry Y extrusions (at X ends, dotted)',color='gray',ha='center')
# X beam at stock front-most position: beam front = 41
bf=41
R(ax,bf,67.9+o,bf+28,87.9+o,BLUE,label='X beam\n(2020)')
R(ax,bf-21,39.6+o,bf+30,97.2+o,'none','#3d85c6',ls='-.')
T(ax,bf+31,40+o,'XY joint\n(stock front stop:\njoint hits idler)',color='#3d85c6')
# YUDX active nozzle stock front reach Y=+3
ax.plot([3],[0],'v',color='green',ms=9,zorder=7)
T(ax,4,4,'YUDX nozzle, stock\nfront reach ≈ Y+3',color='green')
# required park position
yp=-12
ax.plot([yp],[0],'v',color='crimson',ms=9,zorder=7)
# dock envelope: Y yp-50 .. yp+4 ; Z -7 .. +103 ; bar +83..+103 centred yp-31
R(ax,yp-50,-7,yp+4,83,RED,ec='crimson',alpha=.6,hatch='//',label='dock\n(envelope,\ninferred)')
R(ax,yp-31-10,83,yp-31+10,103,'#e06666',ec='crimson',label='2020\nbar')
dim(ax,yp,3,-30,'');T(ax,8,-36,'+15 mm more forward travel needed',color='crimson')
dim(ax,-62,-32,125,'docks ≈30 mm past door')
ax.plot([-8,-8],[-30,140],':',color='crimson'); T(ax,-7,130,'dock rear edge must be\nfront of Y−8 (tab), because\ndock bottom is 3.5–7 mm\nbelow nozzle tip',color='crimson')
T(ax,-145,-18,'parked nozzle\nY ≤ −12 →',color='crimson')
# max-Z clash: bar top = nozzle+103 vs front top extrusion bottom 352
ax.annotate('bar reaches front top\nextrusion at nozzle Z ≈ 249\n(250 model) → Z travel\nloss near max Z (inferred)',(-35,352),(-140,250),fontsize=7.5,
            arrowprops=dict(arrowstyle='->',color='crimson'),color='crimson')
ax.set_xlim(-150,280); ax.set_ylim(-70,380); ax.set_aspect('equal')
ax.set_xlabel('Y (mm)  ← front of printer          rear →'); ax.set_ylabel('Z (mm, bed top = 0, nozzle at first layer)')
ax.set_title('Sheet 1 — Option A: front docks on gantry bar. Side section, Voron 2.4 r2 CAD (250 model) + YUDX CAD\nRed = conflicts. Values relative to bed front edge; same offsets expected on a 350 (inferred).',fontsize=9)
ax.grid(alpha=.25)
fig.tight_layout(); fig.savefig(OUT+'sheet1_optionA_side.png',dpi=150); plt.close(fig)

# ---------- Sheet 2: Option A, top view (X-Y) on a 350 ----------
fig,ax=plt.subplots(figsize=(11,7.5))
# 350 frame: X -78..428, bed 0..350 ; front geometry same as model
W=350
R(ax,0,0,W,W,GREY); T(ax,W/2,80,'bed 350 × 350 (front edge)',ha='center')
R(ax,0,-8,W,0,'k')
R(ax,-78,-38,W+78,-18,GREY); T(ax,W/2,-28,'front frame extrusion (Y −38 → −18)',ha='center',va='center')
R(ax,-78,-38,-58,-11.5,'#999'); R(ax,W+58,-38,W+78,-11.5,'#999')
T(ax,-160,-25,'front vertical →',fontsize=7)
R(ax,-78,-49,W+78,-32,'none','#6fa8dc',ls='--'); T(ax,-150,-42,'door Y −49 → −32',color='#3d85c6')
R(ax,-78,-36.1,-31,20,ORG,ls='--',label='front\nidler'); R(ax,W+31,-36.1,W+78,20,ORG,ls='--',label='front\nidler')
R(ax,-85,-16,-51,23,'none','gray',ls=':'); R(ax,W+51,-16,W+85,23,'none','gray',ls=':')
T(ax,-125,25,'Z joints (dotted)',color='gray')
# 4 docks centred, 40 pitch, Y -62..-8
yp=-12; cx=W/2
for i in range(8):
    x0=cx-160+i*40
    solid= 2<=i<=5
    R(ax,x0+0.2,yp-50,x0+40.2,yp+4,RED if solid else 'none',ec='crimson',ls='-' if solid else '--',alpha=.7 if solid else 1,
      label=f'T{i-2}' if solid else None)
R(ax,cx-170,yp-41,cx+170,yp-21,'none','#990000',lw=1.5)
T(ax,cx+172,yp-31,'2020 bar (≈Y −53 → −33)',color='#990000',va='center')
dim(ax,cx-80,cx+80,-75,'4 docks = 160 mm')
dim(ax,cx-160,cx+160,-92,'8 docks = 320 mm (room between verticals: 470 mm on a 350)')
T(ax,cx-160,-110,'Solid = 4 tools now. Dashed = room for 8 later (out of scope now).',color='crimson')
ax.set_xlim(-170,W+170); ax.set_ylim(-125,120); ax.set_aspect('equal')
ax.set_xlabel('X (mm)'); ax.set_ylabel('Y (mm)  front ↓')
ax.set_title('Sheet 2 — Option A, top view of the front, scaled to a 350 (front offsets from 250 CAD, inferred)\nDocks sit outside the bed, straddling the frame/door plane → needs a door spacer or front extension.',fontsize=9)
ax.grid(alpha=.25)
fig.tight_layout(); fig.savefig(OUT+'sheet2_optionA_top.png',dpi=150); plt.close(fig)

# ---------- Sheet 3: Option B rear (reverse) vs travel window ----------
fig,(a1,a2)=plt.subplots(2,1,figsize=(11,8.5),gridspec_kw={'height_ratios':[1.5,1]})
o=-21.9
R(a1,0,-10.1,254,-0.1,GREY,label='bed (250 model)')
R(a1,27,-13.6,262,-10.1,'#bbb'); T(a1,262,-16,'heater Y262',fontsize=7)
R(a1,314,16+o,374,106.3+o,ORG,ls='--',label='B drives\n(Y 314–374)')
R(a1,348,68+o,368,88+o,BLUE,label='rear\n2020')
R(a1,328,63+o,353,93+o,'none','gray',ls=':'); T(a1,329,95+o,'Z chain guide\n(X 113–236)',color='gray')
R(a1,352,352,372,372,GREY); R(a1,352,-58,372,-38,GREY)
ypr=258
R(a1,ypr-4,-7,ypr+50,83,GRN,ec='green',hatch='\\\\',alpha=.7,label='rear docks\n(inferred)')
R(a1,ypr+31-10,83,ypr+31+10,103,'#93c47d',ec='green',label='bar')
dim(a1,254,314,120,'gap bed→B drives = 60 mm; dock needs ≈54')
a1.set_xlim(-60,390); a1.set_ylim(-70,170); a1.set_aspect('equal'); a1.grid(alpha=.25)
a1.set_title('Sheet 3 — Option B: rear docks with reversed toolhead (wmac001 fork). Side section, 250 model.\nDocks physically fit behind the bed. The problem is the nozzle travel window (below).',fontsize=9)
a1.set_xlabel('Y (mm)')
# travel windows
R(a2,0,0.5,254,1.5,GREY,label='bed Y 0–254')
R(a2,3,2,246,3,BLUE,label='YUDX forward toolhead nozzle ≈ Y 3–246')
R(a2,107,3.5,350,4.5,GRN,label='reversed toolhead nozzle ≈ Y 107–350 (inferred)')
R(a2,0,3.5,107,4.5,RED,label='≈104 mm of bed lost')
a2.set_xlim(-60,390); a2.set_ylim(0,5.5); a2.set_yticks([]); a2.set_xlabel('Y (mm)')
a2.set_title('Reach: XY joints stop on the front idlers and B drives either way; reversing only moves the nozzle behind the beam.\nOn a stock V2.4 (fixed bed, fixed drives) that shifts the print window back. Reverse fork CAD is a Trident CNC gantry.',fontsize=8.5)
fig.tight_layout(); fig.savefig(OUT+'sheet3_optionB_rear.png',dpi=150); plt.close(fig)
print('ok')
