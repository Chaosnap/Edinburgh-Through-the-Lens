"""The Market Street junction. The octagon marks the northeast corner (LB30085).
Peddie and Kinnear's 1859 block, the 1890 extension and the 1928 block are separate.
"""
from cockburn_hotel import *
from fittings import pendant,seat,table,bottle
OCT=(12.739,197.791)
RAD=2.919
A=radians(-153.5)
POINTS=ngon(*OCT,RAD,8,A)
BACK=(3.365,210.813)
WEST=(9.187,200.801)
EAST=(18.594,195.578)
BAY=(22.09,195.721)
MA='grey'
DR='set_edge'
def lightset(f,v,styles=None,lit=False,band=True):
 snecked.surround(f,v,band=band)
 hotel_lights.window(f,v,styles,lit=(0,)if lit else())
def strake(f,u,w,z,h,tone=.86):
 # Half-round section with a run-in stop at either jamb.
 for sg in (-1,1):
  a=u+sg*w*.5
  f.rod((a,.074,z+.019),(a,.074,h-.034),.052,DR,9,tone,.175)
  f.block(a-.086,a+.086,z-.087,z+.096,-.027,.11,'set_skew',.845,.213)
  mould(f,a-.116,a+.118,h-.155,.406,'set_edge',.018,'belt',tone)

def round_pediment(f,x,z,w=.729,ma=DR,d=.164):
 # The small Edinburgh fan over each bracketed attic light.
 inner=[(x-w,z),(x+w,z)]+arc(x,z,w,23,.014,pi-.014,rz=w*.778)
 f.extrusion(inner,d-.173,d,ma,.842,.172)
 for k in [1,.807,.543,.226]:
  pts=arc(x,z,k*w,23,.0,pi,rz=w*.778*k)
  f.tube(pts,d+.013,.042 if k==1 else .031,ma,7,.972,.119)
 for a in [pi*.125*i for i in range(1,8)]:
  f.rod((x+w*.248*cos(a),d+.014,z+w*.182*sin(a)),(x+w*.84*cos(a),d+.017,z+w*.632*sin(a)),.02,ma,6,.96,.125)
 mould(f,x-w-.064,x+w+.064,z-.119,.622,ma,d-.023)
def motel(f,x,z,w=1.62,d=.117):
 f.block(x-w*.58,x+w*.58,z-.141*w,z+.121*w,d-.071,d,'graphite')
 f.sign('motel  one',x,d+.016,z-.031*w,w,w*.106,'signwhite',font='sans',tracking=1.16)
 f.tube(ngon(x,z+.071*w,.101*w,28),d+.034,.015*w,'skyblue',8,closed=True)
 f.sign('1',x,d+.053,z+.07*w,.083*w,.119*w,'skyblue',font='italic')
def portal(f,x,z,w=1.371,head=65.32,name=True):
 l=x-w*.5;r=x+w*.5;h=z+2.432
 f.windowframe(x,z,w+.112,head-z+.043,.106,-.389,-.084,'graphite')
 framed_glass(f,l+.064,r-.064,h,head-.082,1,'graphite','shopglass',-.185)
 f.block(l,r,h,h+.122,-.321,-.083,'graphite')
 for side in [1,-1]:
  u=x+side*(w*.248-.025)
  f.windowframe(u,z+.035,w*.5-.044,h-z-.058,.09,-.296,-.179,'ink')
  f.block(u-w*.245+.02,u+w*.245-.02,z+.037,z+.239,-.33,-.176,'ink')
  f.block(u-w*.245+.03,u+w*.245-.03,z+.064,z+.167,-.188,-.17,'brass')
  f.panel(u-w*.25+.053,u+w*.25-.053,z+.19,h-.035,-.254,'shopglass')
  u=x+side*.142
  f.rod((u,-.084,z+.6),(u,-.084,z+1.665),.018,'brass')
  for v in (.654,1.61):f.rod((u,-.208,z+v),(u,-.075,z+v),.019,'brass',8)
 f.block(l-.235,r+.217,z-.261,z,-.551,.281,'step')
 f.block(l-.119,r+.116,z-.009,z+.016,-.378,-.036,'chrome')
 f.sign('WELCOME',x,-.052,h+.055,w*.415,.063,'gold',font='sans')
 if name:motel(f,x,head+.238,w*.96)
