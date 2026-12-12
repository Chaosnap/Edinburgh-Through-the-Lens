"""Waverley Bridge entrance. The steel and laminate canopy is a ruled surface:
the rear follows the splayed door reveals, the leading edge the measured double
curve. A separate, narrower curve behind it carries the load."""
from terrace_lib import *
from scipy.interpolate import PchipInterpolator
# Orthogonal sections taken along Y. Paired profile values (x, OD).
WAVE=[(-2.685,-10.08,68.141),(-1.657,-9.537,68.335),(-.236,-9.189,68.531),
      (1.574,-9.083,68.725),(2.86,-9.174,68.632),(4.751,-9.512,68.251),
      (6.841,-10.421,67.587),(8.775,-11.028,67.082),(10.836,-11.192,66.867),
      (12.272,-11.18,66.815),(13.778,-11.113,66.902)]
FRONT=PchipInterpolator([q[0]for q in WAVE],[q[1:]for q in WAVE])
SEAT=PchipInterpolator([-2.685,-.318,1.85,4.46,7.941,10.36,13.778],
                      [66.501,66.612,66.302,66.155,66.089,66.193,66.372])
BEND=curve([KNEE,FAN,GATE,TAIL],1)
PLANE=curve(row(322203138)[:11],1)
ROOTS=[-2.685,-1.272,.213,1.85,3.531,5.241,6.977,8.673,10.36,12.026,13.778]
BAYS=sorted(ROOTS+[(a+b)*.5 for a,b in chain(ROOTS)])
DEPTH=[0.,.235,.473,.72,1.]
def rear(y):return BEND(y)+.122
def spot(y,d,off=.0):
 x,h=FRONT(y)
 k=rear(y)
 return k+(x-k)*d,y,float(SEAT(y)*(1-d)+h*d+.104*sin(pi*d)+off)
