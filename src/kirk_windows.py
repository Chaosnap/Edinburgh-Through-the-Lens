"""Lancet windows, flowing Scottish tracery and the blind western niches.
All major openings are cut through the wall. Coupled mouldings on opposite
faces share mesh data. The leaded quarries use metric UVs and a custom material.
"""
from kirk_craft import *
from dataclasses import dataclass
DR='kirk_quarry'
DK='kirk_old'
SM='kirk_soot'
def leaded(f,x,z,w,h,rise,depth=-.409,ma='kirk_stained',n=1,trans=0.):
 # Local UVs run across the whole tracery panel. Each principal light is
 # a separate sheet, with the glazing divided again at the saddle bars.
 # Slight out-of-plumb faces catch different strips of sky from the street.
 bay=w/n
 def uv(u,v):return ((u-x)/bay+.5*n,v-z)
 left=x-w*.5
 headz=h-rise
 # One unbroken rear pane catches all joints between individually tilted
 # sheets. Vertical bars and horizontal saddles cover the meeting edges.
 p=head(x,z-.024,w+.023,h+.027,rise,15)
 v,F=triangulate(p)
 for i,j,k in F.tolist():
  pts=[f.pos(float(u),depth-.049,float(vv))for u,vv in v[[i,j,k]]]
  f.m.face(pts,ma,1.013,.914,[uv(u,vv)for u,vv in v[[i,j,k]]])
 R=rng('saddle bars',n,w,z,h)
 cuts=[v for v in seq(z,h,max(2,round((h-z)/.692))) if v<=headz+.18]
 if len(cuts)<2:return
 if trans and min(abs(u-trans)for u in cuts)>.121 and z<trans<cuts[-1]:cuts=sorted(cuts+[trans])
 for i in range(n):
  u=left+bay*i;v=u+bay
  for lo,hi in zip(cuts,cuts[1:]):
   tint=R.uniform(.832,1.15)
   # Most, though not all, of the upper lights reflect pale grey in winter.
   upper=(lo+hi)*.5>(trans if trans else z+(h-z)*.427)
   grade=R.uniform(.618,.894) if upper else R.uniform(.106,.287)
   dx=R.uniform(-.012,.012)
   dy=R.uniform(-.008,.008)
   d=depth+R.uniform(-.009,.009)
   pts=[f.pos(u,d-dx-dy,lo),f.pos(v,d+dx-dy,lo),f.pos(v,d+dx+dy,hi),f.pos(u,d-dx+dy,hi)]
   f.m.face(pts,ma,tint,grade,[uv(u,lo),uv(v,lo),uv(v,hi),uv(u,hi)])
def cusp(f,x,z,w,h,d,b,ma=DR,mirror=1,detail=1):
 # Double-cusped ogee curves formed by two opposing arcs.
 for sign in [-1,1]:
  a=bez([(x+w*.5*sign,z),(x+w*.469*sign,z+h*.354),(x+w*.141*sign,z+h*.489),(x+w*.181*sign,z+h*.241)],4)
  a+=bez([a[-1],(x+w*.286*sign,z+h*.617),(x+w*.121*sign,z+h*.743),(x,z+h)],5)[1:]
  roc(f,a,b,d,ma,.888,.23,False,0)
  if detail:
   f.m.ball(f.pos(a[4][0],d-.026,a[4][1]),b*.693,ma,5,3,.91,.194)
def ogive(x,z,w,h,n=8):
 a=bez([(x+w*.5,z),(x+w*.5,z+h*.523),(x+w*.079,z+h*.533),(x,z+h)],n)
 return a+[(2*x-i,j)for i,j in a[-2::-1]]
def cell(f,points,d,w,ma=DR,rich=1):
 warped=list(reversed(points))if not Polygon(points).exterior.is_ccw else points
 roc(f,warped,w,d,ma,.906,.207,True,rich)
