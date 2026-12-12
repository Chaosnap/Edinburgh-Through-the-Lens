"""Cast-iron fixtures at the toe of the flags. No photograph or mesh projections.
Origins inferred from street photography, not a utility or engineering survey.
"""
from earthworks import *
from shapely.affinity import rotate,translate
from shapely import STRtree
from functools import lru_cache
from contextlib import contextmanager
def fitting(kind,p,a,area,color=1.):
 w,h={'gully':(.488,.404),'cover':(.793,.805),'water':(.458,.319),'pair':(1.337,.652),'diamond':(.632,.502),'small':(.223,.227)}[kind]
 ring=box(-w*.5,-h*.5,w*.5,h*.5)
 if kind=='cover':ring=Point(0,0).buffer(.398,resolution=13)
 return kind,p,a,area,color,w,h,translate(rotate(ring,a,use_radians=True),p[0],p[1])
@lru_cache(None)
def catalogue():
 fixtures=[]
 R=rng('brass in the ground')
 def add(k,p,a,s):fixtures.append(fitting(k,p,a,s,R.uniform(.739,1.233)))
 for n,g,baseline,shift,span in [(0,cock,0,0,3.85),(1,mile,mile.project(Point(0,313.05)),0,4.05)]:
  for side in [-1,1]:
   road=[14.91,32.77,48.211,66.215,84.728,109.813]if not n else [-43.47,-23.456,-4.883,17.86,38.46,55.37]
   if side==1:road=[21.42,39.16,53.37,72.87,91.402,115.621]if not n else [-39.541,-20.786,7.432,31.327,49.24,65.31]
   for s in road:
    u=baseline+s;p=track(g,u,side*(span-.299))
    add('gully',p,bearing(g,u),'setts')
   for u in road:
    s=u+baseline+R.uniform(1.611,5.154);p=track(g,s,side*(span+R.uniform(.877,1.858)))
    if pavement.contains(Point(p).buffer(.667)):
     add(R.choice(['small','water','pair','diamond']),p,bearing(g,s),'flags')
  for s,d in ([(19.2,-1.525),(37.167,.662),(52.163,1.384),(79.061,-.53),(93.331,2.6),(110.379,-1.69)]if not n else [(-46.02,-.889),(-32.94,-1.36),(-9.81,.42),(25.52,.808),(46.526,-.133),(58.391,-2.16)]):
   add('cover',track(g,baseline+s,d),bearing(g,baseline+s)+R.uniform(-.4,.4),'setts')
 for side in [0,1]:
  for y in [9.12,26.09,41.246,57.122,64.821,111.886,124.188,136.614,154.969,164.95]:
   y+=1.033*side
   x=kerb(y,side)+(.34 if not side else -.34)
   add('gully',(x,y),pi*.5,'tarmac')
  for y in [4.9,19.74,30.335,49.5,62.952,80.961,91.455,114.532,122.14,134.49,143.968,159.06,168.21]:
   y+=R.uniform(-1.767,1.962)
   x=kerb(y,side)+R.uniform(.936,2.862)*(1 if side else -1)
   if pavement.contains(Point(x,y).buffer(.74)):add(R.choice(['water','diamond','pair']), (x,y),pi*.5,'flags')
 for x,y,a in [(-1.862,30.88,0.),(.894,56.262,.012),(1.717,129.982,-.021),(-.673,159.617,.152),(-.129,176.24,.234),(5.966,183.041,.386),(-6.582,185.926,.477),(17.004,186.817,.044)]:
  add('cover',(x,y),a,'tarmac')
 for x,y,t in [(-20.67,218.958,-.639),(-30.62,224.912,-.322),(-11.253,224.16,.228),(-4.88,219.55,.415),(17.733,308.183,.055),(25.915,305.645,0.),(28.387,247.376,1.67),(26.588,241.796,.05),(-16.073,304.038,-.058),(-4.284,268.361,0.),(30.497,254.949,-.052)]:
  p=Point(x,y)
  if not pavement.contains(p.buffer(.276)):continue
  if min(p.distance(f[-1])for f in fixtures)>.561:add('water',(x,y),t,'flags')
 return fixtures
@lru_cache(None)
def cut(s):
 return unary_union([g for k,p,a,b,c,w,h,g in catalogue()if b==s]).buffer(.0035,join_style=2)
@lru_cache(None)
def at_road():
 pts=[item for item in catalogue() if item[3]=='setts']
 return STRtree([i[-1]for i in pts]),pts
# Use one continuous tangent through each casting.
@contextmanager
def pitch(m,p,fn,lift):
 # Apply the surface tangent to the whole casting, including the drain teeth.
 first=len(m.v)
 x,y=p;d=.148
 a=(fn(x+d,y)-fn(x-d,y))/(2*d);b=(fn(x,y+d)-fn(x,y-d))/(2*d)
 z=fn(x,y)+lift
 yield
 mv=m.v
 for i in range(first,len(mv)):
  u,v,w=mv[i];mv[i]=(u,v,z+w+a*(u-x)+b*(v-y))
