"""Waverley Bridge carriage approaches, 1892–1900.
Two real downward ramps, terminating beside the shopping concourse.
Open sections carry white cast-panel parapets. Under cover they give way to
stepped, dentilled ashlar balustrades and carved acanthus scrolls.
"""
from station_lib import *
from dataclasses import dataclass
FLOOR=50.678
@dataclass
class Slope:
 name:str
 start:tuple
 end:tuple
 width:float
 middle:float
 south:bool
 @property
 def f(self):return Wall(None,self.start,self.end)
 @property
 def L(self):return self.f.L
 @property
 def half(self):return self.width*.5
 @property
 def sign(self):return 1 if self.south else -1
 @property
 def opening(self):return 89.105 if self.south else 89.805
 @property
 def dir(self):return self.f.angle
 def z(self,x,d=0):
  x=min(self.L,max(x,0))
  start=grade(*self.f.at(0,d))+.137
  # Beside the apex the paving curves across the carriage road before dropping.
  # Two measured slopes meet at the true northern and southern canopy mouths.
  centre=grade(*self.start)+.137
  carry=(start-centre)*max(.0,1-x/11.85)**2
  t=max(0,x-.765)
  if x<self.opening:return centre+carry+(self.middle-centre)*t/(self.opening-.765)
  return self.middle+(FLOOR-self.middle)*(x-self.opening)/(self.L-self.opening)
 def walk(self,x,d):
  return self.z(x,d)+.119*max(0,min(1,(x-.422)/2.114,(self.L-x)/2.071))
 def track(self,x,d=0):return self.f.pos(x,d,self.z(x,d))
 def strip(self,m,l,r,a,b,top,low,ma,t=.971,w=.06):
  if l>r:l,r=r,l
  if a>b:a,b=b,a
  if r-l<.0001 or b-a<.0001:return
  f=self.f
  h=lambda x,d:top(x,d)if callable(top)else self.z(x,d)+top
  k=lambda x,d:low(x,d)if callable(low)else self.z(x,d)+low
  # Upright returns and a real bottom surface; do not flatten the street crossing.
  points=[(l,a),(l,b),(r,b),(r,a)]
  m.shell([[f.pos(x,d,fn(x,d))for x,d in points]for fn in [k,h]],ma,t,w)
 def gates(self):
  return [(-10.017,106.61),(-10.04,118.4)]if self.south else [(-9.55,59.38),(-9.684,69.907)]
NORTH=Slope('North · arrival',(-9.487,64.641),(-140.704,62.176),10.831,53.749,False)
SOUTH=Slope('South · departure',(-9.955,112.472),(-142.962,110.213),12.061,53.378,True)
SLOPES=[NORTH,SOUTH]
def lane_edges(r):
 return r.half-2.776 if not r.south else r.half-3.685, -r.half+1.794
