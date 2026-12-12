"""The north front and terrace of the Bank on the Mound.
The HES register, site photograph and roof heights inform the silhouette
seen between the ironwork. Only the returns facing the junction are needed.
"""
from craft import *
from geography import ways,buildings
from earthworks import grade,walk
from joinery import Light,sash
from stone import mould,voussoirs,tooth
from roofscape import pitched,finial
from bridge_structure import segment
from shapely.ops import unary_union

BASE=79.54
O=(119.316,209.496)
ANGLE=-.0793
FRONT=Wall(None,O,xyplus(O,ANGLE,1.))
SAND='dress'
def terrace(m):
 p=ways[225306455][0]
 f=m.wall(p[3],p[4]);L=f.L
 R=rng('Mound cut')
 # The slope behind the pilasters is replaced with a continuous terrace
 # to just below the cap. The road datum comes from the shared centreline.
 f.block(-.061,L+.054,64.442,BASE-.606,-21.642,-.167,'mass',.704,.344)
 f.block(-.061,L+.054,BASE-.732,BASE-.003,-21.642,-.449,'garden_step',.744,.266)
 f.block(-.20,L+.13,64.485,BASE-.719,-.341,.036,'courses',.872,.342)
 k=24
 for j,l in enumerate(seq(.076,L-.073,k)):
  h=walk(*f.at(l,.681))-.092
  if j:
   # Rock-cut plinth and the lighter stone between the uprights.
   segment(f,x-.028,l+.023,v-.92,h-.92,1.461,-.297,.218,'whinstone',.794,.49)
   segment(f,x-.118,l+.055,v+.472,h+.472,.242,-.181,.271,'aged',.781,.421)
   f.extrusion([(x+.423,v+.645),(l-.421,h+.645),(l-.421,BASE-1.298),(x+.423,BASE-1.298)],-.046,.096,'ashlar',R.uniform(.739,.941),.318)
  # Peddie and Kinnear's rusticated strips are always horizontal, even
  # as each adjoining face changes height on the climb.
  f.block(l-.493,l+.493,h-1.244,BASE-1.174,.029,.363,'smoke',.876,.369)
  f.block(l-.616,l+.616,h-.191,h+.991,-.102,.473,'mass',.878,.441)
  f.block(l-.653,l+.653,h+.902,h+1.186,-.18,.51,'aged',.897,.294)
  y=BASE-1.63
  while y>h+1.174:
   f.block(l-.527,l+.527,max(h+1.163,y-.231),y,-.062,.433,'vermiculated',R.uniform(.758,1.005),.367)
   y-=.626
  f.block(l-.542,l+.542,BASE-1.707,BASE-1.493,-.123,.448,'dressdark')
  f.block(l-.673,l+.673,BASE-1.493,BASE-1.267,-.187,.521,'aged')
  x,v=l,h
 f.band(BASE-1.284,.42,.443,'dressdark',-.21,L+.272,-.281,.78,.276)
 mould(f,-.264,L+.274,BASE-.881,1.186,'dress',.369,'cornice',.913,.357)
 f.band(BASE-.291,.354,.768,'garden_cap',-.061,L,-.681,.912,.286)
 # Turned stone balusters. The same small column is linked at the clear
 # way between each pair of dies, including the return against the pavilion.
 for j in range(k):
  x=L*j/k;b=L*(j+1)/k
  if b<4.12:continue
  x=max(4.084,x)
  f.block(x-.222,x+.217,BASE+.017,BASE+1.092,-.017,.417,SAND,.886,.238)
  f.block(x-.281,x+.271,BASE+.977,BASE+1.137,-.076,.489,'dressdark')
  for o in seq(x+.344,b-.364,max(1,round((b-x-.634)/.324))):
   p0=f.at(o,.215)
   m.lathe(p0,[(BASE+h,r)for h,r in [(.051,.109),(.236,.112),(.462,.064),(.666,.095),(.888,.061),(.958,.117)]],'smoke',5,.853,.208,caps=False)
 f.band(BASE+.021,.183,.417,'dressdark',4.181,L,.007)
 f.band(BASE+.928,.174,.447,'coping',4.054,L,-.043)
 battered_foot(f)
 # Return of the western end towards Bank Street. It disappears behind the offices.
 g=m.wall(p[4],p[6])
 g.block(-.181,g.L,65.694,BASE,-13.629,.146,'ashlar',.842,.36)
 g.band(BASE-.558,.579,.433,'smoke',back=-.708)
