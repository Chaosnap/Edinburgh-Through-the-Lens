"""Ridge and furrow roof of Waverley Station.

The LiDAR ridges follow straight lines in a slightly rotated grid, on an
11.414 m module. Intersect each bay with the surveyed outline, excluding
the ramps, central building and the North Bridge piers. Roof sheets and
their framing, cleats, gutters and louvres are all independent geometry.
"""
from station_lib import *
from station_ramps import NORTH,SOUTH,SLOPES,FLOOR
from shapely import intersects_xy
from shapely.prepared import prep
R=Wall(None,(-13.613,0),(-14.492,100.))
PITCH=11.414
HALF=PITCH*.5
FALL=2.093
WIDTH=.929
STEP=HALF/4
AL='station_aluminium'
STEEL='station_spandrel'
CLIP='station_purlin'
PEARL='station_pearl'
def ridge(i):return -PITCH*i
def valley(i):return -PITCH*(i+.5)
def eaves(u,d):
 return 60.249+.00187*(89.-u)+.00034*(-146.-d)
def top(u,d,i):
 return eaves(u,d)+FALL*(1.-abs(d-ridge(i))/HALF)
def skylight():
 def local(g):return Polygon([R.local(p)for p in g.exterior.coords])
 def envelope(ys):
  return Polygon([R.local((x,y+skew*(x-origin)))for x,y,skew,origin in ys])
 g=local(buildings[-240040][0]).intersection(box(20,-319.85,150,9))
 from station_bounds import LIFT_CUT
 g=g.difference(local(buildings[225997712][0])).difference(local(LIFT_CUT))
 for r in SLOPES:
  f=r.f
  a=r.half+1.124
  p=[R.local(f.at(x,d))for x,d in [(-2,-a),(r.opening,-a),(r.opening,a),(-2,a)]]
  # Align with the first service trench so there is headroom above the crest of the portal.
  for i in (1,2):p[i]=(p[i][0],valley(7))
  g=g.difference(Polygon(p))
 # The two piers at the north and south edges stand clear of the old gutters.
 for y,Y in [(19.,34.36),(136.985,146.)]:
  p=[(x,b,.02085,-217.78)for x,b in [(-217.671,y),(-190.99,y),(-190.99,Y),(-217.671,Y)]]
  g=g.difference(envelope(p))
 return g.simplify(.024,preserve_topology=True)
def chunks(g,u0,u1,d):
 if g.is_empty:return
 for piece in get_parts(g.intersection(LineString([(u0,d),(u1,d)]))):
  if piece.geom_type=='LineString' and piece.length>.002:
   yield piece.bounds[0],piece.bounds[2]
def lines(g,u):
 for p in get_parts(g.intersection(LineString([(u,-340),(u,6)]))):
  if p.geom_type=='LineString'and p.length>.002:yield p.bounds[1],p.bounds[3]
def strip(m,a,b,za,zb,w,h,ma,t=.95,dz=0,c=.12):
 # Rolled rectangular section with a level crossfall and a sloping spine.
 if dist(a,b)<.003:return
 f=m.wall(a,b)
 m.shell([[f.pos(u,d,z+dz+y)for d,y in [(-w/2,-h/2),(-w/2,h/2),(w/2,h/2),(w/2,-h/2)]]for u,z in [(0,za),(f.L,zb)]],ma,t,c)
def panels(m,f,g,i):
 rng0=rng('glass',i)
 c=ridge(i)
 b=prep(g)
 z=lambda u,d:top(u,d,i)
 # Form the perimeter of every panel, including trapezoidal cut panels on the skew ends.
 mn,mx=g.bounds[0],g.bounds[2]
 start=floor((mn-34.748)/WIDTH)*WIDTH+34.748
 stop=mx+.983
 for k in range(-4,4):
  d=c+k*STEP;e=d+STEP
  for u in np.arange(start,stop,WIDTH):
   u=float(u)
   q=box(u,d,u+WIDTH,e)
   if not b.intersects(q):continue
   t=rng0.uniform(.873,1.047)
   if b.contains(q):
    pts=[f.pos(x,y,z(x,y))for x,y in [(u,d),(u,e),(u+WIDTH,e),(u+WIDTH,d)]]
    m.face(pts,'station_skylight',t,.036)
   else:
    for a in polylist(g.intersection(q)):
     pts=[f.pos(x,y,z(x,y))for x,y in list(a.exterior.coords[:-1])[::-1]]
     if len(pts)>6:
      v,fs=triangulate(a)
      for face in fs:m.face([f.pos(*v[j],z(*v[j]))for j in face[::-1]],'station_skylight',t,.066)
     elif len(pts)>2:m.face(pts,'station_skylight',t,.078)
