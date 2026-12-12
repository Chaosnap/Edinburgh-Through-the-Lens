"""Scott Monument, Princes Street. Surveyed plan + calibrated north elevation.
Lengths in metres, origin over the intersection of the great crossing ribs.
The four-fold symmetry is exploited with native linked meshes in the blend.
"""
from kirk_shrine import *
from shapely.geometry import LineString
from math import copysign
from shapely.geometry.polygon import orient

POET=(76.207,-6.431)
PHI=.0341
Z0=64.997
N=PHI-pi/2
W=PHI
SOUTH=W+pi/2
EAST=W+pi
BS='kirk_binny'
BL='kirk_seam'
GR='kirk_amber'
RD='kirk_rusk'
RE='kirk_scrub'
SO='kirk_black'
TILE='kirk_roof'
SQUARE=4.316       # stadium, half width
STAIRS=7.579       # end of the giant steps
DECK=Z0+3.142
COLUMN=2.964       # aisle centre
INNER=COLUMN*sqrt(2)
OUTER=8.756        # centre line of a lateral pinnacle
SPRING=Z0+12.064
POINT=Z0+15.696
SOFFIT=Z0+15.882
LOWER=Z0+18.103
MID=Z0+29.679
UPPER=Z0+40.486
HIGH=Z0+51.497
TOP=Z0+61.111
CARD=[N,W,SOUTH,EAST]
DIAG=[a+pi/4 for a in CARD]

def point(b,r,o=POET):return xyplus(o,b,r)
def plan(x,y):return (POET[0]+x*cos(PHI)-y*sin(PHI),POET[1]+x*sin(PHI)+y*cos(PHI))
def axis(m,a,d=0,p=POET):return m.wall(point(a,d,p),point(a+pi/2,1.,point(a,d,p)))
def radius(m,a,p=POET):return m.wall(p,point(a,1.,p))
def quarter(out,path,key,name,job,diagonal=False):
 # Every repeated quarter is instantiated about the true centre of the spire.
 # Angle offsets are in the project’s east–west frame.
 for i,a in enumerate(DIAG if diagonal else CARD):
  joint(out,path,('Scott',key),name,(*POET,Z0),a,lambda m:job(m,a))
def randomstone(R,light=False):
 u=R.random()
 if light:
  return BS if u<.39 else GR if u<.61 else RE if u<.79 else BL if u<.91 else RD
 return BL if u<.278 else BS if u<.771 else GR if u<.831 else RE if u<.875 else RD if u<.893 else SO
def blocks(f,l,r,z,h,back,d,ma=BS,tone=.918,patina=.311,course=.393,unit=.973,fill=True,light=False):
 if h<=z or r<=l:return
 R=rng('binny',f.a,l,r,z)
 if fill:f.block(l,r,z,h,back,d-.005,'kirk_lime',.757,.296)
 n=max(1,round((h-z)/course))
 for i,(a,b)in enumerate(zip(seq(z,h,n),seq(z,h,n)[1:])):
  u=l
  if unit>r-l:step=r-l
  else:step=R.uniform(.417,1.186)*unit
  while u<r-.001:
   v=u+step
   if v>r-.273:v=r
   m=ma or randomstone(R,light)
   f.block(u+.003,v-.004,a+.003,b-.004,back if not fill else d-.137,d+R.uniform(-.004,.004),m,tone*R.uniform(.842,1.113),patina*R.uniform(.713,1.171))
   u=v;step=unit*R.uniform(.789,1.273)
def paneled_cut(f,P,d,back,ma=BS,course=.381,tone=.933,age=.222):
 # Fine horizontal joints over continuous slabs, cut through every opening.
 l,z,r,h=P.bounds
 f.poly(P,back,d-.004,'kirk_lime',tone*.861,.254,reveal=BL)
 R=rng('vous',f.a,z,d);E=seq(z,h,max(1,round((h-z)/course)))
 for a,b in zip(E,E[1:]):
  c=l
  while c<r-.062:
   t=c+R.uniform(.653,1.173)
   if t>r-.27:t=r
   cell=P.intersection(box(c+.004,a+.004,t-.004,b-.004))
   if not cell.is_empty and cell.area>.001:
    f.poly(cell,d-.101,d+R.uniform(-.002,.006),ma if R.random()>.326 else randomstone(R),tone*R.uniform(.826,1.131),age*R.uniform(.72,1.195))
   c=t
