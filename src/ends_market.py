"""Lower Market Street. The OSM building outlines are clipped to the
near side of the court. Stone façades carry real window recesses and
sashes. Most of the gabled market street hotel and gallery is seen at
a particularly low angle along the street.
"""
from craft import *
from geography import buildings,ways
from earthworks import walk,grade
from stone import coursing,mould,tooth
from joinery import Light,sash,castpipe,door,gutter
from roofscape import pitched,stack,roofcone,slate,finial
from shapely.ops import unary_union

def streetlevel(f,u):return walk(*f.at(u,.327))

def section(ids):
 if isinstance(ids,int):ids=[ids]
 return unary_union([buildings[i][0]for i in ids]).intersection(box(-152.,179.,0.,210.843)).buffer(0)

def backed(f,shape,z,h,mat='mass',offset=.352,tone=.862):
 # Full returns and party walls. Stop the stone behind the window bays.
 reserve=Polygon([f.at(-4.,1.47),f.at(f.L+4.,1.47),f.at(f.L+4.,-offset),f.at(-4.,-offset)])
 f.m.solid(shape.difference(reserve),z,h,mat,tone,.263)
 f.m.solid(shape,h-.121,h,mat,tone,.24,top='zinc')
 for x,s in [(0.,-1.),(f.L,1.)]:
  a,b=sorted((x,x-s*.117))
  f.block(a,b,z,h,-offset-.043,-.026,mat,tone,.384)
def patina(cills,pipes,tone=1.):
 def age(x,z,ma,t,w,R):
  wash=sum(max(0.,1.-abs(c-x)/.588)**2 for c in pipes)
  below=sum(max(0.,1.-abs(z-h)/.69)*max(0.,1.-abs(x-c)/.217)for c,h in cills)
  channel=.127*(1.+sin(.841*x+.089*z+cos(.23*z)))**1.5
  k=min(.815,R.uniform(.011,.139)+wash*.542+below*.386+channel)
  if k>.667 and ma!='repair':ma='smoke'
  return ma,t*(1.062-k*.373)*tone,min(.867,w+k*.692)
 return age
def oldwall(f,z,top,lights,paint,pipes,tone,contract=False):
 # The wall, each individual face stone and the timber windows are separate.
 marks=[(v.x+s*v.w*.5,v.z-.297)for v in lights for s in (-1.,1.)]
 coursing(f,z,top,[v.poly()for v in lights],paint,'ashlar',tone,baseZ=z,
          rich=0,dye=patina(marks,pipes),bond=.42 if not contract else .468)
 for v in lights:
  sash(f,v,1 if v.z<67. and not contract else 0,trim=True)
 for x in pipes:
  castpipe(f,x,max(z-.19,streetlevel(f,x)),top+.028,d=.161,r=.047,detail=0)
  for h in seq(z+.35,top-.176,max(1,round((top-z)/3.294))):
   f.rod((x,.161,h-.048),(x,.161,h+.036),.064,'iron',6)
   f.block(x-.064,x+.064,h-.032,h+.031,.026,.162,'iron')
def crown(f,shape,z,h,skews,hip=.38,mat='tiles'):
 mould(f,-.047,f.L+.047,z-.448,.823,'dressdark',.011,'cornice',.882,.335)
 gutter(f,z+.018,d=.288)
 pitched(f.m,shape,z,h-z,f.a,f.b,hip=hip,ma=mat,shade=.802,rich=1,overhang=.099)
 for u,d,H,width,count in skews:
  # Chimney stacks across the roof rather than along the ridge.
  g=f.m.wall(f.at(u,d-width*.5),f.at(u,d+width*.5))
  stack(g,width/2,0,z-.172,H,width,.731,count,'smoke',detail=0)

