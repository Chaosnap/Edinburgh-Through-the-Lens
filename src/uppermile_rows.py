"""The receding terrace at the fold in the Royal Mile.

Roof and stack heights in OD metres sampled along a series of lines
parallel to the frontage in the NT27SE surface model. Corners are shared,
including the small changes of alignment at Lady Stair's and James Court.
"""
from uppermile_fabric import *

def distant_panel(f,x,z,w,h):
 f.block(x-w/2,x+w/2,z,z+h,.169,.211,'glass')
 f.windowframe(x,z,w,h,.073,.202,.247,'blackwood')
 f.block(x-.043,x+.044,z,z+h,.193,.279,'brass')
 f.block(x-w/2,x+w/2,z+.677*h,z+.677*h+.061,.135,.274,'blackwood')

def crestboard(w,z,A):
 # Bank Street's painted pub history is represented by a little carved
 # escutcheon, scrolls, dates and a dark timber dado, all separate solids.
 x=A*.345
 w.block(.196,A*.663,z-.427,z+.601,.177,.253,'ink')
 for u in [.306,1.882,A*.526,A*.651]:
  w.block(u-.128,u+.128,z-.196,z+3.307,.218,.307,'blackwood')
  w.block(u-.146,u+.146,z+2.934,z+3.169,.266,.387,'brass')
  w.block(u-.034,u+.034,z+.68,z+2.893,.287,.339,'ink')
 p=Polygon(arcwindow(x,z+.491,2.546,z+1.468,1.297,14))
 w.poly(p,.216,.274,'greenwood')
 w.tube(arc(x,z+1.467,1.281,14),.278,.082,'ink',6)
 w.tube(arc(x,z+1.467,1.191,14),.273,.045,'gold',5)
 w.windowframe(x,z+.532,2.463,.993,.067,.242,.318,'brass')
 w.m.ball(w.pos(x,.302,z+2.275),.144,'brass',9,5,rz=.176)
 w.sign('DEACON  BRODIE',x,.31,z+1.943,1.68,.173,'gold')
 w.sign('1741    •    1788',x,.32,z+1.632,1.211,.154,'ivory')
 w.block(x-.703,x+.706,z+.624,z+1.477,.268,.287,'ivory')
 for j in range(6):
  y=z+.693+j*.119
  w.block(x-.584,x+.464+.112*cos(j),y,y+.039,.277,.295,'umber')
 for side in [-1,1]:
  u=x+side*.931
  for j in range(5):w.beam((u,z+.689+.186*j),(u+side*.136,z+.826+.186*j),.268,.311,.063,'brass')
 for q in [.961,A*.588]:
  w.m.ball(w.pos(q,.383,z+2.751),.094,'pearl',8,5)
  w.block(q-.147,q+.147,z+2.823,z+2.908,.205,.531,'blackwood')

# plot, east and west corners, eaves, ridge, wallhead stack,
# active upper floors, bays, stone, establishment and joinery
NORTH=[
 (43367257,(133.252,306.423),(141.44,305.916),104.917,111.156,113.472,4,5,'rubble','DEACON  BRODIE’S  TAVERN','ink'),
 (43367249,(141.44,305.916),(150.918,305.325),105.647,111.828,113.274,4,4,'courses','JAMIE  SCOTT’S  MILLSHOP','greenwood'),
 (43367248,(150.918,305.325),(173.131,305.72),107.704,111.075,113.34,5,10,'ashlar','HERITAGE  OF  SCOTLAND','navy'),
 (43367247,(174.262,305.873),(181.438,306.873),102.263,107.94,None,2,3,'courses','OLDE  EDINBURGH','ivory'),
 (43367244,(181.438,306.873),(187.48,307.71),108.461,112.372,114.673,4,3,'ashlar','GLADSTONE’S  LAND','umber'),
 (43367242,(187.448,308.823),(197.668,310.949),109.539,115.494,116.796,4,5,'courses','HARRIS  TWEED','oxblood'),
 (288662402,(197.668,310.949),(203.625,312.152),109.52,115.143,116.318,4,3,'ashlar','PRINGLE  OF  SCOTLAND','ivory'),
 (288512445,(203.625,312.152),(207.777,313.023),109.567,115.161,None,4,2,'ashlar','MARCHBRAE','grey'),
 (288352161,(207.777,313.023),(214.209,314.264),110.337,115.277,116.523,4,3,'courses','Thistle  do  Nicely','sage'),
 (43367241,(214.209,314.264),(220.176,315.407),110.52,114.832,117.872,4,3,'courses','CASHMERE','blackwood'),
 (43365584,(220.176,315.407),(229.746,317.542),111.261,117.716,118.322,5,5,'ashlar','HOUSE  OF  SCOTLAND','ink'),
 (43365580,(229.746,317.542),(241.775,319.77),111.358,117.923,118.362,5,6,'courses','THE  ENSIGN  EWART','bottle')]
