"""Telephoto background on the bend. Return walls, working apertures, shop doors,
corbelled bays, pitched slates and chimneys carry the skyline round the corner.
The scale drops to two-inch sash rails here, rather than bottle and joinery work.
"""
from bend import *
from turning import steeple
from geography import buildings
from shapely.geometry.polygon import orient
# Index, street corners from survey, height to cornice, ridge rise, top feature, no. lights, shop name and body paint
P=(-98.792,233.106)
Q=(-110.329,236.919)
R=(-128.171,243.459)
S=(-137.246,247.321)
A1=(-98.573,249.652)
A2=(-104.295,251.529)
A3=(-111.723,254.092)
A4=(-125.024,259.351)
A5=(-134.976,264.142)
A6=(-140.714,266.827)
slope=[
 (289715731,P,Q,82.299,4.852,'cone',4,[('BARI–UMA','pub_port'),('THE WALL','pub_charcoal')]),
 (289817593,Q,R,83.648,5.053,'double',7,[('PIE IN THE SKY','pub_moss'),('CAVANAGH','pub_dark'),('TIME & TIDE','pub_sea')]),
 (289817596,R,S,84.609,4.275,'tall',3,[('THE  CORNER','pub_ink'),('COFFEE','pub_sage')]),
 (288924176,S,(-147.185,252.879),85.761,4.951,'spire',4,[('LA LOCANDA','pub_oat'),('THE COO','pub_jade')]),
 (288924191,A2,A1,82.187,2.621,'walk',3,[('CREW','pub_charcoal')]),
 (70870595,A3,A2,82.749,4.984,'peak',3,[('COFFEE & MORE','pub_smoke')]),
 (288924182,A4,A3,83.665,4.379,'two',5,[('SCOTTISH  GIFTS','pub_sea'),('LOCH FYNE WHISKIES','pub_navy')]),
 (70870589,A5,A4,84.639,4.477,'walk',4,[('MINALIMA','pub_port'),('COLLECTION','pub_oat')]),
 (70870584,A6,A5,85.026,4.316,'tall',2,[('ARCADE','pub_milk')])]
def ranges(uid,p,q):
 # Follow the outer chain, replacing the surveyed string of centimetre-long entrance nodes by its baseline.
 from shapely.ops import substring
 line=orient(buildings[uid][0],1).simplify(.216).exterior
 u=line.project(Point(q));v=line.project(Point(p))
 if u<v:g=substring(line,u,v)
 else:g=LineString([*substring(line,u,line.length).coords,*substring(line,0,v).coords[1:]])
 points=[p,q]+[t for t in g.simplify(.41).coords if min(dist(p,t),dist(q,t))>.78]
 if Polygon(points).area<buildings[uid][0].area*.74:raise ValueError((uid,points))
 return points
def shoplight(f,l,h,z,b,name,paint,r):
 # Short recessed bay. The stepped skirt meets the uphill pavement.
 w=h-l;x=(h+l)*.5;g=f.sub(l,h)
 h1=b-.596
 d=.068
 if h1-z<2.46:h1=z+2.462
 g.block(0,w,z-.77,z+.398,-.303,d,paint,.811,.152)
 for u in [0,w-.218]:g.block(u,u+.218,z-.754,h1,-.28,.121,paint)
 g.block(-.031,w+.032,h1,b,-.232,.124,paint,r.uniform(.894,1.164))
 g.block(-.073,w+.071,b-.094,b+.048,-.216,.213,'grime',.844)
 if name:g.sign(name,w*.5,.152,(h1+b)*.5,w*.766,.212,'pub_ticket',font='roman',extrude=.012)
 u=1.292 if r.random()<.56 else w-1.39
 for a,c in [(.169,u),(u,w-.167)]:
  dim=c-a;j=round(dim/1.04);x=.5*(c+a)
  g.block(a,c,z+.325,h1,-.346,-.271,'window')
  g.block(a,c,z+.25,h1,-.933,-.919,r.choice(['room','shade','blackroom','linenroom','room','blindroom']))
  g.windowframe(x,z+.396,c-a,h1-z-.364,.063,-.285,.051,paint)
  if dim<1.764:
   g.block(a+.007,c-.023,z+.081,z+.612,-.316,.099,paint)
   g.block(a-.028,c+.011,z-.383,z+.064,-.232,.21,'step')
   g.rod((x+.316,.091,z+1.014),(x+.316,.094,z+1.316),.027,'pub_brass',6)
  else:
   for s in seq(a,c,j)[1:-1]:g.block(s-.031,s+.031,z+.295,h1,-.288,.037,paint)
   for s in seq(a+.508,c-.537,max(1,j-1)):
    g.m.ball(g.pos(s,-.616,h1-.351),.083,'amber',6,4)
  g.block(a,c,h1-.437,h1-.395,-.297,.046,paint)
 g.block(u-.082,u+.082,z+.162,h1,-.315,.093,paint)
 return box(l+.131,z-.558,h-.102,b-.144)
