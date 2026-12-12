"""No. 1 Cockburn Street, the former Cockburn Hotel. 1859–61, Peddie & Kinnear.
Circular entrance drum, squared cap-house, paired turret, bow, balcony and attic stacks.
"""
from orders import *
import snecked,slating,hotel_lights,tablets
from turning import *
from roofscape import *
from roxburgh import dressed_lights
from streets import grade
from shapely.ops import unary_union
CTR=(-10.524,196.575)
R=3.137
ANGLE=radians(-40.)
MKT=(-13.217,194.923)
TURN=(-8.712,199.059)
SW=(-15.435,209.999)
SPUR=(-27.362,193.685)
NORTH=(-33.296,193.257)
KEY=(-28.049,207.233)
TOE=(-21.45,201.113)
MA='stug'
DR='dress'
def bust(t,x,d,z,s):
 t.block(x-.465*s,x+.465*s,z-.508*s,z+.524*s,d-.174,d+.031,'dressdark')
 t.windowframe(x,z-.541*s,.964*s,1.117*s,.068*s,d-.021,d+.119,'dress')
 t.rod((x,d+.041,z),(x,d+.105,z),.356*s,'grime',24)
 t.tube(ngon(x,z,.355*s,22),d+.131,.037*s,'dressdark',7,closed=True)
 # Broken profile in the lintel medallion: head, collar, jacket.
 t.extrusion([(x+a*s,z+b*s)for a,b in [(-.203,-.239),(-.117,-.117),(-.103,.038),(.069,.029),(.063,-.079),(.155,-.135),(.219,-.233)]],d+.089,d+.168,'dress')
 t.m.ball(t.pos(x+.009*s,d+.137,z+.092*s),.132*s,'dress',12,6,rz=.182*s)
 t.extrusion([(x+.084*s,z+.159*s),(x+.177*s,z+.063*s),(x+.102*s,z+.054*s)],d+.126,d+.217,'dress')
 for i in range(9):
  y=pi*(.45+i/9*.628)
  t.m.ball(t.pos(x+.142*s*cos(y),d+.187,z+(.092+.128*sin(y))*s),.044*s,'dressdark',7,4)
