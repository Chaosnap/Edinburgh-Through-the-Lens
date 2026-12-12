"""Nos 5–21 on the outside of the lower bend. Mostly Peddie & Kinnear, 1859-61."""
from beans import *
from roofscape import *
from orders import *
from rowplans import *
from shapely.ops import unary_union
from streets import grade
def cable(f,z,h0=None,d=.189,pairs=3):
 L=f.L;h0=h0 or z
 R=rng('clip',f.a,z)
 for i in range(pairs):
  sag=R.uniform(.021,.093);x0=R.uniform(.011,.056)
  pts=[f.pos(u*L,d+.012*cos(13*u+i),z+(h0-z)*u-sin(u*pi)*sag+(.011*i*cos(9*u)+.021*i)) for u in seq(0,1,31)]
  f.m.pipe(pts,.0081+.002*i,'iron' if i else 'pub_coal',6)
 for u in seq(.043,L-.085,max(1,round(L/1.309))):
  y=z+(h0-z)*u/L
  f.block(u-.013,u+.012,y-.117,y+.11,.005,d+.032,'rail',.852)
def dress_bay(q,x,z,r=.149,h=2.44,ma='pale'):
 for side in [-1,1]:
  for i in range(5):
   y=z+i*h/5
   a=.528;b=a+r*(1.35 if i in [0,2,4]else .901)
   q.block(min(x+a*side,x+b*side),max(x+a*side,x+b*side),y,y+h/5-.011,-.233,.053,ma,.937-.123*cos(y*6.1),.146)
def servants(m,j,r,pts,floors,top,mode='ashlar',pipes=True):
 for k,(a,b) in enumerate(zip(pts,pts[1:])):
  f=m.wall(a,b);L=f.L;g=f.swap(j)
  xs=seq(1.189,L-1.256,round((L-2.39)/2.287)) if L>3.65 else [L*.5]
  wins=[]
  if L>1.71:
   for z in floors:
    for n,x in enumerate(xs):
     if z+1.943>top:continue
     v=Light(x,z,1.033,1.79,2,1,'sash','slim',trim='dressdark',lit=.067)
     wins.append(v.poly());sash(g,v,0)
  coursing(f,55.73,top,wins,mode,tone=.849,rich=-1)
  mould(g,-.05,L+.044,top-.261,.656,'dressdark',.022)
  gutter(f.swap(r),top+.024,-.023,L+.036,.162)
  if pipes and L>3:castpipe(g,L-.376,57.812,top+.056,.131,.049,'rail')
def perre(f,t,inside):
 L=f.L
 opt=Store('PERRE','pub_smoke','gifts','5','roman','pub_ticket',.266,2,1,False,.467,2,.086,'',.697,.238)
 tenancy(t,.108,L-.066,63.789,67.801,opt,inside,1)
 # Small brass lamps, shallow awning returns and a signboard tight to the glass.
 for a in [1.919,2.884,3.624]:
  z=63.793
  g=f.swap(inside)
  g.rod((a,-.439,66.838),(a,-.439,67.322),.004,'brass',6)
  g.m.ball(g.pos(a,-.439,66.81),.048,'amber',8,4)
 for p in [L-.347,1.932]:
  z=grade(*f.at(p,.32))+.138
  floral(t.m,f.at(p,.318),z+.291,.245,'pub_holly','pub_dove',9)
 return [box(.139,63.331,L-.082,67.669)]
def confection(out):
 path=out.group('04 / Cockburn Street / 5–7 · The Milkman','Continuous convex four-bay frontage with a single eaves course and the ghost of a former confectioner.',HES='LB28570',OSM='288924186')
 with out.begin(path,'Snecked sandstone  ·  two plots over the bend')as m,out.begin(path,'West windows  ·  storm door and folding chairs',.0034)as j,out.begin(path,'Cupboards behind the glass')as inside,out.begin(path,'Four dormers and slate ridges')as r,out.begin(path,'Exposed wiring and sash boxes') as b:
  cuts=[]
  for k,(p,q) in enumerate([(A,B),(B,C)]):
   f=m.wall(p,q);L=f.L;s=f.swap(j);g=f.swap(b);t=f.swap(r)
   if k:holes=milk(s,inside,64.312)
   else:holes=perre(f,s,inside)
   xs=[1.218,L-1.055] if not k else [L*.245,L*.751]
   for i,x in enumerate(xs):
    for z,h in [(68.482,2.163),(72.241,1.984)]:
     w=1.204 if not k else 1.285
     v=Light(x,z,w,h,2,1,'sash','tab',trim='dress',lit=.043)
     holes.append(v.poly());sash(s,v,1)
    u=t.sub(0,L,.069)
    dormer(u,x,74.988,1.786,2.853,'stone','dormer',1,3.971,1,'whitewood')
    cuts.append(recess(t,x,1.599,.927))
    holes.append(box(x-.639,75.123,x+.637,76.821))
    r.rod(u.pos(x,-.085,77.979),u.pos(x,-.084,78.632),.021,'lead',8)
    for side in [-1,1]:
     u.block(x+side*.859-.144,x+side*.859+.138,76.615,76.822,-.387,.122,'dressdark')
   pipes=[.194]if not k else [L-.138]
   coursing(f,60.697,75.581,holes,'stug','sneck',1.157,baseZ=63.669,sills=[67.781,68.261,72.127,75.255],pipes=pipes,exposure=1.262,rich=2)
   for v in pipes:castpipe(g,v,grade(*g.at(v,.401))+.111,75.74,.126,.049,'rail',0,2)
   mould(s,-.049,L+.057,67.795,.813,'dressdark',.067)
   mould(s,-.012,L+.033,71.839,.808,'dress',.028)
   cable(g,67.894,d=.242)
   for l,h in [(0,xs[0]-.848),(xs[0]+.871,xs[1]-.873),(xs[1]+.84,L)]:
    if h>l+.029:
     mould(g,l-.01,h+.009,75.259,.599,'dressdark',.014)
     gutter(g,75.607,l,h,.219)
   if k:
    for y in [64.839,67.122,67.62]:
     g.block(L-.201,L-.152,y,y+.134,-.023,.118,'lead')
    g.block(L-.066,L+.012,66.53,67.417,-.026,.043,'iron')
  servants(m,b,r,[R2,R1,R0],[60.627,64.346,68.284,72.065],75.536,'rubble')
  for a,e in [(C,R2),(R0,A)]:m.wall(a,e).block(0,dist(a,e),57.228,75.517,-.156,-.003,'ashlar')
  for z in [67.968,71.763,74.713]:m.solid(M1.buffer(-.38,join_style=2),z-.121,z,'room')
  f=r.wall(A,C)
  pitched(r,M1,75.529,4.401,A,C,.177,'tiles','ashlar',.864,1,.068,notches=unary_union(cuts))
  for x,z in [(.466,81.041),(4.836,81.714),(9.928,81.581)]:
   stack(f,x,-5.061,78.332,z,1.378,.738,4,'smoke',1)
   f.block(x-.697,x+.713,z-.873,z-.781,-5.461,-4.612,'coping')
