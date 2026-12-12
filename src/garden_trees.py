"""Bare deciduous trees. The unit is a woody axis with a continuous taper.
Nested axes pass their distal sap load back to the fork. Separate trunks,
leaders, independently bending sprays and short shoots build the silhouette.
One tree = one editable mesh, including the folded leaves that remain.
"""
from craft import *
from math import exp,asin
from dataclasses import dataclass

@dataclass(frozen=True)
class Habit:
 girth:float     # radius of a 12 m representative individual, above the root flare
 leader:float    # bare stem
 high:float      # finish of the principal axis
 low:float       # height of lowest main terminal
 full:float      # height of highest main terminal
 elbow:float     # displacement of the wood from a smooth curve
 droop:float     # droop on lower branches
 forks:int
 bend:float      # lean
 outer:str
 tone:float
HABITS={
 'lime':    Habit(.216,2.62,7.36,3.89,10.11,.68,.56,15,.54,'bark',.83),
 'beech':   Habit(.224,2.27,7.23,3.74,9.78,.89,.53,14,.64,'smooth',.91),
 'plane':   Habit(.273,3.01,7.07,4.73,9.73,1.17,.34,12,.82,'plane',.97),
 'sycamore':Habit(.273,2.61,6.35,4.85,9.89,1.19,.27,13,.83,'bark',.85),
 'ash':     Habit(.18,3.04,6.46,4.42,9.26,1.03,.30,12,.73,'smooth',.84),
 'birch':   Habit(.147,2.17,7.92,3.29,10.3,.83,1.08,13,.79,'pale',.92),
 'cherry':  Habit(.235,1.98,5.72,4.34,9.02,1.06,.36,11,.99,'cherry',.83),
}
def polar(a,r,z):return (r*cos(a),r*sin(a),z)
def dot(p,q):return p[0]*q[0]+p[1]*q[1]+p[2]*q[2]
UP=(0.,0.,1.)
def vertical(a,e):return polar(a,cos(e),sin(e))
def frame(axis,side=None):
 # Project the previous section's X axis to parallel transport the ribs.
 if side is None or abs(dot(side,axis))>.993:
  side=cross((1.,0.,0.)if abs(axis[2])>.782 else UP,axis)
 u=norm(shift(side,axis,-dot(axis,side)))
 return u,cross(axis,u)
def tangent(pts,i):
 if i==0:return norm(vec(pts[0],pts[1]))
 if i==len(pts)-1:return norm(vec(pts[-2],pts[-1]))
 a=norm(vec(pts[i-1],pts[i]))
 b=norm(vec(pts[i],pts[i+1]))
 return norm(shift(a,b))

class Axis:
 __slots__=['p','level','forks','cost','cut','weight','buds','hue','swollen']
 def __init__(self,level,points,hue,cut=False):
  self.level=level;self.p=points;self.hue=hue;self.cut=cut
  self.forks=[];self.cost=0.;self.weight=[]
  self.buds=False;self.swollen=set()
 def graft(self,i,arm):
  self.forks.append((i,arm));self.swollen.add(i)
  return arm
 def measure(self):
  # Flow to a fork is the sum of the flow along its daughters. A little
  # deadwood thickness remains in older axes and recently pruned snags.
  w=[.0]*len(self.p)
  w[-1]=1. if not self.cut else 2. + 3.*max(0.,2.-self.level)
  for i,a in self.forks:w[i]+=a.measure()
  for i in range(len(w)-2,-1,-1):
   w[i]+=w[i+1]+(.083 if self.level<3 else .027)*dist(self.p[i],self.p[i+1])
  self.cost=w[0]
  self.weight=w
  return self.cost
 def walk(self):
  yield self
  for i,a in self.forks:yield from a.walk()

