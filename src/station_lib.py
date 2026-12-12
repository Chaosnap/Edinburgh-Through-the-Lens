"""Shared railside fittings. Parts are built in true local metres.
Prototype coordinates refer to the first in-use item. The others share its mesh.
"""
from craft import *
from geography import buildings,ways,nd,sample,dt,ds,levels
from streets import grade
from shapely.ops import unary_union
from math import tan,asin
from contextlib import contextmanager
from fittings import seat,table,pendant,bottle
from details import framed_glass
from orders import scroll,ivy
from stone import coursing,baluster,mould,carved_roundel,tooth
PATH='13 / Edinburgh Waverley'
E='station_fir';S='station_sand';A='station_arches';F='station_ivory';G='station_gilt';K='station_black';B='station_gold'
HI='station_cream';ZINC='station_zinc';IRON='station_rail';WHITE='station_white'
BASE=Wall(None,(-9.615,77.52),(-9.979,98.83))
BREADTH=BASE.L
ROW=Wall(None,(-9.615,77.52),(-10.615,77.50292))
def side(a,b,f=BASE):return Wall(None,f.at(*a),f.at(*b))
def capsule(m,p,z,h,r,ma,n=8,t=1):
 m.cyl(p,z+r,h-r,r,ma,n,t)
 m.ball((*p,z+r),r,ma,n,4,t)
 m.ball((*p,h-r),r,ma,n,4,t)
def zpath(p,z):return p[0],p[1],z
def cb(x,y,z):return BASE.pos(x,-y,z)
def align(point,angle=0):
 return Wall(None,point,xyplus(point,angle,1))
def paver(f,a,b,d,e,z,h,ma,t=1,w=.1):
 g=Polygon([f.at(x,y)for x,y in [(a,d),(b,d),(b,e),(a,e)]])
 f.m.solid(g,z,h,ma,t,w)
def sweep(f,profile,x,z,rise=None,start=0,stop=pi,n=28,ma=F,t=1,w=.11,closed=True):
 # radial profile [radius,depth] carried round a centre. Supports elliptic arches.
 if rise is None:rise=profile[0][0]
 rows=[[f.pos(x+r*cos(a),d,z+(rise+r-profile[0][0])*sin(a)) for r,d in profile]for a in seq(start,stop,n)]
 s=sum(a[0]*b[1]-a[1]*b[0]for a,b in zip(profile,profile[1:]+profile[:1]))
 f.m.shell(rows,ma,t,w,reverse=s>0,close=closed,cap=stop-start<tau-.0001)
def fillet(f,a,b,z,pr,ma=F,d=.0,s=1,t=1,w=.091):
 f.section(a,b,[(d+x*s,z+y*s)for x,y in pr],ma,t,w)
def make_instance(out,path,key,name,wpos,angle=0,scale=(1,1,1),bevel=.0):
 if not hasattr(out,'instances'):out.instances={}
 if key in out.instances:
  old=out.instances[key]
  out.repeat(path,name,'station / '+key,wpos,angle-old[0],tuple(x/y for x,y in zip(scale,old[1])))
  return None
 out.instances[key]=(angle,scale)
 return out.begin(path,name,bevel,origin=wpos,prototype='station / '+key)
def die(f,x,d,z,w,h,ma,base=.024,detail=1):
 f.block(x-w*.5,x+w*.5,z,z+h,d-.041,d,ma)
 if detail:
  f.windowframe(x,z+.046,w-.091,h-.092,base,d-.007,d+.017,ma)
  f.windowframe(x,z+.055+base,w-.108-2*base,h-.11-2*base,base*.51,d-.004,d+.012,ma)
def tablet(f,x,d,z,w,h,ma,title='',ink='ivory',border=.023,font='sans',trim=None):
 f.block(x-w/2,x+w/2,z-h/2,z+h/2,d-.041,d,ma)
 if border:
  f.windowframe(x,z-h/2+border,w-border*2,h-border*2,border*.52,d-.004,d+.004,trim or ink)
 if title:
  f.sign(title,x,d+.007,z,w-border*3-.05,h*.617,ink,font=font,extrude=.0028)
