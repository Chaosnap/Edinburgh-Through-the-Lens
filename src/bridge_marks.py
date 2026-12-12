"""Roadway lettering, lines and yield markings conformed to the road triangles.
No UV decals. The worn words are laid out with narrow, road-proportioned strokes.
"""
from craft import *
from shapely import STRtree
from shapely.affinity import rotate,translate,scale
from shapely.ops import unary_union
from earthworks import grade,walk,kerb
from shapely.geometry import MultiLineString
from functools import lru_cache
WHITE='bridge_mark'
YELLOW='bridge_stripe'
def stripmark(path,w=.105):
 return LineString(path).buffer(w*.5,cap_style=2,join_style=2,mitre_limit=2.5)
def dashes(path,mark,gap,w=.105,start=0,end=None):
 line=LineString(path);L=line.length if end is None else min(end,line.length)
 from shapely.ops import substring
 g=[]
 for q in np.arange(start,L,mark+gap):
  if L-q>.029:g.append(substring(line,q,min(q+mark,L)).buffer(w*.5,cap_style=2,join_style=2))
 return unary_union(g)
@lru_cache(None)
def surface_layout():
 # Conform the paint to the exact deck and junction triangulation. This is
 # preferable to simply offsetting grade() on the steep parts of the bridge.
 name=cache/'street.bin'
 tiles=[];planes=[]
 if not name.exists():return None
 with name.open('rb')as indata:
  while True:
   try:r=pickle.load(indata)
   except EOFError:break
   if r['kind']!='MESH' or not r['name'].startswith(('Tarmac','Setts  ·')):continue
   verts=r['verts'];loop=r['loops'];count=r['counts']
   ends=np.cumsum(count);begins=ends-count
   ids=begins[count==3]
   T=verts[loop[np.stack([ids,ids+1,ids+2],axis=1)]].astype(float)
   use=(T[:,:,0].min(axis=1)<31)&(T[:,:,0].max(axis=1)>-25)&(T[:,:,1].max(axis=1)>-46)&(T[:,:,1].min(axis=1)<199)
   T=T[use]
   N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])
   nz=N[:,2]>.00000001
   a=-N[nz,0]/N[nz,2];b=-N[nz,1]/N[nz,2]
   c=T[nz,0,2]-a*T[nz,0,0]-b*T[nz,0,1]
   tiles.extend(Polygon(t[:,:2]) for t in T[nz]);planes.extend(zip(a,b,c))
 return STRtree(tiles),tiles,planes
def stamp(m,g,ma=WHITE,lift=.00247,tone=1.,wear=.172):
 if g.is_empty:return
 query=surface_layout()
 if not query:
  m.surface(g,lambda x,y:grade(x,y)+.005,ma,tone,wear)
  return
 tree,tiles,planes=query
 for face in polylist(g.buffer(0)):
  for i in tree.query(face,predicate='intersects'):
   a,b,c=planes[i];piece=tiles[i].intersection(face)
   if piece.area<.000003:continue
   m.surface(piece,lambda x,y:a*x+b*y+c+lift,ma,tone,wear)
