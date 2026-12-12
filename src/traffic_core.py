"""Shared metric coachbuilding tools. Axes are right, forward, up. Each casing
is independent of the lens. Repeated components share mesh data in Blender.
"""
from craft import *
from shapely import affinity
from shapely.ops import unary_union
import triangle
from bridge_rail import rounded
from bridge_junction import disc
TIN='traffic_chrome';ALL='traffic_ally';TRIM='traffic_trim';PLASTIC='traffic_black'
GLASS='traffic_clear';GLASS2='traffic_smoke';SEAL='traffic_seal';RUBBER='traffic_tyre'
SHADOW='traffic_liner';RED='traffic_redlamp';AMBER='traffic_indicator';HEAD='traffic_dipped'
WHITE='traffic_white';DARK='traffic_ink';YEL='traffic_yellow';FABRIC='traffic_cloth'
def colour(name):return 'traffic_'+name
def mat(car):return colour(car.paint)
def facing(m,front=False,y=0):
 # Positive horizontal axis on rear faces is +X, front faces -X.
 return m.wall((0,y),(-1 if front else 1,y))
def flank(m,side=1,x=0):return m.wall((x,0),(x,side))
def smooth(m,a):m.round.append((a,len(m.f)))
def wavy(m,rings,ma,t=1,age=0,reverse=False,closed=False,cap=False):
 a=len(m.f)
 m.shell(rings,ma,t,age,cap=cap,close=closed,reverse=reverse)
 m.round.append((a+int(cap),len(m.f)-int(cap)))
def grid(m,fn,xs,ys,ma,depth=0,reverse=False,tone=1,age=.1):
 wavy(m,[[fn(x,y,depth)for x in xs]for y in ys],ma,tone,age,reverse)
def skin(m,fn,shape,d,ma,flip=False,area=.012,tone=1,age=.1,smoothing=True):
 # Constrained triangular fill on the UV polygon of the curved skin. The holes
 # stay open. Trim and inset glazing are added as separate surfaces afterwards.
 for g in polylist(shape):
  a=len(m.f)
  if area:
   g=g.segmentize(max(.011,(area*4)**.5))
   p=[];edges=[];holes=[]
   for j,r in enumerate([g.exterior,*g.interiors]):
    n=len(p);q=list(r.coords)[:-1]
    p+=q
    edges+=[(n+i,n+(i+1)%len(q))for i in range(len(q))]
    if j:holes.append(Polygon(r).representative_point().coords[0])
   data=dict(vertices=np.asarray(p),segments=np.asarray(edges))
   if holes:data['holes']=np.asarray(holes)
   result=triangle.triangulate(data,'pYQa%.7f'%area)
   if 'triangles'not in result:continue
   points=result['vertices'];faces=result['triangles']
  else:points,faces=triangulate(g)
  k=len(m.v);m.v.extend([fn(u,v,d)for u,v in points.tolist()])
  # A two-dimensional parametric windscreen domain for rain wiped by the
  # curved blade path. This is independent of the camera and never an image.
  wet=ma in ('traffic_windscreen','traffic_backlight')
  if wet:
   x0,z0,x1,z1=g.bounds
   local=[((u-x0)/(x1-x0),(z-z0)/(z1-z0))for u,z in points.tolist()]
  for i,j,l in faces.tolist():
   tri=(i,l,j)if flip else(i,j,l)
   m.indices(tuple(k+t for t in tri),ma,tone,age,[local[t]for t in tri]if wet else None)
  if smoothing:smooth(m,a)
def rim(m,fn,g,d,depth,ma):
 for piece in polylist(g):
  for r in [piece.exterior,*piece.interiors]:
   pts=list(r.coords)[:-1]
   wavy(m,[[fn(u,v,w)for u,v in pts]for w in [depth,d]],ma,closed=True)
def piping(m,fn,path,d,r,ma,n=6,closed=True):
 pts=[fn(u,v,d)for u,v in path]
 m.pipe(pts,r,ma,n,closed=closed)
def panel(m,fn,bounds,openings,ma,flip=False,seal=.014,windows=GLASS,sill=0):
 contour=box(*bounds)
 skins=contour.difference(unary_union(openings))
 skin(m,fn,skins,sill,ma,flip,area=.0083)
 for hole in openings:
  q=hole.segmentize(.093)
  skin(m,fn,hole.buffer(.002,resolution=1),sill-.015,windows,flip,area=.0067)
  rim(m,fn,q,sill+.003,sill-.021,SEAL)
  piping(m,fn,list(q.exterior.coords)[:-1],sill,seal,SEAL)