def pubglass(f,l,r,z,h,wood,letter,lit):
 x=.5*(l+r);m=f.m
 f.block(l,r,z-.67,z+.397,-.469,.088,wood,.886)
 f.windowframe(x,z+.043,r-l-.159,.288,.026,.079,.11,letter,.762)
 f.block(l-.034,r+.033,z+.297,h,-.911,-.898,'room',.5)
 f.block(l,r,z+.38,z+.487,-.245,.171,'blackwood')
 for u in (l,r):f.block(u-.045,u+.043,z+.285,h,-.899,-.106,wood)
 f.panel(l,r,z+.425,h,-.056,'shopglass')
 f.windowframe(x,z+.426,r-l,h-z-.428,.075,-.156,.031,wood)
 for u in seq(l,r,max(2,round((r-l)/.619)))[1:-1]:
  f.block(u-.017,u+.017,z+.48,h,-.085,-.007,wood)
 for y in (z+1.314,h-.422):f.block(l,r,y-.023,y+.023,-.059,.019,wood)
 f.block(l+.032,r-.046,z+.625,z+1.188,-.386,-.314,'blindroom',.763)
 for y in (z+.638,z+1.157):f.block(l+.032,r-.046,y,y+.022,-.316,-.297,letter,.698)
 if lit:
  for u in [x-(r-l)*.224,x+(r-l)*.224]:
   p=f.at(u,-.519)
   m.cyl(p,h-.457,h+.117,.017,'rail',6)
   m.lathe(p,[(h-.801,.083),(h-.742,.212),(h-.583,.22),(h-.497,.13),(h-.428,.048)],'lampglow',10,.751)
   for k in [-.742,-.628,-.505]:m.cyl(p,h+k-.02,h+k+.018,.217 if k<-.61 else .157,wood,9)
def pubfront(f,l,r,h,wood,letter,cuts,signs):
 # A sloping pavement against level shop fasciae. Door thresholds follow
 # the local crossing of the footway, below the raised timber aprons.
 for a,b,kind in cuts:
  x=.5*(a+b);z=streetlevel(f,x)
  if kind=='door':
   door(f,x,z+.093,b-a,h-.143-z,ma=wood,head=.441,trim=None,step=.091,detail=0)
  else:
   pubglass(f,a,b,z+.021,h-.045,wood,letter,kind=='lamp')
 for t,(a,b,kind)in enumerate(cuts):
  x=cuts[t-1][1] if t else l
  pier(f,x,a,streetlevel(f,x)-.233,h,wood,letter)
 pier(f,cuts[-1][1],r,streetlevel(f,r)-.186,h,wood,letter)
 f.block(l,r,h-.071,h+.572,-.344,.201,wood)
 f.block(l-.014,r+.014,h+.526,h+.672,-.263,.244,'lead',.62)
 for v,d in [(h-.071,.249),(h-.02,.293),(h+.492,.244),(h+.529,.269)]:
  f.block(l,r,v,v+.039,-.109,d,wood,.967)
 for label,a,b,hh in signs:
  f.sign(label,(a+b)*.5,.202,h+.249,b-a,hh,letter,font='roman',extrude=.013,tracking=1.04)
def pier(f,l,r,z,top,ma,edge):
 f.block(l,r,z,top+.536,-.483,.182,ma)
 x=.5*(l+r)
 if r-l<.083:return
 for h,b,w,d in [(z,.529,.014,.221),(z+.527,.061,.021,.236),(z+1.387,.09,.019,.21),(top-.097,.139,.036,.216),(top+.013,.421,.002,.208),(top+.425,.094,.021,.266)]:
  f.block(l-w,r+w,h,h+b,-.109,d,ma)
 for a,b in [(z+.612,z+1.345),(z+1.491,top-.113)]:
  if b-a>.082:f.windowframe(x,a,(r-l)*.641,b-a,.016,.17,.199,edge,.687,.177)
def pubblade(f,x,z,label,wood):
 # Arm, rods, projecting signboard and lettering on both sides.
 f.block(x-.061,x+.061,z+.52,z+1.012,-.062,.106,'iron')
 f.rod((x,.097,z+.858),(x,1.391,z+.858),.023,'rail',7)
 f.rod((x,.063,z+.57),(x,.534,z+.858),.021,'rail',6)
 for d in [.492,1.16]:f.rod((x,d,z+.365),(x,d,z+.858),.014,'iron',6)
 f.block(x-.064,x+.064,z-.328,z+.363,.344,1.299,wood)
 for s in [-1.,1.]:
  l,r=(.344,1.299)if s==1. else (1.299,.344)
  g=f.m.wall(f.at(x,l),f.at(x,r))
  g.windowframe(.4775,z-.276,.862,.589,.012,.055,.073,'brass')
  g.sign(label,.4775,.067,z+.012,.743,.128 if len(label)<10 else .094,'gold',font='roman',extrude=.008)