def frames(m,g,i):
 f=R.swap(m)
 c=ridge(i)
 z=lambda u,d:top(u,d,i)
 start=floor((g.bounds[0]-34.748)/WIDTH)
 stop=ceil((g.bounds[2]-34.748)/WIDTH)
 for j in range(start,stop+1):
  u=34.748+WIDTH*j
  for d,e in lines(g,u):
   for a,b in [(d,min(c,e)),(max(c,d),e)]:
    if b<=a+.03:continue
    strip(m,f.at(u,a),f.at(u,b),z(u,a),z(u,b),.049,.087,AL,.967,-.013)
    if j%3==2:
     strip(m,f.at(u,a),f.at(u,b),z(u,a),z(u,b),.083,.137,CLIP,.89,-.117)
 # Valley gutters belong to the next panel. Put the two longitudinal
 # purlins of each quarter under the glass, and wet cover strips above it.
 for k in range(-4,4):
  d=c+k*STEP
  for a,b in chunks(g,19,151,d+(.001 if k==-4 else .0)):
   if b<a+.011:continue
   p=f.at(a,d);q=f.at(b,d)
   h=z(a,d);j=z(b,d)
   if k==-4:
    strip(m,p,q,h,j,.648,.152,STEEL,.877,-.098)
    for s in (-.294,.294):
     strip(m,f.at(a,d+s),f.at(b,d+s),h,j,.056,.253,AL,.922,.028)
     strip(m,f.at(a,d+s),f.at(b,d+s),h,j,.087,.045,AL,.978,.159)
    strip(m,p,q,h,j,.481,.034,'station_zinc',.772,-.022)
   elif k==0:
    strip(m,p,q,h,j,.287,.076,AL,.967,.057)
    strip(m,p,q,h,j,.088,.122,AL,.946,.128)
    strip(m,p,q,h,j,.127,.207,CLIP,.917,-.138)
    for u in np.arange(a+.313,b-.114,2*WIDTH):
     f.block(u-.037,u+.036,z(u,d)+.102,z(u,d)+.24,d-.108,d+.107,AL)
   else:
    strip(m,p,q,h,j,.06,.081,AL,.947,.031)
    strip(m,p,q,h,j,.085,.121,CLIP,.887,-.071)
    if i<10 and abs(k)==2:
     for u in np.arange(a+.259,b-.183,2*WIDTH):
      f.block(u-.049,u+.048,z(u,d)-.051,z(u,d)+.077,d-.063,d+.061,STEEL)
def edge(m,i,a,b):
 u,d=a;v,e=b
 f=m.wall(R.at(*a),R.at(*b))
 if f.L<.025:return
 h=top(u,d,i);j=top(v,e,i)
 # Ventilation louvres in the triangular ends. A solid behind remains dark from the exterior.
 # On the long near-vertical side edges the rising cassette meets a standing seam flashing.
 lo=59.686;cap=60.221
 f.block(0,f.L,lo,cap,-.096,.094,CLIP,.933,.177)
 f.block(0,f.L,lo-.068,lo+.036,-.019,.145,AL,.89,.161)
 f.block(0,f.L,cap-.07,cap+.04,-.103,.142,AL)
 if max(h,j)>cap+.061:
  f.extrusion([(0,cap-.092),(f.L,cap-.092),(f.L,j),(0,h)],-.078,.012,'station_rail',.647,.148)
  if abs(e-d)>.746*abs(v-u):
   z=cap+.056
   while z<max(h,j)+.074:
    t=(z-j)/(h-j)if abs(h-j)>.01 else -1
    t=max(0,min(1,t))
    l=0 if h>=j else f.L*(1-t)
    r=f.L*(1-t) if h>=j else f.L
    if r>l+.079:
     f.section(l,r,[(.014,z-.002),(.014,z+.041),(.126,z-.001),(.126,z-.046)],AL,.968,.124)
    z+=.153
  else:
   f.extrusion([(0,cap-.012),(f.L,cap-.012),(f.L,j),(0,h)],.021,.065,AL,.831,.241)
 strip(m,f.a,f.b,h,j,.145,.122,AL,dz=.046)
 n=max(1,round(f.L/1.47))
 for k in range(n):
  x=f.L*k/n
  f.block(x-.036,x+.037,lo+.024,max(h+(j-h)*x/f.L,cap)+.077,-.071,.132,AL)
 # A narrow refuge for maintenance workers, guard rail and little bracket castings.
 outside=(abs(e-d)>.765*abs(v-u)and i<8 and 56.1<(u+v)*.5<120.86)
 if outside:
  f.block(-.026,f.L+.026,lo-.128,lo-.058,.029,.711,'station_spandrel',.863,.164)
  for h0 in [.127,.596,1.12]:
   f.rod((-.051,.676,lo+h0),(f.L+.051,.676,lo+h0),.023,AL,5)
  for k in range(n+1):
   x=f.L*k/n
   f.block(x-.026,x+.026,lo-.13,lo+1.125,.655,.698,AL)
   f.rod((x,-.016,lo-.549),(x,.681,lo-.116),.044,'station_purlin',5,square=True)
def trim(m,s,i):
 for polygon in polylist(s):
  for ring in [polygon.exterior,*polygon.interiors]:
   pts=list(ring.coords)
   # Polygons are CCW in (u, d), CW in the project; reverse them to put flashings outside.
   for a,b in zip(pts[1:],pts):
    if abs(a[1]-b[1])<1e-4 and any(abs(a[1]-x)<.003 for x in [valley(i-1),valley(i)]):continue
    if (a[1]-ridge(i))*(b[1]-ridge(i))<0:
     q=lerp(a,b,(ridge(i)-a[1])/(b[1]-a[1]))
     edge(m,i,a,q);edge(m,i,q,b)
    else:edge(m,i,a,b)
def covering(out,path,g):
 for i in range(29):
  s=g.intersection(box(19,valley(i),151,valley(i-1)))
  if s.is_empty:continue
  with out.begin(path,'Ridge %02d  ·  laminated glazing'%(i+1))as m:panels(m,R.swap(m),s,i)
  with out.begin(path,'Ridge %02d  ·  ribs, valleys and eaves'%(i+1))as m:
   frames(m,s,i)
   trim(m,s,i)
def main(out):
 p=out.group(PATH+' / Station roof','Geodetic ridge and furrow roof. The sloping cassettes follow the ridge lines in the surface model, with the railway hall and approach roads cut out of the plan.',OSM='relation 240040',HES='LB30270')
 g=skylight()
 covering(out,p+' / Wet glazing',g)
