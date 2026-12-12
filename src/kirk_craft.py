"""Tools for real open Gothic stonework. Local axes follow the measured aisles:
positive u goes to the west door, v towards Parliament House. All z are m OD.
"""
from craft import *
from shapely.ops import unary_union
from shapely.affinity import translate,rotate,scale
from math import asin,atan,tan
from stone import coursing,mould,voussoirs,carved_roundel,Exposure
from streets import grade

CENTRE=(13.912,337.342)
ANGLE=-.10029
C=cos(ANGLE);S=sin(ANGLE)
def xy(u,v):return (CENTRE[0]+C*u-S*v,CENTRE[1]+S*u+C*v)
def church(p):return xy(*p)
def D(*p):return xy(*p)
def wall(m,p,q):return m.wall(xy(*p),xy(*q))
def site(shape):return Polygon([church(p)for p in shape])
def foot(p):return grade(*p)+.137
def face(m,o,a,offset=0,w=1.):
 p=xyplus(o,a,offset)
 return Wall(m,xyplus(p,a-pi/2,w/2),xyplus(p,a+pi/2,w/2))
def shape_wall(m,p,q,offset=0):
 f=m.wall(p,q)
 return f if not offset else f.sub(0,f.L,offset)
def arcs(x,y,r,n=12,p=0,q=pi,rz=None):return arc(x,y,r,n,p,q,rz)
def spring(x,y,r,h,n=10):
 # right springer to apex and left. Tangent at the springer is vertical.
 R=(r*r+h*h)/(2*r)
 a=acos((R-r)/R)
 return arc(x+r-R,y,R,n,0,a)+arc(x-r+R,y,R,n,pi-a,pi)[1:]
def head(x,z,w,h,drop,n=10):return Polygon(pointed(x,z,w,h-drop,drop,n))
def crown(x,z,w,h,drop,n=10):return pointed(x,z,w,h-drop,drop,n)[1:]+[(x-w*.5,z)]
def bez(pts,count=12):
 def point(t):
  p=pts
  while len(p)>1:p=[lerp(a,b,t)for a,b in zip(p,p[1:])]
  return p[0]
 return [point(t)for t in seq(0.,1.,count)]
def outline(p,closed=False):
 s=[]
 for item in p:
  if not s or dist(item,s[-1])>.000001:s.append(item)
 if closed and dist(s[0],s[-1])<.000001:s.pop()
 return s
def offset_path(p,closed=False):
 p=outline(p,closed)
 n=len(p);N=[]
 for i in range(n):
  a=p[i-1]if i or closed else p[i]
  b=p[(i+1)%n]if i+1<n or closed else p[i]
  u=norm(vec(a,p[i]));v=norm(vec(p[i],b))
  d=norm(shift(u,v));k=1/max(.36,abs(d[0]*v[0]+d[1]*v[1]))if (closed or (i>0 and i<n-1))else 1.
  N.append((d[1]*k,-d[0]*k))
 return p,N
def inflate_path(p,width,closed=False):
 p,N=offset_path(p,closed)
 return [shift(v,n,width)for v,n in zip(p,N)]
def sweep(f,p,profile,ma,t=.96,age=.163,closed=False):
 """Sweep a rebated stone profile along a path in an elevation.
 (n,d) is right offset in elevation and distance out of the facade.
 """
 p,N=offset_path(p,closed)
 rings=[[f.pos(x+u*o,d,y+v*o)for o,d in profile]for (x,y),(u,v)in zip(p,N)]
 if closed:rings.append(rings[0])
 area=sum(x*d2-x2*d for (x,d),(x2,d2)in zip(profile,profile[1:]+profile[:1]))
 f.m.shell(rings,ma,t,age,cap=not closed,reverse=area>0)