def shopband(t,j,l,r,z,h,doorz=None,low=None,div=1):
 x=(l+r)*.5;w=r-l
 if low is None:low=58.164
 if doorz is not None:
  portal(j,x,doorz,w,h,False)
  z=doorz-.077
 else:
  framed_glass(j,l,r,z,h,div,'anodised','shopglass',-.145)
  t.block(l-.115,r+.115,z-.114,z,-.211,.069,'granite')
  t.block(l-.044,r+.041,z-.043,z+.012,-.124,.082,'zinc')
 t.block(l-.144,r+.151,low,z,-.413,.054,'pale',.98,.123)
 t.block(l-.137,r+.144,h,65.633,-.414,.044,'pale',1.08,.096)
 for k in [l-.064,r+.064]:
  t.block(k-.068,k+.068,z-.026,h+.011,-.256,.024,'pale',.935,.136)
def apex(out,path):
 with out.begin(path,'Octagon  ·  snecked stone courses')as m,out.begin(path,'Octagon  ·  plate glazing and sashes',.005)as j,out.begin(path,'Octagon  ·  brackets, fans and gablets',.004)as t,out.begin(path,'Spire  ·  zinc ribs and white lucarnes')as s:
  pts=POINTS;N=len(pts);top=76.648
  faces=[m.wall(a,b) for a,b in zip(pts,pts[1:]+pts[:1])]
  for index,f in enumerate(faces):
   L=f.L;x=L*.5;a=f.swap(t);b=f.swap(j);q=f.swap(s)
   if index in [7,0,1]:
    floor=61.89
    hole=[];z=62.684
    if index==0:
     hole=[box(x-.818,61.907,x+.818,65.24)]
     portal(b,x,62.067,1.624,65.245)
    else:
     w=1.746 if index==7 else 1.54
     hole=[box(x-w/2,z,x+w/2,65.286)]
     shopband(a,b,x-w/2,x+w/2,z,65.286)
    dressed_band(f,59.041,65.451,hole,'pale',.549,tone=.87)
   else:
    f.block(0,L,65.321,74.523,-.507,-.03,'ashlar',.78)
   if index in (0,1,7,2,6):
    windows=[Light(x,66.729,1.089,2.342,1,1,'whitewood','slim',trim=DR),Light(x,71.031,.961,2.202,1,1,'sash','roll',trim=DR)]
    for k,p in enumerate(windows):
     p.paint='whitewood'
     lightset(b,p,[('shade','half','open','blinds','plain','nets','half','part')[(index+k*3)%8]],lit=k==1 and index==7)
     strake(b,p.x,p.w+.237,p.z,p.z+p.h)
    snecked.wall(f,65.441,74.732,[p.poly() for p in windows],base=61.782,sills=[65.937,66.585,69.415,70.936,73.493,74.245],intensity=1.18,tone=1.076)
    mould(a,-.076,L+.079,65.499,.923,'dressdark',.012,'belt')
    for d,w,k in [(70.728,.33,0),(71.133,.419,.022)]:
     for sign in [-1,1]:
      u=x+(x-w*.5)*sign
      a.block(u-w*.5-.043,u+w*.5+.043,d,d+.432,-.168,.094+k,DR,.933,.15)
    mould(a,-.079,L+.079,70.904,.782,DR,.01)
    mould(a,-.121,L+.121,73.858,1.18,'dressdark',.046,'belt')
   if index in [0,1,2,7,6]:
    # The corbel band carries the wider upper stage.
    a.block(-.084,L+.084,74.376,74.614,-.322,.165,'dressdark')
    mould(a,-.132,L+.132,74.456,1.128,DR,.093)
   light=Light(x,75.125,.846,1.361,2,1,'whitewood','slim',trim='dressdark')
   u=a.sub(-.092,L+.092,.191)
   h=x+.092;v=Light(h,light.z,light.w,light.h,3,1,'whitewood','slim',trim=DR)
   if index in [7,0,1]:
    body=Polygon([(0,74.596),(2*h,74.596),(2*h,top),(h,79.014),(0,top)])
    snecked.wall(u,74.589,79.052,[v.poly()],base=65.811,sills=[76.754],intensity=1.371,skin=body,tone=.886)
    lightset(u.swap(j),v,['nets'if index==1 else 'shade'],band=False)
    strake(u,h,1.081,75.104,76.625,.831)
    # Enclosed, steep-sided gable. Rear of the assembly disappears into the spire.
    for sign in [-1,1]:
     l=h*(1+sign)
     u.beam((l+.056*sign,top-.09),(h,79.179),-.376,.119,.107,'dressdark',.801,.315)
     u.beam((l-.078*sign,top-.155),(h,78.911),-.337,.09,.043,DR,.911,.285)
     scroll(u,l,top-.02,.10,.101,DR,sign=sign)
     console(u,h+.695*sign,.015,76.681,.178,.312,DR,1)
     u.block(h+.624*sign-.023,h+.624*sign+.021,75.022,76.625,-.144,.096,'dressdark')
     pa=u.pos(l-.089*sign,-.164,top);pb=u.pos(h,-.178,78.863)
     pc=u.pos(h,-1.415,78.84);pd=u.pos(l-.084*sign,-.664,top)
     slate(s,[pa,pb,pc,pd] if sign<0 else [pd,pc,pb,pa],'shingles',.77)
     s.rod(pa,pb,.049,'lead',7)
    round_pediment(u,h,76.883,.797,'set_skew',.151)
    s.cyl(u.at(h,-.077),78.505,78.827,.087,'dressdark',8)
    finial(s,u.at(h,-.087),79.014,.462,'dressdark')
    carved_roundel(u,h,.102,77.901,.175,'dressdark',8)
   else:u.block(-.025,u.L+.025,74.573,top,-.553,0,'ashlar',.856,.143)
   if index in [1,3,5,7]:
    # Timber lucarnes sit halfway up the *slope* rather than on the tower wall.
    g=q.sub(0,L,-.981)
    v=Light(x,80.881,.453,.711,1,1,'whitewood','bare')
    shape=Polygon([(x-.414,80.812),(x+.414,80.812),(x+.414,81.647),(x,82.306),(x-.414,81.647)])
    g.poly(shape.difference(v.poly()),-.252,.012,'whitewood')
    sash(g,v,1,False)
    for sign in [1,-1]:
     l=x+.427*sign
     g.block(l-.027,l+.027,80.784,81.655,-.698,.045,'lead')
     g.beam((l,80.792),(l+.006*sign,81.604),-.085,.089,.056,'whitewood')
     g.beam((l,80.823),(x+.135*sign,80.648),-.317,.04,.029,'lead')
     g.beam((l+.027*sign,81.571),(x,82.386),-.241,.124,.071,'whitewood')
     g.beam((l,81.588),(x,82.268),-.20,.05,.053,'whitewood')
     slate(s,[g.pos(l,-.042,81.59),g.pos(x,-.05,82.313),g.pos(x,-1.089,82.309),g.pos(l,-.711,81.592)],'lead')
    g.block(x-.455,x+.455,80.776,80.851,-.37,.097,'whitewood')
    g.block(x-.438,x+.438,80.701,80.783,-.63,.045,'lead')
    carved_roundel(g,x,.072,81.834,.09,'silver',6)
  for z in [65.791,70.02,74.391,76.57]:
   m.solid(Polygon(pts).buffer(-.21,join_style=2),z-.207,z,'room')
  initial=len(s.f)
  roofcone(s,OCT,76.577,86.075,RAD+.086,8,A,'shingles',True,.546)
  slating.plate(s,initial,.867,.138,.228,material='shingles')
  for a in pts:
   p=lerp(OCT,a,1.058)
   s.rod((*p,76.454),(*OCT,86.103),.065,'chrome',7,.916)
  finial(s,OCT,85.6,.954,'silver',9)

