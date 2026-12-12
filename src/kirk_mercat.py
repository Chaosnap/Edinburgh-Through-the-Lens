"""The Mercat Cross at the north-east side of Parliament Square.
The HES description of LB27792, survey octagon and the diagonal east approach
inform the height, projection and order of Mitchell's eight armorial roundels.
"""
from kirk_people import *
from geography import ways
CROSS=tuple(Polygon(ways[164545444][0]).centroid.coords[0])
A0=-.087
# Viewed up the High Street, the lion of Scotland is over the diagonal
# bay. Edinburgh's arms and the door face the east. The university plate
# lies between England and Canongate on the side facing Parliament Square.
# The centre of the DTM contains a c. 30 cm trace of the base in its ground
# classification. Use the eight actual pavement contacts for the first stair.
Z=.014+sum(foot(point(A0+i*pi/4,2.751,CROSS))for i in range(8))/8
PIER=2.273
CORE=2.016
PARAPET=2.197
SPR=Z+2.438
LEDGE=Z+3.702
CAP=Z+4.799
STAFF=Z+9.526
SEAT=Z+10.38
LIME='kirk_lime'
DARK='kirk_seam';RAW='kirk_cross';MOSS='kirk_moss'
BLUE='kirk_ultra';GOLD='kirk_gold';RED='kirk_tudor';BLACK='kirk_ebony';IVORY='kirk_enamel';GREEN='kirk_ivy';PEARL='kirk_pearl'

def octagon(m,layers,ma,t=.934,age=.278):
 m.lathe(CROSS,[(z,d/cos(pi/8))for z,d in layers],ma,8,t,age,A0+pi/8)
def drum(out,path):
 with out.begin(path,'Mitchell  ·  stepped drum and raised octagonal platform',.005)as m:
  R=rng('trades')
  octagon(m,[(Z-.461,2.701),(Z+.119,2.698),(Z+.126,2.419),(Z+.296,2.413),(Z+.319,2.132),(Z+.347,2.12)],DARK,.825,.328)
  for i in range(8):
   a=A0+i*pi/4
   f=axis(m,a,0,CROSS)
   for j,(d,b,z,h)in enumerate([(2.731,2.359,Z-.414,Z+.168),(2.473,2.14,Z+.161,Z+.333),(2.182,1.815,Z+.319,Z+.511)]):
    # Three pieces per tread with slight weathering across their arrises.
    for k in range(3):
     u=(-1+2*k/3)*tan(pi/8);v=(-1+2*(k+1)/3)*tan(pi/8)
     P=Polygon([f.at(d*u+.004,d),f.at(d*v-.004,d),f.at(b*v-.004,b),f.at(b*u+.004,b)])
     m.solid(P,z,h,RAW,R.uniform(.879,1.023),.361)
  # Closed central drum, undercut at the door and above the spring of each arch.
  octagon(m,[(Z+.43,1.708),(LEDGE-.128,1.708)],DARK,.785,.391)
  octagon(m,[(Z+.312,2.137),(Z+.488,2.164),(Z+.523,2.097),(Z+.571,2.064)],RAW)
  octagon(m,[(SPR+.769,2.04),(SPR+.789,2.086),(SPR+.832,2.076),(SPR+.867,2.037),(SPR+.943,2.129),(SPR+1.037,2.147),(SPR+1.066,2.159),(SPR+1.138,2.16),(SPR+1.158,2.183),(LEDGE-.061,2.184),(LEDGE-.027,2.234),(LEDGE,2.238)],RAW,.899,.288)
  octagon(m,[(LEDGE-.033,2.195),(LEDGE+.04,2.231),(LEDGE+.061,2.191)],MOSS,.905,.302)
  # Open ring around the platform. Sweep the profile along the inner and
  # outer faces, leaving the deck below the capital open to the sky.
  octagon(m,[(LEDGE-.18,1.917),(LEDGE+.007,1.921)],RAW)
  for j in range(8):
   a=A0+pi*j/4
   f=axis(m,a,0,CROSS);t=tan(pi/8)
   segments=[(CAP-.127,1.858),(CAP-.126,2.212),(CAP-.088,2.239),(CAP-.051,2.247),(CAP-.017,2.283),(CAP+.013,2.287),(CAP+.034,2.245),(CAP+.016,1.862),(CAP-.013,1.825),(CAP-.071,1.834)]
   L=[[f.pos(k*d*t,d,z)for z,d in segments]for k in [-1,1]]
   m.shell(L,MOSS,.939,.235)
   f.block(-.831,.831,LEDGE-.136,CAP-.069,1.899,PARAPET-.006,LIME,.936,.232)
   # A wider parapet joint at each quoin and four courses of unequal sandstones.
   for k in range(4):
    h=(CAP-LEDGE-.146)/4
    z=LEDGE+.036+k*h
    l=-.819
    for u in (-.269+.128*cos(k*2+j*4),.364+.183*sin(k*4+j*2),.817):
     f.block(l+.006,u-.006,z+.005,z+h-.006,2.094,PARAPET+R.uniform(-.002,.004),RAW,R.uniform(.671,1.051),R.uniform(.195,.397))
     l=u
   for n in range(38):
    s=-.886+n*.0478
    f.beam((s,SPR+1.075),(s+.002,SPR+1.138),2.137,2.166,.012,DARK,.885,.255)