# Stroke coordinates are in tenths, longitudinal dimension doubled at placement.
glyph={
 'S':[[(9,17),(8,19),(3,19),(1,16),(1,13),(3,11),(7,9),(9,7),(9,4),(7,1),(3,1),(1,3)]],
 'L':[[(1,20),(1,1),(10,1)]],
 'O':[[(6,1),(3,1),(1,4),(1,16),(3,19),(7,19),(9,16),(9,4),(7,1),(6,1)]],
 'W':[[(1,20),(1.6,1.4),(3,1.4),(5,12),(7,1.4),(8.4,1.4),(9,20)]],
 'T':[[(.13,19),(9.87,19)],[(5,18.91),(5,0)]],
 'A':[[(.92,.05),(4.5,19),(5.5,19),(9.08,.05)],[(2.1,6.8),(7.94,6.8)]],
 'X':[[(1,.12),(9,19.88)],[(1,19.88),(9,.12)]],
 'I':[[(5,0),(5,20)]],
 'B':[[(1.05,1),(1.05,19),(6,19),(9,16),(9,13),(7,10),(1,10)],[(6,10),(9,7),(9,4),(6,1),(1,1)]],
 'U':[[(1,20),(1,4),(3,1),(7,1),(9,4),(9,20)]],
 'P':[[(1,0),(1,19),(6.5,19),(9,16),(9,12),(6.5,9),(1,9)]],
 'R':[[(1,0),(1,19),(6.5,19),(9,16),(9,12),(6.5,9),(1,9)],[(5,9),(9,.04)]],
 'K':[[(1,0),(1,20)],[(9,20),(1,8.8)],[(4,12),(9,0)]],
 'E':[[(10,1),(1,1),(1,19),(10,19)],[(1,10),(8,10)]],
 'F':[[(1,0),(1,19),(10,19)],[(1,10),(8.2,10)]],
 'H':[[(1,0),(1,20)],[(9,0),(9,20)],[(1,10),(9,10)]],
 'G':[[(9,15),(9,16),(7,19),(3,19),(1,16),(1,4),(3,1),(7,1),(9,4),(9,9),(5.8,9)]],
 'N':[[(1,0),(1,19),(2,19),(8,1),(9,1),(9,20)]],
 'D':[[(1,1),(1,19),(6,19),(9,16),(9,4),(6,1),(1,1)]],
 'Y':[[(1,20),(5,10),(9,20)],[(5,10),(5,0)]],
 '2':[[(1,15),(1,17),(3,19),(7,19),(9,17),(9,13),(1,2),(1,1),(10,1)]],
 'C':[[(9,15),(9,16),(7,19),(3,19),(1,16),(1,4),(3,1),(7,1),(9,4),(9,6)]],
 ' ':[]}
glyph['0']=glyph['O']
def word(s,x,y,width,height,ang=0,stroke=2.04):
 w=0;marks=[]
 for ch in s:
  if ch=='I':w-=2.68
  for line in glyph[ch]:
   marks.append(stripmark([(w+u,v)for u,v in line],stroke))
  w+=10.648 if ch=='I' else 12.491
  if ch=='I':w-=.96
 m=unary_union(marks);l,b,r,t=m.bounds
 m=translate(m,-(r+l)*.5,-(t+b)*.5)
 m=scale(m,width/(r-l),height/(t-b),origin=(0,0))
 if ang:m=rotate(m,ang,origin=(0,0),use_radians=True)
 return translate(m,x,y)
def course(points,y):
 return float(np.interp(y,*np.array(points).T))
def offset(a,b,k,delta=.22):
 # Curved lines in plan, parallel to the surveyed kerbs.
 r=seq(a,b,max(2,int(abs(a-b)/1.15)))
 return [(kerb(y,k)+(delta if k==0 else -delta),y)for y in r]
def yellow_lines(m,a,b,k,d=.123,single=False):
 for q in [d]if single else [d,d+.116]:
  stamp(m,stripmark(offset(a,b,k,q),.069),YELLOW,.00236,.921,.278)
def speed(m,x,y,a=0):
 p=Point(0,0).buffer(1.,resolution=23).difference(Point(0,0).buffer(.888,resolution=23))
 p=scale(p,1.19,1.918)
 p=unary_union([p,word('20',0.,0.,1.377,2.135)])
 stamp(m,translate(rotate(p,a,origin=(0,0),use_radians=True),x,y),tone=.919,wear=.191)
def rank(m,y0,y1,k,width,name,scheme=YELLOW):
 line=offset(y0,y1,k,width)
 s=1 if k==0 else -1
 stamp(m,dashes(line,.891,.625,.085),scheme,wear=.19)
 for y in [y0,y1]:
  x=kerb(y,k)
  stamp(m,stripmark([(x+s*.097,y),(x+s*width,y)],.079),scheme,wear=.224)
 for y in seq(y0+3.463,y1-3.408,max(1,round((y1-y0)/12))):
  x=kerb(y,k)+s*.687
  stamp(m,word(name,x,y,2.73 if len(name)<6 else 3.566,.535,-s*pi*.5,2.397),scheme,wear=.231)