def heel(out,path):
 with out.begin(path,'Market Street  ·  fish-scale bartizan and weathervane')as m,out.begin(path,'Market Street  ·  narrow lights and string courses',.003)as j:
  c=(15.517,195.738);r=1.203
  m.lathe(c,[(68.609,.193),(68.727,.261),(68.889,.265),(68.979,.417),(69.051,.421),(69.193,.555),(69.286,.56),(69.434,.708),(69.543,.713),(69.637,.806),(69.719,.806),(69.828,.911),(69.919,.936),(70.038,1.017),(70.161,1.065),(70.279,1.075),(70.396,1.156),(70.444,1.153),(70.517,1.236),(70.643,1.248),(70.714,1.201)],DR,34,1.094,.22)
  f=Curve(m,c,r,-2.538,.285);b=f.swap(j)
  v=[]
  for z,h in [(71.245,1.794),(75.359,1.334)]:
   for x in [1.249,2.786]:
    q=Light(x,z,.463,h,1,1,'sash','slim',trim=DR)
    v.append(q.poly());q.paint='whitewood';hotel_lights.window(b.tangent(x,-.021),q,['part'if x<2 else 'plain']);margins(f,q)
  snecked.wall(f,70.647,77.351,v,sills=[70.743,73.974,76.964],intensity=1.295,tone=.98)
  g=Curve(m,c,r,.283,tau-2.539)
  g.block(0,g.L,70.664,77.352,-.568,-.008,'ashlar',.9,.15)
  for z,k in [(70.597,.811),(73.898,1.093),(74.22,.792),(77.153,.862)]:
   m.lathe(c,[(z,r-.058),(z+.104*k,r+.083*k),(z+.174*k,r+.084*k),(z+.221*k,r+.128*k),(z+.332*k,r+.128*k),(z+.367*k,r+.012)],'dressdark',34,.98,.194)
  cone=[(77.447,1.369),(77.499,1.391),(77.69,1.331),(78.044,1.22),(79.448,.749),(81.714,.029)]
  steeple(m,c,cone,'shingles',40,0,.526)
  slating.course(m,(c,cone),.82,True,.132,.191)
  finial(m,c,81.594,.808,'silver')
  m.cyl(c,81.831,82.977,.02,'rail',7)
  q=m.wall((c[0]-.6,c[1]),(c[0]+.6,c[1]))
  q.extrusion([(.046,82.64),(.39,82.765),(.298,82.694),(.907,82.694),(1.185,82.764),(1.116,82.647),(1.218,82.533),(.912,82.614),(.299,82.615),(.407,82.493)],-.032,.032,'copper')
