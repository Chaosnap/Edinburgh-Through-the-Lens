"""The former W & R Chambers and associated press buildings, Market Street.
Different window rhythms, courses and setbacks distinguish the interwar addition.
"""
from royal import *
B=(32.294,196.119);C=(32.24,196.618);D=(35.226,196.916)
E=(35.268,196.412);F=(52.224,198.1);G=(49.008,223.243)
I=(47.371,225.051);J=(32.547,225.429);K=(32.499,219.462);M=(30.841,219.493);N=(30.99,213.599);Q=(22.468,213.394)
S=(32.466,213.614)
V=(46.195,197.499)
PAC='pale'
TOP=81.154
def capping(f,z=80.256,advanced=True):
 L=f.L
 size=.49 if advanced else .341
 f.block(-.038,L+.038,z-.812,z-.684,-.171,.062,'dressdark',1.02,.096)
 f.block(-.069,L+.069,z-.071,z+.026,-.224,.112,'dress',1.058,.117)
 mould(f,-.172,L+.172,z+.033,.819,'dress',.091,'string',1.058)
 if advanced:
  for x in seq(.174,L-.174,max(1,round((L-.37)/.326))):
   f.block(x-.092,x+.092,z+.247,z+.433,-.073,.268,'dress',.951,.169)
   f.block(x-.099,x+.099,z+.418,z+.476,-.055,.311,'dress',.819,.148)
 f.block(-size,L+size,z+.432,z+.756,-.381,size,PAC,1.022,.14)
 mould(f,-size-.077,L+size+.077,z+.756,.752,DR,size-.069,'string',1.021)
 f.block(-size-.115,L+size+.115,z+.944,z+1.041,-.343,size+.115,'lead',.971,.19)
def triple(out,path):
 with out.begin(path,'Earlier stone  ·  three raised bays') as m,out.begin(path,'Bays of 1890  ·  stone, glass and soffit',.005)as j,out.begin(path,'Ground floor lounge  ·  café tables and service screens',.004)as t:
  f=m.wall(BAY,B);a=f.swap(j);L=f.L
  wins=[Light(x,z,1.123,h,1,1,'sash','slim',trim='dress')for x in [1.719,5.026,8.442]for z,h in [(66.701,2.29),(70.594,2.122),(74.098,2.031),(77.383,1.853)]]
  for v in wins:
   v.paint='whitewood'
   lightset(a,v,None,lit=v.x>6 and v.z==70.594)
   for side in [-1,1]:
    k=v.x+side*.631
    a.rod((k,.075,v.z+.06),(k,.075,v.z+v.h),.028,DR,6,.904,.134)
  holes=[v.poly()for v in wins]
  snecked.wall(f,65.59,73.629,holes,base=62.328,sills=[65.862,69.739,73.489],pipes=[.177,L-.419],intensity=1.162,tone=1.082)
  coursing(f,73.629,TOP,holes,'pale','ashlar',.813,baseZ=70.046,sills=[73.532,76.718,79.537],pipes=[L-.211],exposure=.933,rich=1,bond=.546)
  mould(a,-.074,L+.056,65.707,.918,DR,.048,'belt')
  mould(a,-.019,L+.029,73.383,.934,'dressdark',.016)
  for u in [.287,L-.259]:
   castpipe(a,u,62.597 if u<1 else 63.017,80.522,.143,.056,'rail',0,1)
   for side in [-1,1]:
    k=u+side*.193;a.rod((k,.061,65.906),(k,.061,72.923),.037,'dressdark',7)
  capping(a,80.228,False)
  # Polished ashlar framing to the two large shop lights.
  low=63.264;h=65.362
  holes=[]
  for l,r in [(.694,4.669),(5.384,9.429)]:
   holes.append(box(l,low,r,h))
   shopband(a,a,l,r,low,h)
   a.block(l-.074,r+.071,62.902,low-.114,-.121,.081,'lime',.893,.114)
   a.block(l-.063,r+.058,h-.268,h,-.19,-.154,'anodised')
  dressed_band(f,60.149,65.73,holes,'grey',.549,tone=.891)
  motel(a,L*.5,65.595,2.411,.159)
  for x in [.359,L-.413]:
   lamp(a,x,65.611,.498,'rail',.641,False)
  # The taller, unfenestrated party gable is visible from the bridge.
  g=m.wall((22.433,211.5),BAY)
  coursing(g,69.431,81.891,[],'grey','ashlar',.772,baseZ=70.643,sills=[81.6],exposure=1.233,rich=0)
  g.block(-.127,g.L+.064,81.821,82.137,-.223,.148,'coping',.815,.212)
  for p,q in [(B,C),(Q,END)]:
   g=m.wall(p,q);g.block(0,g.L,60.238,81.203,-.469,.008,'ashlar')
  a=f.swap(t)
  a.block(-.06,L+.012,62.032,62.465,-7.024,-.138,'oak')
  a.block(-.061,L+.046,65.368,65.674,-7.099,-.224,'muslin')
  a.block(-.033,L+.036,62.383,65.535,-5.723,-5.622,'navy')
  for i,x in enumerate([1.367,3.799,6.178,8.718]):
   table(a,x,-1.459,62.465,.436,.737)
   for k in [-1,1]:seat(a,x+k*.593,-1.389,62.464,k*pi*.462,'oak','bluegrey')
   pendant(t,a.at(x,-1.513),64.517,65.39,.178,'copper','pearl',19)
   a.windowframe(x,63.322,1.954,1.252,.072,-5.64,-5.485,'gold')
   a.block(x-.915,x+.917,63.368,64.504,-5.673,-5.558,'skyblue')
   for k in range(5):
    v=x-.836+k*.357
    a.block(v,v+.271,63.371,63.731+.244*sin(k+i),-5.574,-5.512,'navy')
  a.block(1.133,L-1.136,62.453,63.369,-4.47,-3.884,'umber')
  a.block(1.111,L-1.11,63.367,63.416,-4.495,-3.843,'oak')
  for u in [0,L]:a.block(u-.127,u+.129,62.014,65.74,-6.8,-.411,'casing')