def stalk(f,x,z,y,w,ma=DR,d=-.083,rich=1):
 roc(f,[(x,z),(x,y)],w,d,ma,.89,.165,False,rich)
def quart(f,x,z,r,d,w,n=4,ma=DR,phase=pi/2,detail=0):
 p=quatrefoil(x,z,r,n,phase,12 if detail else 8)
 g=list(p.exterior.coords[:-1])
 cell(f,g,d,w,ma,detail)

def burns(f,x,z,w,h,s,d,detail):
 # The tracery in the central gables. The fork and countercurves above the
 # five lights were studied through the west and north windows. Coordinates
 # are measured from the springing line in fractions of width and rise.
 from shapely.geometry import LineString,Point
 r=w*.5;R=(r*r+h*h)/(2*r)
 def point(a,b):
  edge=r-R+sqrt(max(.0,R*R-(b*h)**2))
  return (x+np.sign(a)*min(abs(w*a),max(.0,edge-.012)),z+b*h)
 for j in range(-2,3):
  v=abs(j)
  u=x+j*w/5
  high=h*(.241 if not v else .161 if v==1 else .156)
  # The bottom curves share a starting tangent with the straight mullions.
  p=spring(u,z,w*.1,high,9)
  roc(f,p,s,d,DR,.948,.237,False,1)
  if v:
   cusp(f,u,z-.057,w*.179,high*.941,d-.016,s*.485,DR,detail=1)
  else:
   cusp(f,u,z-.083,w*.182,high*.952,d-.016,s*.481,DR,detail=1)
 for side in [-1,1]:
  guides=[]
  def shoot(P,width=1.,inner=False,ma=DR,t=.955):
   ctrl=[point(side*a,b)for a,b in P]
   if inner:
    # Land each short foliate cusp exactly in the weathering of its roll.
    start=Point(ctrl[0])
    parent=min(guides,key=lambda g:g.distance(start))
    node=parent.interpolate(parent.project(start))
    ctrl[0]=(node.x,node.y)
   q=bez(ctrl,11 if not inner else 7)
   if not inner:guides.append(LineString(q))
   roc(f,q,s*width,d-.021*inner,ma,t,.172,False,int(not inner))
   return q
  stem=(.0,.241);base=(.2,.161);outer=(.4,.156)
  joint=(.153,.382);neck=(.193,.611);bud=(.177,.824)
  shoulder=(.299,.39);tip=(.0,.646);high=(.0,.434)
  # Side branches spring from the points of the outermost two lancets.
  for P in [
    [outer,(.314,.209),(.294,.293),shoulder],
    [base,(.287,.226),(.31,.302),shoulder],
    [shoulder,(.261,.544),(.222,.511),neck],
    [shoulder,(.324,.489),(.353,.535),(.413,.61)],
    [base,(.153,.229),(.14,.29),joint],
    [joint,(.163,.437),(.205,.565),neck],
    [stem,(.052,.258),(.104,.317),joint],
    [high,(.029,.539),(.171,.53),neck],
    [neck,(.191,.673),(.193,.764),bud],
    [tip,(.024,.736),(.053,.721),(.088,.764)],
    [(.088,.764),(.117,.799),(.139,.778),bud],
    [neck,(.235,.512),(.275,.512),(.353,.58)]]:
   shoot(P)
  # The very small hanging tongues cast separate shadows on the glazing.
  for P in [
    [(.189,.192),(.161,.194),(.151,.207),(.143,.222)],
    [(.279,.257),(.247,.244),(.239,.252),(.234,.269)],
    [(.28,.38),(.266,.444),(.252,.433),(.236,.412)],
    [(.231,.528),(.255,.538),(.247,.56),(.242,.563)],
    [(.032,.259),(.078,.247),(.078,.265),(.075,.289)],
    [(.128,.329),(.126,.365),(.106,.368),(.096,.352)],
    [(.15,.562),(.153,.609),(.131,.608),(.122,.59)],
    [(.099,.757),(.125,.706),(.142,.698),(.148,.718)],
    [(.047,.507),(.055,.548),(.071,.564),(.08,.545)],
    [(.337,.319),(.333,.369),(.352,.384),(.365,.363)],
    [(.368,.52),(.33,.499),(.333,.483),(.35,.473)]]:
   shoot(P,.639,True,DR,.934)
  # The apex is a small trefoil with two distinctly projecting cusps.
  top=bez([point(.0,.642),point(.021*side,.698),point(.07*side,.698),point(.042*side,.777)],8)
  top+=bez([top[-1],point(.121*side,.782),point(.084*side,.901),point(.035*side,.874)],8)[1:]
  top+=bez([top[-1],point(.062*side,.951),point(.021*side,.978),point(.0,.992)],6)[1:]
  roc(f,top,.849*s,d,DR,.946,.193,False,1)
 roc(f,[point(.0,.234),point(.0,.646)],s*.923,d,DR,.965,.176,False,1)
