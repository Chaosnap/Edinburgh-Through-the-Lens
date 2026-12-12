"""Coursed ashlar and snecked masonry, shaped voussoirs, battered block corners."""
from craft import *
from shapely.ops import unary_union
from shapely import prepare,contains_xy
from shapely.affinity import translate
from weather import Exposure
def battered(f,loop,ma,rand,bevel,tone,age,uv,thick=.044,full=True,depth=0):
 # Closed individual stones with irregular dressed edges and a slightly tilted front.
 m=f.m;k=len(m.v);n=len(loop)
 x,z=centroid(loop)
 a=rand.uniform(-.007,.007);b=rand.uniform(-.012,.012)
 front=depth+rand.uniform(-.006,.006)
 verts=m.v;inner=[];outer=[];back=[]
 for u,h in loop:
  dx=u-x;dy=h-z
  r=bevel*rand.uniform(.52,1.54)
  i=min(.30,r/max(abs(dx),.025));j=min(.30,r/max(abs(dy),.025))
  v=front+a*dx+b*dy
  if full:back.append(f.pos(u,h*0+depth-thick,h))
  outer.append(f.pos(u,v-r,h));inner.append(f.pos(u-i*dx,v,h-j*dy))
 if full:verts.extend(back)
 verts.extend(outer);verts.extend(inner)
 if full:
  m.indices(tuple(range(k+n-1,k-1,-1)),ma,tone,age)
  for j in range(n):
   l=k+j;r=k+(j+1)%n
   m.indices((l,r,r+n,l+n),ma,tone*.86,age+.055)
  k+=n
 for j in range(n):
  l=k+j;r=k+(j+1)%n
  m.indices((l,r,r+n,l+n),ma,tone*rand.uniform(.89,1.02),age+.035)
 k+=n
 m.indices(tuple(range(k,k+n)),ma,tone,age,[(uv(*q)) for q in loop] if uv is not None else None)
def stoneface(f,g,ma,rand,tone,age,uv,rich,front,ornament):
 for part in polylist(g):
  if part.area<.0008:continue
  pts=list(part.exterior.coords[:-1]);n=len(pts)
  if len(part.interiors) or n>10:
   f.poly(part,front-.055,front,ma,tone,age)
   continue
  if n==4 and rich and rand.random()<.56:
   cs=[]
   for i,p in enumerate(pts):
    if rand.random()>.54:
     r=rand.uniform(.004,.046)
     cs.extend((lerp(p,q,min(.25,r*rand.uniform(.45,1.35)/max(.001,dist(p,q)))) for q in (pts[i-1],pts[(i+1)%n])))
    else:cs.append(p)
   pts=cs
  if not rich:
   # The same physical relief, fewer vertices in the upper courses
   k=len(f.m.v);n=len(pts)
   v=front+rand.uniform(-.006,.006)
   f.m.v.extend(f.pos(u,front-.058,h)for u,h in pts);f.m.v.extend(f.pos(u,v,h)for u,h in pts)
   f.m.indices(tuple(range(k+n-1,k-1,-1)),ma,tone,age)
   for j in range(n):
    l=k+j;r=k+(j+1)%n;f.m.indices((l,r,r+n,l+n),ma,tone*.87,age+.07)
   f.m.indices(tuple(range(k+n,k+2*n)),ma,tone,age,[uv(*q)for q in pts] if uv else None)
   continue
  battered(f,pts,ma,rand,rand.uniform(.004,.016) if not ornament else .006,tone,age,uv,thick=.075,depth=front)
def coursing(f,z0,z1,holes,ma='stone',style='sneck',tone=1,baseZ=None,sills=(),pipes=(),exposure=1,rich=1,front=0,skin=None,bond=.0,dye=None,mortar=None):
 """The substrate is a solid cut through to every light, with a separate lime joint and face course."""
 m=f.m;L=f.L;R=rng('masonry',m.name,f.a,f.b,z0)
 if baseZ is None:baseZ=z0
 if skin is None:skin=box(0,z0,L,z1)
 openings=[p if hasattr(p,'bounds')else Polygon(p) for p in holes]
 if openings:skin=skin.difference(unary_union(openings))
 if skin.is_empty:return
 if ma.startswith('render') or rich<0:
  f.poly(skin,front-.39,front,ma,tone,.07,reveal='dress')
  return
 joint=mortar or ('point' if style!='rustic' else 'darkjoint')
 f.poly(skin,front-.46,front-.021,joint,tone,.04,reveal='dress')
 uv=None
 bank=getattr(m.out,'exposure',None)
 if bank:
  uv=bank.add(skin.bounds,[v.bounds for v in openings],sills,pipes,baseZ,stable('r',m.name,f.a,z0),exposure)
 prepare(skin)
 x0,bot,x1,top=skin.bounds
 z=bot;row=0
 while z<top-.012:
  step=R.choice({'sneck':[.255,.29,.325,.36,.395,.44,.485],'fine':[.34,.358,.36,.361],'ashlar':[.412,.425,.448,.475],'rustic':[.29,.32,.35,.38,.46],'base':[.505,.52,.54],'boss':[.46]}.get(style,[.36]))
  if bond>0:step=bond
  if top-z-step<.18:step=top-z
  x=x0
  # Thin horizontal snecks occasionally interrupt otherwise regular stretcher courses.
  while x<x1-.022:
   length=R.uniform(.43,1.09) if style in ('sneck','rustic') else R.uniform(.675,1.48)
   if style=='boss':length=.51 if x==x0 and row%2 else .974
   if getattr(f,'arc',False):
    length=min(length,R.uniform(.48,1)*sqrt(f.r*.146))
   if x1-x-length<.19:length=x1-x
   length=min(length,x1-x)
   split=style in ('sneck','rustic') and step>.30 and R.random()<(.20 if style=='sneck' else .32)
   pieces=[(x,x+length,z,z+step)]
   if split:
    h=z+step*R.uniform(.34,.63)
    pieces=[(x,x+length,z,h),(x,x+length,h,z+step)]
    if length>.64:
     a,b,c,d=pieces.pop(R.randint(0,1));mid=(a+b)*.5+R.uniform(-.09,.09)
     pieces.extend([(a,mid,c,d),(mid,b,c,d)])
   for a,b,c,d in pieces:
    gap=R.uniform(.002,.0055) if style!='rustic' else R.uniform(.004,.009)
    p=box(a+gap,c+gap,b-gap,d-gap)
    if not skin.intersects(p):continue
    if not skin.contains(p):p=p.intersection(skin).simplify(.001)
    # Quarry variation, replacement blocks, damp dirt line.
    k=R.random();shade=tone*min(1.32,max(.71,R.gauss(1,.097 if style!='ashlar' else .075)))
    am=ma
    if k<.016:shade*=1.16;am='repair'
    elif k<.043:shade*=.752
    elif k<.059:am='ochre'
    age=R.uniform(.0,.09)+.17*min(1,max(0,(baseZ+1.-c)))
    if dye:am,shade,age=dye((a+b)*.5,(c+d)*.5,am,shade,age,R)
    richness=rich==2 or (rich==1 and c<baseZ+6.4)
    if style=='boss':
     stoneface(f,p,'dress',R,shade,age,uv,richness,front+.035,True)
     piece=p.buffer(-.042,join_style=2)
     stoneface(f,piece,'vermiculated',R,shade*.91,age+.09,uv,richness,front+.079,False)
    else:stoneface(f,p,am,R,shade,age,uv,richness,front,False)
   x+=length
  row+=1;z+=step