def carriageway(out,root):
 path=out.group(root+' / Road paint','Parking bays and crossing legends laid directly along the surveyed road triangles. The road layout is reconstructed for the period of the photograph.')
 with out.begin(path,'Taxis, bus stances and centre lines')as m:
  north=[(2.77,-8.),(2.446,4.8),(1.938,14.86),(1.512,24.39),(.948,44.73),(.514,63.408),(.51,68.09)]
  south=[(.379,110.35),(.287,121.319),(.033,145.69),(.106,151.046)]
  stamp(m,dashes(north,3.054,2.797,.106,start=1.391),tone=.954,wear=.242)
  stamp(m,dashes(south,1.167,1.833,.095,start=.379),tone=.924,wear=.274)
  for y in [66.669,111.793]:
   sign=1 if y<80 else -1
   x=-1.215 if sign==1 else 2.046
   stamp(m,word('SLOW',x,y,2.119,1.806,0 if sign==1 else pi),tone=.949,wear=.343)
   a=y+.413*sign
   for i in [-1,1]:
    p=x+.416*i
    stamp(m,Polygon([(p-.246,a+.584*sign),(p+.246,a+.584*sign),(p,a+1.156*sign)]),tone=.893,wear=.288)
  for k,a,b in [(0,-24.48,-16.51),(1,-23.42,-16.42),(0,-12.08,22.439),(1,-12.09,11.479),(0,61.917,68.22),(1,61.44,68.22),(0,110.19,154.421),(1,110.18,113.659),(1,146.57,153.222)]:
   yellow_lines(m,a,b,k)
  speed(m,.633,9.054,.038)
  speed(m,4.929,8.891,pi+.031)
  rank(m,26.842,61.848,0,2.211,'TAXIS')
  rank(m,11.471,61.447,1,2.723,'BUS STOP')
  rank(m,113.792,146.451,1,2.699,'BUS STOP',WHITE)
  for a,b in [(11.64,61.41),(113.996,146.351)]:yellow_lines(m,a,b,1,d=.086,single=True)
  # Two narrow end gutters and the faded line through the sett panel.
  from bridge_table import driving,kerb as edge
  for y in np.arange(71.743,108.18,4.521):
   Y=min(y+1.701,108.51)
   for l,r in zip(seq(y,Y,7),seq(y,Y,7)[1:]):
    def x(q):return .528-.0037*(q-71.)
    m.face([(x(j)+k,j,driving(x(j)+k,j)+.0034)for k,j in [(-.042,l),(.042,l),(.042,r),(-.042,r)]],WHITE,.872,.391)
def round_arrow(cx,cy,r,ang,alpha=.972,ma=WHITE):
 # Clockwise road arrow skirts the central disc.
 arc1=arc(cx,cy,r,22,ang,ang-alpha)
 theta=ang-alpha
 ux=sin(theta);uy=-cos(theta);x,y=arc1[-1]
 head=Polygon([(x-.136*ux+.325*uy,y-.136*uy-.325*ux),(x+.734*ux,y+.734*uy),(x-.136*ux-.325*uy,y-.136*uy+.325*ux)])
 return unary_union([stripmark(arc1,.174),head])
def zebra_y(x):return 170.052-.1057*(x-1.505)
def zig(points,dir=.5):
 line=[]
 for i,(x,y) in enumerate(points):
  if not i:line.append((x,y));continue
  x0,y0=points[i-1]
  y1=y-(y-y0)*.176
  line.extend([(x+dir,y1),(x,y)])
 return line
def angled_cross(m,p,zebra,width=3.18):
 a,b=p
 line=LineString([a,b])
 direction=atan2(b[1]-a[1],b[0]-a[0])
 L=line.length
 for u in np.arange(.274,L,.959):
  q=line.interpolate(u)
  z=rotate(box(-.228,-width*.5,.228,width*.5),direction,use_radians=True)
  stamp(m,translate(z,q.x,q.y),tone=.974,wear=.227)
 for s in [-1,1]:
  for u in np.arange(.093,L,.509):
   pt=xyplus(line.interpolate(u).coords[0],direction+s*pi/2,width*.5+.204)
   stamp(m,translate(rotate(box(-.076,-.076,.076,.076),direction,use_radians=True),*pt),tone=.926,wear=.262)
