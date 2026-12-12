"""Waverley Bridge and Princes Street controlled crossings, pre-closure period.
Mast spacing follows the OSM signal nodes, the track cut follows the tram axes.
"""
from craft import *
from shapely.ops import unary_union
from shapely import affinity
from earthworks import walk,grade
from bridge_junction import disc,tube
from bridge_rail import rounded
from bridge_structure import panel_section
from bridge_marks import stamp,stripmark,dashes,WHITE,YELLOW
from bridge_transit import line
from geography import ways
IRON='bridge_charcoal';BLACK='bridge_pitch';RIM='bridge_signwhite'
TRIM='bridge_edge';AL='bridge_dingy';VARNISH='bridge_lead'
def median(x):return -35.12+.036*x
def hood(f,x,z,r,d,deep=.167):
 # Rolled steel shroud over the lens, cut back at the bottom.
 n=18;rows=[]
 for t in seq(-.288,pi+.288,n):
  leng=deep*(.489+.529*sin(t))
  rows.append([f.pos(x+u*cos(t),v,z+u*sin(t))for u,v in [(r,d),(r,d+leng),(r+.005,d+leng),(r+.005,d)]])
 f.m.shell(rows,IRON)
 f.m.pipe([row[1]for row in rows],.0031,TRIM,5)
def optic(f,x,z,d,ma):
 for r,b,k,mat in [(.126,.021,.001,TRIM),(.118,.022,.012,BLACK),(.108,.016,.025,IRON),(.101,.016,.034,ma)]:
  disc(f,x,z,d+k,r,mat,b,22)
 hood(f,x,z,.114,d+.006,.208)
 for a in [.549,2.595,3.687,5.735]:
  disc(f,x+.131*cos(a),z+.131*sin(a),d+.009,.005,AL,.009,5)
def head(f,z,x,green,tram=False):
 # Ribbed mounting spine and three independently hooded signal modules.
 a=z+2.991
 f.poly(rounded(x,a,.483,1.192,.062),.127,.158,IRON)
 f.poly(rounded(x,a,.452,1.147,.054),.156,.162,RIM)
 f.poly(rounded(x,a,.408,1.102,.031),.159,.165,IRON)
 f.poly(rounded(x,a,.354,.981,.019),.111,.233,TRIM)
 for h in [-.432,.432]:
  l,r=sorted([x,0])
  f.block(l-.042,r+.041,a+h-.04,a+h+.032,-.023,.067,'bridge_iron')
  f.block(x-.036,x+.037,a+h-.03,a+h+.023,.048,.141,TRIM)
  f.m.cyl(f.at(0),a+h-.043,a+h+.041,.073,AL,13)
  f.m.cyl(f.at(0),a+h-.034,a+h+.033,.075,IRON,13)
 for i,v in enumerate([.306,0.,-.306]):
  h=a+v
  f.poly(rounded(x,h,.301,.294,.022),.194,.276,BLACK)
  ma=([ 'bridge_darkred','bridge_darkamber','bridge_go']if green else['bridge_redlight','bridge_darkamber','bridge_darkgreenlens'])[i]
  optic(f,x,h,.274,ma)
  f.block(x-.156,x+.156,h-.151,h-.137,.215,.286,TRIM)
  # Rear moulding with individually placed screws.
  f.block(x-.139,x+.139,h-.139,h+.138,.078,.135,BLACK)
  rear=f.sub(0,-1)
  for side in [-1,1]:
   u=-x+.107*side
   rear.block(u-.009,u+.008,h-.126,h+.126,-.081,-.069,TRIM)
   for k in [.108,-.097]:disc(rear,u,h+k,-.065,.006,AL,.011,6)
 # Small secondary tram head, single white bar vertically indicating proceed.
 if tram:
  u=x-.502 if x<0 else x+.502
  f.block(min(x,u),max(x,u),a-.021,a+.018,.093,.141,IRON)
  f.poly(rounded(u,a,.329,.497,.037),.091,.248,BLACK)
  disc(f,u,a,.266,.124,IRON,.034,21)
  hood(f,u,a,.129,.26,.187)
  if green:f.block(u-.015,u+.015,a-.086,a+.086,.271,.278,'bridge_trafficwhite')
  else:f.block(u-.086,u+.086,a-.015,a+.015,.271,.278,'bridge_trafficwhite')