def corner(m,a):
 p=point(a,PIER,CROSS);f=axis(m,a,0,p)
 R=rng('ionic')
 # Angular plinth, base torus and seven jointed blocks of the stone shaft.
 m.lathe(p,[(Z+.33,.256),(Z+.492,.251),(Z+.536,.22),(Z+.554,.196),(Z+.596,.222),(Z+.631,.206),(Z+.649,.171),(Z+.687,.188),(Z+.725,.17)],RAW,8,.887,.257,a+pi/8)
 m.cyl(p,Z+.654,Z+2.792,.144,DARK,18,.804,.292)
 for i in range(7):
  z=Z+.694+.279*i
  m.cyl(p,z+.002,z+.276,.17-i*.003,RAW,21,R.uniform(.819,1.094),R.uniform(.168,.296),r2=.167-i*.003)
 m.lathe(p,[(Z+2.582,.148),(Z+2.64,.179),(Z+2.675,.182),(Z+2.691,.158),(Z+2.735,.159),(Z+2.761,.199),(Z+2.798,.217),(Z+2.865,.214),(Z+2.898,.201)],RAW,18,.917,.283)
 # Ionic volutes curl on the street face of each column.
 for side in [-1,1]:
  x=.145*side;z=Z+2.781
  f.rod((x,-.137,z),(x,.159,z),.079,DARK,16,.823,.226)
  path=[]
  for t in seq(0.,2.91*pi,36):
   r=.093-.0083*t
   path.append((x+side*r*sin(t),z+r*cos(t)))
  f.tube(path,.168,.013,RAW,7,.965,.168)
  f.rod((x,.126,z),(x,.182,z),.023,RAW,9)
 f.block(-.221,.221,Z+2.846,Z+2.895,-.189,.188,RAW,.937,.193)
 m.lathe(p,[(Z+2.841,.182),(Z+2.901,.213),(Z+2.919,.196),(Z+2.983,.222),(Z+3.024,.235),(Z+3.077,.249),(Z+3.085,.217),(Z+3.116,.249),(Z+3.185,.281),(Z+3.208,.319),(Z+3.272,.331),(Z+3.3,.372),(Z+3.341,.382),(Z+3.353,.349),(Z+3.371,.342),(Z+3.409,.404),(Z+3.474,.411),(Z+3.504,.439),(Z+3.579,.444),(Z+3.606,.412),(Z+3.628,.445),(Z+3.661,.462),(LEDGE,.462)],RAW,21,.913,.227)
 for i in range(16):
  b=a+i*pi/8
  bloom(m,(*point(b,.213,p),Z+3.018),b,.086,RAW,.847,.218,1)
  m.ball((*point(b,.201,p),Z+2.948),.031,RAW,7,5,.879,.281,rz=.043)
 for k in range(28):
  q=point(a+k*tau/28,.431,p)
  m.cyl(q,Z+3.509,Z+3.585,.011,DARK,6,.858,.219)
 # The projecting turrets are assembled from drum segments, in staggered
 # bond. Set exposed lime about five millimetres behind their faces.
 m.cyl(p,LEDGE-.092,CAP-.061,.435,LIME,72,.911,.287)
 for k in range(4):
  h=(CAP-LEDGE-.062)/4
  z=LEDGE+h*k
  theta=a+(.241 if k%2 else -.573)+.126*sin(2.293*k)
  for i in range(3):
   r=.441+R.uniform(-.001,.002)
   b=theta+tau*i/3
   outline=[p,*arc(p[0],p[1],r,19,b+.012,b+tau/3-.012)]
   start=len(m.f)
   m.shell([[(x,y,Z1)for x,y in outline]for Z1 in (z+.005,z+h-.005)],RAW,R.uniform(.781,1.063),R.uniform(.213,.307))
   m.round.append((start+2,len(m.f)-2))
 m.lathe(p,[(CAP-.108,.433),(CAP-.079,.451),(CAP-.052,.454),(CAP-.027,.493),(CAP+.016,.494),(CAP+.047,.469),(CAP+.053,.449)],MOSS,24,.921,.268)
 # Hollow stone spout with a half-round channel, moulded lips and corbel.
 for n in range(2):
  q=.44 if n==0 else .761
  row=[(-.081,.09),(-.079,.139),(-.059,.139)]+arc(0,.134,.057,11,pi,2*pi)+[(.06,.139),(.079,.139),(.081,.09)]+arc(0,.089,.081,11,0,-pi)
  ring=[f.pos(x,q,LEDGE+h-(.027 if n else 0))for x,h in row]
  if not n:rings=[ring]
  else:rings.append(ring)
 m.shell(rings,RAW,.735,.281)
 pylon(f,0,.49,LEDGE-.041,[(0,.091,-.123,-.043),(.041,.122,-.079,.03),(.073,.149,-.061,.091)],DARK,.818,.261)