def angled(out,path):
 with out.begin(path,'Cockburn Street  ·  raised bays and corner masonry')as m,out.begin(path,'Cockburn Street  ·  sashes and upper joinery',.004)as j,out.begin(path,'Cockburn Street  ·  dormers, battens and rones')as t:
  f=m.wall(BACK,WEST);a=f.swap(t);b=f.swap(j)
  X=[2.229,5.444,8.751];L=f.L
  holes=[];sills=[];levels=[(66.856,2.446),(70.997,2.112),(74.738,2.096),(78.116,2.047)]
  for k,(z,h)in enumerate(levels):
   for u in X:
    if u==X[0] and k==0:u+=.37
    w=1.129 if k==0 else 1.086
    v=Light(u,z,w,h,1,1,'sash','slim',trim='dress' if k<2 else 'dressdark',lit=.046)
    v.paint='whitewood'
    j0=X.index(u)if u in X else 0
    lightset(b,v,[('part','open','cream','half','plain','shade','drawn','blinds','open','nets','blinds','half')[k*3+j0]],k==2 and j0==1,k!=3)
    holes.append(v.poly())
    if k!=3:strake(b,u,w+.171,z,z+h,.738)
    if k==3:
     round_pediment(a,u,z+h+.189,.901,'dressdark',.093)
     a.block(u-.792,u+.793,z+h+.047,z+h+.183,-.436,.079,'dressdark')
     a.block(u-.768,u+.778,z-.211,z+.052,-.466,.078,'dressdark')
     for s in [-1,1]:
      a.block(u+s*.744-.047,u+s*.744+.051,z-.184,z+h+.05,-.173,.084,'dressdark')
   sills.append(z-.118)
  pipes=[3.795,6.966,L-.499]
  snecked.wall(f,65.553,80.341,holes,base=61.988,sills=sills,pipes=pipes,intensity=1.263,tone=1.099)
  for u in pipes:castpipe(a,u,62.432,80.551,.155,.058,'rail',0,1)
  for l,r in [(0,1.343),(3.106,4.556),(6.349,7.868),(9.637,L)]:gutter(a,80.431,l,r)
  mould(a,-.053,L+.052,65.543,.91,'dressdark',.044,'belt')
  mould(a,-.123,L+.076,77.747,1.079,'dressdark',.02)
  for l,r in [(-.085,1.316),(3.151,4.572),(6.312,7.904),(9.603,L+.087)]:
   mould(a,l,r,79.961,.869,'dressdark',.044)
  # Frontage is stepped with the street.
  h=65.093
  openings=[]
  for l,r,z in [(1.352,4.584,63.063),(5.037,8.763,62.879),(9.342,L-.211,62.806)]:
   openings.append(box(l,z,r,h));shopband(a,b,l,r,z,h)
  dressed_band(f,60.837,65.58,openings,'pale',.674,tone=.756)
  a.sign('C O C K B U R N     S T R E E T',4.962,.087,65.391,4.897,.131,'dressdark',font='carved')
  # Directional sign fixed to a two-point return bracket.
  for z in (65.055,65.729):a.rod((8.979,0,z),(8.979,.726,z),.02,'iron')
  g=t.wall(a.at(8.978,.131),a.at(8.978,.819))
  g.block(0,.685,64.985,65.793,-.075,.074,'graphite')
  for h in [g,g.sub(.688,0)]:
   h.tube(ngon(.351,65.375,.243,18),.087,.019,'skyblue',6,closed=True)
   h.sign('1',.341,.101,65.387,.221,.351,'skyblue',font='italic')
  # Original crow-stepped bay lies lower than the three raised ones.
  f=m.wall(WEST,POINTS[7]);a=f.swap(t);b=f.swap(j)
  W=f.L;x=W*.477
  win=[Light(x,66.847,1.022,2.338,1,1,'sash','slab'),Light(x,71.209,.934,2.017,1,1,'sash','slim')]
  for v in win:lightset(b,v,['cream'])
  snecked.wall(f,65.553,74.723,[v.poly()for v in win],sills=[66.576,70.968,73.877],tone=.891)
  shopband(a,b,.154,W-.068,62.692,65.196)
  dressed_band(f,59.816,65.542,[box(.154,62.692,W-.068,65.196)],'pale',.626,tone=.828)
  mould(a,-.062,W+.101,65.485,1.041,'dressdark',.034,'belt')
  gable(a,x,74.566,3.524,78.362,3.58,'crow',None,'smoke',detail=1,topper=False)
  stack(a,x,-.331,77.712,79.085,1.291,.735,2,'brown',1)
  carved_roundel(a,x,.173,75.635,.29,'dressdark')
  a.windowframe(x,75.218,.977,.758,.112,.02,.174,'dressdark')
  mould(a,-.121,W+.126,70.059,.91,'dressdark',.03)
  # Large eaves are solid and returned at the party wall.
  f=m.wall(WEST,(BAY[0],201.177))
  attic=[Light(v,78.123,1.057,1.812,1,1,'whitewood','slim')for v in (7.214,10.487)]
  snecked.wall(f,75.812,80.485,[v.poly() for v in attic],variant='smoke',sills=[78.072,80.391],pipes=[11.73],intensity=1.537,tone=.81,detail=False)
  for v in attic:lightset(f.swap(j),v,['plain'if v.x<9 else 'part'])
  f.block(0,f.L,80.349,80.612,-.413,.071,'set_dark',.663,.231)
  for i in range(14):f.block(i*f.L/14+.003,(i+1)*f.L/14-.003,80.612,80.735,-.444,.114,'set_skew',.872,.262)
  gutter(f,80.443,.241,f.L-.051,.15)
  f.block(0,f.L,77.652,77.765,-.34,.095,'set_dark',.843,.225)
  for s in [6.073,11.682]:castpipe(f,s,75.982,80.53,.121,.058,'rail',0,1)
