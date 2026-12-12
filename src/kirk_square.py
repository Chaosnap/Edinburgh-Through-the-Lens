"""Small street-scale details at Parliament Square. The heart and stone
courses follow the same pavement grid and grade field as the High Street.
The east benches and cast-iron fittings are independently selectable.
"""
from kirk_people import *
from geography import nd,ways

HEART=nd[529443421][0]
HA=.068
HW=4.14
HH=2.19
STONE='kirk_sett_salt'
TIMBER='kirk_fumed'
IRON='railblack'

def guard(m,p,z,r,h,a,t,w):
 # Granite posts have a chamfered cap and one drilled socket running across
 # the taper just below the shoulder. Split the curved surface at the hole.
 ma='kirk_guard'
 def radius(k):return r*(1.037-.316*k)
 def pt(theta,val):return (*point(a+theta,radius(val),p),z+val*h)
 L=z+.718*h
 d=.0184
 # In each horizontal slice two opposite curved strips meet the bore.
 for side in (0,pi):
  panels=[]
  cols=[(.0,.0),(.057,.0)]+[(.718+d/h*sin(t),d*cos(t)) for t in seq(-pi/2,pi/2,8)]+[(.923,.0)]
  for val,off in cols:
   alpha=asin(off/radius(val))
   panels.append([pt(side+u,val)for u in seq(alpha,pi-alpha,12)])
  start=len(m.f)
  m.shell(panels,ma,t,w,False,False)
  m.round.append((start,len(m.f)))
 # A weathered inside edge and the dark inner surface of the same hole.
 def bore(s,k):
  rows=[]
  for v in seq(0,tau,16)[:-1]:
   y=d*cos(v);b=.718+d*sin(v)/h
   off=asin(y/radius(b))
   p0=pt(off if s==1 else pi-off,b)
   rows.append(shift(p0,(cos(a),sin(a),0),-s*k))
  return rows
 m.shell([bore(1,.0),bore(1,.019),bore(-1,.019),bore(-1,.0)],'grime',.61,.373,False,True)
 m.lathe(p,[(z-.273,1.062*r),(z-.012,1.047*r),(z,radius(.0))],ma,24,t,w,a)
 m.lathe(p,[(z+h*k,r*s)for k,s in [(.913,.741),(.923,.745392),(.962,.727),(.987,.69),(1.013,.594),(1.023,.422),(1.027,.177)]],ma,24,t,w,a)
 m.cyl(p,z-.192,z+.009,r*1.05,'darkjoint',16,.697,.338)

def iron_post(m,p,z):
 m.lathe(p,[(z+h,r)for h,r in [(-.318,.078),(-.031,.084),(.014,.086),(.049,.087),(.065,.077),(.086,.074),(.264,.063),(.268,.069),(.299,.069),(.309,.063),(.72,.054),(.733,.057),(.754,.057),(.759,.055),(.821,.063),(.837,.059),(.858,.062),(.866,.08),(.883,.081),(.892,.077),(.913,.061),(.943,.034),(.953,.018)]],IRON,14,.932,.281)
 m.cyl(p,z+.188,z+.197,.069,'graphite',14,.936,.214)
 m.cyl(p,z+.758,z+.783,.057,'ivory',14,.871,.288)
 for a in [k*pi/4 for k in range(8)]:
  m.rod((*point(a,.061,p),z+.313),(*point(a,.054,p),z+.721),.006,IRON,6,.893,.194,r2=.004)
 m.ball((*p,z+.924),.037,'rail',9,6,.912,.216)
 for s in [-1,1]:
  f=axis(m,HA-pi/2,0,p)
  f.tube(ngon(.073*s,z+.808,.031,12),.0,.009,'iron',6,.947,.187,True)

