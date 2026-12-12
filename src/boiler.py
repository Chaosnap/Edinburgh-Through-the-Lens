"""The former boiler house, Advocate's Close. Split garden level and double-height bar.
HES LB30085, survey 288813520. Furniture and interior layout are illustrative.
"""
from advocates import *
from publican import *
P=(33.099,235.639)
Q=(41.418,235.904)
R=(40.889,251.532)
S=(32.596,251.261)
FOOT=Polygon([P,Q,R,S])
FLOOR=73.666
SHELF=76.366
def ironlight(f,x,z,d=.509,watts=18):
 f.rod((x,.025,z),(x,.102,z),.073,'rail',12)
 f.m.pipe([f.pos(x,d1,z+h)for d1,h in [(0,0),(.126,0),(.197,.101),(.275,.143),(.368,.132),(d-.034,.076),(d,0),(d,-.126)]],.018,'iron',7)
 f.m.lathe(f.at(x,d),[(z+y,r)for y,r in [(-.251,.175),(-.228,.155),(-.195,.094),(-.162,.072),(-.157,.057),(-.06,.049)]],'iron',16)
 f.m.cyl(f.at(x,d),z-.268,z-.251,.151,'pearl',18)
 f.m.ball(f.pos(x,d,z-.291),.064,'neon',9,5)
 if watts:f.m.out.light(f.m.path,'Pool on door',f.pos(x,d,z-.377),[1,.61,.34],watts,.118)
def main_door(f,g,t):
 x=10.114;w=2.257;r=x+w*.5;l=x-w*.5;y=FLOOR
 holes=[Polygon(arcwindow(x,y-.056,w,76.011,.439,26))]
 # Segmental arch wraps a single pane between two shutters.
 arch_trim(t,x,y,w,76.011-y,.439,'pale',.279,1)
 t.tube(arc(x,76.005,w*.5+.188,24,rz=.621),.081,.031,'dress',8)
 t.tube(arc(x,76.005,w*.5,24,rz=.439),-.16,.042,'pub_elm',7)
 g.face(arcwindow(x,y,w+.014,76.019,.435,28),-.193,'shopglass')
 for u in (l,r):g.block(u-.04,u+.04,y-.067,76.045,-.269,-.117,'pub_elm')
 for u,k in [(l,-1),(r,1)]:
  g.block(u-.042,u+.038,y-.049,76.071,-.201,.038,'pub_stain')
  a=g.sub(u if k>0 else u-1.114,u+1.114 if k>0 else u,.113 if k>0 else .396,.392 if k>0 else .119)
  shutter(a,0,a.L,y+.091,76.085,'pub_ink',-k)
  for z in [y+.32,y+2.277]:
   g.rod((u,-.042,z),(u,.307,z),.038,'iron')
  lantern(g.m,g.at(u-.137*k,.014),y+.024,.214,'graphite','neon',1.15)
 t.block(l-.142,r+.146,72.513,y,-.447,.432,'step',.927,.216)
 t.block(l-.235,r+.219,72.431,y-.162,-.167,.697,'step',.781,.183)
 t.block(l-.037,r+.021,y-.018,y+.016,-.284,.071,'pub_brass')
 # Glazed inner door and a menu case attached to its second shutter.
 x=13.148;l=x-.504;r=x+.504;h=y+2.268
 holes.append(box(l-.127,y-.067,r+.126,h+.101))
 g.windowframe(x,y-.059,1.317,2.426,.133,-.273,-.057,'pub_elm')
 g.windowframe(x,y+.019,1.051,2.266,.105,-.334,-.189,'pub_elm')
 g.panel(x-.441,x+.441,y+.229,h-.119,-.238,'rainpane')
 g.block(l,r,y-.049,y+.263,-.415,-.205,'pub_stain')
 g.block(l+.051,r-.052,y+.053,y+.117,-.218,-.176,'pub_brass')
 g.rod((x-.284,-.064,y+.633),(x-.284,-.064,y+1.411),.019,'pub_brass',8)
 for h0 in [y+.689,y+1.363]:g.rod((x-.284,-.213,h0),(x-.284,-.058,h0),.021,'pub_brass',7)
 t.windowframe(x,y-.063,1.66,2.729,.212,-.244,.086,'pale')
 t.block(x-.838,x+.842,h+.069,h+.404,-.216,.134,'dress')
 t.block(l-.264,r+.251,y-.972,y,-.413,.468,'step',.806,.123)
 t.block(l-.326,r+.292,y-1.166,y-.178,-.239,.736,'step',.712,.159)
 t.block(l-.362,r+.35,y-1.18,y-.334,-.183,.937,'step',.773,.206)
 a=g.sub(13.823,14.812,.109,.692)
 shutter(a,0,a.L,y+.116,h+.116,'pub_ink',-1)
 board(a,a.L*.5,.189,y+.794,.744,.736,[('THE DEVIL’S',1.08,'pub_ticket','roman'),'ADVOCATE','-','OPEN  DAILY','12.00 – LATE'],'pub_elm',size=.072)
 ironlight(t,x,76.653,.418,25)
 ironlight(t,10.891,76.892,.744,18)
 g.block(12.168,12.431,74.413,74.951,.079,.184,'pub_brass')
 g.block(12.192,12.398,74.438,74.925,.16,.195,'pub_ink')
 for i,s in enumerate(['THE','DEVIL’S','ADVOCATE','9']):
  g.sign(s,12.294,.199,74.811-.076*i,.178,.042,'ivory',font='light')
 # Change in rainwater pipe direction to skirt the shutters.
 for x,k in [(11.899,1),(8.664,-1)]:
  a=x+k*.242
  castpipe(t,a,73.339,75.722,.117,.059,'rail',0,1)
  t.m.pipe([t.pos(a,.117,75.647),t.pos(a,.117,75.955),t.pos(x,.121,76.243),t.pos(x,.121,76.913)],.058,'rail',9)
  castpipe(t,x,76.854,81.221,.118,.061,'rail',0,2)
  t.m.cyl(t.at(x,.121),76.296,76.368,.076,'iron',9)
 return holes
