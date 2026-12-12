"""Longitudinal body lofts and window openings for right-hand-drive cars.
The roof, scuttle, corner returns, seals and curved glazing share one parameterisation.
"""
from traffic_core import *
from scipy.interpolate import PchipInterpolator
def profile(data):
 fn=PchipInterpolator(*np.asarray(data).T)
 return lambda x:float(fn(x))
def parts(wheel,radius,z):
 low=wheel-radius;high=wheel+radius
 return [low-.012]+[wheel+radius*cos(a) for a in seq(pi,0,15)]+[high+.012]
class Lower:
 def __init__(self,model,widths,heights,waist,lip=.392,zax=.331,cap=.026,opening=(-.424,2.271)):
  self.M=model;self.width=profile(widths);self.height=profile(heights)
  self.back=widths[0][0];self.front=widths[-1][0];self.lip=lip;self.ax=zax;self.cap=cap
  self.waist=waist;self.opening=opening
  self.samples=sorted(set([u for u,w in widths]+[u for u,w in heights]+parts(0,lip,zax)+parts(model.wheelbase,lip,zax)+seq(.48,model.wheelbase-.489,8)+list(opening)))
 def floor(self,y):
  low=.211+.04*max(0,min(1,abs(y-self.M.wheelbase*.5)-self.M.wheelbase*.5))
  dist=min(abs(y),abs(y-self.M.wheelbase))
  if dist>self.lip+.000001:return low
  return self.ax+max(0.,self.lip**2-dist**2)**.5
 def outer(self,y,z):
  k=min(1,max(0,(self.height(y)-z)/(self.waist-.194)))
  return self.width(y)-.052*(1-k)**4-.069*k**4+.004*sin(1.4*y)
 def outside(self,s,y,z,d=0):
  return s*(self.outer(y,z)+d),y,z
 def crown(self,x,y):
  w=self.outer(y,self.height(y))
  return self.height(y)+.03*(1-(x/w)**2)
 def stations(self,y,w):return seq(-1,1,14)
 def build(self,m,ma):
  # The lower surface stops at each wheel opening, leaving real wheel wells.
  faces=self.samples
  for s in [1,-1]:
   rows=[]
   for y in faces:
    if y<self.back or y>self.front:continue
    hi=self.height(y);lo=self.floor(y)
    levels=[lo+(hi-lo)*t for t in (0,.077,.293,.678,.869,.947,.983,1)]
    rows.append([self.outside(s,y,z)for z in levels])
   wavy(m,rows,ma,reverse=s==1)
   # Recessed inner wing and two rolled beads following the cut-out.
   for u in [0.,self.M.wheelbase]:
    points=[(y,self.floor(y))for y in parts(u,self.lip,self.ax)]
    rim=[self.outside(s,y,z)for y,z in points]
    ind=[(s*(.5*self.M.track-.154),y,z)for y,z in points]
    wavy(m,[rim,ind],SHADOW)
    m.pipe(rim,.012,ma,7)
    m.pipe([self.outside(s,y,z+.027,.003)for y,z in points],.006,ma,6)
    m.pipe([self.outside(s,y,z,-.013)for y,z in points],.009,SEAL,6)
    t=m.wall((s*(.5*self.M.track-.184),u),(s*(.5*self.M.track-.184),u+1))
    t.extrusion([(y-u,z)for y,z in reversed(points)],-.013,.011,SHADOW)
    m.xyzbox((s*.573-.116,u-.129,.197),(s*.573+.116,u+.129,.373),SHADOW)
   y1=self.lip+.039;y2=self.M.wheelbase-self.lip-.038
   x=s*(self.M.width*.5-.063)
   m.xyzbox((x-.043,y1,.187),(x+.043,y2,.251),TRIM)
  # Front and rear face skins meet both side lofts. Centre crowns and sill lines
  # are rounded, leaving a dark recess behind the grilles and number plates.
  for y in [self.back,self.front]:
   h=self.height(y);lo=self.floor(y)
   W=self.outer(y,h)
   rows=[]
   for k in (0,.077,.293,.678,.869,.947,.983,1):
    z=lo+(h-lo)*k
    w=self.outer(y,z)
    rows.append([(w*u,y+(-1 if y<0 else 1)*self.cap*(1-u*u),z+.03*(1-u*u)*k) for u in self.stations(y,W)])
   wavy(m,rows,ma,reverse=y>0)
  # Weld successive longitudinal sections so clear-coat reflections flow
  # continuously over the crown, even under raking light from a side street.
  faces=[y for y in faces if self.back<=y<=self.front]
  for start,end in [(self.back,self.opening[0]),(self.opening[1],self.front)]:
   pts=[]
   for y in faces:
    if not start<=y<=end:continue
    f=self.outer(y,self.height(y))
    pts.append([(d*f,y+self.cap*(1-d*d)*(-1 if y<0 else 1)if y==self.back or y==self.front else y,self.crown(d*f,y))for d in self.stations(y,f)])
   if len(pts)>1:wavy(m,pts,ma)
  for s in [1,-1]:
   pts=[]
   for y in faces:
    if self.opening[0]<=y<=self.opening[1]:
     outer=self.outer(y,self.height(y))
     pts.append([(s*d,y,self.crown(d,y))for d in (outer-.186,outer-.066,outer)])
   if len(pts)>1:wavy(m,pts,ma,reverse=s<0)
  m.xyzbox((-.593,self.back+.119,.167),(.593,self.front-.137,.321),SHADOW)
  m.xyzbox((-.795,.432,.198),(.795,self.M.wheelbase-.432,.372),SHADOW)
 def seams(self,m,cuts,belt):
  for s in [-1,1]:
   for y in cuts:
    pts=[self.outside(s,y,z,.003)for z in seq(self.floor(y)+.011,self.height(y)-.006,13)]
    m.pipe(pts,.0047,SEAL,5)
   m.pipe([self.outside(s,y,belt,.003)for y in self.samples if self.back<y<self.front],.007,TRIM,6)
 def handle(self,m,s,y,z):
  t=m.wall((s*self.outer(y,z),y),(s*self.outer(y,z),y+s))
  t.poly(rounded(0,z,.193,.061,.025),-.018,.014,SEAL)
  t.poly(rounded(0,z+.004,.177,.039,.017),.011,.038,TRIM)
  t.rod((-.054,.043,z+.006),(.052,.043,z+.006),.008,TIN,6)
  disc(t,-.071,z,.042,.0087,ALL,.012,8)