def mould(f,l,r,z,scale=1,ma='dress',d=0,kind='string',tone=1,age=.12):
 profiles={
 'string':[(-.1,0),(.044,0),(.054,.024),(.052,.049),(.094,.072),(.105,.106),(.15,.119),(.159,.169),(.158,.214),(.038,.254),(-.1,.254)],
 'belt':[(-.08,0),(.057,0),(.062,.048),(.135,.054),(.143,.088),(.144,.154),(.076,.172),(.061,.24),(.058,.39),(.125,.402),(.16,.451),(.18,.455),(.18,.53),(.044,.56),(-.08,.56)],
 'cornice':[(-.09,0),(.046,0),(.058,.034),(.056,.084),(.152,.105),(.179,.146),(.162,.213),(.194,.25),(.324,.314),(.36,.34),(.354,.428),(.392,.447),(.395,.526),(.156,.57),(-.09,.57)],
 'drip':[(-.038,0),(.02,0),(.039,.024),(.067,.032),(.081,.059),(.081,.093),(.011,.116),(-.04,.116)],
 'ledge':[(-.12,-.10),(.12,-.1),(.168,-.138),(.216,-.135),(.226,-.103),(.225,.008),(.166,.037),(-.121,.084)]}
 f.section(l,r,[(d+x*scale,z+y*scale) for x,y in profiles[kind]],ma,tone,age)
def voussoirs(f,path,outer,ma='dress',front=.103,back=-.14,t=1,keystone=.04):
 R=rng(f.a,path[0],'voussoirs');n=len(path)-1
 for j in range(n):
  a=lerp(path[j],path[j+1],.005);b=lerp(path[j],path[j+1],.995)
  c=lerp(outer[j],outer[j+1],.995);d=lerp(outer[j],outer[j+1],.005)
  k=keystone if n%2 and j==n//2 else 0
  f.extrusion([a,d,c,b],back,front+k+R.uniform(-.004,.004),ma,t*R.uniform(.78,1.12),R.uniform(.02,.30))
def tooth(f,l,r,z,n,ma='dress',depth=.21,height=.3,d=.0,style=0):
 step=(r-l)/n
 for i in range(n):
  c=l+(i+.5)*step;w=min(step*(.25 if not style else .32),height*.53)
  if style==0:f.block(c-w,c+w,z,z+height,d-.046,d+depth,ma,.88,.23)
  else:f.section(c-w,c+w,[(d-.065,z),(d+.03,z),(d+.075,z+height*.08),(d+depth*.52,z+height*.41),(d+depth,z+height*.77),(d+depth,z+height),(d-.065,z+height)],ma,.89,.22)
def carved_roundel(f,x,d,z,r,ma='dress',n=9):
 f.rod((x,d-.012,z),(x,d+.018,z),r,ma,20)
 for i in range(n):
  a=i*tau/n
  f.m.ball(f.pos(x+cos(a)*r*.62,d+.023,z+sin(a)*r*.62),r*.246,ma,7,4)
 f.tube(ngon(x,z,r*.92,20),d+.029,r*.105,ma,6,closed=True)
 f.m.ball(f.pos(x,d+.04,z),r*.345,ma,9,6)
def baluster(m,pt,z,h,r,ma='dress',n=10):
 m.lathe(pt,[(z+y*h,r*x)for y,x in [(0,1),(.14,1),(.165,.74),(.24,.7),(.33,.92),(.43,1),(.52,.96),(.65,.68),(.75,.53),(.78,.74),(.83,.78),(.85,.65),(.91,.78),(.93,1.02),(1,1.02)]],ma,n,1,.18)