def ring_x(m,x,y,z,section,ma,n=20,s=True,caps=False,reverse=False):
 rings=[[(x+d,y+r*cos(a),z+r*sin(a))for a in seq(0,tau,n)[:-1]]for d,r in section]
 if s:wavy(m,rings,ma,reverse=reverse,closed=True,cap=caps)
 else:m.shell(rings,ma,reverse=reverse,cap=caps)
def alloy(m,r,p,n):
 # Casting section, separate brake disc and caliper, with split polished arms
 # over a graphite barrel. Caps finish on the outboard side of each hub.
 ring_x(m,0,0,0,[(-p*.93,r*.989),(-p*.33,r*.993),(p*.61,r*.982),(p*.867,r*.956),(p*.941,r*.936)],ALL,30)
 ring_x(m,0,0,0,[(p*.94,r*.934),(p*.971,r*.903),(p*.959,r*.886),(p*.91,r*.848)],TIN,30)
 ring_x(m,0,0,0,[(p*.902,r*.842),(p*.594,r*.812),(-p*.87,r*.826),(-p*.92,r*.969)],TRIM,30,reverse=True)
 ring_x(m,0,0,0,[(-p*.794,r*.817),(p*.486,r*.802)],SHADOW,24,caps=True)
 ring_x(m,0,0,0,[(p*.498,r*.756),(p*.564,r*.74),(p*.591,r*.534)],'traffic_steel',24,caps=True)
 for rad in [.697,.605]:ring_x(m,0,0,0,[(p*.564,r*(rad+.004)),(p*.572,r*rad),(p*.564,r*(rad-.004))],TRIM,24)
 ring_x(m,0,0,0,[(p*.554,r*.368),(p*.942,r*.306),(p*1.026,r*.27)],ALL,16,caps=True)
 m.xyzbox((p*.436,-r*.799,-r*.228),(p*.744,-r*.548,r*.223),TRIM)
 def pos(a,q,t,h):return p*h,r*(q*cos(a)-t*sin(a)),r*(q*sin(a)+t*cos(a))
 for i in range(n):
  a=i*tau/n
  # Raised ribs branch to two feet before reaching the lip.
  for s in [-1,1]:

   rings=[]
   for q,t,w,h in [(.219,.021,.106,1.014),(.515,.038,.061,.972),(.856,.133,.063,.929),(.903,.156,.044,.897)]:
    t=s*t
    rings.append([pos(a,q,t+u*w,h-v)for u,v in [(-1,.219),(1,.219),(1,.074),(.743,0),(-.679,0),(-1,.074)]])
   wavy(m,rings,ALL,closed=True,cap=True)
   m.pipe([pos(a,q,s*t,h)for q,t,h in [(.266,.042,1.024),(.516,.044,.981),(.871,.136,.956)]],.0034,TIN,5)
  q=pos(a+.5*pi/n,.207,0,1.015)
  m.rod(q,shift(q,(.009,0,0)),.009,SHADOW,7)
  m.rod(shift(q,(.003,0,0)),shift(q,(.012,0,0)),.006,'traffic_steel',6)
 ring_x(m,0,0,0,[(p*.979,r*.19),(p*1.059,r*.163),(p*1.073,r*.121)],TRIM,14,caps=True)
 ring_x(m,0,0,0,[(p*1.056,r*.159),(p*1.067,r*.143),(p*1.056,r*.127)],TIN,14)
