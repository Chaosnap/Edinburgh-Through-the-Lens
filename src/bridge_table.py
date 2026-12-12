"""The former parcels-office crossing. A granite-paved carriageway raised to
the two footways. Every chamfered sett follows the camber and end ramps.
"""
from craft import *
from earthworks import kerb,walk,grade,deckcurb
START=69.70;END=108.70;RAMP=1.48
def nose(y):
 t=min(1,max(0,min((y-START+RAMP)/RAMP,(END+RAMP-y)/RAMP)))
 return t*t*(3.-2*t)
def driving(x,y):
 k=nose(y)
 if not k:return grade(x,y)
 return grade(x,y)+k*(.135+.0017*cos(y*1.85)+.0013*cos(.82*y+4*x))
def rib(m,corners,fn,ma,t,w,n=.0056,z=0):
 # Offset each edge so the crown of each stone meets the rainwater independently.
 x=sum(p[0]for p in corners)/4;y=sum(p[1]for p in corners)/4
 low=[];throat=[];high=[]
 for a,b in corners:
  h=fn(a,b)+z
  low.append((a,b,h-.039))
  throat.append((a,b,h-.004))
  high.append((a+(n if a<x else -n),b+(n if b<y else -n),h))
 m.shell([low,throat,high],ma,t,w)
def granite(out,path):
 area=out.group(path+' / Raised table','Flush apron in front of the old Parcels Office. Separate setts, channels, kerbs and transition ramps.')
 with out.begin(area,'Granite crossing  ·  hidden bedding')as m,out.begin(area,'Granite crossing  ·  sett courses')as paving,out.begin(area,'Granite crossing  ·  scuppers')as j:
  R=rng('setts',69.7)
  a=START-RAMP;b=END+RAMP
  # Dense points at the ramps hold the changing rise. A separate continuous
  # substrate prevents light leaks through the 4–7 mm joints.
  spans=[(a,START,10),(START,END,238),(END,b,10)]
  for n,(first,last,count) in enumerate(spans):
   Y=seq(first,last,count)
   for i,(y,Y2)in enumerate(zip(Y,Y[1:])):
    def lane(q,u,t):return kerb(q)+u*(kerb(q,1)-kerb(q))+t
    for k in range(9):
     def at(q,j):
      x=lane(q,j/9,0)
      return x,q,driving(x,q)-.008
     m.face([at(y,k),at(y,k+1),at(Y2,k+1),at(Y2,k)],'bridge_joint',.739,.31)
    left=kerb((y+Y2)*.5);right=kerb((y+Y2)*.5,1)
    width=right-left-.421
    ratio=round(width/(.316 if n==1 else .476))
    if i%2:weights=[.46]+[1.]*(ratio-1)+[.54]
    else:weights=[1.]*ratio
    weights=[v*R.uniform(.869,1.133)for v in weights];total=sum(weights)
    t=0.
    y0=y+.0027;y1=Y2-.0028
    def shape(y,t,dx):
     x0=kerb(y);x1=kerb(y,1)
     return (x0+.211+dx+(x1-x0-.422)*t/total,y)
    for k,delta in enumerate(weights):
     corners=[shape(y0,t,.0021),shape(y0,t+delta,-.0022),shape(y1,t+delta,-.0022),shape(y1,t,.0022)]
     color=R.uniform(.706,1.314)
     if n!=1:color*=.926
     tone=.084+.12*abs(cos(t*3.974))
     # The photograph shows a broad, rubbed pale threshold on the north
     # ramp, spanning the carriageway. Individual joints continue under it.
     pale=(n==0 and 1<=i<=7)
     rib(paving,corners,driving,'linestone' if pale else 'bridge_apron',color*(.946 if pale else 1.),tone,R.uniform(.0023,.0046),R.uniform(-.0017,.0022))
     t+=delta
    # Parallel dressed-channel pavers either side of the sett courses.
    for side in [0,1]:
     lo=.004 if side==0 else -.209;hi=.209 if side==0 else -.004
     corners=[(kerb(y0,side)+lo,y0),(kerb(y0,side)+hi,y0),(kerb(y1,side)+hi,y1),(kerb(y1,side)+lo,y1)]
     rib(j,corners,driving,'bridge_channel',R.uniform(.817,1.279),.242,.005,-.0021)
  # The matched edge stones sit on the same pavement bedding as the adjoining walk.
  for side in [0,1]:
   cuts=[START]+[y for y,l,r in deckcurb if START+.015<y<END-.015]+[END]
   for start,end in zip(cuts,cuts[1:]):
    l=0 if side else -.257;r=.257 if side else 0.
    h=seq(start,end,max(1,round((end-start)/.941)))
    for y,q in zip(h,h[1:]):
     y1=y+.003;y2=q-.003
     corners=[(kerb(y1,side)+l,y1),(kerb(y1,side)+r,y1),(kerb(y2,side)+r,y2),(kerb(y2,side)+l,y2)]
     rib(j,corners,walk,'bridge_sill',R.uniform(.821,1.262),.238,.011,.0048)
   for y in [71.333,77.963,103.22,106.04]:
    x=kerb(y,side)+(.103 if not side else -.103)
    h=driving(x,y)+.0038
    # Thin slotted channel casting, set flush into the pavement.
    ring=box(x-.093,y-.207,x+.093,y+.207)
    j.solid(ring,h-.036,h,'bridge_underlite')
    for yc in seq(y-.161,y+.161,11):j.xyzbox((x-.072,yc-.005,h),(x+.072,yc+.005,h+.0027),'bridge_pitch')