def bay(m,a,door):
 f=axis(m,a,CORE,CROSS);L=CORE*tan(pi/8);R=rng('cross',a)
 z=Z+.478;r=.544
 P=box(-L,z,L,SPR+.823)
 Q=Polygon([(-r,z-.021),(r,z-.021)]+arc(0,SPR,r,21))
 def laid(P,d,t):
  f.poly(P,-.373,d-.007,LIME,.811,.261)
  for k in range(10):
   y=z+.28*k
   x=-L-.039
   while x<L-.002:
    v=x+R.uniform(.467,.992)
    if v>L-.261:v=L+.039
    skin=P.intersection(box(x+.005,y+.006,v-.005,y+.275))
    if not skin.is_empty and skin.area>.001:
     f.poly(skin,d-.09,d+R.uniform(-.003,.005),RAW,t*R.uniform(.713,1.167),R.uniform(.178,.318))
    x=v
 laid(P.difference(Q),.059,.96)
 if not door:
  P=Q.difference(Point(.0,SPR+.261).buffer(.166,quad_segs=6))
  laid(P,-.023,.937)
  f.rod((0,-.256,SPR+.261),(0,-.094,SPR+.261),.187,RAW,24,.868,.321)
  f.tube(ngon(0,SPR+.261,.164,28),-.018,.021,RAW,7,1.021,.193,True)
  f.tube(ngon(0,SPR+.261,.19,28),-.016,.018,RAW,7,.929,.192,True)
  f.beam((-.596,Z+.609),(.596,Z+.609),-.06,.024,.126,RAW,.88,.302)
  mould(f,-.61,.61,SPR-.055,.38,RAW,-.018,'string',.925,.22)
 else:
  # Thick jamb, ledges and a recessed boarded door. The small marks in the
  # lunette use surviving words of the 1885 Latin dedication. Between
  # them the worn middle lines are suggested with broken strokes.
  f.poly(Q.intersection(box(-r,SPR-.058,r,SPR+r+.026)),-.364,-.033,RAW,.937,.162)
  mould(f,-.618,.618,SPR-.099,.874,RAW,.002,'drip',.926,.19)
  f.block(-.572,.572,z,SPR-.084,-.352,-.198,'umber',.719,.206)
  for j in range(9):
   x=-r+j*(2*r/9)
   f.block(x+.003,x+2*r/9-.003,z+.009,SPR-.102,-.233,-.16,'kirk_fumed',R.uniform(.716,.958),.286)
  for y in [Z+.759,Z+1.496,Z+2.077]:
   f.block(-.598,.435,y-.033,y+.035,-.161,-.143,'iron',.894,.264)
   for x in seq(-.519,.398,8):
    m.ball(f.pos(x,-.141,y),.012,'railblack',7,4)
  for s in [-1,1]:
   f.block(s*.518-.038,s*.518+.038,z-.009,SPR-.061,-.216,-.103,RAW,.939,.264)
  f.tube(ngon(.322,Z+1.461,.064,16),-.119,.012,'iron',7,.913,.224,True)
  f.rod((.322,-.185,Z+1.521),(.322,-.091,Z+1.521),.024,'iron',8)
  # The ledges are studded. Vertical pins follow the board joints.
  for u in seq(-.431,.433,8):
   for h1 in seq(z+.107,SPR-.197,11):
    if min(abs(h1-v)for v in [Z+.759,Z+1.496,Z+2.077])<.061:continue
    f.rod((u,-.165,h1),(u,-.142,h1),.013,'iron',8,.879,.162,r2=.009)
  for h1,s,w in [(.394,'DEO  ·  GRATIAS',.251),
                 (.351,'VETVSTVM  ·  MONVMENTVM  ·  CRVCEM  ·  BVRCI',.588),
                 (.306,'EDINENSIS  ·  PVBLICIS  ·  MVNERIBVS  ·  AB  ·  ANTIQVO',.724),
                 (.089,'A  ·  S  ·  MDCCCLXXXV  ·  DIE  ·  NOVEMBRIS  ·  XXIV',.701)]:
   f.sign(s,.0,-.033,SPR+h1,w,.026,DARK,font='carved',tracking=1.027,extrude=.0036)
  for h in [.133,.176,.219,.263]:
   l=sqrt(.47**2-h*h)
   x=-l
   while x<l-.071:
    for k in range(R.randint(4,9)):
     if x>l:break
     if R.random()<.831:
      height=R.uniform(.017,.026)
      f.beam((x,SPR+h-height*.46),(x+.002,SPR+h+height*.54),-.037,-.03,.004,DARK,.764,.242)
      f.beam((x,SPR+h+.009),(x+.007,SPR+h+R.uniform(.002,.011)),-.037,-.03,.004,DARK,.764,.242)
     x+=R.uniform(.008,.014)
    x+=R.uniform(.009,.022)
 for s in [-1,1]:
  m0=s*.601
  for y1,y2 in zip(seq(z,SPR,8),seq(z,SPR,8)[1:]):
   f.block(m0-.064,m0+.064,y1+.003,y2-.003,-.186,.128,RAW,R.uniform(.893,1.035),.233)
  mould(f,m0-.093,m0+.093,SPR-.073,.535,RAW,.103,'string',.929,.232)
 voussoirs(f,arc(0,SPR,r,13),arc(0,SPR,r+.125,13),RAW,.132,-.117,.937,.031)
 curve=arc(0,SPR,r+.064,28)
 roc(f,curve,.113,.154,RAW,.938,.201,rich=1)
 f.extrusion([(-.075,SPR+.53),(.076,SPR+.53),(.121,SPR+.854),(-.124,SPR+.854)],.028,.207,RAW,.976,.164)
 f.extrusion([(-.05,SPR+.551),(.052,SPR+.551),(.092,SPR+.822),(-.093,SPR+.822)],.167,.221,RAW,.949,.194)