def hub(m,r,w,style):
 # The outside of the right-hand wheel is +X. Centre is the origin.
 p=w*.5;bus=style=='bus';cab=style=='cab';van=style=='van'
 metal=TIN if bus else ALL if not van else 'traffic_steel'
 rim=r*(.614 if bus else .638 if cab else .663)
 # Tread shoulder, rolled side wall and two raised moulding beads.
 ring_x(m,0,0,0,[(-p*.885,rim),(-p,r*.751),(-p,r*.921),(-p*.849,r*.981),(-p*.68,r),(-p*.31,r),(p*.31,r),(p*.68,r),(p*.849,r*.981),(p,r*.921),(p,r*.751),(p*.885,rim)],RUBBER,36)
 for d in [-.48,.0,.48]:
  q=p*d
  ring_x(m,0,0,0,[(q-.003,r+.00065),(q+.0035,r+.00065)],SHADOW,26,False)
 for rad in [.774,.903]:
  ring_x(m,0,0,0,[(p*.987,r*rad-.003),(p+.001,r*rad),(p*.982,r*rad+.0028)],RUBBER,36)
 if style in ('saloon','hatch'):
  alloy(m,rim,p,7 if style=='hatch'else 5)
  return
 ring_x(m,0,0,0,[(-p*.88,rim),(.697*p,rim),(.914*p,rim*.979),(.917*p,rim*.961)],metal,24,caps=True)
 ring_x(m,0,0,0,[(.921*p,rim*.938),(.864*p,rim*.873),(.804*p,rim*.791)],TRIM,25)
 ring_x(m,0,0,0,[(.926*p,rim*.969),(.938*p,rim*.836),(.943*p,rim*.738),(.962*p,rim*.619),(1.032*p,rim*.452),(1.06*p,rim*.114)],metal,24,caps=True)
 n=10 if bus else 8 if cab else 15 if van else 6
 for i in range(n):
  a=(i+.5)*tau/n
  def loc(radius,angle,x):return (x,radius*cos(angle),radius*sin(angle))
  u=rim*.788
  if cab:
   slit=[loc(u,q,p*.953)for q in seq(a-.186,a+.186,5)]
   m.pipe(slit,.011,SHADOW,6)
  else:
   m.rod(loc(u,a,p*.927),loc(u,a,p*.965),rim*(.098 if bus else .089),SHADOW,8)
  if not cab and (not van or i%3==0):
   q=loc(rim*.402,a,p*1.04)
   m.rod(q,shift(q,(.018,0,0)),rim*.057,'traffic_steel',6)
   if bus:m.rod(shift(q,(.01,0,0)),shift(q,(.023,0,0)),.009,TRIM,6)
 if van:
  ring_x(m,0,0,0,[(p*.947,rim*.597),(p*1.034,rim*.548),(p*1.091,rim*.371),(p*1.114,rim*.218)],TRIM,20,caps=True)
  ring_x(m,0,0,0,[(p*.943,rim*.934),(p*.982,rim*.918),(p*.964,rim*.882)],ALL,28)
 elif cab:
  ring_x(m,0,0,0,[(p*.986,rim*.633),(p*1.043,rim*.568),(p*1.081,rim*.502),(p*1.119,rim*.341),(p*1.127,rim*.118)],ALL,24,caps=True)
  ring_x(m,0,0,0,[(p*1.047,rim*.561),(p*1.082,rim*.546),(p*1.093,rim*.519)],TIN,24)
 else:
  ring_x(m,0,0,0,[(p*1.017,rim*.265),(p*1.106,rim*.221),(p*1.104,rim*.067)],TRIM,14,caps=True)
def plate(f,x,z,d,s,front=False,w=.541,h=.115):
 f.poly(rounded(x,z,w+.036,h+.034,.018),d-.027,d,TRIM)
 f.poly(rounded(x,z,w,h,.012),d-.002,d+.007,WHITE if front else YEL)
 f.sign(s,x,d+.01,z+.002,w*.878,h*.658,DARK,font='sans',extrude=.0016,tracking=1.09)
 for u in [-.431,.431]:disc(f,x+w*u,z-h*.147,d+.012,.004,TRIM,.006,5)
def lamps(out,path,front,y,z,width,power):
 # Dip the reflecting surface towards the road. Colour temperatures are
 # approximate. Deliberately restrained in an overcast daytime exposure.
 s=1 if front else -1
 tint=[1.,.693,.389]if front else[1.,.058,.019]
 for side in (1,-1):
  x=side*width
  at=(x,y+s*.087,z)
  aim=(x+side*.117,y+s*2.68,z-(.724 if front else 1.15))
  out.light(path,'Dipped beam'if front else'Brake glow',at,tint,power,.041,aim,(.141,.074))
def glass_light(f,x,z,d,r,ma=HEAD):
 disc(f,x,z,d,r,TRIM,.042,21)
 disc(f,x,z,d+.005,r*.924,TIN,.016,21)
 disc(f,x,z,d+.011,r*.803,'traffic_reflector',.018,18)
 disc(f,x,z,d+.016,r*.655,ma,.01,18)
 disc(f,x,z,d+.024,r*.372,'traffic_hot'if ma==HEAD else ma,.013,15)
 f.tube(arc(x,z,.766*r,16,0,tau),d+.019,r*.057,ALL,5,closed=True)
def upholstery(m,x,y,z,w=.493,ma=FABRIC,bus=False):
 # Seat pad and sloped backrest each have a rolled shoulder.
 h=.696 if bus else .658
 def body(loops,material):
  rings=[]
  for v,dx,dy,c in loops:
   plan=orient(rounded(x,y+c,dx,dy,.047),1)
   rings.append([(*p,z+v)for p in list(plan.exterior.coords)[:-1]])
  wavy(m,rings,material,closed=True,cap=True)
 body([(0,w*.89,.379,0),(.049,w,.431,0),(.144,w,.45,.008),(.167,w*.947,.418,.013)],ma)
 body([(.127,w*.943,.109,-.174),(.297,w,.137,-.221),(h-.047,w*.916,.113,-.269),(h,w*.766,.092,-.277)],ma)
 if bus:
  m.pipe([(x-w*.35,y-.281,z+h-.084),(x-w*.314,y-.281,z+h+.042),(x+w*.314,y-.281,z+h+.042),(x+w*.35,y-.281,z+h-.084)],.016,ALL,6)
 else:
  for s in [-1,1]:m.cyl((x+s*.065,y-.265),z+h-.023,z+h+.121,.009,TIN,6)
  body([(h+.047,.243,.094,-.257),(h+.083,.274,.121,-.258),(h+.19,.268,.111,-.274),(h+.227,.207,.087,-.274)],ma)