def mullion(f,x,d,z,h,width,ma=F):
 f.block(x-width*.5,x+width*.5,z,h,d-.073,d,ma)
 f.block(x-width*.31,x+width*.31,z,h,d-.013,d+.017,ma)
def globe(m,p,z,ma=K,glass='station_milky',s=1,n=11):
 # Swan-neck circular light above the parapet. Leaded row terminated by a cap.
 profile=[(0,.131),(.049,.131),(.064,.094),(.105,.084),(.119,.092),(.134,.092),(.148,.071),(.251,.057),(.272,.066),(.297,.066),(.311,.044),(.861,.032),(.881,.049),(.903,.049),(.954,.038),(.974,.051),(.99,.064),(1.017,.092),(1.051,.091),(1.081,.064)]
 m.lathe(p,[(z+h*s,r*s)for h,r in profile],ma,n,.967,.114)
 m.ball((*p,z+1.206*s),.159*s,glass,16,9)
def panel_fan(f,x,z,r,d,ma=F):
 for k in (.264,.591,.874):f.tube(arc(x,z,r*k,18),d,.021,ma,6)
 for q in seq(.11,pi-.11,7):
  f.rod((x+r*.27*cos(q),d,z+r*.27*sin(q)),(x+r*.912*cos(q),d,z+r*.912*sin(q)),.017,ma,5)
def chain(m,p,q,ma='iron',r=.023,n=17):
 direction=norm(vec(p,q))
 side=norm(cross(direction,(1,.3,.1)))
 for i in range(n):
  if i%2==0:side=norm(cross(side,direction))
  else:side=norm(cross(direction,side))
  c=lerp(p,q,(i+.481)/n)
  a=dist(p,q)/n*.774
  pts=[shift(shift(c,side,cos(u)*r*.486),direction,a*sin(u))for u in seq(0,tau,6)[:-1]]
  m.pipe(pts,.0038,ma,4,closed=True)
def rounded(f,l,r,z,h,d,w,ma,bevel=.019):
 b=min(bevel,(r-l)*.396,w*.464)
 f.section(l,r,[(d-w+b,z),(d,z),(d+w-b,z),(d+w,z+b),(d+w,h-b),(d+w-b,h),(d-w+b,h),(d-w,h-b),(d-w,z+b)],ma)
def coachbolt(f,x,d,z,ma=IRON,r=.018):
 f.rod((x,d-.008,z),(x,d+.014,z),r*1.22,ma,8)
 f.rod((x,d+.013,z),(x,d+.028,z),r,ma,6)
def crease(f,l,r,z,ma,depth=.16,w=.04):
 f.band(z,w,depth,ma,l,r,depth-.063)
def drips(f,x,z,d,a=.375,h=.161,ma=IRON):
 for sign in [-1,1]:
  p=f.at(x+.32*a*sign,d)
  f.m.lathe(p,[(z-.05,.036),(z,.038),(z+.028,.023),(z+h,.025)],ma,8)
 f.block(x-a*.66,x+a*.66,z+h-.01,z+h+.036,d-.06,d+.082,ma)
def ornament(f,x,z,d,r,ma=A,facets=10):
 f.rod((x,d-.04,z),(x,d+.052,z),r,ma,26)
 f.tube(ngon(x,z,r*.923,26),d+.059,r*.065,ma,6,closed=True)
 for i in range(facets):
  a=i*tau/facets;c=cos(a);s=sin(a)
  p=(x+.26*r*c,z+.26*r*s)
  v=(x+.769*r*c,z+.769*r*s)
  w=(x+.628*r*c-r*.159*s,z+.628*r*s+r*.159*c)
  t=(x+.628*r*c+r*.159*s,z+.628*r*s-r*.159*c)
  hump=f.pos(x+.562*r*c,d+r*.267+.082,z+.562*r*s)
  for q,u in zip([p,t,v,w],[t,v,w,p]):f.m.face([f.pos(q[0],d+.056,q[1]),f.pos(u[0],d+.056,u[1]),hump],ma)
 f.m.ball(f.pos(x,d+.068,z),r*.268,ma,10,6)