def doric(out,path):
 p=(-49.846,190.277);q=(-33.321,191.630)
 shape=section(288924181)
 with out.begin(path,'15–17  ·  seven bays over the taverns',OSM='288924181')as m:
  f=m.wall(p,q);L=f.L
  backed(f,shape,56.98,75.32,'mass',1.041)
  xs=[1.469+i*(L-2.907)/6 for i in range(7)]
  lights=[Light(x,z,1.045,h,1,1,'whitewood','bare',lit=.093)
          for z,h in [(63.147,1.987),(66.701,2.033),(69.838,2.011),(72.886,1.771)]for x in xs]
  oldwall(f,62.615,75.32,lights,'grey',[.127,L-.143],.831)
  low=box(.176,62.451,L-.171,66.398).difference(unary_union([v.poly()for v in lights[:7]]))
  f.poly(low,-.04,.019,'harled',1.438,.106,reveal='lime')
  for v in lights:
   mould(f,v.x-.633,v.x+.633,v.z-.038,.761,'lime' if v.z<65. else 'dress',.004,'ledge',.943,.266)
  mould(f,.082,L-.082,72.503,.67,'smoke')
  for u in (.113,L-.143):
   castpipe(f,u,streetlevel(f,u),62.897,d=.324,detail=0)
   f.rod((u,.324,62.868),(u,.163,62.963),.053,'iron',6)
  crown(f,shape,75.32,77.852,[(1.131,-4.914,79.123,2.431,6),(11.955,-5.41,78.754,1.77,5)],.144)
 with out.begin(path,'Doric Tavern and Hebrides Bar  ·  timber, gilt lettering and glass',.004)as m:
  f=m.wall(p,q);x=L*.5
  # Rounded painted cartouche at the first floor. No artwork or baked sign.
  a=x-6.483;b=x+6.483;z=65.864
  F=arc(b,z,.36,12,-pi*.5,pi*.5)+arc(a,z,.36,12,pi*.5,1.5*pi)
  f.extrusion(F,.018,.041,'oxblood')
  f.tube(F,.046,.012,'ivory',5,closed=True)
  for name,u,w,H in [('WINE BAR',x-4.843,2.392,.276),('THE DORIC',x,5.379,.448),('BISTRO',x+4.689,2.355,.294)]:
   f.sign(name,u,.047,z,w,H,'ivory',tracking=1.162,extrude=.006)
  for u in [x-3.36,x+3.36]:
   f.extrusion([(u-.117,z),(u,z-.069),(u+.117,z),(u,z+.069)],.039,.05,'ivory')
  mid=9.749
  pubfront(f,.057,mid,61.984,'blackwood','gold',
     [(.474,2.66,'lamp'),(2.996,4.117,'door'),(4.461,6.668,'lamp'),(7.297,9.299,'door')],
     [('THE  DORIC  BAR  &  RESTAURANT',.535,6.653,.305),('THE  DORIC',7.364,9.26,.226)])
  pubfront(f,mid,L-.038,61.984,'umber','gold',
     [(10.182,11.284,'door'),(11.666,14.491,'lamp'),(14.863,L-.461,'door')],
     [('the  HEBRIDES',10.849,L-.394,.322)])
  for v in [mid,L-.129]:
   finial(m,f.at(v,.189),62.54,.691,'rail',11)
  f.sign('17',10.106,.21,62.224,.379,.224,'gold',extrude=.012)
  pubblade(f,7.036,63.749,'THE DORIC','blackwood')
  pubblade(f,L-.48,63.722,'HEBRIDES','umber')
  # Small railing in the gap beside the projecting oriel of the hotel.
  a=ways[289715742][0]
  k=m.wall(a[0],a[-1]);h=streetlevel(k,.327)
  for z in [h+.142,h+.841]:k.rod((0,.05,z),(k.L,.05,z),.023,'iron',7)
  for u in seq(.012,k.L-.012,8):k.rod((u,.05,h-.121),(u,.05,h+.952),.021,'iron',6)