def drum(out,path):
 # The drum is closed on the return. Only the exposed circular wall is pierced.
 with out.begin(path,'Drum  ·  snecked sandstone curve')as m,out.begin(path,'Drum  ·  timber sashes and transom',.004)as j,out.begin(path,'Drum  ·  roll mouldings and bust',.005)as t,out.begin(path,'Drum  ·  wrought fittings and brackets')as iron:
  l=-2.647;r=1.127
  f=Curve(m,CTR,R,l,r);L=f.L;x=(ANGLE-l)*R
  a=f.swap(t);b=f.swap(j)
  rear=Curve(m,CTR,R-.123,r,l+tau)
  rear.block(0,rear.L,58.51,74.946,-.692,0,'rubble',.719,.233)
  for z in [59.68,65.953,70.361,73.962]:m.cyl(CTR,z-.137,z,R-.196,'room',32)
  cut=[];windows=[]
  for u in [-3.368,3.286]:
   windows.append(Light(x+u,62.464,.905,2.411,1,1,'sash','slab',trim='dressdark'))
  for i,u in enumerate([-3.471,-.577,.577,3.41]):
   windows.append(Light(x+u,66.85,.918 if i in (1,2)else .927,2.511,1,1,'sash','slim',trim=DR))
  for u in [-2.341,2.393]:
   windows.append(Light(x+u,71.008,1.049,2.187,1,1,'sash','slim',trim=DR))
  for v in windows:
   cut.append(v.poly())
   v.paint='whitewood'
   hotel_lights.window(b.tangent(v.x,-.038),v,['part'if v.z<68 else 'shade'],lit=[0] if v.x-x>3 and v.z<68 else [])
   snecked.surround(a,v,band=False)
  z=61.218
  cut.append(box(x-.852,z-.164,x+.852,z+3.245))
  g=a.tangent(x,-.092);h=b.tangent(x,-.095)
  h.block(x-.844,x+.844,z-.033,z+3.253,-.485,-.234,'room')
  h.windowframe(x,z,1.557,3.239,.088,-.263,-.067,'greenwood')
  h.panel(x-.728,x+.727,z+2.431,z+3.172,-.142,'glass')
  h.block(x-.759,x+.759,z+2.367,z+2.476,-.186,-.057,'greenwood')
  for u in [-.501,.498]:h.block(x+u-.021,x+u+.021,z+2.45,z+3.181,-.136,-.083,'greenwood')
  h.block(x-.696,x+.691,z+2.928,z+2.967,-.165,-.075,'greenwood')
  h.block(x-.982,x+.974,z-.342,z,-.216,.319,'step')
  h.block(x-1.023,x+1.012,z-.583,z-.148,-.17,.588,'step',.891,.125)
  h.block(x-.718,x+.718,z+.11,z+2.397,-.189,-.113,'mahogany')
  for u in [-.32,.32]:
   h.windowframe(x+u,z+.224,.541,.689,.031,-.132,-.07,'leaf')
   h.windowframe(x+u,z+1.007,.541,1.211,.031,-.132,-.07,'leaf')
  h.block(x-.331,x+.329,z+1.372,z+1.737,-.093,-.052,'brass')
  h.sign('1 – 3',x,-.042,z+1.575,.26,.086,'ink',font='carved')
  h.block(x-.284,x+.29,z+.792,z+.856,-.119,-.062,'brass')
  h.m.ball(h.pos(x+.535,-.012,z+.927),.059,'brass',12,6)
  for side in [-1,1]:
   u=x+.992*side
   a.block(u-.149,u+.149,z-.178,z+3.533,-.32,.061,DR,.93,.142)
   for k,d,rad in [(.783,.099,.041),(.843,.117,.051),(1.132,.026,.036)]:
    t.cyl(a.at(x+k*side,d),z+.033,z+3.313,rad,DR,10,.934,.161)
   a.block(u-.241,u+.224,z-.327,z+.356,-.421,.141,'dressdark')
   if side==1:
    a.block(x+1.342,x+1.477,z+1.269,z+1.591,.023,.071,'brass')
    for k in range(4):
     a.rod((x+1.411,.079,z+1.322+k*.064),(x+1.411,.086,z+1.322+k*.064),.017,'iron',7)
   if side<0:
    a.block(x-1.766,x-1.254,z+1.461,z+1.997,.023,.101,'grime')
    a.sign('1',x-1.505,.121,z+1.725,.15,.223,'brass',font='carved',extrude=.012)
  a.block(x-1.172,x+1.172,z+3.241,z+3.621,-.286,.114,'dressdark',.908,.199)
  for y in [z+3.295,z+3.381]:a.rod((x-.876,.1,y),(x+.876,.1,y),.044,DR,9)
  mould(a,x-1.321,x+1.31,z+3.506,.763,DR,.038)
  bust(g,x,.146,65.52,1.11)
  for l,r in [(0,x-.57),(x+.569,L)]:mould(a,l,r,65.833,.994,'dressdark')
  a.block(x-.657,x+.667,66.028,66.207,-.245,.163,'dressdark')
  for u in [-.656,.656]:a.block(x+u-.053,x+u+.053,65.832,66.168,-.027,.138,DR)
  a.block(x-.643,x+.641,71.284,72.061,-.109,.069,'dressdark',.874,.216)
  a.block(x-.505,x+.505,71.367,71.981,.067,.091,'set_stack',.857)
  a.sign('MDCCCLIX',x,.11,71.689,.798,.127,'set_dark',font='carved',extrude=.006)
  a.block(x-.719,x+.719,71.202,71.343,-.16,.126,DR,.78,.265)
  g2=a.tangent(x,0)
  g2.rod((x,.022,72.239),(x,.821,72.947),.038,'iron',9)
  t.cyl(g2.at(x,.829),72.903,73.046,.253,'lead',16,r2=.089)
  t.cyl(g2.at(x,.829),72.879,72.913,.204,'gaslit',17)
  out.light(path,'Wall lamp  ·  amber pool',g2.pos(x,.794,72.748),[1.,.381,.103],24,.227,target=g2.pos(x,.055,71.724),size=(.267,.234))
  for side in [-1,1]:
   u=x+side*.474
   for y in (71.397,71.934):
    g2.rod((u,-.006,y),(u,.11,y),.022,'brass',7,.817)
  streetname(a,x+2.057,65.358,'COCKBURN STREET',1.969,.109)
  for u,level in [(1.528,62.73),(L-.384,62.392)]:
   if u>8:castpipe(f.swap(iron),u,level,74.329,.134,.053,detail=2)
  snecked.wall(f,58.69,75.493,cut,'east',61.821,[64.91,65.998,70.103,74.485],[1.532,L-.384],.943,tone=1.081)
  # One side of the angle has a practical warm luminaire at second-floor level.
  z0=71.312;v=x+1.698
  lamp(f.swap(iron).tangent(v),v,z0,.786,ma='rail',scale=.926,lit=True,power=47)
  iron.out.light(path,'Spill on the tower',f.pos(v,.523,z0+.241),[1,.337,.073],16,.17)