def ankle(out,path):
 # The small corner to Roxburgh's Close bridges two different street levels.
 with out.begin(path,'Angle turret  ·  corbels and ashlar')as m,out.begin(path,'Angle turret  ·  skews and balusters',.004)as t:
  c=(4.267,210.132);rad=1.573
  # A deep core supports the cantilever above the recessed end shop window.
  m.lathe(c,[(64.624,.36),(64.822,.482),(64.938,.697),(65.043,.7),(65.196,.846),(65.332,.855),(65.461,1.004),(65.559,1.031),(65.731,1.19),(65.838,1.211),(65.994,1.382),(66.108,1.382),(66.215,1.514),(66.353,1.591)],'dressdark',28,.847,.225)
  f=Curve(m,c,rad,.735,4.667)
  u=f.L*.653;v=Light(u,67.103,.729,1.952,1,1,'sash','slim')
  coursing(f,66.331,70.203,[v.poly()],'grey','sneck',.874,sills=[66.64,69.535],exposure=1.33,rich=1)
  margins(f,v);sash(f.swap(t).tangent(u,-.036),v,1,False)
  q=Curve(m,c,rad,4.664,tau+.742);q.block(0,q.L,66.319,70.133,-.447,-.012,'ashlar')
  m.cyl(c,66.138,70.268,.664,'room',24)
  theta=radians(152)
  square_transfer(m,Curve(m,c,rad,theta,theta+tau),69.836,1.389,1.086,'dressdark')
  pts=ngon(*c,1.389*sqrt(2),4,theta-pi/4)
  for k,(p,q)in enumerate(zip(pts,pts[1:]+pts[:1])):
   a=m.wall(p,q);b=a.swap(t);x=a.L*.5
   v=Light(x,71.254,.861,1.928,1,1,'sash','slim')
   holes=[v.poly()]if k in (0,1)else []
   if holes:sash(b,v)
   coursing(a,70.898,74.215,holes,'grey','sneck',.915,sills=[70.938,73.628],rich=0)
   mould(a,-.085,a.L+.087,73.948,.871,DR,.02)
   if k in [0,1,3]:
    for u in seq(.24,a.L-.249,7):baluster(t,b.at(u,-.018),74.198,.699,.067,'dressdark',9)
    for u in [0,a.L]:b.block(u-.133,u+.131,74.179,74.994,-.212,.078,'dressdark')
    b.block(-.089,b.L+.08,74.883,75.11,-.192,.084,'dressdark')
  g=m.wall(*pts[:2]).sub(.171,2.607,-.818)
  gable(g,g.L*.5,80.233,2.552,82.256,3.711,'stone',Light(g.L*.5,78.358,.936,1.508,1,1,'sash','roll'),'grey',lower=2.544,topper=False)
  g.block(.078,g.L-.087,74.187,80.023,-3.277,-.914,'ashlar',.782,.319)
  for u in [.096,g.L-.133]:g.block(u-.093,u+.093,74.153,80.311,-2.871,-.139,'grey',.8,.18)
  v=Light(g.L*.5,75.016,1.027,2.135,1,1,'sash','roll')
  coursing(g,74.167,77.821,[v.poly()],'grey','sneck',.951,rich=1);sash(g,v)
  m.solid(Polygon(pts),74.054,74.204,'coping')