def hostel(out,path):
 p=(-77.159,192.963);q=(-61.755,191.341);r=(-57.818,190.991);s=(-49.846,190.277)
 # Separate roof cheeks where the street changes bearing.
 for i,(label,a,b,ids,lows,n,paint,top,peak,stacks)in enumerate([
   ('St Christopher’s Inn',p,q,289919561,60.953,5,'smoke',75.914,78.228,
    [(1.728,-3.441,80.49,2.064,5),(11.688,-3.86,79.472,1.882,5)]),
   ('9–13  ·  stair tower',q,r,289919556,60.953,1,'smoke',75.914,77.856,
    [(.438,-3.8,78.615,1.613,4)]),
   ('The turn  ·  paired skews',r,s,70836443,61.322,3,'grey',75.31,77.901,
    [(1.144,-4.152,79.316,2.135,5)])]):
  shape=section(ids)
  if i==1:shape=shape.intersection(box(-69.,187.,-50,200.94))
  with out.begin(path,label,OSM=str(ids))as m:
   f=m.wall(a,b);L=f.L
   backed(f,shape,55.81,top,offset=1.05)
   xs=[(j+.5)*L/n for j in range(n)]
   lights=[]
   for j,h in enumerate([2.227,2.149,2.053,1.741]):
    z=lows+.849+j*(top-lows-1.054-h)/3
    for x in xs:
     if i==0 and j>=2 and x in [xs[0],xs[3]]:continue
     w=1.198 if i==2 else 1.833 if i==1 else 1.157 if j==3 or x>L-.6 else 1.866
     lights.append(Light(x,z,w,h,1,2 if w>1.5 else 1,'sash','slim',trim='dressdark',shade=.934,lit=.068))
   oldwall(f,lows,top,lights,paint,[.134,L-.131] if i!=1 else [],.936,True)
   mould(f,.0,L,lows+.562,.847,'dress')
   mould(f,.0,L,72.874,.92,'dressdark')
   crown(f,shape,top,peak,stacks,.147 if i!=1 else .741,'oldtiles')
   if i==0:
    for x in [xs[0],xs[3]]:
     # Two canted oriels. Their small slate caps break the roof line.
     z0=69.043;H=76.493
     for j in range(3):
      d=.398+j*.142
      f.block(x-.887-j*.093,x+.887+j*.093,z0+j*.147,z0+(j+1)*.147,.031,d,'dressdark')
     shape2=[(x-1.054,.016),(x-.783,.819),(x+.783,.819),(x+1.054,.016)]
     for left,right in zip(shape2,shape2[1:]):
      w=m.wall(f.at(*left),f.at(*right))
      gl=[Light(w.L*.5,h,w.L*.68,1.784,1,1,'sash','bare')for h in [69.858,73.382]]
      w.poly(box(0,z0+.417,w.L,H).difference(unary_union([v.poly()for v in gl])),-.293,.0,'ashlar',.884,.28)
      for v in gl:sash(w,v,0)
      mould(w,0.,w.L,H-.269,.632,'dressdark',.0,'cornice')
     roofcone(m,f.at(x,-.114),H,79.64,1.294,8,pi/8,'oldtiles',False,.75)
   # Modest timber bar fronts farther along the street.
   if i==0:
    pubfront(f,.017,L-.017,lows-.514,'claret','ivory',
     [(.516,2.298,'door'),(2.657,5.405,'lamp'),(5.797,8.073,'plain'),(8.459,10.603,'door'),(11.,L-.5,'lamp')],
     [('ST  CHRISTOPHER’S  INN',.722,L-.773,.337)])
   elif i==1:
    foot=streetlevel(f,L*.5)+.126
    f.poly(box(.0,55.151,L,lows+.029).difference(box(L/2-.933,foot,L/2+.933,foot+3.282)),-.488,.004,'ashlar')
    door(f,L/2,foot,1.865,3.282,'blackwood',2,.647,'dress',.115,0)
   else:
    pubfront(f,.044,L-.017,lows-.519,'iron','ivory',
     [(.468,2.725,'plain'),(3.103,4.473,'door'),(4.853,L-.469,'lamp')],
     [('JAKE’S  PLACE',.785,L-.784,.331)])
 with out.begin(path,'Hostel  ·  parallel ridges in the rear court')as m:
  for i,x,h,y in [(289919562,78.056,81.591,(-65.48,206.03)),(289919556,74.663,78.488,(-57.82,205.4))]:
   g=section(i).intersection(box(-79.,198.3 if i==289919562 else 200.923,-56.,210.846))
   m.solid(g,56.454,x,'rubble',.724)
   pitched(m,g,x,h-x,hip=1.223,ma='oldtiles',rich=0)
   m.cyl(y,x-.144,h+.862,.313,'smoke',7)


