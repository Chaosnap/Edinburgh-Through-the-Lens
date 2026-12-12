"""7 Cockburn Street. Stone pilasters, spoons and bending iron frames.
Hand-set remnants of the confectioner's sign on the buff ground."""
from shop import *
from math import atan2
def fold(f,x,d,z,angle=0,ma='pub_elm',frame='pub_ink',open=True):
 # Centre of chair at x,d. Local d-positive is the front.
 c=cos(angle);s=sin(angle)
 g=f.m.wall(f.at(x-.24*c,d+.24*s),f.at(x+.24*c,d-.24*s))
 g=g.sub(0,.48,0)
 for l in [.058,.423]:
  for k in [-1,1]:
   g.rod((l+k*.014,k*.214,z+.021),(l+k*.014,-k*.164,z+.441),.013,frame,7)
   g.m.ball(g.pos(l+k*.014,k*.211,z+.022),.021,'pub_dark',7,4)
  g.rod((l,-.164,z+.384),(l,-.264,z+.863),.012,frame,8)
  g.rod((l-.028,0,z+.258),(l+.038,0,z+.258),.016,'pub_brass',8)
 for i in range(5):
  y=-.18+i*.076
  g.block(.042,.441,z+.435,z+.461,y,y+.071,ma,.843+.063*cos(i))
 for i in range(3):
  h=z+.644+.077*i;y=-.222-.016*i
  g.block(.046,.435,h,h+.067,y-.014,y+.011,ma,.779+.084*i)
  for u in [.078,.403]:g.m.ball(g.pos(u,y+.014,h+.033),.005,'pub_brass',6,3)
 g.rod((.059,.144,z+.149),(.416,.144,z+.149),.009,frame,6)
 g.rod((.054,-.177,z+.101),(.427,-.177,z+.101),.008,frame,6)
def bench(f,x,d,z,L=.991,high=.461,ma='pub_elm',steel='pub_ink',detail=1):
 a=x-L/2;b=x+L/2
 for i in range(3):
  y=d-.177+i*.121
  f.block(a,b,z+high-.029,z+high,y,y+.117,ma,.928+.049*sin(i))
  if detail:
   for u in [a+.096,b-.096]:f.m.cyl(f.at(u,y+.048),z+high-.006,z+high+.002,.004,'chrome',6)
 for p in [a+.076,b-.076]:
  for y in [d-.141,d+.142]:
   f.block(p-.015,p+.016,z-.081,z+high-.005,y-.016,y+.016,steel)
  f.block(p-.018,p+.018,z+high-.092,z+high-.028,d-.178,d+.182,steel)
 f.block(a+.042,b-.053,z+.174,z+.199,d-.011,d+.013,steel)
def cup(m,p,z,ma='ivory',s=1.):
 m.lathe(p,[(z+u*s,w*s)for u,w in [(0,.033),(.014,.034),(.026,.043),(.061,.051),(.068,.051),(.071,.048),(.064,.045),(.042,.039)]],ma,14)
 m.cyl(p,z+.039*s,z+.058*s,.045*s,'pub_milk',14)
 m.pipe([(p[0]+s*(.049+.019*cos(a)),p[1],z+s*(.039+.016*sin(a))) for a in seq(-1.924,2.208,9)],.005*s,ma,6)
def plants(f,x,d,z,r=.157):
 y=f.at(x,d)
 for u in seq(.1,.1+tau,3)[:-1]:
  a=(y[0]+r*cos(u),y[1]+r*sin(u),z+.051)
  f.m.rod(a,f.pos(x,d,z+.511),.0048,'pub_linen',5)
 f.m.rod(f.pos(x,d,z+.501),f.pos(x,d,z+.737),.007,'pub_linen',6)
 f.m.lathe(y,[(z-.145,.074),(z-.098,r*.571),(z+.073,r*.695),(z+.091,r*.799)],'pub_rust',12)
 floral(f.m,f.at(x,d),z+.079,.16,'pub_holly',None,9)