def shaft(m,p,z,h,r,ma=BS,age=.224,t=.942,n=10,stone=True,base=True,bond=.404,head=True,phase=PHI):
 if h-z<.033:return
 R=rng('reed',p,z,h,r)
 if stone:
  cc=max(1,round((h-z)/bond))
  m.cyl(p,z,h,r*.977,'kirk_lime',n,.791,.294,phase=phase)
  for a,b in zip(seq(z,h,cc),seq(z,h,cc)[1:]):
   mat=ma if R.random()>.19 else randomstone(R)
   m.cyl(p,a+.003,b-.003,r*R.uniform(.978,1.016),mat,n,t*R.uniform(.824,1.123),age*R.uniform(.707,1.096),phase=phase)
 else:m.cyl(p,z,h,r,ma,n,t,age,phase=phase)
 if base:
  m.lathe(p,[(z+r*u,r*k)for u,k in [(-.042,1.287),(.238,1.366),(.358,1.264),(.433,1.136),(.622,1.116),(.731,1.291),(.836,1.267),(1.,.968)]],ma,n,t*.921,age+.073,phase)
 if head:
  m.lathe(p,[(h+r*u,r*k)for u,k in [(-1.15,.975),(-.94,1.164),(-.776,1.178),(-.598,1.066),(-.208,1.386),(-.081,1.433),(.04,1.407)]],ma,n,t,age,phase)
def crownline(f,x,z,h,w,ma=BS,age=.197,d=.0,back=-.42,t=.932):
 steps=[(.0,-.014),(.092,.013),(.144,.094),(.267,.086),(.308,.036),(.584,.041),(.758,.089),(.813,.192),(.879,.194),(.96,.116),(1.,.092)]
 f.section(x-w*.5,x+w*.5,[(back,z)]+[(d+p*h,z+v*h)for v,p in steps]+[(back,z+h)],ma,t,age)
def dental(f,a,b,z,d,s=.213,ma=BL):
 n=max(1,round((b-a)/s));u=(b-a)/n
 for x in [a+u*(k+.5)for k in range(n)]:
  plinth(f,x,d,z,u*.594,u*.886,u*.818,ma,.868,.223,[(0,.591),(.341,.75),(.787,1.126),(1.,1.)])
def buttress_crest(f,x,z,d,w=.61,h=1.7,ma=BL,detail=1):
 # Gable canopy with crocket leaves, flanking tall miniature pinnacles
 # and a recessed cusped opening, cast as a small tabernacle.
 g=f.sub(x-w/2,x+w/2,d)
 x=w/2
 plinth(g,x,-.034,z-.061,w*1.086,w*.734,.193,ma,.928,.231)
 P=Polygon([(0,z+.05),(w,z+.05),(w,z+h*.253),(x,z+h*.642),(0,z+h*.253)])
 Q=head(x,z-.049,.702*w,z+h*.427,h*.247,6)
 g.poly(P.difference(Q),-w*.346,w*.227,ma,.938,.266)
 for side in [-1,1]:
  u=x+side*w*.513
  q=g.at(u,w*.133)
  n=(u,z+h*.226);r=(x,z+h*.64)
  g.beam(n,r,-w*.041,w*.292,w*.09,ma,.871,.306)
  if detail:
   for k in [.143,.413,.674]:
    a,b=lerp(n,r,k)
    bloom(f.m,g.pos(a,w*.221,b+.027),f.angle+pi*.5*(side-1),w*.127,ma,.883,.255,0)
  g.m.cyl(q,z+.061,z+h*.626,.074*w,ma,6,.91,.196,r2=.014*w)
  if detail:g.m.ball((*q,z+h*.618),w*.051,ma,6,3,.941,.192)
 a=spring(x,z+h*.18,w*.354,h*.247,7)
 roc(g,a,w*.082,w*.239,ma,.894,.277)
 cusp(g,x,z+h*.201,w*.606,h*.242,w*.234,w*.041,ma,detail=0)
 if detail:
  foliage(g,x,z+h*.494,w*.247,w*.105,ma,.891)
  crocketed(f.m,g.at(x,-w*.066),f.angle,z+h*.301,h*.617,w*.379,BL,4,4,.914,.229,0)
 else:
  g.m.lathe(g.at(x,-w*.029),[(z+h*.227,w*.311),(z+h*.547,w*.21),(z+h*.956,w*.04)],ma,5,.884,.233,f.angle)