def canopy(out,path):
 # The glass panels are visually thin. Each is edged by its own channel
 # and a recessed EPDM gasket, with front caps over the sliding brackets.
 with out.begin(path,'Fan of green laminated lights')as m:
  R=rng('market ribs')
  for i,(a,b)in enumerate(chain(BAYS)):
   for j,(d,e)in enumerate(chain(DEPTH)):
    q=[spot(a+.008,d+.0026),spot(a+.008,e-.0026),spot(b-.008,e-.0026),spot(b-.008,d+.0026)]
    t=R.uniform(.917,1.024)
    # A shared edge gives the changing roof pitch a true plane break.
    m.face([q[0],q[1],q[3]],A,t,.139)
    m.face([q[1],q[2],q[3]],A,t,.139)
    if j==3:
     m.rod(spot(a,e,-.004),spot(b,e,-.004),.017,BR,6,square=True)
     m.rod(spot(a,e-.014,-.038),spot(b,e-.014,-.038),.041,AL,6,square=True)
    if j<3:
     m.rod(spot(a,e,-.046),spot(b,e,-.046),.035,'station_aluminium',6,square=True)
     m.rod(spot(a,e,-.002),spot(b,e,-.002),.014,CHAR,6,square=True)
     m.rod(spot(a,e,.012),spot(b,e,.012),.016,AL,5,square=True)
   # Clear cut glass projects past the silver perimeter.
   m.rod(spot(a,1.,-.028),spot(b,1.,-.028),.019,BR,5,square=True)
   for d in [.0,.715,.971]:
    m.rod(spot(a,d,-.126),spot(b,d,-.126),.051,H,8)
 with out.begin(path,'Silver rafters  ·  tapered flanges and gaskets',.002)as m:
  for i,y in enumerate(BAYS):
   main=(i%2==0)
   f=m.wall((rear(y),y),spot(y,1)[:2])
   for j,(a,b)in enumerate(chain(DEPTH)):
    h0=spot(y,a)[2];h1=spot(y,b)[2]
    d=a*f.L;e=b*f.L
    w=.077 if main else .042
    depth=.222 if main else .106
    v=(1.-a*.47)*depth;u=(1.-b*.47)*depth
    f.extrusion([(d,h0-v-.059),(e,h1-u-.059),(e,h1-.037),(d,h0-.037)],-.026,.026,H,.96,.135)
    for off,th,ma,width in [(-.047,.026,H,w),(-.017,.016,CHAR,w*.517),(.024,.013,AL,w*.684)]:
     f.beam((d,h0+off),(e,h1+off),-width,width,th,ma,.972,.126)
    f.beam((d,h0-v-.059),(e,h1-u-.059),-w,w,.022,H,.965,.163)
    for s in [.082,.884]if main else[.53]:
     x=f.L*(a+(b-a)*s);z=h0+(h1-h0)*s
     m.cyl(f.at(x),z+.013,z+.043,.021,AL,6)
   if main:
    f.block(-.13,.072,spot(y,.0)[2]-.414,spot(y,.0)[2]+.013,-.135,.131,Z)
    for b in [-.078,.078]:
     f.rod((-.024,b,spot(y,0)[2]-.269),(.113,b,spot(y,0)[2]-.269),.031,AL,6)
    # Tubular struts carry each pair of long overhangs.
    if 1<=i<=17:
     a=spot(y,.22,-.241);b=spot(y,.951,-.081);c=spot(y,.693,-.417)
     m.rod(a,c,.034,AL,8);m.rod(b,c,.031,AL,8)
     m.rod(c,spot(y,.693,-.124),.045,H,9)
     m.ball(c,.052,Z,8,5)
 with out.begin(path,'Bronze ridge  ·  curved glass support')as m:
  for n,(a,b)in enumerate(chain(BAYS)):
   m.rod(spot(a,.691,-.302),spot(b,.691,-.302),.069,CHAR,10)
   m.rod(spot(a,.69,-.306),spot(b,.69,-.306),.056,H,10)
  # Forks outside the clear flight. Two rear struts ride on the splayed walls.
  for j,(x,y,z,h,lo,hi)in enumerate([(-10.681,1.701,66.279,66.942,-1.272,3.531),
                                      (-12.476,9.593,65.013,65.327,6.977,10.36),
                                      (-10.746,12.911,65.013,65.414,12.026,13.778)]):
   p=(x,y)
   m.lathe(p,[(z-.14,.161),(z,.164),(z+.062,.169),(z+.084,.123),
              (z+.21,.117),(h-.17,.081),(h,.11),(h+.094,.099)],H,13,.94,.159)
   for r in [lo,hi]:
    q=spot(r,.691,-.292)
    m.rod((*p,h),q,.069,H,10,r2=.042)
    m.ball(q,.094,H,9,6)
    m.rod((q[0]-.121,q[1],q[2]),(q[0]+.123,q[1],q[2]),.025,Z,8)
   for a in seq(.0,tau,5)[:-1]:
    v=xyplus(p,a,.133)
    m.cyl(v,z+.048,z+.086,.014,AL,6)
 # Fine translucent rain gutter and two diagonal downpipes terminate at the walls.
 with out.begin(path,'Skew valley gutter and leader heads')as m:
  for a,b in chain(BAYS):
   m.rod(spot(a,.016,-.073),spot(b,.016,-.073),.081,AL,6,square=True)
  for y in [1.922,10.261]:
   p=spot(y,.0,-.03)
   m.pipe([p,shift(p,(1.,0.,-.36),.282),(p[0]+.273,p[1],64.099),(p[0]+.147,p[1],63.753)],.044,AL,7)
def bank(t,s):
 # Slight radial spread and shallow convex leading edges, matching the
 # measured 15-step drop and the skew of the bridge kerb.
 y=1.952+(9.361-1.952)*s+.176*t*(s-.5)
 return bridge(y)+.018-(3.713+.227*sin(pi*s))*t-.147*sin(pi*s)*sin(t*pi*.657),y
def stair_height(t,s):
 return (1.-t)*shoulder(*bank(.0,s))+t*MOUTH_FLOOR
