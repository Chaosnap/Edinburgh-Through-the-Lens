"""The gallery block and the two ends of Craig's Close.
The gables, canted oriel and corbelled corner are set from the designations,
the street alignments from the individual mapped tenement footprints.
"""
from lowerodd import *
from turning import Curve,square_transfer
from shapely.geometry import Point
from math import atan2
def pitch_back(m,t,pts,head,floor,rise,voids=(),light=False):
 # Each lot returns in full, including the ashlar stair well and cross stacks.
 # Side windows are reserved for the closes and for exposed ends.
 a,b,*rest=pts
 for i,(p,q)in enumerate(zip(pts[1:],pts[2:]+[pts[0]])):
  f=m.wall(p,q);L=f.L
  if L<.071:continue
  windows=[];g=f.swap(t)
  if L>3.353 and (i not in (0,len(pts)-2) or light):
   for x in seq(1.384,L-1.266,max(1,round((L-2.65)/3.127))):
    for z in np.arange(floor-2.576,head-2.24,3.218):
     v=Light(x,z,.947,1.611,2,1,'sash','slim',trim='dressdark')
     windows.append(v.poly());sash(g,v,-1)
   if L>5.37:castpipe(g,.556,floor-4.229,head+.091,.162,.053,'iron',0,0)
  coursing(f,floor-6.548,head,windows,'rubble',tone=.81,rich=-1)
  g.block(-.037,L+.027,head-.189,head+.027,-.152,.184,'smoke')
 poly=Polygon(pts)
 if not poly.is_valid:poly=poly.buffer(0)
 m.solid(poly.buffer(-.114,join_style=2),floor+3.89,floor+3.997,'room')
 pitched(t,poly,head-.022,rise,a,b,.045,'tiles','rubble',.846,1,.081,notches=unary_union(voids)if voids else None)
def tenancy_bay(f,base,trim,i,a,b,txt,paint,goods,number='',pos=.5,font='roman',panes=1,canopy=False,r=0,colour='pub_ticket',fascia='',lights=1):
 opt=Store(txt,paint,goods,number,font,colour,pos,1,panes,False,.542,lights,.311,fascia,.792,.522,canopy,2.823 if not r else 3.826,.917)
 tenancy(f,a+.025,b-.038,base,trim,opt,i,r)
 return box(a+.103,base-.557,b-.123,trim-.167)
def slip_stones(f,head,raw,xs,r=0,scale=.713,base=66.21,tone=1,pipes=(),mat='stug',cap=True):
 # Painted rendering stops at the architrave of the shops.
 coursing(f,base-2.242,head,raw,mat if r>=0 else 'ashlar','sneck',tone,baseZ=base,sills=xs,pipes=pipes,exposure=1.34,rich=r)
 for k,z in enumerate(xs):mould(f,-.049,f.L+.051,z,scale*(1.339 if not k else 1),'dressdark'if k%2 else'dress',.064)
 for x in pipes:castpipe(f,x,grade(*f.at(x,.131))+.135,head+.073,.159,.046,'iron',0,1)
 if cap:
  mould(f,-.071,f.L+.082,head-.313,.762,'dressdark',.073)
  gutter(f,head+.044,-.013,f.L+.011,.22)
