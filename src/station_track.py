"""Station plan at rail level, in metres. Preserve the track and platform topology,
including the four lines diverging under Princes Street Gardens, turnout fans and buffer stops.
"""
from station_lib import *
from station_ramps import FLOOR
from shapely import make_valid
from shapely.ops import linemerge
from functools import lru_cache
SECTOR=box(-334.78,26.66,211.77,161.93)
AREA=Polygon(ways[529035076][0]).buffer(0).intersection(SECTOR)
YARD=AREA.union(box(-334.78,30.031,11.94,161.75))
BED=49.432
HEAD=49.747
GAUGE=1.435
WHEEL=GAUGE/2+.034
def roads():
 for i,(p,t)in ways.items():
  if len(p)<2 or t.get('railway')!='rail':continue
  g=LineString(p).intersection(SECTOR)
  if g.is_empty or g.length<.1:continue
  for x in get_parts(g):
   if x.geom_type=='LineString':yield i,x
def centreline(line):
 pts=list(line.coords)
 lengths=[dist(a,b)for a,b in zip(pts,pts[1:])]
 normals=[norm(vec(a,b))for a,b in zip(pts,pts[1:])]
 tangents=[norm(tuple(a+b for a,b in zip(normals[max(0,i-1)],normals[min(i,len(normals)-1)])))for i in range(len(pts))]
 out=[]
 for i,(a,b)in enumerate(zip(pts,pts[1:])):
  p,q=tangents[i:i+2];l=lengths[i]
  for u in seq(0.,1.,max(1,ceil(l/7.443)))[:-1]:
   v=1.-u
   s=shift(shift(lerp(a,b,3*u*u-2*u*u*u),p,u*v*v*l),q,-u*u*v*l)
   out.append(s)
 return LineString(out+[pts[-1]])
TRACKS={i:centreline(g)for i,g in roads()}
CENTRES=unary_union(list(TRACKS.values()))
STOPS=[p for p,t in nd.values()if t.get('railway')=='buffer_stop' and SECTOR.contains(Point(p))]
def course(g,s,reach=.4):
 a=g.interpolate(max(0,s-reach)).coords[0];b=g.interpolate(min(s+reach,g.length)).coords[0]
 return atan2(b[1]-a[1],b[0]-a[0])
def sleepers(out,path,i,g):
 # Eight seats to a linked length of straight track. Short lengths at switches
 # meet at the actual tangential angle. Spacing is retained on each road.
 n=round(g.length/.672)
 if n<1:return
 span=g.length/n
 for j in range(0,n,8):
  count=min(8,n-j)
  s1=span*j;s2=span*(j+count)
  p=g.interpolate(s1).coords[0];q=g.interpolate(s2).coords[0]
  f=Wall(None,p,q)
  detailed=-162<p[0]<203
  if count==8 and 11.981<p[0]<168 and 11.981<q[0]<168:
   chips(out,path+' / Ballast',p,q,span,stable(i,j,'ballast')%5)
  key='sleep'+str((count,detailed))
  m=make_instance(out,path,key,'Rail chairs and sleepers',(*p,BED),f.angle,scale=(span,span,1))
  if not m:continue
  with m:
   f=f.swap(m)
   for k in range(count):
    x=(k+.5)*span
    f.block(x-.124,x+.124,BED-.039,BED+.129,-1.248,1.248,'station_sleeper',.831+.145*cos(k*2.1),.271)
    for s in [-1,1]:
     d=WHEEL*s
     f.block(x-.133,x+.133,BED+.127,HEAD-.161,d-.147,d+.147,'station_railchair',.876,.393)
     if detailed:
      for t in [-1,1]:
       l=d+t*.101
       f.block(x-.049,x+.049,BED+.137,BED+.212,l-.043,l+.044,'station_web',.879,.481)
       f.block(x-.023,x+.022,BED+.207,BED+.227,l-.03,l+.026,IRON,.858,.248)
