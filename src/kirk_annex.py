"""The peripheral rooms of 1883 and 1891, north doors, the south
transept entrance and the lantern oriel on the west return of Moray Aisle.
Locations are tied to the survey, including the chamfered shop doorway.
"""
from kirk_aisles import *
from kirk_shrine import oak,foliage,garment,TR,CR
from shapely.geometry import LineString

def flat(m,shape,z,step=.581,shade=.81,turn=False):
 # Rolls run from the wall to each skew. Flashed edges and dark soffit.
 P=site(shape)
 m.solid(P.buffer(-.155,join_style=2),z-.331,z-.019,RC,shade,.203)
 s=Polygon(shape).buffer(-.143,join_style=2)
 m.surface(site(s.exterior.coords[:-1]),z,RC,shade,.267)
 l,a,r,b=s.bounds
 E=LineString(s.exterior.coords)
 for p,q in zip(E.coords,E.coords[1:]):
  m.rod((*xy(*p),z+.023),(*xy(*q),z+.023),.054,'lead',6,.792,.251)
 if turn:
  strips=[LineString([(l-1,v),(r+1,v)])for v in seq(a,b,max(1,round((b-a)/step)))[1:-1]]
 else:
  strips=[LineString([(u,a-1),(u,b+1)])for u in seq(l,r,max(1,round((r-l)/step)))[1:-1]]
 for line in strips:
  cut=s.intersection(line)
  if cut.is_empty or cut.geom_type!='LineString':continue
  p,q=cut.coords[0],cut.coords[-1]
  m.rod((*xy(*p),z+.021),(*xy(*q),z+.021),.037,'lead',6,.947,.213)

def low_course(f,l,r,z,y):
 if r<=l+.021:return
 w=r-l;N=max(1,round(w*1.109));R=rng('annex footing',l,r,z,f.b)
 Z=seq(z-.621,y-.172,max(2,round((y-z+.432)/.418)))
 for k,(a,b)in enumerate(zip(Z,Z[1:])):
  L=seq(l,r,N+k%2)
  for u,v in zip(L,L[1:]):
   ma=R.choice([DAMP,DAMP,DAMP,PIER,DAMP,DAMP,PIER,DAMP])
   f.block(u+.004,v-.004,a+.004,b-.004,-.254,.089+R.uniform(-.002,.006),ma,R.uniform(.778,1.038),R.uniform(.138,.324))
 f.section(l,r,[(-.133,y-.193),(.107,y-.193),(.137,y-.133),(.129,y-.081),(.054,y-.073),(.006,y+.034),(-.101,y+.034)],DK,.89,.203)
 f.section(l,r,[(-.116,z+.192),(.165,z+.192),(.169,z+.264),(.091,z+.299),(-.129,z+.299)],SM,.854,.353)

def surround(f,x,z,w,Z,r,D,scale=.84,ma=DK,layers=2):
 # Receding orders around a pointed opening. The shaft capitals line up with
 # the impost of the enclosing arch, independent of the width of its doorway.
 y=Z-r
 for j in range(layers):
  c=.165*scale*j
  radius=w*.5+c
  drop=r+c
  d=D+c*.876
  path=spring(x,y,radius,drop,15)
  voussoirs(f,path,inflate_path(path,.198*scale),ma,d-.01,D-.387,.964,.027)
  arch_trim(f,path,.161*scale,d+.038,.239,ma,.941,3 if layers>=3 else 1)
  f.tube(inflate_path(path,.176*scale),d+.036,.031*scale,TR,7,.917,.192)
  for sign in (-1,1):
   u=x+sign*(radius+.044*scale)
   p=f.at(u,d-.019)
   f.block(u-.121*scale,u+.121*scale,z-.287,y+.014,D-.396,d-.04,ma,.974,.203)
   profile=[(-.063,.131),(.141,.129),(.166,.133),(.178,.107),(.236,.078),(.26,.066),(y-z-.236,.061),(y-z-.209,.085),(y-z-.161,.08),(y-z-.113,.117),(y-z-.065,.129),(y-z-.041,.112),(y-z,.114)]
   f.m.lathe(p,[(z+a,t*scale)for a,t in profile],ma,9,.964,.16)
   if scale>=.76:foliage(f,u,y-.144,d+.096,.067,DR,.967,6)
 d=D+.165*scale*layers
 hood=inflate_path(spring(x,y,radius,drop,15),.219*scale)
 roc(f,hood,.112*scale,d-.036,SM,1.017,.294,False,1)
 for u,v in [hood[0],hood[-1]]:
  f.block(u-.063,u+.067,v-.069,v+.059,-.115,d-.016,SM,.869,.238)
  f.m.ball(f.pos(u,d-.015,v-.071),.064*scale,DK,8,5,.897,.187)