class Growth:
 def __init__(self,kind,seed,quality,leaves):
  self.kind=kind;self.h=HABITS[kind]
  self.R=R=rng('Garden silviculture',seed,kind)
  self.q=max(0,min(3,int(quality)))
  self.leaves=min(1.,max(0.,leaves))
  self.drift=R.uniform(-pi,pi)
  self.lean=polar(self.drift,self.h.bend*R.uniform(.72,1.71),0.)
  self.phase=R.random()*tau
  self.light=R.uniform(-pi,pi)
  self.swirl=R.choice((-1,1))
  self.origin=None
 def centre(self):
  H=self.h;R=self.R
  stem=R.uniform(.86,1.14)*H.leader
  top=H.high*R.uniform(.95,1.044)
  n=H.forks+R.randint(-2,1)-(2 if self.q==0 else 0)
  nodes=[-.961,-.312,.018,.127,.293,.576,1.035,stem*.694]
  first=len(nodes)
  nodes.extend(stem+(top-stem)*max(0.,(j+R.uniform(-.23,.27))/(n-1))**1.123 for j in range(n))
  nodes=sorted(nodes)
  p=[]
  twist=R.uniform(.5,1.14)
  for z in nodes:
   k=max(0.,z)/top
   point=shift((0.,0.,z),self.lean,k**1.22)
   # The stem takes a few alternating, persistent crooks. The root end
   # stays coincident with its marked station.
   amp=k**.48*H.elbow
   point=shift(point,polar(self.phase+.332*z,.337*sin(twist*z+.39),0.),amp)
   point=shift(point,polar(self.phase-.36*z,.069*cos(1.63*z),0.),amp)
   p.append(point)
  main=Axis(0,p,R.uniform(.84,1.056))
  self.origin=main
  a=self.phase
  for j in range(n):
   i=j+first
   k=j/(n-1)
   # Persistent leaders and alternate rows of lateral limbs. The sector
   # facing the open sky develops farther than the sheltered side.
   a+=self.swirl*(2.400+R.uniform(-.29,.34))
   vig=1+.112*cos(a-self.light)+.091*cos(2*a-.41+self.phase)
   # Lower branches retain their horizontal skirts. The central leaders
   # ascend through them, high forks turning back towards open sky.
   rank=H.low+(H.full-H.low)*(.41*k+.59*sin(k*pi*.5))
   height=rank+R.uniform(-.67,.63)
   if self.kind in ('lime','birch'):
    reach=(3.56+.44*sin(k*pi)-2.49*k*k)*vig
   elif self.kind=='cherry':
    reach=(4.07+.73*sin(k*pi)-1.956*k*k)*vig
   else:reach=(4.141+.545*sin(k*pi)-2.113*k*k)*vig
   reach*=R.uniform(.777,1.121)
   if .11<k<.64 and j%3==1:
    height=max(height,H.full-R.uniform(.28,1.965))
    reach*=R.uniform(.377,.663)
   if j==n-1:
    reach*=.457;height=max(height,top+1.844)
   start=p[i]
   end=shift(polar(a,reach,height),self.lean,k*.618)
   arm=main.graft(i,self.primary(start,end,a,k))
   self.spur(arm,a,k)
   if R.random()<.372:
    self.shoots(main,i,1,R.uniform(.44,1.083),a+R.choice([-1.,1.])*.631)
  # Dead stubs and small epicormic shoots below the spreading crown.
  for j in range(R.randint(1,4)):
   i=R.randint(first-1,first+2)
   a=self.phase+j*2.14+R.uniform(-.31,.48)
   u=vertical(a,R.uniform(.079,.83))
   s=p[i]
   main.graft(i,Axis(1,[s,shift(s,u,.167),shift(s,u,R.uniform(.233,.449))],.928,True))
   if self.kind in ('lime','cherry','plane')and R.random()<.68:self.shoots(main,i,2,.712,a-.398)
  if self.kind=='lime':
   for k in range(R.randint(3,7)):
    self.shoots(main,3,2,R.uniform(.387,1.112),self.phase+1.9*k)
  main.measure()
  return main
 def primary(self,start,end,a,k):
  R=self.R;H=self.h
  length=dist(start,end)
  n=max(7,round(length*1.703)+R.randint(2,4))
  c=R.uniform(-.54,.592)*H.elbow
  pts=[start]
  # The thicker crotch is more upright than the span. A sequence of
  # persistent bends breaks the regular radial growth out of the stem.
  rate=R.uniform(.812,1.64)
  bias=R.uniform(-.349,.393)
  lip=R.uniform(.284,.668)*(.9+.43*H.elbow)
  arc=R.uniform(.18,.422)
  for j in range(1,n):
   t=(j+R.uniform(-.164,.157))/n
   p=lerp(start,end,t)
   flank=sin(pi*t)*(c+arc*sin((t+bias)*tau*rate+self.phase)*H.elbow)
   loft=sin(t*pi)*(.294*cos(pi*t)*(1.23-k)+.052-H.droop*.681*(1.-k))
   loft+=lip*sin(pi*t**.438)*(1.-t)**1.8
   loft+=.179*sin(pi*t)*cos(pi*rate*3.31*t+1.7+bias)*H.elbow
   p=shift(p,polar(a+pi*.5,flank,loft))
   p=shift(p,polar(R.random()*tau,R.uniform(.027,.116),R.uniform(-.089,.116)),H.elbow*min(length*.168,1.))
   pts.append(p)
  pts.append(end)
  return Axis(1,pts,R.uniform(.779,1.143))
 def shoots(self,b,i,n,recovery,a):
  R=self.R
  for k in range(n):
   w=R.uniform(.491,.883)
   u=vertical(a+R.uniform(-.621,.561),R.uniform(.378,1.071))
   p=b.p[i]
   pts=[p,shift(p,u,.209*recovery)]
   for j in range(3):
    u=norm(shift(u,polar(R.random()*tau,.297,.231)))
    pts.append(shift(pts[-1],u,w*recovery*R.uniform(.243,.419)))
   spray=b.graft(i,Axis(3,pts,.892))
   for j in [1,2,3]:
    spray.graft(j,Axis(5,[pts[j],shift(pts[j],vertical(a+R.uniform(-1.34,1.34),R.uniform(.396,1.4)),R.uniform(.094,.292))],.847))
 def spur(self,b,a,k):
  R=self.R;H=self.h
  n=[3,4,5,6][self.q]+R.randint(-1,1)
  n=min(len(b.p)-1,max(3,n))
  sign=self.swirl*R.choice([-1.,1.])
  # Sign alternates around an irregular axis. A few shoots form upright
  # doubles near the shoulder. Others continue the parent as a long spray.
  for j in range(n):
   t=(j+R.uniform(.512,.973))/n
   i=max(1,min(len(b.p)-1,round((len(b.p)-1)*t)))
   if j==n-1:i=len(b.p)-1
   d=tangent(b.p,i)
   outward=norm(shift(d,polar(a,.836,.014)))
   yaw=atan2(outward[1],outward[0])
   sign=-sign if R.random()<.849 else sign
   if j==n-1:turn=R.uniform(-.411,.32)
   else:turn=sign*R.uniform(.622,1.36)
   e=.238+R.uniform(-.64,.57)+.525*k
   if (i+j)%5==0:e=R.uniform(.683,1.434)
   if self.kind=='birch'and t>.51:e-=.584
   axis=norm(shift(vertical(yaw+turn,e),outward,.396))
   length=R.uniform(1.109,2.064)*(1.227-.328*t)
   if self.kind in ('sycamore','plane'):length*=1.112
   self.sprout(b,i,axis,length,2,k,R.random())
 def sprout(self,parent,i,heading,length,level,k,vig):
  H=self.h;R=self.R
  n=([6,4,3,2][level-2] if level<=5 else 1)
  if level>2 and R.random()<.381:n=max(1,n-1)
  pts=[parent.p[i]]
  u=heading
  for j in range(n):
   # Successive internodes retain their previous direction. Smaller growth
   # corrects upwards at the tip, except the drooping tips of birch.
   a=R.uniform(0.,tau)
   elbow=R.uniform(.119,.356)*(.43*H.elbow+.62)
   lift=.061+.042*k+R.uniform(-.159,.16)
   if self.kind=='birch':lift-=.086*level
   if level>3 and j>0:lift+=.037
   u=norm(shift(u,polar(a,elbow,lift)))
   pts.append(shift(pts[-1],u,length/n*R.uniform(.801,1.194)))
  b=parent.graft(i,Axis(level,pts,R.uniform(.644,1.12)))
  # Several winter leaves can persist together at the rim of one spray.
  if level>=4:b.buds=R.random()<self.leaves*(.281+1.395*vig)
  if level>=5:return
  chance=[(.424,.751,.481),(.695,.867,.631),(.912,.967,.76),(1.,1.,.861)][self.q][level-2]
  count=[4,3,2][level-2]
  if self.q==3 and level==2:count+=1
  if level>2 and vig<.187:chance*=.694
  if level==2 and R.random()<.136:count+=1
  side=R.choice([-1,1])
  for j in range(count):
   if R.random()>chance and j!=count-1:continue
   t=(j+R.uniform(.51,1.04))/count
   pos=max(1,min(n,round(n*t)))
   last=j==count-1
   if last:pos=n
   d=tangent(pts,pos)
   u,v=frame(d)
   side=-side
   a=side*R.uniform(-.692,1.167)+(pi if side==-1 else 0)
   if last:a=R.random()*tau
   cone=R.uniform(.57,1.261)if not last else R.uniform(.108,.473)
   direction=shift(shift((.0,.0,.0),d,cos(cone)),u,sin(cone)*cos(a))
   direction=shift(direction,v,sin(cone)*sin(a))
   emphasis=.123 if level<4 else .061
   if self.kind=='birch'and level>=3:emphasis=-.22
   direction=norm(shift(direction,UP,emphasis+R.uniform(-.14,.116)))
   length0=length*R.uniform(.456,.716)*(1.097 if last else .958)
   self.sprout(b,pos,direction,length0,level+1,k,.648*vig+.352*R.random())