def post(out,path):
 p=CROSS
 with out.begin(path,'The shaft  ·  raised octagonal capital and leafwork',.004)as m:
  profile=[(LEDGE-.067,.629),(LEDGE+.132,.623),(LEDGE+.234,.552),(LEDGE+.846,.536),(CAP-.117,.457),(CAP+.097,.444),(CAP+.143,.359),(CAP+.192,.347),(CAP+.223,.297),(CAP+.299,.273),(CAP+.347,.312),(CAP+.388,.309),(CAP+.416,.229)]
  m.lathe(p,profile,RAW,8,.879,.287,A0+pi/8)
  m.cyl(p,CAP+.23,STAFF+.083,.202,DARK,8,.929,.222,phase=A0+pi/8)
  for i,(z,h)in enumerate(zip(seq(CAP+.393,STAFF,6),seq(CAP+.393,STAFF,6)[1:])):
   r=.238-.0042*i
   m.cyl(p,z+.003,h-.002,r,RAW,8,.881+.052*cos(i*2.452),.292-.019*i,phase=A0+pi/8,r2=r-.0037)
  m.lathe(p,[(STAFF+h,r)for h,r in [(-.042,.214),(.034,.249),(.067,.286),(.102,.312),(.117,.303),(.136,.358),(.194,.365),(.228,.346),(.251,.317),(.471,.321),(.508,.363),(.558,.367),(.593,.356),(.615,.39),(.652,.382),(.679,.316),(.729,.266),(.761,.237),(.797,.29),(.826,.292),(.873,.247)]],DARK,8,.949,.211,A0+pi/8)
  for i in range(8):
   a=A0+i*pi/4
   f=axis(m,a,.293,p)
   for t in [-.067,.063]:
    bloom(m,f.pos(t,.027,STAFF+.273),a,.163,RAW,.971,.193,1)
    bloom(m,f.pos(t,.041,STAFF+.361),a,.118,RAW,.945,.188,1)
   rosette(f,0,STAFF+.332,.063,.051,RAW,.925)
   f.beam((-.084,STAFF+.544),(.083,STAFF+.544),.033,.064,.026,RAW,.967,.185)

def mercat(out,key):
 path=out.group(key+' / Mercat Cross','The eight-sided 1885 proclamation platform, glazed heraldic shields, unicorn and flagstaff. Exterior model only.',HES='LB27792',OSM='164545444')
 drum(out,path)
 for i in range(8):
  a=A0+i*pi/4;b=a+pi/8
  joint(out,path,'ionic corner','Angle-round  ·  Ionic volutes and stone spout',(*point(b,PIER,CROSS),Z),b,lambda m:corner(m,b),bevel=.004)
  joint(out,path,('mercat',i==4),'East door'if i==4 else'Blind archivolt  ·  inset circular panel',(*CROSS,Z),a,lambda m:bay(m,a,i==4),bevel=.005)
 post(out,path)
 for i in range(8):
  a=A0+(i-1)*pi/4
  title=['Ireland','Leith','Canongate','University of Edinburgh','England','City of Edinburgh','Scotland','Royal Arms'][i]
  with out.begin(path,'Roundel %d  ·  %s'%(i+1,title),.0013)as m:
   insignia(axis(m,a,PARAPET,CROSS),LEDGE+.506,i)
 with out.begin(path,'Unicorn  ·  saltire and arms of Scotland')as m:
  unicorn(axis(m,A0-pi/2,0,CROSS),SEAT)