def leaf(f,x,z,w,h,r,depth=-.221,pair=False,ma='oak',s=.756):
 # Set square oak leaves in a stone point, enclose the tympanum with
 # bevelled diagonal quarries. Smaller entrances have a single ring handle.
 y=h-r
 shape=head(x,z-.09,w+.031,h+.046,r)
 f.poly(shape,depth-.354,depth-.203,'blackroom')
 d=depth
 if pair:
  for sign in (-1,1):
   a=x+sign*w*.234
   oak(f,a,z,w*.454,y-z-.089,d,6,0,ma,sign)
  f.block(x-.032,x+.032,z,y-.041,d-.174,d+.061,'rail',.892,.129)
 else:oak(f,x,z,w*.914,y-z-.104,d,8,0,ma)
 f.windowframe(x,z-.021,w+.031,y-z+.006,.078,d-.282,d+.054,'casing',.942,.218)
 p=shape.intersection(box(x-w,y-.051,x+w,h+.046))
 f.poly(p,d-.184,d-.026,'glazing',.881,.182)
 for sign in (-1,1):
  n=max(2,int(w/.187))
  for a in seq(x-w,x+w,n*2):
   line=LineString([(a,y),(a+sign*(r+.056)*.846,h+.056)])
   seg=p.intersection(line)
   if seg.is_empty or seg.geom_type!='LineString'or seg.length<.019:continue
   a,b=seg.coords[0],seg.coords[-1]
   f.rod((a[0],d-.004,a[1]),(b[0],d-.004,b[1]),.011,'iron',5)
 f.tube(spring(x,y,w*.476,r-.019,10),d,.031,'rail',7)
 cusp(f,x,y-.013,w*.933,r*.869,d+.043,.082,'rail',detail=0)
 f.block(x-w*.56,x+w*.56,z-.223,z+.009,d-.288,.322,'wornedge',.953,.234)

def stair(f,x,z,width,length,num,d=.633,guards='sides',walls=False,z0=None,stone='step',cap='wornedge',metal='railblack',abut=0.):
 # First landing at the threshold, descending toward the square. The top
 # handrail runs on genuine balusters fixed to nosings.
 if z0 is None:z0=foot(f.at(x,length+.023))
 l=x-width/2;r=x+width/2
 start=-.553
 H=(z-z0)/num
 step=(length-d)/num
 f.block(l,r,z0-.251,z-.117,start,d+.007,stone,.881,.274)
 for a,b in zip(seq(l,r,4),seq(l,r,4)[1:]):
  f.block(a+.004,b-.004,z-.119,z,start,d+.008,cap,.931,.156)
 for i in range(num):
  v=d+i*step;h=z-H*(i+1)
  f.block(l,r,z0-.434,h,v-.046,v+step+.029,stone,.891+.051*sin(i*1.57),.294)
  f.block(l-.014,r+.014,h-.053,h+.004,v+step-.048,v+step+.045,cap,.917+.069*cos(i),.182)
 if walls:
  for side in (-1,1):
   u=x+side*(width/2+.123)
   limit=length-abut if side>0 else length
   low=z0+(z-z0)*(length-limit)/(length-d)
   g=f.m.wall(f.at(u,-.216),f.at(u,limit+.222))
   g.extrusion([(0,z0-.276),(g.L,z0-.276),(g.L,low+.21),(d+.169,z+.11),(0,z+.12)],-.145,.145,stone,.985,.249)
   g.beam((0,z+.13),(d+.171,z+.132),-.171,.171,.119,cap,.928,.214)
   g.beam((d+.151,z+.125),(g.L+.039,low+.227),-.177,.177,.118,cap,.949,.208)
 if guards:
  sides=[x]if guards=='centre'else[l+.146,r-.146]
  if guards=='all':sides.append(x)
  for u in sides:
   limit=length-abut if u>x else length
   low=z0+(z-z0)*(length-limit)/(length-d)
   P=[(u,d-.287,z+.921),(u,d+.006,z+.921),(u,limit-.079,low+.934),(u,limit+.079,low+.925)]
   f.m.pipe([f.pos(*p)for p in P],.029,metal,8,.846,.139)
   for v in seq(.025,.975,max(1,round((length-d)/1.25))):
    a=lerp(P[1],P[2],v)
    f.rod((u,a[1],a[2]-1.149),a,.025,metal,7)
    f.m.cyl(f.at(u,a[1]),a[2]-.107,a[2]-.071,.039,'rail',7)