def paving(out,path,r):
 # d * r.sign points towards the wider pavement, outside wall of the station.
 sign=r.sign;h=r.half
 a,b=lane_edges(r)
 R=rng('foundation',r.name)
 with out.begin(path,'Entrance  ·  asphalt, curved thresholds and dropped kerbs')as m:
  f=r.f.swap(m)
  stations=[0,.322,.799,1.496,2.575,4.26,6.877,9.307,12.563]+seq(14.821,r.opening,13)+seq(r.opening,r.L-2.5,9)[1:]+[r.L-1.402,r.L-.287,r.L]
  for l,q in zip(stations,stations[1:]):
   for i,j in zip(seq(-h,h,8),seq(-h,h,8)[1:]):
    r.strip(m,l,q,i,j,.002,-.533,'station_concrete' if l>=r.opening-.1 else 'tar',R.uniform(.904,1.029),R.uniform(.086,.284))
   for d,edge in [(a,h),(b,-h)]:
    r.strip(m,l,q,d*sign,edge*sign,r.walk,-.112,'station_walk'if l>=r.opening-.1 else 'flags',R.uniform(.877,1.019),.081)
   # Drainage panel, cycle lane and slender worn lines.
   for d,k in [(a,-1),(b,1)]:
    r.strip(m,l,q,d*sign,(d+k*.187)*sign,.0065,-.054,'patch',.768,.216)
   if not r.south and l>2.172:
    r.strip(m,l,q,(b+.182)*sign,(b+1.817)*sign,.006,-.053,'station_cycle',.961+.034*cos(l),.179)
    if q<r.L-1.176:r.strip(m,l,q,(b+1.816)*sign,(b+1.91)*sign,.009,-.046,'roadpaint',.93,.095)
  # Kerbs are laid individually, with exposed vertical ends at expansion joints.
  for d,k in [(a,-1),(b,1)]:
   n=round((r.L-1.36)/1.246)
   for l,q in zip(seq(.588,r.L-.772,n),seq(.588,r.L-.772,n)[1:]):
    r.strip(m,l+.006,q-.004,d*sign,(d+k*.159)*sign,lambda x,y:r.walk(x,y)+.009,-.062,'kerb',R.uniform(.784,1.151),.224)
  for u in [7.604,22.89,47.364,70.14,92.137,r.L-7.995]:
   r.strip(m,u-.106,u+.103,-h+.33,h-.33,lambda x,d:r.z(x,d)+.013,-.031,IRON,.526,.38)
   for i in seq(min(a,b)+.262,max(a,b)-.274,round((a-b)/.069)):
    f.rod((u-.124,i*sign,r.z(u-.124,i*sign)+.026),(u+.116,i*sign,r.z(u+.116,i*sign)+.026),.012,'station_zinc',4,square=True)
  for k in range(4):
   u=17.187+31.6*k
   x=f.at(u,(a+b)*.5*sign)
   # Patches ahead of the crossing and hand-laid service covers.
   d=(a-.928)*sign
   r.strip(m,u-.327,u+.355,d-.364,d+.376,.014,-.074,'station_rail',.889,.167)
   r.strip(m,u-.289,u+.318,d-.336,d+.338,.018,-.013,K,.944,.144)
   for j in range(8):
    q=d-.281+j*.081
    r.strip(m,u-.287,u+.312,q-.015,q+.013,.023,.017,IRON,.798,.173)
  # The bridge abutment and ramp undercroft are independent of the track geometry.
  v=17.914 if not r.south else 19.96
  for u in seq(.184,v,6):
   for d in seq(-h+.45,h-.51,5):
    f.block(u-.126,u+.13,r.z(u,d)-.928,r.z(u,d)-.489,d-.921,d+.913,IRON,.772,.268)
  for u in seq(v,r.opening,11):
   for d in (-h+.284,h-.284):
    f.block(u-.222,u+.267,48.738,r.z(u,d)-.431,d-.211,d+.219,'station_weatherstone',.731,.241)
  # Grooved ashlar walls under the descending structure; no supports intrude on rails.
  for d in (-h,h):
   v0=v if (d*sign)<0 else min(v,12.77)
   for l,q in zip(seq(v0,r.L,33),seq(v0,r.L,33)[1:]):
    dd=d-(.374 if d>0 else -.374)
    # On the south side Platform 12 and the through road follow the edge closely.
    if r.south and d>0 and l<28.114:continue
    r.strip(m,l,q,d,dd,-.467,lambda x,y:48.821,'ashlar',.745,.356)
   for u in seq(v0,r.L-2.026,22):
    z=r.z(u,d)-.477
    if z>51.087 and not(r.south and d>0 and u<28.114):
     f.block(u-.197,u+.193,49.267,z,d-.142,d+.132,'station_weatherstone',.816,.308)