def tower(f,x,base,head,kind,rad):
 p=f.at(x,-.57);a=base+.151
 m=f.m
 for j in range(5):m.cyl(p,a-1.118+.217*j,a-.892+.217*j,rad*(.512+.122*j),'dressdark',16,.87,.172)
 m.cyl(p,a-.137,head+1.913,rad,'ashlar',16,.882,.169)
 for v in [a,a+3.59,head-.216,head+1.854]:
  m.cyl(p,v-.136,v+.103,rad+.121,'grime',16)
 for k in range(-2,3):
  p1=f.angle-pi*.5+k*pi*.375
  u=m.wall(xyplus(p,p1-.301,rad*1.036),xyplus(p,p1+.301,rad*1.036))
  # Recesses between projecting mullions, stone cased jambs and deep sill.
  for z in [a+.547,a+4.284,head+.122]:
   h=1.671 if z>head else 2.147
   u.block(.023,u.L-.026,z,z+h,-.074,.054,'glass')
   u.windowframe(u.L/2,z,u.L,h,.072,.023,.088,'sash')
   u.block(0,u.L,z+h*.513,z+h*.513+.061,.053,.093,'sash')
   u.block(-.116,u.L+.11,z-.109,z,-.081,.17,'dressdark')
 if kind=='cap':
  profile=[(head+1.938,rad+.139),(head+2.071,rad+.122),(head+2.164,rad+.031),(head+2.498,rad*.854),(head+2.794,rad*.5),(head+2.924,.079)]
  steeple(m,p,profile,'patent',18,4)
 elif kind=='double':
  profile=[(head+1.936,rad+.177),(head+2.109,rad+.031),(head+2.461,rad*.952),(head+3.014,rad*.918),(head+3.509,rad*.812),(head+3.992,rad*.517),(head+4.221,rad*.201),(head+4.506,.095),(head+4.916,.012)]
  steeple(m,p,profile,'shingles',16,4)
  m.cyl(p,head+4.423,head+5.897,.029,'lead',8)
  finial(m,p,head+5.447,.722,'rail',6)
 else:
  roofcone(m,p,head+1.925,head+(7.511 if kind=='spire' else 6.637),rad+.173,16,.012,'oldtiles',False)
  finial(m,p,head+(7.452 if kind=='spire'else 6.619),.982,'lead',7)
def street_end(out):
 path=out.group('04 / Cockburn Street / Beyond Anchor Close','Beyond the shooting position, the oblique roofs on the inner bend successively hide the street. The ends follow the measured property lines.',HES='LB30081–84, LB30089–92 and LB49064')
 for uid,a,e,head,rise,shape,count,shops in slope:
  with out.begin(path,'Tenement · '+str(uid))as m,out.begin(path,'Shops · '+str(uid))as j,out.begin(path,'Roofs · '+str(uid))as r:
   R=rng('bend',uid);f=m.wall(a,e);L=f.L;t=f.swap(j);q=f.swap(r)
   base=grade(*f.at(L*.5,.277))+.151
   holes=[];cuts=[]
   cornice=base+3.981
   for k,(name,wood)in enumerate(shops):
    l=L*k/len(shops);h=L*(k+1)/len(shops)
    z=grade(*f.at((l+h)/2,.211))+.175
    holes.append(shoplight(t,l+.069,h-.066,z,cornice,name,wood,R))
   # At the ends the drums take the place of the outer window axes.
   xs=seq(1.339,L-1.359,count-1)
   for k,x in enumerate(xs):
    if (shape in ('cone','double')and not k)or(shape in ('double','spire')and k==len(xs)-1):
     tower(q,x,cornice+.222,head,shape,1.592 if shape!='spire'else 1.934)
     continue
    for z in [cornice+.582,cornice+.497+(head-cornice)*.483]:
     v=Light(x,z,1.017 if count/L>.45 else 1.243,min(2.188,(head-cornice)*.442-.666),1,1,'sash','slim',lit=.063)
     holes.append(v.poly());sash(t,v,-1)
   slip_stones(f,head,holes,[cornice,cornice+(head-cornice)*.487],-1,.751,base,R.uniform(.719,1.232),(.164,L-.17))
   if shape=='walk':
    for u in seq(.109,L-.107,round(L/1.147)):q.block(u-.282,u+.281,head,head+.532,-.312,.193,'smoke')
    tooth(t,.039,L-.047,head-.561,round(L/.501),'dressdark',.212,.42)
   if shape=='two':projected=[(L*.25,L*.49),(L*.75,L*.496)]
   elif shape in ('spire','tall','cone'):projected=[(L*.482 if shape!='cone'else L*.612,min(L*.65,5.913))]
   else:projected=[]
   if projected:
    for c,w in projected:
     gable(q,c,head-.148,w,head+rise-.167,4.184,'crow',Light(c,head+.362,1.067,1.632,1,1,'sash','slim'),'ashlar',detail=0)
     cuts.append(recess(q,c,1.242,1.878))
     if shape=='tall':stack(q,c,-.476,head+rise*.656,head+rise+1.639,1.182,.698,2,'smoke',0)
   else:
    for x in xs:
     if shape=='double'and(x<2 or x>L-2):continue
     h=2.694 if shape!='peak' else 2.209
     dormer(q,x,head-.611,1.702,h,'ashlar','stone',1,3.413,0)
     cuts.append(recess(q,x,1.38,1.343))
   pitch_back(m,r,ranges(uid,a,e),head,base,rise,cuts,True)
   for x in [1.142,L-1.282]:stack(q,x,-4.932,head+1.253,head+rise+1.286+R.random()*.859,1.419,.914,3,'smoke',0)