def arch_trim(f,curve,W,d,depth,ma='dressdark',t=.938,step=1,closed=False):
 if step==0:pr=[(0,-.72),(.31,0),(.68,0),(1,-.72)]
 elif step==1:pr=[(0,-1),(.09,-.57),(.25,-.39),(.39,-.38),(.5,0),(.677,0),(.72,-.21),(.87,-.28),(1,-.35),(1,-1)]
 elif step==2:pr=[(0,-1),(.038,-.759),(.16,-.612),(.195,-.487),(.27,-.51),(.351,-.548),(.42,-.559),(.707,-.302),(.733,-.154),(.771,-.092),(.833,-.043),(.905,0),(1,-.019),(1,-1)]
 else:pr=[(0,-1),(.05,-.875),(.103,-.794),(.19,-.725),(.21,-.65),(.27,-.633),(.301,-.703),(.347,-.661),(.449,-.384),(.539,-.411),(.598,-.355),(.614,-.224),(.633,-.183),(.686,-.145),(.75,-.207),(.839,-.158),(.842,-.036),(.884,0),(1,-.027),(1,-1)]
 sweep(f,curve,[(W*x,d+depth*z)for x,z in pr],ma,t,.151,closed)
def roc(f,curve,w,d,ma='dressdark',t=.96,age=.151,closed=False,rich=0):
 profile=[(-.5,-1),(-.5,-.415),(-.187,0),(.187,0),(.5,-.415),(.5,-1)]
 if rich:profile=[(-.5,-1.353),(-.5,-.737),(-.224,-.329),(-.266,-.21),(-.182,-.066),(-.079,0),(.079,0),(.182,-.066),(.266,-.21),(.224,-.329),(.5,-.737),(.5,-1.353)]
 sweep(f,curve,[(w*a,d+w*b)for a,b in profile],ma,t,age,closed)
def pylon(f,x,d,z,sections,ma='dress',tone=.964,age=.133):
 # horizontal rectangular section with independent width and depth
 rings=[]
 for a,u,v,t in sections:
  rings.append([f.pos(x-u/2,d+t,z+a),f.pos(x+u/2,d+t,z+a),f.pos(x+u/2,d+v,z+a),f.pos(x-u/2,d+v,z+a)])
 f.m.shell(rings,ma,tone,age)
def plinth(f,x,d,z,w,l,h,ma='dressdark',t=.931,age=.236,profile=None):
 if profile is None:profile=[(0,.774),(.127,1.02),(.229,1.03),(.265,.926),(.67,.926),(.704,1.03),(.845,1.05),(1,.847)]
 pylon(f,x,d,z,[(h*k,w*s,-l*s*.5,l*s*.5)for k,s in profile],ma,t,age)
def square(m,p,a,z,w,h,k,ma='dressdark',t=.937,age=.228,profile=None):
 f=face(m,p,a,0)
 plinth(f,.5,0,z,w,h,k,ma,t,age,profile)
def rosette(f,x,z,d,r,ma='dressdark',tone=.862):
 f.rod((x,d-.038,z),(x,d+.015,z),r,ma,12,tone,.223)
 f.tube(ngon(x,z,r*.855,12),d+.025,r*.136,ma,5,tone,.227,True)
 for a in seq(0,tau,6)[:-1]:
  f.rod((x,d+.034,z),(x+r*.68*cos(a),d+.047,z+r*.68*sin(a)),r*.151,ma,5,tone,.191,r2=r*.181)
 f.m.ball(f.pos(x,d+.068,z),r*.23,ma,7,4,tone,.103)
def joint(out,path,key,name,p,angle,build,stretch=(1.,1.,1.),bevel=0.):
 """Link repeated tracery / pinnacles. The first actual stone is the source.
 No off-site libraries or hidden master meshes are required in the .blend.
 """
 if not hasattr(out,'kirk_parts'):out.kirk_parts={}
 if key in out.kirk_parts:
  a,sc=out.kirk_parts[key]
  out.repeat(path,name,'kirk'+str(key),p,angle-a,tuple(i/j for i,j in zip(stretch,sc)))
  return
 out.kirk_parts[key]=(angle,stretch)
 with out.begin(path,name,bevel,origin=p,prototype='kirk'+str(key))as m:
  build(m)
  if not m.f:raise ValueError(key)