def reticulated(f,x,z,w,h,rise,n,s,d,variant,detail):
 # A continuous network of leaf-shaped mouchettes. Measure the clear width
 # against the intrados of the enclosing arch, including the topmost nodes.
 R=w*.5;circle=(R*R+rise*rise)/(2*R)
 def edge(y):return max(0,min(R,R-circle+sqrt(max(0,circle*circle-(y-z)*(y-z)))))
 bay=w/n
 h1=rise*.208 if n>=4 else rise*.273
 for u in [x-R+bay*(j+.5)for j in range(n)]:
  roc(f,spring(u,z,bay*.5,h1,6),s,d,DR,.932,.166,False,detail)
  cusp(f,u,z-.034,bay*.773,h1*.896,d-.027,s*.451,DR,detail=detail)
 # The shoulder pairs rise from the junction of successive ogees and divide
 # the head into ascending compartments rather than imposing a grid.
 if n==5:
  # The larger trellis is assembled as a network of connected branch pairs.
  # Upper leaves issue from the tips of lower ones and die into the hood.
  for side in [-1,1]:
   def p(u,v):return (x+side*min(w*u,max(.0,edge(z+v*rise)-s*.17)),z+v*rise)
   def shoot(k,alpha=1.,dim=.0):
    p0=bez([p(*a)for a in k],8)
    roc(f,p0,s*alpha,d-dim,DR,.952,.182,False,detail)
   # All endpoints land in other stone. The four cusp points are free.
   J=(.247,.414);Q=(.162,.631);A=(0,.405);B=(0,.637);T=(0,.836)
   for path in [
    [(.4,.205),(.381,.326),(.276,.27),J],
    [(.2,.205),(.211,.285),(.245,.338),J],
    [(.2,.205),(.142,.326),(.047,.302),A],
    [J,(.23,.531),(.067,.469),B],
    [J,(.283,.567),(.342,.571),(.39,.482)],
    [J,(.209,.513),(.188,.527),Q],
    [Q,(.125,.716),(.032,.688),T],
    [Q,(.211,.761),(.258,.686),(.28,.691)],
    [(0,.205),(.018,.309),(.016,.314),A],
    [A,(.161,.484),(.123,.543),B],
    [B,(.085,.717),(.085,.75),T],
    [T,(.088,.913),(.021,.913),(0,.995)]]:
    shoot(path)
   for p0 in [
    [(.396,.201),(.334,.236),(.329,.31),(.316,.279)],
    [(.195,.203),(.14,.235),(.101,.305),(.095,.271)],
    [(.24,.417),(.169,.439),(.164,.49),(.151,.449)],
    [(.0,.406),(.052,.451),(.049,.513),(.075,.476)],
    [Q,(.096,.626),(.089,.67),(.086,.641)]]:
    shoot(p0,.611,.021)
  if variant in ('west','north'):
   rosette(f,x,z+.865*rise,d-.076,.12,DK)
 else:
  if n==2:
   loop=ogive(x,z+rise*.294,w*.608,rise*.684,8)
   low=bez([loop[-1],(x-w*.194,z+rise*.164),(x+w*.194,z+rise*.164),loop[0]],8)
   cell(f,loop+low[1:-1],d,s*.91,DR,detail)
   quart(f,x,z+rise*.529,.223*w,d-.024,s*.673,3,DR)
  elif n==3:
   for sign in [-1,1]:
    mid=x+sign*w*.198
    a=bez([(x+sign*w*.333,z+rise*.264),(x+sign*w*.376,z+rise*.414),(x+sign*w*.19,z+rise*.489),(mid,z+rise*.739)],8)
    b=bez([a[-1],(x+sign*w*.183,z+rise*.602),(x+sign*w*.071,z+rise*.61),(x+sign*w*.046,z+rise*.393)],6)
    c=bez([b[-1],(x+sign*w*.041,z+rise*.319),(x+sign*w*.151,z+rise*.208),(x+sign*w*.168,z+.012)],6)
    roc(f,a+b[1:]+c[1:],s,d,DR,.941,.173,False,detail)
    q=bez([(mid,z+rise*.227),(mid+sign*.159*w,z+rise*.343),(mid+sign*.072*w,z+rise*.443),(mid,z+rise*.576)],5)
    q+=bez([q[-1],(mid-sign*.026*w,z+rise*.466),(mid-sign*.107*w,z+rise*.422),(mid,z+rise*.227)],5)[1:-1]
    cell(f,q,d-s*.18,s*.661,DR,0)
    q=bez([(x+sign*w*.26,z+rise*.468),(x+sign*w*.364,z+rise*.499),(x+sign*w*.399,z+rise*.507)],5)
    roc(f,q,s*.595,d-.053,DR,.931,.246)
   q=bez([(x,z+rise*.267),(x+w*.009,z+rise*.513),(x+w*.144,z+rise*.502),(x+w*.156,z+rise*.676)],7)
   q+=bez([q[-1],(x+w*.159,z+rise*.79),(x+w*.036,z+rise*.843),(x,z+rise*.985)],5)[1:]
   cell(f,q+[(2*x-u,v)for u,v in q[-2:0:-1]],d,s*.931,DR,detail)
   quart(f,x,z+rise*.683,w*.146,d-.033,s*.733,4,DR)
  else:
   for sign in [-1,1]:
    a=bez([(x+sign*w*.337,z+.011),(x+sign*w*.212,z+rise*.369),(x+sign*w*.173,z+rise*.577),(x,z+rise*.952)],11)
    roc(f,a,s,d,DR,.947,.19,False,detail)
   quart(f,x,z+rise*.552,w*.181,d-.029,s*.821,4,DR)
