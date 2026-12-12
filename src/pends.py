"""The two High Street pends, their weathered signs and the buildings that bridge them.
Door and window apertures are cut before masonry is laid; the street continues behind.
"""
from shop import *
from turning import *
from roofscape import *
from orders import *
from streets import grade
from geography import buildings
from shapely.ops import unary_union
A=(12.666,303.006)
B=(33.954,303.441)
C=(34.559,294.011)
D=(25.936,293.897)
E=(26.263,288.938)
F=(14.453,288.722)
H=(14.313,293.73)
I=(12.119,293.708)
G=Polygon([A,I,H,F,E,D,C,B])
THROATS=[('Advocate’s Close',(27.008,294.105),(26.427,303.287),1.951,85.982,87.667,2.082,.354),('Roxburgh’s Close',(13.207,293.651),(13.699,303.03),1.773,85.802,87.436,2.349,.386)]
def plaques(f,x,d,z,name,w=1.272,back='pub_ink'):
 for v,h,ma in [(0,.234,'pub_brass'),(.012,.198,back)]:
  u=w*.5-(.018 if v else 0)
  f.extrusion([(x-u+.043,z-.5*h),(x+u-.046,z-.5*h),(x+u,z-.119*h),(x+u,z+.099*h),(x+u-.046,z+.5*h),(x-u+.046,z+.5*h),(x-u,z+.093*h),(x-u,z-.108*h)],d-.099,d+v,ma)
 f.sign(name.upper(),x,d+.02,z,w-.145,.127,'pub_ticket',font='narrow',extrude=.004,tracking=1.133)
 for a in [x-w*.5+.043,x+w*.5-.044]:f.rod((a,d+.009,z),(a,d+.037,z),.012,'pub_brass',7)
def round_crown(t,x,base,w,h,rise,name=None):
 arch_trim(t,x,base,w,h,rise,'dressdark',.236,1)
 v=base+h+rise
 t.extrusion([(x-.087,v-.032),(x+.089,v-.032),(x+.155,v+.337),(x-.166,v+.331)],-.159,.119,'dress',.924,.146)
 # The earlier blocked arch can still be traced in the rubble above the lintel.
 inner=arc(x,v+.335,w*.658,15,.121,pi-.121,rz=.376)
 outer=arc(x,v+.335,w*.774,15,.121,pi-.121,rz=.605)
 voussoirs(t,inner,outer,'boss',.063,-.168,.807,.024)
 if name:plaques(t,x,.162,v+.277,name,1.251 if name.startswith('Adv')else 1.139)
