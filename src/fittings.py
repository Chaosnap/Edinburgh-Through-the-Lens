"""Joinery, bentwood seats and interior lights visible through street glazing."""
from craft import *
def table(f,x,d,z,w=.355,h=.746,ma='oak',base='iron',outdoor=False):
 p=f.at(x,d);m=f.m
 m.lathe(p,[(z,.271),(z+.039,.272),(z+.047,.186),(z+.082,.082),(z+.116,.064),(z+.178,.036),(z+h-.104,.033),(z+h-.059,.217)],base,12)
 if outdoor:
  for i in range(5):
   u=x-w+i*w*.4
   f.block(u+.007,u+w*.4-.008,z+h-.034,z+h,d-w*.89,d+w*.89,ma,.84+.076*cos(i*8))
 else:
  m.lathe(p,[(z+h-.062,w-.021),(z+h-.035,w),(z+h-.006,w),(z+h,w-.006)],ma,24)
def seat(f,x,d,z,angle=0,ma='oak',fabric='teal',frame=None,slats=False):
 m=f.m;p=f.at(x,d)
 a=f.angle+angle;t=m.wall(p,xyplus(p,a,1))
 frame=frame or ma
 for sign in [-1,1]:
  for k in [1,-1]:
   t.rod((.185*sign,.206*k,z),(.149*sign,.158*k,z+.445),.018,frame,7,r2=.022)
  t.rod((.154*sign,-.152,z+.43),(.177*sign,-.218,z+.84),.019,frame,7)
  t.rod((.167*sign,-.169,z+.244),(.167*sign,.166,z+.244),.012,frame,6)
 m.cyl(p,z+.407,z+.458,.219,ma,14)
 if not slats:
  m.lathe(p,[(z+.453,.201),(z+.47,.215),(z+.487,.19)],fabric,14)
  t.block(-.221,.221,z+.588,z+.821,-.24,-.176,fabric)
  t.block(-.212,.212,z+.818,z+.842,-.241,-.173,ma)
 else:
  m.pipe([t.pos(.218*cos(a),-.111-.132*sin(a),z+.654+.209*sin(a))for a in seq(0,pi,12)],.021,ma,7)
  for u in [-.154,-.047,.047,.154]:t.rod((u,-.17,z+.416),(u,-.202,z+.837-2.3*u*u),.013,ma,7)
def pendant(m,p,z,h,r=.185,ma='brass',bulb='amber',watts=0):
 m.cyl(p,z+.161,h,.007,'ink',5)
 m.cyl(p,h-.045,h,.074,'iron',10)
 m.lathe(p,[(z,r),(z+.035,r),(z+.091,r*.784),(z+.142,r*.317),(z+.204,r*.239),(z+.217,r*.221)],ma,14)
 m.ball((*p,z+.008),r*.446,bulb,12,6)
 if watts:m.out.light(m.path,'Suspended lamp',(*p,z-.137),[1,.428,.184],watts,.143)
def bottle(m,p,z,h=.311,ma='bottleglass',paper='linen',detail=True):
 s=h*.119
 if detail:m.lathe(p,[(z,s),(z+h*.673,s),(z+h*.739,s*.89),(z+h*.84,s*.394),(z+h,s*.396)],ma,8)
 else:
  m.cyl(p,z,z+h*.72,s,ma,6)
  m.cyl(p,z+h*.72,z+h,s*.429,ma,6)
 m.cyl(p,z+h*.156,z+h*.472,s+.001, paper,8)
 if detail:m.cyl(p,z+h*.924,z+h*1.015,s*.469,'brass',7)
