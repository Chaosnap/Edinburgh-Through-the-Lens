"""St Giles, the crossing. Eight open masonry ribs support an octagonal lantern.
The vaulted form is modelled in the round, including oculi, vanes, voussoirs,
louvres and the little east stair-head. All dimensions in survey coordinates.
"""
from kirk_craft import *
from turning import Curve
from orders import scroll
RM='kirk_old'
LM='kirk_soot'
GILT='kirk_gilding'
RADIUS=4.527
DEPTH=4.643
TOP=118.871
def louvre(f,x,z,w,h):
 # Bell chamber, visible between the individual tilted boards.
 D=h-z
 f.block(x-w*.512,x+w*.512,z-.009,h+.04,-.814,-.758,'void')
 a=x-w*.443;b=x+w*.443
 n=13
 level=(D-.431)/n
 for u in [a,b]:f.block(u-.044,u+.044,z,h-.377,-.647,-.243,'umber',.912,.231)
 for k in range(n):
  Z=z+level*k
  half=(b-a)*.5*(.893 if k>n-2 else 1.)
  f.section(x-half,x+half,[(-.517,Z+.329),(-.24,Z+.029),(-.192,Z+.093),(-.474,Z+.39)],'kirk_louvre',1.131+.118*sin(k+4.),.132)
 f.block(x-w*.45,x+w*.45,z-.035,z+.03,-.613,.013,'lead')
 # The arcade is deeply recessed and has a very small cusp below the apex.
 a=crown(x,z-.012,w,h,.889,9)
 arch_trim(f,a,.147,.026,.472,RM,1.026,1)
 f.tube(inflate_path(a,.109),.02,.029,RM,7,.906,.166)
 p1=bez([(x+w*.376,h-.964),(x+w*.351,h-.579),(x+w*.135,h-.567),(x+w*.124,h-.692)],5)
 p2=bez([p1[-1],(x+w*.211,h-.412),(x+.11,h-.286),(x,h-.205)],4)
 p=p1+p2[1:]
 roc(f,p+[(2*x-u,v)for u,v in p[-2::-1]],.084,-.158,RM,.936,.189)
 f.tube(arc(x,h-.883,w*.362,10,0,pi,.281),-.213,.037,RM,6,.932,.243)
def underlight(f,x):
 z=107.176;h=111.884
 pts=crown(x,z,1.369,h,1.194,12)
 arch_trim(f,pts,.194,.068,.406,RM,.98,1)
 f.poly(Polygon(pts),-.46,-.336,'void')
 f.block(x-.064,x+.064,z,110.215,-.345,-.107,RM)
 for sign in [-1,1]:
  a=bez([(x,110.053),(x,110.623),(x+.355*sign,110.943),(x+.515*sign,111.258)],11)
  roc(f,a,.116,-.111,RM,.969,.223)
 for u in [x-.328,x+.328]:
  for k in range(7):f.block(u-.232,u+.232,z+.241+k*.365,z+.283+k*.365,-.335,-.233,'grime',.776,.265)
def crossing(out,path):
 from kirk_burn import skin_courses
 corners=rect(-RADIUS,-DEPTH,RADIUS,DEPTH)
 with out.begin(path,'Tower  ·  two stages of medieval masonry')as m,out.begin(path,'Bell chamber  ·  cusped lancets with individual louvres')as t:
  for i,(p,q)in enumerate(zip(corners,corners[1:]+corners[:1])):
   f=wall(m,p,q);g=f.swap(t);x=f.L/2
   openings=[head(x,107.161,1.394,111.927,1.2)]
   underlight(g,x)
   for u in [x-1.638,x,x+1.638]:
    z=112.949;h=117.672
    openings.append(head(u,z,1.296,h,.872))
    louvre(g,u,z,1.294,h)
   skin_courses(f,103.262,TOP,openings,'grey','sneck',1.019,baseZ=97.814,sills=[107.081,112.705,117.936,118.712],pipes=[.238,f.L-.233],exposure=.984,rich=0)
   g.section(-.126,f.L+.126,[(-.245,112.529),(.033,112.529),(.157,112.592),(.157,112.745),(.061,112.831),(-.176,112.831)],LM,.929,.218)
   g.section(-.111,f.L+.109,[(-.238,118.665),(.03,118.665),(.099,118.712),(.143,118.757),(.136,118.873),(-.291,118.883)],LM,.966,.195)
   for u in [x-2.459,x+2.458]:
    g.block(u-.148,u+.148,118.465,118.916,-.429,.156,RM,.833,.262)
    g.block(u-.097,u+.097,118.639,118.802,-.443,.495,'mossstone',.606,.24)
    g.block(u-.066,u+.066,118.784,118.833,.133,.507,'lead',.816,.252)
  z=118.92
  m.solid(site(corners).buffer(-.133,join_style=2),118.389,z,'lead',.871,.239)
  m.solid(site(corners).buffer(-.133,join_style=2),111.961,112.27,'room')
  m.solid(site(corners).buffer(-.133,join_style=2),103.005,104.116,'blackroom')
  # Very shallow lead falls direct water to paired gargoyles.
  for a,b in zip(corners,corners[1:]+corners[:1]):
   f=wall(t,a,b)
   t.face([f.pos(.1,-.126,z),f.pos(f.L-.097,-.113,z),(*CENTRE,z+.272)],'lead',.773,.318)
   t.rod(f.pos(.1,-.126,z+.018),(*CENTRE,z+.28),.041,'lead',7)
  for a in seq(0,tau,4)[:-1]:
   t.cyl(xyplus(CENTRE,a+pi/4+ANGLE,1.974),119.03,119.411,.062,'zinc',7)