def chain(m,p,q,sag=.266):
 # The projected length of each link is measured along the hanging chain,
 # giving an essentially constant pitch from the hooks to the low point.
 f=m.wall(p,q)
 a=foot(p)+.811;b=foot(q)+.811;L=dist(p,q)
 def point_at(t):
  return np.array(f.pos(.091+(L-.182)*t,.0,a*(1.-t)+b*t-4*sag*t*(1.-t)))
 t=np.linspace(.0,1.,128)
 D=np.cumsum([0.]+[dist(point_at(x),point_at(y))for x,y in zip(t,t[1:])])
 n=max(1,round(D[-1]/.0497))
 s=D[-1]/n
 for i,v in enumerate(np.interp(np.linspace(.0,D[-1],n+1),D,t)):
  u=point_at(v)
  tangent=norm(point_at(v+.0001)-point_at(v-.0001))
  lateral=(f.uy,-f.ux,0)
  normal=norm(cross(tangent,lateral))
  q=lateral if i%2==0 else normal
  pts=[shift(shift(u,tangent,.587*s*cos(k)),q,.014*sin(k))for k in seq(0.,tau,12)[:-1]]
  m.pipe(pts,.005,'rail',6,.921,.256,closed=True)

def posts(out,path):
 with out.begin(path,'High Street  ·  low granite bollards and granite stumps',.004)as m:
  R=rng('granite posts')
  def bollard(p,r,h,ma=STONE):
   z=foot(p)
   m.lathe(p,[(z+h*a,r*b)for a,b in [(-1.,1.071),(.008,1.036),(.042,1.022),(.917,.733),(.975,.687),(1.,.569),(1.018,.277)]],ma,16,R.uniform(.706,1.197),R.uniform(.214,.393),R.uniform(0.,.396))
   m.cyl(p,z-.143,z+.019,r*1.083,'darkjoint',13,.841,.373)
   m.cyl(p,z+.061*h,z+.103*h,r*1.016,ma,16,.872,.271)
  ids=[*range(2466425944,2466425954),2466425955,2466425960,*range(2952722903,2952722918),*range(2952722919,2952722926),2940854454,2940854455]
  for i in ids:
   p=nd[i][0]
   a=R.uniform(-.122,.11)+(pi/2 if i in (2466425944,2466425945,2952722911,2952722915,2952722920,2952722922,2940854454,2940854455)else 0.)
   guard(m,p,foot(p),R.uniform(.157,.178),R.uniform(.396,.437),a,R.uniform(.803,1.196),R.uniform(.114,.341))
  # Low stone corner guards at the Mercat Cross directly skirt its stepped base.
  p=tuple(Polygon(ways[164545444][0]).centroid.coords[0])
  for i in range(8):
   q=point(-.087+pi*(i+.5)/4,3.049,p)
   bollard(q,.123,.354)
  # Retractable pair at the entrance to Parliament Square.
  for i in [2940738847,2941926187]:
   p=nd[i][0];z=foot(p)
   m.cyl(p,z-.392,z+.019,.164,IRON,15)
   m.cyl(p,z+.013,z+.483,.113,'iron',16)
   m.cyl(p,z+.396,z+.457,.114,'ivory',16)
   m.cyl(p,z+.449,z+.522,.115,'graphite',16,r2=.106)
   m.cyl(p,z+.514,z+.53,.096,'rail',16)
 with out.begin(path,'Removable cast-iron posts and catenary chains',.001)as m:
  pts=[nd[i][0]for i in [2952722902,2952722901]]+[ways[1494531659][0][1]]+[nd[i][0]for i in [2952722900,2952722899,2952722898]]
  for p in pts:iron_post(m,p,foot(p))
  chain(m,pts[1],pts[2],.266)
  chain(m,pts[2],pts[3],.191)
  chain(m,pts[3],pts[4],.367)

