"""Warriston’s Close, Roxburgh Court and the adapted mill-lift buildings above No. 6."""
from details import *
from roofscape import *
from streets import grade
from geography import buildings
import heritage,clad
def dressed_lights(f,join,t,rows,xs,pattern,holes,base=None,detail=1):
 windows=[]
 for j,(z,h) in enumerate(rows):
  for i,x in enumerate(xs):
   if base is not None and z<base(x)+.485:continue
   v=pattern(i,j,x,z,h)
   if v:
    windows.append(v)
    holes.append(v.poly())
    if t:margins(t,v,detail)
    sash(join,v,detail,False)
 return windows
def scrollhead(f,v,n=5):
 x=v.x;z=v.z+v.h+.198;w=v.w
 for i in range(n):
  d=(i-(n-1)*.5)/(n*.5);a=x+d*w*.52;t=.165+.175*(1-d*d)
  f.extrusion([(a-w*.066,z),(a+w*.066,z),(a+w*.115,z+t*.76),(a+.021,z+t),(a-.089,z+t*.87)],.018,.118,'gothic',.89,.225)
  if i!=n//2:f.m.ball(f.pos(a,.127,z+.098),.067,'grime',8,4)
 f.tube(arc(x,z+.035,w*.53,16,rz=.331),.106,.042,'dressdark',6)