class Relief:
 """Low-relief enamel, raised plaster and gilded strips on an upright face."""
 def __init__(self,f,z):
  self.f=f;self.m=f.m;self.z=z
 def dot(self,x,z,d,r,ma,h=None):
  self.m.ball(self.f.pos(x,d,self.z+z),r,ma,8,4,.963,.17,rz=h)
 def line(self,p,d,r,ma,close=False):
  self.f.tube([(x,self.z+z)for x,z in p],d,r,ma,6,.976,.175,close)
 def cut(self,p,b,d,ma):
  v=Polygon([(x,self.z+z)for x,z in p]).buffer(0)
  self.f.poly(v,b,d,ma,.971,.192)
 def tile(self,x,y,r,d,ma):
  self.f.rod((x,d-.029,self.z+y),(x,d,self.z+y),r,ma,36,.92,.196)
 def shield(self,x,z,w,h,d,colour,edge=GOLD):
  pts=[(-.481,.477),(-.296,.439),(0,.484),(.319,.439),(.496,.465),(.432,-.137),(.401,-.237),(.263,-.361),(.0,-.502),(-.251,-.37),(-.39,-.247),(-.428,-.146)]
  q=[(x+a*w,z+b*h)for a,b in pts]
  self.cut(q,d-.029,d,colour)
  if edge:self.line(q,d+.002,.023*w,edge,True)
 def crown(self,x,z,w,d):
  def q(p):return [(x+a*w,z+b*w)for a,b in p]
  pts=q([(-.442,.0),(-.538,.244),(-.369,.366),(-.202,.374),(0,.447),(.221,.378),(.391,.371),(.544,.258),(.433,0)])
  self.cut(pts,d-.021,d,RED)
  self.line(pts,d,.027*w,GOLD,True)
  band=q([(-.451,.029),(-.219,.053),(.0,.071),(.231,.053),(.451,.029)])
  self.line(band,d+.008,.042*w,PEARL)
  self.line([(a,b+.026*w)for a,b in band],d+.011,.015*w,GOLD)
  for u in [-.468,-.243,0,.244,.467]:
   p=q([(u*.88,.078),(u,.183),(1.03*u,.256),(u,.318)])
   self.line(p,d+.019,.025*w,GOLD)
   self.dot(*p[2],d+.03,.034*w,IVORY)
   self.line(q([(u-.064,.202),(u,.252),(u+.064,.219)]),d+.021,.018*w,GOLD)
  self.dot(x,z+.456*w,d+.006,.046*w,GOLD)
  self.line(q([(0,.458),(0,.568)]),d,.026*w,GOLD)
  self.line(q([(-.054,.513),(.054,.513)]),d,.021*w,GOLD)
  from kirk_relief import tiara
  tiara(self,x,z,w,d)
 def lion(self,x,z,w,d,ma=GOLD,rampant=False):
  if w>.167:
   from kirk_relief import rampant as ramp,passant
   return (ramp if rampant else passant)(self,x,z,w,d,ma)
  def q(p):return [(x+a*w,z+b*w)for a,b in p]
  def trace(p,t=.036):self.line(q(p),d,t*w,ma)
  if not rampant:
   trace([(-.281,.013),(-.108,.054),(.037,.032),(.166,.043),(.229,.079)],.061)
   trace([(-.317,.026),(-.372,-.049),(-.434,-.033),(-.47,-.077)],.028)
   trace([(-.206,.023),(-.183,-.078),(-.274,-.107),(-.335,-.104)],.032)
   trace([(.099,.036),(.126,-.074),(.213,-.082),(.186,-.127)],.026)
   trace([(.166,.042),(.245,-.019),(.315,-.012),(.317,-.079),(.368,-.062)],.027)
   trace([(.213,.063),(.348,.069),(.438,.168),(.362,.233),(.187,.199),(.022,.174),(-.066,.214),(.013,.162)],.025)
   self.dot(x-.274*w,z+.064*w,d,.092*w,ma)
   self.dot(x-.334*w,z+.056*w,d+.027,.038*w,ma)
  else:
   trace([(-.124,.252),(-.079,.139),(-.098,.022),(.076,-.103),(.079,-.191)],.091)
   trace([(-.155,.162),(-.261,.188),(-.304,.353),(-.392,.312)],.043)
   trace([(-.126,.095),(-.218,.022),(-.326,.082),(-.385,.038)],.036)
   trace([(.06,-.116),(-.036,-.156),(-.153,-.187),(-.137,-.306),(-.211,-.301)],.047)
   trace([(.072,-.143),(.169,-.227),(.191,-.318),(.083,-.397)],.046)
   trace([(.067,-.128),(.21,-.093),(.326,.067),(.234,.199),(.192,.323),(.085,.352),(.212,.189),(.349,.217),(.37,.318)],.041)
   self.dot(x-.139*w,z+.261*w,d,.1*w,ma)
   self.dot(x-.218*w,z+.227*w,d+.007,.064*w,ma)
   for j in range(6):
    u=math.pi*j/3
    self.dot(x+w*(-.121+.095*cos(u)),z+w*(.274+.09*sin(u)),d,.037*w,ma)
 def castle(self,x,z,w,d):
  self.cut([(x-.479*w,z-.347*w),(x+.471*w,z-.337*w),(x+.262*w,z-.1*w),(x-.269*w,z-.106*w)],d-.016,d,'granite')
  for i in [-1,0,1]:
   h=.191 if i else .313
   l=x+w*(i*.211-.091);r=l+.182*w
   t=z+w*h
   self.cut([(l-.022*w,z-.158*w),(r+.021*w,z-.16*w),(r,t),(l,t)],d-.013,d,BLACK)
   for j in range(3):
    X=l+.09*w*j
    self.cut([(X-.019*w,t-.05*w),(X+.019*w,t-.05*w),(X+.019*w,t+.041*w),(X-.019*w,t+.041*w)],d-.012,d+.009,BLACK)
   self.line([((l+r)*.5,t-.114*w),((l+r)*.5,t-.039*w)],d+.004,.013*w,PEARL)
   if not i:
    self.line([(x,t),(x,t+.126*w)],d,.008*w,BLACK)
    self.cut([(x,t+.105*w),(x+.107*w,t+.093*w),(x,t+.054*w)],d,d+.014,RED)
    self.f.poly(head(x,self.z+z-.142*w,.081*w,self.z+z+.016*w,.046*w,6),d-.003,d+.011,IVORY)
 def laurel(self):
  for side in [-1,1]:
   a=arc(0,0,.321,14,-.819,.779)
   self.line([(x*side,z)for x,z in a],.061,.008,GREEN)
   for j,(x,z)in enumerate(a):
    for g in [-1,1]:
     q=(x+.034*g-.07*z,z+.021+.013*g)
     self.line([(side*x,z),(side*q[0],q[1])],.066,.008,GREEN)
     self.dot(side*q[0],q[1],.069,.011,GREEN,.022)