def cap(out,path):
 with out.begin(path,'Cap-house  ·  corbelled squares and skews')as m,out.begin(path,'Cap-house  ·  attic lights and flagstaff',.003)as j,out.begin(path,'Cap-house  ·  gable and slate returns')as r:
  half=3.006;end=78.416;peak=82.978
  f=Curve(m,CTR,R,ANGLE,ANGLE+tau)
  square_transfer(m,f,74.273,half,1.264,'dressdark',8)
  P=[xyplus(CTR,ANGLE+a,half*sqrt(2))for a in [-pi/4,pi/4,3*pi/4,pi*1.25]]
  plan=Polygon(P)
  g=m.wall(P[0],P[1]);L=g.L;x=L*.5
  for i,(a,b) in enumerate(zip(P,P[1:]+P[:1])):
   t=m.wall(a,b);s=t.swap(j);q=t.swap(r)
   if i in [0,2]:
    skin=Polygon([(0,75.484),(L,75.484),(L,end),(x,peak),(0,end)])
    wins=[Light(x,79.064,.842,1.342,1,1,'sash','slim',trim=DR)] if i==0 else []
    if i==0:wins.append(Light(x,75.612,1.062,1.566,1,1,'sash','roll',trim=DR))
    for v in wins:
     v.paint='whitewood';snecked.surround(s,v);hotel_lights.window(s,v,['open'])
    snecked.wall(t,75.441,peak,[p.poly()for p in wins],'east',70.388,[77.221,78.471,80.77],(),.813,skin=skin,tone=1.141)
    for sign in [-1,1]:
     u=x+sign*x
     v=x+.413*sign;top=peak-.664
     q.beam((u+.109*sign,end-.124),(v,top),-.353,.076,.094,'set_dark',.847,.297)
     for k in range(10):
      a1=lerp((u,end),(v,top),(k+.354)/10)
      q.block(a1[0]-.119,a1[0]+.124,a1[1]-.121,a1[1]+.116,-.349,.056,'set_stack',.711,.277)
     if not i:
      scroll(t,u+.014*sign,end+.066,.071,.163,'grime',sign=sign)
    if i==0:
     for l1,r1 in [(-.068,x-.86),(x+.86,L+.071)]:mould(t,l1,r1,75.314,.808,'dressdark',.074)
     tympanum(t,x-.927,x+.927,77.451,78.295,'dressdark',.065,.25)
     t.block(x-.738,x+.74,75.453,75.601,-.262,.174,'dressdark')
     # The forward staff stands off the face so the window can be opened.
     import flagwave
     for hz in [81.068,81.277,82.368]:
      t.rod((x+.076,.036,hz),(x+.076,.381,hz),.031,'whitewood',8)
      t.block(x-.103,x+.21,hz-.043,hz+.057,.011,.106,'iron')
     t.m.cyl(t.at(x+.076,.349),81.009,89.025,.057,'whiting',12,r2=.033)
     t.m.ball(t.pos(x+.076,.349,89.038),.069,'brass',9,5)
     t.m.pipe([t.pos(x+.123,.318,81.057),t.pos(x+.216,.376,85.035),t.pos(x+.076,.355,89.028)],.007,'ivory',5)
     origin=t.pos(x+.031,.396,88.792)
     for dz in (.0,.887):
      t.m.rod((origin[0],origin[1],origin[2]-dz),t.pos(x+.087,.357,88.79-dz),.016,'chrome',8)
     flagwave.fabric(out,path,'The hotel flag  ·  linen and eyelets',origin,1.698,.89,'hotel',-2.889,-.324,1.873)
   else:
    u=L*.351 if i==1 else L*.722
    win=Light(u,75.901,.934,1.57,1,1,'sash','slim',trim='dressdark')
    if i==1:
     sash(s,win,1);holes=[win.poly()]
     dormer(q,L*.699,end-.437,1.479,2.277,'stone','dormer',1,2.661)
    else:holes=[]
    snecked.wall(t,75.452,end,holes,'east',70.3,intensity=.912,tone=1.046)
    mould(t,-.048,L+.071,75.245,1.072,'dressdark',.029)
    if i==1:
     gutter(t,end-.018,0,L*.699-.854,d=.11)
     gutter(t,end-.018,L*.699+.849,L,d=.11)
    else:gutter(t,end-.018,d=.11)
  initial=len(r.f)
  pitched(r,plan.buffer(-.179,join_style=2),end-.073,4.457,P[1],P[2],0,side=None,overhang=.096,rich=2,notches=recess(r.wall(P[1],P[2]),L*.699,1.476,1.116))
  slating.plate(r,initial,.923,.145,.244)
  stack(g.swap(r),x,-.359,81.937,83.627,.931,.774,2,'brown',1)
  stack(g.swap(r),x,-L+.388,81.595,83.395,1.218,.745,2,'brown',1)