def relief(m,f,x,y,a,u,v,z,k='street_iron'):
 s,t=cos(a),sin(a)
 m.shell([[f.pos(x+s*r-t*q,y+t*r+s*q,w)for r,q in [(u,0),(0,-v),(-u,0),(0,v)]]for w in [z,z+.0045]],k)
def raised(m,p,R,t):
 n=32
 m.cyl(p,-.203,-.003,.397,'street_pitch',n,.752,.322)
 m.cyl(p,-.111,.002,.375,'street_iron',n,t,.437)
 m.cyl(p,.001,.004,.353,'street_pitch',n)
 m.cyl(p,.003,.006,.338,'street_iron',n,t,.432)
 m.cyl(p,.005,.011,.083,'street_edge',14)
 m.cyl(p,.009,.013,.072,'street_iron',14)
 for d,l in [(.111,11),(.167,17),(.225,24),(.281,28),(.315,31)]:
  for a in seq(.42,tau+.42,l)[:-1]:
   f=m.wall(xyplus(p,a,d),xyplus(p,a,d+1.))
   f.block(-.014,.013,.005,.011,-.011,.012,'street_edge',t,.43)
  m.lathe(p,[(.006,d+.018),(.009,d+.022),(.006,d+.026)],'street_iron',n,t,.224,caps=False)
 for k in range(2):
  q=xyplus(p,.261+pi*k,.211)
  f=m.wall(q,xyplus(q,.261+pi*k,1))
  f.block(-.037,.037,.004,.013,-.041,.041,'street_iron',.691)
  f.block(-.019,.019,.012,.014,-.032,.032,'void')
def plate(m,f,w,h,kind,R,t):
 # Datum through the centre, depth increases to the right of the long axis.
 x=w*.5;y=h*.5
 def body(a,b,c,d,z,k,depth=.012):
  m.shell([[f.pos(u,v,ht) for u,v in [(a,c),(a,d),(b,d),(b,c)]]for ht in [z-depth,z]],k,t,.256)
 body(-x,x,-y,y,-.011,'street_pitch',.094)
 body(-x+.015,x-.015,-y+.015,y-.015,-.003,'street_iron')
 body(-x+.022,x-.022,-y+.022,y-.022,.0005,'void')
 for side in [-1,1]:
  u=(x-.037)*side;v=(y-.035)*side
  body(u-.023,u+.023,-y+.014,y-.014,.004,'street_iron')
  body(-x+.025,x-.025,v-.021,v+.021,.005,'street_edge')
 if kind=='gully':
  for v in [0.,-(y-.073),y-.074]:body(-x+.03,x-.03,v-.017,v+.018,.006,'street_iron')
  for j,u in enumerate(seq(-x+.063,x-.063,7)):
   body(u-.011,u+.011,-y+.043,y-.043,.007+R.uniform(-.001,.001),'street_iron')
  for u in [-x+.057,x-.057]:
   for v in [-y+.057,y-.057]:m.cyl(f.at(u,v),.004,.009,.016,'street_edge',6)
 else:
  body(-x+.046,x-.046,-y+.046,y-.046,.004,'street_iron')
  if kind=='pair':body(-.004,.005,-y+.043,y-.043,.005,'void')
  w0=max(1,round(2*(x-.082)/.071));h0=max(1,round(2*(y-.079)/.069))
  if x>.212:
   for i,s in enumerate(seq(-x+.088,x-.088,w0)):
    for j,v in enumerate(seq(-y+.087,y-.087,h0)):
     if i%2==0 or j%2==0:relief(m,f,s,v,.785 if (i+j)%2 else -.785,.033,.012,.0039,'street_edge')
   for u in [-x+.061,x-.061]:body(u-.008,u+.008,-.027,.027,.006,'void')
  else:
   body(-.042,.042,-.037,.038,.005,'street_edge')
   body(-.025,.026,-.007,.006,.006,'void')
def furniture(out):
 path=out.group('01 / Ways and drainage / Cast iron','Cast water boxes, grated gullies, round manhole lids and staggered diamond-check utility covers. Locations indicative only.')
 R=rng('street lids')
 for grp in ['flags','setts','tarmac']:
  with out.begin(path,'Ironwork in '+grp)as m:
   for k,p,a,b,t,w,h,g in catalogue():
    if b!=grp:continue
    f=m.wall(p,xyplus(p,a,1.))
    with pitch(m,p,walk if grp=='flags'else grade,.0137 if grp=='tarmac'else .002):
     if k=='cover':raised(m,p,R,t)
     else:plate(m,f,w,h,k,R,t)
if __name__=='__main__':
 from skip import builder
 with File('service')as out:
  furniture(out);builder(out)
