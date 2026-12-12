"""First gallery, crossing arches and crocketed flying buttresses.
The vault's ribs, carved pendant, galleries and spandrels are structural
geometry. The cross vault remains visible through the four great arches.
"""
from kirk_kemp import *
from bronze import organic
from kirk_level import above
from kirk_steell import steell

def segment(m,a):
 # A bay of the central cross vault. Panel lines derive from the rib curves,
 # so all four bays meet in plan along straight diagonal arrises.
 f=axis(m,a)
 R=2.912
 low=SPRING+.036
 rise=SOFFIT-low+.45
 def arc_height(offset):
  t=abs(offset)/R
  h=rise*sqrt(max(0.,1.-t**1.449))
  return low+h
 def surf(p,x):return f.pos(x,p,arc_height(x)+.17*(1-p/R))
 U=seq(.0,1,15)
 J=seq(-1.,1.,24)
 for i,(u,v)in enumerate(zip(U,U[1:])):
  for j,(l,r)in enumerate(zip(J,J[1:])):
   q=[surf(R*u,R*u*l),surf(R*u,R*u*r),surf(R*v,R*v*r),surf(R*v,R*v*l)]
   if i==0:q=q[1:]
   if triangle_normal(*q[:3])[2]>0:q.reverse()
   m.face(q,BS,.897+.097*cos(i+j*.755),.272)
 for sign in [1,-1]:
  O=[surf(k*R,k*R*sign)for k in seq(0.,1.,23)]
  m.pipe(O,.147,BL,8,.918,.259)
  P=[shift(u,(0,0,-1),.077)for u in O]
  m.pipe(P,.098,BS,8,.958,.243)
  Q=[surf(k*R*1.015,k*R*sign*.653)for k in seq(.0,1.,24)]
  m.pipe(Q,.086,BS,7,.854,.347)
  q=[shift(s,(0,0,-1),.042)for s in Q]
  m.pipe(q,.054,BL,7,.903,.234)
 # Ridge rib and small pendant bosses.
 P=[surf(k*R,0)for k in seq(0.,.978,9)]
 m.pipe(P,.084,BL,7,.926,.252)
 for i,p in enumerate([P[4],surf(1.179,1.178)]):
  a1,b,v=p
  m.lathe((a1,b),[(v-.289,.117),(v-.24,.187),(v-.179,.211),(v-.051,.17),(v,.229)],BL,8,.864,.252)
  m.ball((a1,b,v-.222),.131,BS,8,4,.952,.186,rz=.117)
  for s in range(6):
   q=xyplus((a1,b),s*tau/6,.116)
   bloom(m,(*q,v-.239),s*tau/6,.166,BS,.923,.281,0)
def drop(m):
 # Large carved boss at the intersection of the groins.
 z=SOFFIT+.619
 profile=[(-1.392,.021),(-1.242,.122),(-1.199,.154),(-1.086,.141),(-.894,.213),(-.796,.347),(-.709,.315),(-.644,.377),(-.621,.288),(-.333,.263),(-.224,.584),(-.117,.642),(.187,.439)]
 m.lathe(POET,[(z+k,r)for k,r in profile],BL,12,.893,.264,PHI)
 for k in range(8):
  a=PHI+tau*k/8
  for y,r,s in [(-.317,.396,.288),(-.841,.224,.209)]:
   p=point(a,r)
   bloom(m,(*p,z+y),a,s,BS,.861+.109*sin(k*2.),.251,1)
  P=[(*point(a,v),z+u)for u,v in [(-.813,.267),(-.704,.378),(-.427,.347),(-.222,.476)]]
  m.pipe(P,.046,BS,6,.886,.236)
 m.ball((*POET,z-1.265),.075,GR,8,4,.946,.199)