def man(f,x,z,d,go):
 ma='bridge_go'if go else'bridge_redlight'
 def path(pts,r):
  for a,b in zip(pts,pts[1:]):
   f.beam((x+a[0]*.001,z+a[1]*.001),(x+b[0]*.001,z+b[1]*.001),d,d+.003,r*.001,ma)
 if go:
  disc(f,x+.018,z+.066,d+.003,.017,ma,.005,10)
  path([(12,46),(-7,-11)],24)
  path([(-6,-8),(20,-32),(18,-72)],14)
  path([(-7,-8),(-25,-49),(-46,-69)],14)
  path([(9,38),(31,10),(52,19)],12)
  path([(8,38),(-31,26),(-44,0)],11)
 else:
  disc(f,x,z+.063,d+.003,.015,ma,.005,11)
  path([(0,-21),(0,39)],36)
  for s in [-1,1]:
   path([(s*11,-17),(s*11,-73)],14)
   path([(s*8,36),(s*29,32),(s*32,-7)],11)
def pedestrian(m,p,z,toward,go):
 f=m.wall(p,xyplus(p,toward,1))
 v=z+2.482
 f.block(-.147,.147,v-.269,v+.269,.036,.202,BLACK)
 for h in [-.18,.18]:
  m.cyl(p,v+h-.026,v+h+.027,.071,AL,12)
  f.block(-.072,.072,v+h-.026,v+h+.026,-.021,.077,IRON)
 for y in [-1,1]:
  h=v+y*.126
  f.poly(rounded(0,h,.241,.243,.029),.19,.247,TRIM)
  disc(f,0,h,.259,.099,IRON,.018,17)
  if (go and y<0)or(not go and y>0):man(f,0,h,.26,go)
  hood(f,0,h,.105,.243,.127)
 # Contrasting pushbutton box and tactile rotating cone.
 for s in [1,-1]:
  g=f.sub(0,s)
  v=z+1.047
  g.poly(rounded(0,v,.189,.326,.025),.023,.142,'bridge_signyellow')
  g.poly(rounded(0,v,.167,.302,.021),.133,.155,BLACK)
  g.block(-.066,.066,v+.068,v+.125,.15,.159,'bridge_railink')
  line(g,'WAIT',0,v+.094,.161,.11,.032,'bridge_darkamber'if go else'bridge_wait')
  line(g,'PUSH BUTTON',0,v+.041,.159,.132,.016,RIM,'narrow')
  disc(g,0,v-.039,.164,.052,RIM,.011,17)
  disc(g,0,v-.039,.173,.044,BLACK,.012,17)
  disc(g,0,v-.039,.181,.038,AL,.014,17)
  g.block(-.052,.054,v-.129,v-.113,.155,.162,'bridge_signyellow')
  m.cyl(g.at(0,.083),v-.191,v-.156,.012,BLACK,9,r2=.019)