def interior(out,path):
 with out.begin(path,'The gantry  ·  bottles, brass and bar mirror')as m,out.begin(path,'Timber bar  ·  chairs, cask, tables and gallery',.003)as t,out.begin(path,'Bar  ·  plaster, lamps and timber screen')as j:
  f=m.wall(S,P);g=f.swap(t);b=f.swap(j);y=FLOOR
  room=FOOT.buffer(-.351,join_style=2)
  m.solid(room,72.771,y,'pub_tavern')
  m.solid(room,79.816,80.438,'pub_tavern')
  for i in range(17):
   u=i*.839+.718
   b.block(u-.068,u+.092,79.537,79.838,-7.818,-.321,'pub_stain')
  b.block(.016,8.322,76.145,SHELF,-8.021,-.225,'pub_tavern')
  b.block(7.968,8.23,y-.268,76.291,-8.118,-.117,'pub_coal')
  b.block(.296,15.484,y-.091,79.916,-7.781,-7.631,'pub_tavern')
  g.block(8.655,15.509,y-.063,y+1.193,-5.688,-4.937,'pub_tavern')
  g.block(8.531,15.539,y+1.094,y+1.174,-5.731,-4.776,'pub_elm')
  g.block(8.553,15.551,y+1.014,y+1.093,-5.143,-4.792,'pub_brass')
  for x in seq(8.996,15.037,8):
   g.windowframe(x,y+.144,.681,.821,.079,-4.979,-4.908,'pub_stain')
   g.rod((x,-4.953,y+.183),(x,-4.668,y+.183),.018,'pub_brass',7)
  g.rod((8.677,-4.693,y+.183),(15.24,-4.693,y+.183),.031,'pub_brass',9)
  back=f.sub(0,f.L,-7.606)
  drinks(back,8.431,15.217,y+.982,2.885,6,.419,'bar',7,1,continuous=True)
  back.block(8.365,15.364,y+.141,y+1.025,-.06,.71,'pub_stain')
  # Carved fascia carried by the gallery comes afterwards.
  back.rod((11.944,.351,78.715),(11.944,.447,78.715),.536,'pub_brass',32)
  back.rod((11.944,.432,78.715),(11.944,.469,78.715),.497,'pub_cream',32)
  for u in seq(0,tau,12)[:-1]:
   back.rod((11.944+.411*cos(u),.474,78.715+.411*sin(u)),(11.944+.471*cos(u),.474,78.715+.471*sin(u)),.017,'ink',6)
  for x,z in [(12.11,79.042),(11.77,78.584)]:back.rod((11.944,.49,78.715),(x,.49,z),.016,'ink',6)
  for x in seq(9.248,14.329,6):
   p=f.at(x,-4.177)
   for a in [0,pi/2,pi,pi*1.5]:m.rod((*xyplus(p,a,.239),y),(*xyplus(p,a,.136),y+.729),.021,'pub_stain',6)
   m.cyl(p,y+.712,y+.789,.221,'pub_elm',16)
   m.pipe([(*xyplus(p,a,.187),y+.29)for a in seq(0,tau,14)[:-1]],.013,'pub_brass',6,True)
   lantern(m,f.at(x,-5.163),y+1.174,.213,'rail','neon')
  for x in [9.216,10.852,12.714,14.438]:
   pendant(j,f.at(x,-5.158),76.028,79.761,.199,'pub_brass','bulb',16)
   pendant(j,f.at(x,-6.815),77.511,79.749,.163,'rail','neon',24)
  for x,d in [(9.483,-1.727),(11.722,-2.633),(14.364,-2.872)]:
   table(g,x,d,y,.365,.772,'pub_butcher')
   for k in [-1,1]:seat(g,x+k*.596,d,y,k*pi*.51,'pub_elm','claret','pub_stain',True)
   lantern(m,f.at(x,d),y+.774,.195,'rail','neon',2)
  cask(m,f.at(8.782,-.865),y,.303,.96)
  for u in [9.142,10.721,12.441,14.131]:
   pendant(m,f.at(u,-2.863),77.514,79.712,.244,'iron','amber',24)
  out.light(path,'Shelf wash',f.pos(11.786,-6.644,77.968),[1,.647,.369],63,.188,f.pos(11.78,-7.23,76.75),(4.7,.24))
  # Mezzanine behind the upper openings.
  q=g.sub(0,g.L,-1.431)
  railing(q.sub(8.324,15.178),78.467,.939,'rail',0)
  q.block(8.142,15.416,78.231,78.474,-5.121,.093,'pub_tavern')
  finish_bar_detail(f,b,g)