def stairs(out,path):
 with out.begin(path,'No 20  ·  recessed stair light and dated entrance',.004)as m:
  f=m.wall(C,D);x=f.L*.5
  f.block(-.613,0,60.154,81.164,-.386,.517,'ashlar')
  f.block(f.L,f.L+.629,60.157,81.161,-.47,.513,'ashlar')
  for p,q in [(C,B),(D,E)]:
   a=m.wall(p,q)
   a.block(0,a.L,60.218,81.264,-.315,.074,'pale',1.05,.074)
  h=[Light(x,z,w,d,1,1,'sash','roll',trim='dressdark')for z,w,d in [(67.821,1.193,2.277),(71.633,1.178,2.058),(75.089,1.142,2.043),(78.482,1.098,1.592)]]
  z=62.986
  holes=[v.poly()for v in h]+[box(x-.863,z-.068,x+.863,z+2.523)]
  for v in h:sash(f,v,1)
  coursing(f,61.03,81.373,holes,'pale','ashlar',1.039,baseZ=62.811,sills=[66.54,67.711,78.178],exposure=.828,rich=1,bond=.526)
  door(f,x,z,1.726,2.52,'graphite',2,.563,'pale',.141)
  f.block(.297,f.L-.294,65.443,65.754,-.346,.123,'granite',1.035,.067)
  mould(f,.163,f.L-.163,65.665,.941,'dress',.086)
  f.windowframe(x,66.133,1.759,.976,.105,-.168,.118,'pale')
  f.block(x-.77,x+.77,66.184,67.063,-.069,.092,'pale',.93,.137)
  f.sign('1928',x,.115,66.595,1.151,.358,'dressdark',font='carved',tracking=1.032)
  f.sign('20',x,.142,65.576,.208,.119,'graphite',font='roman')
  for s in [-1,1]:
   u=x+s*.865
   f.block(u-.136,u+.136,77.742,80.417,-.083,.137,'dress')
   f.tube(arc(x,78.496,.788,26,pi,tau,rz=.55),.126,.042,'dressdark',7)
   for k in range(9):
    a=pi+k*pi/9
    v=x+.811*cos(a);zz=78.453+.533*sin(a)
    m.ball(f.pos(v,.14,zz),.073,'dress',7,4,rz=.095)
  mould(f,.391,2.594,80.137,.716,DR,.044,'cornice')
  capping(f,80.377,False)
  for u in [.142,f.L-.142]:castpipe(f,u,z-.087,80.784,.104,.047,'rail',0,1)