SOUTH=[
 (288781235,(151.828,331.399),(157.364,331.39),107.882,111.013,None,4,3,'harled','CLANS  OF  SCOTLAND','ink'),
 (286632972,(157.364,331.39),(168.617,331.072),107.947,111.326,115.701,4,5,'rubble','DEACON’S  HOUSE','bottle'),
 (42967870,(168.617,331.072),(184.453,330.775),109.892,114.994,None,5,7,'mass','THE  LAWNMARKET','umber'),
 (286632984,(184.453,330.775),(200.899,330.445),109.975,114.428,116.332,5,7,'courses','HOUSE  OF  CASHMERE','claret'),
 (286632967,(200.899,330.445),(209.148,330.612),109.794,113.331,115.16,5,4,'mass','KILTANE','ivory'),
 (42967878,(209.148,330.612),(221.505,331.973),109.264,112.121,114.327,4,5,'courses','KILTANE','greenwood')]

def crop_plot(key,a,b,depth=16.):
 # Clip the *rear* of the measured lot when it continues deeply into a
 # court. Leave a closed masonry return and full pitched roof.
 f=Wall(None,a,b)
 boundary=list(polygon(key).exterior.coords[:-1])
 ia=min(range(len(boundary)),key=lambda j:dist(boundary[j],a))
 ib=min(range(len(boundary)),key=lambda j:dist(boundary[j],b))
 assert dist(boundary[ia],a)<.011 and dist(boundary[ib],b)<.011
 p=[a,b];j=(ib+1)%len(boundary)
 while j!=ia:
  p.append(boundary[j]);j=(j+1)%len(boundary)
 p=Polygon(p)
 limit=Polygon([f.at(u,d)for u,d in [(-20,6),(f.L+20,6),(f.L+20,-depth),(-20,-depth)]])
 g=p.intersection(limit)
 if g.geom_type!='Polygon':g=max(g.geoms,key=lambda k:k.area)
 g=g.simplify(.077)
 # Restore exact endpoints if a step lies on a nearly straight wall.
 c=list(orient(g).exterior.coords[:-1])
 ia=min(range(len(c)),key=lambda j:dist(c[j],a))
 assert dist(c[ia],a)<.01 and dist(c[(ia+1)%len(c)],b)<.01,key
 return orient(g,1),c[ia:]+c[:ia+1]