def stonehouse(out,path):
 with out.begin(path,'Boiler house  ·  rusticated exposed stone')as m,out.begin(path,'Boiler house  ·  shutters and shop fittings',.005)as j,out.begin(path,'Boiler house  ·  margins and restored skews')as r:
  for k,(a,b)in enumerate([(S,P),(P,Q),(Q,R),(R,S)]):
   f=m.wall(a,b);g=f.swap(j);t=f.swap(r);L=f.L
   holes=[];lights=[]
   if k==0:
    holes=main_door(f,g,t)
    lights=[Light(9.346,77.286,1.179,1.836,2,1,'sash','roll',trim='pale'),Light(10.853,77.282,1.191,1.841,2,1,'sash','roll',trim='pale'),Light(13.225,77.276,1.096,1.87,2,1,'sash','slim',trim='pale')]
    for x in [1.201,3.827,6.321]:
     lights.append(Light(x,77.339,1.167,1.884,2,1,'whitewood','slab',trim='pale',lit=.091))
    castpipe(t,.477,76.222,81.118,.103,.059,'rail',0,2)
    awning(g,.217,7.641,76.99,.616,.195,'pub_awning',.257)
    for x in [1.125,4.004,6.649]:
     for s,y in [('DEVIL’S',76.716),('ADVOCATE',76.607)]:g.sign(s,x,.631,y,.865,.081,'signwhite',font='roman')
    mould(t,.114,L-.201,79.935,1.123,'dressdark',.038,'belt')
   else:
    for x in seq(1.459,L-1.48,max(1,round((L-2.946)/3.504))):
     lights.append(Light(x,77.239,1.142,1.924,3,1,'sash','roll',trim='pale'))
     if k==1 and x>2.41:lights.append(Light(x,73.911,1.097,1.859,2,1,'sash','slim',trim='dress'))
    if k==3:
     x=L*.502
     # Service link into the upper court.
     h=SHELF+2.857
     lights=[Light(1.299,77.18,.961,1.798,2,1,'sash','slim'),Light(L-1.277,77.069,1.075,1.856,2,1,'sash','slab')]
     holes.append(box(x-1.366,76.221,x+1.366,h))
     framed_glass(g,x-1.376,x+1.376,76.252,h,3,'pub_elm','shopglass',-.138,False,[78.567])
     g.windowframe(x,76.113,3.156,3.331,.223,-.233,.075,'pale')
     awning(g,x-2.214,x+2.214,79.617,.903,.291,'pub_awning',.301)
     g.sign('THE  DEVIL’S  ADVOCATE',x,.919,79.17,2.54,.142,'signwhite',font='roman')
     g.block(x-1.669,x+1.676,75.52,76.36,-.345,.666,'step')
     g.block(x-1.782,x+1.768,75.42,76.185,-.283,.923,'step')
     for u in [x-1.388,x+1.383]:ironlight(t,u,79.039,.48,14)
   for v in lights:sash(g,v,1);holes.append(v.poly())
   # South-facing terrace is several metres higher than the lane.
   coursing(f,69.558,80.61,holes,'stug'if k in [0,3]else 'smoke','rustic',1.15,baseZ=73.06 if k<2 else 76.22,sills=[73.324,76.041,79.555,80.251],pipes=[.488,8.246,11.701]if k==0 else [1.918],exposure=1.181,rich=2 if k==0 else 1)
   mould(t,-.118,L+.114,80.387,.982,'dress',.058)
   t.block(-.108,L+.112,80.582,80.705,-.477,.142,'coping')
   for x,sign in [(.117,1),(L-.119,-1)]:
    for i in range(12):
     z=76.401+i*.323
     q=x+sign*(.429 if i%2==0 else .219)
     t.block(min(x-.121,q),max(x+.121,q),z+.006,z+.319,-.144,.077,'pale',.852+.138*sin(i*12.03),.113)
  # Squared cap over a rounded boiler-house corner.
  C=(33.719,236.316)
  f=Curve(m,C,1.031,radians(141),radians(307));t=f.swap(r)
  v=Light(1.299,74.227,.661,1.385,2,1,'whitewood','slim',trim='dress')
  coursing(f,71.064,79.43,[v.poly()],'grey','sneck',1.082,baseZ=73.,sills=[73.812,75.778,79.002],exposure=1.037,rich=1)
  sash(t.tangent(v.x,-.038),v,1,False);margins(t,v)
  square_transfer(m,Curve(m,C,1.035,.041,tau+.041),78.986,.942,.926,'dressdark',7)
  r.xyzbox((32.747,235.312,79.79),(34.718,237.322,80.616),'stone')
  # Modern zinc penthouse, canopied at the north end.
  lo=[(33.862,237.069),(41.115,237.272),(40.707,250.981),(33.419,250.718)]
  hi=[(33.089,235.193),(41.317,235.367),(40.85,251.467),(32.765,251.162)]
  r.solid(FOOT.buffer(-.136,join_style=2),79.891,80.546,'zinc')
  for k,(a,b)in enumerate(zip(lo,lo[1:]+lo[:1])):
   f=r.wall(a,b);L=f.L
   if k==3:
    lights=[(.161,3.625,80.62,83.059,3),(4.121,7.616,80.613,83.056,3),(8.417,L-.239,80.621,83.051,4)]
   elif k==0:lights=[(.229,L-.276,80.665,83.036,5)]
   else:lights=[(x-.656,x+.661,80.884,82.994,1)for x in seq(1.161,L-1.338,max(1,round((L-2.31)/2.661)))]
   plane(f,80.546,83.217,lights,'patent',.72)
  for k,(a,b)in enumerate(zip(hi,hi[1:]+hi[:1])):
   f=r.wall(a,b);L=f.L
   plane(f,83.103,85.592,[(.207,L-.206,83.468,85.333,8)]if k==1 else [],'courtmetal',1.317)
  r.solid(Polygon(hi),83.06,83.151,'graphite')
  r.solid(Polygon(hi).buffer(.035),85.53,85.711,'zinc')
  for p in [(39.174,239.869),(39.267,242.844),(37.639,249.691)]:
   m.lathe(p,[(85.596,.266),(86.392,.226),(86.45,.285),(86.566,.291),(86.57,.189),(86.728,.214)],'rail',14)