def bay_window(f,c,z,top,reach=.84,wide=2.,count=1):
 R=wide*.5
 # A three-light canted oriel and its stepped stone funnel.
 pts=[(c-R,-.178),(c+R,-.178),(c+R,.144),(c+R*.578,reach),(c-R*.578,reach),(c-R,.144)]
 for n in range(6):
  u=.421+.098*n
  poly=Polygon([f.at(c+(x-c)*u,d*u)for x,d in pts])
  f.m.solid(poly,z-.687+n*.113,z-.572+n*.113,'dressdark',.881+.043*cos(n*4),.21)
 # Sloping cheeks support the projecting square bay.
 # Viewed from the pavement a left-to-right traversal has depth to the outside.
 edges=pts[2:][::-1]
 for (x,d),(y,e)in zip(edges,edges[1:]):
  s=f.m.wall(f.at(x,d),f.at(y,e));windows=[]
  for j in range(count):
   h=(top-z)/count
   v=Light(s.L*.5,z+j*h+.29,max(.291,s.L-.281),h-.578,1,1,'sash','slim',trim='dress')
   windows.append(v.poly());sash(s,v,0)
  coursing(s,z-.113,top,windows,'dressdark','ashlar',1,rich=0)
  mould(s,-.089,s.L+.086,top-.131,.782,'dress',.092)
 f.m.solid(Polygon([f.at(x,d)for x,d in pts]),top-.031,top+.11,'lead')
def stills(out):
 path=out.group('04 / Cockburn Street / 23–29 · Stills to Craig’s Close','A wallhead stack, two small dormer heads, the bowed shop and the steep corbelled oriel.',HES='LB28575–28577')
 with out.begin(path,'1860  ·  gallery frontage and date stone')as m,out.begin(path,'Ground tenancies',.0038)as s,out.begin(path,'Deep display cases')as i,out.begin(path,'Roof and stonework to gables')as r:
  f=m.wall(G,S2);L=f.L;t=f.swap(s);q=f.swap(r)
  holes=[tenancy_bay(t,67.605,71.466,i,.051,6.669,'Stills    Centre for Photography','pub_navy','none','',.776,'sans',2,False,1,'ivory'),
         tenancy_bay(t,68.106,71.497,i,6.652,L-.041,'Gurkha   Cafe','pub_sea','supper','25',.788,'italic',1,False,1,'ivory')]
  h=f.swap(i).sub(6.673,L-.071)
  for idx,u in enumerate([.882,2.194,3.414]):
   table(h,u,-1.494,68.122,.373,.777,'pub_elm')
   for sign in [-1,1]:seat(h,u+.114,-1.514+.574*sign,68.106,pi*.5*(1+sign),'pub_tavern','pub_crimson','iron')
   lantern(i,h.at(u,-1.484),68.904,.217,'pub_copper','amber',1.795)
   h.block(u-.59,u+.599,70.41,70.505,-3.449,-3.02,'pub_copper')
   h.m.ball(h.pos(u,-3.117,70.414),.063,'amber',8,4)
  # Framed exhibits are loose objects hung from rails. No image plates.
  h=f.swap(i)
  for j,x in enumerate(seq(.991,4.122,3)):
   h.rod((x,-1.987,68.12),(x,-1.987,70.94),.008,'rail',4)
   y=69.32+.166*cos(j*4)
   h.block(x-.495,x+.495,y-.589,y+.591,-2.047,-1.972,'ink')
   h.block(x-.452,x+.453,y-.56,y+.559,-1.981,-1.95,'ivory')
   h.block(x-.343,x+.352,y-.435,y+.436,-1.964,-1.945,['oldtiles','pub_smoke','rust'][j%3])
   h.sign('S T I L L S',x,-1.938,y-.501,.548,.056,'ink',font='sans')
  h.block(.342,6.351,67.6,70.987,-2.47,-2.397,'ivory',.71)
  for x in [1.739,3.539,5.25]:
   out.light(path,'Gallery · suspended lamps',f.pos(x,-.839,70.61),[1.,.849,.71],23,.37)
  for k,x in enumerate([1.947,4.769,8.218,11.229]):
   for j,z in enumerate([72.008,75.54]):
    v=Light(x,z,1.259,2.024,2,1,'sash','tab',trim='dressdark')
    holes.append(v.poly());sash(t,v,0)
   if k>1:
    gable(q,x,77.847,2.172,79.016,2.467,'stone',None,'stug',detail=1)
    carved_roundel(q,x,.164,78.166,.225,'dressdark')
    for d in [-1,1]:
     q.block(x+d*1.058-.154,x+d*1.058+.155,77.404,77.909,-.194,.17,'dressdark')
  head=77.901
  slip_stones(f,head,holes,[71.507,75.398],0,.866,67.485,1.077,(.249,6.574,L-.167))
  gable(q,3.313,head-.079,6.559,82.687,5.754,'crow',None,'stug')
  t.block(2.84,3.79,76.032,76.974,-.062,.159,'dressdark')
  t.sign('1860',3.33,.169,76.53,.711,.249,'dress',font='carved',extrude=.019)
  mould(t,1.18,5.526,77.685,.771,'dress',.141)
  q.block(6.239,6.901,77.618,79.688,-.612,.156,'ashlar')
  q.sign('PK',6.569,.167,79.154,.571,.263,'dress',font='carved')
  mould(q,6.115,6.976,79.368,.667,'dress',.152)
  pitch_back(m,r,[G,S2,(-69.023,217.793),(-56.473,215.698)],head,67.642,5.251)
  for x in [.54,6.572,12.162]:stack(q,x,-5.016,81.66,84.847+cos(x*2.417),1.342,.77,3,'smoke',0)
  f=m.wall(S2,S3);L=f.L;t=f.swap(s);q=f.swap(r)
  holes=[tenancy_bay(t,68.599,72.229,i,.039,L-.034,'W. ARMSTRONG & SON','pub_crimson','garment','29',.174,'roman',3,False,1,'pub_ink','pub_ivory',2)]
  for x,label in [(2.361,'Vintage'),(3.741,'Clothing'),(5.029,'Emporium')]:
   t.block(x-.574,x+.585,71.266,71.632,.034,.051,'pub_ticket');t.sign(label,x,.064,71.452,1.027,.116,'pub_ink',font='roman')
  for x in [1.558,L-1.569]:
   v=Light(x,72.715,1.309,2.241,1,1,'sash','tab',.272)
   holes.append(v.poly());sash(t,v,1)
  hole=box(L*.5-.911,76.009,L*.5+.929,78.257);holes.append(hole)
  bay_window(t,L*.5,75.963,78.518,1.006,2.895)
  head=79.339
  slip_stones(f,head,holes,[72.273,75.727,78.727],0,.859,68.539,.924,(.175,L-.213))
  gable(q,L*.5,head-.067,L,83.889,4.773,'stone',Light(L*.5,79.765,1.16,1.69,1,1,'sash','slim'),'stone')
  pitch_back(m,r,[S2,S3,(-74.829,218.77),(-69.023,217.793)],head,68.594,4.119,[recess(q,L*.5,1.168,1.55)],True)
  stack(q,L*.5,-.262,83.055,84.684,.959,.664,2,'grime',0)
  stack(q,L-.574,-4.501,81.125,85.063,1.361,.756,4,'smoke',0)
  streetname(t,L-.814,72.486,'CRAIG’S CLOSE',1.45,.184)