def distant_merchant(f,holes,l,r,z,h,name,paint,pend=0):
 # Working depth at the front, an inner door and two projecting display bays.
 w=r-l;x=(l+r)/2
 if w<1.03:return
 if pend:
  u=l+.727 if pend==1 else r-.727
  f.block(u-.636,u+.636,z-.498,h-.622,-1.743,-1.658,'blackroom')
  for s in [-1,1]:
   v=u+s*.593;f.block(v-.067,v+.067,z-.689,h-.636,-1.721,.024,'dressdark')
  f.block(u-.636,u+.636,h-.876,h-.701,-1.746,.042,'dressdark')
  holes.append(box(u-.586,z-.762,u+.586,h-.825))
  if pend==1:l+=1.381
  else:r-=1.381
  w=r-l;x=(l+r)*.5
 f.block(l-.036,r+.037,h-.711,h-.188,-.046,.184,paint)
 f.block(l-.121,r+.122,h-.227,h-.086,-.073,.321,'dressdark')
 f.block(l-.076,r+.071,h-.761,h-.677,-.072,.238,paint)
 f.block(l-.051,r+.051,z-1.946,z+.051,-.625,.126,'step',.776,.162)
 if name:
  white=paint not in ('ivory','grey','sage')
  f.sign(name,x,.197,h-.444,min(w*.853,len(name)*.312),.242 if white else .19,'ivory'if white else 'ink',font='roman')
 n=max(2,round(w/2.081));q=w/n
 for i,u in enumerate(row(w,n,l)):
  isdoor=i==(n-1)//2
  h1=z+.012 if isdoor else z+.422
  a=u-.5*q;b=u+.5*q
  f.block(a,b,z-.271,h1,-.101,.185,paint,.853,.127)
  f.block(a+.108,b-.108,h1,h-.708,-.244,-.188,'warmglass'if (i%3==1) else 'glass')
  holes.append(box(a+.136,h1-.006,b-.136,h-.715))
  for j in [a+.084,b-.084]:
   f.block(j-.074,j+.074,z-.073,h-.693,-.273,.202,paint)
   f.block(j-.108,j+.108,h-.98,h-.721,.083,.252,paint)
  f.block(a,b,h-1.17,h-1.104,-.203,.034,paint)
  f.block(a+.126,b-.126,h1-.042,h1+.056,-.207,.106,paint)
  if isdoor:
   f.block(u-.026,u+.026,h1+.009,h-1.164,-.215,.034,paint)
   f.block(u+.053,u+.079,h1+.851,h1+1.202,.016,.087,'brass')
  if not isdoor and len(name)>4:
   f.block(a+.179,b-.179,h-.919,h-.879,-.177,-.106,'warmroom')

def brodie(f,holes,z,h):
 # Three gold round arches, scalloped upper lights and a separate corner
 # blade. The pub has a blank fascia on Bank Street at first-floor level.
 L=f.L
 for i,x in enumerate(row(L,3)):
  D=1.042;top=h-1.813;bottom=z if i==1 else z+.586
  p=Polygon(arcwindow(x,bottom,D*2,top))
  holes.append(p);f.poly(p.buffer(.067),-.316,-.257,'warmglass')
  for u in [x-D-.124,x+D+.124]:
   f.block(u-.104,u+.104,z-.638,h-.646,-.156,.249,'ink')
   f.block(u-.143,u+.143,top-.091,top+.081,-.144,.328,'brass')
  f.tube(arc(x,top,D+.094,15),.138,.153,'blackwood',7)
  f.tube(arc(x,top,D-.019,15),.147,.042,'brass',6)
  f.block(x-D,x+D,top-.072,top+.081,-.254,.122,'ink')
  f.block(x-D,x+D,z-.741,bottom+.022,-.177,.216,'blackwood')
  for a in [x-.322,x+.322]:f.block(a-.047,a+.047,bottom,top,-.28,.025,'blackwood')
  for u in [x-D-.162,x+D+.162]:
   if i==1:continue
   f.m.ball(f.pos(u,.364,top-.422),.145,'greenwood',7,4,rz=.225)
  f.m.ball(f.pos(x,.182,top+.904),.044,'lampglow',8,4)
 f.block(0,L,h-.631,h-.147,-.118,.287,'ink')
 mould(f,-.06,L+.06,h-.263,.532,'blackwood',.168,'cornice')
 tooth(f,.01,L-.01,h-.104,25,'brass',.093,.093,.229)
 f.sign('DEACON  BRODIE’S  TAVERN',L*.5,.305,h-.403,6.378,.237,'gold',font='roman')
 # The wrought iron hanging sign is a small timber carving.
 u=L-.218
 f.rod((u,.144,h-.311),(u,1.204,h-.311),.039,'iron',6)
 f.block(u-.065,u+.065,h-1.677,h-.522,.367,1.154,'blackwood')
 for d in [.493,1.007]:f.rod((u,d,h-.551),(u,d,h-.258),.025,'brass',6)
 for s in [-1,1]:
  a=f.m.wall(f.at(u+s*.068,.762),f.at(u+s*.068,.762+s))
  a.block(-.337,.337,h-1.624,h-.566,-.028,.041,'blue')
  a.m.ball(a.pos(0,.048,h-.944),.191,'brass',8,5,rz=.248)