def modern(f,v):
 l=v.x-v.w/2;r=l+v.w;a=v.z;b=a+v.h
 f.panel(l,r,a,b,-.186,'glass' if rng(v.x,v.z).random()>.078 else 'warmglass')
 for u in (l,r):f.block(u-.029,u+.029,a,b,-.188,-.074,'anodised')
 f.block(l-.031,r+.031,a-.061,a+.027,-.214,.066,'lead')
 f.block(l-.031,r+.031,b-.035,b+.054,-.186,-.068,'anodised')
 if v.w>1.33:f.block(v.x-.032,v.x+.032,a,b,-.186,-.084,'anodised')

def market_hotel(out,path):
 # New limestone, stepped west dropping towards the narrow mouth of Craig’s Close.
 shape=section(616305960)
 a=(-103.481,193.641);b=(-78.633,193.969)
 with out.begin(path,'6 Market Street  ·  light stone and stepped upper storeys',OSM='616305960')as m:
  f=m.wall(a,b)
  blocks=[(.0,12.372,79.07,5),(12.372,18.831,78.591,5),(18.831,22.026,75.103,4),(22.026,f.L,69.21,3)]
  for j,(l,r,H,n)in enumerate(blocks):
   piece=shape.intersection(Polygon([f.at(l-10.044 if not j else l,.3),f.at(r+2.411 if j==3 else r,.3),f.at(r+2.411 if j==3 else r,-24.),f.at(l-10.044 if not j else l,-24.)]))
   g=f.sub(l,r)
   backed(g,piece,54.448,H,'harled',.428,1.251)
   v=[]
   for u in seq(.868,g.L-.912,[4,2,0,0][j])if j<2 else [g.L*.5]:
    for y in [60.98+3.733*k for k in range(n)]:
     if y+2.011>H-.128:continue
     v.append(Light(u,y,1.172 if j<2 else 1.742,min(2.871,H-y-.452)))
   v.append(Light(g.L/2,56.324,g.L-.688,3.654))
   wall=box(.0,54.548,g.L,H).difference(unary_union([x.poly()for x in v]))
   g.poly(wall,-.462,.0,'harled',1.344,.071,reveal='repair')
   for x in v:modern(g,x)
   for y in [60.421,64.088,67.812,71.579,75.274,78.921]:
    if y>H-.1:continue
    g.band(y-.031,.048,.034,'repair',t=1.428)
   if j<2:
    g.band(60.384,18.38,.102,'repair',0,.23,t=1.42)
    g.band(60.384,18.38,.102,'repair',g.L-.237,g.L,t=1.42)
   if j==0:
    for u in [3.134,9.42]:
     w=3.018
     for p,q in [((u-.505,H+1.607),(u,H+5.64)),((u,H+5.64),(u+.517,H+1.607))]:
      f.beam(p,q,-.391,.041,.189,'anodised')
     P=[(u-w,H-.085),(u+w,H-.085),(u+w,H+1.449),(u,H+5.951),(u-w,H+1.449)]
     f.extrusion(P,-8.604,-.137,'zinc')
     f.face(P,.008,'skyglass',.72)
     for p,q in zip(P[2:],P[3:]):
      f.beam(p,q,-.261,.096,.312,'lead')
     for x in seq(u-w+.19,u+w-.19,8):
      top=H+5.916-abs(x-u)*1.485
      f.block(x-.033,x+.033,H-.043,top,-.039,.047,'anodised')
   if j==1:
    g.block(.0,g.L,H-.027,82.312,-9.31,-1.458,'zinc')
    g.panel(0.,g.L,H-.031,82.113,-1.438,'skyglass')
    for u in seq(.0,g.L,7):g.block(u-.038,u+.038,H,82.403,-1.62,-1.38,'anodised')
  # Recessed western wing returns of the gallery leave room for the side lane.
  for u in [3.245,6.352,9.282,14.572,16.61,21.15]:
   f.block(u-.058,u+.058,56.42,59.99,-.291,-.01,'anodised')
  left=m.wall(f.at(0,-6.382),a)
  for j,s in enumerate('MARKET STREET'):
   if s!=' ':left.sign(s,left.L-.827,.061,74.572-j*.818,.508,.603,'ink',font='roman',extrude=.037)
  f.sign('GORDON  STREET  COFFEE',16.371,.022,60.221,3.908,.196,'blackwood',extrude=.012)
  f.sign('MARKET  STREET',5.38,.033,60.244,5.813,.234,'blackwood',extrude=.014)