def parapet(out,path):
 """Stone quatrefoils are pierced through individual tracery panels."""
 def panel(t,g):
  L=g.L;z=119.012
  n=5;r=L/(2*n)
  base=box(0,z-.138,L,z+.624)
  q=[]
  for k in range(n):
   x=L/n*(k+.5)
   base=base.union(Point(x,z+.772).buffer(1.06*r,quad_segs=9))
   q.append(quatrefoil(x,z+.766,r*.742,4,pi/2,16))
  g.poly(base.difference(unary_union(q)),-.342,.027,RM,.756,.32)
  g.section(.0,L,[(-.364,z-.13),(.096,z-.131),(.166,z-.044),(.15,z+.178),(.039,z+.252),(-.329,z+.251)],LM,.912,.303)
  g.section(.0,L,[(-.349,z+.214),(.048,z+.214),(.131,z+.311),(.109,z+.363),(.089,z+.412),(-.31,z+.419)],LM,.778,.341)
  # Inside weathering and sloped lead drip behind the outer carving, with a
  # handrail on the inner face. Seen from below, the quatrefoils remain open.
  g.section(.0,L,[(-.646,z-.124),(-.314,z-.128),(-.321,z+.676),(-.411,z+.714),(-.528,z+.895),(-.641,z+.993)],'lead',.563,.363)
  for k in range(n):
   x=L/n*(k+.5)
   g.tube(ngon(x,z+.766,r*.925,21),.038,.044,RM,6,.931,.264,True)
   path=list(q[k].buffer(.028,quad_segs=2).exterior.coords)
   g.tube(path[:-1],.016,.029,LM,5,.923,.287,True)
   for sign in [1,-1]:
    p=bez([(x,z+1.121),(x+.192*sign,z+1.164),(x+.317*sign,z+1.245),(x+.359*sign,z+1.438)],6)
    roc(g,p,.116,.065,LM,.954,.239)
    g.m.ball(g.pos(x+.351*sign,.019,z+1.411),.065,RM,6,3,.853,.204)
   if k:
    w=x-r
    g.block(w-.059,w+.058,z+.956,z+1.404,-.187,.034,RM,.902,.234)
    crest_finial(t,g.at(w,-.074),g.angle,z+1.387,.366,LM,.954,0)
  for u in [.097,L*.5,L-.089]:
   g.rod((u,-.568,z-.093),(u,-.567,z+1.613),.027,'iron',7)
  for h in [1.037,1.558]:
   g.rod((-.119,-.568,z+h),(L+.112,-.568,z+h),.022,'iron',7)
  # Each lancet carries its own cable bracket.
  for u in [r,3*r,5*r,7*r,9*r]:
   g.rod((u,-.587,z+.969),(u,-.589,z+1.029),.043,'iron',7)
   g.rod((u,-.587,z+1.029),(u,-.589,z+1.301),.014,'iron',7)
 for i,a in enumerate([ANGLE-pi/2,ANGLE,ANGLE+pi/2,ANGLE+pi]):
  f=face(None,CENTRE,a,DEPTH if i%2==0 else RADIUS,9.14)
  for k in [0,1]:
   if i==3 and k==1:continue
   x=4.57+(2*k-1)*2.177
   g=f.sub(x-1.906,x+1.906,.038)
   joint(out,path,'Crossing quatrefoils','Pierced balustrade  ·  fleurons',g.pos(0,0,118.779),g.angle,lambda m:panel(m,g.swap(m)))