def bench(m,p,a,z,w):
 f=axis(m,a,0,p)
 # Narrow dark battens on cast supports. Ends are eased off and each foot
 # sinks into the pavement independently of its neighbour.
 u=.5*w
 R=rng('bench',p)
 for j in range(6):
  d=-.211+.0731*j
  h=z+.421+.178*d*d+.007*d
  f.section(-u,u,[(d-.031,h),(d+.029,h),(d+.032,h+.006),(d+.031,h+.029),(d+.027,h+.034),(d-.027,h+.034),(d-.032,h+.027),(d-.032,h+.006)],TIMBER,R.uniform(.767,.996),.171)
  for x in [-u+.087,u-.087]:
   g=f.at(x,d)
   m.cyl(g,h+.03,h+.037,.006,'iron',7)
 for j in range(5):
  d=-.216-.0131*j
  h=z+.553+.0754*j
  f.section(-u,u,[(d-.047,h+.061),(d-.038,h+.002),(d-.034,h),(d-.005,h),(d-.013,h+.061),(d-.019,h+.066),(d-.041,h+.066)],TIMBER,R.uniform(.812,1.016),.191)
  for x in [-u+.087,u-.087]:
   f.rod((x,d-.018,h+.031),(x,d-.006,h+.031),.006,'iron',6,.839,.166)
 for s in (-1,1):
  x=s*(u-.086)
  for d in (-.179,.103):
   f.rod((x,d*1.12,z-.26),(x,d*1.147,z+.087),.025,IRON,8,.944,.246)
   t=f.at(x,d*1.148)
   m.lathe(t,[(z-.193,.038),(z+.021,.041),(z+.029,.047),(z+.04,.043),(z+.073,.024)],IRON,9,.873,.291)
   m.pipe([f.pos(x,y,z+h)for y,h in [(d*1.148,.041),(d*.957,.198),(d*.436,.324),(d,.413)]],.024,'iron',8,.889,.221)
  m.pipe([f.pos(x,d,z+h)for d,h in [(.167,.423),(.194,.414),(.144,.396),(-.061,.389),(-.237,.418),(-.251,.497),(-.252,.573),(-.277,.671),(-.294,.79),(-.319,.922)]],.024,'rail',8,.958,.181)
  m.pipe([f.pos(x,d,z+h)for d,h in [(-.274,.702),(-.182,.674),(-.119,.666),(.018,.664),(.163,.678),(.201,.632),(.146,.53),(.118,.456)]],.018,IRON,9,.944,.143)
  for d,h,r in [(.139,.59,.047),(-.104,.279,.034)]:
   m.pipe([f.pos(x,d+r*sin(t),z+h+r*cos(t))for t in seq(0,tau,14)[:-1]],.011,IRON,7,.913,.213,closed=True)
  f.block(x-.018,x+.017,z+.198,z+.308,-.116,.088,'rail',.881,.214)
 f.rod((-u+.091,-.053,z+.262),(u-.095,-.053,z+.262),.018,IRON,7)
 p=f.at(-.038,-.252)
 f.block(-.138,.139,z+.716,z+.764,-.259,-.236,'brass',.777,.271)
 for x in [-.121,.121]:
  f.rod((x,-.253,z+.74),(x,-.233,z+.74),.006,'iron',7)
 for y in [.728,.738,.749]:
  f.beam((-.079,z+y),(.081,z+y),-.24,-.234,.0025,'umber',.816,.218)

def seats(out,path):
 for j,i in enumerate([14355154341,3086366064,14355154343,14355154342,3086366060]):
  p=nd[i][0]
  if j==4:p=point(ANGLE-pi/2,.174,p)
  a=ANGLE+pi
  with out.begin(path,'East choir seat %02d  ·  slats, castings and memorial brass'%(j+1),.002)as m:
   bench(m,p,a,foot(p),1.812 if j!=4 else 1.623)

def world(g):
 return translate(rotate(g,HA,origin=(0.,0.),use_radians=True),*HEART)