def eastern(f,x,z,w,h,rise,n,s,d,detail):
 # The tall light in the east wall has a pair of lobes over a large roundel.
 # Three curvilinear leaves share the roundel, meeting in a little ring.
 bay=w/n
 for k in range(n):
  u=x-w/2+bay*(k+.5)
  roc(f,spring(u,z-.063,bay*.5,bay*(.607 if k in (0,4)else .62),9),s,d,DR,.915,.197,False,detail)
  cusp(f,u,z-.104,bay*.822,bay*.578,d-.023,s*.437,DR,detail=detail)
 R=w*.259;cy=z+rise*.431
 # Circular light and three swept divisions. Two outer elliptical leaves
 # touch the perimeter of the roll at their widest point.
 f.tube(ngon(x,cy,R,48),d-.086,s*.579,DK,8,1.035,.238,True)
 cell(f,ngon(x,cy,R*.994,49),d,s*.909,DR,detail)
 for j in range(3):
  a=pi/2+j*tau/3
  N=(cos(a),sin(a));T=(sin(a),-cos(a))
  def local(u,v):return shift(shift((x,cy),N,v*R),T,u*R)
  for k in [-1,1]:
   path=bez([local(.049*k,.151),local(.181*k,.47),local(.114*k,.701),local(.011*k,.954)],11)
   roc(f,path,s*.785,d-.011,DR,.911,.236,False,1)
   leaf=bez([local(.09*k,.181),local(.137*k,.376),local(.176*k,.441),local(.266*k,.358)],7)
   roc(f,leaf,s*.397,d-.034,DR,.902,.229)
   f.m.ball(f.pos(leaf[-1][0],d-.066,leaf[-1][1]),s*.242,DR,7,4,.911,.232)
  u,v=local(0,.965)
  rosette(f,u,v,d-.084,s*.646,DK,.843)
 cell(f,ngon(x,cy,.164*R,24),d+.012,s*.696,DK,1)
 for sign in [-1,1]:
  def spot(u,v):return x+w*sign*u,z+rise*v
  def roll(points,scale=1.,offset=0.,rich=1):
   p=bez([spot(u,v)for u,v in points],12)
   roc(f,p,s*scale,d-offset,DR,.909,.215,False,rich)
   return p
  # The two upper leaves and their central rolled stem.
  a=bez([spot(.006,.689),spot(-.019,.821),spot(.081,.909),spot(.164,.853)],11)
  a+=bez([a[-1],spot(.272,.739),spot(.155,.641),spot(.006,.689)],11)[1:-1]
  cell(f,a,d,s*.913,DR,1)
  roll([(.001,.683),(.019,.794),(.034,.916),(.0,.992)],.819)
  roll([(.081,.679),(.192,.653),(.215,.634),(.267,.641)],.495,.047)
  roll([(.013,.682),(.018,.719),(.032,.735),(.051,.714)],.395,.029)
  # Outer branches lie between the lancets, the hood and the roundel.
  roll([(.397,.129),(.336,.144),(.244,.163),(.203,.272)],.974)
  roll([(.395,.129),(.413,.224),(.352,.273),(.254,.288)],.941)
  roll([(.204,.252),(.36,.319),(.32,.597),(.164,.851)],1.)
  roll([(.326,.401),(.42,.383),(.431,.325),(.461,.287)],.754,.016)
  roll([(.311,.519),(.311,.631),(.286,.648),(.261,.648)],.512,.032)
  roll([(.099,.0),(.105,.091),(.069,.113),(.006,.127)],.892)
  roll([(.289,.0),(.295,.13),(.241,.174),(.204,.242)],.893)
  roll([(.319,.051),(.338,.161),(.325,.193),(.298,.211)],.474,.022)