def tourelle(out,path):
 c=(-12.893,194.842);rad=1.399;top=80.152
 with out.begin(path,'Engaged tourelle  ·  masonry and corbel')as m,out.begin(path,'Tourelle  ·  the ogee, finial and flashed collar')as r,out.begin(path,'Tourelle  ·  curved sills',.003)as j:
  profile=[(69.775,.22),(69.846,.337),(70.043,.343),(70.301,.443),(70.44,.509),(70.54,.684),(70.686,.701),(70.802,.837),(70.935,.856),(71.058,.974),(71.206,.982),(71.323,1.123),(71.513,1.131),(71.598,1.246),(71.737,1.249),(71.819,1.421),(71.941,1.441)]
  m.lathe(c,profile,'dressdark',28,.865,.214)
  f=Curve(m,c,rad,-3.244,.349);t=f.swap(j)
  holes=[]
  for z,h,xs in [(72.354,1.479,[1.108,3.642]),(75.435,1.395,[.914,3.158]),(77.994,1.39,[1.245,3.693])]:
   for u in xs:
    v=Light(u,z,.513,h,1,1,'sash','slim',trim='dressdark')
    holes.append(v.poly());v.paint='whiting'
    hotel_lights.window(t.tangent(u,-.036),v,['plain' if u<2.041 else 'shade'])
    snecked.surround(t,v,band=False)
  snecked.wall(f,71.901,top,holes,'east',70.877,[72.057,74.622,77.589,79.926],(),.912,spacing=.878,tone=1.09)
  h=Curve(m,c,rad,.346,tau-3.24)
  h.block(0,h.L,71.873,top,-.455,0,'ashlar')
  for z in [71.807,74.407,77.437,79.894]:
   m.lathe(c,[(z,rad-.038),(z+.074,rad+.037),(z+.122,rad+.093),(z+.185,rad+.094),(z+.243,rad-.051)],'dressdark',28,.912,.224)
  bell=[(80.051,1.491),(80.176,1.512),(80.417,1.466),(80.693,1.415),(80.937,1.291),(81.156,1.094),(81.325,.848),(81.497,.536),(81.653,.274),(81.795,.17),(81.918,.111)]
  steeple(r,c,bell,'shingles',48,0,.544)
  slating.course(r,(c,bell),.997,True,.128,.187)
  r.lathe(c,[(79.93,1.449),(79.972,1.508),(80.058,1.519),(80.091,1.492)],'set_gutter',40,.839,.172)
  finial(r,c,81.876,.996,'lead',12)

def cresting(f,z,h=.368,ma='iron'):
 # Lace of small linked circles, rising diamonds and spears above the oriel.
 r=h*.329
 n=max(2,round(f.L/(r*2.57)))
 for d in [z+.059,z+h*.765]:
  f.rod((0,0,d),(f.L,0,d),.013,ma,6,square=True)
 for i in range(n):
  x=f.L*(i+.5)/n
  f.tube(ngon(x,z+h*.46,r,11),0,.013,ma,5,closed=True)
  f.tube([(x-r,z+h*.45),(x,z+h*.818),(x+r,z+h*.45),(x,z+h*.116)],0,.011,ma,4,closed=True)
  u=f.L*i/n
  f.rod((u,0,z),(u,0,z+h*.936),.02,ma,6)
  f.m.cyl(f.at(u),z+h*.854,z+h*1.098,.049,ma,5,r2=.003)
def rectangle_oriel(t,j,iron,x,z,w,h,depth=1.179,ma='dress'):
 l=x-w/2;r=x+w/2
 for base,ht,out in [(z-.35,.09,.816),(z-.266,.092,.991),(z-.185,.102,1.036),(z-.08,.141,1.118),(z+h-.297,.126,1.056),(z+h-.177,.132,1.17),(z+h-.057,.099,1.08)]:
  t.block(l-.072,r+.072,base,base+ht,-.148,out*depth,ma,.861,.211)
 t.block(l+.043,r-.046,z,z+h-.18,-.437,-.221,'blackroom')
 for i,f in enumerate([Wall(t.m,t.at(l,.013),t.at(l,depth)),t.sub(l,r,depth),Wall(t.m,t.at(r,depth),t.at(r,.013))]):
  p=Light(f.L*.5,z+.104,f.L-(.601 if i==1 else .307),h-.477,1,2 if i==1 else 1,'sash','slim',trim='dressdark',lit=.03)
  f.poly(box(0,z,f.L,z+h-.218).difference(p.poly()),-.139,.046,ma,.944,.151)
  p.paint='whitewood'
  snecked.surround(f,p,band=False)
  hotel_lights.window(f.swap(j.m),p,['open','plain'])
  cresting(f.swap(iron.m),z+h+.029)
 for u in [l+.091,r-.088]:
  t.rod((u,depth+.075,z-.065),(u,depth+.075,z+h-.186),.093,ma,9)
  console(t,u,depth*.527,z-.825,.275,.593,'dressdark')