def stair_pt(t,s,h=.0):return (*bank(t,s),stair_height(t,s)+h)
def stair(out,path):
 R=rng('bridge descent')
 with out.begin(path,'Fifteen stone treads  ·  bowed nosings',.0035)as m:
  for i in range(15):
   t=i/15.;u=(i+1)/15.
   for j in range(9):
    s=j/9+.00046;d=(j+1)/9-.00046
    p,q,r,v=bank(t,s),bank(t,d),bank(u,d),bank(u,s)
    a=stair_height(u,s);b=stair_height(u,d)
    # Rings are CCW in plan looking down. Filled risers under the inset nosing.
    ring=[p,q,r,v]
    def flight(ma,z,h,front=.0,tint=.917):
     if front:
      form=[bank(t,s),bank(t,d),bank(u+front,d),bank(u+front,s)]
     else:form=ring
     m.shell([[(*w,hh)for w,hh in zip(form,row)]for row in [z,h]],ma,tint,.184)
    flight(G,[MOUTH_FLOOR-.13]*4,[a-.033,b-.033,b-.033,a-.033])
    flight('terrace_ash',[a-.043,b-.043,b-.043,a-.043],[a,b,b,a],.0063,R.uniform(.818,1.131))
    for ax,bx,h,ma in [(-.0117,-.0041,.0017,GR),(.0018,.0068,-.0027,C)]:
     rr=[bank(u+ax,s),bank(u+ax,d),bank(u+bx,d),bank(u+bx,s)]
     m.shell([[(*w,z+dz)for w,z in zip(rr,[a,b,b,a])]for dz in [-.026,h]],ma,.877,.108)
  for s in [.031,.478,.522,.969]:
   handrail(m,[stair_pt(t,s,-.042)for t in [.0,.33,.66,.997]],.972,AL,True,.013)
  for s in [0.,1.]:
   for i in range(5):
    t=i/5.;u=(i+1)/5.
    a,b=stair_pt(t,s),stair_pt(u,s)
    f=m.wall(a[:2],b[:2]);z=a[2];h=b[2]
    f.extrusion([(-.008,MOUTH_FLOOR-.049),(f.L+.008,MOUTH_FLOOR-.049),
                  (f.L+.008,h+.184),(-.008,z+.184)],-.187,.189,G,.94,.167)
    f.extrusion([(.005,z+.168),(f.L-.005,h+.168),(f.L-.005,h+.254),(.005,z+.254)],-.208,.208,C,.99,.114)
 with out.begin(path,'Shallow entrance court  ·  granite mat and inset drainage',.003)as m:
  p=Polygon([bank(1.,t)for t in seq(.0,1.,18)]+[(-13.08,10.952),(-16.617,11.09),GATE,FAN,(-14.41,1.641)])
  p=p.buffer(.104,join_style='mitre').intersection(ENTRANCE)
  flag(m,p,MOUTH_FLOOR,HOUSE,317,.698,.601,ma='terrace_ash',tint=.889)
  f=HOUSE.swap(m)
  for u in [1.681,4.201,6.736]:
   f.block(u-1.171,u+1.17,MOUTH_FLOOR-.042,MOUTH_FLOOR+.018,.461,1.842,CHAR,.759,.191)
   for a in seq(.512,1.784,28):
    f.block(u-1.132,u+1.13,MOUTH_FLOOR+.013,MOUTH_FLOOR+.024,a-.011,a+.011,AL,.739,.202)
  f.block(.0,f.L,MOUTH_FLOOR-.034,MOUTH_FLOOR+.011,1.963,2.168,CHAR,.698,.187)
  battens(f,.0,f.L,MOUTH_FLOOR+.005,MOUTH_FLOOR+.019,2.063,Z,.023,.044,.095)
def foot(d):
 y=(GATE[1]-9.391+7./150-GATE[0]-sqrt(2.)*d)/(1.+1/150)
 return (bridge(y)+.025,y)
def runout(s,d):return lerp(RETURN.at(.0,d),foot(d),s)
def rz(s,d):return MOUTH_FLOOR+(shoulder(*foot(d))-MOUTH_FLOOR)*s
def ramp(out,path):
 with out.begin(path,'Folded access lane  ·  tar chips, channels and rails',.002)as m:
  for d,e in chain([.0,.161,.219,1.973,2.041,2.251]):
   ma=G if d==0 or d>2. else 'tar'if d==.219 else CHAR
   off=.019 if ma==G else .0
   for a,b in chain(seq(.0,1.,9)):
    ring=[(a,d),(a,e),(b,e),(b,d)]
    m.shell([[(*runout(s,u),h(s,u))for s,u in ring]for h in
             [lambda s,u:MOUTH_FLOOR-.087,lambda s,u:rz(s,u)+off]],ma,.881,.127)
  for d in [.223,2.096]:
   handrail(m,[(*runout(u,d),rz(u,d))for u in seq(.0,1.,6)],.963,AL,True,.038)
  a=foot(.0)
  # The wedge between the kerb and the last return is paved to the same level.
  p=Polygon([TAIL,foot(0.),(bridge(18.),18.)]).buffer(0.)
  if p.area>.0005:m.solid(p,MOUTH_FLOOR-.074,shoulder,'flagstone',.945,.122)
  # A rising wall separates the transfer lane from the staircase. Its exterior
  # face sits back from the through route by just over a metre.
  end=runout(.832,2.251)
  wing=cut([(-14.931,9.412),(-9.994,9.309),(-10.238,13.995),end,RETURN.at(.0,2.251)])
  m.solid(wing,MOUTH_FLOOR-.09,64.821,G,.834,.182)
  m.solid(wing.buffer(.074,join_style='mitre'),64.789,64.961,C,.864,.177)
  m.solid(wing.buffer(-.183,join_style='mitre'),64.934,65.013,'earth')
  bridgewalk=Polygon([(-9.994,9.309),(-10.238,13.995),end,foot(2.251),bank(.0,1.)]).buffer(0.)
  m.solid(bridgewalk,MOUTH_FLOOR-.09,liftz(shoulder,-.023),G,.847,.237)
  from terrace_deck import west_flags
  west_flags(m,bridgewalk)
  north=cut([KNEE,FAN,bank(1.,.0),bank(.0,.0),(bridge(1.78),1.78),(-10.46,1.54)])
  m.solid(north,MOUTH_FLOOR-.124,66.16,G,.973,.194)
  m.solid(north.buffer(.039,join_style='mitre'),66.11,66.279,C,.88,.121)