def order(f,x,z,r,h,tier,d,side=0):
 # Deep stepped arch moulds and separately jointed voussoir courses.
 n=18 if not side else 13
 y=z
 for j in range(tier):
  a=r+j*(.18 if side else .206)
  rise=h+j*(.163 if side else .176)
  v=d+j*(.133 if side else .224)
  curve=spring(x,y,a,rise,n)
  width=.221 if not side else .183
  outer=inflate_path(curve,width)
  voussoirs(f,curve,outer,BL if j%3==1 else BS,v,v-.419,.871,.036)
  arch_trim(f,curve,width*.868,v+.073,.215,BS if not j%2 else BL,.916,3 if not side else 2)
  f.tube(inflate_path(curve,width*.98),v+.052,width*.131,BL,6,.883,.321)
 last=inflate_path(curve,width+.023)
 roc(f,last,.127,v+.126,BL,.93,.275,False,1)
 # Scotch thistle ornaments sit along the last hood moulding.
 for i in range(1,n*2,2):
  a,b=last[i]
  d0=f.angle+(-pi/2 if i==n else 0. if i<n else -pi)
  bloom(f.m,f.pos(a,v+.083,b+.033),d0,.136,BL,.918+.098*sin(i),.314,0)
 return last,v+.104
def arch(m,a):
 # First great arch and surmounting gable.
 f=axis(m,a,COLUMN)
 r=1.801
 z=SPRING+.097;h=POINT-z
 shell=Polygon([(-3.036,z),(3.036,z),(3.036,LOWER+.048),(0,LOWER+2.693),(-3.036,LOWER+.048)])
 cut=head(.0,z-.298,2*r+.126,POINT+.182,h+.171)
 body=shell.difference(cut)
 f.poly(body,-1.119,-.048,BL,.791,.35)
 inner,front=order(f,0,z,r,h,5,.247)
 clearance=head(0,z-.244,5.586,POINT+.971,h+.942)
 paneled_cut(f,shell.difference(clearance),1.125,-.146,BS,.357,.964,.207)
 # Corked trefoils fill the spandrels. Each side has a small tabernacle.
 for i,sign in enumerate((-1,1)):
  for j,(u,v,w)in enumerate([(.906,16.748,.862),(2.137,15.807,.793)]):
   y=Z0+v
   author(f,u*sign,y,1.129,w,1.556 if j==0 else 1.487,'king'if (i+j)%2 else 'abbot',11-i*3+j,1)
   g=f.sub(-3.,3.,1.172)
   x=3.+sign*(u+.414)
   v1=y+1.033
   w1=.222
   g.block(x-.081,x+.081,y-.146,v1+.076,-.14,.142,BL,.942,.264)
   crocketed(m,g.at(x,.087),g.angle,v1,.682,w1,BS,4,4,.89,.291,0)
  # Double-moulded inclined coping under the pierced trellis.
  begin=(2.966*sign,LOWER-.046);end=(0,LOWER+2.562)
  f.beam(begin,end,.627,1.354,.219,BL,.899,.251)
  f.beam((begin[0],begin[1]-.158),(0,end[1]-.158),1.102,1.332,.079,BS,.925,.224)
  x1,y1=begin;x2,y2=end
  if sign>0:x1,x2=x2,x1;y1,y2=y2,y1
  pierced(f,x1,x2,y1+.133,1.061,y2+.133,BL,.149,1.289,.223,4,.078,1)
  # Thin octagonal pinnacles rise where the slope meets the bridge.
  x=sign*2.936
  shaft(m,f.at(x,1.271),LOWER-.031,LOWER+1.852,.179,BS,.192,.947,8,True)
  buttress_crest(f,x,LOWER+1.544,1.273,.472,1.627,BL,1)
  crest_finial(m,f.at(x,1.287),f.angle,LOWER+2.968,.496,BL,.958,0)
 # Crocketed cusped canopy above the main arch.
 f.rod((0,1.087,POINT+.935),(0,1.448,POINT+.935),.327,BL,8,1.013,.277)
 crest_finial(m,f.at(0,1.374),f.angle,POINT+.849,1.129,BS,.933,1)
 x=0;Z=LOWER+1.224
 cell(f,ngon(x,Z,.512,23),1.206,.149,BL,1)
 quart(f,x,Z,.461,1.343,.09,4,BS,pi/4,1)
 rosette(f,x,Z,1.351,.191,BS,1.063)
 for sign in (-1,1):
  u=sign*.889
  path=ogive(u,LOWER+.624,.798,1.074,7)
  roc(f,path,.129,1.231,BL,.958,.268,False,1)
  cusp(f,u,LOWER+.742,.701,.739,1.221,.067,BS,detail=0)
 panel=f.sub(-3.,3.,1.302)
 buttress_crest(panel,3.,LOWER+1.261,.057,.837,1.876,BS,1)
 # Gothic tabernacle at the crown hides part of the museum's stained glass.
 p=f.at(.0,1.181)
 m.lathe(p,[(LOWER+u,r)for u,r in [(2.261,.241),(2.477,.47),(2.613,.542),(2.702,.487),(2.787,.571),(2.816,.498)]],BL,8,.914,.247,a+pi/8)
