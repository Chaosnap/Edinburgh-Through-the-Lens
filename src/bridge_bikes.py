"""Cycle hire on Waverley Bridge circa 2019. One linked bike with shaped skirt,
front lock casting and individually built spokes. Older commuters share the racks.
"""
from craft import *
from bridge_rail import rounded
from bridge_junction import disc
from bridge_furniture import decal
from earthworks import walk
AL='bridge_aluminium';STEEL='bridge_chrome';STEEL2='bridge_dingy'
BLACK='bridge_cycle';RUBBER='bridge_tread';BURNT='bridge_maroon';GOLD='bridge_bolt'
BLUE='bridge_fleetblue';WHITE='bridge_signwhite';RED='bridge_cherry'
def tyre(f,x,z,r=.323,width=.021,commuter=False):
 # Three nested circles for tyre carcass, rim and rolled bead. Both hub flanges
 # receive crossing spokes and a valve stem emerges through the inner rim.
 for rad,w,d,ma,n in [(r-width,width,0,RUBBER,10),(r-2*width-.004,.011,0,AL,8)]:
  f.tube(arc(x,z,rad,44,0,tau),d,w,ma,n,closed=True)
 for side in [1,-1]:
  f.tube(arc(x,z,r-width-.006,42,0,tau),side*(width-.0011),.0022,STEEL2 if commuter else 'bridge_patchgrey',5,closed=True)
  f.rod((x,side*.028,z),(x,side*.038,z),.026,STEEL,14)
  f.rod((x,side*.034,z),(x,side*.053,z),.016,STEEL2,11)
  f.rod((x,side*.051,z),(x,side*.071,z),.008,STEEL,7)
 for i in range(28):
  side=1 if i%2 else -1
  a=tau*i/28;start=a+(.423 if (i//2)%2 else -.423)
  rt=r-2*width-.011
  p=(x+.024*cos(start),.032*side,z+.024*sin(start))
  q=(x+rt*cos(a),0,z+rt*sin(a))
  f.rod(p,q,.00115,STEEL,4)
  if not i%7:f.rod(lerp(p,q,.918),q,.002,STEEL2,5)
 f.rod((x,-.029,z),(x,.029,z),.022,STEEL2,12)
 f.rod((x+.074,0,z-.218),(x+.089,0,z-.264),.0032,RUBBER,6)
 if commuter:
  pts=[(x-.207,z+.07),(x-.143,z+.041),(x-.132,z+.06),(x-.203,z+.109)]
  f.extrusion(pts,-.005,.005,'bridge_ochre')
def fender(f,x,z,r,start,end,width=.035,ma=STEEL2):
 # Rolled half-round section, flat ends and a separate polished bead either side.
 row=[]
 for theta in seq(start,end,20):
  profile=[]
  for d,u in [(-1,0),(-.85,.009),(-.44,.016),(.44,.016),(.85,.009),(1,0),(.89,-.0032),(.4,.011),(-.4,.011),(-.89,-.0032)]:
   profile.append(f.pos(x+(r+u)*cos(theta),d*width,z+(r+u)*sin(theta)))
  row.append(profile)
 f.m.shell(row,ma)
 for d in [-width,width]:f.tube(arc(x,z,r,22,start,end),d,.0032,AL,6)
def shaped_saddle(f,x,z,old=False):
 m=f.m
 # Internal rails with clamped nose under a sculpted leather shell.
 for s in [-1,1]:
  f.m.pipe([f.pos(x+u,v*s,z+h)for u,v,h in [(-.106,.04,-.029),(-.073,.028,-.052),(-.048,.022,-.049),(.069,.019,-.033),(.116,.01,-.028)]],.0045,STEEL,6)
 f.rod((x,-.042,z-.054),(x,.042,z-.054),.011,AL,8)
 rings=[]
 for u,w,h,r in [(-.134,.014,.004,.017),(-.128,.049,.004,.019),(-.117,.071,.005,.025),(-.084,.082,.003,.028),(-.045,.071,0,.026),(-.013,.052,-.004,.024),(.033,.031,-.007,.022),(.107,.026,-.004,.017),(.129,.017,-.004,.014),(.139,.006,-.006,.007)]:
  rings.append([f.pos(x+u,w*cos(a),z+h+r*sin(a))for a in seq(0,tau,10)[:-1]])
 start=len(m.f);m.shell(rings,'mahogany' if old else 'bridge_tread',reverse=True)
 m.round.append((start+1,len(m.f)-1))
 if old:
  for s in [-1,1]:
   for u,v in [(-.109,.074),(-.082,.082),(-.059,.076)]:
    m.ball(f.pos(x+u,s*v,z+.001),.0044,GOLD,6,4)
def drivetrain(f,x,z,rear,ma=BLUE,hire=True,ang=.51):
 wheel=.09 if hire else .087
 # Crank bearings and a pair of cranks at opposite angles.
 f.rod((x,-.075,z),(x,.076,z),.038,ma,16)
 if hire:
  f.beam((x,z),(rear,z+.01),-.075,.063,.092,ma)
  f.rod((x,-.069,z),(x,.068,z),.102,ma,22)
  for s in [-1,1]:
   f.rod((x,.066*s,z),(x,.075*s,z),wheel,AL,22)
   for i in range(5):
    a=1.257*i
    p=x+.058*cos(a);h=z+.058*sin(a)
    f.rod((p,.073*s,h),(p,.077*s,h),.019,BLACK,8)
 else:
  # Circular open chainring, jockey wheel and a single continuous chain.
  f.tube(arc(x,z,wheel,26,0,tau),.068,.0072,STEEL,7,closed=True)
  for i in range(5):
   a=tau*i/5-1.17
   f.rod((x,.068,z),(x+wheel*cos(a),.068,z+wheel*sin(a)),.009,AL,6)
  f.rod((rear,.043,z+.052),(rear,.056,z+.052),.041,STEEL2,16,r2=.034)
  f.rod((rear,.069,z+.067),(rear+.054,.07,z-.039),.012,BLACK,7)
  f.rod((rear+.054,.05,z-.039),(rear+.054,.076,z-.039),.018,STEEL2,9)
  chain=arc(x,z,wheel,14,-pi/2,pi/2)+arc(rear,z+.052,.041,10,pi/2,pi*1.36)+arc(rear+.052,z-.041,.023,7,pi*.9,pi*1.54)
  f.tube(chain,.062,.0032,STEEL2,5,closed=True)
 if not hire:pedals(f,x,z,ang)
def pedals(f,x,z,ang):
 for s in [-1,1]:
  target=(x+s*.164*cos(ang),s*.085,z+s*.164*sin(ang))
  f.rod((x,.081*s,z),target,.015,STEEL,8,r2=.011)
  u,d,h=target
  f.rod((u,d,h),(u,s*.151,h),.008,STEEL2,7)
  r=s*.134
  f.windowframe(u,h-.013,.093,.029,.007,r-.042,r+.042,RUBBER)
  for y in [-.035,.035]:f.block(u-.045,u+.045,h-.007,h+.009,r+y-.003,r+y+.004,BLACK)
  for y in [-.046,.046]:f.block(u+y-.002,u+y+.002,h-.006,h+.006,r-.029,r+.027,'bridge_ochre')
def lever(f,x,d,z,sign,r=.118):
 # Curved lever pivot with a rubber grip and steel clamp.
 f.rod((x,d,z),(x,d+sign*r,z),.017,RUBBER,9)
 for k,r0,w,ma in [(0,.019,.021,AL),(.011,.019,.021,RUBBER),(.096,.019,.007,RUBBER),(.116,.02,.006,BLACK)]:
  f.rod((x,d+sign*k,z),(x,d+sign*(k+w),z),r0,ma,9)
 t=sign
 f.rod((x,d,z),(x+.046,d+.012*t,z-.013),.012,STEEL,7)
 f.rod((x+.04,d+.012*t,z-.013),(x+.056,d+.083*t,z-.032),.0068,STEEL,7)
 f.rod((x+.056,d+.083*t,z-.032),(x+.05,d+.098*t,z-.034),.0047,STEEL,7)
def carrier(f,front,z):
 # Hollow front basket, bent rail, horizontal wire bottom and bolted front plate.
 centre=front-.028
 for h,r,w in [(.897,.117,.158),(.918,.127,.168),(1.078,.153,.205),(1.108,.156,.204)]:
  loop=rounded(centre,0,r*2,w*2,.041)
  f.m.pipe([f.pos(x,d,z+h)for x,d in list(loop.exterior.coords)[:-1]],.01 if h>1 else .008,AL,7,closed=True)
 for s in (-1,1):
  for t in (-1,1):
   x=centre+s*.106;d=.135*t
   f.rod((x,d,z+.882),(centre+.145*s,.181*t,z+1.098),.012,AL,7)
  f.rod((front-.159,.033*s,z+.822),(front+.009,.046*s,z+.894),.015,STEEL2,8)
 for u in seq(-.104,.104,6):f.rod((centre+u,-.148,z+.898),(centre+u,.148,z+.898),.0049,STEEL2,6)
 q=f.m.wall(f.at(centre,0),f.at(centre,-1))
 q.block(-.129,.129,z+.941,z+1.072,.133,.154,STEEL)
 q.block(-.118,.118,z+.95,z+1.064,.153,.157,RED)
 q.rod((0,.075,z+.898),(0,.133,z+.898),.03,BLACK,12)
 disc(q,0,z+.898,.135,.022,'bridge_opal',.012,12)
def skirt(f,rear,z):
 # Top area of each casing is a pressed shield following the arc of the mudguard.
 # Clipped shapes form the early cycle-hire livery and remain editable separately.
 x=rear
 fender(f,rear,z,.339,.078,2.931,.039,'bridge_columnridge')
 outer=Polygon(arc(x,z,.347,24,.034,2.871)+[(x-.265,z+.073),(x-.136,z+.075),(x-.039,z+.007),(x+.319,z+.016)])
 for s in (-1,1):
  g=f.sub(0,s)
  from shapely.affinity import scale
  def orient_shape(shape):return scale(shape,s,1.,origin=(0,0))
  g.poly(orient_shape(outer),.028,.044,'bridge_columnridge')
  core=outer.buffer(-.019,resolution=3)
  g.poly(orient_shape(core),.044,.045,RED)
  # Coloured wedges matching the rental fleet graphics.
  p=(x-.036,z+.129)
  for i,(a,b,ma)in enumerate([(-.25,.08,'bridge_rose'),(.074,.532,'bridge_ochre'),(.53,.798,'bridge_gold'),(-1.538,-.249,'bridge_sky'),(-2.753,-1.537,'bridge_grass'),(-3.519,-2.742,'bridge_rose')]):
   face=core.intersection(Polygon([p]+arc(*p,.691,8,a,b)))
   g.poly(orient_shape(face),.045+i*.0004,.0454+i*.0004,ma)
  g.rod((s*(x-.317),.042,z+.123),(s*(x-.246),.042,z+.223),.008,RED,7)
  g.rod((s*x,.054,z),(s*x,.068,z),.023,STEEL2,11)
 q=f.m.wall(f.at(x),f.at(x,1))
 q.block(-.041,.041,z+.073,z+.133,.329,.373,BLACK)
 q.poly(rounded(0,z+.104,.067,.045,.012),.361,.377,'bridge_cherry')
def transport(g,side,z):
 # Inclined, narrow single-stroke livery drawn in the plane of the down tube.
 letters={'A':['00273750','1343'],'B':['00074756554303','4352514000'],
  'D':['00073756513000'],'E':['57070050','0343'],'F':['570700','0343'],
  'G':['56471706011040515333'],'H':['0007','5057','0353'],
  'I':['2720'],'N':['00075057'],'O':['061747565140100106'],
  'P':['00074756544303'],'R':['00074756544303','2350'],
  'S':['564717060514435251401001'],'T':['0757','2720'],'U':['070110405157']}
 phrase='TRANSPORT FOR EDINBURGH'
 ang=1.13849 if side==1 else pi-1.13849
 cx=side*.269;cy=z+.639
 def pt(k,u,v):
  x=k*.01477+u*.00205-.176;y=v*.00294-.01
  return (cx+x*cos(ang)-y*sin(ang),cy+x*sin(ang)+y*cos(ang))
 for k,c in enumerate(phrase):
  if c==' ':continue
  for stroke in letters[c]:
   coords=[pt(k,int(u),int(v))for u,v in zip(stroke[::2],stroke[1::2])]
   for p,q in zip(coords,coords[1:]):g.beam(p,q,.0581,.0589,.00226,BLUE)
 for u in [-.006,.003,.011]:
  g.beam((side*.169,z+.445+u),(side*.189,z+.445+u+.002),.06,.061,.0031,WHITE)
def shared_cycle(m,f,z):
 for x in [-.541,.536]:tyre(f,x,z+.323)
 rear=-.541;front=.536;ax=z+.323;bb=-.102
 fender(f,front,ax,.339,.512,3.43,.043,'bridge_columnridge')
 skirt(f,rear,ax)
 for s in [-1,1]:
  # Chainstay and sloped seat-stay around the rear skirt.
  f.rod((rear,s*.06,ax),(bb,s*.046,z+.292),.022,BLUE,8)
  f.rod((rear,s*.059,ax),(-.247,s*.019,z+.737),.015,BLUE,8)
  f.rod((front,s*.064,ax),(front-.075,s*.044,z+.664),.023,AL,9,r2=.028)
  f.rod((front-.068,s*.046,z+.638),(.422,s*.015,z+.751),.029,AL,9)
  f.rod((front-.066,s*.047,z+.632),(front-.073,s*.044,z+.657),.0305,STEEL2,9)
  f.rod((front,s*.075,ax),(front,s*.063,ax),.021,AL,10)
 # Seat-tube, adjustable stem and formed single downtube.
 f.rod((bb,0,z+.291),(-.255,0,z+.775),.024,BLUE,10)
 f.rod((-.251,0,z+.773),(-.282,0,z+.896),.018,AL,10)
 f.rod((-.247,0,z+.754),(-.258,0,z+.791),.027,STEEL,10)
 shaped_saddle(f,-.281,z+.932)
 f.m.pipe([f.pos(x,0,z+h)for x,h in [(-.102,.293),(.008,.298),(.084,.329),(.144,.378),(.198,.466),(.374,.842)]],.058,BLUE,12)
 f.rod((.418,0,z+.751),(.351,0,z+.982),.063,BLUE,12,r2=.057)
 f.rod((.364,0,z+.923),(.339,0,z+1.017),.059,AL,12)
 f.rod((.35,0,z+.982),(.331,0,z+1.061),.032,STEEL2,11)
 # Laminate lozenges along the down tube and silver inventory tags.
 for s in (-1,1):
  g=f.sub(0,s)
  path=LineString([(s*.176,z+.437),(s*.346,z+.806)])
  g.poly(path.buffer(.035,resolution=6),.048,.058,WHITE)
  disc(g,s*.181,z+.445,.06,.021,BLUE,.004,12)
  transport(g,s,z)
  g.block(-.012,.012,z+.298,z+.336,.06,.061,AL)
  # Sweep bar and brake hardware.
  f.m.pipe([f.pos(a,s*d,z+h)for a,d,h in [(.335,.0,1.038),(.333,.05,1.056),(.301,.099,1.091),(.266,.134,1.096),(.213,.168,1.091)]],.023,AL,9)
  lever(f,.214,.153*s,z+1.092,s)
 m.ball(f.pos(.331,0,z+1.073),.034,STEEL2,12,6,rz=.026)
 # Lever-activated front lock and weather seals over the fork.
 f.poly(rounded(.647,z+.665,.164,.104,.022),-.057,.057,BLACK)
 for r,h in [(.06,.068),(.049,.079),(.025,.085)]:
  for s in (-1,1):
   g=f.sub(0,s)
   disc(g,.651*s,z+.635,h,r,STEEL2 if h>.069 else 'bridge_tread',.02,12)
 carrier(f,front,z)
 drivetrain(f,bb,z+.296,rear)
def hire_labels(f,z,i):
 pedals(f,-.102,z+.296,[.584,1.144,0.,-.537,-.898,.024,0.,1.487,1.906][i])
 for s in [-1,1]:
  g=f.sub(0,s)
  g.sign('JUST',s*(-.544),.049,z+.591,.107,.037,WHITE,font='sans',extrude=.0009)
  g.sign('EAT',s*(-.544),.049,z+.543,.081,.037,WHITE,font='sans',extrude=.0009)
  g.sign(str(10172+i*7),s*(-.386),.077,z+.302,.094,.019,WHITE,font='narrow',extrude=.0008)
 t=f.m.wall(f.at(.508),f.at(.508,-1))
 for msg,h in [('JUST',1.029),('EAT',.978)]:t.sign(msg,0,.159,z+h,.116,.038,WHITE,font='sans',extrude=.001)
def docks(out,path):
 # Slender paired lock arches face the carriageway. One in three is empty.
 with out.begin(path,'Hire  ·  docking loops',.0016)as m:
  for i,y in enumerate(seq(146.279,151.869,8)):
   x=-4.402-.008*i
   z=walk(x,y);p=(x,y)
   f=m.wall(p,xyplus(p,pi/2,1))
   f.block(-.132,.132,z-.065,z+.042,.083,.19,STEEL2)
   f.block(-.132,.132,z-.042,z+.001,-.199,.083,STEEL2)
   for s in [-1,1]:
    u=.101*s
    f.block(u-.037,u+.037,z-.046,z+.044,-.199,.142,STEEL2)
    f.block(u-.023,u+.023,z+.038,z+.742,-.055,.053,AL)
    f.block(u-.027,u+.027,z+.047,z+.124,-.083,.071,STEEL2)
    for d in [-.141,.131]:m.cyl(f.at(u,d),z+.044,z+.058,.009,STEEL,6)
   f.poly(Polygon(arc(0,z+.738,.124,13)+arc(0,z+.738,.078,13,pi,0)),-.055,.053,AL)
   f.block(-.081,.081,z+.704,z+.766,-.055,.053,AL)
   for s in [-1,1]:
    g=f.sub(0,s)
    disc(g,0,z+.761,.06,.044,BLUE,.01,16)
    g.sign(f'{i+1}',0,.062,z+.76,.027,.037,WHITE,font='sans',extrude=.0008)
   if i in (2,6):continue
   q=(x-.641,y+.004*cos(i*1.737));a=.017*sin(i*1.453)
   if i==0:
    with out.begin(path,'Pashley  ·  city hire',origin=(*q,z),prototype='Bridge · Pashley')as j:shared_cycle(j,j.wall(q,xyplus(q,0,1)),z)
   else:out.repeat(path,'Pashley  ·  0%d'%(i+1),'Bridge · Pashley',(*q,z),a)
   hire_labels(m.wall(q,xyplus(q,a,1)),z,i)

def city_icon(f,x,z,width,d,ma=WHITE):
 k=width/1.799
 for u in [-.558,.558]:
  f.tube(arc(x+u*k,z,.307*k,14,0,tau),d,.028*k,ma,5,closed=True)
 for pts in [[(-.558,0),(-.161,.395),(.374,.391),(-.036,-.035),(-.558,0)],
             [(-.036,-.035),(-.194,.502)],[(-.306,.499),(-.104,.499)],
             [(.558,0),(.312,.598),(.472,.598)]]:
  f.tube([(x+u*k,z+h*k)for u,h in pts],d,.029*k,ma,5)
def hire_marker(out,path):
 # Rounded information totem between the bins and the first hire cycle.
 p=(-5.805,145.136);a=.031;z=walk(*p)
 with out.begin(path,'Waverley hire  ·  route plaque',.0017)as m:
  f=m.wall(p,xyplus(p,a,1))
  for u in [-.192,.192]:
   m.cyl(f.at(u),z-.106,z+.931,.034,BLACK,10)
   m.cyl(f.at(u),z-.013,z+.022,.061,STEEL2,10)
  f.poly(rounded(0,z+1.04,.639,.91,.168),-.041,.043,BLACK)
  f.poly(rounded(0,z+1.04,.581,.828,.13),-.045,.047,'bridge_paint')
  for s in [-1,1]:
   g=f.sub(0,s)
   city_icon(g,0,z+1.237,.343,.054,BLACK)
   g.sign('CYCLE HIRE',0,.055,z+1.068,.473,.057,BLACK,font='sans',extrude=.0012)
   g.block(-.291,.291,z+.911,z+1.011,.044,.05,BLUE)
   g.sign('Waverley Bridge',0,.056,z+.961,.492,.048,WHITE,font='narrow',extrude=.0012)
   for i in range(3):
    u=(i-1)*.156
    disc(g,u,z+.825,.052,.048,BLUE,.006,14)
    g.sign(str(i+1),u,.056,z+.825,.021,.039,WHITE,font='sans',extrude=.0009)
    g.sign(['hire','ride','return'][i],u,.056,z+.719,.117,.031,BLACK,font='narrow',extrude=.0009)
def bars(f,z,style):
 # Handlebars, levers, cables and a rain-darkened bell.
 drop=style==1
 f.rod((.334,0,z+.853),(.32,0,z+.961),.015,STEEL,9)
 f.rod((.316,0,z+.929),(.417,0,z+.979),.016,BLACK if drop else STEEL,8)
 for s in (-1,1):
  if drop:
   f.m.pipe([f.pos(.414,.009*s,z+.978),f.pos(.413,.173*s,z+.978),f.pos(.436,.202*s,z+.974),f.pos(.478,.203*s,z+.957),f.pos(.492,.203*s,z+.947)],.014,BLACK,9)
   f.tube([(.48,z+.95),(.506,z+.932),(.516,z+.91),(.512,z+.884),(.494,z+.856),(.436,z+.831),(.37,z+.829)],.203*s,.017,RUBBER,8)
   f.rod((.468,.206*s,z+.943),(.523,.206*s,z+.961),.011,STEEL2,7)
   f.rod((.519,.206*s,z+.95),(.539,.206*s,z+.851),.0053,AL,6)
   u=.521;d=.206;h=.951
  else:
   f.m.pipe([f.pos(x,t*s,z+v)for x,t,v in [(.417,-.007,.979),(.404,.064,.979),(.368,.119,1.028),(.333,.17,1.029)]],.012,STEEL,8)
   lever(f,.333,.161*s,z+1.029,s)
   u=.365;d=.165;h=1.008
  f.m.pipe([f.pos(x,t*s,z+v)for x,t,v in [(u,d,h),(u+.067,d*.864,h-.047),(.508,.112,.851),(.501,.033,.783),(.427,-.039,.733),(.364,-.028,.772)]],.0021,BLACK,5)
 f.m.ball(f.pos(.369,.114,z+1.057),.024,STEEL2 if drop else GOLD,9,6,rz=.017)
def basket(f,z):
 # Mesh basket with soldered wires and two brackets either side of the fork.
 k=.615
 for h,r,w in [(.716,.108,.126),(.741,.114,.137),(.906,.134,.179),(.934,.139,.183)]:
  loop=rounded(k,0,2*r,2*w,.028)
  f.m.pipe([f.pos(x,d,z+h)for x,d in list(loop.exterior.coords)[:-1]],.006 if h>.93 else .004,BLACK,6,closed=True)
 for s in [-1,1]:
  for u in seq(-.085,.085,7):
   f.rod((k+u,s*.127,z+.718),(k+u*1.25,s*.18,z+.932),.0018,BLACK,4)
   f.rod((k+.107*s,u,z+.718),(k+.137*s,u*1.57,z+.932),.0018,BLACK,4)
   if s==1:f.rod((k+u,-.129,z+.717),(k+u,.128,z+.717),.002,BLACK,4)
  f.rod((.532,s*.066,z+.336),(k+.056,s*.101,z+.717),.0055,AL,6)
  f.rod((.394,s*.024,z+.781),(k-.1,s*.074,z+.781),.007,BLACK,6)
 for u,w,h in [(.578,.357,.749),(.65,.375,.801),(.543,.27,.776)]:
  f.rod((u,-w*.313,z+h),(u,w*.282,z+h+.014),.024,'palewood' if u<.6 else 'bridge_olive',8)
def luggage(f,z):
 # Rear carrier, simple wire attachment and a flap-over canvas pannier.
 for d in [-.072,-.036,.036,.072]:
  f.rod((-.735,d,z+.722),(-.317,d,z+.722),.005,STEEL2,6)
 for u in [-.704,-.491,-.352]:
  f.rod((u,-.074,z+.722),(u,.074,z+.722),.005,STEEL2,6)
 for s in (-1,1):
  for u in [-.701,-.302]:
   f.rod((-.531,.067*s,z+.349),(u,.072*s,z+.719),.005,STEEL2,6)
  f.rod((-.321,.072*s,z+.719),(-.225,.031*s,z+.717),.005,STEEL2,6)
  f.poly(rounded(-.708,z+.693,.078,.033,.009),.074*s-.009,.074*s+.009,RED)
 loop=rounded(-.533,z+.543,.311,.328,.037)
 f.poly(loop,.076,.193,'bridge_olive')
 f.tube(list(loop.exterior.coords)[:-1],.192,.006,RUBBER,6,closed=True)
 f.poly(rounded(-.524,z+.677,.347,.117,.029),.063,.209,'bridge_olive')
 for u in [-.632,-.413]:
  f.block(u-.013,u+.013,z+.511,z+.737,.205,.218,RUBBER)
  f.windowframe(u,z+.582,.041,.041,.005,.211,.224,STEEL2)
  f.rod((u,.084,z+.719),(u,.208,z+.733),.012,BLACK,6)
 f.block(-.621,-.418,z+.441,z+.458,.192,.196,'bridge_patchgrey')
def commuter(m,f,z,style):
 # Distinct geometry and colours for three older bikes. City, racer and sports.
 ma=[BLACK,'bridge_cobalt',BURNT][style];step=style==0
 rear=-.531;front=.532;ax=z+.338;bb=-.081
 for x in (front,rear):tyre(f,x,ax,.338,.017 if style==1 else .02,True)
 if style!=1:
  for x,a,b in [(front,.996,3.61),(rear,.437,3.332)]:fender(f,x,ax,.353,a,b,.026,BLACK)
  for s in [-1,1]:
   f.rod((rear,.061*s,ax),(rear-.354,.026*s,ax+.041),.003,STEEL,5)
   f.rod((front,.061*s,ax),(front-.337,.026*s,ax-.073),.003,STEEL,5)
 for s in [-1,1]:
  f.rod((rear,.063*s,ax),(bb,.021*s,z+.289),.011,ma,8,r2=.014)
  f.rod((rear,.061*s,ax),(-.23,.013*s,z+.767),.008,ma,7,r2=.012)
  f.m.pipe([f.pos(x,.059*s,z+h)for x,h in [(front,.338),(.489,.381),(.46,.487),(.407,.703)]],.013,ma if style else STEEL,7)
  f.rod((.411,.059*s,z+.69),(.398,.021*s,z+.714),.019,ma,8)
 f.rod((bb,0,z+.293),(-.241,0,z+.802),.018,ma,9)
 f.rod((-.241,0,z+.784),(-.28,0,z+.914),.014,STEEL,9)
 f.rod((-.23,0,z+.756),(-.246,0,z+.806),.022,STEEL2,9)
 shaped_saddle(f,-.276,z+.946,style!=1)
 f.rod((.401,0,z+.693),(.336,0,z+.875),.022,ma,9)
 for a,h in [(.4,.7),(.349,.847)]:
  f.rod((a,0,z+h),(a-.007,0,z+h+.019),.024,STEEL2,10)
 f.rod((bb,0,z+.289),(.384,0,z+.743),.022,ma,9)
 f.rod((-.137 if step else -.231,0,z+(.468 if step else .762)),(.351,0,z+.821),.016,ma,9)
 if style:
  f.m.pipe([f.pos(x,.021,z+h)for x,h in [(-.524,.052+.323),(-.254,.786),(.323,.837),(.363,.829)]],.0025,BLACK,5)
  for t in (.18,.27,.36,.48):
   a=lerp((bb,0,z+.289),(.384,0,z+.743),t);b=lerp((bb,0,z+.289),(.384,0,z+.743),t+.026)
   f.rod(a,b,.023,WHITE if style==1 else 'bridge_gold',10)
 bars(f,z,style)
 drivetrain(f,bb,z+.289,rear,ma,False,[-.838,1.122,2.711][style])
 if step:basket(f,z)
 if style!=1:luggage(f,z)
def private_rack(out,path):
 with out.begin(path,'Sheffield  ·  galvanised loops and locks')as m:
  for i,y in enumerate([153.428,154.632,155.861,157.075]):
   x=-4.819-.013*i
   p=(x,y);z=walk(*p);f=m.wall(p,xyplus(p,.016,1))
   for k in [-.411,.411]:
    m.cyl(f.at(k),z-.036,z+.031,.064,STEEL2,10)
    m.cyl(f.at(k),z+.029,z+.05,.033,AL,10)
   top=[(-.411,z-.037)]+arc(-.309,z+.648,.102,7,pi,pi/2)+arc(.309,z+.648,.102,7,pi/2,0)+[(.411,z-.03)]
   f.tube(top,0,.025,STEEL2,10)
   f.rod((-.408,0,z+.378),(.413,0,z+.378),.016,AL,8)
   for k in (-.411,.411):
    m.cyl(f.at(k),z+.471,z+.525,.026,'bridge_patchgrey',11)
   if i==1:continue
   style={0:0,2:1,3:2}[i];s=-1 if i==2 else 1
   p=f.at(.007,s*.116)
   a=[.026,pi-.095,-.021][style]
   z=walk(*p)
   with out.begin(path,['City  ·  basket and pannier','Racer  ·  drop bars','Commuter  ·  oxblood'][style],origin=(*p,z))as j:
    q=j.wall(p,xyplus(p,a,1))
    commuter(j,q,z,style)
    # Lean onto the hoop. Apply the rotation to all physical parts together.
    lean=.091
    new=[]
    for v in j.v:
     u,d=q.local(v);h=v[2]-z
     new.append(q.pos(u,d*cos(lean)-h*sin(lean),z+d*sin(lean)+h*cos(lean)))
    j.v=new
   # Locks pass through the frame and under the steel rail.
   if i==0:
    m.pipe([f.pos(u,d,z+h)for u,d,h in [(-.089,.104,.368),(-.137,.15,.42),(-.185,.115,.489),(-.18,.027,.468),(-.146,-.049,.416),(-.109,-.05,.363),(-.078,-.007,.318),(-.079,.061,.333)]],.012,RUBBER,6,closed=True)
    f.rod((-.142,.154,z+.437),(-.098,.12,z+.377),.021,'bridge_red',7)
   else:
    t=f.sub(0,s)
    for k in [-.263,-.176]:t.rod((k,-.049,z+.698),(k,.125,z+.831),.0095,BLACK,7)
    t.rod((-.306,.126,z+.831),(-.139,.126,z+.831),.018,'bridge_ochre',8)
    t.rod((-.267,-.05,z+.7),(-.173,-.05,z+.7),.01,BLACK,7)
def main(out,root):
 path=out.group(root+' / Cycles','Period cycle hire rank and four Sheffield stands. Bespoke frames, spoked wheels, locks and mudguards.')
 docks(out,path);hire_marker(out,path);private_rack(out,path)