def vane(m,p,z,r,a,flag=False):
 m.rod((*p,z-.089*r),(*p,z+.524*r),r*.023,GILT,7,1.092,.081)
 m.ball((*p,z+.133*r),r*.087,GILT,10,5,1.19,.123)
 if flag:
  t=m.wall(p,xyplus(p,a,1))
  loop=[(-.207,.401),(-.191,.295),(-.221,.211),(.061,.224),(.236,.305),(.034,.401)]
  t.extrusion([(r*x,z+r*y)for x,y in loop],-.013,.013,GILT,1.083,.078)
def rib(m,o,a,length,turn,flag=False,detail=1):
 """A single radial flying buttress. Arch soffits have continuous recessed rolls,
 with an outer skin of individually jointed voussoirs and stepped tas-de-charge.
 """
 f=m.wall(o,xyplus(o,a,length))
 # Local x points away from the crossing. Rib profile is on the right looking out.
 x=length
 z=118.862
 w=.795 if turn else .623
 b=.475 if turn else .343
 foot=x-(1.825 if turn else 1.168)
 c1=.789
 curve=bez([(foot,119.016),(foot+.171,122.639),(foot*.743+.318,124.956),(c1,126.638)],22)
 # Rib's chamfered inner offsets are separate arrises so light reads against sky.
 r=[(0,-w*.24),(0,w*.24),(.118,w*.319),(.167,w*.414),(.194,w*.432),(.307,w*.438),(.357,w*.467),(.398,w*.511),(.773,w*.511),(.828,w*.582),(.936,w*.582),(1.016,w*.461),(1.016,-w*.461),(.936,-w*.582),(.828,-w*.582),(.773,-w*.511),(.398,-w*.511),(.357,-w*.467),(.307,-w*.438),(.194,-w*.432),(.167,-w*.414),(.118,-w*.319)]
 sweep(f,curve,r,RM,.864,.28)
 for side in [-1,1]:
  front=side*w*.513
  a1=inflate_path(curve,.367);a2=inflate_path(curve,.805)
  for j in range(len(a1)-1):
   p,q=lerp(a1[j],a1[j+1],.011),lerp(a1[j],a1[j+1],.989)
   u,v=lerp(a2[j],a2[j+1],.011),lerp(a2[j],a2[j+1],.989)
   f.extrusion([p,q,v,u],front-.026,front+.026,RM,.781+.121*sin(j*1.47+2*side),.295)
  f.tube(inflate_path(curve,.264),side*w*.425,.046,LM,6,.859,.264)
  f.tube(inflate_path(curve,.151),side*w*.33,.047,RM,6,.907,.248)
  f.tube(inflate_path(curve,.807),side*w*.516,.039,LM,5,.878,.209)
 # Fill the haunch behind the curved support with dressed masonry, diminishing
 # to two separate points either side of the higher vane.
 edge=x-.4
 right=x+.331
 top=126.056 if turn else 125.981
 if turn:
  upper=[(x+.181,121.27),(x+.161,122.601),(x-.247,122.977),(x-.247,123.898),(x-.628,124.286),(x-.628,top-.24),(x-1.258,top-.201),(x-1.326,124.941),(x-1.599,124.66),(x-1.904,124.422),(x-2.591,124.936)]
 else:
  upper=[(x+.172,121.56),(x+.167,122.573),(x-.182,123.087),(x-.178,top-.271),(x-.81,top-.271),(x-.844,124.173),(x-1.316,124.125),(x-1.713,124.161)]
 start=inflate_path(curve,.406)
 # Intersect the rising curve before the final stepped block.
 poly=Polygon([(foot+.233,z),(x+.241,z),*upper,*start[16::-1]]).buffer(0)
 poly=poly.difference(Polygon(curve+[(0,126.686),(0,z),(foot,z)]).buffer(0))
 f.poly(poly,-b+.008,b-.008,LM,.906,.237)
 y=z
 R=rng('Fleche',x,turn)
 while y<top-.061:
  z2=min(y+R.uniform(.274,.382),top)
  piece=poly.intersection(box(0,y+.004,x+1.,z2-.003))
  if not piece.is_empty:f.poly(piece,-b-.004,b+.004,RM,R.uniform(.778,.985),R.uniform(.194,.364))
  y=z2
 # Projecting outer half-buttress remains visible below the parapet.
 end=x+.137
 for i,(k,z2,h) in enumerate([(118.235,118.832,.241),(118.832,119.662,.316),(119.662,120.476,.352),(120.476,121.342,.338),(121.342,121.992,.281),(121.992,122.381,.235)]):
  f.block(end-.653,end+h,k,z2,-b*.95,b*.95,RM,.73+.048*sin(i),.317)
  f.block(end-.31,end+h+.035,z2-.192,z2,-b*.985,b*.985,LM,.872,.27)
 if turn:
  # An outward-turned, bossed water spout on each corner.
  f.beam((x+.223,121.389),(x+.825,121.832),-.231,.231,.337,LM,.86,.314)
  crest_finial(m,f.at(x+.826),a,121.727,.982,LM,.866,0)
  stem=x-.956
  for k in range(2):
   u=x-.273-.385*k
   f.block(u-.237,u+.181,122.582+.982*k,122.964+.962*k,-.331,.331,RM,.866,.184)
 else:stem=x-.489
 f.block(stem-.317,stem+.312,top-.374,top,-.341,.341,RM,.913,.189)
 square(m,f.at(stem),a,top-.101,.701,.711,.191,LM,.92,.273)
 crocketed(m,f.at(stem),a,top+.076,1.229,.424,LM,5,4,.968,.219,1,False)
 vane(m,f.at(stem),top+1.335,1.202,a+.558,flag)
 # Centreline crest, a smaller pinnacle where each rib connects to the lantern.
 u=2.059 if turn else 1.792
 k=126.932-(u-1.9)*.435
 f.block(u-.267,u+.266,k-.796,k+.434,-.257,.259,RM,.879,.172)
 for s in [-1,1]:
  f.block(u-.242,u+.242,k-.156,k+.436,s*.267-.046,s*.267+.046,LM,.883,.257)
  f.rod((u+.197,s*.292,k-.352),(u+.197,s*.292,k+.46),.052,RM,5,.977,.201)
 square(m,f.at(u),a,k+.41,.611,.611,.137,LM,.948,.229)
 crocketed(m,f.at(u),a,k+.54,1.262,.384,RM,5,4,.858,.222,1,False)
 vane(m,f.at(u),k+1.775,.927,a+.441,False)
 # Small fleurons along the exposed ridge.
 hi=inflate_path(curve,.987)
 for v,z2 in [hi[16],hi[18],hi[20]]:crest_finial(m,f.at(v),a,z2-.031,.654,LM,.893,0)