def baywindow(t,x,z,h,w=3.25,d=1.136,ma='whitewood'):
 # Projecting two-tier bay with mitred cheeks, capped at a low pitch.
 m=t.m;points=[t.at(x-w*.5),t.at(x-w*.339,d),t.at(x+w*.339,d),t.at(x+w*.5)]
 plan=Polygon(points)
 for i in range(6):
  s=(i+1)/6
  pts=[t.at(x+k*w*s,y*s+.024) for k,y in [(-.5,0),(-.339,d),(.339,d),(.5,0)]]
  m.solid(Polygon(pts),z-1.191+i*.199,z-.975+i*.199,'dressdark',.86,.217)
 for k in range(2):
  Z=z+k*h/2
  m.solid(plan.buffer(.077,join_style=2),Z-.061,Z+.104,ma,.938,.141)
  m.solid(plan.buffer(.032,join_style=2),Z+.043,Z+.571,ma,.879,.168)
  m.solid(plan.buffer(.069,join_style=2),Z+h/2-.208,Z+h/2,ma,.942,.116)
  for i,(a,b) in enumerate(zip(points,points[1:])):
   f=m.wall(a,b)
   c=f.L/2
   f.windowframe(c,Z+.152,f.L-.181,.323,.035,.004,.077,ma)
   f.windowframe(c,Z+.412,f.L+.073,h/2-.483,.142,-.146,.047,ma)
   casement(f,.108,f.L-.114,Z+.509,Z+h/2-.174,ma,1,rng(z,x,k,i),False,1)
   f.block(-.076,.101,Z+.344,Z+h/2-.09,-.109,.069,ma)
   f.block(f.L-.1,f.L+.083,Z+.488,Z+h/2-.084,-.112,.063,ma)
   f.band(Z+.452,.084,.103,ma)
 for a,b in zip(points,points[1:]+points[:1]):
  m.face([(*a,z+h),(*b,z+h),t.pos(x,d*.32,z+h+.88)],'lead')
 m.lathe(t.at(x,d*.32),[(z+h+.713,.134),(z+h+.96,.064),(z+h+1.08,.036)],'zinc',9)
def market_front(out,path):
 with out.begin(path,'Market elevation  ·  ashlar and iron stains')as m,out.begin(path,'Market elevation  ·  surrounds and oriel',.004)as trim,out.begin(path,'Market elevation  ·  sash leaves',.003)as join,out.begin(path,'North elevation  ·  iron balcony')as irons,out.begin(path,'Market elevation  ·  attic and stacks')as slate:
  f=m.wall(SPUR,MKT);t=f.swap(trim);j=f.swap(join);iron=f.swap(irons);r=f.swap(slate)
  L=f.L;xs=[2.393,7.018,11.729];holes=[];eave=74.334
  for i,x in enumerate(xs):
   for k,(z,h) in enumerate([(59.587,1.482),(62.602,2.654),(66.588,2.447),(70.975,1.993)]):
    w=2.22 if k==1 else 1.94 if k==3 else 2.059
    if i==1 and k==2:
     rectangle_oriel(t,j,iron,x,66.206,3.115,3.549,1.129,'dressdark')
     holes.append(box(x-1.284,66.226,x+1.284,69.428));continue
    if i==2 and k==0:continue
    v=Light(x,z,w,h,1,2,'sash','slim' if not k else 'roll',trim=DR,lit=.061 if k>1 else .023)
    v.paint='whitewood';v.lit=.0
    holes.append(v.poly());snecked.surround(t,v,band=False)
    style={(0,2):['cream','cream'],(2,2):['mulberry','part'],(0,3):['part','plain'],(1,3):['plain','shade'],(2,3):['open','plain'],(2,1):['drawn','nets']}.get((i,k),['blinds','blinds'] if k==0 else ['part','nets'])
    hotel_lights.window(j,v,style,lit=(1,) if (i,k) in [(2,2),(1,1)] else (),opened={0:.137} if i==2 and k==3 else None)
    if not k:
     for u in seq(x-w*.5,x+w*.5,13):
      iron.rod((u,.078,z),(u,.078,z+h),.016,'iron',6,square=True)
   r1=r.sub(0,L,.083)
   tablets.loft(r1,x,i)
  # Direct carving, no photographs on the fascia.
  for k,x in enumerate([(xs[0]+xs[1])*.5,(xs[1]+xs[2])*.5]):
   tablets.flue(r,x,k)
   snecked.profile(t.sub(0,L,.117),x,74.385,.973,.754,'set_skew')
  for k in range(8):
   u=.035+(L-.067)*k/8
   t.block(u+.006,u+(L-.067)/8-.008,73.609,74.126,-.19,.127,'set_lintel',1.165+.079*sin(k*7.718),.087)
  t.sign('THE   COCKBURN   HOTEL',L*.5-.354,.129,73.841,11.958,.315,'set_letter',font='carved',tracking=1.431,extrude=.009)
  for z,s in [(61.445,.748),(65.802,1.058),(73.38,.841),(74.111,1.032)]:
   mould(t,-.166,L+.051,z,s,'dressdark')
  t.band(74.131,.084,.237,'set_stack',-.09,L+.078,-.11,.953)
  t.band(74.201,.031,.253,'set_dark',-.067,L+.062,-.09,.872)
  # Parapet between dormers, high enough for the stacked chimney bases.
  last=0.
  for x in xs+[L+.88]:
   t.block(last,x-.819,74.173,75.062,-.263,.077,'set_edge',.782,.223)
   t.block(last-.022,x-.798,75.046,75.182,-.358,.151,'set_dark',.827,.276)
   t.block(last-.046,x-.777,75.171,75.212,-.406,.193,'set_gutter',.672,.31)
   last=x+.811
  pipes=[.265,L-.372]
  for u in pipes:castpipe(iron,u,grade(*f.at(u,.31))+.132,74.891,.165,.068,detail=2)
  snecked.wall(f,57.424,eave,holes,'east',60.151,[61.573,66.181,69.486,73.761,74.124],pipes,.933,tone=1.236)
  for l,r in [(.055,5.408),(8.611,L-.013)]:
   balcony(t,l,r,66.149,1.181,1.103,'iron',2,'dressdark')
   for x in seq(l+.151,r-.17,max(1,round((r-l)/1.367))):
    console(t,x,.628,65.524,.254,.525,'dressdark')
  for x in [.563,L-.848]:

   irons.cyl(iron.at(x,1.18),67.225,67.392,.059,'iron',8,r2=.12)
   irons.ball(iron.pos(x,1.178,67.534),.157,'rail',10,5)
  iron.rod((L-.035,.044,70.173),(L-.035,.122,70.173),.395,'lead',20)
  for a in seq(0,tau,3)[:-1]:
   iron.rod((L-.031,.167,70.173),(L-.035+.312*cos(a+.52),.167,70.173+.312*sin(a+.52)),.039,'copper',8)
  tablets.register(t,iron,path)
  # Area railing follows the change in ground level.
  for i in range(4):
   a=i*L/4+.035;b=(i+1)*L/4-.024
   gl=iron.sub(a,b,1.014)
   z=grade(*gl.at(gl.L/2))+.131
   gl.block(-.013,gl.L+.024,z-.475,z+.134,-.129,.116,'step')
   railing(gl,z+.111,.996,'iron',1,.117)
   for x in seq(.053,gl.L-.047,round(gl.L/.118)-1):irons.cyl(gl.at(x),z+1.097,z+1.224,.031,'rail',6,r2=.002)