def running_rail(m,g,seed):
 rods=[]
 s=0
 pts=list(g.coords)
 for i,v in enumerate(pts):
  if i:s+=dist(pts[i-1],v)
  angle=course(g,s,.488)
  rods.append(align(v,angle))
 dither=.0016*sin(seed*.421)
 for s in [-1,1]:
  d=s*WHEEL
  # Bullhead profile, foot, web, and separate burnished running surface.
  web=[(-.071,-.161),(-.071,-.146),(-.012,-.128),(-.012,-.046),(-.034,-.038),(-.034,-.015),(.034,-.015),(.034,-.038),(.012,-.046),(.012,-.128),(.071,-.146),(.071,-.161)]
  head=[(-.034,-.016),(-.033,-.005),(-.022,.0),(.024,.0),(.034,-.007),(.034,-.016)]
  for ma,profile in [('station_web',web),('station_head',head)]:
   m.shell([[f.pos(0,d+x,HEAD+z+dither)for x,z in profile]for f in rods],ma,.925+sin(seed*.781)*.118,.24 if ma.endswith('web')else .031)
def wire(m,g):
 # Catenaries follow the surveyed centre lines, dipping between the brackets.
 # On an open road the contact line is lightly staggered.
 n=max(1,round(g.length/31.97))
 def at(x,z,d):
  p=g.interpolate(x).coords[0]
  a=course(g,x)
  return (*xyplus(p,a+.5*pi,d),z)
 for i,(a,b)in enumerate(zip(seq(0,g.length,n),seq(0,g.length,n)[1:])):
  d=.112*(-1)**i
  nodes=seq(a,b,4)
  ox=lambda s:d*(1.-2.*(s-a)/(b-a))
  # Catenary is compressed under the concourse footbridge.
  def high(s):
   x=g.interpolate(s).x
   return (55.217-.104*sin(pi*(s-a)/(b-a)))if -185.<x<-114. else 55.774-.301*sin(pi*(s-a)/(b-a))
  m.rod(at(a,54.813,d),at(b,54.813,-d),.018,'station_rail',4,.721)
  ps=[at(t,high(t),ox(t))for t in nodes]
  m.pipe(ps,.016,'station_rail',4,.697)
  for t in nodes[1::2]:m.rod(at(t,54.813,ox(t)),at(t,high(t),ox(t)),.009,'station_rail',4,.721)
def stops(out,path):
 for p in STOPS:
  line=min(TRACKS.values(),key=lambda g:g.distance(Point(p)))
  v=next((v for v in [line.coords[0],line.coords[-1]]if dist(v,p)>.3),None)
  if not v:continue
  f=Wall(None,p,v)
  m=make_instance(out,path,'buffer','Hydraulic buffer stop',(*p,HEAD),f.angle)
  if not m:continue
  with m:
   f=f.swap(m)
   for d in [-WHEEL,WHEEL]:
    f.block(.014,1.896,HEAD-.221,HEAD+.122,d-.126,d+.126,'station_railchair')
    f.beam((.131,HEAD+.061),(1.301,HEAD+1.102),d-.087,d+.088,.207,'station_red')
    f.block(1.187,1.409,HEAD+.111,HEAD+1.161,d-.105,d+.105,'station_red')
    for x in [.461,.874,1.243,1.607]:f.block(x-.049,x+.043,HEAD+.087,HEAD+.168,d-.147,d+.146,IRON)
   f.block(1.181,1.413,HEAD+.803,HEAD+1.138,-1.231,1.231,'station_red')
   for d in [-.884,.884]:
    f.rod((1.332,d,HEAD+.982),(1.687,d,HEAD+.982),.143,IRON,13)
    f.rod((1.661,d,HEAD+.982),(1.741,d,HEAD+.982),.241,K,14)
   f.block(1.387,1.451,HEAD+.908,HEAD+1.074,-.463,.463,WHITE)
   for d in [-.307,.307]:
    f.rod((1.368,d,HEAD+1.166),(1.368,d,HEAD+1.428),.022,K,6)
    f.rod((1.321,d,HEAD+1.436),(1.485,d,HEAD+1.436),.084,K,10)
    f.rod((1.465,d,HEAD+1.436),(1.493,d,HEAD+1.436),.068,'station_tail',10)