def eaves(out,path):
 for i in range(8):
  turn=bool(i%2)
  x=(hypot(RADIUS,DEPTH)-.383 if turn else (DEPTH if i%4==0 else RADIUS)-.145)
  a=ANGLE-pi/2+i*tau/8
  # The south and east vanes are viewed against the northern side of the crossing.
  joint(out,path,('Flying buttress',turn,round(x,2)),'Crown  ·  diagonal flying buttress'if turn else 'Crown  ·  axial flying buttress',(*CENTRE,118.231),a,lambda m:rib(m,CENTRE,a,x,turn,not turn))
 # Small cylindrical stair-head protruding through the eastern parapet.
 with out.begin(path,'Crown  ·  turnpike stair-head')as m:
  p=xy(-4.121,-1.266)
  f=Curve(m,p,.916,0,tau)
  # Curved joints, narrow stair slits and an opening onto the lead deck.
  m.cyl(p,118.677,125.889,.789,'darkjoint',25,.638,.354)
  R=rng('stair')
  openings=unary_union([head(.015,118.771,.739,120.776,.456),head(f.L+.015,118.771,.739,120.776,.456),box(2.662,122.417,2.838,122.951),box(2.662,124.676,2.838,125.258)])
  raw=seq(118.844,125.923,18)
  for j,(z,h)in enumerate(zip(raw,raw[1:])):
   b=f.L/6;u=(j%2)*.5*b
   for k in range(-1,6):
    l=max(0.,u+.003+b*k);r=min(f.L,u-.003+b*(k+1))
    if r-l<.002:continue
    stone=box(l,z+.002,r,h-.003)
    t=R.uniform(.724,1.164);w=R.uniform(.173,.416);d=R.uniform(-.013,.015)
    if openings.intersects(stone):
     f.poly(stone.difference(openings),-.155,d,RM,t,w)
    else:f.block(l,r,z+.002,h-.003,-.155,d,RM,t,w)
   if j in (3,10,14):
    m.lathe(p,[(z,.896),(z+.061,.946),(z+.097,.938),(z+.153,.899)],LM,25,.893,.229)
  f.poly(head(.015,118.771,.739,120.776,.456),-.168,-.111,'umber',.639,.279)
  for k in range(-3,4):
   u=.097*k
   f.block(u-.045,u+.045,118.882,120.531-.034*abs(k),-.126,-.093,'kirk_fumed',R.uniform(.631,.969),.225)
  for z in [119.252,120.124]:f.block(-.32,.351,z,z+.045,-.114,-.052,'iron',.711,.296)
  for h in (122.417,124.676):
   f.block(2.648,2.863,h-.049,h+.017,-.033,.025,RM,.875,.214)
   f.block(2.657,2.846,h,h+.557,-.148,-.119,'void')
  m.lathe(p,[(125.792,.903),(125.857,.961),(125.906,.989),(126.036,1.001),(126.096,.931),(126.207,.809),(126.259,.771),(126.291,.556),(126.362,.384)],RM,25,.901,.217)
  m.lathe(p,[(126.363,.387),(126.414,.372),(126.469,.471),(126.521,.446),(126.531,.329)],LM,8,.858,.295,ANGLE)
  crocketed(m,p,ANGLE,126.476,1.346,.597,LM,6,4,.941,.259,1,False)
  vane(m,p,127.849,1.113,ANGLE+.652,False)
  # Cross ties between the stone ribs. Their centre ring is set below the
  # lantern. Radial flood lights occupy the inward side of each sector.
  m.pipe([(*xyplus(CENTRE,a,.138),121.235) for a in seq(0,tau,17)[:-1]],.018,'iron',6,.833,.188,True)
  m.cyl(CENTRE,121.21,121.264,.133,'iron',10,.916,.263)
  for i in range(8):
   a=ANGLE+i*pi/4
   dist=4.41 if i%2 else 3.181
   m.rod((*xyplus(CENTRE,a,.086),121.235),(*xyplus(CENTRE,a,dist+.351),121.354),.012,'iron',6,.914,.181)
   m.rod((*xyplus(CENTRE,a,dist-.139),121.355),(*xyplus(CENTRE,a,dist+.358),121.364),.022,'iron',6,.947,.182)
   p=xyplus(CENTRE,a,dist-.293)
   g=face(m,p,a+pi,0,.331)
   g.block(.005,.324,119.011,119.534,-.108,.059,'lead',.861,.216)
   g.section(-.034,.369,[(-.143,119.61),(-.077,119.732),(.159,119.573),(.097,119.407)],'iron',.882,.263)
   g.section(-.016,.341,[(-.075,119.733),(.17,119.589),(.169,119.56),(-.037,119.698)],'kirk_louvre',.946,.187)