def choir(f,x,z,w,h,rise,s,d):
 # Burn's side windows. Three lancets under two horn-like leaves, touching
 # below a single quatrefoil, with a pair of very small cusps either side.
 bay=w/3.
 for u in [x-bay,x,x+bay]:
  roc(f,spring(u,z-.046,bay*.5,rise*.288,8),s,d,DR,.925,.163,False,1)
  cusp(f,u,z-.051,bay*.794,rise*.253,d-.028,s*.434,DR,detail=1)
 for sign in [-1,1]:
  def p(u,v):return x+w*u*sign,z+rise*v
  def cut(pts,factor=1.,depth=0.,rich=1):
   line=bez([p(u,v)for u,v in pts],10)
   roc(f,line,s*factor,d-depth,DR,.911,.209,False,rich)
   return line
  # A complete ogee with a smaller central fillet, curving down to touch
  # the lower group of lancets. Leave unobstructed glass inside its eye.
  a=bez([p(.161,.157),p(.139,.339),p(.381,.261),p(.351,.542)],15)
  b=bez([a[-1],p(.314,.685),p(.081,.686),p(.0,.506)],12)
  c=bez([b[-1],p(.045,.368),p(.143,.361),p(.161,.157)],12)
  cell(f,a+b[1:]+c[1:-1],d,s*.879,DR,1)
  cut([(.01,.503),(.098,.568),(.225,.481),(.351,.564)],.701,.014)
  cut([(.074,.421),(.171,.542),(.185,.46),(.194,.407)],.462,.037)
  cut([(.248,.381),(.284,.412),(.289,.531),(.212,.501)],.462,.031)
  cut([(.32,.612),(.211,.656),(.188,.684),(.149,.761)],.743,.025)
  cut([(.071,.629),(.046,.681),(.049,.694),(.071,.674)],.427,.033)
  cut([(.334,.278),(.43,.298),(.407,.411),(.359,.507)],.738,.008)
  cut([(.334,.274),(.373,.363),(.354,.346),(.331,.334)],.396,.042)
  cut([(.001,.28),(.001,.357),(.041,.373),(.066,.346)],.521,.039)
 quart(f,x,z+.782*rise,.139*w,d+.004,s*.816,4,DR,pi/2,1)