def gallery(out,path):
 # Only the elevation facing Waverley and the first roof slope enter the view.
 shape=section(70836441)
 p=(-147.603,191.665);q=(-113.022,192.775)
 with out.begin(path,'2 Market Street  ·  City Art Centre arcades',OSM='70836441')as m:
  f=m.wall(p,q);L=f.L
  backed(f,shape,55.12,84.518,'ashlar',.488,.808)
  gl=[]
  for j in range(7):
   x=(j+.5)*L/7
   gl.append(Light(x,57.027,3.496,4.789,2,2,'iron','slim',1.591,'dressdark',.872))
   for k,z in enumerate([62.573,66.582,70.527]):
    gl.append(Light(x,z,2.891,2.939,2,3,'rail','slim',.614 if k==2 else .0,'smoke',.828))
   for z in [74.984,78.579,82.077]:
    gl.append(Light(x,z,3.567,1.786 if z>82. else 2.558,2,3,'railblack','bare'))
  f.poly(box(.0,55.077,L,84.518).difference(unary_union([v.poly()for v in gl])),-.497,.0,'ashlar',.735,.385,reveal='dressdark')
  for v in gl:sash(f,v,-1,trim=False)
  for k in range(7):
   x=L*(k+.5)/7
   f.tube(arc(x,60.232,1.874,13,rz=1.66),.031,.19,'smoke',6,.824,.334)
   for t in (-1.,1.):
    u=x+t*1.887
    f.block(u-.184,u+.184,56.13,60.258,-.236,.144,'smoke',.827,.173)
    f.block(x+t*1.597-.141,x+t*1.597+.141,62.272,73.416,-.119,.116,'smoke',.876,.253)
   for y in [66.337,70.322,74.168,78.151,81.779]:
    mould(f,x-1.712,x+1.712,y,.78,'smoke',.016,'ledge')
  for h in [62.013,73.941,81.365,83.974]:
   mould(f,-.05,L+.05,h,.92,'dressdark',.003,'cornice')
  f.band(80.755,.792,.194,'iron',L*.365,L*.707)
  f.sign('CITY  ART  CENTRE',L*.536,.199,81.122,L*.314,.587,'ivory',tracking=1.128,extrude=.035)
  pitched(m,shape,84.502,5.425,p,q,hip=1.384,ma='tiles',shade=.825,rich=0,ridge=6.729)
  for x in [2.717,L-2.49]:
   f.block(x-1.522,x+1.522,83.823,91.662,-7.379,-4.36,'mass',.721)
   mould(f,x-1.628,x+1.628,91.277,.952,'smoke',-4.35,'cornice')
   for s in (-1.,1.):
    stack(f,x+s,-5.593,90.636,92.907,.85,1.264,3,'aged',0)

def lower(out,root):
 path=out.group(root+' / Downhill · The Doric to Craig’s Close','The corner of the old Cockburn Hotel meets the taverns at nos. 15–17. Fronts are stepped down towards the station and City Art Centre.')
 doric(out,path)
 hostel(out,path)
 market_hotel(out,path)
 gallery(out,path)