def top_gate(out,path,r):
 with out.begin(path,'Bridge gates  ·  spreading finials and iron lattice',.003)as m:
  for index,p in enumerate(r.gates()):
   z=grade(*p)+.137
   g=align(p,pi*.5).swap(m)
   for base,top,w,mat in [(-.316,.124,.286,E),(.112,.184,.277,E),(.165,.211,.242,E),(.195,.571,.216,E),(.558,.614,.246,E),(.609,.662,.227,E),(.651,2.034,.1875,E),(2.011,2.097,.222,E),(2.091,2.166,.241,E),(2.134,2.217,.259,E),(2.19,2.274,.212,E),(2.268,2.319,.158,E)]:
    g.block(-w,w,z+base,z+top,-w,w,mat,.946,.18)
   g.windowframe(0,z+.752,.293,1.135,.014,.184,.199,E)
   g.windowframe(0,z+.243,.319,.266,.02,.205,.225,E)
   m.lathe(p,[(z+2.306,.174),(z+2.325,.176),(z+2.364,.111)],E,8)
   # Gates are swung back along the partition. The passage itself is open.
   d=(-1 if index==0 else 1)*(r.half-.476)
   f=r.f.swap(m)
   L=2.91
   p0=f.at(.194,d);p1=f.at(L,d+.032*(-1 if index==0 else 1))
   a=Wall(m,p0,p1)
   for x in [0,a.L]:a.block(x-.049,x+.051,z+.167,z+1.912,-.064,.064,E)
   for y in [.198,.369,1.626,1.801]:a.block(-.032,a.L+.049,z+y-.023,z+y+.037,-.029,.032,E)
   for i,u in enumerate(seq(.081,a.L-.076,18)):
    tip=z+1.821+.212*(1.-i/18)
    a.rod((u,0,z+.261),(u,0,tip),.014,E,5,square=True)
    a.rod((u,0,tip),(u,0,tip+.096),.046,E,7,r2=.003)
    if i<18:a.tube(ngon(u+.07,z+1.724,.061,9),.0,.008,E,5,closed=True)
   for y in [.192,1.123,1.662]:
    m.rod((*p,z+y),(*p0,z+y),.031,E,8)
    m.cyl(p0,z+y-.074,z+y+.074,.058,'station_fir',9)
   if (index==0) != r.south:
    tablet(a,1.541,.051,z+1.174,.75,.31,'station_navy','WAVERLEY','signwhite',.023)
   else:
    tablet(a,.819,.068,z+1.127,.549,.713,'station_pearl','',K,.013)
    a.sign('Private road',.819,.077,z+1.374,.44,.072,'red',font='sans',extrude=.002)
    a.sign('No public access',.819,.078,z+1.279,.471,.048,K,font='sans',extrude=.003)
    a.rod((.819,.084,z+1.062),(.819,.091,z+1.062),.124,'red',19)
    a.block(.725,.913,z+1.041,z+1.082,.091,.099,'signwhite')
def curb_post(out,path,f,x,d,z,big=False):
 p=f.pos(x,d,z)
 m=make_instance(out,path,'ballard'+str(big),'Cast bollard  ·  rubbed brass cap',p,f.angle)
 if m:
  with m:
   s=1.092 if big else 1.
   m.lathe(p[:2],[(z+y*s,k*s)for y,k in [(-.053,.089),(0,.112),(.043,.111),(.061,.09),(.091,.082),(.138,.063),(.201,.057),(.69,.049),(.718,.058),(.734,.067),(.752,.065),(.824,.054),(.851,.069),(.896,.083)]],E,11,.912,.215)
   m.lathe(p[:2],[(z+y*s,k*s)for y,k in [(.887,.083),(.906,.101),(.922,.092),(.949,.064),(.967,.015)]],G,11,.811,.149)
   m.cyl(p[:2],z+.696*s,z+.732*s,.062*s,E,10)
def parapet_rails(out,path,r):
 with out.begin(path,'Pedestrian rails  ·  bronze buttons and wheeled guards')as m:
  f=r.f.swap(m);a,b=lane_edges(r)
  for k,d in enumerate([a+.126,b-.123]):
   d*=r.sign
   h=.712 if k else .739
   n=round((r.L-5.945)/2.582)
   xs=seq(2.908,r.L-3.041,n)
   for i,u in enumerate(xs):
    z=r.walk(u,d)
    curb_post(out,path,f,u,d,z)
    if i and (not k or u>r.L*.813):
     v=xs[i-1]
     p=f.pos(v,d,r.walk(v,d)+h);q=f.pos(u,d,z+h)
     m.rod(p,q,.027,E,8)
     if i<4:
      m.rod(f.pos(v,d,r.walk(v,d)+.271),f.pos(u,d,z+.271),.019,E,6)
      for w in seq(v+.111,u-.121,12):
       m.rod(f.pos(w,d,r.walk(w,d)+.279),f.pos(w,d,r.walk(w,d)+h),.01,E,4,square=True)
   if not k:
    # White-painted, period lamp standards at measured stages of the open carriage ramp.
    for i,u in enumerate([18.771,45.592,72.277]):
     c=f.pos(u,d,r.walk(u,d))
     post=make_instance(out,path,'swanlamp','Swan neck  ·  paired globes',c,f.angle)
     if post:
      with post:lamppost(post,f,u,d,c[2])