class Cabin:
 def __init__(self,H,width,rear,nose,sag=.02,r=.129,rr=.17,rf=.17,peak=.093):
  self.H=H;self.width=width;self.rear=rear;self.nose=nose;self.sag=sag
  self.r=r;self.rr=rr;self.rf=rf;self.peak=peak
  self.L=nose(0)-rear(0)-rr-rf
  self.B=width(0)-r
 def v(self,z):return z/self.H
 def line(self,f,z):
  t=self.v(z)
  return self.nose(t) if f else self.rear(t)
 def side(self,u,z,d,s=1):
  t=self.v(z);k=u/self.L
  l=self.rear(t)+self.rr;h=self.nose(t)-self.rf
  return s*(self.width(t)+d+self.sag*.39*sin(pi*k)),l*(1-k)+h*k,z
 def screen(self,u,z,d,front=False):
  t=self.v(z);k=u/self.B;val=self.line(front,z)
  x=k*(self.width(t)-self.r);y=val+(1 if front else -1)*(self.sag*(1-k*k)+d)
  return x,y,z
 def corner(self,a,z,front=True,s=1):
  t=self.v(z);W=self.width(t)-self.r;b=self.line(front,z)
  y=b+(self.rf if front else -self.rr)*(sin(a)-1)
  return s*(W+self.r*cos(a)),y,z
 def outline(self,z):
  # Counter-clockwise plan, beginning at the offside rear corner.
  a=[self.side(u,z,0)for u in seq(0,self.L,7)[:-1]]
  b=[self.corner(v,z,True)for v in seq(0,pi/2,5)[:-1]]
  c=[self.screen(u,z,0,True)for u in seq(self.B,-self.B,12)[:-1]]
  d=[self.corner(v,z,True,-1)for v in seq(pi/2,0,5)[:-1]]
  e=[self.side(u,z,0,-1)for u in seq(self.L,0,7)[:-1]]
  f=[self.corner(v,z,False,-1)for v in seq(0,pi/2,5)[:-1]]
  g=[self.screen(u,z,0,False)for u in seq(-self.B,self.B,12)[:-1]]
  h=[self.corner(v,z,False)for v in seq(pi/2,0,5)[:-1]]
  return a+b+c+d+e+f+g+h
 def body(self,m,base,ma,side_holes,rear_holes,front_holes,glass=GLASS,accent=None):
  H=self.H;X=self.B
  for s in [1,-1]:
   for front in [False,True]:
    grid(m,lambda a,z,d:self.corner(a,z,front,s),seq(0,pi*.5,6),seq(0,H,12),ma,reverse=(s==1)==(not front))
   panel(m,lambda u,z,d:self.side(u,z,d,s),(0,0,self.L,H),side_holes,ma,s<0,.015,glass)
  for f in [False,True]:
   panel(m,lambda u,z,d:self.screen(u,z,d,f),(-X,0,X,H),front_holes if f else rear_holes,ma,f,.017,'traffic_windscreen'if f else'traffic_backlight')
   if not f and rear_holes:
    # Fine copper traces for the rear demister. Follow the inside of the
    # swept glass and stop before its rounded corners.
    u,v,w,h=rear_holes[0].bounds
    for z in seq(v+.064,h-.068,8):
     grid(m,lambda a,b,d:self.screen(a,b,d),seq(u+.051,w-.051,11),[z,z+.00135],'traffic_copper',-.017)
  low=self.outline(0)
  wavy(m,[[(x,y,z-.064)for x,y,z in low],low],ma,closed=True)
  roof=self.outline(H);c=centroid(roof)
  rows=[]
  for w,l,h in [(1,1,0),(.982,.993,.28),(.949,.977,.47),(.897,.956,.652),(.763,.89,.791),(.533,.722,.93),(.191,.312,.991)]:
   rows.append([(x*w,c[1]+(y-c[1])*l,z+h*self.peak)for x,y,z in roof])
  wavy(m,rows,accent or ma,closed=True)
  m.face(rows[-1],accent or ma)
  m.v=[(x,y,z+base)for x,y,z in m.v]
 def uv(self,y,z):
  t=self.v(z)
  a=self.rear(t)+self.rr;b=self.nose(t)-self.rf
  return (y-a)*self.L/(b-a),z
 def aperture(self,pts,r=.036):
  return Polygon([self.uv(y,z)for y,z in pts]).buffer(-r,resolution=4).buffer(r,resolution=4)
 def trim(self,m,base,cuts):
  for s in [1,-1]:
   for u in cuts:m.pipe([shift(self.side(u,z,.002,s),(0,0,base))for z in seq(0,self.H-.034,10)],.0051,TRIM,6)
   m.pipe([shift(self.side(u,.006,.004,s),(0,0,base))for u in seq(0,self.L,12)],.009,SEAL,7)
   m.pipe([shift(self.side(u,self.H-.004,.004,s),(0,0,base))for u in seq(0,self.L,12)],.009,TRIM,7)
 def wipes(self,m,base):
  for front in [True,False]:
   screen_wipers(m,lambda u,z,d:shift(self.screen(u,z,d,front),(0,0,base)),self.B*1.24,.054,.027,front)
