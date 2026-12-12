"""Street-scale joinery for the westward eyeline.

Common local frame: u along the CCW face, d towards the street. Even the
distant windows are openings cut through a return with a sash set behind it.
"""
from craft import *
from shapely.ops import unary_union
from geography import buildings
from streets import grade
from stone import coursing,mould,tooth
from roofscape import slate,pitched,stack,roofcone,gable,finial
from joinery import Light
from math import exp

def ground(p):return grade(*p)+.137
def polygon(osm):return orient(buildings[osm][0],1)

def shell(f,z,h,cuts,ma,t=1.,age=.113,skin=None,real=False,bond=.447):
 g=box(0,z,f.L,h) if skin is None else skin
 if real:
  def dye(u,y,ma,v,a,R):
   # Blackened bed just below each string; warm patching near ground level.
   a+=age+.18*exp(-abs(y-h+.27)*1.73)
   a+=.106*exp(-.81*min(abs(u-.277),abs(u-f.L+.245)))
   return ma,v,a
  coursing(f,z,h,cuts,ma,'ashlar',t,baseZ=z,rich=0,bond=bond,skin=g,dye=dye)
 else:
  if cuts:g=g.difference(unary_union(cuts))
  f.poly(g,-.394,0,ma,t,age,reveal='dressdark')
def row(L,n,bias=0):return [L*(j+.5)/n+bias for j in range(n)]
def reveal(f,cuts,x,z,w,h,paint='sash',glass='glass',bars=(2,2),trim='dressdark',extra=0,blind=False):
 l=x-w/2;r=x+w/2;top=z+h
 if not blind:cuts.append(box(l,z,r,top))
 R=rng('sashes',f.a,x,z)
 t=R.uniform(.84,1.03)
 if not blind:
  # Dirt-darkened ledges and two slightly offset meeting rails
  j=-R.uniform(.122,.186)
  if glass=='glass' and z<96.001 and R.random()<.016:glass='warmglass'
  if glass=='glass' and R.random()<.067:glass='glazing'
  f.block(l-.02,r+.02,z-.025,top+.023,j-.105,j-.042,glass,R.uniform(.74,1.18),.123)
  f.windowframe(x,z-.005,w+.012,h+.009,.069,j-.108,j+.014,paint,t,.11)
  nx,ny=bars
  for i in range(1,nx):
   a=l+w*i/nx
   s=.026 if nx%2==0 and i*2==nx else .017
   f.block(a-s,a+s,z+.041,top-.059,j-.056,j-.005,paint,t,.116)
  for i in range(1,ny):
   a=z+h*i/ny
   s=.046 if abs(i*2-ny)<=1 and i*2>=ny else .019
   f.block(l+.039,r-.039,a-s,a+s,j-.049,j+.014,paint,t,.087)
  if extra:
   f.block(l-.016,r+.016,z+h*.485,z+h*.515,j-.024,j+.045,paint,t,.127)
   if R.random()<.25:
    f.block(l+.066,r-.066,top-min(.44,h*.22),top-.06,j-.038,j-.034,'muslin',.776)
 if trim:
  v=extra*.047
  for a in [l-.094,r+.094]:
   f.block(a-.094,a+.094,z-.035,top+.045,-.07,.035+v,trim,t,.112)
  f.block(l-.217,r+.217,top,top+.194,-.09,.051+v,trim,t,.114)
  f.block(l-.158,r+.158,z-.143,z,-.187,.131+v,trim,t*.897,.243)
  if extra:
   f.block(l-.224,r+.224,z-.035,z+.013,-.13,.169,trim,.947,.133)
   for a in [l-.029,r+.029]:
    f.block(a-.024,a+.024,z-.004,top+.046,.045,.108,trim,.78,.16)
 return l,r

def pipe(f,x,z,h,d=.089):
 f.rod((x,d,z),(x,d,h-.132),.059,'iron',7)
 f.rod((x,d,h-.132),(x,d+.116,h),.061,'iron',7)
 for a in seq(z+.252,h-.394,max(2,int((h-z)/2.57))):
  f.block(x-.089,x+.089,a-.031,a+.032,-.029,d+.061,'iron')
 f.block(x-.111,x+.111,h-.197,h+.018,-.031,d+.126,'zinc')