def lamppost(m,f,u,d,z):
 p=f.at(u,d)
 m.lathe(p,[(z,.213),(z+.067,.213),(z+.084,.182),(z+.131,.167),(z+.192,.14),(z+.744,.119),(z+.799,.141),(z+.831,.14),(z+.899,.118)],E,12)
 m.lathe(p,[(z+.829,.094),(z+.957,.082),(z+1.008,.099),(z+1.061,.096),(z+1.139,.076),(z+4.953,.051),(z+5.036,.074),(z+5.102,.078)],HI,14)
 m.lathe(p,[(z+.862,.118),(z+.933,.128),(z+.982,.088),(z+1.031,.095)],G,14,.806)
 m.cyl(p,z+4.812,z+5.278,.059,G,10)
 m.ball((*p,z+5.31),.088,G,10,6)
 for side in [-1,1]:
  points=[(0,.0,4.889),(.095,.0,4.96),(.213,0,5.104),(.339,0,5.17),(.476,0,5.153),(.591,0,5.046),(.617,0,4.908)]
  m.pipe([f.pos(u,d+side*t,z+h)for t,a,h in points],.018,G,6)
  m.rod(f.pos(u,d,z+4.692),f.pos(u,d+side*.411,z+5.13),.016,G,6)
  p=f.at(u,d+side*.615)
  m.lathe(p,[(z+4.691,.17),(z+4.752,.173),(z+4.762,.132),(z+4.834,.093),(z+4.868,.047),(z+4.925,.041)],G,13,.854)
  m.ball((*p,z+4.587),.123,'station_milky',12,7,rz=.201)

def blind_panel(f,z,width):
 # Cast-iron arcade panels have miniature paired columns below continuous arched heads.
 mat='station_cream';H=z+1.041
 f.block(0,width,z,H,-.319,.0,mat,.858,.119)
 f.block(0,width,z+.014,z+.097,-.154,.051,HI,.925,.172)
 f.block(0,width,H-.119,H+.017,-.16,.056,HI,.985,.043)
 f.block(0,width,H-.157,H-.112,-.163,.024,HI,.931,.191)
 for g in (f,f.sub(width,0,-.319)):
  n=13
  for i,u in enumerate(seq(.017,width-.016,n)):
   g.block(u-.022,u+.019,z+.092,z+.691,-.003,.047,mat,.979,.109)
   g.block(u-.05,u+.048,z+.109,z+.182,-.011,.075,mat,1,.118)
   g.block(u-.046,u+.047,z+.633,z+.697,-.011,.077,mat,.997,.096)
   if i<n:
    x=u+(width-.033)/(2*n)
    r=(width-.033)/(2*n)-.022
    sweep(g,[(r,-.013),(r,.044),(r+.019,.063),(r+.044,.064),(r+.044,-.04)],x,z+.686,n=8,ma=HI,t=.966,w=.083)
    g.block(x-.021,x+.021,z+.69+r,z+.907,-.01,.066,mat,1.041,.092)
