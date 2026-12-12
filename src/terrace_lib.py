"""Stone, paving, steps and repeated castings used in the market."""
from terrace_plan import *
from station_lib import tablet,coachbolt,ornament,sweep,fillet
from shapely import prepared
from shapely.affinity import translate
from math import atan,tan
D='terrace_dark'; G='terrace_granite'; M='terrace_marble'; T='terrace_tile'
C='terrace_cap'; S='terrace_sand'; I='terrace_cast'; GR='terrace_grey'
Z='station_zinc'; AL='station_stainless'; H='station_ivory'; K='station_black'
A='terrace_clear'; LAWNMA='terrace_turf'
SL='station_coolmetal'; BR='station_copper'; CHAR='station_graphite'
HI='station_white'; LIGHT='station_fluor'; WARM='station_signlit'; Y='station_hazard'
def instance(out,path,key,name,location,theta=0,scale=(1,1,1),bevel=.0):
 if not hasattr(out,'casting'):out.casting={}
 if key in out.casting:
  old=out.casting[key]
  out.repeat(path,name,'market / '+key,location,theta-old[0],tuple(x/y for x,y in zip(scale,old[1])))
  return None
 out.casting[key]=(theta,scale)
 return out.begin(path,name,bevel,origin=location,prototype='market / '+key)
def always(v):return v if callable(v)else lambda x,y:v
def liftz(v,w):return (lambda x,y:v(x,y)+w)if callable(v)else v+w
def zo(v,p):return (*p,(v(*p)if callable(v)else v))
def zpoint(p,v):return (*p,v)
def chain(pts):return zip(pts,pts[1:])
def polyshape(m,g,z,h,ma,t=1.,w=.0,down=True):
 # Economical shape for a single convex stone. Solid geometry and an actual
 # narrow pointing joint give a specular rim on grazing angles.
 for p in polylist(g):
  if p.area<.00036:continue
  if len(p.interiors)or not p.equals(p.convex_hull):
   m.solid(p,z,h,ma,t,w,bottom=None if down else False);continue
  ring=list(p.exterior.coords[:-1])
  if down:m.shell([[zo(v,q)for q in ring]for v in (z,h)],ma,t,w)
  else:
   a=[zo(z,q)for q in ring];b=[zo(h,q)for q in ring]
   i=len(m.v);m.v.extend(a+b);n=len(a)
   for j in range(n):
    k=(j+1)%n;m.indices((i+j,i+k,i+n+k,i+n+j),ma,t,w)
   m.indices(tuple(range(i+n,i+n*2)),ma,t,w)
def flag(m,g,top,axis,phase=0,width=.72,height=.84,ma=T,offset=.5,col=None,
         tint=1.,rain=.12,joint=.008,ashift=0.,down=False):
 """Cropped stonework, aligned to the real joint across the full landing."""
 if g.is_empty:return
 ps=[axis.local(q)for q in g.envelope.exterior.coords]
 x,y=np.asarray(ps).T;u0=floor(x.min()/width)-1;v0=floor(y.min()/height)-1
 u1=ceil(x.max()/width)+1;v1=ceil(y.max()/height)+1
 f=axis.swap(m);d=joint*.5;R=rng('terrace flags',phase)
 chk=prepared.prep(g)
 for j in range(v0,v1):
  a=(j%2)*offset;b=height*j+d;c=b+height-2*d
  for i in range(u0,u1):
   l=(i+a)*width+d;r=l+width-2*d
   p=outline(f,l,r,b,c)
   if not chk.intersects(p):continue
   if not chk.contains(p):
    p=g.intersection(p)
    if p.area<.001:continue
   t=R.triangular(.77,1.149,.987)*tint
   w=rain+R.uniform(-.06,.085)
   material=ma if col is None else col(i,j)
   if R.random()<.019:t*=R.uniform(.66,1.17);w+=.157
   h=R.uniform(-.0023,.0023)+ashift
   polyshape(m,p,liftz(top,h-.043),liftz(top,h),material,t,w,down)
def parapet(m,line,z,h,ma=G,caps=C,th=.28,step=1.428,lip=.031,fat=.095):
 pts=list(line.coords)if isinstance(line,LineString)else list(line)
 R=rng('market parapet',pts[0])
 for a,b in chain(pts):
  f=m.wall(a,b);n=max(1,round(f.L/step))
  for x,y in chain(seq(0.,f.L,n)):
   u=f.at(x);v=f.at(y);w=always(z);top=always(h)
   h0=top(*u);h1=top(*v)
   if w(*u)<h0 or w(*v)<h1:
    f.extrusion([(x-.006,w(*u)),(y+.006,w(*v)),(y+.006,h1-fat),(x-.006,h0-fat)],-th*.5,th*.5,ma,R.uniform(.85,1.064),.182)
   if caps:
    f.extrusion([(x+.003,h0-fat-.011),(y-.003,h1-fat-.011),(y-.003,h1),(x+.003,h0)],-th*.5-lip,th*.5+lip,caps,R.uniform(.847,1.122),.092)
def banked(m,p,q,z,h,ma=T,t=1.,w=.061):
 # Four-sided section clipped to sloping sides of one flight.
 m.shell([[zpoint(a,k)for a,k in zip([p[0],p[1],q[1],q[0]],[low[0],low[1],low[3],low[2]])]for low in [z,h]],ma,t,w)