END=(22.43,211.495)
JOIN=(22.319,201.247)
def staircase_gable(a,b,v):
 x=v.x;z=73.875;w=4.727;ht=4.391;N=8
 p=stepshape(x,z,w,ht,N)
 h=a.sub(0,a.L,.065)
 snecked.wall(h,z,z+ht,[v.poly()],'smoke',sills=[74.302,76.262],intensity=1.539,skin=Polygon(p),tone=.951)
 lightset(h.swap(b.m),v,['part'])
 for k in range(N):
  for side in [-1,1]:
   i=x+side*(w/2*(1-k/N));j=i-w*.5*side/N
   y=z+(k+1)*ht/N
   a.block(min(i,j)-.031,max(i,j)+.034,y-.068,y+.082,-.422,.128,'set_dark',.72,.277)
   a.block(min(i,j)+.005,max(i,j)-.005,y-ht/N-.08,y-.059,-.385,-.225,'set_skew',.8,.208)
 a.block(x-w/2,x+w/2,z-.196,z+.092,-.316,.095,'set_skew',.8,.215)
 for side in [-1,1]:
  r=x+side*(w*.5-.119)
  p=h.pos(r,-.176,z+.121);q=h.pos(x,-.176,z+ht-.154)
  s=h.pos(r,-4.548,z+.121);t=h.pos(x,-4.548,z+ht-.154)
  a.block(r-.065,r+.065,z-.224,z+.152,-4.55,-.059,'set_dark',.716,.222)
  i=len(a.m.f)
  slate(a.m,[p,q,t,s] if side<0 else [s,t,q,p],'tiles',.793,.1)
  slating.plate(a.m,i,.788,.14,.24)
  a.m.rod(p,s,.081,'lead',6,.742)
 a.m.rod(q,t,.082,'ridge',8)
 a.extrusion([(x-w/2+.123,z-.075),(x+w/2-.123,z-.075),(x,z+ht-.156)],-4.541,-4.439,'slate',.72,.279)