def handletters(f):
 L=f.L;x=L*.5
 # The old ghost sign runs under the gutter and above the three openings.
 f.block(-.018,L+.025,67.131,67.801,-.163,.053,'pub_ochreboard')
 f.block(-.051,L+.04,67.739,67.843,-.197,.123,'grime')
 f.block(-.004,L,67.115,67.169,-.185,.073,'pale')
 for s in [1,-1]:
  u=x+1.147*s;v=x+1.394*s
  f.block(v-.207,v+.202,67.332,67.564,.049,.058,'pub_ochreboard',.891)
  for t in seq(.283,L-.315,12):
   if s<0:f.rod((t,.045,67.691),(t,.064,67.691),.012,'rust',6)
 f.sign('CONFECTION',1.381,.065,67.407,2.089,.199,'pub_carbon',font='light',extrude=.0021,tracking=1.187)
 f.sign('CIGARETTES',L-1.378,.065,67.407,2.071,.201,'pub_carbon',font='light',extrude=.0022,tracking=1.198)
 f.sign('Snacks',x+.008,.069,67.453,1.127,.357,'pub_oxide',font='brush',extrude=.002,tilt=.171,tracking=1.049)
 # Enamelled street number on the stone jamb.
 f.block(x+.786,x+.913,66.197,66.451,.117,.144,'ivory')
 f.sign('7',x+.852,.151,66.331,.104,.179,'pub_smoke',font='roman',extrude=.006)
 f.block(x-.589,x+.579,66.478,66.999,-.156,-.044,'pub_milk')
 f.sign('THE MILKMAN',x,-.036,66.778,1.014,.086,'signwhite',font='light',tracking=1.136,extrude=.004)
 f.sign('COFFEE  &  ESPRESSO  BAR',x,-.037,66.655,.629,.028,'pub_golden',font='narrow',tracking=1.128,extrude=.002)
def milk(f,inside,z):
 L=f.L;x=L*.5;w=.641
 a=x-w;b=x+w;c=x-.938;e=x+.937
 y=67.156;holes=[]
 # Three real pavements contacts on the continuously sloping street.
 for k,(l,r) in enumerate([(.248,c),(a,b),(e,L-.233)]):
  holes.append(box(l,z-.142,r,y))
  if k!=1:
   f.block(l-.038,r+.027,z-.412,z+.469,-.289,.113,'dress',.884,.197)
   f.block(l-.034,r+.026,z+.409,z+.506,-.39,.116,'pale')
   f.block(l,r,z+.5,z+.656,-.28,-.044,'pub_elm',.896)
   f.windowframe((l+r)/2,z+.534,r-l,y-z-.534,.068,-.245,-.054,'pub_dark')
   f.panel(l+.032,r-.037,z+.564,y-.042,-.119,'shopglass')
   f.block(l,r,66.461,66.54,-.223,-.037,'pub_ink')
   u=(l+r)*.5
   f.block(u-.027,u+.027,66.476,y,-.219,-.041,'pub_ink')
   f.block(u-.016,u+.023,z+.543,z+.668,-.19,-.035,'pub_brass')
  else:
   f.block(l-.048,r+.037,z-.518,z-.006,-.448,.159,'granite')
   g=f.sub(0,L,-.128)
   tradedoor(g,x,z+.004,w*2,y,'pub_dark',2,'','sans',False,False)
   f.windowframe(x,z+.015,w*2+.027,y-z-.013,.042,-.224,-.019,'pub_dark')
   for s in [-1,1]:
    f.block(x+s*.311-.211,x+s*.311+.21,z+.054,z+.475,-.218,-.151,'pub_ink')
    f.tube(arc(x+s*.051,z+1.201,.043,21,pi*.502,pi*1.502,rz=.108) if s<0 else arc(x+s*.051,z+1.201,.043,19,-pi*.499,pi*.501,rz=.108),-.107,.011,'brass',7)
    for h in [z+1.114,z+1.295]:f.rod((x+s*.046,-.106,h),(x+s*.052,-.21,h),.012,'pub_brass',7)
   for i,txt in enumerate(['OPENING HOURS','MON – FRI    8   /   5','SAT – SUN    9   /   5','THE MILKMAN']):
    f.sign(txt,x-.288,-.198,z+1.575-.059*i,.314,.028,'pub_ticket',font='sans',extrude=.002)
 for l,r in [(0,.249),(c,a),(b,e),(L-.234,L)]:
  u=(l+r)/2
  f.block(l,r,z-.721,z+.923,-.271,.139,'pale',1.089,.167)
  for i in range(3):f.block(l+.007,r-.005,z+.919+i*.729,min(y,z+1.64+i*.729),-.226,.116,'pale',1.072+.097*cos(9*i+1.7*l),.121)
  for xx in [l+.029,r-.032]:
   f.rod((xx,.114,z+.195),(xx,.114,67.096),.027,'dress',9,t=1.121,w=.114)
  f.block(l-.017,r+.019,67.061,67.156,-.26,.129,'pale')
 handletters(f)
 window_bar(f,inside,z)
 return holes