def handrail(m,points,height=.91,ma=AL,mid=True,foot=.063):
 """Unbroken sloping rail with level nosings and return hooks."""
 pts=points
 m.pipe([(x,y,z+height)for x,y,z in pts],.032,ma,9)
 if mid:m.pipe([(x,y,z+height*.662)for x,y,z in pts],.020,ma,7)
 for a,b in chain(pts):
  n=max(1,ceil(dist(a,b)/1.46))
  for i in range(n):
   p=lerp(a,b,i/n);z=p[2]
   m.cyl(p[:2],z-.19,z+height,.024,ma,8)
   m.cyl(p[:2],z+foot-.039,z+foot,.057,ma,8)
 p=pts[-1];z=p[2]
 m.cyl(p[:2],z-.19,z+height,.024,ma,8)
 m.cyl(p[:2],z+foot-.039,z+foot,.057,ma,8)
 for a,b in [(pts[0],pts[1]),(pts[-1],pts[-2])]:
  v=norm(vec(b,a)[:2])
  x,y=a[:2];z=a[2]+height
  m.pipe([(x+.112*v[0]*sin(u),y+.112*v[1]*sin(u),z-.112*(1.-cos(u)))for u in seq(0,pi,8)],.032,ma,8)
def step(m,pts,nt,z,h,walls=True,rails=(.084,.916),wear=.151,ma=T,centre=(),dots=False,lip=.037):
 """Descending stairs from z to h. Unequal side lengths follow the plan."""
 a,b,c,d=pts;R=rng('market stair',a,b)
 z0=always(z);z1=always(h)
 f=lambda t,s:lerp(lerp(a,c,t),lerp(b,d,t),s)
 u,w=z0(*a),z0(*b);v,y=z1(*c),z1(*d)
 stride=(dist(a,c)+dist(b,d))*.5/nt
 level=lambda t,s:((u+(w-u)*s)*(1-t)+(v+(y-v)*s)*t)
 bottom=min(v,y)-.44
 for k in range(nt):
  l=k/nt;r=(k+1)/nt
  p=f(l,0);q=f(l,1);x=f(r,1);j=f(r,0)
  g=orient(Polygon([p,q,x,j]),1)
  t=R.uniform(.819,1.095)
  h0=level(r,.0);h1=level(r,1.)
  axis=Wall(None,p,q)
  def top(x,y):return h0+(h1-h0)*axis.local((x,y))[0]/axis.L
  m.solid(g,bottom,liftz(top,-.036),ma,t*.893,wear+.12)
  n=ceil(max(dist(p,q),dist(x,j))/1.961)
  for i in range(n):
   s0=i/n+.0007;s1=(i+1)/n-.0007
   stone=patch(f(l,s0),f(l,s1),f(r,s0),f(r,s1))
   polyshape(m,stone,liftz(top,-.051),top,ma,t*R.uniform(.89,1.101),wear)
   if lip>0:
    shade=patch(f(r-.068/nt,s0),f(r-.068/nt,s1),f(r-.014/nt,s0),f(r-.014/nt,s1))
    polyshape(m,shade,liftz(top,-.01),liftz(top,.0017),GR,t*.83,wear)
    stone=patch(f(r-.012/nt,s0),f(r-.012/nt,s1),f(r+lip/max(.12,stride)/nt,s0),f(r+lip/max(.12,stride)/nt,s1))
    polyshape(m,stone,liftz(top,-.037),top,C,t,wear)
 for s in [*rails,*centre]:
  handrail(m,[zo(z0,f(0.,s)),zo(z1,f(1.,s))],.937,AL,s in rails,.029)
 if walls:
  for s in [.0,1.]:
   p=f(.0,s);q=f(1.,s);u=z0(*p);v=z1(*q)
   l=m.wall(p,q)
   l.extrusion([(-.022,bottom), (l.L+.023,bottom), (l.L+.023,v+.092),(-.022,u+.092)],-.117,.123,GR,1,.178)
   parapet(m,[p,q],lambda x,y:u+(v-u)*l.local((x,y))[0]/l.L+.07,lambda x,y:u+(v-u)*l.local((x,y))[0]/l.L+.157,C,th=.25,fat=.076)
 if dots:
  # Narrow stone ribs on the upper tactile strip, a short distance back from the drop.
  f=m.wall(a,b)
  for d in [.115,.191,.267,.343,.419,.495]:
   f.extrusion([(.153,z0(*f.at(.153,d))-.023),(f.L-.153,z0(*f.at(f.L-.153,d))-.023),
                (f.L-.153,z0(*f.at(f.L-.153,d))+.007),(.153,z0(*f.at(.153,d))+.007)],d-.019,d+.019,C,.837)
def rampstrip(m,pts,z,h,ma=G):
 a,b,c,d=pts;n=5
 m.shell([[zo(65.024,q)for q in [a,b,d,c]],[zo(z,a),zo(z,b),zo(h,d),zo(h,c)]],ma,.93,.15,
         reverse=not Polygon([a,b,d,c]).exterior.is_ccw)
 for s in [.095,.905]:
  p=lerp(a,b,s);q=lerp(c,d,s)
  handrail(m,[zo(z,p),zo(h,q)],.947,AL,True,.043)
def battens(f,a,b,z,h,d=.007,ma=Z,width=.069,space=.162,proj=.014):
 pts=seq(a+space*.4,b-space*.4,max(1,round((b-a)/space)-1))
 for u in pts:f.block(u-width*.5,u+width*.5,z,h,d-proj,d+proj,ma)