def crossing_poles(out,path):
 # Approach on Waverley is held at red, through traffic has priority.
 with out.begin(path,'Bridge approach  ·  signals and pedestrian controls')as m:
  for x,y,ang,side in [(10.438,-9.763,pi-.053,1),(11.197,-17.363,pi-.113,1),(-6.059,-16.924,pi+.143,-1)]:
   p=(x,y);z=walk(*p);f=m.wall(p,xyplus(p,ang,1))
   tube(m,p,z,3.685,.059,IRON,.242,14)
   head(f,z,.424*side,False)
  for x,y,ang in [(10.689,-12.591,-pi*.5),(-6.111,-16.112,pi*.5)]:
   p=(x,y);z=walk(*p)
   tube(m,p,z,2.909,.054,IRON,.213,13)
   pedestrian(m,p,z,ang,True)
 with out.begin(path,'Princes Street  ·  through lights and tram indications')as m:
  for x,y,ang,s,tram in [(-16.583,-26.763,-pi/2+.03,-1,False),
                        (-16.509,median(-16.509),-pi/2+.03,1,True),
                        (22.59,-43.187,pi/2+.034,-1,False),
                        (22.41,median(22.41),pi/2+.034,1,True)]:
   p=(x,y);z=grade(*p)+(.127 if tram else .137)
   f=m.wall(p,xyplus(p,ang,1))
   tube(m,p,z,3.681,.059,IRON,.261,14)
   head(f,z,-.419*s,True,tram)
  for x,y,ang in [(-11.723,-26.564,.041),(-7.011,-44.216,pi+.041),
                   (-12.457,median(-12.457),pi+.041),(-6.716,median(-6.716),.041)]:
   p=(x,y);z=grade(*p)+.137
   tube(m,p,z,2.913,.052,IRON,.216,13)
   pedestrian(m,p,z,ang,False)
def island(m,left,right):
 home=(left,median(left));end=(right,median(right));f=m.wall(home,end)
 length=f.L;r=min(.775,.5*length-.008)
 # Flat top to the refuges, kerb laid in individual straight sections and fans.
 core=LineString([(r,0),(length-r,0)]).buffer(r,quad_segs=11)
 from shapely.affinity import affine_transform
 def place(poly):return affine_transform(poly,[f.ux,f.uy,f.uy,-f.ux,*home])
 def level(x,y):return grade(x,y)+.123
 m.solid(place(core),lambda x,y:grade(x,y)-.097,level,'bridge_channel',.861,.192)
 R=rng('Tram',left)
 coords=list(core.exterior.coords)
 for a,b in zip(coords,coords[1:]):
  n=max(1,round(dist(a,b)/.911))
  for i in range(n):
   q=lerp(a,b,(i+.004)/n);s=lerp(a,b,(i+.996)/n)
   axis=norm(vec(q,s))
   g=Polygon([q,s,shift(s,(axis[1],-axis[0]),.14),shift(q,(axis[1],-axis[0]),.14)])
   m.solid(place(g),lambda x,y:grade(x,y)-.014,lambda x,y:grade(x,y)+.138,'bridge_sill',R.uniform(.872,1.176),.273)
 strip=core.buffer(-.151)
 for i in range(int(length/.663)+1):
  for j in range(2):
   p=box(i*.663+.002,j*.626-.621,(i+1)*.663-.002,(j+1)*.626-.628)
   m.solid(place(strip.intersection(p)),lambda x,y:grade(x,y)+.101,lambda x,y:grade(x,y)+.129,'bridge_apron',R.uniform(.772,1.096),.183)
def tactile(m):
 # Flush transition with two bands of red blister paving in the central strip.
 x=-9.534;y=median(x)
 f=m.wall((x,y),xyplus((x,y),.036,1))
 R=rng('Bridge tactile')
 for u in seq(-1.467,1.467,7):
  for d in [-.566,-.188,.188,.566]:
   p=Polygon([f.at(u+dx,d+dy)for dx,dy in [(-.205,-.187),(.205,-.187),(.205,.187),(-.205,.187)]])
   m.solid(p,lambda x,y:grade(x,y)-.057,lambda x,y:grade(x,y)+.021,'redstone',R.uniform(.74,.969),.19)
   for a in [-.156,-.052,.052,.156]:
    for b in [-.142,-.047,.047,.142]:
     pt=f.at(u+a,d+b)
     z=grade(*pt)
     m.cyl(pt,z+.019,z+.029,.016,'redstone',7,.936,.242,r2=.012)
 for s in [-1,1]:
  for d in [-.41,.41]:
   p=Polygon([f.at(s*u,d+t)for u,t in [(1.646,-.393),(2.445,-.393),(2.445,.393),(1.646,.393)]])
   m.solid(p,lambda x,y:grade(x,y)-.06,lambda x,y:grade(x,y)+.027+.131*(abs(f.local((x,y))[0])-1.646),'bridge_sill',.896,.236)