def vestibule(out,path):
 from terrace_doors import recess,tray,slat,railmark,arrow
 f0=HOUSE
 with out.begin(path,'Street entry  ·  three pairs of doors',.003)as m:
  f=f0.swap(m)
  recess(f,MOUTH_FLOOR,63.767,.014,.541,3,AL)
  f.block(-.061,f.L+.092,63.667,66.238,-.018,.322,G,.79,.177)
  # A deep air slot above the shopfront and a narrow glowing soffit.
  slat(f,.012,f.L-.014,64.984,66.014,.394,Z)
  f.block(-.123,f.L+.137,66.011,66.169,.063,.573,AL,.912,.141)
  tray(f,-.091,f.L+.112,.611,63.742,64.972,D,CHAR)
  f.sign('WAVERLEY',f.L*.5,.631,64.512,5.347,.423,HI,font='sans',extrude=.028,tracking=1.21)
  f.sign('M A L L',f.L*.5,.632,64.047,1.192,.223,HI,font='sans',extrude=.025,tracking=1.16)
  for a,b in [(1.374,3.44),(5.042,7.069)]:f.block(a,b,64.046,64.061,.611,.633,Z)
  for a,b in chain(seq(.131,f.L-.133,3)):
   f.block(a+.023,b-.027,63.698,63.732,.782,.913,'station_fluor',.901,.121)
   f.block(a-.015,b+.016,63.728,63.771,.217,.958,Z,.904,.123)
  for u in [1.572,4.26,6.916]:
   out.light(path,'Door spill',f.pos(u,.898,63.537),(1.,.811,.548),11.,.403,target=f.pos(u,1.421,MOUTH_FLOOR+.01),size=(2.132,.361))
 with out.begin(path,'Entrance fascia  ·  shop names and the station route',.003)as m:
  f=RETURN.swap(m)
  f.block(-.047,f.L+.024,MOUTH_FLOOR-.138,66.333,-.07,.046,D,.764,.149)
  n=10
  for j,(u,v)in enumerate(chain(seq(0.,f.L,n))):
   for i,(z,h)in enumerate(chain([61.143,61.836,62.536,63.232,63.936,64.644,65.347,66.021,66.306])):
    f.block(u+.005,v-.005,z+.006,h-.006,.028,.071,S,.962+.097*cos(i*7.6+j*4.11),.122+.126*(1.-i/8))
  f.block(-.061,f.L+.047,65.818,66.346,.037,.215,G,.846,.173)
  slat(f,.013,f.L-.012,65.817,66.219,.246,Z)
  labels=[('O A S I S',K,HI),('GLENEAGLES','station_fir',HI),('K F C','station_red',HI),('GAME','station_claret',HI),('McDonald’s','station_pine','station_gold')]
  edges=[.183,1.958,4.397,5.677,7.139,f.L-.173]
  for n,(u,v)in enumerate(chain(edges)):
   s,ma,ink=labels[n]
   tray(f,u+.016,v-.016,.346,64.761,65.839,ma,CHAR,t=.944)
   f.sign(s,(u+v)*.5,.373,65.329,v-u-.223,.202 if n in (1,4)else .322,ink,font='roman'if n==1 else'sans',extrude=.017)
   if n==1:f.sign('OF  SCOTLAND',(u+v)*.5,.373,65.085,1.184,.091,'station_gold',font='sans',extrude=.014)
  for x,h in [(1.417,62.04),(3.966,62.369),(6.907,62.797)]:
   f.block(x-.736,x+.739,h,h+1.338,.063,.119,CHAR)
   f.windowframe(x,h+.024,1.383,1.264,.029,.103,.144,AL)
   f.block(x-.648,x+.648,h+.075,h+1.242,.113,.121,'station_navy' if x<2 else 'station_claret'if x<5 else 'station_fir')
   title='ACCESS'if x<2 else'CITY'if x<5 else'FOOD'
   f.sign(title,x,.128,h+.958,.916,.176,HI,font='sans',extrude=.004)
   for j in range(7):f.block(x-.46,x+.371-j%3*.223,h+.32+.052*j,h+.331+.052*j,.122,.127,HI)
  # Low directional totem by the side of the access lane.
  g=m.wall((-9.996,9.37),(-10.238,13.995))
  for n,(u,v)in enumerate(chain(seq(.011,g.L-.005,5))):
   for z,h in [(62.566,63.184),(63.184,63.884),(63.884,64.61),(64.61,64.822)]:
    g.block(u+.005,v-.006,z+.004,h-.005,-.049,.052,S,.925+.101*cos(z*7.41+n*13.),.173)
  for x in [.699,g.L-.698]:g.block(x-.061,x+.059,64.79,65.941,-.417,-.286,CHAR)
  tray(g,.416,g.L-.417,-.149,65.086,65.929,D,AL)
  g.sign('Route through',g.L*.503,-.112,65.662,2.376,.181,HI,font='sans',extrude=.018)
  g.sign('to station',g.L*.428,-.112,65.336,1.851,.211,HI,font='sans',extrude=.018)
  x=g.L*.775;z=65.341
  g.block(x-.231,x+.231,z-.176,z+.176,-.164,-.121,'station_red')
  railmark(g,x,-.115,z,.174)
  arrow(g,.708,-.122,65.476,.151,HI,-1)
 with out.begin(path,'Raised stair flank  ·  spandrels and stone return',.004)as m:
  f=m.wall(KNEE,(-10.46,1.54))
  for i,(u,v)in enumerate(chain(seq(0.,f.L,4))):
   for j,(z,h)in enumerate(chain([63.592,64.337,65.027,65.726,66.196])):
    f.block(u+.004,v-.004,z+.006,h-.006,-.038,.084,S,.982+.074*sin(i*15.2+j*9.1),.18)
  tray(f,.631,f.L-.577,.152,64.46,65.716,D,CHAR)
  f.sign('WAVERLEY MALL',f.L*.5,.172,65.358,2.833,.228,HI,font='sans',extrude=.017,tracking=1.07)
  f.sign('Shops   ·   Food Court',f.L*.5,.171,64.916,2.217,.146,HI,font='sans',extrude=.015)
  f.sign('PRINCES STREET     /     EDINBURGH',f.L*.5,.171,64.693,2.81,.076,AL,font='sans',extrude=.008)
  # The inside face of the wedge is a panelled cheek to the descending flight.
  p=bank(.0,.0);q=FAN
  f=m.wall(p,q)
  for j,(u,v)in enumerate(chain(seq(0.,f.L,7))):
   for i,(z,h)in enumerate(chain(seq(61.198,66.175,7))):
    f.block(u+.005,v-.005,z+.006,h-.006,-.109,.127,S,.968+.102*sin(i*11.1+j*19.3),.166)
  tray(f,1.017,f.L-.526,.17,64.312,65.674,D,CHAR)
  f.sign('G L E N E A G L E S',f.L*.5,.191,65.209,3.691,.286,HI,font='roman',extrude=.021)
  f.sign('O F     S C O T L A N D',f.L*.5,.191,64.742,2.694,.155,'station_gold',font='sans',extrude=.014)
def main(out):
 path=out.group(PATH+' / Bridge entrance','Glass cowl over the 15 risers and the return lane. The rear curve is carried by the wall above the main entrance.',OSM='322203138 · 1482892274 · 1482892272 · 848395883')
 stair(out,path+' / Stone descent')
 ramp(out,path+' / Side ramp')
 vestibule(out,path+' / Doors and signs')
 canopy(out,path+' / Laminate canopy')