def bartizan(f,x,d,r,z,top,count=2,pavilion=True):
 p=f.at(x,d);m=f.m
 for n in range(7):
  u=.298+.118*n
  m.cyl(p,z-1.024+n*.149,z-.868+n*.149,r*u,'dressdark'if n%2 else 'dress',18,.956-.073*sin(n*3.622),.217,r2=r*(u+.043))
 c=Curve(m,p,r,f.angle-pi,f.angle+pi)
 heights=[z+.419+(top-z)*k/count for k in range(count)]
 windows=[]
 for k in [0,1,2]:
  u=r*(pi*.5+1.173*(k-1))
  v=c.tangent(u,-.018)
  for y in heights:
   l=Light(u,y,.693 if r<1 else .813,(top-z)/count-1.062,1,1,'sash','slim',trim='dressdark')
   windows.append(l.poly());sash(v,l,0)
 coursing(c,z-.001,top-.077,windows,'ashlar','sneck',1,rich=-1)
 for y in [*heights,top-.157]:
  m.cyl(p,y-.224,y-.113,r+.111,'grime',20,.898,.156)
  m.cyl(p,y-.124,y-.034,r+.079,'dress',20,.813,.212)
 square_transfer(m,c,top-.159,r,.685,n=5)
 if pavilion:
  a=top+.492
  for k in range(4):
   w=Wall(m,xyplus(p,f.angle-pi*.75+k*pi*.5,r*1.414),xyplus(p,f.angle-pi*.25+k*pi*.5,r*1.414))
   l=Light(w.L*.5,a+.228,w.L*.435,1.502,1,1,'sash','slim')
   coursing(w,a,a+2.068,[l.poly()],'ashlar',rich=-1);sash(w,l,0)
   mould(w,-.123,w.L+.129,a+1.939,.788,'dress',.059)
  # Four slopes meet at a straight finial, the square pavilion stands clear.
  roofcone(m,p,a+2.061,a+5.112,r*1.534,4,f.angle+pi*.25,'tiles',True)
  finial(m,p,a+5.076,.727,'lead')
 else:
  g=f.sub(x-r,x+r,d+r)
  gable(g,r,top+2.165,r*2+.034,top+3.388,3.132,'stone',Light(r,top+.738,.931,1.3,1,1,'sash','slim'),'stone',lower=1.684)