def gladstone(f,holes,z,h):
 # An arcade with genuine returns, dark recessed shop and a forestair.
 for x in row(f.L,2):
  span=f.L*.5-.349
  p=Polygon(arcwindow(x,z-.404,span,h-1.724,1.235))
  holes.append(p);f.poly(p.buffer(.056),-1.564,-1.487,'glass')
  f.tube(arc(x,h-1.724,span/2+.061,17,rz=1.298),.039,.119,'dressdark',6)
  for a in [x-span/2,x+span/2]:f.block(a-.04,a+.04,z-.487,h-1.702,-1.53,.048,'ashlar')
  f.block(x-span/2,x+span/2,z-.782,z+.077,-1.56,.113,'step')
  f.block(x-.03,x+.03,z,h-.916,-1.494,-1.424,'umber')
  f.block(x-span/2,x+span/2,h-1.989,h-1.884,-1.467,-1.374,'umber')
 f.m.lathe(f.at(f.L*.5,.036),[(z-.226,.296),(z+.213,.293),(z+.302,.225),(h-2.07,.197),(h-1.889,.278),(h-1.716,.305)],'dressdark',11)
 for j in range(10):
  x=f.L+.188+.064*j
  f.block(x-.328,x+.392,z-.412,z+.166*j+.121,.007+.199*j,.239+.199*j,'step')
 f.rod((f.L-.165,.043,z+.892),(f.L+.467,1.986,z+2.496),.034,'iron',6)
 for j in range(6):f.rod((f.L-.165+.124*j,.043+.389*j,z+.3*j),(f.L-.165+.124*j,.043+.389*j,z+.891+.32*j),.023,'iron',5)
 mould(f,0,f.L,h-.192,.853,'dressdark',.069,'string')