def top_screen(out,path,r):
 n=22
 xs=seq(.366,r.opening,n)
 D=(r.opening-.366)/n;h=r.half
 with out.begin(path,'Enamelled partitions  ·  steps and standing seam aprons')as m:
  f=r.f.swap(m)
  for sign in [-1,1]:
   for i,(l,q)in enumerate(zip(xs,xs[1:])):
    d=sign*(h-.164)
    lower=r.z(q,d)
    height=max(r.z(l,d)+1.33,(59.143 if not r.south else 59.032)+.027*cos(i*.51))
    f.block(l-.018,q+.014,lower-.525,height-.969,d-.136,d+.136,'station_pearl',.84+.031*cos(i),.143)
    f.block(l-.041,q+.039,height-.978,height+.061,d-.146,d+.149,'station_cream',.854,.179)
    # The lower edge takes the slope while the panels stay stepped and vertical.
    for j in range(2):
     z=lower+.261+j*1.217
     if z+.119<height-1.055:f.block(l-.024,q+.037,z,z+.059,d-.159,d+.162,'station_cream',.917,.182)
    p=f.pos(l if sign<0 else q,d-.16*sign,height-.984)
    group=make_instance(out,path,'cast_panel'+str(r.south),'Cast iron  ·  arched replica panel',p,f.angle+(pi if sign>0 else 0))
    if group:
     with group:
      t=f.sub(l,q,d+.16,m=group)if sign<0 else f.sub(q,l,d-.16,m=group)
      blind_panel(t,p[2],D)
    f.block(l-.051,q+.05,height-.06,height+.084,d-.187,d+.187,HI,.902,.109)
    f.block(l-.072,q+.072,height+.067,height+.124,d-.217,d+.218,E,.838,.202)
    # Raised green posts divide the cream field.
    for z,w,depth,hh in [(lower-.134,.118,.19,height-lower+.26),(height-1.046,.154,.221,.119),(height-.918,.141,.203,.097),(height-.285,.172,.211,.104),(height-.258,.152,.236,.074),(height-.169,.133,.197,.194),(height+.019,.179,.244,.147),(height+.147,.14,.228,.087)]:
      f.block(l-w,l+w,z,z+hh,d-depth,d+depth,E,.945,.136)
    if i<7:
     # Individual steel rivets along the walk catch light from the open sky.
     for z in [height-.791,height-.387,height-.128]:
      f.rod((l,d-.174*sign,z),(l,d-.248*sign,z),.031,E,8)
    wall=f.sub(l+.148,q-.141,d-.168*sign)if sign<0 else f.sub(q-.144,l+.144,d-.168*sign)
    # Lower apron rails and rectangular pressings fill in as the road descends.
    drop=height-lower-1.048
    if drop>.914:
     count=max(1,round(drop/1.89))
     for a,b in zip(seq(lower+.146,height-1.018,count),seq(lower+.146,height-1.018,count)[1:]):
      wall.windowframe(wall.L*.5,a+.083,wall.L-.214,b-a-.192,.043,-.012,.043,'station_pearl',.896,.217)
      wall.windowframe(wall.L*.5,a+.166,wall.L-.379,b-a-.356,.026,-.018,.021,'station_pearl',.944,.196)
    if i%3==1:
     for u in (.244,wall.L-.249):wall.rod((u,.081,height-.888),(u,.116,height-.891),.029,ZINC,6)
    # Exterior flashings return to the ridge and furrow roof.
    if i>=5 or r.sign==sign:
     v=f.pos(l,d+.165*sign,height-.024)
     w=f.pos(q,d+.165*sign,height-.028)
     a=f.pos(l,d+1.311*sign,59.371)
     b=f.pos(q,d+1.311*sign,59.371)
     m.face([a,b,w,v]if sign<0 else[a,v,w,b],'station_pearl',.969,.165)
     f.block(l-.012,q+.013,59.279,59.741,d+1.315*sign-.053,d+1.315*sign+.053,'station_pearl',.843,.213)
     for l2 in seq(l+.078,q-.074,14):
      f.rod((l2,d+.185*sign,height-.001),(l2,d+1.31*sign,59.391),.019,'station_pearl',4,square=True)
   d=sign*(h-.164)
   # A continuous inner rail along the walk below relieved pilasters.
   start=9.22 if sign==r.sign else 44.68
   for l,q in zip(seq(start,r.opening,21),seq(start,r.opening,21)[1:]):
    u=d-.319*sign
    f.rod((l,u,r.z(l,u)+1.043),(q,u,r.z(q,u)+1.043),.041,E,7)
    f.rod((l,d,r.z(l,u)+.927),(l,u,r.z(l,u)+1.044),.022,E,6)