def parapet(f,z,l=0.,r=None,ma='dress',balconies=False,b=.1,scale=1):
 if r is None:r=f.L
 mould(f,l,r,z,scale,ma,b,'cornice',.901,.19)
 top=z+scale*.563
 if balconies:
  n=max(3,round((r-l)/3.42));a=(r-l)/n
  f.block(l,r,top,top+.095,-.263,b+.106,ma,.852,.21)
  f.block(l,r,top+.696,top+.842,-.302,b+.149,ma,.831,.254)
  for i in range(n+1):
   x=l+i*a
   f.block(x-.126,x+.126,top+.04,top+.781,-.228,b+.093,ma,.805,.164)
   if i<n:
    for u in row(a,max(3,round(a/.31)),x):
     f.m.lathe(f.at(u,b-.101),[(top+y,R)for y,R in [(.069,.106),(.182,.103),(.381,.052),(.568,.087),(.73,.063)]],ma,5,.929,.154)
 return top
def crest(f,x,z,w,h,d,ma='dress',rich=0,seg=False):
 l=x-w/2;r=x+w/2
 if seg:
  curve=arc(x,z,w*.49,12,pi,0,h)
 else:
  curve=[(l,z),(x,z+h),(r,z)]
 shape=Polygon([(l,z-.061)]+curve+[(r,z-.061)])
 f.poly(shape,-.152,d,ma,.744,.172)
 f.block(l-.127,r+.127,z-.13,z+.031,-.157,d+.132,ma,.917,.178)
 for a,c in zip(curve,curve[1:]):
  f.beam(a,c,-.133,d+.168,.146,ma,.964,.152)
  if rich:f.beam((a[0],a[1]-.211),(c[0],c[1]-.211),-.04,d+.088,.076,ma,.765,.116)
 if rich:
  q=min(w*.082,h*.138)
  f.m.ball(f.pos(x,d,z+h*.376),q,ma,9,6,.731,.193,rz=q*1.178)
  for sign in [-1,1]:
   for i in range(1,5):
    a=sign*q*(i+.053);b=z+h*(.254-i*.015)
    f.beam((x+a,b),(x+a-sign*q,b+q*(1.01-i*.102)),d-.075,d+.084,q*.46,ma,.886,.227)

def quoin(f,x,z,h,ma='dress',s=1,w=.365):
 for j in range(ceil((h-z)/.485)):
  y=z+j*.485;pitch=w*(1.37 if j%2 else 1)
  l=x if s>0 else x-pitch
  f.block(l,l+pitch,y,min(h,y+.478),-.091,.055,ma,.84+.069*sin(j+x),.181)

def simple_roof(f,g,z,h,depth,pots=4,ma='tiles',mode=0,stacktop=None):
 # Gabled slate pitch over the real plot; one wall-head stack runs
 # perpendicular to the frontage and is not duplicated at party walls.
 pitched(f.m,g,z,h-z,f.a,f.b,0,ma,'ashlar',.88,1,.04)
 if pots:
  x=f.L-.424
  wall=f.m.wall(f.at(x,-depth*.5+1),f.at(x,-depth*.5-1))
  stack(wall,1,0,z-.211,stacktop or h+1.003,1.745 if pots>3 else 1.387,.556,pots,'aged',0)
 if mode and f.L>4:
  n=1 if f.L<8.17 else 2 if f.L<12.31 else max(3,round(f.L/4.426))
  for x in row(f.L,n):
   if mode==2:
    a=1.137 if f.L>8 else .856
    f.block(x-a,x+a,z+.025,z+1.748,-2.481,-.039,'slate',.814,.169)
    f.block(x-a-.095,x+a+.095,z+1.722,z+1.901,-2.486,.142,'lead',.642,.161)
    for q in [x-a*.493,x+a*.493]:
     f.block(q-a*.464,q+a*.464,z+.189,z+1.657,-.086,.067,'glass')
     f.windowframe(q,z+.189,a*.928,1.469,.063,.026,.102,'sash')
     f.block(q-a*.456,q+a*.456,z+.833,z+.901,.018,.108,'sash')
   else:
    win=Light(x,z+.184,.845 if mode==1 else 1.018,1.109,1,1,'sash','slim')
    gable(f,x,z+1.423,1.283 if mode==1 else 1.516,z+(2.046 if mode==1 else 2.371),min(4.24,depth*.41),'timber' if mode==1 else 'dormer',win,'dressdark',detail=0,topper=False,lower=1.542)