def author(f,x,z,d,w,h,kind='abbot',seed=0,detail=1):
 # Each figure is carved geometry. Re-use is at niche-scale on the upper spire.
 # Shallow circular bases and decorative canopies are separate from wall cores.
 p=f.at(x,d+w*.159)
 f.m.lathe(p,[(z+w*k,w*r)for k,r in [(-.316,.047),(-.229,.157),(-.147,.312),(-.069,.397),(-.04,.428),(.029,.42)]],BL,8,.927,.278,f.angle)
 bloom(f.m,(*p,z-w*.173),f.angle-pi/2,w*.371,BS,.876,.251,0)
 P=head(x,z-.016,w*.883,z+h*.942,w*.662,6)
 f.poly(P,d-.143,d+.016,BL,.723,.329)
 garment(f,x,d+w*.214,z+w*.022,h*.788,kind,seed,BS if detail else GR)
 if detail:
  for side in (-1,1):
   a=f.at(x+side*w*.429,d+.032)
   shaft(f.m,a,z-.015,z+h*.735,.049*w,BS,.182,.911,6,False)
  path=ogive(x,z+h*.718,w*.915,h*.217,7)
  roc(f,path,w*.093,d+.159,BS,.93,.241)
 buttress_crest(f,x,z+h*.832,d+w*.132,w*1.034,h*.592,BL,detail)

def pierced(f,l,r,z,h,tail=None,ma=BL,band=.132,d=.0,depth=.232,n=None,edge=.082,rich=1,squared=False):
 # Genuine four-lobed openings with chamfered rings and a through-cut core.
 if tail is None:tail=z
 if r<=l+.01:return
 delta=tail-z;L=r-l;v=delta/L
 n=n or max(1,round((hypot(L,delta))/(h*.998)));pitch=L/n
 R=min(.391*h,pitch*.489,h/(2*sqrt(1+v*v))*.863)
 outline=Polygon([(l,z),(r,tail),(r,tail+h),(l,z+h)])
 holes=[]
 for i in range(n):
  x=l+pitch*(i+.5)
  y=z+v*(x-l)+h*.5
  q=quatrefoil(x,y,R*.934,4,pi*.25,11 if rich else 8)
  holes.append(q)
  points=list(q.exterior.coords[:-1])
  if rich:cell(f,points,d+.042,R*.143,ma,0)
  if squared:
   f.windowframe(x,y-R*.912,R*1.898,R*1.824,.033,d-.014,d+.039,ma,.969,.238)
  else:
   f.tube(ngon(x,y,R,18),d+.044,R*.081,ma,5,1.,.174,True)
   if rich:f.tube(ngon(x,y,R*.975,15),d-depth,R*.084,ma,5,.944,.274,True)
 f.poly(outline.difference(unary_union(holes)),d-depth,d,ma,.922,.274)
 for j in [-1,1]:
  y=(h if j>0 else .0)
  f.beam((l,z+y),(r,tail+y),d-depth-.033,d+.093,band,ma,.924,.236)
  f.beam((l,z+y+j*band*.527),(r,tail+y+j*band*.527),d-depth-.061,d+.121,band*.567,ma,.863,.293)
 for k in (0,n):
  x=l+k*pitch;y=z+v*k*pitch
  f.block(x-edge*.5,x+edge*.5,y-.064,y+h+.047,d-depth-.072,d+.075,ma,.886,.269)