def newsroom(f,b,x,n,w,top,low,foot=False,lit=.04):
 R=rng('evening',f.a,x,top)
 width=w*n+(n-1)*.293;l=x-width/2;r=x+width/2
 # Chamfered, two-order reveal. The lower three floors share an uninterrupted mullion.
 for s,u in [(-1,l),(1,r)]:
  f.section(u-.011,u+.023,[(-.26,low),(-.26,top),(.06,top),(.06,low)],'dress',1.03,.123)
  w2=u+s*.163
  f.m.solid(Polygon([f.at(u,-.171),f.at(w2,.032),f.at(w2+s*.136,.032),f.at(w2+s*.136,-.336),f.at(u,-.342)]),low-.014,top+.023,'pale',.996,.114)
 for k in range(n):
  a=l+k*(w+.293);d=a+w
  if k:
   f.block(a-.291,a,low,top,-.39,-.025,'pale',.98,.092)
   f.block(a-.249,a-.041,low,top,-.11,.033,'pale',.95,.104)
  zs=[(low,top)] if top-low<3.42 else [(low,65.433),(66.921,69.421),(70.063,72.518),(73.146,top)]if low<65 else [(low,69.421),(70.063,72.518),(73.146,top)]
  for i,(z,h) in enumerate(zs):
   if h<=z+.166:continue
   if i:
    v=zs[i-1][1]
    b.block(a,d,v,z,-.313,-.169,'graphite')
    b.windowframe((a+d)/2,v+.042,w-.089,z-v-.079,.03,-.201,-.132,'iron')
    if z-v<1.0:
     for u in seq(a+.147,d-.147,6):b.block(u-.009,u+.009,v+.102,z-.109,-.163,-.114,'rail')
   casement(b,a,d,z,h,'sash',1,R,R.random()<lit,1 if z<74.24 else 0,'window',-.248)
   for u in (a+.158,d-.158):b.block(u-.01,u+.01,z,h,-.227,-.187,'sash')
   for v in [z+.168,h-.163]:b.block(a,d,v-.011,v+.011,-.203,-.18,'sash')
  b.block(a,d,low-.044,low,-.233,.054,'zinc')
 f.block(l-.197,r+.196,top,top+.134,-.249,.051,'pale',1.059,.139)
 f.block(l-.188,r+.189,low-.126,low,-.309,.041,'granite'if foot else DR,1.032,.131)
 return box(l-.012,low-.015,r+.012,top+.008)