def terrace(out,path,data,south=False):
 key,p,q,eave,ridge,top,n,bays,ma,shop,wood=data
 ispub=key==43367257;isglad=key==43367244;islady=key==43367247
 a,b=(p,q) if south else (q,p)
 shape,corners=crop_plot(key,a,b,11.4 if south or isglad else 14.31)
 with out.begin(path,shop.title()+'   ·   street front and returns',0,OSM=str(key))as m,out.begin(path,shop.title()+'   ·   sashes and shop')as j:
  f=m.wall(a,b);g=f.swap(j);L=f.L
  z=ground(f.at(L*.5,.486));R=rng('land',key)
  podium=z+(3.986 if ispub else 3.746 if south else 3.499)
  holes=[]
  if ispub:brodie(g,holes,z,podium)
  elif isglad:gladstone(g,holes,z,podium)
  elif key in [43367248,286632984,286632972,42967870,43365580]:
   mid=L*(.528 if key!=286632972 else .581)
   name2={43367248:'THE  CASTLE  ROCK',286632984:'THE  WHISKY  TRAIL',286632972:'FACTORY  OUTLET',42967870:'EDINBURGH',43365580:'THE  COURT'}.get(key)
   distant_merchant(g,holes,.104,mid,z+.039,podium,shop,wood,2 if key in [43367248,286632972] else 0)
   distant_merchant(g,holes,mid+.036,L-.102,z-.077,podium,name2,'ink'if wood!='ink' else 'ivory')
  else:
   pend=2 if key in [43367247,43367242,288352161,43367241] else 1 if key in [43365584] else 0
   distant_merchant(g,holes,.134,L-.119,z,podium,shop,wood,pend)
  span=(eave-podium)/n
  for i in range(n):
   h=span*(.604 if not south else .583)
   y=podium+span*(i+.155)
   if ispub and i==0:
    for k,u in enumerate(row(L,3)):
     reveal(g,holes,u,y-.123,L/3-.411,h+.207,'ink','glass',(2 if k==1 else 3,2),'dressdark')
    continue
   for k,u in enumerate(row(L,bays)):
    w=min(1.343,L/bays*(.685 if south else .637))
    trim='redstone'if islady else 'dressdark'if ma in ['rubble','mass']else 'dress'
    if isglad:
     panel=1.253 if k!=2 else .827
     reveal(g,holes,u,y,panel,h*.863,'umber','glass',(4,4),trim)
     if i>0:g.block(u-panel*.5-.055,u+panel*.5+.054,y,y+h*.33,.015,.097,'umber',.622)
    else:
     sw=.783 if islady and k==2 else w
     bars=(3,4) if key in [43367249,43367242,288662402,43365584,286632984]else (2,2)
     if ispub:bars=(2,3)
     reveal(g,holes,u,y+.055*sin(k*1.68+i) if south else y,sw,h*(.879 if i==n-1 else 1),'sash','glass',bars,trim)
   if south and i in [0,2]:g.block(-.043,L+.033,y-.513,y-.377,-.084,.147,'dressdark')
  shell(f,z-3.1,eave+ .063,holes,ma,.904+R.uniform(-.128,.126),.152)
  mould(g,-.037,L+.043,eave-.327,.791,'dressdark',.016,'cornice',.823,.174)
  if key not in (288512445,43367244,288781235):pipe(g,.197,podium-.113,eave+.073,.123)
  if key in [43367248,43367242,43365580]:pipe(g,L*.502,podium,eave-.101)
  for jn,(p0,p1) in enumerate(zip(corners[1:],corners[2:])):
   w=m.wall(p0,p1);A=w.L
   bank=ispub and w.ux<.4 and w.uy<-.73
   free=bank or (key in [43367247,43365580,42967878,288781235] and A>6.73)
   holes=[]
   if free:
    base=podium if not bank else podium+3.113
    count=max(2,round(A/2.796))
    for i in range(n-(1 if bank else 0)):
     low=base+.416+span*i
     for u in row(A,count):
      reveal(w,holes,u,low,min(1.315,A/count*.638),min(1.815,span*.612),'sash','glass',(2,2),'dressdark' if bank else None)
    if bank:
     w.block(.028,A-.107,z-1.615,podium+.029,-.077,.165,'blackwood')
     w.block(.334,A*.655,z+.132,podium-.783,.063,.22,'muslin')
     w.block(.075,A-.047,podium,podium+3.052,-.074,.172,'ink')
     w.block(.242,A*.515,podium+.273,podium+2.927,.131,.203,'shade')
     for u in row(A*.445,3,A*.535):
      distant_panel(w,u,podium+.215,A*.141,2.61)
     for u in [.184,A*.492,A*.528,A*.948]:
      w.block(u-.106,u+.117,podium-.041,podium+3.184,.194,.272,'ink')
     for u in seq(.389,A*.48,3):
      w.block(u-.048,u+.047,podium+.27,podium+2.894,.202,.229,'iron')
     mould(w,-.068,A+.032,podium+3.04,.677,'aged',.128,'cornice')
     mould(w,-.035,A+.024,podium-.102,.574,'ink',.191,'string')
     w.sign('DEACON  BRODIE’S  TAVERN',A*.39,.222,podium-.499,min(6.185,A*.71),.246,'gold')
     for u in [A*.742,A*.89]:
      w.windowframe(u,z+.571,1.146,2.033,.076,.153,.235,'brass')
      w.block(u-.563,u+.563,z+.589,z+2.602,.168,.188,'warmglass')
     crestboard(w,z,A)
     for y0,text0,width0 in [(podium+1.576,'BANK STREET',1.324),(podium+.643,'LAWNMARKET',1.372)]:
      w.block(.427,width0+.632,y0-.176,y0+.173,.252,.306,'ivory')
      w.sign(text0,.529+.5*width0,.317,y0,width0,.182,'blackwood',font='roman')
    mould(w,0,A,eave-.267,.624,'aged',0,'cornice')
   shell(w,z-4.214,eave+.052,holes,'rubble'if jn%2 else 'ashlar',.781,.215)
  m.solid(shape.buffer(-.219,join_style=2),podium-.117,podium,'room')
  m.solid(shape.buffer(-.104,join_style=2),eave-.221,eave+.018,'room')
  depth=max(-f.local(p1)[1]for p1 in corners)
  roofmode={43367257:1,43367249:2,43367248:0,43367242:3,288662402:1,288352161:2,43367241:3,43365584:2,43365580:0,42967870:1,288781235:3}.get(key,0)
  simple_roof(f,shape,eave+.021,ridge,depth,4 if top else 0,'oldtiles'if key%3 else 'tiles',roofmode,top)
  if ispub:
   w=m.wall(f.at(.346,-depth*.5+1.1),f.at(.346,-depth*.5-1.1))
   stack(w,1.06,0,eave+.21,113.235,2.173,.742,5,'smoke',0)
  if isglad:
   for x,W in [(1.557,2.844),(4.364,2.397)]:
    win=Light(x,eave+.309,.907,1.127,2,1,'umber','slim')
    gable(f,x,eave+1.78,W,eave+4.322,4.735,'stone',win,'dressdark',detail=0,lower=1.839)
  if islady:
   win=Light(2.363,eave+.477,1.157,1.68,2,1,'sash','slim')
   gable(f,2.5,eave+1.878,4.892,eave+4.316,4.433,'crow',win,'courses',detail=0,lower=1.951)
   win=Light(L-1.019,eave+.27,.793,1.527,1,1,'sash','slim')
   gable(f,L-1.019,eave+1.96,1.601,eave+3.419,3.731,'stone',win,'redstone',detail=0,lower=1.991)
  if key in [286632972,42967878,286632984]:
   n=2 if key!=286632984 else 3
   for u in row(L,n):
    win=Light(u,eave+.217,1.087,1.282,2,1,'sash','slim')
    gable(f,u,eave+1.857,L/n-.271,eave+3.913,4.826,'crow',win,'ashlar',detail=0,lower=1.92)