def base_block(m,a):
 # One quadrant of the monumental stepped podium. Seven steps rise to Scott.
 p=point(a,OUTER);u=radius(m,a)
 plan0=[(7.031,-.958),(8.168,-1.009),(8.153,-2.267),(8.496,-2.666),(9.502,-2.717),(11.54,-.72),(11.54,.72),(9.502,2.717),(8.496,2.666),(8.153,2.267),(8.168,1.009),(7.031,.958)]
 P=orient(Polygon([u.at(i,-j)for i,j in plan0]))
 m.solid(P.buffer(-.092,join_style=2),Z0-.571,DECK+.052,BL,.727,.283)
 # Polygon scale changes at strings. Exposed faces get actual coursing.
 for j,(y,w)in enumerate([(Z0-.428,.119),(Z0+.061,.169),(Z0+.548,.194),(Z0+.684,.103),(Z0+.831,-.012),(DECK-.404,-.012),(DECK-.353,.082),(DECK-.251,.096),(DECK-.179,.068),(DECK-.072,.186),(DECK+.07,.196),(DECK+.187,.074)]):
  if j:
   g=P.buffer(w,join_style=2)
   m.solid(g,y0,y,'kirk_moss' if j in (2,3,10,11) else BL if j%3 else BS,.858+.084*cos(j),.373)
  y0=y
 for x,y in zip(P.exterior.coords,P.exterior.coords[1:]):
  g=m.wall(x,y)
  if dist(g.at(g.L*.5),POET)>8.48:
   blocks(g,.012,g.L-.014,Z0+.902,DECK-.441,-.166,.025,None,.868,.366,.371,1.028)
   g.beam((0,DECK-.408),(g.L,DECK-.408),-.036,.087,.097,BL,.758,.32)
 # Arched bridge interval below the two column bases.
 u.block(INNER-.153,7.21,Z0-.434,DECK+.064,-1.626,1.621,BS,.816,.211)
 for side in [-1,1]:
  v=m.wall(u.at(4.568,side*1.576),u.at(8.276,side*1.576))if side>0 else m.wall(u.at(8.276,side*1.576),u.at(4.568,side*1.576))
  blocks(v,0,v.L,Z0-.181,DECK-.296,-.26,.049,BS,.845,.308,.353)
  crownline(v,v.L*.5,DECK-.307,.364,v.L,BL,.299,.109)
def giant_steps(m,a):
 f=axis(m,a,SQUARE)
 for j,(d,t)in enumerate(zip(seq(0.,STAIRS-SQUARE,7),seq(0.,STAIRS-SQUARE,7)[1:])):
  h=DECK-(j+1)*(DECK-Z0)/7
  R=rng('step',j,a)
  width=SQUARE-.012
  X=seq(-width,width,5 if j%2 else 6)
  f.block(-width,width,Z0-.451,h-.033,d-.032,t+.034,BL,.758,.433)
  for l,r in zip(X,X[1:]):
   f.block(l+.005,r-.005,h-.467,h,d-.029,t+.058,randomstone(R),R.uniform(.736,.951),.351)
   f.block(l+.004,r-.004,h-.067,h+.007,t-.086,t+.069,BS if j%3 else 'kirk_moss',R.uniform(.819,.982),.382)
 # Low chain posts deter passage over the monumental stone steps.
 for x in [-2.71,2.71]:
  p=f.at(x,STAIRS-SQUARE+.289)
  m.lathe(p,[(Z0-.418,.203),(Z0+.064,.223),(Z0+.573,.162),(Z0+.837,.156),(Z0+.868,.106)],SO,8,.815,.314)
  m.ball((*p,Z0+.913),.047,'iron',6,3)
 m.pipe([f.pos(x,STAIRS-SQUARE+.288,Z0+.882-.266*(1-(x/2.71)**2))for x in seq(-2.71,2.71,23)],.015,'railblack',5)