def annex(f,g,z0,upper,wins=(),door=None,pipes=(),height=None,ma=AS,weather=1.,decor=False):
 L=f.L;holes=[v.poly()for v in wins]
 if door:
  x,z,w,h,r,pair=door
  holes.append(head(x,z-.145,w,h,r))
 low=height if height is not None else min([v.z for v in wins]+[z0+1.729])-.252
 skin_courses(f,z0-.713,upper-.104,holes,ma,'ashlar',1.099,baseZ=z0,sills=[low,upper-.668],pipes=pipes,exposure=weather,rich=1,bond=.353)
 if door:
  low_course(g,0,x-w/2-.083,z0,low)
  low_course(g,x+w/2+.083,L,z0,low)
  leaf(g,x,z,w,h,r,-.213,pair,'oak',.772)
  surround(g,x,z,w-.081,h-.059,r,-.008,.768,DK,2)
 else:low_course(g,0,L,z0,low)
 for v in wins:v.model(g)
 for u in pipes:castpipe(g,u,foot(g.at(u,.249))+.063,upper-.622,.229,.063,'graphite',.141,2)
 string(g,-.006,L+.009,upper,None,int(decor),False,DK)
 g.beam((0,upper-.652),(L,upper-.652),-.464,.163,.081,SM,.859,.266)
 g.beam((0,upper-.709),(L,upper-.709),-.456,.179,.066,SM,.923,.279)

def short_pier(f,x,top,z,w=.742,d=.554,fin=1.844):
 b=-.413
 split_z(f,x,z-.693,z+1.839,w+.096,b,d+.161,'stug',.269,3,.406)
 plinth(f,x,(d+b)/2+.033,z+1.748,w+.126,d-b+.212,.294,DK,.841,.298)
 split_z(f,x,z+1.963,top-.164,w,b,d,AS,.225,7,.349)
 plinth(f,x,(d+b)/2,top-.314,w*1.026,d-b+.059,.39,DK,.893,.263)
 if fin:
  a=(d+b)/2
  split_z(f,x,top-.019,top+.462,w*.713,a-w*.354,a+w*.354,AS,.238,15)
  panelled(f,x,w*.693,top-.038,top+.526,d-.131,DR,2)
  finial_above(f,x,a,top+.418,w*.788,fin-.41,SM)