def advanced(out,path):
 # Projecting bay at the Canongate end of the Market frontage
 p=(-32.645,192.347);a=(-32.047,191.752);b=(-27.798,192.158);q=(-27.269,192.772)
 with out.begin(path,'Lower Market  ·  projecting wall-head and crowsteps')as m,out.begin(path,'Lower Market  ·  canted oriel',.004)as trim:
  f=m.wall(a,b);t=f.swap(trim);L=f.L;x=L*.5
  holes=[]
  for z,h,w,group in [(59.482,1.545,1.959,2),(62.446,2.825,2.922,3)]:
   v=Light(x,z,w,h,1,group,'sash','baronial',trim=DR)
   holes.append(v.poly());sash(t,v,1)
  holes.append(box(x-1.59,66.214,x+1.59,73.191))
  t.block(x-1.675,x+1.675,66.108,73.237,-.438,-.224,'room')
  baywindow(t,x,66.165,7.233,3.402,1.102)
  coursing(f,57.011,74.503,holes,MA,'sneck',1.022,baseZ=59.221,sills=[61.474,65.91,69.885,73.232],pipes=[.18,L-.184],exposure=1.189,rich=1)
  for aa,bb in [(p,a),(b,q)]:
   center=(aa[0]+.588,aa[1]+.027) if aa==p else (aa[0]-.027,aa[1]+.592)
   ang0=atan2(aa[1]-center[1],aa[0]-center[0])
   ang1=atan2(bb[1]-center[1],bb[0]-center[0])
   if ang1<ang0:ang1+=tau
   cv=Curve(m,center,.604,ang0,ang1)
   coursing(cv,57.211,74.351,[],MA,'ashlar',.89,baseZ=59.275,sills=[73.829],rich=0)
   m.lathe(center,[(73.706,.59),(73.872,.637),(74.122,.704),(74.281,.803),(74.431,.829)],'dressdark',16)
  for c,d in [(q,SPUR),(NORTH,p),((-33.184,202.109),NORTH)]:
   g=m.wall(c,d)
   g.block(0,g.L,57.346,74.461,-.311,.011,'ashlar',.83,.185)
  gable(t,x,74.366,L+1.173,80.717,4.764,'crow',Light(x,75.457,1.654,2.028,1,2,'sash','baronial'),ma='grey',topper=False)
  for sign in [-1,1]:
   f.block(x+sign*2.576-.194,x+sign*2.576+.193,73.938,74.546,-.711,.08,'dressdark',.765,.28)
  stack(t,x,-.276,79.962,81.988,1.168,.715,2,'smoke',1)