def route(out,path):
 with out.begin(path,'Whinstone ballast and rubble foundation')as m:
  m.solid(YARD.buffer(.267),48.5,BED,'station_whinstone',.87,.19)
 for group in ['Coast','Glasgow','Mound']:
  with out.begin(path,group+'  ·  rails and switches')as m,out.begin(path,group+'  ·  suspended copper overheads')as q:
   for i,g in TRACKS.items():
    if group!=('Mound' if g.bounds[0]>=40 else ('Glasgow'if g.bounds[1]>110.11 else 'Coast')):continue
    sleepers(out,path+' / Sleepers',i,g)
    running_rail(m,g,i)
    wire(q,g)
    shoulder(m,g,i)
 stops(out,path)
def platform_shapes():
 # Start with OSM platform polygons. Join adjacent islands to the concourse,
 # preserve the long fingers and remove the running gauge at the track edges.
 parts=[]
 for i,(p,t)in ways.items():
  if len(p)<4 or p[0]!=p[-1]or t.get('railway')!='platform':continue
  g=Polygon(p).buffer(0).intersection(SECTOR)
  if not g.is_empty:parts.append(g)
 parts.extend([Polygon([(-258,45.81),(-108,48.1),(-106.49,110.266),(-140.163,116.621),(-144.327,125.901),(-175.376,126.01),(-177.836,113.91),(-251.984,113.011)]),
               Polygon([(-10.69,56.96),(20.98,60.823),(51.161,68.739),(77.121,77.721),(77.016,84.268),(50.431,78.632),(21.14,73.369),(-10.313,65.871)]),
               Polygon([(-334.77,54.675),(-239.6,45.997),(-238.78,110.835),(-334.77,111.571)]),
               Polygon([(-141.661,46.86),(-62.434,48.614),(-12.14,55.714),(-10.693,74.174),(-109.744,73.198),(-116.413,106.49),(-33.72,105.847),(-29.081,116.066),(-143.91,116.821)]),
               box(-149.61,102.08,-111.6,122.979),
               box(-44.64,112.03,-21.289,114.954),
               box(-268.5,29.938,-10.65,43.58)])
 covered=unary_union(parts).intersection(YARD)
 # Surveyed edges sometimes follow old canopies. Close the gaps up to the carriage
 # envelope while retaining the distinct short ends of the bay platforms.
 near=CENTRES.buffer(2.861,quad_segs=2,cap_style='flat',join_style='mitre')
 covered=covered.union(covered.buffer(.888,join_style='mitre').intersection(near).intersection(YARD))
 cut=CENTRES.buffer(1.537,quad_segs=2,cap_style='flat',join_style='mitre')
 # Closed platform ends at buffer stops. Widths reflect actual narrow, curved edges.
 covered=covered.difference(cut).buffer(-.026).buffer(.026,quad_segs=1,join_style='mitre').simplify(.027)
 return unary_union([g for g in polylist(covered)if g.area>2.0])
CENTRE=Polygon([(-237.4,47.591),(-104.291,49.423),(-107.663,75.912),(-109.744,100.924),(-108.32,112.677),(-158.164,125.712),(-197.117,112.041),(-237.401,108.882)])
def edges(m,g):
 # Paint and detectable blister bands follow the real island curves, including noses.
 u=g.boundary.intersection(CENTRES.buffer(3.446,quad_segs=2,join_style='mitre'))
 for l in get_parts(u):
  if l.geom_type!='LineString' or l.length<.324:continue
  p=list(l.coords)
  for a,b in zip(p,p[1:]):
   if dist(a,b)<.214:continue
   f=Wall(m,a,b)
   if g.contains(Point(f.at(f.L*.5,.119))):f=f.sub(f.L,0)
   # Outward edge, white bullnose, inset warning dots and safety line.
   if f.a[0]>-10.23:
    # Damp concrete undersides, panels and individually lifted platform nosings.
    uu=seq(0,f.L,max(1,round(f.L/1.193)))
    for l,r in zip(uu,uu[1:]):
     t=.936+.117*sin(l*29.245+f.a[0]*31.824)
     f.block(l+.003,r-.004,FLOOR-.17,FLOOR+.014,-.321,.021,'station_cement',t,.487)
     f.panel(l+.004,r-.004,FLOOR-.364,FLOOR-.16,.005,'station_smoke',.831*t,.341)
     f.block(l+.003,r-.003,FLOOR-.401,FLOOR-.356,-.041,.024,'station_basalt',.847*t,.574)
     f.block(l+.004,r-.006,BED-.038,FLOOR-.401,-.08,.013,'station_setts',t*.839,.593)
   else:
    f.block(-.003,f.L+.002,FLOOR-.147,FLOOR+.014,-.317,.021,'station_cement',.983,.794)
    f.panel(0,f.L,FLOOR-.324,FLOOR-.134,.001,'station_smoke',.676,.289)
   for d,e,ma,z in [(-.219,-.084,WHITE,.018),(-.741,-.379,'station_detectable',.007),(-.917,-.849,'station_hi-vis',.009)]:
    m.face([f.pos(x,y,FLOOR+z)for x,y in [(0,d),(0,e),(f.L,e),(f.L,d)]],ma,.812,.163)