def junction(out,root):
 path=root+' / Road paint'
 with out.begin(path,'Waverley  ·  Market  ·  mini-roundabout and zebra stripes')as m:
  cx=2.47;cy=181.103
  stamp(m,Point(cx,cy).buffer(1.253,resolution=38),tone=.891,wear=.245)
  for a in [pi*.633,pi*1.318,pi*1.953]:
   stamp(m,round_arrow(cx,cy,2.623,a,1.019),tone=.943,wear=.242)
  # Short give-way line on each approach and a painted lead to the Market arm.
  for a,b in [[(-3.697,175.378),(1.286,175.487)],[(7.689,178.394),(8.051,182.937)],[(-3.426,181.42),(-2.183,185.417)]]:
   stamp(m,dashes([a,b],.556,.304,.179),tone=.968,wear=.142)
  stamp(m,dashes([(1.518,188.698),(1.518,193.562)],.875,.891,.111),wear=.25)
  stamp(m,dashes([(9.311,183.138),(16.324,186.46),(22.16,187.711)],1.489,2.007,.103),wear=.248)
  stamp(m,dashes([(-3.609,182.979),(-7.871,184.979),(-18.008,185.488)],1.117,2.176,.099),wear=.218)
  # Short survival of paint on Cockburn and on the flanking kerb returns.
  for k in [0,1]:
   for dd in [.127,.247]:
    if k==0:a=[(-3.641+dd,172.853),(-4.681+dd,175.221),(-5.881+dd,177.698),(-6.891+dd,179.396),(-7.841+dd,179.999),(-10.51+dd,180.531),(-14.271,180.892+dd),(-18.198,180.902+dd)]
    else:a=[(7.846-dd,173.271),(9.372-dd,176.009),(11.164-dd,178.963),(12.797-dd,180.281),(14.876-dd,181.311),(20.649,182.719+dd)]
    stamp(m,stripmark(a,.069),YELLOW,wear=.281)
  x0=-3.465;X=6.755
  angled_cross(m,[(x0,zebra_y(x0)),(X,zebra_y(X))],True,3.23)
  # UK approach zigzags, changing direction at the splitter island.
  a=[(-3.304,153.252),(-3.33,156.41),(-3.343,159.01),(-3.335,161.68),(-3.318,164.456),(-3.289,167.41)]
  b=[(5.657,152.916),(5.68,155.944),(5.651,158.793),(5.738,161.459),(5.792,164.268),(5.962,167.08)]
  c=[(.169,151.227),(.19,154.092),(.229,157.078),(.36,160.064),(.467,162.68),(.532,165.797),(.568,167.247)]
  for line,side in [(a,.464),(b,-.443),(c,-.486)]:stamp(m,stripmark(zig(line,side),.121),tone=.921,wear=.196)
  stamp(m,stripmark([(.289,156.802),(1.627,160.311),(2.493,164.16),(2.951,166.635)],.109),tone=.897,wear=.187)
  for i in range(4):
   v=159.135+i*1.278
   stamp(m,stripmark([(.492+(v-159.)*.054,v),(1.068+(v-159.)*.245,v+1.056)],.127),wear=.228)
  stamp(m,dashes([(-3.326,167.658),(.537,167.244)],.563,.284,.197),tone=.967,wear=.123)
  stamp(m,dashes([(2.982,172.543),(7.034,172.081)],.572,.283,.203),tone=.942,wear=.178)
  for p in [[(-3.734,175.038),(-3.203,173.386),(-3.488,172.699)],[(7.157,172.51),(6.984,173.776),(8.348,175.294)],[(1.281,172.808),(.737,173.289),(1.398,175.33)]]:
   stamp(m,stripmark(p,.106),tone=.889,wear=.234)
def main(out,path):
 carriageway(out,path);junction(out,path)