def hotel(out,path):
 # The corner was rebuilt as a modern pale-stone hotel, not another
 # historical tenement. Only the first wing next to the road is required.
 ring=[(132.507,334.195),(136.466,334.276),(138.005,334.012),(139.259,333.477),(140.257,332.871),(140.776,332.091),(140.977,331.06),(150.396,331.405),(149.839,349.371),(131.486,349.059)]
 shape=Polygon(ring)
 with out.begin(path,'Former Missoni   ·   the pale curved corner',.004,OSM='42967867')as m:
  for i,(p,q) in enumerate(zip(ring,ring[1:]+ring[:1])):
   f=m.wall(p,q);L=f.L;holes=[]
   if i in (0,9):
    for x in row(L,1 if i==0 else 4):
     for z,h in [(90.181,4.23),(95.097,2.271),(99.103,5.239),(105.537,5.223)]:
      reveal(f,holes,x,z,L/(1 if i==0 else 4)*(.739 if z<98.5 else .594),h,'rail','glazing',(2,2),None)
   elif i in (1,2,3,4,5):
    if i<4:
     reveal(f,holes,L/2,90.04,L-.192,3.872,'iron','glass',(1,2),None)
     f.block(-.125,L+.126,93.955,94.104,-.137,.359,'lead')
    if i==4:
     f.block(.202,L-.201,91.481,93.446,-.137,.171,'gold')
     f.block(.235,L-.235,91.523,93.398,.141,.189,'umber')
    reveal(f,holes,L/2,95.22,L*.734,2.172,'iron','glass',(1,1),None)
    if i in [2,3]:
     for z in [99.126,105.073]:
      reveal(f,holes,L*.5,z,L-.187,5.24,'iron','glazing',(1,2),None)
   elif i==6:
    for x in row(6.17,4,.146):
     for z,h in [(95.218,1.872),(97.915,2.606),(101.153,7.463)]:
      reveal(f,holes,x,z,1.115,h,'umber'if z<97.53 else 'iron','glass',(1,2),None)
    f.block(.076,6.345,95.073,97.311,.004,.149,'oak')
    for x in row(6.17,4,.146):
     f.block(x-.542,x+.542,95.785,97.02,.127,.179,'glass')
     f.block(x-.029,x+.029,95.788,97.038,.174,.221,'umber')
    reveal(f,holes,2.584,89.326,4.08,4.839,'graphite','glass',(3,2),None)
    reveal(f,holes,5.734,89.556,1.434,4.631,'iron','glass',(1,2),None)
    f.block(6.493,L,94.532,106.129,-.057,.375,'oak')
    for z in [95.271,98.916,102.329]:
     f.block(7.109,L-.310,z,z+2.414,.367,.416,'glass')
     f.block(7.778,7.821,z,z+2.416,.411,.451,'umber')
    f.block(-.03,6.529,108.919,109.214,-.088,.991,'zinc')
    f.block(.165,6.433,109.267,111.461,.069,.129,'glazing')
   shell(f,86.987,112.087,holes,'pale',1.447,.02)
   f.block(-.039,L+.044,111.966,112.276,-.199,.072,'lead')
  m.solid(shape,111.917,112.09,'lead')
  f=m.wall(ring[6],ring[7])
  f.block(1.622,6.741,112.016,114.004,-9.98,-2.839,'render')
  f.block(1.578,6.788,113.954,114.18,-10.021,-2.779,'zinc')