def cone_positions():
 # The staggered rows leave a legible path to both station ramps.
 for side in (0,1):
  for i,y in enumerate([70.76,76.022,81.236,86.668,91.962,97.343,102.604,107.865]):
   y+=.025*sin(i*6.84+side)
   d=(.457 if side else -.468)+.017*cos(i*9.45)
   x=kerb(y,side)+d
   yield side,i,(x,y,walk(x,y))
def cone(m,p,h,phase,tone):
 # A 24-meridian solid with two annular patches replacing sectors of the skin.
 # The return surfaces follow the cone exactly, forming one open, drilled sleeve.
 x,y,z=p
 lo=h*.624;hi=h-.043;mid=h*.781
 def radius(t):return .149-.031*(t-lo)/(hi-lo)
 profile=[(-.052,.203),(.032,.203),(.128,.189)]
 profile.extend((t,radius(t))for t in seq(lo,hi,4))
 profile.extend([(h-.018,.108),(h-.005,.093),(h,.078)])
 grid={}
 def point(a,t,r):
  m.v.append((x+cos(a)*r,y+sin(a)*r,z+t))
  return len(m.v)-1
 def node(i,j):
  i%=24
  if (i,j)not in grid:
   t,r=profile[j]
   grid[i,j]=point(phase+i*tau/24,t,r)
  return grid[i,j]
 granite='bridge_cone'
 m.indices(tuple(node(i,0)for i in reversed(range(24))),granite,tone,.67)
 m.indices(tuple(node(i,10)for i in range(24)),granite,tone,.091)
 start=len(m.f)
 for j,age in enumerate([.67,.53,.263,.21,.183,.183,.183,.184,.101,.091]):
  for i in range(24):
   if 3<=j<7 and i%12 in (0,1,10,11):continue
   m.indices((node(i,j),node(i+1,j),node(i+1,j+1),node(i,j+1)),granite,tone,age)
 # Angular distance and height on the unwrapped wall. Starting on the right
 # makes the point at index 8 on the reverse lip its exact counterpart.
 square=[(2,2),(2,3),(2,4),(1,4),(0,4),(-1,4),(-2,4),(-2,3),
         (-2,2),(-2,1),(-2,0),(-1,0),(0,0),(1,0),(2,0),(2,1)]
 def stitch(a,b,ma,t,w):
  for i in range(16):
   k=(i+1)%16
   m.indices((a[i],a[k],b[k],b[i]),ma,t,w)
 ends=[]
 for sector in [0,12]:
  axis=phase+sector*tau/24
  def ring(bore,advance,mix=0.):
   ids=[]
   for k,(i,j)in enumerate(square):
    # Intersect a circular hole with the sloping surface. Advance only
    # along the drill axis so the metal liner does not flare at either end.
    u=bore*cos(k*tau/16);t=mid+bore*sin(k*tau/16)
    r=radius(t)
    axial=sqrt(r*r-u*u)+advance
    angle=atan2(u,axial)
    if mix:
     angle=angle*(1-mix)+i*tau/24*mix
     t=t*(1-mix)+profile[j+3][0]*mix
     r=radius(t)
    else:r=hypot(axial,u)
    ids.append(point(axis+angle,t,r))
   return ids
  outer=[node(i+sector,j+3)for i,j in square]
  inter=ring(.0245,0,.484)
  cut=ring(.0245,0)
  stitch(outer,inter,granite,tone,.188)
  stitch(inter,cut,granite,tone*.964,.218)
  lip=ring(.0215,-.0016)
  stitch(cut,lip,granite,tone*.821,.361)
  collar=ring(.0207,.0013);bore=ring(.0166,.0011)
  inside=ring(.0166,-.009)
  stitch(lip,collar,'bridge_lead',.827,.319)
  stitch(collar,bore,'bridge_lead',.919,.213)
  stitch(bore,inside,'bridge_pitch',.804,.337)
  ends.append(inside)
 stitch(ends[0],[ends[1][(8-i)%16]for i in range(16)],'bridge_pitch',.742,.43)
 m.round.append((start,len(m.f)))
def bollards(out,path):
 group=out.group(path+' / Bollards','Staggered grey granite cones with dark through sockets by the former parcels office.')
 with out.begin(group,'Dressed granite  ·  bollards and sleeves')as m:
  R=rng('bridge bollards')
  for side,i,p in cone_positions():
   x,y,z=p
   h=.568+R.uniform(-.014,.019)
   tone=R.uniform(.731,1.059)
   cone(m,p,h,pi*.5+R.uniform(-.099,.089),tone)
   # Traces of gum, black salt and small lime repairs around the lower arris.
   for i in range(3):
    a=R.uniform(0,tau);r=R.uniform(.011,.033)
    u,v=xyplus((x,y),a,.197)
    m.cyl((u,v),z-.024,z+.004,r,'bridge_cone',7,tone*.714,.437)
def main(out,path):
 granite(out,path);bollards(out,path)