def bow(out,path):
 # Raised four-light bay spanning the re-entrant over an open shop floor.
 with out.begin(path,'Cockburn elevation  ·  bowed bay')as m,out.begin(path,'Cockburn elevation  ·  vertical lights',.003)as join,out.begin(path,'Cockburn elevation  ·  cast cresting')as iron:
  a=(-9.657,198.622);b=(-11.623,205.021)
  chord=m.wall(a,b)
  mid=chord.at(chord.L*.5,-2.42)
  radius=hypot(chord.L/2,2.42)
  alpha=atan2(a[1]-mid[1],a[0]-mid[0]);beta=atan2(b[1]-mid[1],b[0]-mid[0])
  while beta<=alpha:beta+=tau
  # Bow is slightly truncated at the street end where it meets the turret.
  c=Curve(m,mid,radius,alpha+.022,beta-.149)
  holes=[];L=c.L
  for u in seq(1.077,L-1.084,3):
   v=Light(u,66.66,1.148,2.584,1,1,'sash','slim',trim=DR,lit=.087)
   holes.append(v.poly())
   sash(c.swap(join).tangent(u,-.041),v,2,False);margins(c,v,1)
  coursing(c,66.272,69.684,holes,'buff','ashlar',.926,baseZ=62.449,sills=[66.618,69.479],exposure=.961,rich=1)
  mould(c,-.078,L+.09,66.146,1.162,'dressdark',kind='string')
  mould(c,-.036,L+.053,69.5,.898,'dressdark',kind='cornice')
  edges=[c.at(u,.117)for u in seq(0,L,24)]+[mid]
  m.solid(Polygon(edges),66.022,66.495,'dressdark',.937,.196)
  m.solid(Polygon(edges),69.654,69.986,'dressdark',top='lead')
  # Open recess behind the original ground-storey pier
  p1=c.at(L-.441,-.086)
  m.lathe(p1,[(61.354,.432),(62.831,.437),(62.959,.402),(63.101,.367),(63.185,.326),(65.632,.339),(65.791,.389),(65.923,.464),(66.049,.484)],'dress',8,.907,.134,phase=chord.angle)
  for i in range(5):
   p=c.at(.205+i*(L-.376)/4,.093)
   iron.cyl(p,69.987,70.68,.048,'iron',9)
   iron.ball((*p,70.717),.078,'rail',10,5)
  g=c.swap(iron)
  for z in [70.015,70.436]:
   iron.pipe([g.pos(u,.069,z)for u in seq(0,L,31)],.025,'iron',8)
  for i in range(8):
   lo=L*i/8;hi=L*(i+1)/8
   cresting(Wall(iron,c.at(lo,.072),c.at(hi,.072)),69.998,.553)
  back=m.wall(c.at(.036,-.088),c.at(L-.035,-.085))
  back.block(-.282,back.L+.16,60.878,66.182,-.459,-.199,'ashlar')
  z=grade(*c.at(L*.518,.154))+.182
  for k,(l,r) in enumerate([(1.19,3.397),(3.669,5.452)]):
   t=back.swap(join)
   t.block(l-.193,r+.18,z-.065,65.78,-.137,.018,'dressdark')
   framed_glass(t,l,r,z+.43,65.48,3,'greenwood','glazing',.11,False,[64.94])
   t.block(l-.077,r+.087,z+.28,z+.426,-.2,.262,'dress')
  lamp(back.swap(iron),3.539,65.468,.868,scale=.652,power=15)