def plan_corner(out):
 path=out.group('04 / Cockburn Street / 18–24 · At the foot of Craig’s Close','Two drums stepping out of the wall at different heights. Stone corbels return to square caphouses.',HES='LB30087–30088')
 with out.begin(path,'Stone, two bartizans and exposed west return')as m,out.begin(path,'Moulded windows',.004)as s,out.begin(path,'Rising steps in the shops')as i,out.begin(path,'Slaters and skews')as r:
  f=m.wall(N2,N1);L=f.L;t=f.swap(s);q=f.swap(r)
  head=80.751
  holes=[tenancy_bay(t,68.915,73.353,i,.094,L-.117,'P  L  A  N','pub_oat','cloth','18',.552,'sans',1,False,0,'pub_dark','',0)]
  for k,x in enumerate([1.087,3.386,5.281]):
   for j,z in enumerate([73.967,77.381]):
    if k==0 and j:continue
    v=Light(x,z,1.102,2.059,2 if not j else 1,1,'sash','tab',trim='dress')
    holes.append(v.poly());sash(t,v,0)
  slip_stones(f,head,holes,[73.36,77.165],0,.81,68.816,1.137,(2.184,6.625))
  t.block(3.937,4.681,77.498,78.339,.001,.139,'dressdark')
  t.sign('18',4.314,.164,77.863,.533,.252,'dress',font='carved',extrude=.019)
  bartizan(q,1.112,-.261,.919,77.061,head,1,False)
  bartizan(q,L-.827,-.479,1.816,73.671,head,2)
  gable(q,4.365,head+.16,4.913,84.578,4.336,'crow',Light(4.365,head+.461,1.791,1.588,1,2,'sash','slim'),'stug',lower=.262)
  p0=(-75.31,253.33);p1=(-67.02,254.942)
  pitch_back(m,r,[N2,N1,p1,p0],head,68.791,4.059,[recess(q,4.327,2.048,2.025)],True)
  stack(q,L-1.921,-6.692,82.466,87.451,1.661,.821,4,'smoke',0)
  # The party line under the large drum is thicker than the narrower wall above.
  g=m.wall(f.at(L+.011,.011),f.at(L+.011,-3.664))
  coursing(g,66.61,73.652,[],'grime','base',.834,baseZ=68.574,rich=0)
  g.block(3.56,3.775,66.61,73.609,-.6,.017,'dressdark')
  mould(g,-.016,3.652,73.451,.851,'dressdark',.063)
  streetname(g,1.253,71.689,'CRAIG’S CLOSE',1.488,.131)
  f=m.wall(N3,N2);L=f.L;t=f.swap(s);q=f.swap(r)
  holes=[tenancy_bay(t,69.684,73.418,i,.091,L-.074,'THE  EDINBURGH  PRESS  CLUB','pub_jade','cafe','',.763,'narrow',2,False,0,'pub_gilt','',1)]
  head=80.844
  cuts=[]
  for k,x in enumerate([1.371,L*.5,L-1.361]):
   for j,z in enumerate([74.027,77.513]):
    v=Light(x,z,1.261 if k!=1 else 2.152,2.098,1,2 if k==1 else 1,'sash','slim',trim='dressdark')
    holes.append(v.poly());sash(t,v,0)
   w=1.777 if k!=1 else 2.68
   dormer(q,x,head-.089,w,2.663 if k!=1 else 3.736,'stug','stone',2 if k==1 else 1,3.811,1)
   cuts.append(recess(q,x,w-.291,1.355))
  slip_stones(f,head,holes,[73.423,77.361],0,.816,69.661,.961,(.163,L-.163))
  tooth(t,.024,L-.015,head-.572,21,'smoke',.204,.342,.026,1)
  pitch_back(m,r,[N3,N2,p0,(-83.63,253.952)],head,69.718,3.627,cuts)
  stack(q,1.267,-4.116,82.915,86.663,1.06,.824,3,'smoke',0)