def steering(m,x,y,z,r=.19):
 m.pipe([(x+r*cos(a),y+.51*r*sin(a),z+.86*r*sin(a))for a in seq(0,tau,22)[:-1]],.017,PLASTIC,7,closed=True)
 m.rod((x,y+.227,z-.146),(x,y,z),.031,PLASTIC,8,r2=.053)
 m.rod((x,y+.014,z-.022),(x,y-.039,z+.021),.062,SHADOW,9)
 for a in [0,pi,pi*1.5]:
  m.rod((x,y,z),(x+r*cos(a),y+.51*r*sin(a),z+.86*r*sin(a)),.034,PLASTIC,6,r2=.017)
def screen_wipers(m,fn,w,z,d,front=True):
 for k in [-1,1]if front else [1]:
  x=k*.41*w if front else .133*w
  u=x-(.564 if front else .513)*w
  if k<0:u=x+.541*w
  a=fn(x,z,d);b=fn((u+x)*.5,z+.06,d+.007)
  m.rod(a,b,.009,SEAL,6)
  m.pipe([fn(t,z+.067+.008*cos(t*3.49),d+.009)for t in seq(u-.029,x+.029,6)],.009,PLASTIC,6)
  m.rod(fn(x,z,d-.056),fn(x,z,d+.015),.013,TRIM,7)
class Fleet:
 def __init__(self,out):
  self.out=out;self.tokens=set()
 def component(self,path,title,token,fn,origin=(0,0,0),bevel=0):
  key='Traffic · '+token
  if key in self.tokens:self.out.repeat(path,title,key,origin)
  else:
   with self.out.begin(path,title,bevel,origin=origin,prototype=key)as m:fn(m)
   self.tokens.add(key)
 def wheels(self,path,car,style):
  m=car.model;r=m.radius
  key='Traffic · '+style+' wheel'
  for i,y in enumerate([0,m.wheelbase]):
   for side in [1,-1]:
    twin=style=='bus' and not i
    x=.5*side*(m.fronttrack if i else m.track+(m.tyre+.003 if twin else 0))
    title='Wheel '+('F'if i else'R')+('R'if side==1 else'L')+'  ·  '+style
    height=r+car.suspension(x,y)
    if key not in self.tokens:
     with self.out.begin(path,title,origin=(x,y,height),prototype=key)as j:
      hub(j,r,m.tyre,style)
      j.v=[(x+u,y+v,height+h)for u,v,h in j.v]
     self.tokens.add(key)
    else:self.out.repeat(path,title,key,(x,y,height),0 if side==1 else pi)
    if twin:
     x2=x-side*(m.tyre+.003)
     self.out.repeat(path,title+' inner',key,(x2,y,r+car.suspension(x2,y)),0 if side==1 else pi)

def headlamp(m,fn,outline,reverse,lenses,bar=None,edge=None):
 # Coordinate controls follow the wrap-around of the wing. The reflector body,
 # projector barrels, perimeter gasket and clear face share the same scan line.
 panel=Polygon(outline)
 q=panel.segmentize(.032)
 rim(m,fn,q,.003,-.048,SEAL)
 skin(m,fn,q,.002,TRIM,reverse,.0011)
 piping(m,fn,list(q.exterior.coords)[:-1],.004,.007,SEAL)
 inset=panel.buffer(-.013,resolution=2)
 skin(m,fn,inset,.006,ALL,reverse,.001)
 for x,z,rx,ry,lit in lenses:
  ring=[(x+rx*cos(a),z+ry*sin(a))for a in seq(0,tau,18)[:-1]]
  shape=Polygon(ring)
  skin(m,fn,shape,.009,SEAL,reverse,area=0)
  for k,d,ma in [(.905,.011,TIN),(.796,.013,'traffic_reflector'),(.667,.015,HEAD if lit else ALL),(.4,.017,'traffic_hot'if lit else'traffic_reflector')]:
   circle=affinity.scale(shape,k,k,origin=(x,z))
   skin(m,fn,circle,d,ma,reverse,area=0)
  piping(m,fn,ring,.012,.004,TRIM,5)
 if bar:m.pipe([fn(x,z,.014)for x,z in bar],.008,AMBER,6)
 if edge:m.pipe([fn(x,z,.019)for x,z in edge],.007,'traffic_reflector',6)
 skin(m,fn,inset,.024,GLASS,reverse,.0011)