def insignia(f,z,i):
 e=Relief(f,z);m=f.m
 # Thin gold rim and a stone fillet. The medallion is seated in a dark well.
 f.rod((0,-.027,z),(0,.036,z),.463,RAW,39,.92,.182)
 f.tube(ngon(0,z,.453,47),.037,.021,DARK,7,.873,.196,True)
 f.tube(ngon(0,z,.435,47),.053,.009,GOLD,7,.979,.167,True)
 e.tile(0,.0,.423,.04,'kirk_soot'if i!=5 else PEARL)
 if i in (0,2,4,6,7):
  if i!=7:
   from kirk_relief import leaves
   leaves(e,i)
  colour=[BLUE,IVORY,RED,BLUE,RED,IVORY,GOLD,RED][i]
  e.shield(0,-.072,.49,.531,.078,colour)
  e.crown(0,.171,.422,.079)
 if i==0:
  # The Irish harp.
  e.line([(-.123,.071),(-.076,-.127),(.016,-.243),(.157,.109),(.056,.062),(-.051,.087),(-.122,.075)],.091,.022,GOLD)
  for j in range(10):
   v=j*.023
   e.line([(-.094+v,.066),(-.039+v*.686,-.139-v*.183)],.092,.004,IVORY)
  e.dot(-.111,.08,.107,.031,GOLD)
 elif i==1:
  # Leith's ship and the two masts, with ears of grain to either side.
  e.shield(0,.029,.451,.563,.062,IVORY,PEARL)
  e.laurel()
  e.cut([(-.223,-.073),(.233,-.069),(.127,-.179),(.01,-.212),(-.127,-.18)],.064,.088,'umber')
  e.line([(-.183,-.131),(-.07,-.17),(.12,-.161),(.179,-.126)],.09,.016,BLUE)
  for s in [-1,1]:
   e.line([(.135*s,-.083),(.161*s,.148),(.027*s,.026)],.086,.008,BLACK)
   for u in [.08,.156,.229]:e.line([(.161*s,.117),(u*s,-.081)],.084,.004,BLACK)
   e.cut([(.16*s,.15),(.226*s,.128),(.16*s,.116)],.073,.094,RED)
   for j in range(7):
    a=-.467+.176*j
    e.dot(.31*s*cos(a),.322*sin(a),.081,.016,GOLD,.032)
  e.line([(0,-.108),(0,.159)],.098,.036,BLUE)
  e.dot(0,.12,.104,.042,GOLD)
  e.line([(-.283,-.157),(-.168,-.243),(0,-.291),(.17,-.25),(.282,-.152)],.072,.039,PEARL)
  f.sign('PERSEVERE',.0,.108,z-.261,.337,.038,BLACK,font='carved',extrude=.003)
 elif i==2:
  # Stag's head and cross of Canongate.
  e.line([(0,-.226),(-.068,-.117),(.026,-.019),(.111,-.007)],.109,.044,GOLD)
  for s in [-1,1]:
   e.line([(.008,.016),(.09*s,.044),(.109*s,.117),(.127*s,.137)],.102,.012,GOLD)
   for j in range(3):
    h=.057+j*.032
    e.line([(.094*s,h),(.15*s,h+.034)],.102,.008,GOLD)
   e.line([(s*.059,-.159),(s*.151,-.219),(s*.133,-.278)],.089,.014,GOLD)
  e.line([(0,-.007),(0,.138)],.109,.012,IVORY)
  e.line([(-.046,.096),(.046,.096)],.106,.013,IVORY)
 elif i==3:
  # University of Edinburgh. Book and thistle, saltire and castle.
  e.laurel();e.tile(0,0,.291,.063,IVORY)
  for s in [-1,1]:
   e.line([(s*.202,-.196),(-s*.202,.196)],.088,.041,BLUE)
  e.cut([(-.116,-.077),(.117,-.077),(.116,.073),(-.116,.072)],.084,.104,GOLD)
  e.line([(0,-.065),(0,.066)],.109,.007,'umber')
  for s in [-1,1]:
   for j in range(3):
    h=-.036+.035*j
    e.line([(.02*s,h),(.09*s,h+.013)],.112,.005,BLACK)
  e.castle(0,-.211,.247,.074)
  e.dot(0,.219,.096,.04,GREEN,.064)
 elif i==4:
  for k in range(3):
   e.lion(-.002,.052-.133*k,.327-k*.036,.102,GOLD)

 elif i==5:
  # City arms above the access door.
  from kirk_relief import city
  city(e)
 elif i==6:
  e.shield(0,-.072,.423,.478,.088,GOLD,RED)
  e.lion(-.002,-.067,.411,.112,RED,True)
 else:
  e.shield(-.098,.033,.185,.197,.092,GOLD)
  e.shield(.097,.034,.177,.192,.092,RED)
  e.shield(-.079,-.138,.163,.193,.088,BLUE)
  e.shield(.077,-.138,.166,.193,.088,GOLD)
  for s in [-1,1]:e.lion(.086*s,-.046-.078*s,.124,.109,RED,True)
  from kirk_relief import supporters
  supporters(e)
  e.line([(-.142,-.077),(-.112,-.077),(-.077,-.085),(-.051,-.072),(-.093,-.189),(-.118,-.17),(-.142,-.077)],.108,.007,GOLD)
  for k in range(5):
   u=-.129+.014*k
   e.line([(u,-.078),(u*.552-.039,-.139-.007*k)],.109,.002,IVORY)
  for h in [-.001,.043,.091]:e.lion(.084,h,.126,.104,GOLD)