def cock(m,p,z):
 # Anderson's weathercock, stem, two gilded globes and iron curls.
 m.cyl(p,z-.617,z+2.959,.039,GILT,8,.925,.146,r2=.034)
 for a,r in [(.513,.209),(1.41,.139)]:
  m.ball((*p,z+a),r,GILT,16,9,1.12,.081)
  m.cyl(p,z+a-r-.08,z+a+r+.067,r*.326,GILT,9)
 f=m.wall(p,xyplus(p,ANGLE+.741,1))
 pts=[(-.078,2.458),(.138,2.478),(.233,2.582),(.222,2.699),(.19,2.777),(.265,2.787),(.207,2.826),(.212,2.893),(.161,2.871),(.094,2.911),(.131,2.843),(.061,2.771),(.018,2.673),(-.086,2.628),(-.202,2.771),(-.368,2.814),(-.505,2.768),(-.556,2.622),(-.466,2.696),(-.315,2.706),(-.465,2.642),(-.521,2.556),(-.384,2.602),(-.285,2.593),(-.424,2.548),(-.497,2.461),(-.319,2.498),(-.222,2.479),(-.154,2.516)]
 f.poly(Polygon([(u,z+v)for u,v in pts]),-.034,.031,GILT,.968,.101)
 f.tube(bez([(-.188,z+2.568),(-.021,z+2.429),(.113,z+2.551),(.117,z+2.697)],11),.044,.016,GILT,6)
 f.rod((-.066,0,z+2.221),(-.089,0,z+2.616),.027,GILT,7)
 f.rod((-.066,0,z+2.236),(.072,0,z+2.587),.026,GILT,7)
