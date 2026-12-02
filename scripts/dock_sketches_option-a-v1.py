import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
def R(ax,x0,y0,x1,y1,fc='none',ec='k',lw=1,ls='-',hatch=None,alpha=1,label=None,fs=7):
    ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fc=fc,ec=ec,lw=lw,ls=ls,hatch=hatch,alpha=alpha))
    if label: ax.text((x0+x1)/2,(y0+y1)/2,label,ha='center',va='center',fontsize=fs)
def T(ax,x,y,s,**k): k.setdefault('fontsize',7.5); ax.text(x,y,s,**k)
def dim(ax,x0,x1,y,s,c='crimson'):
    ax.annotate('',(x0,y),(x1,y),arrowprops=dict(arrowstyle='<->',color=c,lw=1)); T(ax,(x0+x1)/2,y+3,s,color=c,ha='center')
GREY='#d9d9d9'; ORG='#fce5cd'; RED='#e06666'; GRN='#d9ead3'; BLUE='#cfe2f3'
# ---------- Sheet A1: side section (Y-Z), nozzle tip at Z0 = first layer ----------
fig,ax=plt.subplots(figsize=(11,6.8))
SH=10  # bed moved back 10 mm (tab turned to side/rear)
R(ax,SH,-10.1,354+SH,-0.1,GREY,label='bed plate, moved back 10 mm (Y 10 → 364)')
R(ax,0,-10.1,SH,-0.1,'none','gray',ls=':'); T(ax,-100,-14,'stock bed edge Y 0 →',color='gray')
R(ax,-38,-58,-18,-38,GREY,label='frame'); R(ax,-49,-58,-32,140,'none','#6fa8dc',lw=1.5,ls='--')
T(ax,-52,-30,'door inner\nface Y −32',color='#3d85c6',ha='right')
o=-21.9
R(ax,-36.1,55.4+o,20,101.8+o,ORG,ls='--',label=None); T(ax,25,25,'← front idler (X ends only)',color='#b45f06')
R(ax,-8,61.4+o,370,88+o,'none','gray',ls=':'); T(ax,200,88+o+2,'gantry Y extrusions (X ends, dotted) — top = bar bottom',color='gray',ha='center')
bf=42; R(ax,bf,67.9+o,bf+28,87.9+o,BLUE,label='X beam')
yp=4
ax.plot([yp],[0],'v',color='crimson',ms=9); T(ax,60,-35,'parked nozzle Y +4 (XY-joint stop at +3,\nso no extra forward travel is needed)',color='crimson'); ax.annotate('',(yp,-1),(60,-28),arrowprops=dict(arrowstyle='->',color='crimson'))
R(ax,-46,-5.5,8,105.5,'#f4cccc',ec='crimson',alpha=.55,hatch='//',label=None); T(ax,-120,20,'YUDX dock\n(Dock.step) →',color='crimson')
R(ax,-37,65.6,-17,85.6,'#999999',label='2020\nbar')
R(ax,-37,85.6,0.3,92.4,RED,alpha=.85); T(ax,1,95,'bracket tongue (red)',color='#990000')
ax.plot([8,8],[-30,120],':',color='crimson'); T(ax,10,112,'dock rear Y +8 → bed must start\nbehind Y +9 (dock bottom is 5.5 mm\nbelow the nozzle tip)',color='crimson')
dim(ax,-46,-32,132,'docks ≈14 mm past door → 16–18 mm spacer')
ax.add_patch(Rectangle((8,-0.1),32,4,fc='none',ec='#cc0000',hatch='xx')); T(ax,42,6,'no-print band in front of docks\n(to Y ≈ +37–40, dock X range only)',color='#cc0000')
ax.set_xlim(-130,380); ax.set_ylim(-60,150); ax.set_aspect('equal'); ax.grid(alpha=.25)
ax.set_xlabel('Y (mm) behind the STOCK bed-plate front edge  ← front    rear →'); ax.set_ylabel('Z (mm), 0 = nozzle tip at first layer')
ax.set_title('Option A v1 — side section at the dock row, Voron 2.4 r2 350 CAD + YUDX Dock.step (all inferred, ±2 mm)\nBar lies level with the gantry extrusion tops, held by brackets on the front Z-belt clamps',fontsize=9)
fig.tight_layout(); fig.savefig('optA_v1_side.png',dpi=150); plt.close(fig)
# ---------- Sheet A2: top view (X-Y) ----------
fig,ax=plt.subplots(figsize=(11,6.5))
R(ax,-50,SH,304,354+SH,GREY); T(ax,127,60,'bed 350 × 350 (moved back 10 mm)',ha='center')
R(ax,-128,-38,382,-18,'none','#888',ls=':'); T(ax,450,-28,'front frame extrusion\n(dotted; top and bottom of\nframe only, not at gantry Z)',color='#666',fontsize=6.5)
R(ax,-128,-38,-108,-18,'#999'); R(ax,362,-38,382,-18,'#999')
R(ax,-128,-49,382,-32,'none','#6fa8dc',ls='--'); T(ax,-200,-42,'door Y −49 → −32',color='#3d85c6')
R(ax,-128,-36,-81,20,ORG,ls='--',label='front\nidler'); R(ax,336,-36,382,20,ORG,ls='--',label='front\nidler')
R(ax,-73,-37,327,-17,'#bbbbbb',label=None); T(ax,127,-82,'grey = 2020 dock bar, 400 mm uncut (X −73 → 327)',ha='center',color='#444')
for x0,x1 in ((-128,-41),(295,382)):
    R(ax,x0,-37,x1,20,RED,alpha=.55)
