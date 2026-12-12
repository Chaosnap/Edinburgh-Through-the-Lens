"""Masonry coordinate system following a circular perimeter, in metres along the arc."""
from craft import *
class Curve(Wall):
 def __init__(self,m,c,r,a,b):
  self.m=m;self.c=c;self.r=r;self.first=a;self.last=b
  self.a=xyplus(c,a,r);self.b=xyplus(c,b,r);self.L=(b-a)*r
  self.ux=-sin(.5*(a+b));self.uy=cos(.5*(a+b))
  self.arc=True
 def at(self,x,d=0):return xyplus(self.c,self.first+x/self.r,self.r+d)
 def pos(self,x,d,z):return (*self.at(x,d),z)
 def local(self,p):
  a=atan2(p[1]-self.c[1],p[0]-self.c[0]);c=(self.last+self.first)/2
  return ((a-c+pi)%tau-pi+c-self.first)*self.r,dist(self.c,p[:2])-self.r
 def tangent(self,x,d=0):
  a=self.first+x/self.r
  o=xyplus(self.c,a,self.r+d)
  return Wall(self.m,xyplus(o,a-pi/2,x),xyplus(o,a+pi/2,self.L-x))
 def sub(self,x,u,d=0,d2=None,m=None):
  if (d2!=None and d!=d2) or u<x or self.r+d<.001:return Wall(self.m if m is None else m,self.at(x,d),self.at(u,d if d2 is None else d2))
  return Curve(self.m if m is None else m,self.c,self.r+d,self.first+x/self.r,self.first+u/self.r)
 def swap(self,m):return Curve(m.m if isinstance(m,Wall)else m,self.c,self.r,self.first,self.last)
 def poly(self,g,back,front,ma,t=None,w=None,reveal=None,backside=True):
  if g.is_empty:return
  a,z,b,h=g.bounds
  k=max(1,ceil((b-a)/(.124 if self.r<2 else .214)))
  for i in range(k):
   l=a+(b-a)*i/k;r=a+(b-a)*(i+1)/k
   super().poly(g.intersection(box(l,z-.131,r,h+.131)),back,front,ma,t,w,reveal,backside)
 def section(self,l,r,profile,ma,t=None,w=None):
  n=max(2,round((r-l)/(.109 if self.r<2 else .162)))
  sign=sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(profile,profile[1:]+profile[:1]))
  self.m.shell([[self.pos(x,d,z)for d,z in profile] for x in seq(l,r,n)],ma,t,w,reverse=sign>0)
 def block(self,l,r,z,h,back,front,ma,t=None,w=None):
  if r-l<.0001 or h-z<.0001 or front-back<.0001:return
  if r-l<.181:
   super().block(l,r,z,h,back,front,ma,t,w)
  else:self.section(l,r,rect(back,z,front,h),ma,t,w)
 def panel(self,l,r,z,h,d,ma,t=None,w=None,uv=None):
  n=max(1,ceil((r-l)/.129))
  for j in range(n):
   self.face(rect(l+(r-l)*j/n,z,l+(r-l)*(j+1)/n,h),d,ma,t,w)
 def sign(self,s,x,d,z,width,height,ma='ivory',**kw):
  if len(s)<2:self.tangent(x).sign(s,x,d,z,width,height,ma,**kw);return
  for i,q in enumerate(s):
   a=x-width/2+width*(i+.5)/len(s)
   if q!=' ':self.tangent(a).sign(q,a,d,z,.85*width/len(s),height,ma,**kw)
def bent_ledge(c,z,h,profile,ma='dressdark'):
 c.section(0,c.L,[(d,z+u*h)for d,u in profile],ma,.941,.119)
def round_slab(m,p,r,z,h,ma='soot'):
 m.cyl(p,z,h,r,ma,32)
def steeple(m,p,profile,ma='shingles',n=36,rib=0,t=1):
 # True revolved bell profile; rows are unwrapped to arc length and shingle rise.
 c=0;r=max(q[1]for q in profile)
 for (z,R),(u,S) in zip(profile,profile[1:]):
  dh=hypot(R-S,u-z)
  for i in range(n):
   a=i*tau/n;b=(i+1)*tau/n
   m.face([(*xyplus(p,a,R),z),(*xyplus(p,b,R),z),(*xyplus(p,b,S),u),(*xyplus(p,a,S),u)],ma,t,.123,[(a*r,c),(b*r,c),(b*r,c+dh),(a*r,c+dh)])
  c+=dh
 if rib:
  for i in range(rib):
   m.pipe([(*xyplus(p,tau*i/rib,r+.012),z)for z,r in profile],.019,'lead',6,.749)
def square_transfer(m,f,z,half,rise=.936,ma='dressdark',n=7):
 # True circle-to-square corbelling. Only quadrant tips overhang the drum.
 c=f.c
 for i in range(n):
  scale=(i+1)/n
  pts=[]
  for j in range(48):
   u=tau*j/48;angle=f.first+u
   r=f.r*(1-scale)+scale*half/max(abs(cos(u)),abs(sin(u)))
   pts.append(xyplus(c,angle,r+.051))
  P=Polygon(pts)
  m.solid(P,z+i*rise/n-.008,z+(i+1)*rise/n,ma,.734+.101*cos(i*3.16),.216)