def bloom(m,p,a,s,ma='dressdark',t=.887,age=.326,detail=1):
 """Carved leaf crocket with a deep curl and side leaves."""
 x,y,z=p
 def pt(u,o,h):return (x+s*(cos(a)*o-sin(a)*u),y+s*(sin(a)*o+cos(a)*u),z+s*h)
 profile=[(-.282,.073,.142,.259),(-.115,.168,.189,.308),(.072,.421,.236,.324),(.391,.551,.361,.291),(.609,.425,.297,.259),(.66,.287,.206,.217),(.449,.307,.104,.116)]
 rings=[]
 for h,q,k,r in profile[::1 if detail else 2]:
  rings.append([pt(k*u,q+r*v,h)for u,v in [(0,1.),(-1,.348),(-.603,-.791),(.603,-.791),(1,.348)]])
 m.shell(rings,ma,t,age)
 if detail:
  for side in (-1,1):
   m.rod(pt(0,.236,.057),pt(side*.386,.416,.344),s*.185,ma,5,t,.196,r2=s*.126)
  m.ball(pt(0,.62,.413),s*.218,ma,6,3,t,.175,rz=s*.166)
def crest_finial(m,p,a,z,s=1.,ma='dressdark',t=.926,rich=1):
 m.lathe(p,[(z+s*h,s*r)for h,r in [(0,.093),(.055,.141),(.11,.127),(.122,.201),(.196,.184),(.242,.11),(.3,.091),(.354,.161),(.423,.142),(.502,.105),(.622,.052)]],ma,8,t,.19,a+pi/8)
 for b in [a+k*pi/2 for k in range(4)]:bloom(m,(*xyplus(p,b,.068*s),z+.136*s),b,.247*s,ma,t,.239,rich)
 m.ball((*p,z+s*.612),s*.078,ma,6,3,t,.185)
def crocketed(m,p,a,z,h,w,ma='dressdark',n=5,sides=4,t=.953,age=.233,detail=1,cap=True):
 # Cusped pyramidal finial. Main shaft tapers along the arrises.
 bias=pi/sides if sides==4 else 0
 r=w/(2*cos(pi/sides))
 m.lathe(p,[(z,r*1.079),(z+h*.088,r*1.066),(z+h*.162,r*.865),(z+h*.943,r*.153),(z+h,r*.134)],ma,sides,t,age,a+bias)
 for i in range(sides):
  b=a+bias+tau*i/sides
  if detail:
   x=xyplus(p,b,r*.995);y=xyplus(p,b,r*.141)
   m.rod((*x,z+.132*h),(*y,z+h),.052*w,ma,5,t*.94,age,r2=.031*w)
  for j in range(n):
   k=(j+.18)/n*.734+.142
   q=xyplus(p,b,(.987-.903*k)*r)
   bloom(m,(*q,z+k*h),b,w*(.323-.123*k),ma,t*.903,age,int(detail>=2 and j%2==1))
 if cap:crest_finial(m,p,a,z+h-.043*w,w*.84,ma,t,detail>1)
def quatrefoil(x,z,r,n=4,spin=pi/2,res=10):
 R=r*(.497 if n==3 else .417 if n==4 else .346 if n==5 else .331)
 pieces=[Polygon(ngon(x,z,r*.556,n*4,spin))]
 for k in range(n):
  u,v=xyplus((x,z),spin+k*tau/n,r-R);pieces.append(Point(u,v).buffer(R,quad_segs=max(2,res//4)))
 return unary_union(pieces)
def heart(f,x,z,w,h,d,ma='dressdark',t=.893):
 q=bez([(x,z),(x+w*.648,z+h*.483),(x+.561*w,z+h*.866),(x,z+h)],6)
 roc(f,q+[(2*x-u,v)for u,v in q[-2:0:-1]],w*.087,d,ma,t,.207,True)
def multi(t,p,spec):
 for a,b,z,h,d,k,ma in spec:t.block(a,b,z,h,d,k,ma)