def diagonal(m,a):
 # Connecting arch and first-floor bridge, with a separate face on each side.
 e=5.273;r=.903;c=6.174;w=2.18
 z=SPRING-.248;h=3.316
 y=z+h
 g=radius(m,a)
 L=4.931;H=7.625
 D=box(L,z,H,LOWER-.048).difference(head(c,z-.211,1.842,y+.056,h+.071))
 g.poly(D,-.17,.17,BL,.842,.287)
 for sign in (-1,1):
  b=a-pi/2+(pi if sign<0 else 0)
  f=axis(m,b,0,point(a,c))
  P=box(-1.387,z,1.493,LOWER)
  E=P.difference(head(0,z-.225,2.543,y+.469,h+.497))
  paneled_cut(f,E,.911,-.069,BS,.377,.927,.267)
  order(f,0,z,r,h,3,.557,True)
  # The gable's lesser flanking arches are pierced beside the clustered piers.
  for i in (-1,1):
   u=i*.787
   author(f,u,Z0+15.406,.886,.628,1.513,'queen'if sign*i<0 else'abbot',sign*9+i,0)
  f.beam((-1.283,LOWER-.218),(1.306,LOWER-.218),-.146,1.156,.313,BL,.926,.274)
  f.beam((-1.287,LOWER-.056),(1.36,LOWER-.056),-.09,1.201,.141,BS,.944,.232)
  pierced(f,-1.393,1.409,LOWER+.088,.981,None,BS,.14,1.126,.257,3,.093,1)
  # Later iron guard immediately behind the first-floor stone trellis.
  for k in range(8):
   x=-1.283+k*.354
   m.pipe([f.pos(x,d,LOWER+y)for d,y in [(.986,1.109),(.946,1.261),(.998,1.493),(1.021,1.787)]],.017,'iron',5)
  for v in (1.279,1.801):
   f.rod((-1.644,.983,LOWER+v),(1.559,.983,LOWER+v),.025,'iron',6)
 g.block(L-.051,H+.133,LOWER-.471,LOWER+.023,-1.031,1.031,BL,.827,.243)
def gryphon(m,p,b,z):
 # A long grotesque spout projects past the parapet, wings turned back.
 f=axis(m,b,0,p)
 Q=[(.0,.0,.0,.18,.181),(.0,.344,-.041,.214,.171),(.0,.704,.012,.199,.168),(.0,.987,.031,.138,.123),(.0,1.098,.069,.155,.112),(.0,1.243,.013,.108,.086)]
 organic(m,[(*f.pos(x,d,z+h),r,s)for x,d,h,r,s in Q],BL,9,(f.ux,f.uy,0.),2,.08,.886)
 for k in (-1,1):
  m.ball(f.pos(k*.124,1.084,z+.117),.041,GR,6,4,.977,.281)
  f.rod((k*.068,.957,z+.082),(k*.155,.841,z+.282),.074,BL,6,.965,.273,r2=.014)
  for j in range(3):
   m.pipe([f.pos(k*.08,.807,z+.036),f.pos(k*(.216+j*.054),.447,z+.138+j*.031),f.pos(k*.174,.076,z+.016+j*.037)],.069,BL,6,.927,.281)
 m.rod(f.pos(0,1.011,z-.062),f.pos(0,1.244,z-.112),.086,BS,6,.814,.265,r2=.056)
 m.rod(f.pos(0,1.074,z-.03),f.pos(0,1.267,z-.063),.047,SO,5,.479,.437)