def market(out,path):
 with out.begin(path,'18 Market Street  ·  the eastern gable and hotel windows')as m,out.begin(path,'18 Market Street  ·  window joinery and lamps',.004)as j,out.begin(path,'The original block  ·  skews, dormers, ridges and stacks')as t:
  f=m.wall(POINTS[2],BAY);a=f.swap(t);b=f.swap(j)
  L=f.L
  holes=[]
  for l,r,z in [(.162,2.232,62.556),(2.621,3.759,62.125),(4.241,L-.183,62.602)]:
   holes.append(box(l,z-.017,r,65.205))
   shopband(a,b,l,r,z,65.205,doorz=z if l==2.621 else None,div=2 if l>4 else 1)
  dressed_band(f,59.04,65.614,holes,'pale',.693,tone=.812)
  a.sign('18',3.166,.065,65.341,.18,.119,'gold',font='carved')
  mould(a,-.054,L+.041,65.392,1.089,DR,.027,'belt')
  a.block(-.033,L+.014,65.819,65.936,-.042,.259,'zinc')
  # Low ironwork across the shop fascia.
  for k,(l,r) in enumerate(zip(seq(.161,L-.057,11),seq(.161,L-.057,11)[1:])):
   a.rod((l,.207,65.924),(l,.207,66.447),.021,'rail')
   a.rod((l,.203,65.955),(r,.203,66.365),.013,'iron',5)
   a.rod((l,.205,66.365),(r,.205,65.952),.013,'iron',5)
   a.rod((l,.199,66.387),(r,.199,66.387),.018,'iron',6)
   if k%2==0:cornice_light(a,l,65.832,.447,.657,'rail',False)
  a.rod((L-.057,.207,65.921),(L-.057,.207,66.451),.017,'iron')
  wins=[Light(x,66.886,1.012,2.284,1,1,'whitewood','slim')for x in [3.113,4.959,6.23,7.413]]
  wins+= [Light(3.161,70.942,1.043,2.182,1,1,'whitewood','slim'),Light(6.047,71.188,2.733,1.93,1,3,'whitewood','roll')]
  for n,v in enumerate(wins):
   lightset(b,v,[['blinds'],['shade'],['plain'],['part'],['half'],['drawn','plain','half']][n],lit=n==1)
   if n>3 or n==0:strake(b,v.x,v.w+.217,v.z,v.z+v.h)
  snecked.wall(f,65.774,73.952,[v.poly()for v in wins],sills=[65.989,69.588,70.442,73.52],pipes=[4.216],intensity=1.44,tone=.994)
  mould(a,-.072,4.222,70.117,1.061,'dressdark',.016)
  mould(a,4.217,L+.023,70.646,1.162,DR,.026)
  a.beam((4.135,70.199),(L,69.713),-.045,.099,.101,'dressdark')
  a.block(4.121,L,69.472,69.757,-.214,.076,DR,.962,.114)
  gutter(a,73.919,.201,4.299,.149)
  castpipe(a,4.128,65.858,74.073,.136,.046,'rail',0,2)
  streetname(b,2.811,66.362,'MARKET STREET',1.118,.137)
  v=Light(6.171,74.394,1.007,1.461,1,1,'whitewood','slim')
  staircase_gable(a,b,v)
  stack(a,6.169,-.329,77.679,78.452,.798,.762,0,'set_stack',1)
  # A cut-back slate pitch abuts the raised hotel bays.
  small=Polygon([WEST,POINTS[7],POINTS[0],POINTS[1],POINTS[2],BAY,JOIN])
  i=len(t.f)
  scots(t,small,73.893,3.804,1.433,'oldtiles',.823,1,.092,notches=recess(f,6.169,1.329,.827))
  slating.plate(t,i,.832,.132,.225,material='oldtiles')
  f=m.wall(BAY,JOIN);f.block(0,f.L,61.337,74.022,-.511,.026,'ashlar')
  # Registered footprint includes a rear addition to Roxburgh's Close.
  big=Polygon([BACK,WEST,JOIN,END])
  i=len(t.f)
  scots(t,big,80.302,3.201,.902,'tiles',.718,1,.149)
  slating.plate(t,i,.956,.146,.231,pick=lambda n,v:n[1]<-.221 or n[0]<-.438)
  # The high party chimney narrows into a pair of pots. A stone tabling climbs the gable.
  h=t.wall(WEST,JOIN)
  x=h.L-.487
  for tier in range(6):
   st=80.555+.406*tier
   h.block(x-.316,x+.102,80.405,st+.181,-.911-.56*tier,-.33-.56*tier,'set_stack',.763,.3)
   h.block(x-.385,x+.172,st+.151,st+.291,-.938-.56*tier,-.279-.56*tier,'set_skew',.893,.295)
  stack(h,x,-4.01,80.58,84.112,.831,1.606,0,'set_stack',1)
  for v in [-3.587,-4.214]:
   t.lathe(h.at(x,v),[(84.163,.176),(84.316,.145),(84.618,.101),(84.673,.14),(84.725,.125),(84.758,.10)],'soot',9)

  f=m.wall(JOIN,END)
  f.block(0,f.L,62.114,80.336,-.451,.014,'whinstone')
  f=m.wall(END,BACK);b=f.swap(j);a=f.swap(t)
  wins=[Light(u,z,.902,h,2,1,'sash','slim',lit=.087)for u in [2.433,4.737,7.236,9.416,11.981,14.685,16.969] for z,h in [(67.586,1.636),(70.899,2.066),(74.662,2.072),(78.065,1.792)]]
  holes=[v.poly()for v in wins]
  i=14.921;z=grade(*f.at(i,.21))+.19
  holes.append(box(i-.64,z-.088,i+.64,z+2.282))
  door(b,i,z,1.28,2.269,'greenwood',1,.347,'dressdark',.131)
  for v in wins:sash(b,v,1 if v.z<74.15 else 0)
  coursing(f,61.329,80.339,holes,'smoke','sneck',.75,baseZ=66.25,sills=[67.205,70.496,74.278,77.613],pipes=[3.96,10.875,15.661],exposure=1.39,rich=1)
  for u in [3.96,10.875,15.661]:castpipe(a,u,grade(*f.at(u,.225)),80.42)
  gutter(a,80.31);mould(a,0,f.L,70.4,1.053,'dressdark')
  lamp(a,15.953,67.509,.607,scale=.778,power=28)
  for h in [67.004,70.539,74.192,77.957,80.145]:m.solid(big.buffer(-.282,join_style=2),h-.136,h,'room')
  for h in [65.841,70.295,73.81]:m.solid(small.buffer(-.279,join_style=2),h-.136,h,'room')
  stack(a,3.426,-2.936,81.078,83.49,1.356,.801,2,'smoke',1)
  stack(a,14.141,-4.032,81.178,83.264,1.522,.714,3,'smoke',1)
  # Complete the infill between the crowsteps and the octagon.
  a=m.wall(WEST,JOIN)
  a.block(0,a.L,70.266,76.172,-.399,.009,'ashlar')