T(ax,-190,5,'left bracket\n(on Z-belt clamp)',color='#990000'); T(ax,390,5,'right bracket\n(mirror)',color='#990000')
for i in range(8):
    x0=127-160+i*40; solid=2<=i<=5
    R(ax,x0+.2,-46,x0+40.2,8,'#f4cccc' if solid else 'none',ec='crimson',ls='-' if solid else '--',alpha=.8 if solid else 1,label=f'T{i-2}' if solid else None)
dim(ax,-41,295,-70,'336 mm free between brackets (8 docks need 320)')
dim(ax,47,207,-58,'4 docks = 160 mm, centred')
ax.set_xlim(-260,560); ax.set_ylim(-95,110); ax.set_aspect('equal'); ax.grid(alpha=.25)
ax.set_xlabel('X (mm, Voron CAD)'); ax.set_ylabel('Y (mm) behind stock bed edge')
ax.set_title('Option A v1 — top view of the front, 350 CAD. Solid docks = 4 tools now; dashed = room for 8 later (out of scope)',fontsize=9)
fig.tight_layout(); fig.savefig('optA_v1_top.png',dpi=150); plt.close(fig)
# ---------- usable Y comparison ----------
rows=[("Bed (350)",0,354,'#d9d9d9',"bed Y 0–354 (stock position)"),
 ("A v1: front docks, bed back 10 mm\n— outside the dock X range",10,348,'#cfe2f3',"≈ Y 10–348 (≈338 mm)"),
 ("A v1 — inside the dock X range",40,348,'#cfe2f3',"≈ Y 40–348 (≈310 mm)"),
 ("B: wmac001 reversed toolhead",75,354,'#f4cccc',"≈ Y 75–354 (≈280 mm)"),
 ("D: hartk1213 INDX gantry + YUDX",86,354,'#fce5cd',"≈ Y 86–354 (≈268 mm)")]
fig,ax=plt.subplots(figsize=(11,4.6))
for i,(lab,a,b,c,t) in enumerate(rows):
    y=len(rows)-1-i; R(ax,a,y-.35,b,y+.35,c); T(ax,a+4,y,t,va='center',fontsize=8)
    if i>0 and a>0: R(ax,0,y-.35,a,y+.35,'none','crimson',hatch='//')
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1],fontsize=8)
ax.set_xlim(-10,440); ax.set_ylim(-.6,len(rows)-.4); ax.set_xlabel('Y (mm), 0 = stock bed-plate front edge'); ax.grid(axis='x',alpha=.3)
ax.set_title('Usable Y print length by dock option (350 CAD, inferred ±5 mm). Hatched = bed the nozzle cannot reach',fontsize=9)
fig.tight_layout(); fig.savefig('y_reach_v1.png',dpi=150)