def octagon(m,a):
 p=point(a,OUTER)
 for i in range(8):
  if i==4:continue
  b=a+i*pi/4
  g=axis(m,b,1.389,p)
  x=.576
  pierced(g,-x,x,LOWER+.08,.989,None,BS,.153,.092,.255,1,.179,1)
  g.block(-x-.078,-x+.114,LOWER-.019,LOWER+1.206,-.236,.173,BL,.957,.259)
  if i in (1,7):gryphon(m,g.at(0,-.082),b,LOWER-.139)
 # First stage of the flanking spire. Three niches around each of two levels.
 m.lathe(p,[(LOWER+u,r)for u,r in [(-.136,1.077),(1.233,1.081),(1.353,1.112),(1.537,1.024),(1.716,.922),(1.815,.916),(1.868,.998),(1.932,.939)]],BL,8,.912,.256,a+pi/8)
 m.cyl(p,LOWER+1.819,LOWER+7.269,.738,BS,8,.926,.244,phase=a+pi/8)
 for k in range(8):
  b=a+k*pi/4
  f=axis(m,b,.697,p)
  blocks(f,-.289,.289,LOWER+1.898,LOWER+7.221,-.16,.042,None,.899,.303,.331,.661)
  shaft(m,f.at(-.288,.081),LOWER+1.877,LOWER+7.348,.089,BS,.242,.968,7,True)
  if k not in (0,2,6):
   q=ogive(.0,LOWER+6.309,.574,.845,6)
   roc(f,q,.091,.139,BL,.901,.235)
   cusp(f,0,LOWER+6.372,.499,.689,.118,.056,BL,detail=0)
 m.lathe(p,[(LOWER+u,r)for u,r in [(6.861,.721),(6.993,.809),(7.088,.884),(7.181,1.031),(7.289,1.036),(7.327,.934),(7.497,.942),(7.581,1.047),(7.673,1.016),(7.727,.794),(7.993,.743)]],BL,8,.948,.232,a+pi/8)
 for k in range(8):
  s=point(a+k*pi/4,.866,p)
  bloom(m,(*s,LOWER+7.276),a+k*pi/4,.262,BS,.946,.213,1)
  s=point(a+k*pi/4+pi/8,.751,p)
  shaft(m,s,LOWER+7.643,LOWER+9.447,.086,BL,.251,.931,7,False)
  crocketed(m,s,a+k*pi/4,LOWER+9.388,.819,.176,BL,3,4,.883,.247,0)
 m.cyl(p,LOWER+7.591,LOWER+9.582,.59,BL,8,.932,.263,phase=a+pi/8)
 crocketed(m,p,a,LOWER+9.381,4.052,1.094,BL,10,8,.947,.227,1)

def book_niches(out,path):
 # Twenty-four larger, costumed figures occupy the outer pinnacles, and
 # four the gable tabernacles. Each pose is linked within a small family.
 for i,a in enumerate(DIAG):
  p=point(a,OUTER)
  for k,b in enumerate([a-pi/2,a,a+pi/2]):
   for j in [0,1]:
    z=LOWER+(2.246 if j==0 else 7.746)
    scl=.742 if j==0 else .662
    h=2.237 if j==0 else 1.621
    q=point(b,.724 if not j else .531,p)
    family=(i*7+3*k+j)%6
    kind=['abbot','queen','king','lad','merchant','minstrel'][family]
    joint(out,path,('scott figures',j,family),'Waverley  ·  corner tower '+str(i+1),(*q,z),b,lambda m:author(axis(m,b,.0,q),0,z,0,scl,h,kind,family+2,1))
 for i,a in enumerate(CARD):
  with out.begin(path,'Gable tabernacle  ·  '+['North','West','South','East'][i])as m:
   f=axis(m,a,4.191)
   author(f,0,LOWER+2.779,.09,1.012,2.751,['king','queen','abbot','queen'][i],i+3,1)
   p=f.at(0,.116)
   crocketed(m,p,a,LOWER+5.636,1.884,.637,BL,6,4,.936,.231,1)