def lantern(out,path):
 with out.begin(path,'Crown  ·  octagonal lantern and fleuron')as m,out.begin(path,'Weathercock  ·  spindles and two globes')as t:
  p=CENTRE;a=ANGLE+pi/8
  prof=[(126.45,.811),(126.575,.936),(126.718,1.224),(126.835,1.231),(126.894,1.361),(126.949,1.362),(127.005,1.284),(127.104,1.149),(128.014,1.146),(128.031,1.261),(128.114,1.288),(128.238,1.138),(128.299,.932),(128.45,.913),(128.518,.833),(129.856,.811),(129.967,.937),(130.142,.938),(130.211,.843),(130.324,.514),(132.198,.524),(132.299,.573),(132.395,.576),(132.487,.754),(132.606,.754),(132.691,.713),(132.743,.715),(132.769,.617)]
  m.lathe(p,prof,RM,8,.822,.257,a)
  m.cyl(p,126.446,126.591,.843,'grime',8,.631,.425,phase=a)
  for k in range(8):
   u=ANGLE+tau*k/8
   q=xyplus(p,u,1.152);r=xyplus(p,u,.769);g=face(m,p,u,1.052,.961)
   # Recessed ring of cusped panels.
   x=.48;z=127.485
   g.rod((x,.012,z),(x,.047,z),.357,'grime',15,.573,.308)
   g.tube(ngon(x,z,.366,16),.061,.067,RM,6,.793,.258,True)
   g.tube(list(quatrefoil(x,z,.308,4,pi/2,14).exterior.coords),.089,.049,RM,6,.935,.196,True)
   # Small elevations terminate the eight open ribs.
   m.lathe(q,[(126.472,.251),(126.843,.283),(126.945,.283),(127.091,.221),(127.879,.208),(127.974,.268),(128.161,.267)],RM,4,.907,.21,u+pi/4)
   square(m,q,u,128.113,.497,.477,.167,LM,.94,.275)
   crocketed(m,q,u,128.28,1.184,.336,RM,4,4,.915,.242,1,False)
   vane(t,q,129.448,.839,u+.351,False)
   m.lathe(r,[(128.163,.182),(128.359,.246),(128.555,.144),(129.871,.157),(130.079,.251),(130.228,.212),(130.283,.143)],RM,4,.87,.248,u+pi/4)
   m.cyl(r,128.444,130.17,.074,LM,7,.931,.269)
   crocketed(m,r,u,130.203,.748,.221,LM,4,4,.935,.247,1,False)
   rr=xyplus(p,u,.531)
   m.lathe(rr,[(130.149,.13),(130.334,.171),(130.491,.106),(132.119,.09),(132.231,.129),(132.332,.144)],RM,7,.902,.215,u)
   bloom(m,(*xyplus(p,u,.617),132.571),u,.413,LM,.94,.275,1)
   bloom(m,(*xyplus(p,u,.531),132.759),u,.376,LM,.977,.214,1)
  m.lathe(p,[(132.651,.611),(132.794,.632),(132.9,.532),(133.018,.442),(133.217,.384),(133.991,.265),(134.721,.188),(134.933,.139),(135.149,.125),(135.236,.061)],RM,8,.993,.193,a)
  for k in range(4):
   u=ANGLE+k*pi/2
   f=face(t,p,u,.017,1.49)
   for side in [-1,1]:
    pts=[]
    for v in seq(0,pi*2.52,17):
     r=.163-.0178*v
     pts.append((.745+side*(.568+r*sin(v)),133.78+r*cos(v)))
    f.tube([(.746+side*.294,134.114),(.745+side*.394,133.988),*pts],.315,.028,GILT,5)
   m.rod((*xyplus(p,u,.476),133.115),(*xyplus(p,u,.143),134.922),.044,LM,6,.914,.238,r2=.019)
  cock(t,p,135.193)
def build(out,parent):
 path=out.group(parent+' / The lantern','St Giles crossing and crown. Two stages of lancets, eight flying buttresses and a weathercock above the octagonal stone lantern.',OSM='1576188742',HES='LB27381',Bearing='165.35° reference axis, cathedral locally rotated -5.75°')
 crossing(out,path)
 parapet(out,path)
 eaves(out,path)
 lantern(out,path)