def kaye(out,path):
 with out.begin(path,'1928  ·  interwar ashlar and metal spandrels')as m,out.begin(path,'Evening News  ·  metal frames, mullions and ironwork',.003)as j,out.begin(path,'Balustraded corner and lead flats')as t:
  for side,(a,b,xs)in enumerate([(E,F,[(2.838,2,1.285),(7.441,3,1.124),(12.062,2,1.247),(15.498,1,1.107)]),(F,G,[(2.035,1,1.091),(6.458,2,1.151),(11.451,3,1.14),(16.681,2,1.168),(22.415,2,1.123)])]):
   f=m.wall(a,b);g=f.swap(j);r=f.swap(t)
   holes=[];upper=[]
   for k,(x,n,w)in enumerate(xs):
    low=66.931 if (not side and k in (0,2)) or side and k>=2 else 64.568 if not side else 65.606
    if side and k==4:low=68.135
    holes.append(newsroom(f,g,x,n,w,75.783,low,True))
    if side and k==4:
     # Repeatedly modified window on the side landing.
     g.block(x-1.34,x+1.348,69.36,70.187,-.427,-.116,'graphite')
    width=w if n<3 else 1.198
    upper.append(newsroom(f,g,x,n,width,79.538,77.126))
   if not side:
    holes+=[box(.752,62.638,4.866,66.322),box(10.611,63.456,13.581,66.414)]
    g.block(.613,4.986,62.368,66.438,-.455,-.281,'railblack')
    for z in seq(62.631,66.346,54):g.block(.736,4.883,z,z+.023,-.319,-.254,'iron',.782)
    g.windowframe(2.796,62.355,4.571,4.331,.235,-.444,.093,'granite')
    g.block(.441,5.139,66.351,66.825,-.312,.245,'granite',1.017,.096)
    mould(g,.474,5.137,66.762,.636,'granite',.15)
    # The later entrance is below a cantilevered canopy.
    x=12.082;z=63.877
    g.block(10.507,13.731,63.251,66.546,-.544,-.527,'blackroom')
    framed_glass(g,10.599,13.621,63.684,66.423,4,'anodised','shopglass',-.412,False,[66.114])
    portal(g,x,z,1.769,66.412,False)
    g.block(x-1.887,x+1.883,66.439,66.647,-.208,1.871,'anodised')
    g.block(x-1.849,x+1.841,66.418,66.447,-.148,1.844,'casing')
    for u in [x-1.498,x+1.486]:
     g.rod((u,.027,67.137),(u,1.531,66.608),.025,'rail')
     j.cyl(f.at(u,.397),66.394,66.428,.062,'lampglow',10)
    g.sign('21   MARKET   STREET',x,1.888,66.543,2.849,.118,'whitewood',font='sans')
    for u in [.338,5.351,9.895,14.263]:
     shield(g,u,66.956,.071,.523,.721,'dressdark')
   else:
    holes.append(box(19.037,64.526,20.69,67.601))
    door(g,19.863,65.014,1.648,2.6,'graphite',2,.509,'granite',.141)
    framed_glass(g,19.039,20.694,64.5,65.073,2,'rail','glass',-.298)
    lamp(g,20.965,67.271,.369,'rail',.593,True,13)
    streetname(g,.905,67.432,'THE NEWS STEPS',1.471,.114)
   dressed_band(f,60.958,66.921,holes,'granite',.608,tone=1.075)
   coursing(f,66.921,80.766,holes+upper,'pale','ashlar',1.053,baseZ=64.085,sills=[66.936,75.95,76.904,79.978],pipes=[],exposure=.832,rich=1,bond=.567)
   capping(r,80.354)
   mould(g,-.102,f.L+.098,76.34,.869,'pale',.023)
  # Raised tower and parapet to the north-west corner. Internal bays sit below a mansard.
  rim=[(46.708,197.473),F,(51.482,203.861),(46.153,203.174)]
  m.solid(Polygon(rim),80.764,84.315,'ashlar',.985,.118)
  for a,b in zip(rim,rim[1:]+rim[:1]):
   f=t.wall(a,b);L=f.L
   for z in [81.588,83.521]:mould(f,-.103,L+.109,z,.944,'dress',.075,'belt')
   f.block(0,L,81.471,83.615,-.056,.023,'pale',1.159,.101)
   f.windowframe(L/2,82.363,L-.862,.99,.111,-.055,.072,'dress')
   for u in seq(.443,L-.443,round((L-.872)/.319)):baluster(t,f.at(u,-.041),84.298,.966,.102,'dress',8)
   for u in [0,L*.5,L]:f.block(u-.212,u+.222,84.118,85.378,-.268,.122,'pale')
   f.block(-.198,L+.203,85.221,85.437,-.197,.162,DR)
   mould(f,-.244,L+.241,85.404,.818,'pale',.082)
  outline=Polygon([BAY,B,C,D,E,F,G,I,J,K,M,N,Q,END])
  m.solid(outline.buffer(-.279,join_style=2),80.593,81.246,'lead')
  scots(t,outline,81.209,2.372,1.927,'tiles',.893,1,-.155)
  for a,b in [(BAY,B),(E,F),(F,G)]:
   f=t.wall(a,b)
   for i in range(round(f.L/3.4)):
    x=(i+.5)*f.L/round(f.L/3.4)
    if a==E and x>11.118 or a==F and x<6:continue
    f.block(x-.868,x+.869,81.227,83.046,-1.991,-.418,'lead',.71)
    q=f.sub(x-.785,x+.785,-.378)
    framed_glass(q,0,q.L,81.349,82.839,2,'sash','glass',-.039,False,[82.134])
    q.block(-.172,q.L+.172,82.882,83.068,-2.661,.205,'lead')
    mould(q,-.148,q.L+.146,82.812,.492,'zinc',.032)
  # The eastern gables and the boiler-house terraces abut the back of the press.
  for a,b in [(I,J),(G,I),(J,K),(K,M),(M,N),(N,Q)]:
   f=m.wall(a,b);L=f.L;g=f.swap(j)
   xs=seq(1.251,L-1.106,max(1,round((L-2.27)/2.74))) if L>3.578 else [L*.5]if L>1.813 else []
   wins=[Light(u,z,1.09,h,2,1,'sash','slim')for u in xs for z,h in [(70.186,2.201),(73.893,2.092),(77.426,1.954)]]
   coursing(f,64.867,81.234,[v.poly()for v in wins],'ashlar','sneck',.836,rich=-1)
   for v in wins:sash(g,v,0)
   gutter(g,81.211)
   if L>3.716:castpipe(g,.431,67.465,81.274)
   mould(g,-.064,L+.073,80.792,.846,DR,.026,'cornice')
  for u in [(28.266,206.475),(41.486,213.626),(43.67,214.734),(42.639,221.92)]:
   f=t.wall(u,(u[0]+1,u[1]))
   f.block(-1.456,1.458,82.875,84.239,-.91,.92,'graphite')
   for x in seq(-1.255,1.272,17):f.block(x-.024,x+.028,83.504,84.105,.831,.961,'lead')
   for x in [-.717,.707]:
    t.cyl(f.at(x),84.147,84.339,.524,'iron',18)
    t.cyl(f.at(x),84.339,84.384,.449,'lead',18)
def printworks(out):
 p=out.group('04 / The junction / 18–21 · Newspaper offices','The 1928 Evening News offices and printing works by Stewart Kaye and the adjoining three-bay block.',HES='LB30085')
 triple(out,p);stairs(out,p);kaye(out,p)