def north_rooms(out,path):
 with out.begin(path,'MacGibbon and Ross  ·  old vestry, now the shop')as m,out.begin(path,'Shop  ·  splayed door, sign and rainwater goods',.002)as t:
  shape=[(-19.27,-10.626),(-19.27,-14.38),(-17.93,-15.79),(-10.63,-15.79),(-10.63,-15.98),(-9.72,-15.98),(-9.72,-10.619)]
  flat(m,shape,92.129)
  z0=86.975;Z=92.914
  f=wall(m,shape[0],shape[1]);g=f.swap(t)
  annex(f,g,z0,Z,[Window(2.215,88.764,1.513,91.612,2,'clear',1.119)],pipes=[3.556])
  f=wall(m,shape[1],shape[2]);g=f.swap(t)
  x=f.L*.5
  annex(f,g,z0,Z,door=(x,87.041,1.326,90.364,1.069,False))
  g.block(x-.707,x+.701,90.689,91.317,-.039,.114,'railblack',.925,.166)
  g.windowframe(x,90.694,1.421,.621,.027,.104,.129,'bronzeletter')
  g.sign('CATHEDRAL',x,.139,91.117,1.129,.153,'brass',font='carved',tracking=1.082,extrude=.005)
  g.sign('SHOP',x,.139,90.892,.664,.149,'brass',font='carved',tracking=1.113,extrude=.005)
  f=wall(m,shape[2],(-9.725,-15.79));g=f.swap(t)
  annex(f,g,z0,Z,[Window(2.06,88.692,2.251,91.661,2,'clear',1.478),Window(6.108,88.692,1.837,91.661,2,'clear',1.324)],pipes=[.263,7.282],weather=1.224)
  short_pier(g,4.396,Z,87.033,.839,.365,1.011)
  short_pier(g,7.692,Z-.012,87.083,.835,.205,0)
  # Recessed service hatch with a hinged iron grille near the footing.
  u=5.476
  g.block(u-.34,u+.34,z0+.185,z0+.592,.065,.123,'courtmetal')
  g.windowframe(u,z0+.183,.69,.412,.032,.114,.153,'graphite')
  for k in range(5):g.block(u-.238,u+.21,z0+.227+.064*k,z0+.253+.064*k,.123,.157,'railblack')
 with out.begin(path,'Hay  ·  room west of the north transept')as m,out.begin(path,'Albany  ·  plain lights and offset pinnacles')as t:
  shape=[(9.873,-15.443),(19.193,-15.443),(19.193,-9.072),(9.873,-9.015)]
  flat(m,shape,93.04)
  f=wall(m,shape[0],shape[1]);g=f.swap(t)
  annex(f,g,87.726,93.718,[Window(2.173,89.233,1.719,92.438,2,'flow',1.18),Window(6.321,89.233,2.391,92.438,3,'flow',1.581)],pipes=[.209,8.299],decor=True)
  short_pier(g,3.895,93.706,87.717,.89,.578,2.138)
  short_pier(g,.588,93.706,87.643,1.042,.572,1.278)
  f=wall(m,shape[1],(19.193,-13.82));g=f.swap(t)
  annex(f,g,87.841,93.718)
  g=face(t,g.a,g.angle-pi*.75,.037,1.193)
  short_pier(g,.576,93.788,87.838,1.106,1.387,1.414)
  # Short front returns meet the transept, projecting slightly north of the
  # low roof. Continue the thick ashlar core to the nearest clasping buttress.
  for p,q in [((9.967,-15.99),(9.976,-15.182)),((-9.769,-15.729),(-9.771,-15.979))]:
   b=wall(m,p,q);b.block(0,b.L,86.007,92.576,-.64,.208,'grey',.922,.274)