def fly(m,a):
 # A compound arched flyer, curving back to the museum stage.
 # Its three-lobed spandrel openings are genuinely pierced.
 f=radius(m,a);y=LOWER
 line=bez([(7.596,y+1.351),(7.677,y+3.426),(6.341,y+4.782),(5.258,y+4.992)],15)
 line+=bez([line[-1],(4.541,y+4.97),(4.328,y+4.331),(4.329,y+3.943)],8)[1:]
 top=bez([(7.993,y+4.712),(5.262,y+5.404),(4.458,y+7.124),(4.094,y+10.856)],26)
 # Solid thrust section; a perpendicular rounded face is added on either side.
 f.beam((7.787,y+1.325),(7.787,y+4.842),-.316,.316,.472,BL,.956,.27)
 f.beam((4.136,y+3.707),(4.136,y+10.841),-.302,.302,.456,BL,.935,.23)
 A=[(7.842,y+1.348),*line,(4.184,y+3.89),(4.099,y+10.926),*top[::-1]]
 domain=Polygon(A).buffer(0)
 R=[(7.473,y+3.753,.242),(7.183,y+4.489,.182),(4.549,y+5.787,.319)]
 openings=[]
 for x,z,w in R:openings.append(quatrefoil(x,z,w,3,pi/2,18))
 slots=[[(6.979,y+4.705),(6.485,y+4.983),(6.741,y+5.037)],[(5.933,y+5.324),(5.456,y+5.332),(5.139,y+5.604),(5.212,y+5.863)],[(4.391,y+6.471),(4.902,y+6.409),(4.529,y+7.271)]]
 openings.extend([Polygon(s).buffer(.027)for s in slots])
 f.poly(domain.difference(unary_union(openings)),-.196,.196,BS,.941,.285)
 for k in [-1,1]:
  d=k*.208
  for p in [top,line]:
   f.tube(p,d,.081,BL,7,.867,.287)
   f.tube([(x,z+.153)for x,z in p],d,.043,BS,6,.933,.236)
  for x,z,r in R:
   p=list(quatrefoil(x,z,r,3,pi/2,14).exterior.coords[:-1])
   f.tube(p,d,.033,BL,5,.917,.269,True)
  for i,(u,v)in enumerate([(7.794,y+1.032),(4.266,y+3.602)]):
   shaft(m,f.at(u,d),v,v+(3.497 if i==0 else 1.12),.094,BL,.272,.921,7,False)
   bloom(m,f.pos(u,d,v+(.913 if i else 3.077)),f.angle+k*pi*.5,.233,BS,.984,.237,1)
 # Flat upper surface to carry a rhythm of little crockets.
 for i,(p,q)in enumerate(zip(top,top[1:])):
  f.beam(p,q,-.24,.24,.192,BS,.954+.109*cos(i*1.781),.234)
  if i%2==0:bloom(m,f.pos(p[0],.0,p[1]+.126),a,.249+.086*sin(i*.729),BL,.881,.283,1)
 # A narrow overhang is attached to the museum pier.
 f.block(3.662,4.252,y+3.576,y+10.824,-.321,.326,BS,.911,.253)

def crossing(out,path):
 quarter(out,path,'main arch','Gabled bay  ·  great arch and five orders',arch)
 quarter(out,path,'diagonal','Lateral span  ·  arched bridge and pierced screen',diagonal,True)
 quarter(out,path,'vault','Quadripartite groin  ·  ciborium',segment)
 with out.begin(path,'Ceiling pendant  ·  carved droplet')as m:drop(m)
 # Continuous crown to the vault. No light leaks on the diagonal joins.
 with out.begin(path,'Lower gallery  ·  landing and intrados')as m:
  P=Polygon([plan(x,y)for x,y in [(-3.031,-4.096),(3.031,-4.096),(4.096,-3.031),(4.096,3.031),(3.031,4.096),(-3.031,4.096),(-4.096,3.031),(-4.096,-3.031)]])
  m.solid(P,SOFFIT+.654,LOWER+.017,BL,.789,.285)
 quarter(out,path,'octagon','Outer pinnacle  ·  griffins and octagonal balustrade',octagon,True)
 quarter(out,path,'fly','Flying buttress  ·  pierced spandrels',fly,True)
 book_niches(out,path)

def build(out):
 up=out.group('15 / Scott Monument','G. M. Kemp, 1840–1844. Binny sandstone. Four inclined galleries and a Gothic canopy around the seated author and his deerhound.',OSM='39044819',HES='LB27829')
 path=out.group(up+' / Terrace and piers','Giant stair blocks, tapered diagonal supports and alternately reeded stone columns.')
 basement(out,path)
 q=out.group(up+' / First gallery','Open ribbed vault, eight true arch openings, four pierced flyers, gabled doorways and sculpted balconies.')
 crossing(out,q)
 above(out,up)
 steell(out,up)