def archbay(g,z,h,rise,w,ma='ashlar',trim='dress'):
 x=g.L*.5
 p=Polygon(arcwindow(x,z,w,z+h-rise,rise,12))
 shape=box(-.027,z-.654,g.L+.024,z+h+.694).difference(p)
 g.poly(shape,-.487,.006,ma,.878,.206,reveal=trim)
 # The stone arch has real depth on all four returns.
 path=arc(x,z+h-rise,w*.5,11,rz=rise)
 outer=arc(x,z+h-rise,w*.5+.226,11,rz=rise+.238)
 voussoirs(g,path,outer,trim,.092,-.238,.964,.094)
 for s in [-1.,1.]:
  u=x+s*(w*.5+.13)
  g.block(u-.13,u+.13,z-.05,z+h-rise,-.187,.113,trim,.936)
  g.block(u-.197,u+.197,z+h-rise-.102,z+h-rise+.068,-.193,.199,'dressdark')
 mould(g,-.119,g.L+.111,z+h+.266,.829,'dress',.042,'cornice',.976,.257)
def pavilion(m,i):
 shape=buildings[i][0].buffer(0)
 p=list(shape.simplify(.039).exterior.coords)
 if not shape.exterior.is_ccw:p=p[::-1]
 m.solid(shape,65.231,BASE+.252,'ashlar',.962,.332)
 for a,b in zip(p,p[1:]):
  g=m.wall(a,b)
  if g.L<3.:continue
  archbay(g,BASE+.297,4.423,1.228,2.53)
  g.band(BASE+.177,.214,.183,'smoke',-.017,g.L+.024)
  g.band(BASE+5.443,.242,.077,'smoke',-.049,g.L+.046)
 m.solid(shape.buffer(.088,join_style=2),BASE+5.271,BASE+5.592,'dress',.853)
 pitched(m,shape,BASE+5.568,.915,hip=2.04,ma='tiles',shade=.731,rich=0)
 for p0 in p[:-1]:finial(m,p0,BASE+5.501,.946,'aged',6)
def stone_arc(f,x,z,w,h,t,ma):
 for k in range(12):
  a=pi*k/12
  b=pi*(k+1)/12
  f.extrusion([(x+r*cos(p),z+y*sin(p))for p,r,y in [(a,w,h),(a,w+t,h+t),(b,w+t,h+t),(b,w,h)]],-.266,.108,ma,.86,.312)

def column(f,x,d,z,h,r=.449):
 p=f.at(x,d)
 f.m.lathe(p,[(z+y,r*R)for y,R in [(.0,1.235),(.274,1.24),(.382,1.074),(.62,1.014),(h-.83,.794),(h-.761,.87),(h-.717,.871),(h-.236,1.43),(h-.137,1.446),(h,1.288)]],SAND,8,.886,.22)
 f.block(x-r*1.47,x+r*1.47,z+h-.161,z+h+.059,d-r,d+r,SAND)