def platform(out,path):
 with out.begin(path,'Stone platform  ·  seven monumental risers on four sides',.007)as m:
  P=Polygon([plan(x,y)for x,y in [(-SQUARE,-SQUARE),(SQUARE,-SQUARE),(SQUARE,SQUARE),(-SQUARE,SQUARE)]])
  m.solid(P,Z0-.593,DECK-.296,BL,.742,.392)
  g=axis(m,W)
  X=seq(-SQUARE,SQUARE,8)
  for j,(a,b)in enumerate(zip(X,X[1:])):
   Y=seq(-SQUARE,SQUARE,7+j%2)
   for i,(u,v)in enumerate(zip(Y,Y[1:])):
    g.block(a+.004,b-.004,DECK-.454,DECK,u+.004,v-.004,BS,.903+.128*sin(i+1.679*j),.285)
  for a in CARD:
   giant_steps(m,a)
   base_block(m,a+pi/4)

def cluster(m,a):
 # The pier is built up out of several alternating orders of engaged shafts.
 p=point(a,INNER);r=1.344
 m.lathe(p,[(DECK-.214,r+.131),(DECK+.043,r+.16),(DECK+.113,r+.213),(DECK+.211,r+.195),(DECK+.313,r+.068),(DECK+.489,r+.081),(DECK+.501,r+.123),(DECK+.583,r+.123)],BL,16,.767,.363,PHI+pi/16)
 m.cyl(p,DECK+.391,SPRING+.357,r-.132,SO,16,.857,.291,PHI+pi/16)
 for j in range(16):
  b=PHI+j*pi/8
  k=r-.204 if j%2 else r-.143
  q=point(b,k,p)
  R=.128 if j%2 else .222
  shaft(m,q,DECK+.481,SPRING-.06,R,BL if j%2 else BS,.306,.944,8 if j%2 else 12,True,True,.391,True,b+pi/8)
  m.lathe(q,[(SPRING+u,R*t)for u,t in [(-.298,.904),(-.207,1.108),(-.113,1.232),(.054,1.188),(.112,1.283),(.189,1.305)]],BL,9,.916,.263,b)
  for s in [-.478,.398]:
   c=b+s
   bloom(m,(*point(c,R*.962,q),SPRING-.112),c,R*1.086,BS,.999,.212,int(not j%2))
  if j%4==0:
   # Small carved poet's head underneath the impost.
   Y=SPRING-.013;q1=point(b,R+.011,q);g=axis(m,b,0,q1)
   m.ball((*q1,Y),.097,GR,8,4,1.032,.149,rz=.131)
   m.ball(g.pos(0,.093,Y-.004),.021,BS,6,3,1.008,.151,rz=.044)
   for k in [-1,1]:
    m.ball(g.pos(.037*k,.083,Y+.027),.014,BL,5,3,.844,.21)
   m.ball(g.pos(0,.017,Y+.081),.121,BL,7,4,.847,.239,rz=.099)
 m.lathe(p,[(SPRING+.035,r+.032),(SPRING+.181,r+.113),(SPRING+.212,r+.099),(SPRING+.258,r+.078)],BL,16,.827,.263,PHI+pi/16)
 m.cyl(p,SPRING+.174,LOWER+.006,1.243,BL,16,.902,.194,phase=PHI+pi/16)