def transom(f,x,h,w,n,s,d,detail):
 f.section(x-w/2,x+w/2,[(d-.331,h-.084),(d+.031,h-.084),(d+.064,h-.04),(d+.061,h+.036),(d+.029,h+.096),(d-.343,h+.096)],DR,.971,.171)
 bay=w/n
 for u in [x-w/2+bay*(j+.5)for j in range(n)]:
  R=bay*.5
  p=ogive(u,h-R*.727,R*1.862,R*.657,7)
  roc(f,p,s*.785,d,DR,.912,.211,False,detail)
  cusp(f,u,h-R*.787,R*1.568,R*.637,d-.043,s*.404,DR,detail=0)
def support(f,x,z,w,h,U,R,detail):
 # Horizontal saddle bars stay behind the tracery and in front of the quarries.
 r=w*.5;t=(r*r+R*R)/(2*r)
 k=max(2,round((h-z)/.692))
 for v in seq(z,h,k)[1:-1]:
  a=r if v<U else max(0,r-t+sqrt(max(0,t*t-(v-U)*(v-U))))
  if a>.026 and v<=U+.18:f.rod((x-a,-.359,v),(x+a,-.359,v),.013 if detail else .011,'pewter',5)
def blind_bay(f,x,z,w,h,U,R):
 # West albany aisle: paired blind niche, partly walled up during Burn's work.
 inner=head(x,z,w,h,R)
 f.poly(inner,-.69,-.601,'kirk_stope',.829,.219)
 rows=seq(z,h,max(2,round((h-z)/.423)))
 for i,(a,b)in enumerate(zip(rows,rows[1:])):
  for k in range(2):
   block=box(x-w*.5+.003+k*w*.5,a+.004,x-.003+k*w*.5,b-.003).intersection(inner)
   f.poly(block,-.637,-.572,'kirk_pale',.943+.109*sin(i*2.026+k),.216+.073*cos(3*i+k))
 y=z+(U-z)*.538;g=w*.24
 for u in [x-g,x+g]:
  f.block(u-w*.213,u+w*.213,z+.109,y-.071,-.658,-.492,'kirk_stope',.714,.329)
  p=f.at(u,-.284)
  f.m.lathe(p,[(z+.062,.118),(z+.223,.153),(z+.241,.089),(y-.231,.081),(y-.19,.137),(y-.038,.153)],DR,8,.954,.236)
  f.block(u-w*.139,u+w*.139,y-.031,y+.152,-.479,-.116,DR,.944,.217)
  q=ogive(u,U,w*.462,R*.582,6)
  roc(f,q,.091,-.088,DR,.912,.166,False,1)
  cusp(f,u,U+.021,w*.409,R*.546,-.127,.064,DR)
  for sign in [-1,1]:
   stalk(f,u+sign*.207*w,y+.041,U+.041,.058,DK,-.127,1)
  for v in [u-w*.211,u+w*.204]:
   stalk(f,v,z+.079,y-.109,.097,DK,-.221,1)
 rosette(f,x,U+.62*R,-.489,w*.144,DK)
 f.section(x-w/2,x+w/2,[(-.697,z-.101),(-.071,z-.101),(-.068,z+.111),(-.642,z+.119)],DK,.94,.211)