def portal(out,path,r):
 # White iron portal carrying the railway roof. The soffit is a true elliptical segment,
 # with a second, lower relief arch behind the first.
 u=r.opening;h=r.half
 with out.begin(path,'Opening span  ·  ribbed arch, lanterns and keystone')as m:
  a=r.f.at(u,h);b=r.f.at(u,-h)
  # Local x at the north side of the opening, outward toward Waverley Bridge.
  f=m.wall(b,a)
  x=f.L*.5
  for k,t in enumerate([f,f.sub(f.L,0,-1.36)]):
   spring=57.171 if not r.south else 56.914
   rise=1.773
   radius=x-.422
   hole=Polygon(arcwindow(x,51.274,radius*2,spring,rise,42))
   t.poly(box(0,53.,f.L,59.61).difference(hole),-.746,-.019,HI,.863,.091)
   sweep(t,[(radius,-.053),(radius,.064),(radius+.097,.081),(radius+.116,.102),(radius+.188,.083),(radius+.204,-.042)],x,spring,rise,0,pi,n=42,ma=E,w=.141)
   sweep(t,[(radius+.201,-.067),(radius+.201,.029),(radius+.256,.049),(radius+.287,-.069)],x,spring,rise+.201,n=42,ma=HI)
   t.block(-.052,t.L+.052,59.274,59.344,-.729,.128,HI)
   t.block(-.112,t.L+.113,59.366,59.538,-.746,.139,E)
   t.block(-.123,t.L+.129,59.503,59.624,-.744,.193,HI)
   for p in [.196,t.L-.196]:
    t.block(p-.191,p+.192,53.206,59.578,-.864,.161,E)
    t.block(p-.241,p+.242,spring-.29,spring-.127,-.867,.251,E)
    t.block(p-.275,p+.275,spring-.14,spring+.127,-.867,.289,HI)
    t.block(p-.25,p+.252,59.442,59.758,-.876,.196,E)
   t.extrusion([(x-.117,spring+rise-.046),(x+.114,spring+rise-.046),(x+.218,59.364),(x-.219,59.361)],-.09,.164,E)
   if not k:
    for p in [.251,x,f.L-.251]:
     m.cyl(t.at(p,-.266),59.524,59.953,.066,E,8)
     m.lathe(t.at(p,-.266),[(59.814,.169),(59.924,.18),(59.99,.117),(60.36,.184),(60.434,.195)],E,6)
     m.cyl(t.at(p,-.266),60.011,60.334,.188,'station_milky',6)
     m.lathe(t.at(p,-.266),[(60.351,.235),(60.388,.242),(60.504,.082),(60.573,.037)],E,6)
   else:
    t.block(-.154,t.L+.159,59.832,60.043,-.537,.063,IRON)
    for v in seq(.141,t.L-.226,7):
     t.block(v-.071,v+.071,spring+1.779,59.937,-.119,.071,E)
    m.rod((*a,59.724),(*b,59.724),.066,E,8)
  # Lattice guard along the back of the portal, separate from the roof grid.
  for v in seq(.268,f.L-.268,26):
   f.rod((v,-.827,59.626),(v,-.827,60.325),.021,E,5)
   f.tube(ngon(v+.151,60.017,.142,9),-.83,.013,E,5,closed=True)
  f.rod((.154,-.836,60.309),(f.L-.149,-.836,60.309),.041,E,6)

def stonecap(g,x,z,k):
 # Grooved sandstone pedestals; the abacus changes level at every landing.
 dr='station_lintel'
 for i,(height,thick,w,d)in enumerate([(0,.141,.369,.357),(.139,.117,.401,.379),(.251,.083,.368,.349),(.326,.071,.331,.328),(.393,.852,.318,.317),(1.241,.066,.346,.351),(1.304,.093,.371,.372),(1.39,.051,.401,.411),(1.439,.217,.429,.441),(1.655,.071,.387,.396),(1.725,.123,.441,.449),(1.831,.098,.416,.423)]):
  g.block(x-w,x+w,z+height,z+height+thick,-d,d,dr if i in (0,2,4,7,9,11)else A,.91+.034*cos(k+i),.156+.061*sin(k+i*3))
 for r in (g,g.sub(g.L,0)):
  u=x if r is g else r.L-x
  die(r,u,.323,z+.463,.49,.716,A,.018)
  r.block(u-.251,u+.257,z+1.497,z+1.61,.437,.458,S)
def little_pillar(g,u,z,style=0):
 p=g.at(u,0)
 g.m.lathe(p,[(z,.115),(z+.041,.118),(z+.068,.101),(z+.096,.127),(z+.131,.124),(z+.157,.088),(z+.179,.079),(z+.617,.063),(z+.643,.079),(z+.686,.082),(z+.704,.11),(z+.734,.117),(z+.793,.139)],A,10,.972,.084)
 g.block(u-.137,u+.138,z+.772,z+.842,-.144,.146,'station_lintel',.841,.16)
 for angle in [pi/4,3*pi/4,5*pi/4,7*pi/4]:
  a=xyplus(p,angle,.137)
  b=xyplus(p,angle,.092)
  g.m.rod((*b,z+.714),(*a,z+.793),.026,A,5,r2=.034)