def lateral(m,a):
 # The outlying piers are cut off at either end. Three shoulders diminish
 # sharply, leaving carved blind tracery high on the unbroken external faces.
 f=radius(m,a)
 z=DECK+.179
 form=[(7.432,-.923),(9.541,-.923),(9.929,-.551),(9.929,.551),(9.541,.923),(7.432,.923)]
 P=orient(Polygon([f.at(x,v)for x,v in form]))
 m.solid(P,z-.173,LOWER+.006,BL,.842,.277)
 for x,y in zip(P.exterior.coords,P.exterior.coords[1:]):
  g=m.wall(x,y)
  blocks(g,0,g.L,z,LOWER-.391,-.178,.014,None,.91,.32,.376,.862)
  for u in [.043,g.L-.046]:
   shaft(m,g.at(u,.025),z+.187,LOWER-.428,.094,BS,.245,.933,7,True,True,.373)
  if g.L>.867:
   c=g.L*.5
   if g.L>1.64:
    shaft(m,g.at(.27,.035),z+.186,SPRING+.036,.177,BL,.269,.933,9,True,True,.373)
    shaft(m,g.at(g.L-.27,.036),z+.186,SPRING+.036,.168,BL,.269,.933,9,True,True,.373)
   h=LOWER-.406
   p=ogive(c,h-.836,g.L*.85,.783,7)
   roc(g,p,.107,.135,BL,.896,.227,False,1)
   cusp(g,c,h-.872,g.L*.741,.771,.099,.083,BS,detail=0)
   bloom(m,g.pos(c,.146,h-.027),g.angle-pi/2,.272,BL,.919,.236,1)
 # Three clearly-bevelled stepped spurs.
 for b,d in [(a,9.879),(a+pi/2,.896),(a-pi/2,.896)]:
  g=axis(m,b,d,POET if b==a else point(a,8.918))
  w=1.181 if b==a else 1.129
  for i,(u,v,e)in enumerate([(z,Z0+6.154,1.231),(Z0+6.331,Z0+9.848,.729),(Z0+10.036,Z0+13.517,.229)]):
   split_z(g,0,u,v,w,-.448,e,BS if i else BL,.31,i,.391)
   plinth(g,0,e*.405,v-.104,w+.074,e+.732,.407,BL,.883,.276,[(0,.963),(.111,1.013),(.224,1.033),(.339,.981),(.825,.644),(1,.597)])
   w-=.119
  # Small engaged rolls on the recessed buttress. A plinth at their foot
  # and matching caps retain the shallow panel above the clean test beds.
  for sign in (-1,1):
   for j,(bottom,top,front) in enumerate([(z-.031,Z0+6.093,1.231),(Z0+6.407,Z0+9.799,.729),(Z0+10.091,Z0+13.459,.229)]):
    u=(.401-.049*j)*sign
    shaft(m,g.at(u,front+.031),bottom,top,.082-.008*j,BS,.261,.947,8,True,True,.371,True,b)
    shaft(m,g.at(u-.083*sign,front+.019),bottom+.039,top,.035,BL,.277,.929,6,False)
  # Slender fluted shafts at the front edges of the high pier.
  for s in (-1,1):
   shaft(m,g.at(.459*s,.123),Z0+12.946,LOWER-.408,.069,BL,.221,.931,6,False)
  path=ogive(0,LOWER-1.197,.902,.781,6)
  roc(g,path,.131,.161,BL,.871,.318)
  cusp(g,0,LOWER-1.224,.789,.677,.136,.059,BS,detail=0)
  bloom(m,g.pos(0,.131,LOWER-.563),b,.194,BL,.962,.219,1)
 # Octagonal table bears the balustrade and projecting gargoyles.
 p=point(a,OUTER)
 m.lathe(p,[(LOWER-.619,1.139),(LOWER-.51,1.34),(LOWER-.423,1.358),(LOWER-.362,1.419),(LOWER-.14,1.609),(LOWER+.045,1.621)],BL,8,.897,.269,a+pi/8)

def basement(out,path):
 platform(out,path)
 quarter(out,path,'grouped supports','Crossing pier  ·  sixteen clustered shafts',cluster,True)
 quarter(out,path,'outlying pier','Diagonal buttress  ·  masonry table and diminishing spurs',lateral,True)