@dataclass
class Window:
 x:float
 z:float
 w:float
 h:float
 n:int=3
 kind:str='flow'
 drop:float=0.
 trans:float=0.
 detail:int=1
 @property
 def rise(self):return self.drop or self.w*.707
 def poly(self):return head(self.x,self.z,self.w,self.h,self.rise)
 def model(self,f,link=True):
  # Linked repeated panels, with one editable light per family.
  key=('lancets',self.kind,self.n,self.w,round(self.h-self.z,3),round(self.rise,3),round(self.trans-self.z,3)if self.trans else 0,self.detail)
  if link:
   joint(f.m.out,f.m.path,key,'Tracery  ·  '+self.kind+'  /  '+str(self.n)+' lights',f.pos(self.x,0,self.z),f.angle,lambda m:self.model(f.swap(m),False))
   return
  x,z,w,h,n,kind,d=self.x,self.z,self.w,self.h,self.n,self.kind,self.detail
  R=self.rise;U=h-R
  outer=crown(x,z,w,h,R,10)
  b=.227 if w>3.55 else .187 if w>1.861 else .124
  w0=.328 if w>3.45 else .265 if w>1.9 else .176
  # Deeply splayed jamb, stepped rolls and continuous hood with returned stops.
  arch_trim(f,inflate_path(outer,-b*.292),w0,.079,.516,DR,1.071,2 if d else 1)
  if d:
   hood=inflate_path(outer[1:-1],w0-b*.22)
   roc(f,hood,.091,.139,DK,1.015,.262,False,1)
   for u,v in [hood[0],hood[-1]]:
    f.block(u-.087,u+.087,v-.108,v+.077,-.073,.116,DK,.96,.181)
    f.m.ball(f.pos(u,.116,v-.061),.07,DR,7,4,.939,.141)
  f.section(x-w/2-b*.83,x+w/2+b*.83,[(-.554,z-.209),(.044,z-.218),(.127,z-.181),(.138,z-.115),(-.066,z+.002),(-.523,z+.044)],DK,.89,.239)
  if kind=='blind':
   blind_bay(f,x,z,w,h,U,R)
   return
  leaded(f,x,z,w,h,R,-.407,'kirk_clear'if kind=='clear'else 'kirk_stained',n,self.trans)
  support(f,x,z,w,h,U,R,d)
  bay=w/n;sw=min(.187,bay*.151);D=-.046
  if n==1:
   cusp(f,x,U,w*.899,R*.938,D-.084,w*.063,DR,detail=d)
  else:
   if d:
    for u in [x-w/2+(k+.5)*bay for k in range(n)]:
     f.rod((u,-.371,z),(u,-.371,U+.188),.01,'lead',5,.921,.187)
   for u in seq(x-w/2,x+w/2,n)[1:-1]:
    stalk(f,u,z-.036,U+.063,sw,DR,D,d)
    if d:f.rod((u,D-.279,z+.012),(u,D-.278,U),.072,DK,7,.922,.193)
   if self.trans:transom(f,x,self.trans,w,n,sw,D,d)
   if kind=='east':eastern(f,x,U,w,h,R,n,sw*.93,D,d)
   elif kind=='choir':choir(f,x,U,w,h,R,sw*.859,D)
   elif kind in ('west','north','south'):burns(f,x,U,w,R,sw*.933,D,d)
   else:reticulated(f,x,U,w,h,R,n,sw*.857,D,kind,d)