def lounge(out,path):
 with out.begin(path,'Market Street  ·  lounge, reception desk and galleries',.004)as m,out.begin(path,'Market Street  ·  suspended lights and seats')as j:
  shell=Polygon([BACK,WEST,POINTS[7],POINTS[0],POINTS[1],POINTS[2],BAY,JOIN,END])
  room=shell.buffer(-.273,join_style=2)
  m.solid(room,61.834,62.058,'oak')
  m.solid(room,65.315,65.629,'canvas')
  f=m.wall(POINTS[0],POINTS[1]);x=f.L/2
  # Dark mat, inside doors to vestibule, decorative hotel screen and brass hardware.
  f.block(-.057,2.298,62.05,62.069,-1.948,-.132,'graphite')
  framed_glass(f,-.483,2.729,62.066,65.278,4,'ink','shopglass',-1.856,False,[64.652])
  for k in [-1,1]:
   u=x+k*1.591
   g=m.wall(f.at(u,-.524),f.at(u,-1.86))
   framed_glass(g,0,g.L,62.069,65.319,1,'graphite','shopglass',0,False,[64.651])
  for u,v in [((7.421,210.318),(11.341,202.968)),((11.341,202.968),(15.291,199.601)),((15.291,199.601),(22.496,200.172))]:
   g=m.wall(u,v)
   g.block(-.107,g.L+.219,61.916,65.556,-.116,.067,'umber')
   for k in seq(.024,g.L-.026,round(g.L/.134)):g.block(k,k+.061,62.04,65.359,-.007,.13,'mahogany',.91+.149*sin(11*k))
   g.block(-.094,g.L+.135,65.104,65.169,.108,.194,'lampglow')
   if u[0]<11:
    for k in [1.121,3.042,5.378,7.137]:
     g.windowframe(k,63.17,1.31,1.511,.075,.121,.207,'brass')
     g.block(k-.624,k+.624,63.211,64.637,.121,.171,'teal')
     g.rod((k,.181,63.933),(k,.209,63.933),.417,'skyblue',24)
   if u[0]==11.341:
    motel(g,g.L*.5,64.251,2.558,.199)
    g.block(.167,g.L-.253,62.055,63.183,1.076,1.771,'casing')
    g.block(.113,g.L-.199,63.156,63.251,1.028,1.857,'granite')
    g.block(.195,g.L-.296,62.896,62.953,1.734,1.782,'amber')
    # Counter monitors face the staff inside.
    for k in [1.043,3.244]:
     g.block(k-.257,k+.257,63.343,63.693,1.373,1.457,'blackwood')
     g.block(k-.034,k+.034,63.222,63.441,1.358,1.411,'chrome')
     pendant(j,g.at(k,.915),64.16,65.345,.159,'brass','neon',35)
  f=m.wall(BACK,WEST)
  for i,u in enumerate([2.496,4.595,6.661,8.819]):
   table(f,u,-1.138,62.057,.401)
   for k in [1,-1]:seat(f,u+.597*k,-1.196,62.054,k*pi*.56,'mahogany','teal','iron')
   pendant(j,f.at(u,-1.232),64.374+(i%2)*.261,65.344,.186,'brass','amber',24)
  f=m.wall(POINTS[2],BAY)
  for u in [1.5,4.974,6.917]:
   table(f,u,-1.465,62.058,.392)
   for k in [1,-1]:seat(f,u+.533*k,-1.515,62.054,k*pi*.49,'mahogany','teal','iron')
   pendant(j,f.at(u,-1.465),64.256,65.339,.164,'black','neon',30)
  # Bar shelving and graded points of colour behind the reflections.
  g=m.wall((15.291,199.601),(22.39,200.121))
  for i in range(2):
   z=63.263+i*.527
   g.block(.81,g.L-.451,z,z+.051,.082,.376,'oak')
   for l in range(25):
    u=1.034+l*.206
    bottle(j,g.at(u,.224),z+.051,.278+.047*sin(12*l+i),'bottleglass'if l%3 else 'claret','card' if l%2 else 'tan',False)
  g.block(.595,g.L-.563,62.053,63.18,.838,1.439,'casing')
  g.block(.53,g.L-.502,63.18,63.229,.699,1.557,'oak')
  # Low perimeter rail on street level. Returns either side of doorway.
  h=m.wall(POINTS[0],POINTS[1])
  for a,b in [(h.at(-.193,.637),h.at(-.148,.973)),(h.at(h.L+.136,.995),h.at(h.L+.187,.466)),(h.at(h.L+.136,.995),(15.741,194.256)),((8.759,199.416),h.at(-.148,.973)),((15.741,194.256),(15.626,195.219)),((8.787,199.429),(9.766,199.505))]:
   r=j.wall(a,b);railing(r,grade(*r.at(r.L*.5))+.067,.937,'rail',0,.133)