def run_of_stone(f,x,z,w,solid=False):
 ma='station_lintel';l=x-w*.5;r=x+w*.5
 f.block(l,r,z+.061,z+.287,-.272,.272,ma,.842,.255)
 f.block(l,r,z+.271,z+.336,-.298,.296,A)
 if solid:
  f.block(l,r,z+.316,z+1.261,-.211,.211,A,.94,.176)
  for g in (f,f.sub(f.L,0)):
   y=x if g is f else f.L-x
   g.windowframe(y,z+.413,w-.814,.733,.043,.178,.245,ma)
   g.windowframe(y,z+.467,w-.923,.618,.026,.19,.226,A)
 else:
  for i,u in enumerate(seq(l+.516,r-.516,7)):little_pillar(f,u,z+.326,i)
 f.block(l,r,z+1.148,z+1.231,-.241,.241,ma,.941,.133)
 f.block(l,r,z+1.214,z+1.387,-.281,.281,A,.942,.071)
 f.block(l,r,z+1.373,z+1.453,-.34,.34,ma,.761,.162)
 f.block(l,r,z+1.439,z+1.607,-.301,.301,A,.884,.112)
 f.block(l,r,z+1.58,z+1.62,-.339,.337,A,.935,.147)
 f.block(l,r,z+1.603,z+1.71,-.315,.316,ma,.853,.182)
 for i,u in enumerate(seq(l+.354,r-.359,16)):f.block(u-.039,u+.043,z+1.308,z+1.386,-.311,.311,ma)
 if not solid:
  for g in (f,f.sub(f.L,0)):
   y=x if g is f else f.L-x
   for i,v in enumerate(seq(y-w*.5+.547,y+w*.5-.547,5)):
    g.rod((v,.26,z+1.258),(v,.307,z+1.258),.04,ma,8)
def scroll_end(f,x,z,d,s):
 # Paired carved scroll on the ramp ends, fluted above the cheek.
 ma='station_lintel'
 g=f.sub(x-1.876,x+.235,d)
 L=g.L
 g.block(0,L,z-.155,z+.251,-.346,.347,ma,.869,.208)
 g.block(.013,L+.044,z+.213,z+.347,-.312,.309,A,.875,.147)
 centre=L-.391;cz=z+.814
 edge=[(.013,z+.304),(centre,z+.286)]
 edge+=arc(centre,cz,.477,18,-pi*.5,pi*.5,rz=.519)
 edge+=[(centre-.16,cz+.535),(centre-.343,cz+.627),(centre-.497,cz+.799),(centre-.609,cz+.977),(.022,cz+1.021)]
 g.extrusion(edge,-.274,.272,A,.896,.178)
 profile=[(L-.439,cz+.502),(L-.613,cz+.567),(L-.769,cz+.713),(L-.91,cz+.923),(L-1.032,cz+1.052),(.302,z+1.859),(.01,z+1.85)]
 for h in (g,g.sub(g.L,0)):
  u=centre if h is g else L-centre
  ornament(h,u,cz,.274,.348,A)
  boundary=profile if h is g else [(L-u,v)for u,v in profile]
  h.tube(boundary,.296,.054,A,7,.894,.148)
  idx=.822 if h is g else L-.822
  h.windowframe(idx,z+.47,.797,.847,.039,.225,.32,ma)
  for v in seq(idx-.253,idx+.252,5):h.rod((v,.293,z+.541),(v,.291,z+1.218),.011,ma,5)
 for side_ in seq(-.231,.231,8):
  curve=arc(centre,cz,.489,14,-pi*.5+.199,pi*.5,rz=.539)
  g.tube(curve,side_,.026,ma,6,.936,.174)
 g.block(-.116,.658,z+1.789,z+1.963,-.397,.399,A)
 # Dressed limestone relief on the truncated end and posted instruction.
 h=g.m.wall(g.at(L+.081,.313),g.at(L+.081,-.319))
 h.block(.219,.376,z+1.092,z+1.866,-.288,.021,'station_rail')
 h.rod((.234,-.087,z+1.252),(.275,.012,z+1.519),.019,IRON)
 tablet(h,.309,.017,z+1.669,.457,.632,'signwhite','',K,.021)
 h.sign('No trolleys',.309,.028,z+1.586,.335,.071,K,font='sans',extrude=.003)
 h.sign('beyond this',.309,.028,z+1.481,.336,.057,K,font='light',extrude=.003)
 h.tube(ngon(.309,z+1.798,.114,21),.032,.009,'red',6,closed=True)
 h.beam((.236,z+1.881),(.387,z+1.72),.031,.046,.018,'red')
 h.beam((.231,z+1.851),(.259,z+1.762),.018,.027,.011,K)
 h.beam((.259,z+1.762),(.386,z+1.762),.018,.027,.011,K)
 for u in [.269,.364]:
  h.rod((u,.018,z+1.747),(u,.031,z+1.747),.013,K,9)
 h.block(.271,.368,z+1.779,z+1.823,.019,.027,K)
 h.block(.289,.353,z+1.827,z+1.859,.018,.027,K)