class Carver:
 def __init__(self,m,G,xyz,height,spread,yaw,clearance=None):
  self.m=m;self.G=G;self.origin=G.origin;self.pos=xyz
  self.tint=G.h.tone
  self.h=G.h;self.R=R=rng('bark and crown',G.phase,height,spread)
  self.axes=list(G.origin.walk())
  points=np.array([p for b in self.axes for p in b.p])
  self.scale_z=height/float(points[:,2].max())
  widths=np.ptp(points[:,:2],axis=0)
  self.scale_h=spread/(.48*widths[0]+.52*widths[1])
  self.scale_r=(height/12.)**.662*(self.scale_h**.338)
  self.angle=yaw;self.c=cos(yaw);self.s=sin(yaw)
  self.coeff=[.489,.463,.443,.438][G.q]
  self.radius=self.h.girth*self.scale_r
  self.maxflow=G.origin.cost
  self.remains=[]
  self.clearance=clearance
  self.rings=[]
 def place(self,p):
  x=self.pos[0]+(self.c*p[0]-self.s*p[1])*self.scale_h
  y=self.pos[1]+(self.s*p[0]+self.c*p[1])*self.scale_h
  z=self.pos[2]+p[2]*self.scale_z
  if self.clearance is not None:z=self.clearance(self.pos,x,y,z)
  return x,y,z
 def grow(self):
  start=len(self.m.f)
  for b in self.axes:self.shoot(b)
  self.m.round.append((start,len(self.m.f)))
  for b,pts in self.remains:self.dry(b,pts)
  if self.G.q>=1:self.flakes()
 def shoot(self,b):
  G=self.G;m=self.m;R=self.R
  pts=[self.place(p)for p in b.p]
  if b.buds:self.remains.append((b,pts))
  lv=b.level
  sides=[16,9,6,4,3,3][lv]
  if G.q==0 and lv in [1,2,3]:sides-=1
  if G.q>=2 and lv in [0,1,2]:sides+=2
  wood='garden_'+(self.h.outer if lv<3 else 'twig')
  hue=b.hue*self.tint
  if lv>=4 and len(pts)==2:
   # A three-sided tapered shoot. The far end is an actual point.
   p,q=pts
   side,up=frame(norm(vec(p,q)))
   r=self.radius*(b.cost/self.maxflow)**self.coeff*1.213
   k=len(m.v)
   for a in (0.,tau/3,2*tau/3):
    m.v.append(shift(shift(p,side,r*cos(a)),up,r*sin(a)))
   m.v.append(q)
   for i in range(3):m.indices((k+i,k+(i+1)%3,k+3),wood,hue,.13)
   return
  arm=b.p
  last=len(pts)-1;phase=R.random()*tau
  cap=b.cut
  side=None;run=R.uniform(0.,6.03)
  prev=0;U=None
  for j,p in enumerate(pts):
   if j>0:run+=dist(p,pts[j-1])
   if j==last and not cap and j not in b.swollen:
    n=len(m.v);m.v.append(p)
    for i in range(sides):m.indices((prev+i,prev+(i+1)%sides,n),wood,hue,.071)
    break
   a=tangent(pts,j)
   side,up=frame(a,side)
   factor=(b.weight[j]/self.maxflow)**self.coeff
   if j>0:factor=.847*factor+.153*(b.weight[j-1]/self.maxflow)**self.coeff
   swell=1.113 if j in b.swollen else 1.
   if lv in (1,2) and j==0:swell=1.197
   r=self.radius*factor*swell*R.uniform(.953,1.034)
   if lv>3:r*=1.091
   if cap:r=max(.033*self.scale_r,r*1.23)
   if lv==0:
    rise=max(.0,arm[j][2])
    r*=1.+.324*exp(-rise/.562)
    dark=.272+.606*exp(-rise/.813)
   else:dark=.257 if lv<2 else .174 if lv<3 else .126
   n=len(m.v)
   for i in range(sides):
    angle=tau*i/sides
    wrinkle=1.
    if lv<2:
     wrinkle+=.056*cos(3*angle+phase+.46*run)+.041*sin(5*angle+.13*run)
     if lv==0:
      wrinkle+=.38*exp(-rise/.467)*(.5+.5*sin(6*angle+phase+.364*rise))
    m.v.append(shift(shift(p,side,r*wrinkle*cos(angle)),up,r*wrinkle*sin(angle)))
   if j:
    for i in range(sides):
     ia=(i+1)%sides
     uv=None
     if lv<3:
      u=tau*r/sides
      uv=[(i*U,last_run),((i+1)*U,last_run),((i+1)*u,run),(i*u,run)]
     m.indices((prev+i,prev+ia,n+ia,n+i),wood,hue,dark,uv)
   elif lv==0:m.indices(tuple(reversed(range(n,n+sides))),wood,hue,.85)
   if lv==0:self.rings.append((p,n,sides,run,r))
   prev=n;last_run=run;U=tau*r/sides
   if j==last:m.indices(tuple(range(n,n+sides)),'garden_cut'if cap else wood,hue,dark)
 def flakes(self):
  # Sample the actual faceted stem, not an infinite cylinder. The footprints
  # of the bark plates and the callus around an old pruning wound lie on
  # its turned, locally leaning surface.
  m=self.m;R=rng('wood grain',self.G.phase)
  z0=self.pos[2]
  outer=self.h.outer
  ma='garden_'+outer
  def surface(theta,z,relief):
   z+=z0
   for i,(p,k,n,run,r)in enumerate(self.rings[:-1]):
    q,l,_,run1,r1=self.rings[i+1]
    if z<=q[2]:break
   t=(z-p[2])/max(.001,q[2]-p[2])
   at=theta%tau*n/tau
   j=int(at);j2=(j+1)%n
   a=lerp(m.v[k+j],m.v[k+j2],at-j)
   b=lerp(m.v[l+j],m.v[l+j2],at-j)
   c=lerp(p,q,t);d=lerp(a,b,t)
   normal=norm(vec(c,d))
   return shift(d,normal,relief),(theta*(r+(r1-r)*t),run+(run1-run)*t)
  # A subset of the regularly fissuring bark curls outwards. Horizontal
  # lenticels and smoother bark need fewer strips than the dark limes.
  count=R.randint(13,31) if outer in ('plane','bark')else R.randint(5,12)
  if self.G.q==1:count=max(4,count//2)
  scale=self.scale_r
  for _ in range(count):
   z=R.uniform(.13,2.966)*scale
   h=R.uniform(.091,.527)*scale
   radius=R.uniform(.044,.141)
   breadth=R.uniform(.056,.224)
   phase=R.random()*tau
   a=R.random()*tau
   tone=R.uniform(.488,1.472)
   age=R.uniform(.153,.632)
   uvs=[];k=len(m.v)
   height=R.uniform(.0021,.0126)*scale
   for i in range(6):
    t=i*.2
    offset=radius*.269*sin(7*t+phase)+t*breadth
    d=(.176+.799*max(0.,sin(t*pi))**.693)*R.uniform(.837,1.147)
    for du,dz in [(-1.,-.0031),(-.263,height*.762),(.411,height),(.892,-.0039)]:
     angle=a+du*radius*d+offset
     p,uv=surface(angle,z+h*t,dz*(.14+.837*d))
     m.v.append(p);uvs.append(uv)
   for j in range(5):
    for i in range(3):
     p=j*4+i;ids=[p,p+1,p+5,p+4]
     m.indices(tuple(k+i for i in ids),ma,tone,age,[uvs[i]for i in ids])
  for _ in range(R.randint(2,5)):
   z=R.uniform(.79,2.579)*scale
   r=R.uniform(.017,.063)*scale
   a=R.uniform(0.,tau)
   tilt=R.uniform(-.29,.28)
   k=len(m.v)
   n=15
   profile=[(1.49,-.005),(1.184,.006),(.933,.016),(.796,.012),(.772,.004),(.091,.005)]
   for j,(w,h)in enumerate(profile):
    for t in seq(0.,tau,n)[:-1]:
     b=a+r*w*(cos(t)+tilt*sin(t))/.228/scale
     d=z+r*w*(1.239*sin(t)+.147*sin(3*t))
     p,uv=surface(b,d,h*scale*(1.+.154*cos(3*t)))
     m.v.append(p)
    if j==0:continue
    for i in range(n):
     u=k+n*(j-1);v=u+n;o=(i+1)%n
     m.indices((u+i,u+o,v+o,v+i),'garden_twig' if j<5 else 'garden_cut',.646 if j==4 else .963,.34)
   m.indices(tuple(range(len(m.v)-n,len(m.v))),'garden_twig',.449,.563)
 def dry(self,b,pts):
  m=self.m;R=self.R
  # Folded, asymmetric leaves and narrow persistent bracts after the rain.
  direction=norm(vec(pts[-2],pts[-1]))
  angle=atan2(direction[1],direction[0])
  count=R.choice([1,2,3,4,5])
  col=R.uniform(.131,.952)
  for j in range(count):
   anchor=lerp(pts[-2],pts[-1],R.uniform(.11,.984))
   a=angle+j*2.337+R.uniform(-.747,.529)
   tip=vertical(a,R.uniform(-1.351,.236))
   size=R.uniform(.056,.123)*min(1.23,max(.772,self.scale_h))
   side,normal=frame(tip,polar(a+pi*.5,1.,R.uniform(-.682,.683)))
   w=size*R.uniform(.253,.382)
   fold=R.uniform(-.2,.68)
   hue=max(.03,min(1.,col+R.uniform(-.118,.116)))
   lamina(m,anchor,tip,side,normal,size,w,fold,hue)

def lamina(m,p,forward,side,normal,size,w,fold,col,material='garden_lastleaf',age=.131):
 """Two slightly curled sides of a deciduous leaf, joined along the ridge."""
 start=len(m.v)
 def q(x,y,h):return shift(shift(shift(p,forward,size*x),side,w*y),normal,w*h)
 m.v.extend((p,q(.182,.697,.28),q(.411,1.,.46),q(.707,.664,.291),q(1.,0.,-.233),
    q(.683,-.702,fold*.7),q(.45,-.962,fold),q(.234,-.822,fold*.69),q(.468,0.,.087)))
 for ids in [(0,1,2,8),(8,2,3,4),(8,4,5,6),(0,8,6,7)]:
  m.indices(tuple(i+start for i in ids),material,col,age)

def tree(out,path,name,xyz,height=12.,spread=8.,kind='lime',seed=1,yaw=0.,leaves=.08,quality=1,tag=None,stations=None,clearance=None,detailer=None,**props):
 """Create one mesh, rooted exactly at xyz. Height and mean canopy width
 in metres, yaw in radians. The return value is a token for out.repeat.
 quality 0 distant, 1 park, 2 close, 3 hero. leaves controls retention on
 terminal axes. No ground or survey dependencies outside the caller.
 """
 if kind not in HABITS:raise ValueError('Unknown tree habit '+str(kind))
 if min(height,spread)<=0:raise ValueError('Tree dimensions must be positive')
 G=Growth(kind,seed,quality,leaves)
 G.centre()
 token=tag or 'Tree · '+path+' / '+name
 with out.begin(path,name,origin=xyz,prototype=token,Habit=kind,Height=height,Spread=spread,**props)as m:
  carver=Carver(m,G,xyz,height,spread,yaw,clearance)
  carver.grow()
  if detailer:detailer(m,carver)
  if stations is not None:stations.extend(grafts(carver))
 return token

def grafts(carver):
 """Extra fan attachment points for mid-distance crowns. Every attachment
 starts on a real primary or secondary ring of the mother tree. Coordinates
 are local to its pivot, with the prototype yaw already applied.
 """
 G=carver.G;R=rng('Winter shoots',G.phase)
 stems=[]
 for _,b in G.origin.forks:
  if b.level==1 and len(b.p)>4:stems.append(b)
 R.shuffle(stems)
 rings=[]
 for layer in range(5):
  for b in stems:
   # Flat apices of the early scaffold, old lopping, and sun-seeking
   # uprights have very different angles and internode spans.
   base=b
   if layer in (1,3):
    candidates=[a for i,a in b.forks if a.level==2]
    if not candidates:continue
    base=R.choice(candidates[:max(1,len(candidates)-1)])
   t=R.uniform(*[(.684,.952),(.46,.932),(.273,.637),(.531,.997),(.925,.998)][layer])
   i=max(1,min(len(base.p)-1,round(t*(len(base.p)-1))))
   p=base.p[i]
   if (base,i)in rings:continue
   rings.append((base,i))
   d=tangent(base.p,i)
   az=atan2(p[1],p[0]);out=norm(shift(d,polar(az,.683,.019)))
   a=atan2(out[1],out[0])+carver.angle
   slope0=out[2]+R.uniform(-.631,.438)
   if G.kind=='birch'and slope0<.48:slope0-=.44
   delta=R.uniform(.411,1.279)*R.choice((-1,1))
   # The lower fan can bow towards the grass. On an upper axis it
   # shortens and turns upwards into the small informal dome.
   h=p[2]/G.h.full
   family='drop'if slope0<-.363 else'ledge' if slope0<.28 else'tip'if slope0>.788 else'fan'
   if h>.84:family=R.choice(['tip','fan'])
   span=R.uniform(1.101,1.529)*(1.-.414*h*h)
   if layer in (1,3,4):span*=.876
   xyz=vec(carver.pos,carver.place(p))
   scales=(span*carver.scale_h,span*carver.scale_h*R.uniform(.77,1.289),span*carver.scale_z*R.uniform(.857,1.281))
   leaves=G.leaves*R.uniform(.32,1.61)
   yield xyz,a+delta,family,scales,min(.42,leaves)

class Spray:
 """Shared three-dimensional fans of finer growth. This is an optional
 layer over complete winter trees, never the visible trunk or main axis.
 """
 def __init__(self,out,path,approve=None):
  self.out=out;self.path=path;self.lib={};self.approve=approve
 def graft(self,name,sites,n,at,angle=0.,scale=(1.,1.,1.)):
  R=rng('Winter attachments',name)
  for j,(p,a,family,sc,saturation)in enumerate(sites[:n]):
   x=p[0]*scale[0];y=p[1]*scale[1]
   xyz=(at[0]+x*cos(angle)-y*sin(angle),at[1]+y*cos(angle)+x*sin(angle),at[2]+p[2]*scale[2])
   turn=a+angle
   scales=tuple(d*e for d,e in zip(sc,scale))
   # The coldest shoots hold only seed heads. More sheltered fans carry
   # small clusters of russet leaves. Deliberately stagger the silhouettes.
   color=2 if saturation>.165 else 1 if saturation>.084 else 0
   variant=R.randrange(3 if not color else 2)
   key=(family,color,variant)
   label=f'{name} · {j+1:02d}'
   if key in self.lib:
    token,yaw,s0,delta=self.lib[key]
    q=turn-yaw
    factors=tuple(d/e for d,e in zip(scales,s0))
    if self.approve:
     R0=np.array([[cos(q),sin(q),0.],[-sin(q),cos(q),0.],[0.,0.,1.]])
     if not self.approve((delta*factors)@R0+xyz):continue
    self.out.repeat(self.path,label,token,xyz,q,factors)
   else:
    scales=(scales[0],scales[0],scales[2])
    token='Garden fans · '+self.path+' / '+str(key)
    m=self.out.begin(self.path,label,origin=xyz,prototype=token,Habit=family)
    self.spray(m,key,xyz,turn,scales)
    points=np.asarray(m.v)
    if self.approve and not self.approve(points):continue
    self.lib[key]=(token,turn,scales,points-xyz)
    m.end()
 def spray(self,m,key,at,turn,scale):
  family,color,variant=key
  R=rng('Rib',key)
  twist=R.choice((1,-1))
  e,up={'drop':(-.372,-.025),'ledge':(.049,.021),'tip':(.982,.069),'fan':(.517,.047)}[family]
  leaves=(.015,.079,.184)[color]
  swell=(scale[0]*scale[2])**.5
  def local(p):
   return (at[0]+(p[0]*cos(turn)-p[1]*sin(turn))*scale[0],at[1]+(p[0]*sin(turn)+p[1]*cos(turn))*scale[1],at[2]+p[2]*scale[2])
  def grain(points,r0,r1,level,tone):
   points=[local(p)for p in points]
   count=len(points)
   sides=5 if level==0 else 4 if level==1 else 3
   h=None;prev=None
   for i,p in enumerate(points):
    k=len(m.v)
    if i==count-1 and level>=3:
     m.v.append(p)
     for j in range(sides):m.indices((prev+j,prev+(j+1)%sides,k),'garden_twig',tone,.19)
     break
    axis=tangent(points,i);h,v=frame(axis,h)
    radius=(r0+(r1-r0)*(i/(count-1))**1.227)*swell
    for j in range(sides):
     a=tau*j/sides;m.v.append(shift(shift(p,h,radius*cos(a)),v,radius*sin(a)))
    if prev is not None:
     for j in range(sides):
      l=(j+1)%sides
      m.indices((prev+j,prev+l,k+l,k+j),'garden_twig',tone,.19)
    prev=k
  def dry(p):
   # Fold along the midrib. These are individual leaves, thin enough
   # for one double-sided lamina.
   a=R.uniform(-pi,pi)
   v=vertical(a,R.uniform(-1.38,-.244))
   h,u=frame(v)
   size=R.uniform(.059,.119)*min(1.14,max(.83,swell))
   turn=R.uniform(-.22,.43)
   col=R.uniform(.039,.891)
   lamina(m,p,v,h,u,size,size*.307,turn,col)
  def branch(start,u,length,level=0):
   n=(8,5,3,2,1)[level]
   pts=[start]
   lift=up if level<=2 else up+.039
   for j in range(n):
    u=norm(shift(u,polar(R.random()*tau,R.uniform(.097,.364),lift+R.uniform(-.21,.166))))
    pts.append(shift(pts[-1],u,length/n*R.uniform(.826,1.179)))
   r0=(.034,.0177,.0107,.0068,.0057)[level]
   r1=(.0103,.0074,.0057,.0037,.0021)[level]
   grain(pts,r0,r1,level,R.uniform(.637,1.063))
   if level>=3 and R.random()<leaves:
    for _ in range(R.randint(1,4)):dry(local(lerp(pts[-2],pts[-1],R.uniform(.279,1.))))
   if level==4:return
   t=R.choice((-1,1))
   for k in range(1,n+1):
    if level>1 and R.random()>.821 and k!=n:continue
    d=tangent(pts,k)
    a=atan2(d[1],d[0]);e=asin(max(-1.,min(1.,d[2])))
    t=-t
    if k==n:
     axis=vertical(a+R.uniform(-.542,.552),e+R.uniform(-.355,.419))
    else:
     axis=vertical(a+t*R.uniform(.646,1.42),e+R.uniform(-.812,.859))
    axis=norm(shift(axis,d,.136))
    size=length*R.uniform(.419,.741)*(1.153-.201*k/n)
    branch(pts[k],axis,size,level+1)
  i=len(m.f)
  branch((0.,0.,0.),vertical(0.,e+R.uniform(-.19,.196)),R.uniform(1.077,1.427))
  m.round.append((i,len(m.f)))