def window_bar(f,inside,z):
 L=f.L;x=L/2
 g=f.swap(inside);y=67.113
 shell(g,.166,L-.288,z,y,4.468,'pub_dusk','pub_butcher','pub_coal')
 for u,s in [(.221,1),(L-.363,-1)]:
  for i in range(3):
   d=-1.876-.842*i
   g.block(u-.019,u+.026,z+1.243,z+1.844,d-.243,d+.243,'pub_tavern')
   g.block(u-.023,u+.031,z+1.319,z+1.771,d-.186,d+.186,'pub_cream')
   g.block(u-.026,u+.033,z+1.366,z+1.737,d-.149,d+.154,'pub_ink')
 # Shops on the bend. Edge of the front counter visible through the east mullion.
 g.block(.234,L-2.098,z,z+1.003,-3.944,-3.377,'pub_milk')
 g.block(.221,L-1.996,z+.998,z+1.074,-4.03,-3.264,'pub_elm')
 for u in seq(.247,L-2.177,31):g.block(u-.023,u+.024,z+.075,z+.989,-3.385,-3.348,'pub_stain',.88+.071*cos(25*u))
 for u in [.894,2.72]:
  g.block(u-.487,u+.487,z+1.389,z+2.064,-4.413,-4.329,'pub_milk')
  g.windowframe(u,z+1.408,.917,.626,.018,-4.36,-4.305,'pub_toffee')
  for i,t in enumerate(['THE MILKMAN','Espresso   /   Long Black','Flat White   /   Mocha','Batch Brew   /   Loose Tea','Cold Brew      Iced Latte']):
   g.sign(t,u,-4.298,z+1.915-i*.103,.722,.049 if not i else .032,'pub_ticket',font='sans',extrude=.002)
 # Espresso machine with two group heads. Counter tiles, plates, cups and tins.
 g.block(1.046,2.117,z+1.078,z+1.51,-4.019,-3.512,'chrome')
 g.block(1.027,2.149,z+1.438,z+1.528,-3.6,-3.488,'pub_ink')
 for u in seq(1.155,2.006,7):
  cup(g.m,g.at(u,-3.585),z+1.527,'ivory',.857)
 for u in [1.278,1.861]:
  g.m.cyl(g.at(u,-3.576),z+1.224,z+1.373,.112,'chrome',12)
  g.rod((u,-3.578,z+1.234),(u+.214,-3.411,z+1.213),.022,'pub_ink')
 for u in [2.63,2.881,3.138,3.384]:
  p=g.at(u,-3.532)
  g.m.lathe(p,[(z+h,r)for h,r in [(1.072,.085),(1.13,.091),(1.312,.081),(1.344,.069),(1.421,.066)]],'pub_porter',11)
  g.m.cyl(p,z+1.209,z+1.309,.088,'pub_cream',11)
 for s in [-1,1]:
  u=x+1.96*s
  g.block(u-.957,u+.957,z+.984,z+1.043,-.763,-.176,'pub_elm')
  for k in [-1,1]:
   seat(g,u+.467*k,-1.117,z,.11*k,'pub_elm','pub_sage','rail',True)
   g.block(u+.89*k-.023,u+.89*k+.022,z,z+1.002,-.681,-.632,'rail')
   cup(g.m,g.at(u+.427*k,-.529),z+1.046,'ivory',1)
  pendant(g.m,g.at(u,-1.246),z+2.341,67.172,.182,'pub_ink','amber',6)
  plants(g,u-.617*s,-.336,y-.799)
  # Retained joiner's benches lean against the sloping frontage.
  U=grade(*g.at(u,.406))+.131
  bench(f,u,.374,U,2.426,.498,'pub_elm')
  for n in range(3):
   v=u-.544+.543*n+.128*s
   d=.894+.057*cos(v*6)
   fold(f,v,d,grade(*g.at(v,d))+.129,pi+.088*sin(v*13))
  for e in [-1,1]:
   v=u+1.162*e
   f.block(v-.026,v+.031,U-.172,U+.415,.196,.232,'rail')
  g.m.out.light(g.m.path,'Coffee glow',g.pos(u,-2.151,y-.286),[1,.687,.445],16,.281)
 for u in [1.162,3.072,4.995]:pendant(g.m,g.at(u,-3.381),z+2.217,y,.179,'rail','lampglow',8)
 # Vented steel menu on a single leg.
 u=.073;z0=grade(*f.at(u,.897))+.129
 f.m.cyl(f.at(u,.897),z0-.043,z0+.022,.209,'rail',12)
 f.m.cyl(f.at(u,.897),z0,z0+.871,.023,'iron',10)
 board(f,u,.897,z0+.444,.421,.663,['THE MILKMAN','Coffee  /  Tea','Fresh pastries','OPEN'],'pub_ink','pub_blackboard','pub_ticket',.04)