def booth(m,p,a):
 # K6 telephone kiosks at 511213035 and 760654817
 z=ground(p);s=.469
 f=m.wall(p,xyplus(p,a,1.))
 f.block(-s-.017,s+.017,z-.49,z+.117,-s-.019,s+.019,'ink')
 for i in range(4):
  lo=xyplus(p,a+pi*.5*i,s);q=xyplus(lo,a+pi*.5*(i+1),s);r=xyplus(lo,a+pi*.5*(i-1),s)
  g=m.wall(r,q)
  g.block(.024,g.L-.029,z+.106,z+2.128,-.069,-.016,'glass')
  for u in [.06,g.L-.06]:g.block(u-.074,u+.074,z+.093,z+2.351,-.094,.047,'red')
  for u in [.213,g.L-.213]:g.block(u-.017,u+.017,z+.169,z+2.024,-.032,.023,'red')
  g.block(.04,g.L-.04,z+.119,z+.303,-.064,.041,'red')
  for y in seq(z+.296,z+2.026,8):g.block(.086,g.L-.086,y-.023,y+.021,-.037,.033,'red')
  g.block(0,g.L,z+2.032,z+2.366,-.085,.064,'red')
  g.block(.099,g.L-.099,z+2.112,z+2.305,.047,.074,'whiting')
  g.sign('TELEPHONE',s,.078,z+2.211,.671,.107,'blackwood',font='roman')
  g.block(-.047,g.L+.047,z+2.356,z+2.418,-.148,.064,'red')
 m.lathe(p,[(z+2.396,.727),(z+2.434,.747),(z+2.489,.678),(z+2.549,.489),(z+2.604,.261),(z+2.617,.078)],'red',4,phase=a+pi/4)
def controls(m,x,y,s):
 z=ground((x,y));p=(x,y)
 m.cyl(p,z-.343,z+3.765,.057,'zinc',7)
 m.cyl(p,z+.473,z+1.631,.068,'rail',7)
 f=m.wall(p,(x,y+s))
 f.block(-.229,.228,z+.984,z+1.285,-.128,.092,'ochrewood')
 f.block(-.219,.221,z+2.35,z+3.516,-.153,.131,'graphite')
 f.block(-.212,.214,z+2.365,z+3.503,.093,.156,'ink')
 for i in range(3):
  a=z+3.299-.369*i
  f.rod((0,.107,a),(0,.221,a),.145,'blackwood',9)
  f.rod((0,.201,a),(0,.229,a),.109,'glass'if i!=2 else 'copper',8)
  f.block(-.114,.108,a+.116,a+.145,.202,.347,'blackwood')
def main(out,root):
 north=out.group(root+' / 04   Bank Street to Milne’s Court','Receding north row, taking in two arcs of Gladstone’s Land, Lady Stair’s Close and the tricolour stone of James Court.')
 south=out.group(root+' / 05   The southern ridge','South edge of the Lawnmarket. The hotel replaces the earlier buildings on the corner.')
 for obj in NORTH:terrace(out,north,obj)
 for obj in SOUTH:terrace(out,south,obj,True)
 hotel(out,south)
 with out.begin(north,'A pair of K6 kiosks  ·  two crossings',.003)as m:
  booth(m,(140.97,310.043),-.053)
  booth(m,(141.045,326.28),.065)
  for x,y,s in [(113.767,313.494,-1),(132.913,323.667,1),(151.039,314.38,-1),(152.342,323.556,1)]:
   controls(m,x,y,s)