def south(out,path):
 u=(-11.224,204.737);v=(-14.992,210.456)
 a=(-9.733,198.29)
 b=(-11.976,204.242)
 with out.begin(path,'Cockburn Street  ·  crowstepped south gable')as m,out.begin(path,'Cockburn Street  ·  south sashes and plaques',.004)as j,out.begin(path,'Principal roof  ·  ridges and service wings')as roof:
  f=m.wall(u,v);L=f.L;x=L/2;t=f.swap(j)
  holes=[]
  for z,h,w in [(63.702,1.92,1.107),(66.745,2.654,1.346),(71.062,2.128,1.264),(75.212,1.994,1.151)]:
   p=Light(x,z,w,h,1,1,'sash','roll',trim='dressdark')
   holes.append(p.poly());sash(t,p,1)
  for z in [65.661,70.143]:mould(t,-.20,L+.038,z,1,'dressdark')
  t.tube(arc(x,77.221,.823,22,rz=.721),.14,.085,'dressdark',8)
  t.tube(arc(x,77.231,.967,22,rz=.911),.117,.049,DR,8)
  for lo,hi,angle in [(-.048,x-.871,x-.874),(x+.881,L+.056,x+.866)]:
   mould(t,lo,hi,74.632,.883,'dressdark')
   t.block(angle-.096,angle+.082,74.735,77.245,-.085,.148,'dressdark')
  t.rod((x,-.031,79.177),(x,.088,79.177),.361,'dressdark',16)
  t.sign('PK',x,.109,79.18,.513,.376,'dress',font='carved',extrude=.028)
  count=10;peak=81.347;high=76.615
  skin=Polygon([(0,60.842),(L,60.842)]+stepshape(x,high,L,peak-high,count))
  for side in [-1,1]:
   for k in range(count):
    l1=x+x*side*(1-k/count);l2=x+x*side*(1-(k+1)/count)
    h=high+(peak-high)*(k+1)/count
    t.block(min(l1,l2)-.051,max(l1,l2)+.051,h-.073,h+.059,-.482,.122,'coping',.861,.267)
  snecked.wall(f,60.824,peak,holes,'east',63.096,[65.881,70.341,74.833,77.294],[L-.243],1.084,skin=skin,tone=1.167)
  castpipe(t,L-.209,grade(*t.at(L-.184,.24))+.118,76.784,.164,.071,detail=2)
  for side in [-1,1]:
   c=x+x*side;o=f.pos(c,-.27,76.19);p=f.pos(x,-.27,81.202)
   r=f.pos(x,-4.989,81.202);q=f.pos(c,-4.989,76.19)
   slate(roof,[o,p,r,q] if side<0 else [q,r,p,o])
   f.block(c-.117,c+.109,74.114,76.312,-4.99,-.173,'smoke',.891,.157)
  f.extrusion([(0,74.23),(L,74.23),(L,76.28),(x,81.31),(0,76.28)],-5.156,-4.946,'mass')
  stack(f.swap(roof),x,-.298,80.917,82.502,1.11,.775,3,'smoke',1)
  # Street-side emergence of the old baronial wing from the circular tower.
  turn=m.wall(a,b)
  turn.block(0,turn.L,65.902,74.34,-.478,-.026,'stone',.895,.172)
  t1=turn.swap(j)
  for c in [1.649,4.781]:
   p=Light(c,70.917,.893,1.86,1,1,'sash','slim',trim=DR)
   sash(t1.sub(0,t1.L,.186),p,0)
  mould(t1,0,turn.L,74.17,.786,'dressdark')
  turn2=m.wall(b,u);turn2.block(0,turn2.L,61.184,76.21,-.492,0,'ashlar')
  # Back court walls, returned stair lights, shared straight-skeleton roof.
  Y=(-27.824,202.514);W=(-33.184,202.109)
  for i,(d,e) in enumerate([(v,TOE),(TOE,KEY),(KEY,Y),(Y,W)]):
   g=m.wall(d,e)
   holes=[]
   if i>1:
    for c in seq(1.148,g.L-1.113,max(1,int(g.L/2.74)-1)):
     for z in [62.524,66.719,70.794]:
      p=Light(c,z,.957,1.933,2,1,'sash','slim',trim='dressdark');holes.append(p.poly());sash(g.swap(j),p,0)
   g.poly(box(0,57.131,g.L,74.658).difference(unary_union(holes)),-.385,-.028,'whinstone',.83,.218)
   if i>1:castpipe(g,.281,59.434,74.728,.146,.068,detail=1)
  shape=Polygon([NORTH,(-32.64,192.292),(-32.041,191.763),(-27.461,192.161),SPUR,MKT,(-11.41,195.807),a,b,u,v,TOE,KEY,Y,W])
  m.solid(shape.buffer(-.438,join_style=2),73.911,74.261,'soot')
  m.solid(shape.buffer(-.414,join_style=2),61.25,61.558,'room')
  m.solid(shape.buffer(-.411,join_style=2),69.887,70.064,'room')
  front=roof.wall(SPUR,MKT)
  begin=len(roof.f)
  scots(roof,shape,74.212,4.68,1.136,rich=2,overhang=.014,notches=recess(front,front.L*.5,front.L-.016,4.164))
  slating.plate(roof,begin,.843,.139,.236,fish=False,pick=lambda n,vs:n[1]<-.2 or n[0]>.415)
  tablets.frontroof(front)
  for l,k,w,z in [(12.262,-7.919,1.626,79.423),(3.297,-7.687,1.37,78.962)]:
   stack(roof.wall(SPUR,MKT),l,k,74.116,z,w,.782,4,'smoke',1)
def long_elevations(out,path):
 market_front(out,path);advanced(out,path);bow(out,path);south(out,path)