def south_rooms(out,path):
 with out.begin(path,'Flanking rooms  ·  south of Moray and east of transept')as m,out.begin(path,'Vestries  ·  traceried lights and service doors')as t:
  # The old session room follows the diagonal between two projecting arms.
  shape=[(18.917,19.908),(16.374,22.832),(14.791,23.611),(8.839,23.658),(8.839,20.071)]
  flat(m,shape,92.177)
  f=wall(m,shape[0],shape[1]);g=f.swap(t)
  Y=92.897
  annex(f,g,87.171,Y,[Window(2.821,88.835,1.242,91.416,1,'clear',1.082)],(1.061,87.513,1.244,90.595,.858,False),pipes=[3.665])
  stair(g,1.062,87.513,1.449,.822,2,d=.266,guards=False)
  f=wall(m,shape[1],shape[2]);g=f.swap(t)
  annex(f,g,87.171,Y,[Window(.858,89.032,.851,91.295,1,'clear',.747)])
  f=wall(m,shape[2],shape[3]);g=f.swap(t)
  annex(f,g,87.171,Y,[Window(1.562,88.851,1.904,91.541,2,'flow',1.297),Window(4.123,88.851,1.904,91.541,2,'flow',1.297)],pipes=[.218,5.162],weather=1.271)
  short_pier(g,2.855,Y,87.151,.474,.443,1.446)
  # Hay's south-east room has a small diagonal buttress on the line of the
  # tower pier. Its abutment steps down beside Lorimer's later chapel.
  shape=[(-8.821,20.537),(-8.821,24.044),(-12.982,24.04),(-12.982,23.888),(-19.542,23.886),(-19.526,20.62)]
  flat(m,shape,93.181)
  H=93.774
  f=wall(m,shape[1],shape[2]);g=f.swap(t)
  annex(f,g,87.052,H,[Window(2.026,89.432,1.747,92.286,2,'flow',1.16)],pipes=[],weather=.972)
  f=wall(m,shape[3],shape[4]);g=f.swap(t)
  annex(f,g,86.809,H,[Window(1.368,89.432,1.585,92.286,2,'flow',1.16)],door=(3.293,87.111,1.278,90.246,.936,False),pipes=[.382],weather=1.15)
  stair(g,3.293,87.111,1.385,.65,2,d=.18,guards=False)
  u=1.121
  g.block(u-.172,u+.176,86.661,87.714,.133,.466,'courtmetal')
  g.block(u-.143,u+.148,86.816,87.659,.445,.472,'roughcast')
  g.rod((u+.112,.461,87.19),(u+.112,.479,87.454),.008,'rail',6)
  p=xy(-12.957,24.044);g=face(t,p,ANGLE+pi/2,.066,.836)
  short_pier(g,.417,H+.089,86.931,.738,.689,2.245)
  # A small plank door in the recess behind the corner stair.
  g=wall(t,(-17.453,23.871),(-17.454,25.995))
  g.block(0,g.L,86.432,92.944,-.507,.001,AS,.935,.214)
  g.block(.491,1.663,86.608,89.276,.002,.031,'railblack')
  g.windowframe(1.071,89.311,1.172,.574,.084,-.087,.123,TR)
  g.panel(.556,1.583,89.423,89.766,.047,'kirk_clear',.87,.121,rect(0.,0.,1.027,.343))
  for u in seq(.586,1.572,5)[1:-1]:g.rod((u,.078,89.376),(u,.078,89.868),.014,'rail',6)
  oak(g,1.074,86.858,1.086,2.316,.074,7,0,'umber')
  g.windowframe(1.074,86.827,1.213,2.476,.092,.022,.165,DK)
  g=wall(m,(-17.447,25.997),(-18.743,25.987))
  annex(g,g.swap(t),86.837,92.944,[Window(.518,89.661,.41,91.398,1,'clear',.347)])

def oriel(out,path):
 # The south-west door takes a shorter flight than the broad western portal.
 with out.begin(path,'Moray Aisle  ·  11 stair treads, arch and door')as m,out.begin(path,'Oriel  ·  corbelled octagon and slated cap')as t:
  f=wall(m,(19.738,13.278),(19.726,20.018));g=f.swap(t);x=f.L*.464
  z=89.061
  stair(f,x,z,3.323,3.806,11,.773,guards=False,walls=True)
  clear=head(x,z-.141,1.743,92.388,1.041)
  inset=head(x,z-.329,3.404,93.597,1.473)
  f.poly(inset.difference(clear),-.459,.063,DR,1.024,.128)
  leaf(f,x,z,1.691,92.259,1.038,-.213,False,'umber')
  path0=spring(x,92.026,1.76,1.51,16)
  voussoirs(f,path0,inflate_path(path0,.333),SM,.184,-.193,.948,.061)
  arch_trim(f,path0,.289,.314,.331,SM,.941,3)
  f.tube(inflate_path(path0,.336),.282,.067,SM,6,.874,.327)
  for k in (-1,1):
   u=x+k*1.821
   split_z(f,u,z-.114,92.096,.396,-.193,.316,SM,.176,1,.43)
   f.rod((u,.303,z+.191),(u,.303,91.978),.084,DK,8,.93,.137)
  keys=ogive(x,91.179,1.988,1.256,9)
  roc(f,keys,.106,.169,TR,.933,.216,False,1)
  for side in (-1,1):
   u=x+side*.982
   f.rod((u,.101,z),(u,.101,91.293),.061,TR,8)
  # Facetted projecting lantern on an inverted octagonal pendant.
  p=g.at(x,.114);a=g.angle-pi/2
  t.lathe(p,[(y,r)for y,r in [(93.837,.165),(94.04,.239),(94.142,.236),(94.22,.512),(94.501,.642),(94.712,.919),(94.841,1.011),(95.108,1.045),(95.831,1.048),(95.892,1.137),(96.032,1.117)]],DK,8,.913,.29,a+pi/8)
  for i in [-2,-1,0,1,2]:
   b=a+pi*i/4
   q=face(t,p,b,.965,.792);u=q.L*.5
   panelled(q,u,.677,95.026,95.861,.026,DR,1)
   q.panel(-.03,q.L+.03,95.867,98.421,-.093,'kirk_clear',.86,.143,rect(-.03,0,q.L+.03,2.554))
   for v in [.009,q.L-.008]:
    split_z(q,v,95.936,98.418,.098,-.135,.064,DK,.212,i,.414,.001)
    q.rod((v,.063,96.071),(v,.063,98.411),.032,SM,6)
   curve=ogive(u,97.898,.751,.499,6)
   roc(q,curve,.099,.114,DK,.914,.216,False,1)
   cusp(q,u,97.888,.736,.373,.033,.051,DK,detail=0)
   for y in seq(96.032,97.91,5)[1:]:
    q.rod((.049,-.051,y),(.748,-.051,y),.016,'iron',5)
   for v in (.223,.585):
    q.rod((v,-.051,96.021),(v,-.051,98.044),.014,'iron',5)
   bloom(t,q.pos(.023,.083,98.464),b,.231,SM,.912,.273,1)
  t.lathe(p,[(98.333,.979),(98.477,1.097),(98.621,1.157),(98.742,1.114)],SM,8,.91,.277,a+pi/8)
  n=7
  for j in range(n):
   k=j/n
   t.lathe(p,[(98.592+1.455*k,1.221*(1-k)+.066),(98.592+1.455*k+.249,1.221*(1-k)-.139)],'slate',8,.844+.068*sin(j),.236,a+pi/8)
  for k in range(8):
   v=xyplus(p,a+pi/8+k*pi/4,1.273)
   t.rod((*v,98.594),(*p,100.133),.033,'lead',6,.937,.219)
  crest_finial(t,p,a,100.026,.823,SM,.911,1)