def bore(out,path,row):
 name,a,b,w,z,h,clear,head=row
 with out.begin(path,'Vault  ·  '+name)as m,out.begin(path,'Paint, conduit and castings  ·  '+name)as j:
  f=m.wall(a,b);L=f.L;t=f.swap(j)
  def level(u):return z+(h-z)*u/L
  for sign in [-1,1]:
   side=sign*w*.5
   # Solids return away from the centreline of the bore.
   g=f.sub(L,0,side)if sign>0 else f.sub(0,L,side)
   U=level(0 if sign<0 else L);V=h+z-U
   skin=Polygon([(0,U-.948),(L,V-.948),(L,V+clear+.22),(0,U+clear+.22)])
   coursing(g,z-1.01,h+clear+.236,[],'smoke'if sign==1 else 'grey','rustic',.843,baseZ=z,sills=[h+.27],pipes=[1.33,2.69],exposure=1.342,rich=2,skin=skin)
   u=g.swap(j)
   # Double conduit rises to lamps, with saddle clips and junction boxes.
   for d,offset in [(.062,.12),(.071,.056)]:
    pts=[(u.pos(v,d,U+(V-U)*v/L+clear-offset-.016*cos(4.461*v)))for v in seq(-.113,L+.123,33)]
    j.pipe(pts,.013,'railblack',6)
   for v in seq(.106,L-.083,11):
    y=U+(V-U)*v/L+clear
    u.block(v-.024,v+.025,y-.169,y-.014,.046,.098,'graphite')
   v=.844 if sign<0 else 1.416
   y=U+(V-U)*v/L+clear-.202
   u.block(v-.152,v+.148,y-.104,y+.114,.008,.146,'iron')
   u.windowframe(v,y-.096,.273,.201,.019,.138,.158,'graphite')
   for i in [-1,1]:j.ball(u.pos(v+.118*i,.162,y+.011),.011,'chrome',6,3)
   if sign==-1:
    # Rail fixed on bosses. Slightly below the stone springing to match the measured walk.
    for v in seq(.227,L-.239,7):
     y=U+(V-U)*v/L+.947
     u.rod((v,.028,y-.063),(v,.119,y-.063),.034,'rail',9)
     u.rod((v,.119,y-.063),(v,.119,y+.026),.022,'rail',8)
    j.pipe([u.pos(.193,.05,U+.887),u.pos(.174,.13,U+.957),u.pos(L-.142,.131,V+.977),u.pos(L-.117,.019,V+.936)],.032,'rail',10)
   if name.startswith('Adv') and sign<0:
    p=L-.625;v=h+1.389
    u.block(p-.326,p+.329,v-.256,v+.237,.011,.089,'patinated')
    u.windowframe(p,v-.247,.646,.48,.021,.083,.097,'pub_brass')
    for i,k in enumerate(['ADVOCATE’S CLOSE','SIR JAMES STEWART','LORD ADVOCATE','1692  –  1713']):
     u.sign(k,p,.105,v+.118-i*.084,.523,.041,'pub_ticket',font='roman',extrude=.002)
    u.rod((p+.308,.028,v+.389),(p+.308,.098,v+.389),.087,'ivory',18)
    u.sign('357',p+.308,.104,v+.386,.144,.074,'pub_ink',font='narrow')
  # True elliptical stone soffit, coursed transversely with occasional ribs.
  R=rng('tunnel',a)
  for i in range(19):
   l=L*i/19;r=L*(i+1)/19
   size=.064 if i in (0,8,18)else .0
   pts=arc(0,clear-size,w*.5+.015,13,rz=head)
   for (x,zz),(y,hh) in zip(pts,pts[1:]):
    a1=f.pos(l-.004,x,zz+level(l));a2=f.pos(l-.004,y,hh+level(l))
    b1=f.pos(r+.004,x,zz+level(r));b2=f.pos(r+.004,y,hh+level(r))
    m.shell([[a1,b1,b2,a2],[shift(c,(0,0,.324))for c in [a1,b1,b2,a2]]],'dressdark'if size else R.choice(['grime','mossstone','soot','aged']),R.uniform(.63,.96),.292)
  for u in [L*.142,L*.564,L*.844]:
   zz=level(u)+clear+head
   t.block(u-.178,u+.184,zz-.073,zz+.133,-.114,.114,'railblack')
   t.block(u-.144,u+.142,zz-.089,zz-.069,-.093,.094,'pendlamp')
   out.light(path,'Soffit lamp',t.pos(u,0,zz-.153),[1,.667,.351],6.3,.107)
  # Hide daylight above retaining courses. An overhead wedge closes each end.
  m.face([t.pos(0,-w/2,z+clear+head+.232),t.pos(0,w/2,z+clear+head+.232),t.pos(L,w/2,h+clear+head+.233),t.pos(L,-w/2,h+clear+head+.233)],'soot')
def pend_lights(f,x,z,ma):
 for i in range(3):
  pts=[]
  for l in seq(x-1.537,x+1.571,18):
   pts.append(f.pos(l,.121+.047*i,z+.035*i+.138*((l-x)/1.5)**2+.009*sin(2.761*l+i)))
  f.m.pipe(pts,.016 if i==2 else .011,ma,7)
 for sign in [-1,1]:
  u=x+1.061*sign
  f.m.pipe([f.pos(u,.093,z-.89),f.pos(u+.014,.13,z-.282),f.pos(u,.142,z+.081),f.pos(u-.1*sign,.052,z+.421)],.019,ma,7)