def bankface(f,wider=False,central=False,corner=False):
 # Basement, rusticated ground floor and the high banking hall.
 x=f.L*.5
 w=1.693 if corner else 2.144 if not wider else 2.578
 v=[Light(x,80.519,w*.776,3.273,2,1,'sash','bare'),
    Light(x,86.039,w,4.507,3,1,'sash','bare'),
    Light(x,93.229,w,5.437,3,1,'sash','bare',1.125 if not corner else .381)]
 openings=unary_union([a.poly()for a in v])
 for i,(z,h,ma,t)in enumerate([(77.844,84.737,'whinstone',.903),(84.741,91.404,'courses',1.109),(91.404,100.123,'ashlar',1.034)]):
  area=box(-.028,z,f.L+.032,h).difference(openings)
  f.poly(area,-.497,.022,ma,t,.233,reveal=SAND)
  if i==1:
   for y in seq(z+.432,h-.273,9):
    for k in [-1.,1.]:
     a,b=(.0,x-w/2-.166)if k<0 else (x+w/2+.166,f.L)
     f.block(a,b,y-.091,y+.104,-.085,.092,'vermiculated',1.072,.317)
 for i,a in enumerate(v):
  sash(f,a,0,trim=False)
  side=a.w/2+.105;top=a.z+a.h-a.rise
  f.block(x-side-.132,x+side+.132,a.z-.17,a.z-.018,-.183,.213,'dressdark',.968,.17)
  for s in [-1.,1.]:
   u=x+side*s
   f.block(u-.114,u+.114,a.z,top,-.186,.164,SAND,1.074)
  if not a.rise:
   f.block(x-side-.121,x+side+.129,top,top+.192,-.116,.172,SAND,.889,.23)
   f.extrusion([(x-.232,top),(x+.218,top),(x+.313,top+.488),(x-.312,top+.488)],-.134,.267,'smoke')
  else:
   stone_arc(f,x,top,a.w/2,a.rise,.321,'dress')
   for s in [-1.,1.]:
    f.block(x+s*side-.232,x+s*side+.241,top-.193,top+.115,-.096,.253,'dressdark')
 for z,k in [(84.282,1.069),(91.069,1.44),(99.684,1.448)]:
  mould(f,-.093,f.L+.093,z,k,'dress',.118,'cornice',.937,.217)
 if f.L>3.6:tooth(f,.11,f.L-.107,99.801,max(6,round(f.L/.28)),SAND,.412,.199,.162)
 # The upper terrace sees only the roof balustrade and the small attic windows.
 h=104.515 if central else 102.324
 wing=box(-.027,100.071,f.L+.026,h)
 if corner:
  light=Light(x,100.651,1.213,1.174,2,1,'sash','bare')
  wing=wing.difference(light.poly());sash(f,light,0)
 f.poly(wing,-.679,.017,'courses',.958,.221)
 mould(f,-.09,f.L+.09,h-.385,.942,'dress',.022,'cornice')
 if central or wider:
  for u in [.39,f.L-.39]:
   column(f,u,.151,91.793,7.983,.462)
   column(f,u,.037,85.073,6.153,.377)
  for j in seq(x-w/2-.079,x+w*.5+.079,8):
   f.rod((j,.284,85.242),(j,.284,86.584),.057,'smoke',6,r2=.094)
  f.block(x-w*.5-.251,x+w*.5+.251,86.444,86.664,.091,.428,'dress')
def rolled_roof(m,p,base,r,h,ma='copper',gilded=False):
 # Profile based on the north silhouette, with a real radial lantern and finial.
 tall=gilded

 profile=[(base+h*y,r*x)for y,x in [(.0,1.014),(.079,1.018),(.142,.992),(.386,.932),(.582,.836),(.789,.651),(.897,.519),(.978,.334),(1.,.294)]]
 m.lathe(p,profile,ma,20 if tall else 12)
 for a in seq(.0,tau,10 if tall else 8)[:-1]:
  m.pipe([(*xyplus(p,a,u+.016),z)for z,u in profile],.06 if tall else .043,'lead'if tall else 'soot',5)
 if tall:
  z=base+h
  m.lathe(p,[(z+.001,1.338),(z+.281,1.407),(z+.531,1.111),(z+2.965,1.126),(z+3.057,1.336),(z+3.242,1.052),(z+3.681,.521)],SAND,8)
  for a in seq(.0,tau,8)[:-1]:
   q=xyplus(p,a,1.166)
   m.cyl(q,z+.301,z+3.16,.138,'smoke',6)
   f=m.wall(q,xyplus(p,a+pi*.25,1.166))
   f.extrusion(arcwindow(f.L/2,z+.626,.534,z+2.548,.227,7),.038,.101,'glass')
  m.lathe(p,[(z+3.625,.453),(z+4.368,.263),(z+4.968,.311),(z+5.079,.11)],'gold',9)
  m.ball((*p,z+5.282),.174,'gold',7,4,rz=.284)
  m.rod((*p,z+4.856),(*xyplus(p,1.408,.463),z+5.478),.078,'gold',5)
 else:
  finial(m,p,base+h-.049,1.411,'smoke',6)