def transepts(out,parent):
 # Both Burn transepts have entrances. The northern one was reworked in the
 # Victorian restoration. Its pair of entrances is marked on the site survey.
 path=out.group(parent+' / Transepts and side rooms','The levels at the side doors are independently tied to the slope of Parliament Close and the High Street.')
 from kirk_north import entry
 entry(out,path)
 p,q,*_=ENDS['south']
 with out.begin(path,'South transept  ·  weathered tympanum and sloping plinth')as m,out.begin(path,'South transept  ·  leaf and high screen',.002)as t:
  f=wall(m,p,q);g=f.swap(t);x=f.L*.5
  z=87.393
  stair(g,x,z,3.586,1.317,3,.539,guards=False)
  outer=head(x,z-.132,4.464,93.27,2.114)
  lower=head(x,z-.155,2.879,91.482,1.566)
  f.poly(outer.difference(lower),-.619,-.309,AS,.916,.278)
  surround(f,x,z,2.941,91.638,1.715,-.205,1.183,DK,4)
  leaf(g,x,z,2.775,91.439,1.574,-.354,True,'umber')
  f.poly(head(x,90.911,3.973,93.24,2.312).difference(lower),-.532,-.178,SM,.839,.311)
  # Lobed Celtic roundel set deep in the shadow of the outer arch.
  cell(f,ngon(x,92.168,.533,31),-.041,.151,DK,1)
  quart(f,x,92.161,.456,.009,.092,4,DK,pi/2,1)
  rosette(f,x,92.145,-.016,.271,TR,1.071)
  q1=spring(x,90.919,1.973,2.071,18)
  arch_trim(f,q1,.397,.267,.439,DK,.897,3)
  roc(f,inflate_path(q1,.417),.116,.302,SM,.916,.321,False,1)
  for k in [-1,1]:
   a=x+k*2.178
   split_z(f,a,z-.669,91.073,.612,-.443,.225,'stug',.238,16,.39)
   plinth(f,a,.036,90.706,.686,.708,.216,DK,.931,.293)
   for j in [-1,1]:
    p=f.at(a+j*.131,.224)
    m.lathe(p,[(z-.163,.138),(z+.188,.149),(z+.237,.141),(z+.364,.086),(90.389,.076),(90.478,.097),(90.693,.114),(90.754,.147)],DK,8,.933,.249)
   bloom(m,f.pos(a,.188,91.039),f.angle-pi/2,.367,SM,.876,.31,1)
 north_rooms(out,path)
 south_rooms(out,path)
 oriel(out,path)