def mile_front(out,path):
 with out.begin(path,'High Street  ·  dressed reveals and rubble')as m,out.begin(path,'High Street  ·  two pends and shop entrances',.004)as j,out.begin(path,'High Street  ·  fittings, casements and rones')as t,out.begin(path,'High Street  ·  shop windows')as inside:
  f=m.wall(B,A);a=f.swap(j);g=f.swap(t);L=f.L
  holes=[];sills=[];windows=[]
  for name,p,q,w,u,z,low,h in THROATS:
   x=f.local(q)[0]
   holes.append(Polygon(arcwindow(x,z-.377,w,z+low,h,22)))
   round_crown(a,x,z-.244,w,low+.244,h,name)
   pend_lights(g,x,z+low+h+.926,'railblack')
   if name.startswith('Rox'):
    # Shallow glazed lunch box over the descending flight, as seen from the street.
    g.block(x-w*.499,x+w*.496,z+2.112,z+2.359,-1.49,-.177,'pub_coal')
    framed_glass(g,x-.834,x+.834,z+2.347,z+2.662,2,'graphite','shopglass',-.189)
  opts=[(.003,3.006,87.917,Store('ANTIQUE JEWELLERS','pub_ink','jewels','363','carved','pub_ticket',.221,1,1,True,.488,1,.27,'',.916,.361)),
        (3.11,6.393,87.866,Store('THE   Cigar   BOX','pub_azure','cigar','361','roman','pub_gilt',.214,1,1,True,.473,0,0,'',.906,.753)),
        (8.703,14.465,87.697,Store('Thistle Do Nicely','pub_navy','gifts','351','italic','pub_gilt',.423,1,1,False,.543,3,.171,'',.971,.71)),
        (15.843,19.14,87.539,Store('ANGELS with BAGPIPES','pub_ivory','dining','343','roman','pub_chocolate',.263,1,1,False,.486,0,0,'',.856,.175))]
  for l,r,z,opt in opts:
   holes.append(box(l,z-.263,r,91.093))
   tenancy(a,l,r,z,91.232,opt,inside)
  lettering(a,'SPECIALIST   CIGAR   MERCHANTS',4.756,91.243,2.856,.086,'pub_ticket','italic',.303)
  # A pierced iron gate a few steps up. The separate entry lets the flat sit
  # half a storey above the shops, with an oculus on the next landing.
  x=15.144;z=87.659
  holes.append(Polygon(arcwindow(x,z-.093,1.119,90.874,.461)))
  arch_trim(a,x,z,1.117,3.215,.474,'dressdark',.168)
  a.block(x-.545,x+.545,z-.281,91.363,-1.038,-.884,'pub_elm')
  for y in [88.214,89.117,90.464,90.747]:
   g.block(x-.538,x+.538,y,y+.039,-.192,-.125,'rail')
  for u in seq(x-.462,x+.46,9):
   g.rod((u,-.176,z+.506),(u,-.176,90.87+.357*sqrt(1-((u-x)/.533)**2)),.015,'rail',6)
   g.tube(ngon(u,90.576,.047,9),-.169,.009,'rail',5,closed=True)
  for i in range(5):
   d=.967-i*.295
   a.block(x-.553,x+.554,z-.623,z+.156*(i+1),d-.321,d+.017,'step',.87+.075*cos(i),.172)
  for u in [x-.461,x+.466]:
   g.rod((u,.894,z+.081),(u,.894,z+1.075),.028,'rail')
   g.rod((u,.948,z+1.068),(u,-.134,z+1.603),.032,'rail',8)
   t.ball(g.pos(u,.939,z+1.076),.059,'rail',9,5)
  g.sign('345',x,-.109,90.669,.241,.103,'pub_ticket',font='roman')
  holes.append(Point(x,92.101).buffer(.428,quad_segs=9))
  oculus(a,x,92.101,.434,'dressdark','sash','glass',True)
  for i,u in enumerate([.826,2.524,4.448,6.276,9.041,10.756,12.464,13.992,16.898,18.485]):
   for k,(s,h)in enumerate([(91.936,2.393),(95.553,2.048),(98.812,2.013),(101.942,1.818)]):
    upper=k!=0
    if 4<=i<=7 and not upper:
     windows.append(Light(u,s-.346,1.268,2.801,1,1,'whitewood','roll',trim='pale'))
     continue
    if i==7 and k in [1,2]:u=14.018
    windows.append(Light(u,s,1.043 if i!=0 else 1.086,h,3,1,'sash','slim',trim='pale',lit=.06))
  for v in windows:
   sash(g,v,1 if v.z<99.15 else 0);holes.append(v.poly())
   if v.z>=95:continue
   if v.x<7 or v.x>16:
    h=v.z+v.h+.236
    voussoirs(g,arc(v.x,h,.641,8,.021,pi-.021,rz=.221),arc(v.x,h,.814,8,.012,pi-.012,rz=.446),'boss',.051,-.136,.866,.024)
  pipes=[.134,7.545,15.993,L-.228]
  coursing(f,84.344,104.594,holes,'stone','rustic',1.083,baseZ=87.587,sills=[90.915,91.593,94.792,98.409,101.692,104.321],pipes=pipes,exposure=1.353,rich=2)
  for u in pipes:
   castpipe(g,u,87.791 if u<.5 else 91.292,104.764,.124,.057,'rail',0,2)
   if u>3:
    u2=8.573 if u<13 else 15.747 if u<18 else 21.256
    t.pipe([g.pos(u,.118,91.469),g.pos(u2,.163,91.233),g.pos(u2,.184,90.71),g.pos(u2,.189,87.516)],.042,'railblack',7)
  for y in [94.733,94.961]:
   mould(a,8.191,14.718,y,.872,'pale',.052)
  mould(a,-.044,L+.034,104.146,.688,'dressdark',.043,'cornice')
  ironx=15.76
  lamp(g,ironx,91.264,.85,'rail',.878,True,31)
  for l,r in [(0,5.582),(9.606,14.784),(19.006,L)]:
   gutter(g,104.639,l,r,.214)
  g.block(8.911,13.089,91.247,91.312,-.097,.246,'lead')
  # Street display stands and outdoor tables.
  for u in [9.367,13.85]:
   p=g.at(u,.796)
   for s in [-1,1]:
    g.rod((u+s*.154,.583,87.713),(u+s*.154,1.119,87.713),.027,'iron',7)
    for d in [.583,1.136]:t.ball(g.pos(u+s*.154,d,87.667),.043,'iron',6,4)
   g.rod((u-.174,.82,87.72),(u+.174,.82,87.72),.026,'iron')
   t.cyl(p,87.71,89.632,.019,'graphite',7)
   g.block(u-.284,u+.283,87.893,89.459,.643,.932,'pub_ink')
   for i in range(9):
    for c in range(4):
     v=u+(c-1.5)*.134;k=87.924+.166*i
     g.block(v-.058,v+.056,k,k+.144,.921,.956,'ivory')
     g.block(v-.055,v+.055,k+.017,k+.138,.944,.964,['naval','pub_moss','pub_crimson','skyblue','pub_sienna','pub_ink','pub_cafe'][(i+2*c+int(u))%7])
     g.face([(v-.044,k+.027),(v-.011,k+.099),(v+.05,k+.028)],.965,'ivory'if i%3 else 'pub_ticket')
    g.block(u-.286,u+.281,87.914+.166*i,87.929+.166*i,.955,.978,'rail')
   g.sign('EDINBURGH',u,.953,89.405,.496,.081,'pub_ticket',font='narrow')
  for u,d in [(16.64,1.597),(18.368,1.359),(18.199,2.858)]:
   p=g.at(u,d);y=grade(*p)+.144
   table(g,u,d,y,.359,.73,'pub_coal','chrome')
   for k in [-1,1]:seat(g,u+k*.525,d,y,k*pi*.462,'graphite','pub_coal','chrome',True)
  flower=g.at(18.845,.482)
  g.rod((18.842,.031,91.111),(18.842,.649,91.116),.025,'rail')
  for k in [-1,1]:g.rod((18.845+.209*k,.482,90.541),(18.845,.484,91.104),.008,'rail')
  floral(t,flower,90.351,.627,'pub_leaf','pub_moss',20,['paper','pub_crimson','pub_rose','ivory'])
  # Enamel menu and a painted pair of wings inside the glazed door.
  board(g,16.163,.241,88.778,.316,.582,['ANGELS','-','LUNCH','DINNER','-','LOCAL'],'pub_elm','paper','pub_ink',.038)
  for k in [-1,1]:
   x=16.868
   for i in range(7):
    u=x+k*(.092+.035*i)
    g.beam((x+k*.046,88.033+i*.068),(u,88.245+.085*i),-.092,-.085,.026,'whitewood')