def towers(m,s):
 # First return of the two flanking wings and their open lanterns. The T-plan
 # is cut after the visible north-facing depth of the domes.
 x=-21.429 if s<0 else 21.62
 a=-16.018 if s<0 else -15.854
 f=FRONT.swap(m)
 g=f.sub(x-3.127,x+3.127,a)
 g.block(-.127,g.L+.122,77.627,102.245,-6.578,-.403,'ashlar',1.056,.268)
 bankface(g,corner=True)
 pts=[f.at(x+u,a+d)for u,d in [(-3.127,.0),(3.127,.0),(3.127,-6.3),(-3.127,-6.3)]]
 for p,q in zip(pts,pts[1:]+pts[:1]):
  y=m.wall(p,q)
  archbay(y,101.625,4.099,1.584,3.29,'courses')
  for u in [.412,y.L-.416]:column(y,u,.157,101.363,4.503,.321)
 g.block(-.144,g.L+.183,106.351,106.693,-6.44,.113,'dress')
 rolled_roof(m,f.at(x,a-3.126),106.632,3.092,3.562,'zinc',False)
 for u in [x-.463,x+.463]:
  f.block(u-.918,u+.918,84.721,85.029,a-1.,a+.431,'smoke')
def north(out,root):
 path=out.group(root+' / Back of the Mound','The bank above the Market Street retaining wall. Only the northward silhouette, arcades, sections and terminal pavilions.',HES='LB28263')
 with out.begin(path,'Doric retaining wall over the carriageway',OSM='225306455')as m:
  terrace(m)
 with out.begin(path,'Open-arched pavilions  ·  both ends of the balustrade')as m:
  for uid in (289588213,289588218):pavilion(m,uid)
 with out.begin(path,'Bank  ·  five central bays and first returns',OSM='26564169')as m:
  F=FRONT.swap(m)
  for j,(a,b,d)in enumerate([(-16.432,-8.329,-1.986),(-8.329,-3.563,-.958),(-3.563,3.564,.011),(3.564,8.498,-1.013),(8.498,16.513,-2.205)]):
   f=F.sub(a,b,d)
   h=104.481 if 0<j<4 else 102.316
   f.block(.0,f.L,77.12,h,-22.521-d,-.448,'ashlar',.974,.179)
   bankface(f,wider=j==2,central=0<j<4,corner=j in (0,4))
   f.block(-.08,.123,77.78,h,-1.469,-.042,'courses',.94,.177)
   f.block(f.L-.134,f.L+.061,77.78,h,-1.462,-.045,'courses',.949,.172)
   if j in (0,4):
    s=1 if j==0 else -1
    x=.698 if s==1 else f.L-.698
    for u in [x,x+s*.736]:
     column(f,u,.126,91.93,7.918,.461)
    m.lathe(f.at(x+s*1.566,-4.293),[(102.1,1.09),(102.591,1.267),(103.72,1.078),(104.379,.733),(105.439,.651)],'smoke',7)
  # Rounded return bays are clipped into the more distant east and west towers.
  for s in [-1.,1.]:
   x=s*16.593
   m.lathe(F.at(x,-16.458),[(78.112,3.462),(84.93,3.468),(85.27,3.657),(85.37,3.401),(91.167,3.405),(91.879,3.601),(92.088,3.389),(99.864,3.394),(100.33,3.681),(100.625,3.307),(102.289,3.307)],'ashlar',14,.983,.271)
   F.block(x-3.98,x+3.98,77.943,102.184,-22.523,-16.26,'mass')
   side=m.wall(F.at(x,-2.33 if s>0 else -13.274),F.at(x,-13.274 if s>0 else -2.33))
   for u in [2.151,5.443,8.775]:
    for y in [80.279,86.06,93.47]:
     side.block(u-.876,u+.865,y-.199,y+3.602,-.253,.019,'dressdark')
     side.block(u-.75,u+.751,y,y+3.397,.014,.059,'glass')
     side.block(u-.039,u+.038,y,y+3.403,.054,.086,'sash')
     side.block(u-.872,u+.874,y+1.724,y+1.788,.054,.087,'sash')
   for y in [84.412,91.143,99.736]:mould(side,.0,side.L,y,1.073,SAND,.011,'cornice')
   towers(m,s)
  # Broken segmental pediment and raised attic above the central hall.
  F.block(-6.418,6.418,104.331,106.11,-14.131,-.863,'courses')
  F.block(-3.073,3.073,100.268,106.491,-2.421,.094,'ashlar')
  for l,r in [(-8.51,-4.312),(4.316,8.721)]:
   for x in seq(l+.147,r-.14,8):F.rod((x,-.816,104.397),(x,-.815,105.446),.076,'dress',5,r2=.107)
   F.block(l,r,105.37,105.633,-1.474,-.619,'dress')
  for s in [-1.,1.]:
   x=s*1.716;column(F,x,.348,100.441,4.482,.364)
   F.block(x-.377,x+.377,104.932,105.396,-.171,.693,'smoke')
   for k in [0,1,2]:
    F.beam((s*4.327,105.488+k*.16),(s*.075,107.579+k*.142),-2.495,.654,.233,'dress')
  F.extrusion([(-4.037,105.416),(4.037,105.416),(0,107.579)],-4.971,.121,'courses')
  F.extrusion(arcwindow(0,101.739,2.479,104.19,.764,9),.138,.171,'glass')
  F.block(-.042,.042,101.78,104.886,.164,.214,'sash')
  F.block(-1.22,1.22,103.285,103.353,.164,.214,'sash')
  finial(m,F.at(0,.27),107.818,1.101,'dress',7)
  for u in [-6.798,6.791]:
   F.block(u-1.219,u+1.219,104.382,107.725,-14.122,-9.692,'mass')
   F.block(u-1.348,u+1.351,107.556,107.874,-14.227,-9.538,SAND)
 with out.begin(path,'Copper dome  ·  octagonal lantern')as m:
  p=FRONT.at(.17,-16.297)
  m.lathe(p,[(100.71,5.781),(105.387,5.781),(105.873,5.911),(106.294,5.647),(108.891,5.655),(109.145,5.828),(109.397,5.381)],'courses',8,.973,.249,phase=pi/8)
  for a in seq(.0,tau,8)[:-1]:
   f=m.wall(xyplus(p,a-pi/8,5.827),xyplus(p,a+pi/8,5.827))
   f.tube(ngon(f.L/2,107.713,.802,12),-.064,.133,SAND,6,closed=True)
   f.face(ngon(f.L/2,107.713,.791,12),-.034,'glass')
  rolled_roof(m,p,109.371,5.461,8.861,'copper',True)