def lower_rail(out,path,r):
 h=r.half;start=r.opening+.174;finish=r.L-2.133
 count=11;span=(finish-start)/count
 with out.begin(path,'Stepped retaining walls  ·  dressed bed joints and raised coping')as m:
  f=r.f.swap(m)
  for sign in [1,-1]:
   d=sign*(h-.175)
   edge=f.sub(start,finish,d)
   for i in range(count):
    l=i*span;x=l+span*.5
    u=l+start
    z=r.z(u,d)+.051
    a=edge.at(l);b=edge.at(l+span)
    # Individual masonry bags are linked so one cap or baluster edit updates the runs.
    die0=make_instance(out,path,'newel'+str(i%2),'Ramped ashlar newel',(*a,z),edge.angle,bevel=.003)
    if die0:
     with die0:stonecap(edge.swap(die0),l,z,i)
    blind=i in (0,count-1)
    section=make_instance(out,path,'blind'+str((r.south,blind)),'Ashlar  ·  '+('panel'if blind else'balusters and rosettes'),(*a,z),edge.angle,bevel=.003)
    if section:
     with section:run_of_stone(edge.swap(section),x,z,span,blind)
    edge.block(l,l+span,48.815,z+.078,-.239,.241,'ashlar',.819+.067*sin(i),.239)
    edge.block(l-.265,l+.258,48.817,z+.133,-.326,.326,A,.877,.192)
    if blind:
     g=edge.sub(l+.381,l+span-.381,.311)if sign==-1 else edge.sub(l+span-.381,l+.381,-.311)
     title='Way out  ·  Waverley Bridge'if r.south else'Concourse and platforms'
     tablet(g,g.L*.48,.016,z+.738,2.064,.557,'station_navy',title,'signwhite',.023,'light')
   scroll_end(f,r.L-.62,r.z(r.L-.782,d)+.057,d,sign)
def barrel(out,path):
 # Girder deck below the public house. Cross-frames span the rails; stone wing returns on top.
 with out.begin(path,'Platform substructure  ·  pitched steel and cross frames')as m:
  f=BASE.swap(m)
  f.block(-7.527,28.956,59.064,59.556,-17.389,.147,'station_smoke')
  for x in seq(-7.426,28.907,10):
   f.block(x-.064,x+.064,58.384,59.202,-17.402,.135,'station_rail',.832,.274)
   f.block(x-.152,x+.152,58.337,58.436,-17.403,.136,'station_zinc',.752,.219)
  for d in [-.346,-6.043,-12.076,-17.281]:
   f.block(-7.496,28.939,58.398,59.247,d-.064,d+.062,IRON,.777,.22)
   f.block(-7.523,29.031,58.341,58.435,d-.141,d+.144,ZINC,.819,.248)
  for x in [-5.784,-2.153,13.219,16.175,27.527]:
   for d in [-6.031,-13.834]:
    p=f.at(x,d)
    m.cyl(p,49.011,58.366,.166,'station_pearl',9,.911,.274)
    m.lathe(p,[(49.197,.389),(50.817,.389),(50.947,.336),(51.521,.281),(51.603,.315),(51.754,.315),(51.839,.217),(51.956,.217),(52.016,.197)],E,8,.759,.215)
    m.lathe(p,[(57.481,.183),(57.696,.208),(57.978,.297),(58.161,.473),(58.437,.501)],'station_wash',8,.871,.183)
    for sign in (-1,1):
     f.rod((x,d,57.161),(x+1.228*sign,d,58.356),.088,'station_pearl',6,square=True)
def main(out):
 group=out.group(PATH+' / Carriage ramps','The twin west approaches. Staggered sandstone parapets return below the cast panel screens. Separate bicycle lane on the north descent.',OSM='7836760 / 69971477 / 69971483 / 683506966',HES='LB30270')
 barrel(out,group)
 for r in SLOPES:
  path=group+' / '+r.name
  paving(out,path,r)
  top_gate(out,path,r)
  parapet_rails(out,path,r)
  top_screen(out,path,r)
  portal(out,path,r)
  lower_rail(out,path,r)