def unicorn(f,z):
 g=Figure(f,z,1.,IVORY)
 # Seated flanks, rising neck and a raised foreleg. The other limb is buried
 # behind the arms of Scotland and reappears at the edge of the shield.
 g.V([(-.012,-.032,-.01,.161,.167),(.01,-.034,.146,.169,.184),(-.017,-.038,.344,.146,.164),(.002,-.016,.54,.139,.142),(-.005,-.031,.656,.109,.118),(-.011,-.039,.736,.102,.109),(-.021,-.004,.841,.094,.096)],18,3,.021,1.012)
 for s in [-1,1]:
  g.V([(.091*s,-.048,.296,.063),(.123*s,-.049,.216,.091,.102),(.162*s,-.034,.141,.069,.086),(.148*s,-.13,.079,.043),(.133*s,.06,.048,.029),(.124*s,.156,.03,.035)],12,3,.035,.981)
  g.V([(.124*s,.113,.029,.032),(.124*s,.166,.021,.037),(.126*s,.191,.011,.041)],9,2,.027,.968,GOLD)
 g.V([(-.03,-.058,.776,.084,.087),(-.022,.021,.863,.086,.088),(-.044,.092,.849,.077,.084),(-.07,.152,.797,.042,.054),(-.088,.217,.756,.048,.047),(-.101,.227,.734,.022,.019)],14,3,.031,1.031)
 for side in [-1,1]:
  g.V([(-.014+.049*side,-.021,.884,.029,.027),(-.005+.069*side,-.033,.952,.016,.026),(.011+.076*side,-.034,.983,.003,.005)],10,2,.024,.97)
  g.B((-.042+.068*side,.082,.844),.011,.009,.91,BLACK)
  g.V([(-.046+.062*side,.054,.881,.007),(-.043+.076*side,.073,.867,.011),(-.055+.077*side,.099,.862,.008),(-.069+.055*side,.118,.858,.004)],8,2,.012,.959)
  g.V([(-.03+.059*side,.061,.809,.023),(-.036+.053*side,.104,.783,.018),(-.061+.056*side,.143,.759,.014),(-.085+.051*side,.195,.731,.012)],9,3,.028,.951)
  g.B((-.094+.031*side,.232,.75),.008,.008,.933,BLACK)
  g.L([(-.088+.031*side,.217,.713),(-.087+.04*side,.193,.716),(-.078+.042*side,.148,.731)],.004,.871,BLACK)
 g.V([(-.044,.098,.751,.036),(-.073,.151,.712,.036),(-.093,.203,.701,.029),(-.104,.226,.704,.016)],11,3,.023,.965)
 g.V([(-.098,.197,.703,.019),(-.105,.168,.684,.018),(-.107,.161,.654,.011),(-.108,.176,.64,.004)],8,3,.117,.949,GOLD)
 g.T((-.031,.067,.886),(-.153,.318,1.085),.024,1.01,GOLD,.003,n=10)
 g.V([(.084,.03,.486,.061),(.128,.125,.467,.052),(.127,.218,.507,.034),(.119,.272,.476,.029),(.128,.286,.387,.022)],11,3,.037,.943)
 g.V([(.128,.286,.399,.023),(.135,.292,.37,.03),(.136,.29,.338,.025)],8,2,.023,.989,GOLD)
 g.V([(-.082,.064,.479,.047),(-.118,.116,.391,.033),(-.133,.182,.219,.026),(-.121,.184,.156,.031)],11,3,.029,.943)
 # Collar, chain, mane and curled tail in contrasting painted metal.
 g.L([(.116*sin(a),-.037+.117*cos(a),.644+.028*sin(a))for a in seq(0.,tau,24)[:-1]],.019,.974,GOLD,8,True)
 for j in range(10):
  a=.872+j*.214
  g.V([(.056*sin(a),-.051-.045*cos(a),.936-j*.02,.023),(.083*sin(a),-.105-.044*cos(a),.913-j*.024,.039),(.053*sin(a),-.137-.028*cos(a),.893-j*.024,.028),(.037*sin(a),-.192-.052*cos(a),.867-j*.022,.007)],9,3,.084,.939,GOLD)
 for i in range(13):
  side=sin(i*2.892)
  g.V([(-.026+.069*side,-.077,.919-.013*i,.021),(-.014+.083*side,-.135,.923-.022*i,.022),(-.03+.098*side,-.157,.878-.019*i,.018),(-.023+.119*side,-.127,.853-.019*i,.007)],8,3,.099,.933,GOLD)
 g.V([(.022,-.168,.332,.021),(.098,-.19,.269,.033),(.16,-.196,.177,.026),(.154,-.175,.087,.046),(.162,-.131,.053,.031),(.172,-.129,.108,.012)],11,3,.128,.952)
 for j in range(19):
  u=j/18
  g.B((-.073-.101*sin(u*2.328),-.106+.186*u,.563-.448*u),.011,.013,.928,GOLD,n=6,N=4)
 e=Relief(f,z+.262)
 e.shield(-.016,.0,.347,.481,.222,IVORY,GOLD)
 e.shield(-.016,.0,.296,.434,.236,GOLD,RED)
 e.lion(-.016,.014,.288,.254,RED,True)
 # The slim standard is cast solid, including the white diagonals on both
 # sides. A sculpted tip sits above the saltire.
 g.T((.11,.211,.016),(.116,.289,1.437),.013,.918,'umber',.009)
 g.T((.116,.289,1.408),(.117,.291,1.462),.019,.963,GOLD,.003)
 f.block(-.152,.116,z+1.17,z+1.385,.273,.292,BLUE)
 for q,d in [(.266,.277),(.289,.299)]:
  for s in [-1,1]:
   f.beam((-.142,z+1.276+.092*s),(.111,z+1.276-.092*s),q,d,.036,IVORY,.981,.129)