def north(out,path):
 from north_gables import double
 double(out,path,F,E)

def stair_drum(out,path):
 c=(29.361,294.282);R=1.372;start=-3.261;end=-.039
 with out.begin(path,'Advocate’s  ·  turnpike stair and cap')as m,out.begin(path,'Edges of the turnpike  ·  stone and slate')as j:
  f=Curve(m,c,R,start,end);g=f.swap(j)
  wins=[]
  for i,z in enumerate([87.491,90.798,94.276,97.814,101.466]):
   p=Light(f.L*(.462 if i%2 else .601),z,.531,1.055,2,1,'sash','slim',trim='dressdark')
   wins.append(p.poly());sash(g.tangent(p.x,-.026),p,1,False);margins(g,p,0)
  coursing(f,84.441,106.015,wins,'harled','sneck',.918,rich=-1)
  h=Curve(m,c,R,end-.015,start+tau+.008)
  h.block(0,h.L,85.158,105.975,-.392,0,'harled')
  for z in [86.645,92.481,100.079,105.802]:
   m.lathe(c,[(z,R-.118),(z+.074,R+.034),(z+.209,R+.051),(z+.266,R-.105)],'dressdark',28,.791,.204)
  steeple(j,c,[(105.974,1.486),(106.081,1.461),(106.168,1.382),(108.994,.053)],'shingles',36,0,.831)
  finial(j,c,108.895,.774,'lead')