def bend_terminus(out):
 # Only the roofs and splayed corner shops visible beyond the last straight.
 path=out.group('04 / Cockburn Street / The view around Fleshmarket','Splayed frontage, copper capping, three-light windows and the distant gables behind the curve.')
 for uid,a,b,head,rise,n,shop,paint,mode,storeys in [
  (288924187,(-153.98,255.15),(-160.35,260.30),91.184,5.089,2,'SOUTHERN CROSS CAFE','pub_azure','copper',3),
  (289766260,(-160.35,260.30),(-168.22,270.64),94.697,4.993,4,'PURE   SCOTTISH','pub_navy','pairs',4),
  (289766257,(-168.22,270.64),(-171.46,277.84),96.393,4.546,3,'SCRAN  BISTRO','pub_fir','pairs',4),
  (289940593,(-171.46,277.84),(-173.68,285.96),96.479,5.212,3,'EDINBURGH','pub_ink','pairs',4),
  (288924174,(-148.86,271.8),(-144.14,268.74),86.348,4.313,2,'SWISH','pub_port','spire',2),
  (288924175,(-157.21,285.62),(-154.91,278.6),87.716,4.997,3,'THE  MILKMAN','pub_milk','gable',2)]:
  g=buildings[uid][0]
  with out.begin(path,'Splayed return · '+str(uid))as m,out.begin(path,'Ridges · '+str(uid))as r:
   f=m.wall(a,b);q=f.swap(r);L=f.L;R=rng('top',uid)
   z=grade(*f.at(.5*L,.176))+.178;h=z+4.026
   count=max(1,int(L/5.786))
   holes=[]
   for j in range(count):
    l=j*L/count;k=(j+1)*L/count
    holes.append(shoplight(f,l+.075,k-.087,grade(*f.at((l+k)*.5,.152))+.157,h,shop if not j else 'HOSTEL',paint,R))
   if mode=='copper':
    tower(q,1.01,h+4.574,head-.168,'cap',1.592)
    awning(f,.315,L*.629,h-.776,.936,.338,paint,.139)
   if mode=='spire':tower(q,L-.867,h+.122,head,'spire',1.462)
   if mode=='pairs':
    mould(f,-.072,L+.038,h+4.173,1.172,'dress',.12)
   cuts=[]
   for k,x in enumerate(seq(1.397,L-1.357,n-1)):
    if mode=='spire'and k==n-1:continue
    if mode=='copper'and k:x-=1.
    for j in range(storeys):
     if mode=='copper'and not k and j>=1:continue
     width=3.538 if mode=='copper'and k else 1.292
     pt=Light(x,h+.755+j*(head-h)/storeys,width,min(2.633,(head-h)/storeys-.963),2,3 if width>2 else 1,'sash','slim',lit=.136)
     holes.append(pt.poly());sash(f,pt,-1)
    if mode=='copper'and not k:continue
    dormer(q,x,head-.595,1.716,2.709,'ashlar','stone',1,3.87,0,'sash')
    cuts.append(recess(q,x,1.179,1.177))
   slip_stones(f,head,holes,[h,head-.563],-1,.766,z,R.uniform(.787,1.154),(.178,L-.161))
   shape=ranges(uid,a,b)
   # Deep blocks bend into the backs of larger commercial holdings. Return
   # windows on all exterior walls prevent blank stone at grazing angles.
   for p,v in zip(shape[1:],shape[2:]+[shape[0]]):
    t=m.wall(p,v)
    if t.L<.158:continue
    bays=[]
    if t.L>2.418:
     for x in seq(t.L*.173,t.L*.827,max(1,round(t.L*.206))):
      for j in range(storeys+1):
       pt=Light(x,z+.668+j*(head-z)/(storeys+1),min(t.L*.261,1.188),2.29,1,1,'sash','slim',lit=.085)
       bays.append(pt.poly());sash(t,pt,-1)
    coursing(t,z-8.116,head,bays,'rubble',tone=.881,rich=-1)
    t.block(0,t.L,head-.301,head,-.086,.163,'smoke')
   pp=Polygon(shape).buffer(0)
   m.solid(pp,z+3.711,z+3.855,'room')
   if uid in (289766257,289940593):
    # Return wings of the large roof sit behind the street ridge.
    r.solid(pp,head-.014,head+.631,'slate')
    pp=pp.intersection(Polygon([f.at(-.84,.218),f.at(L+1.188,.218),f.at(L+1.188,-12),f.at(-.84,-12)]))
   pitched(r,pp,head,rise,a,b,.14,'tiles','ashlar',.875,1,.135,notches=unary_union(cuts))
   for x in [1.711,L-1.827]:stack(q,x,-5.051,head+.92,head+rise+1.731,1.327,.657,4,'smoke',0)