def inn(out):
 path=out.group('04 / Cockburn Street / 26–30 · The Inn Place','Twin gables, wide pointed hood mouldings above the upper pairs and a pierced balustrade over the former shop.')
 with out.begin(path,'Stone front')as m,out.begin(path,'Hood moulds and lintels')as j,out.begin(path,'Ground floor')as i,out.begin(path,'Two stepped dormer gables')as r:
  f=m.wall(N4,N3);L=f.L;t=f.swap(j);q=f.swap(r)
  head=85.611
  holes=[]
  cuts=[]
  for k in range(2):
   l=k*L*.5;h=l+L*.5;x=(l+h)*.5
   holes.append(tenancy_bay(t,70.893-.522*k,74.173,i,l+.15,h-.104,'THE  INN  PLACE','pub_smoke','none','',.254,'roman',3,False,0,'pub_ticket','',0))
   for y in [74.612,78.019,82.03]:
    for u in [x-1.529,x+1.532]:
     v=Light(u,y,1.396,2.034 if y<78 else 2.641,1,1,'sash','slim',.236 if y>=78 else 0.,'dress')
     holes.append(v.poly());sash(t,v,0)
   gable(q,x,head-.083,h-l+.094,90.711,4.931,'crow',Light(x,head+.417,1.319,2.107,1,1,'sash','tab',rise=.214),'stug')
   cuts.append(recess(q,x,1.631,2.679))
   for side in [-1,1]:
    line=[(x+side*2.964*(1-v**1.75),head+.1+v*3.585)for v in seq(0.,1.,15)]
    q.tube(line,.114,.152,'dress',7)
    q.tube([(a,b+.168)for a,b in line],.113,.078,'dressdark',6)
   for u in [l+.268,x,h-.268]:
    t.block(u-.156,u+.157,73.995,74.736,-.128,.428,'dressdark')
    t.block(u-.206,u+.207,74.602,74.754,-.136,.467,'dress')
   t.block(l,h,74.442,74.578,-.143,.393,'dress')
   for u in seq(l+.514,h-.534,14):
    t.tube(ngon(u,74.236,.173,9),.257,.064,'grime',5,closed=True)
   u=h-.111
   t.block(u-.198,u+.194,74.282,86.574,-.171,.183,'dressdark',1.144,.257)
   finial(j,t.at(u,-.051),86.433,1.189,'dressdark',8)
  slip_stones(f,head,holes,[73.911,77.381,81.601,85.327],0,.899,70.491,1.146,(.135,L-.144),'stone')
  t.block(.314,L-.255,77.041,77.876,-.066,.242,'grime')
  t.sign('T H E    I N N    P L A C E',L*.501,.261,77.419,L*.702,.442,'pub_gilt',font='roman',extrude=.033)
  pitch_back(m,r,[N4,N3,(-83.637,253.953),(-83.205,259.684),(-96.417,260.852)],head,70.66,5.068,cuts,True)
  stack(q,L*.5,-.552,88.262,91.64,1.025,.969,2,'smoke',0)
  for u in [.423,L*.5,L-.659]:
   stack(q,u,-5.459,87.305,93.075+sin(1.773*u),1.438,.926,4,'smoke',0)