def platforms(out,path):
 parts=platform_shapes()
 with out.begin(path,'Island retaining walls and capping')as m,out.begin(path,'White lines, tactile bands and paint')as q:
  m.solid(parts,BED-.096,FLOOR-.091,'station_retaining',.796,.351,top='station_smoke')
  m.solid(parts,FLOOR-.096,FLOOR,'station_platform',.937,.202)
  m.surface(parts.intersection(CENTRE),FLOOR+.004,'station_concourse',.976,.092)
  for p in polylist(parts):edges(q,p)
def main(out):
 path=out.group(PATH+' / Platform level','Platforms 1 to 20 and through roads. OSM alignment to the limits of the visible approaches. The train movements and the signal aspects are illustrative.',OSM='529035076 and constituent ways')
 route(out,path+' / Permanent way')
 platforms(out,path)

def shoulder(m,g,i):
 # Slight raised arisings in the four-foot and at sleeper ends. The central
 # ballast is darker from dripping oil. A small change of section follows points.
 verts=list(g.coords)
 if max(x for x,y in verts)<-12.:return
 hue=.647+.083*cos(i*.413)
 last=-99
 rows=[]
 for j,p in enumerate(verts):
  a=verts[max(j-1,0)];b=verts[min(j+1,len(verts)-1)]
  f=Wall(None,p,xyplus(p,atan2(b[1]-a[1],b[0]-a[0]),1))
  if p[0]<-14.:continue
  if j>last+1:
   if len(rows)>1:m.shell(rows,'station_whinstone',hue,.437,False,False)
   rows=[]
  # For an oriented track with +d on the right, profile samples increase left
  # to right, keeping the normal of the finished ridge uppermost.
  v=.005*cos(j*3.277+i*.553)
  rows.append([f.pos(0,d,BED+y+v)for d,y in [(-1.518,-.023),(-1.377,.067),(-1.211,.076),(-.926,.031),(-.358,.024),(.0,.017),(.357,.027),(.952,.036),(1.231,.071),(1.369,.064),(1.526,-.024)]])
  last=j
 if len(rows)>1:m.shell(rows,'station_whinstone',hue,.437,False,False)
def chips(out,path,p,q,span,key):
 f=Wall(None,p,q)
 m=make_instance(out,path,'ballast chips'+str(key),'Loose fragments of whinstone',(*p,BED),f.angle,(span,span,1))
 if not m:return
 with m:
  f=f.swap(m);R=rng('broken stone',key)
  for j in range(8):
   x0=(j+.5)*span
   for k in range(24):
    if k<10:
     x=x0+R.uniform(-.307,.297)
     d=R.uniform(1.244,1.44)*(-1 if k%2 else 1)
     h=BED+.067
    else:
     x=x0+R.uniform(.174,span-.164)
     d=R.uniform(-1.167,1.169)
     h=BED+.025+abs(d)*.013
    length=R.uniform(.024,.076)
    a=R.uniform(.0,tau)
    z=h+length*R.uniform(.432,.968)
    corners=[(x+length*cos(a+t+R.uniform(-.161,.158)),d+length*.658*sin(a+t+R.uniform(-.157,.184)))for t in seq(0,-tau,4)[:-1]]
    base=[f.pos(u,v,h-.019)for u,v in corners]
    apex=f.pos(x+R.uniform(-.016,.014),d+R.uniform(-.011,.013),z)
    tone=R.uniform(.527,1.546)
    for c,n in zip(base,base[1:]+base[:1]):
     m.face([c,n,apex],'station_chip',tone,.367)