def courtwalls(out,path):
 with out.begin(path,'Bar  ·  terrace and stone returns',.004)as m,out.begin(path,'Reclaimed iron  ·  signs and courtyard lighting')as j:
  a=(30.677,251.881);b=(31.217,243.349);c=(32.873,243.403)
  pl=Polygon([a,b,c,S,(32.57,251.98)])
  m.solid(pl,71.887,76.213,'courses',.891,.146,top='flagstone')
  for i,(p,q)in enumerate([(a,b),(b,c)]):
   f=m.wall(p,q);t=f.swap(j);L=f.L
   z=76.228
   if i==1:
    f.block(-.02,L+.016,72.006,76.173,-.238,.032,'harled')
    g=f.sub(.264,L-.119,.043)
    door(g,g.L/2,73.421,g.L-.114,2.146,'pub_elm',1,.0,'pale',.132)
    g.block(-.061,g.L+.044,73.371,75.514,-.038,.137,'pub_elm')
    for u in seq(.079,g.L-.043,9):g.block(u-.007,u+.007,73.511,75.471,.12,.143,'pub_tavern')
    g.m.ball(g.pos(g.L-.139,.184,74.431),.047,'rail')
   else:
    f.block(0,L,72.163,76.222,-.241,.017,'renderdark',.848,.184)
    for x in [4.344,6.472]:
     f.block(x-.461,x+.469,75.157,75.716,.012,.043,'iron')
     for k in range(9):f.block(x-.438,x+.446,75.186+.057*k,75.196+.057*k,.04,.073,'zinc')
   f.block(-.069,L+.075,76.016,76.304,-.224,.171,'coping',1.068,.097)
   t.rod((0,.123,z+.092),(L,.123,z+.092),.044,'rail',8)
   t.block(0,L,z+.088,z+.162,-.196,.154,'grime')
   railing(t,z+.104,1.099,'iron',0,.132)
   for x in seq(.047,L-.049,max(1,round(L/.131))):
    j.lathe(f.at(x),[(z+1.168,.012),(z+1.245,.021),(z+1.352,.002)],'iron',5)
   for x in seq(.296,L-.298,round(L/.734)):
    f.block(x-.361,x+.364,z+.121,z+.337,-.269,.089,'rail')
    floral(j,f.at(x,-.053),z+.242,.281,'pub_ivy',None,7)
  f=j.wall(b,c);x=.837;y=76.647
  f.rod((x,-.081,y),(x,.096,y),.555,'pub_ink',40)
  f.tube(ngon(x,y,.512,43),.112,.013,'pub_gilt',7,closed=True)
  for text1,yy,w,h in [('THE',.302,.228,.071),('DEVIL’S',.161,.55,.108),('ADVOCATE',.016,.748,.104),('BAR    &    KITCHEN',-.118,.637,.045),('↓',-.315,.159,.113)]:
   f.sign(text1,x,.126,y+yy,w,h,'ivory',font='roman')
  f=j.wall(S,P)
  # Velvet ropes at the two separate entrances.
  for u in [8.358,8.874]:
   p=f.at(u,.918)
   j.lathe(p,[(73.328,.131),(73.366,.139),(73.442,.026),(74.055,.019),(74.079,.048),(74.109,.042)],'pub_ink',10)
  j.pipe([f.pos(x,.918,74.063-.149*sin(pi*i/10))for i,x in enumerate(seq(8.358,8.874,10))],.014,'ink',7)
  easel(f,14.311,1.146,73.139,[('THE  DEVIL’S',.98,'pub_ticket','roman'),'ADVOCATE','-',('LUNCH',1.37,'ivory','italic'),('DINNER',1.26,'ivory','italic'),('WHISKY',1.29,'ivory','italic')],.737,1.152,'pub_tavern',.084)
  floral(j,f.at(14.988,.708),73.116,1.115,'pub_holly','pub_ink',19)
  # Furniture in the upper court.
  g=j.wall(R,S)
  for u in [1.317,3.616,6.629]:
   table(g,u,1.392,76.246,.393,.739,'pub_smoke','iron',True)
   for k in [-1,1]:seat(g,u+k*.567,1.348,76.238,k*pi*.556,'rail','graphite','iron',True)
   lantern(j,g.at(u,1.383),76.983,.206,'graphite','lampglow')
  for u in [.229,1.956,5.811,8.241]:floral(j,g.at(u,.531),76.247,.984,'pub_laurel','pub_ink',13)
