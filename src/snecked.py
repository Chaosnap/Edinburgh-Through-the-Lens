"""Victorian dressed snecks for the paired hotels. Narrow flush pointing,
short header courses made good under windows and slightly bowed curved stones."""
from stone import *
def wall(f,z0,z1,holes,variant='west',base=61.21,sills=(),pipes=(),intensity=1.,skin=None,front=0,spacing=1.,tone=1.,detail=True):
 R=rng('snecks and pinnings',f.a,f.b,z0,variant)
 if skin is None:skin=box(0,z0,f.L,z1)
 openings=[p if hasattr(p,'bounds')else Polygon(p)for p in holes]
 if openings:skin=skin.difference(unary_union(openings))
 if skin.is_empty:return
 radius=getattr(f,'r',None)
 depth=.011 if radius is None else .017
 f.poly(skin,front-.417,front-depth,'set_lime',.917 if variant=='west' else .814,.114,reveal='set_edge')
 bank=getattr(f.m.out,'exposure',None)
 uv=bank.add(skin.bounds,[v.bounds for v in openings],sills,pipes,base,stable('sneck',f.a,z0),intensity)if bank else None
 prepare(skin)
 left,bot,right,top=skin.bounds
 Z=bot;prev_splits=[];row=0
 # Each deep course can accommodate a short pair. Through joints avoided.
 while Z<top-.022:
  h=R.choices([.178,.208,.225,.247,.283,.308,.362,.405],[4,12,14,21,21,15,9,4])[0]*spacing
  for z in sills:
   if Z+.126<z<Z+h+.126:h=z-Z;break
  if Z+h>top-.135:h=top-Z
  row+=1
  x=left
  splits=[]
  while x<right-.024:
   lo=.291 if x==left else .361
   hi=.989 if h>.24 else .778
   if radius:lo=.217;hi=min(hi,.39*sqrt(radius))
   a=x+R.uniform(lo,hi)
   if right-a<.224:a=right
   if a<right:
    for xx in prev_splits:
     if abs(xx-a)<.112:a=min(right,xx+.127)
    if right-a<.167:a=right
   portions=[]
   if h>.267 and R.random()<.349:
    zz=Z+R.uniform(.381,.631)*h
    portions=[(x,a,Z,zz),(x,a,zz,Z+h)]
    if a>x+.581 and R.random()<.636:
     u,v,lo1,hi1=portions.pop(R.randrange(2))
     d=u+(v-u)*R.uniform(.39,.615)
     portions.extend([(u,d,lo1,hi1),(d,v,lo1,hi1)])
   else:portions=[(x,a,Z,Z+h)]
   for u,v,y0,y1 in portions:
    dx=R.uniform(.0043,.01);dy=R.uniform(.004,.0086)
    bulk=box(u+dx,y0+dy,v-dx,y1-dy)
    if not skin.intersects(bulk):continue
    if not skin.contains(bulk):bulk=skin.intersection(bulk)
    if bulk.is_empty:continue
    xx=(u+v)*.5;zz=(y0+y1)*.5
    k=R.random()
    selected=variant
    t=max(.662,min(1.417,R.gauss(1,.126)))
    # A few replacement stones and much darker old courses under ledges.
    if k<.023:
     selected=R.choice(['pale','ochre'])
     t*=1.024
    elif k<.09:
     selected=R.choice(['smoke','dun','dun'])
    elif k<.194:t*=R.uniform(.723,.912)
    elif k>.955:t*=R.uniform(1.14,1.33)
    shadows=.082*sin(1.726*xx+.574*zz)+.038*cos(1.085*xx-1.62*zz)
    low=max(.0,min(1.,base+1.285-zz))
    sheltered=max([0.]+[.137*max(0,1-abs(y-zz-.244)/.381) for y in sills])
    age=max(0,R.uniform(.006,.169)+shadows+low*.228+sheltered)
    if R.random()<.046:age+=R.uniform(.109,.211)
    # Arc chords lie just outside the continuous mortar cylinder.
    push=.003 if not radius else (v-u)**2/(10*radius)-.002
    if detail and R.random()<.016 and bulk.area>.084:
     miss=Point(R.choice([u,v]),R.choice([y0,y1])).buffer(R.uniform(.027,.068),quad_segs=2)
     bulk=bulk.difference(miss)
    full=detail and (zz>base-.64 or R.random()<.41)
    stoneface(f,bulk,'set_'+selected,R,t*tone,age,uv,full,front+push+R.uniform(-.004,.007),False)
   x=a;splits.append(a)
  Z+=h
  prev_splits=splits
def surround(t,v,slope=False,band=True):
 x=v.x;z=v.z;w=v.w;h=v.h
 R=rng('scotia',x,z,w)
 ma='set_edge'
 for side in [-1,1]:
  a=x+side*w*.5
  n=max(3,round(h/.381))
  for j in range(n):
   p=a+(R.uniform(.18,.296)if j%2 else R.uniform(.143,.187))*side
   t.block(min(a,p),max(a,p),z+h*j/n+.005,z+h*(j+1)/n-.004,-.091,.028,ma,R.uniform(.831,1.161),R.uniform(.06,.283))
  # Frame a small roll and run it into a plain stop, on both reveals.
  t.rod((a+side*.049,.014,z+.087),(a+side*.049,.014,z+h-.044),.034,ma,8,.87)
  t.block(a-.021,a+.021,z,z+h,-.191,-.072,'whitewood',.931)
  if v.group>1:
   u=x+side*.088
   t.rod((u,.039,z+.047),(u,.039,z+h-.008),.027,'set_edge',9,.946)
 t.block(x-w*.5-.177,x+w*.5+.179,z+h,z+h+.241,-.171,.042,ma,.947,.169)
 t.block(x-w*.5-.118,x+w*.5+.118,z-.126,z+.009,-.189,.073,ma,.829,.224)
 t.block(x-w*.5-.044,x+w*.5+.042,z-.008,z+.044,-.166,.018,'whiting',1.064,.121)
 if band:
  t.block(x-w*.5-.198,x+w*.5+.195,z-.163,z-.104,-.084,.074,'set_skew',.834,.268)
def profile(t,u,z,w=1.05,h=.821,ma='set_dark'):
 for k in range(3):
  g=.048*k
  t.windowframe(u,z+g,w-g*2,h-g*2,.053 if k<2 else .034,-.043,.083+.017*k,ma,.971-.101*k,.183)
 t.block(u-w*.5+.122,u+w*.5-.122,z+.14,z+h-.139,-.027,.071,'set_edge',.913,.206)