def outer_angles(out):
 path=out.group('04 / Cockburn Street / 29a–39 · Two corners','Curved bay at each close, linked by an oblique street wall. The circular corner turns to a gabled upper floor.',HES='LB30079–30080')
 with out.begin(path,'Curved end tenements')as m,out.begin(path,'Dormers, shops and painted sash')as j,out.begin(path,'Behind the shop windows')as i,out.begin(path,'Shallow slate pitches')as r:
  for k,(a,b,back)in enumerate([(S4,S5,[(-87.787,220.442),(-76.682,217.71)]),(S5,S6,[(-99.515,223.116),(-87.787,220.442)])]):
   f=m.wall(a,b);L=f.L;t=f.swap(j);q=f.swap(r)
   head=81.793+k*1.225;h=73.311+k*.931
   cuts=[];holes=[]
   for l,u,brand,wood,merch,align in ([(0,L*.56,'COOKIE','pub_smoke','cloth',.208),(L*.56,L,'M Y S A','pub_green','none',.686)] if not k else [(0,L*.462,'THE  CLOSE','pub_toffee','none',.69),(L*.462,L,'EDEN','pub_jade','gifts',.34)]):
    base=grade(*f.at(l+align*(u-l),.147))+.185
    holes.append(tenancy_bay(t,base,h,i,l+.059,u-.061,brand,wood,merch,'',align,'roman',2,False,0))
   if not k:
    bartizan(q,1.247,-.369,1.665,h+.249,head-.031,2,False)
    mould(t,.562,L-.014,head-.147,.814,'dress',.053)
    for x in [4.15,L-1.659]:
     dormer(q,x,head-.449,1.762,2.77,'stug','stone',1,3.874,0)
     cuts.append(recess(q,x,1.305,1.646))
    xs=[3.998,6.355,L-1.234]
   else:
    for x in [L*.25,L*.745]:
     gable(q,x,head-.206,L*.495,head+4.081,4.768,'crow',Light(x,head+.388,1.174,1.759,1,1,'sash','slim'),'stug',lower=.044)
     cuts.append(recess(q,x,1.453,1.888))
    xs=[1.669,L*.408,L*.618,L-1.79]
    t.block(L*.5-.402,L*.5+.398,head-3.824,head-3.22,-.052,.11,'dressdark')
    t.sign('1861',L*.5,.126,head-3.536,.623,.195,'dress',font='carved')
   for x in xs:
    for z in [h+.713,h+4.615]:
     v=Light(x,z,1.302,2.302,2,1,'sash','tab',0,'dressdark')
     holes.append(v.poly());sash(t,v,0)
   slip_stones(f,head,holes,[h,h+4.424],0,.888,h-4.053,1.04-.187*k,(.217,L-.266))
   pitch_back(m,r,[a,b]+back,head,h-3.998,4.526,cuts,True)
   for x in [.61,L-.638]:stack(q,x,-5.017,head+2.692,head+5.968,1.236,.756,4,'smoke',0)
   if not k:
    floral(j,f.at(3.061,.506),h-.547,.312,'pub_ivy','pub_rose',18)
    bracket(t,3.092,h-.127,.66,.638,'rail',True)
    streetname(t,1.158,h-.063,'CRAIG’S CLOSE',1.449,.28)