def reservations(out,path):
 with out.begin(path,'Princes Street  ·  central reservation and kerb returns')as m:
  island(m,-24.0,-11.835)
  island(m,-7.324,-6.02)
  island(m,14.1,30.0)
  tactile(m)
def crossbars(m,a,b,width):
 axis=atan2(b[1]-a[1],b[0]-a[0])
 n=max(1,round(dist(a,b)/.522))
 marks=[]
 for s in (-1,1):
  for i in range(n+1):
   c=xyplus(lerp(a,b,i/n),axis+pi*.5*s,width*.5)
   marks.append(affinity.translate(affinity.rotate(box(-.074,-.074,.074,.074),axis,use_radians=True),*c))
 stamp(m,unary_union(marks),WHITE,tone=.934,wear=.209)
def yellow_box(m):
 # At the skew tram crossing the box follows the track direction.
 a=(-5.822,-41.214);b=(13.006,-40.538)
 dx=-.538;dy=13.951
 region=Polygon([a,b,shift(b,(dx,dy)),shift(a,(dx,dy))])
 bands=[region.difference(region.buffer(-.112))]
 centre=(3.211,-33.876)
 for sign in [-1,1]:
  for i in range(-4,5):
   v=xyplus(centre,.035+sign*pi/4,3.17*i)
   path=stripmark([xyplus(v,.035-sign*pi/4,k)for k in [-27,27]],.137)
   bands.append(path.intersection(region))
 paint=unary_union(bands)
 # Reserve narrow bare strips where each embedded running rail passes.
 rails=[]
 for key in [223013631,223028207,983692235,1491614158]:
  path=LineString(ways[key][0])
  for s in (-1,1):rails.append(path.offset_curve(.7175*s).buffer(.059))
 stamp(m,paint.difference(unary_union(rails)),YELLOW,wear=.187)
def approach(out,path):
 with out.begin(path,'Box junction  ·  approach lines and crossing studs')as m:
  yellow_box(m)
  crossbars(m,(-5.371,-14.484),(10.12,-14.27),4.126)
  crossbars(m,(-9.887,-27.45),(-9.604,-34.42),3.137)
  crossbars(m,(-9.478,-36.43),(-9.134,-43.503),3.137)
  for a,b in [((2.678,-9.301),(9.731,-9.179)),((-17.198,-27.688),(-16.933,-34.696)),((22.983,-35.539),(23.157,-42.221))]:
   stamp(m,stripmark([a,b],.243),WHITE,wear=.16)
  for a,b in [((-24.,-31.801),(-17.067,-31.554)),((23.06,-39.712),(30.,-39.463)),((6.433,-8.901),(6.283,1.237))]:
   stamp(m,dashes([a,b],1.221,1.196,.109),WHITE,wear=.22)
  for side in [-1,1]:
   for shiftamt in [.123,.241]:
    for l,r in [(-24.,-11.529),(-7.542,30.)]if side<0 else [(-24.,-11.855),(14.223,30.)]:
     a=(l,median(l)+side*(8.343-shiftamt));b=(r,median(r)+side*(8.343-shiftamt))
     stamp(m,stripmark([a,b],.067),YELLOW,wear=.233)
def main(out,root):
 path=out.group(root+' / Princes Street signals','Controlled crossings, signal control boxes, white tram bars, a yellow box and the two medians. Traffic arrangement interpreted for the traffic era.')
 crossing_poles(out,path);reservations(out,path);approach(out,path)