def battered_foot(f):
 # The coarse terrain falls diagonally from the top of the wall towards the
 # road. Keep a continuous rock-faced plinth just above that triangulation.
 # The broadest battered courses occur below the two middle runs of pilasters.
 # All distances are local to the north side of the terrace.
 R=rng('Mound toe')
 shape=[(82.59,1.249,1.67),(93.24,1.423,1.932),(96.05,2.958,3.84),
        (101.971,3.033,4.283),(104.621,1.981,3.946),(108.438,1.716,3.476),
        (110.894,2.613,4.317),(114.04,3.168,5.036),(116.258,3.217,5.392),
        (118.015,3.217,5.392),(119.975,2.613,2.503),(126.28,2.813,1.997),
        (128.479,1.169,1.531),(141.232,1.127,1.398),(145.721,2.108,2.613),
        (149.639,2.118,2.731),(151.528,1.593,1.692)]
 X,W,H=np.asarray(shape).T
 def frame(u):
  x,y=f.at(u)
  v=grade(x,.083*x+187.69)
  return v,np.interp(x,X,W),np.interp(x,X,H)
 def section(u):
  z,w,h=frame(u)
  return [(-.216,z-.691),(w,z-.641),(w,z+.228),(.416,z+h),(-.218,z+h)]
 points=sorted(set([*seq(-.069,f.L+.218,48),*[(x-f.a[0])/f.ux for x,_,_ in shape]]))
 for a,b in zip(points,points[1:]):
  if b-a<.0001:continue
  rings=[[f.pos(u,d,z)for d,z in section(u)]for u in (a,b)]
  f.m.shell(rings,'whinstone',.792,.46,reverse=True)
  # Separate coping blocks and interrupted bands of darker rock at the toe.
  za,wa,ha=frame(a);zb,wb,hb=frame(b)
  segment(f,a,b,za+ha-.101,zb+hb-.101,.174,-.088,.529,'garden_hollow',.812,.312)
  if b-a<.159:continue
  low=.318
  while min(ha,hb)>low+.119:
   rings=[]
   for u in [a+.004,b-.004]:
    z,w,h=frame(u)
    hi=min(low+.341,h-.089)
    def point(j,d):return f.pos(u,w+(.416-w)*(j-.228)/(h-.228)+d,z+j)
    rings.append([point(low,-.094),point(low,.029),point(hi,.057),point(hi,-.083)])
   f.m.shell(rings,R.choice(['mass','station_basalt','gothic','station_setts']),R.uniform(.647,.981),R.uniform(.331,.679),reverse=True)
   low+=.365