def devils(out):
 path=out.group('05 / Advocate’s Close / 9 · The Devil’s Advocate','Former boiler house, altered for hospitality, upper terrace and modern addition. Interpretive reconstruction of the bar.',OSM='288813520')
 stonehouse(out,path);interior(out,path);courtwalls(out,path)

def finish_bar_detail(f,b,g):
 m=f.m;y=FLOOR
 # Natural oak rail, a rack of hanging stemware and hand-pulls set into a brass drip tray.
 b.block(8.06,8.43,73.374,80.136,-7.736,-.299,'pub_coal')
 b.block(8.28,15.577,77.65,77.763,-7.817,-4.886,'pub_stain')
 b.block(8.101,15.608,77.61,78.492,-7.613,-7.319,'pub_tavern')
 b.block(8.209,15.498,77.71,78.71,-7.31,-7.291,'pub_tavern')
 b.sign('THE   DEVIL’S   ADVOCATE',11.813,-7.237,77.898,3.522,.153,'pub_ticket',font='roman')
 for k in range(3):
  x=10.891+k*.251
  p=f.at(x,-5.318)
  m.lathe(p,[(y+q,r) for q,r in [(1.196,.071),(1.271,.069),(1.315,.058),(1.42,.057),(1.462,.025),(1.579,.025),(1.684,.044),(1.777,.037),(1.816,.016)]],'pub_brass',10)
  f.rod((x,-5.316,y+1.478),(x,-5.189,y+1.478),.101,'pub_cream',16)
  f.sign(['ALE','IPA','RED'][k],x,-5.168,y+1.475,.133,.052,'pub_ink',font='roman')
 g.block(10.642,11.648,y+1.155,y+1.211,-5.571,-5.046,'pub_pewter')
 for u in seq(10.688,11.591,12):g.block(u-.012,u+.012,y+1.203,y+1.217,-5.561,-5.051,'graphite')
 for u in [9.124,9.834,12.967,14.126]:
  f.block(u-.264,u+.262,y+3.825,y+3.859,-5.415,-5.297,'pub_brass')
  for a in seq(u-.191,u+.191,4):
   p=f.at(a,-5.354)
   m.lathe(p,[(y+q,r)for q,r in [(3.556,.038),(3.665,.051),(3.692,.029),(3.706,.008),(3.786,.005),(3.798,.03),(3.815,.039)]],'shopglass',8)
 # Narrow whitewashed gallery looks down across the bar. Mirrors in real frames.
 wall=m.wall(f.at(8.433,-.325),f.at(8.433,-7.734))
 wall.block(.055,7.24,73.876,75.198,-.079,.012,'pub_stain')
 for k in range(6):
  u=k*1.116+.738
  wall.windowframe(u,73.932,.957,1.192,.068,-.027,.057,'pub_tavern')
  wall.windowframe(u,75.446,.956,1.191,.081,-.098,.048,'pub_gilt')
  wall.block(u-.426,u+.427,75.485,76.597,-.018,.017,'pub_mirror')
  if k%2==1:ironlight(wall,u,76.911,.306,4)
 for u in [8.947,13.511,14.578]:
  g.block(u-.133,u+.128,74.872,75.027,-5.061,-4.964,'pub_ink')
  for i in range(7):
   x=u-.068+i*.022
   g.block(x-.009,x+.011,75.002,75.214+.024*sin(i*2),-5.038,-4.998,'paper')
 for x,z in [(8.633,77.41),(15.21,77.42)]:
  m.cyl(f.at(x,-4.914),y,z,.049,'rail',9)
  m.cyl(f.at(x,-4.914),z-.054,77.728,.081,'pub_brass',8)
  m.cyl(f.at(x,-4.914),y,y+.318,.083,'rail',8)