def historic_north(out,path,pts):
 A,B,C,D=pts
 shape=Polygon(pts)
 with out.begin(path,'North and south crowsteps  ·  lime and honey sandstone') as m,out.begin(path,'Early fabric  ·  astragals and stone dressings',.004) as j,out.begin(path,'Rising east wing  ·  dark metal and slate') as roof:
  m.solid(shape.buffer(-.44,join_style=2),69.1,69.44,'mass')
  m.solid(shape.buffer(-.44,join_style=2),93.63,93.99,'soot')
  for side,(a,b) in enumerate([(A,B),(B,C),(C,D),(D,A)]):
   f=m.wall(a,b);t=f.swap(j);g=f.swap(roof);L=f.L
   holes=[];pipes=[]
   if side in (0,2):
    top=98.736 if not side else 98.62
    eave=94.716 if not side else 94.46
    count=9 if not side else 12
    skin=Polygon([(0,69.605),(L,69.605)]+stepshape(L/2,eave,L,top-eave,count))
    if not side:heritage.crown(f,g,L,top,eave,count)
    for sign in ((-1,1) if side else ()):
     for i in range(count):
      l=L*.5+sign*L*.5*(1-i/count)
      u=L*.5+sign*L*.5*(1-(i+1)/count)
      ht=eave+(top-eave)*(i+1)/count
      g.block(min(l,u)-.02,max(l,u)+.02,ht-.043,ht+.056,-.467,.036,'coping' if not side else 'pale',.86,.216)
    xs=seq(1.891,L-1.896,2) if side else seq(2.049,L-1.641,2)
    if side:
     base=grade(*f.at(L*.5,1))+.147
     l=.74;r=L-.789;head=83.257
     holes.append(box(l,base-.28,r,head))
     framed_glass(t,l,r,base+.027,head-.147,5,'black','glazing',-.16,True)
     t.block(l-.14,r+.14,head-.27,head+.176,-.22,.148,'patent')
     t.sign('EL   CARTEL',L*.5,.153,head-.035,1.83,.222,'ivory',font='sans',tracking=1.3)
     t.block(l-.187,r+.187,base-.881,base+.064,-.193,.39,'step')
     lamp(t,.388,82.64,.77,scale=.826)
     rows=[(83.916,2.474),(87.49,2.08),(90.805,2.317)]
    else:
     rows=[(73.47,2.08),(77.113,2.476),(81.751,2.606),(85.418,2.502),(89.463,1.755),(92.5,1.753)]
     for x in [.45,L-.16]:
      pipes.append(x);castpipe(t,x,71,94.28,.134,.054)
    def type_of(i,k,x,z,h):
     if not side:
      return Light(x,z,1.15 if h>2 else 1.016,h,3,1,'whiting','slab' if h<2 else 'slim',trim='dressdark' if z<89 else 'tenement',shade=1.086,lit=.0)
     return Light(x,z,1.069 if h>2 else .964,h,3,1,'sash','slab' if h<2 else 'slim',trim='lime',shade=1.06)
    windows=dressed_lights(f,t,t,rows,xs,type_of,holes,detail=1 if side else 3)
    if not side:
     for i,v in enumerate(windows):
      if i>=6:heritage.lights(f,t,v,i%3,i//3)
     heritage.early(f,t,holes,skin,pipes,top,L)
    else:
     mould(t,0,L,86.994,.52,'pale')
     coursing(f,79.69,top,holes,'pale','sneck',1.21,baseZ=80.34,sills=[87.06],exposure=.62,rich=1,skin=skin.intersection(box(0,79.69,L,top)))
   elif side==3:
    # Upper notches and a slight bow half way up the eastern face.
    base=lambda x:grade(*f.at(x,.654))
    xs=[1.42,4.872,7.896,11.35,16.78,19.85,23.3,26.08]
    rows=[(72.94,1.918),(76.48,2.136),(79.94,2.455),(83.498,2.586)]
    def type_of(i,k,x,z,h):
     if i in (2,4) and k==0:return None
     return Light(x,z,.98 if i in (0,4) else 1.104,h,3,1,'sash','slab',trim='dressdark')
    wins=dressed_lights(f,t,t,rows,xs,type_of,holes,base,1)
    for v in wins:
     if v.z>83:scrollhead(t,v)
    # A steeply stepped basement with deep service lights and a set-back entrance.
    dz=base(6.35)+.216
    if dz+2.5<83.1:
     holes.append(box(5.68,dz-.093,7.022,dz+2.508))
     door(t,6.35,dz,1.342,2.508,'oxblood',1,.319,'dressdark',.193)
     lamp(t,5.42,dz+2.477,.664,scale=.71,power=13)
    for x in [.251,13.58,L-.32]:
     pipes.append(x)
     castpipe(t,x,base(x)+.079,86.99,.121,.063,detail=2)
    for x in [3.3,14.705,25.56]:
     lamp(t,x,base(x)+3.228,.823,scale=.845,lit=x<15,power=21 if x<15 else 0)
    coursing(f,69.123,86.93,holes,'brown','rustic',.854,baseZ=75.41,sills=[79.5,86.863],pipes=pipes,exposure=1.21,rich=1)
    mould(t,0,L,86.89,.652,'dressdark',kind='cornice')
    g.band(87.153,.176,.21,'lead')
    openings=[]
    for x in xs:
     for z in [87.69,90.93]:openings.append((x-.464,x+.464,z,z+1.95,1))
    seam(g,87.265,94.33,openings,'courtmetal','rainpane',width=.36,flush=.064)
    for x in [9.56,21.81]:
     l=x-1.716;r=x+1.716;low=87.121
     g.block(l,r,low,low+.12,.01,1.057,'patent')
     for h in [g.sub(l,r,1.026),Wall(roof,g.at(l,.015),g.at(l,1.021)),Wall(roof,g.at(r,1.021),g.at(r,.01))]:
      seam(h,87.229,94.211,[(.175,h.L-.142,z,z+2.167,max(1,round(h.L/1.43)))for z in [87.515,90.902]],'courtmetal','rainpane',width=.53)
     g.block(l,r,94.102,94.29,.012,1.076,'lead')
     for y in [87.3,90.69]:g.block(l,r,y,y+.056,.95,1.098,'zinc')
   else:
    f.block(0,L,69.226,94.34,-.35,-.01,'whinstone')
  # Sloped slate gable with ridge running into the rear court
  ridge_plan=Polygon([lerp(A,D,.013),lerp(B,C,.013),lerp(C,B,.012),lerp(D,A,.012)])
  pitched(roof,ridge_plan,94.256,4.147,B,C,ma='tiles',hip=0,side='soot',rich=2,overhang=.037)
  # Patch the surviving skew where the adjoining lower return met the gable.
  seamwall=m.wall((-5.896,242.64),A)
  seamwall.block(0,seamwall.L,70.01,87.16,-.41,.01,'grime',.75,.326)
  stack(roof.wall(A,B),L*.0+1.575,-11.718,94.19,97.113,1.53,.731,4,'brown',1)

def infill(out,path):
 A=(2.81,242.65);B=(9.942,242.55);C=(14.366,242.53)
 D=(14.22,270.058);E=(9.36,270.65);F=(2.93,270.55)
 profile=[A,B,C,D,E,F]
 with out.begin(path,'Roxburgh  ·  sandstone shell') as m,out.begin(path,'Roxburgh  ·  frames and terraces',.004) as j,out.begin(path,'Contemporary volumes  ·  standing seams') as metal:
  for i,(a,b) in enumerate(zip(profile,profile[1:]+profile[:1])):
   f=m.wall(a,b);t=f.swap(j);v=f.swap(metal);L=f.L
   if i==5:
    f.block(0,L,78.85,94.663,-.244,-.082,'patent')
    continue
   z0=[70.542,70.216,71.453,79.24,79.29][i]
   base=lambda x:grade(*f.at(x,.62))
   high=[88.89,93.331,87.182,87.55,86.858][i]
   heads=[];holes=[]
   if i in (0,1):
    xs=seq(1.026,L-1.773,2) if not i else [.73,L-1.483]
    for z in ([76.814,80.045,82.119,85.323] if i==0 else [80.862,83.835,86.184,88.291,91.19]):
     for x in xs:
      height=1.628 if i==1 and z>88 else 2.311 if z>85 and not i else 1.798 if z<82 else 1.923
      p=Light(x,z,1.014 if not i else 1.062,height,3,1,'whiting' if z>85 else 'sash','slab',trim='dress' if z<85 else 'dressdark',lit=.0 if z>88 else .044)
      heads.append(p)
   if i==2:
    for z in [76.767,80.26,83.687]:
     for x in seq(1.65,L-1.35,7):
      if base(x)<z-.571:heads.append(Light(x,z,.947,1.84,2,1,'sash','slab',trim='dressdark'))
    for x in [2.47,13.172,25.841]:castpipe(t,x,base(x)+.118,high,.137)
   if i==3:
    for z in [80.788,83.978]:
     for x in [1.25,L-1.18]:heads.append(Light(x,z,1.032,1.746,3,1,'sash','slim',trim='dressdark'))
    balcony(t,.338,L-.259,83.732,.784,1.039,'iron',0)
   if i==4:
    z=base(L*.5)+.137
    l=1.672;r=4.85;head=z+3.41
    holes.append(box(l,z-.126,r,head))
    framed_glass(t,l,r,z,head,3,'graphite','glazing',-.136,True,split=[z+2.413])
    t.block(l-.28,r+.28,z-.66,z+.076,-.242,.624,'kerb')
    t.block(l-.34,r+.34,z-.811,z-.107,-.242,.973,'kerb')
    t.block(l-.466,r+.466,z+2.713,z+2.854,-.02,1.248,'patent')
    t.sign('R O X B U R G H    C O U R T',L/2,1.261,z+2.783,2.54,.094,'gold',font='light',extrude=.004)
    for x in [1.25,5.27]:lamp(t,x,z+2.351,.47,scale=.797,power=20)
    for x in [1.313,4.995]:heads.append(Light(x,84.628,1.23,1.747,2,style='slim'))
   holes.extend(v.poly() for v in heads)
   for p in heads:sash(t,p,0 if i==2 else 1)
   coursing(f,z0,high,holes,'buff' if i==0 else 'smoke','ashlar' if i==0 else 'rustic',1.079 if i==0 else .872,baseZ=81.305 if i>=3 else 74.086,sills=[high-.062,85.173,88.271],rich=2 if i<2 else 1,dye=clad.rose if i==0 else clad.darkbay if i==1 else None)
   mould(t,0,L,high-.17,.75,'dressdark')
   if i==0:
    clad.rox_wing(v,high)
    clad.recesses(t)
   elif i==1:
    clad.rox_connect(v)
   elif i==2:
    clad.panels(v,high,95.173,[(x-.514,x+.514,z,z+1.84,1,'blind') for z in [88.31,91.782] for x in seq(1.42,L-2.87,6)],spacing=.674)
    v.block(0,4.113,95.127,96.386,-.276,.01,'clad_anthracite')
   elif i==3:
    seam(v,high,95.163,[(.647,L-.571,z,z+2.233,3) for z in [88.432,91.83]],'slateblue','rainpane')
   else:
    seam(v,high,96.627,[(.55,L-.452,z,z+2.527,4) for z in [87.117,90.29,93.451]],'courtmetal','rainpane',.534,rails=False)
    for z in [87.015,90.17,93.32]:
     balcony(t,.462,L-.352,z,1.085,1.071,'graphite',0,'graphite',False)
  metal.solid(Polygon([A,B,E,F]),95.96,96.246,'patent')
  metal.solid(Polygon([B,C,lerp(C,D,.151),lerp(B,E,.146)]),96.274,96.405,'clad_anthracite')
  metal.solid(Polygon([lerp(B,E,.14),lerp(C,D,.148),D,E]),94.96,95.174,'patent')
  metal.solid(Polygon([(2.91,252.134),(15.21,252.134),D,E,F]),94.61,96.65,'patent',top='zinc')
  metal.solid(Polygon(profile).buffer(-.29),85.968,86.08,'dark')
  metal.solid(Polygon(profile).buffer(-.29),79.004,79.152,'dark')
  # Additional accommodation returning over the southern corner.
  boxplan=[(8.325,270.136),(14.226,269.998),(13.558,274.881),(8.059,274.638)]
  for index,(a,b) in enumerate(zip(boxplan,boxplan[1:]+boxplan[:1])):
   if not index:continue
   f=metal.wall(a,b)
   seam(f,80.026,96.644,[(.838,f.L-1.021,z,z+2.19,2) for z in [81.222,84.72,88.337,91.751]],'slateblue' if index!=3 else 'clay','rainpane',.661,rails=index==2)
  metal.solid(Polygon(boxplan),96.52,96.715,'lead')
def roxburgh(out):
 path=out.group('06 / The closes / Warriston’s Close · north wing','Retained old masonry and recent metal additions, reconstructed with changes of level from north to south.',OSM='288813516 · south')
 historic_north(out,path,[(-5.569,242.7),(2.81,242.65),(2.93,270.55),(-5.584,270.08)])
 infill(out,path)