def returns(out,path):
 with out.begin(path,'Rear landings  ·  roughcast and ashlar')as m,out.begin(path,'Window ironwork and stair lighting',.004)as j,out.begin(path,'High Street  ·  twin wallheads and swept dormers')as roof:
  for k,(p,q)in enumerate([(A,I),(I,H),(H,F),(E,D),(D,C),(C,B)]):
   f=m.wall(p,q);L=f.L;g=f.swap(j);t=f.swap(roof)
   holes=[];windows=[];height=104.639
   if k in (1,4):
    name,P,Q,w,z,hi,h,head=THROATS[0 if k==4 else 1]
    x=f.local(P)[0]
    holes.append(Polygon(arcwindow(x,z-.596,w,z+h,head,22)))
    round_crown(g,x,z-.178,w,h+.178,head)
    g.block(-.033,L+.121,z+h+head+.436,z+h+head+.541,-.183,.115,'dressdark',.801,.163)
    if k==1:
     xs=[1.014]
     lamp(g,L-.157,89.698,.807,'rail',.819,True,18)
    else:
     xs=[1.021,5.239,7.319]
     castpipe(g,L-2.244,85.2,height,.104,.059)
     lamp(g,x-.915,89.323,.669,'iron',.808,True,25)
     lamp(g,L-.933,88.677,.67,'rail',.811,True,27)
     g.sign('357',x-.009,.131,88.868,.34,.107,'pub_ticket',font='roman')
    for x in xs:
     for i,z in enumerate([89.572,92.952,96.162,99.611,102.364]):
      windows.append(Light(x,z,.951,1.654 if i<4 else 1.508,3,1,'sash','slim',trim='dressdark'))
   if k in (2,3):
    xs=[1.461,3.657]if k==2 else [1.258,3.824]
    for x in xs:
     for i,z in enumerate([86.744,90.111,93.755,96.76,99.629,102.575]):
      windows.append(Light(x,z,.927,1.791 if i<2 else 1.517,3,1,'sash','slim',trim='dressdark'))
    for x in [.261,L-.343]:castpipe(g,x,84.762,104.713,.089,.042,'rail',0,1)
   if k in [0,5]:
    # The wings touch existing buildings here. Stop the party wall against
    # the outermost tunnel lining just above the arch.
    f.block(0,L,88.866 if k==0 else 84.114,height,-.264,-.003,'ashlar',.782,.171)
    continue
   for v in windows:sash(g,v,1 if v.z<96 else 0);holes.append(v.poly())
   coursing(f,82.542,91.787,holes,'smoke','rustic',.911,baseZ=85.78,sills=[89.213,91.561],exposure=1.264,rich=1)
   coursing(f,91.787,height,holes,'harled',tone=.831,rich=-1)
   mould(g,-.021,L+.032,91.508,.673,'dressdark')
   mould(g,-.045,L+.086,height-.361,.685,'dressdark',kind='cornice')
   gutter(t,height+.056)
  # Return walls and joists create dark recesses behind the gable windows.
  for z in [91.44,95.121,98.314,101.675,104.468]:m.solid(G.buffer(-.338,join_style=2),z-.136,z,'blackroom')
  # Deep slate pitch along the street, with the projecting rear stacks to the north.
  fa=roof.wall(B,A)
  shape=Polygon([A,(12.126,292.979),(34.547,293.238),B])
  pitched(roof,shape,104.611,3.776,B,A,.513,'tiles','ashlar',.854,1)
  for u,Z in [(7.544,109.312),(16.718,109.906)]:
   a=fa.sub(u-2.345,u+2.373,.186)
   width=a.L
   body=Polygon([(0,103.943),(width,103.943),(width,105.316),(width/2,Z),(0,105.32)])
   v=[Light(x,104.723,.903,1.661,3,1,'sash','slim',trim='dress')for x in [1.428,3.285]]
   coursing(a,103.94,Z,[p.poly()for p in v],'stug','rustic',1.024,sills=[104.662,106.57],exposure=1.364,rich=1,skin=body)
   for p in v:sash(a,p,1)
   for sign in [-1,1]:
    k=width*.5+width*sign*.5
    a.beam((k,105.191),(width*.5,Z+.031),-.442,.104,.119,'coping')
    a.block(k-.102,k+.089,104.253,105.427,-2.132,.031,'ashlar')
    pts=[a.pos(k,-.213,105.197),a.pos(width*.5,-.238,Z-.067),a.pos(width*.5,-5.636,Z-.109),a.pos(k,-5.621,105.188)]
    slate(roof,pts,'tiles')
   stack(a,width*.5,-.331,Z-1.115,Z+.703,1.321,.68,3,'smoke')
  for x in [1.587,4.238,11.315,13.602,19.944]:
   a=fa.sub(0,fa.L,-.583)
   k=a.sub(x-.699,x+.699)
   # Low swept roof rather than a pointed gable.
   k.block(0,k.L,104.563,106.397,-1.737,-.49,'slate')
   k.block(-.054,k.L+.056,106.231,106.431,-2.346,.093,'lead')
   k.windowframe(.699,104.741,1.342,1.594,.149,-.635,.03,'lead')
   v=Light(.699,104.799,1.106,1.391,3,1,'whitewood','bare')
   sash(k,v,1,False)
   for side in [-1,1]:
    lag=.699+.634*side
    slate(roof,[k.pos(lag,.016,106.357),k.pos(lag+.318*side,-.038,104.94),k.pos(lag+.277*side,-1.861,104.939),k.pos(lag,-2.272,106.32)],'tiles')
  for x,z in [(.478,109.781),(7.267,109.041),(13.546,107.44),(20.89,107.624)]:
   stack(fa,x,-5.313,106.58,z,.738,1.422,0,'smoke',1)
   for y in seq(-5.85,-4.791,4):
    p=fa.at(x,y);roof.lathe(p,[(z+.122,.121),(z+.601,.102),(z+.628,.131),(z+.671,.13),(z+.678,.076),(z+.33,.077)],'pots',10)
 stair_drum(out,path)