def mosaic(out,key):
 path=out.group(key+' / Heart of Midlothian','The chequered saltire, old Tolbooth pavement plaque and field of hand-set granite cobbles. The circle and curved perimeter are assembled from separate stones.',OSM='529443421')
 R=rng('tolbooth')
 def setstone(m,P,ma,t=None,gap=.004,age=.223):
  if P.is_empty or P.area<.001:return
  r=R.uniform(.004,.011)
  pieces=P.buffer(-gap-r,quad_segs=2,join_style=2).buffer(r,quad_segs=2)
  if pieces.is_empty:return
  h=.142+R.uniform(-.002,.002)
  z=lambda x,y:grade(x,y)
  m.solid(world(pieces),lambda x,y:z(x,y)+.074,lambda x,y:z(x,y)+h,ma,t if t is not None else R.uniform(.745,1.139),age)
 # Plan follows the up-hill image. The heart has a notch and two different
 # radii at each shoulder. At the lower end the converging arcs blunt off.
 q=bez([(.679,.0),(1.108,.184),(.991,.794),(.615,.932)],24)
 q+=bez([(.615,.932),(.119,1.128),(-.651,.669),(-.987,.059)],29)[1:]
 q+=[(-1.013,.0)]
 outline=q+[(u,-v)for u,v in q[-2:0:-1]]
 heart=Polygon(outline).buffer(0)
 inside=scale(heart,.838,.84,origin=(0.,0.))
 plaque=box(-.986,-.96,-.869,-.631)
 with out.begin(path,'Cut joints of the surrounding granite setts',.003)as m:
  # Horizontal bedding follows a dense enough grid to avoid bridging at the
  # transitions in the terrain. Stone tops are always higher than the bed.
  for l,r in zip(seq(-HW,HW,11),seq(-HW,HW,11)[1:]):
   for b,t in zip(seq(-HH,HH,7),seq(-HH,HH,7)[1:]):
    m.solid(world(box(l,b,r,t)),lambda x,y:grade(x,y)-.052,lambda x,y:grade(x,y)+.124,'kirk_sett_grout',.884,.352)
  Y=seq(-HH,HH,37)
  for j,(l,r)in enumerate(zip(Y,Y[1:])):
   x=-HW;h=R.uniform(.103,.269)
   while x<HW-.006:
    end=x+h
    if end>HW-.127:end=HW
    P=box(x,l,end,r)
    if end>-1.181 and x<1.211 and r>-1.207 and l<1.17:P=P.difference(heart).difference(plaque)
    setstone(m,P,STONE if R.random()>.098 else 'kirk_sett_russet')
    x=end;h=R.uniform(.21,.302)
  g=world(plaque.buffer(-.004))
  m.solid(g,lambda x,y:grade(x,y)+.071,lambda x,y:grade(x,y)+.144,'brass',.866,.213)
  m.solid(world(plaque.buffer(-.016)),lambda x,y:grade(x,y)+.139,lambda x,y:grade(x,y)+.145,'bronzeletter',.882,.157)
  for j in range(5):
   for k in range(2):
    x=-.957+.014*j;y=-.928+k*.142
    m.solid(world(box(x,y,x+.004,y+.111)),lambda x,y:grade(x,y)+.139,lambda x,y:grade(x,y)+.147,'brass',.798,.191)
 with out.begin(path,'The Heart  ·  radial red granite surround and silver saltire',.0026)as m:
  # Chip the joints around the shoulder rather than applying a heart decal.
  curve=LineString(q);N=32
  for s in [-1,1]:
   for j in range(N):
    ts=seq(j/N,(j+1)/N,3)
    pts=[curve.interpolate(v,normalized=True).coords[0]for v in ts]
    outer=[(x,s*y)for x,y in pts]
    inner=[(.838*x,.84*s*y)for x,y in pts]
    P=Polygon(outer+inner[::-1]).buffer(0)
    setstone(m,P,'kirk_sett_russet',R.uniform(.753,1.187),.003)
  centre=(.124,.0)
  roundel=Point(*centre).buffer(.483,quad_segs=20)
  dark=inside.difference(roundel)
  for l,r in zip(seq(-.899,.848,16),seq(-.899,.848,16)[1:]):
   y=-.949;h=R.uniform(.101,.299)
   while y<.953:
    a=y+h
    q=dark.intersection(box(l,y,r,a))
    setstone(m,q,'kirk_sett_slate',R.uniform(.821,1.089),.0033)
    y=a;h=R.uniform(.227,.366)
  # Three concentric rings with four independent arms interrupting the bands.
  cross=[]
  for j in range(4):
   a=pi*.25+j*pi/2
   piece=rotate(box(.196,-.061,.49,.061),a,origin=(0.,0.),use_radians=True)
   piece=translate(piece,*centre).intersection(roundel)
   cross.append(piece)
   setstone(m,piece,'kirk_sett_silver',R.uniform(.851,1.027),.0031)
  cross=unary_union(cross)
  for j,(a,b,n)in enumerate([(.192,.285,16),(.285,.387,20),(.387,.483,28)]):
   for k in range(n):
    u=k*tau/n;v=(k+1)*tau/n
    P=Polygon(arc(*centre,a,4,u,v)+arc(*centre,b,4,v,u)).difference(cross)
    ma='kirk_sett_russet'if R.random()>.231 else STONE
    setstone(m,P,ma,R.uniform(.742,1.09),.0027)
  setstone(m,Point(*centre).buffer(.194,quad_segs=11),'kirk_sett_slate',.737,.002)

def square(out,key):
 path=out.group(key+' / Benches and posts','Street ironwork, five benches in the shelter of the choir, granite posts and the pedestrian links to the High Street.')
 seats(out,path);posts(out,path)
 mosaic(out,key)
