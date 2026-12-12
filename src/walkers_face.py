"""Small-scale head silhouettes, hoods, rolled knitted caps and hair."""
from walkers_model import *
from walkers_pose import skeleton
from math import sqrt
def head(a):
 cfg=a.cfg;w=a.w**.48;ma=a.skin;ha=a.hair;b='head';st=cfg['style']
 neck,top=a.bone(b)
 yaw=cfg['turn']-(.05*cos(tau*cfg['phase']) if cfg['pose']=='walking' else 0.)
 at=frame(neck,top,(cos(yaw),sin(yaw),0))
 jaw=.94 if st in ('bob','long','bun')else 1.06
 h=a.r.uniform(.975,1.042)
 def p(x,y,z):return at(w*x,y,h*z)
 a.profile(p,[(0,-.014,-.097,.069,.067),(0,-.004,-.049,.055,.052),(0,0,.071,.049,.051)],
           ma,[('head','chest',.9),('head','chest',.42),'head'],10,.856)
 # Distinct skull, chin, cheek plane, brow and nose bridge. At film scale
 # the eyes and philtrum are two or three pixels at the nearest view.
 rings=[]
 for z,wx,front,back,indent in [
   (.024,.024*jaw,.086,.035,.0),(.029,.037*jaw,.097,.011,.0),
   (.048,.056*jaw,.101,-.029,.001),(.064,.064*jaw,.103,-.051,.002),
   (.087,.072,.104,-.071,.001),(.107,.076,.102,-.085,.001),
   (.119,.076,.097,-.092,.006),(.133,.075,.098,-.095,.0076),
   (.144,.076,.104,-.096,.002),(.169,.078,.104,-.09,0),
   (.198,.074,.092,-.076,0),(.222,.059,.074,-.061,0),
   (.241,.032,.046,-.037,0),(.247,.012,.022,-.014,0)]:
  ring=[]
  for j in range(16):
   t=j*tau/16;ct=cos(t);st1=sin(t)
   # A slightly squared face towards the eyes, distinctly rounded at nape.
   ordinate=(front+back)*.5+(front-back)*.5*(st1+(st1*.165*ct*ct if st1>0 else 0))
   if st1>.7:ordinate-=indent*(.17 if j==4 else 1.)
   ring.append(p(wx*ct,ordinate,z))
  rings.append(ring)
 a.loft(rings,ma,b,1,.043)
 a.profile(p,[(0,.098,.079,.008,.004),(0,.103,.085,.014,.012),
            (0,.107,.092,.012,.017),(0,.101,.116,.008,.012),(0,.097,.14,.006,.005)],ma,b,8,.976)
 a.pipe([p(-.017,.1005,.061),p(0,.104,.062),p(.017,.1005,.061)],.00173,ma,b,4,.382)
 for s in [-1,1]:
  a.ell(p,(s*.075,.003,.106),.012,.016,.031,ma,b,7,5,.859)
  a.ell(p,(s*.03,.0878,.124),.013,.0046,.0035,ma,b,7,4,.648)
  a.pipe([p(s*.016,.095,.124),p(s*.029,.0916,.126),p(s*.043,.084,.125)],
         .00152,'walker_hair_espresso',b,4,.771)
  a.pipe([p(s*.013,.102,.139),p(s*.032,.098,.142),p(s*.052,.081,.137)],.0027,ha,b,4,.748)
 if st=='hood':hood(a,p);return

 # The trim rises around the ears and tucks behind the knot of a scarf.
 # Keep fringe under hats, or let it overhang the brow at one temple.
 tucked=st in ('cap','beanie')
 long=st in ('long','bob')
 rings=[];start_phase=cfg['key']*.511
 for k in range(8):
  pts=[]
  for j in range(24):
   t=j*tau/24;x=cos(t);y=sin(t)
   blend0=max(.0,min(1.,(y-.108)/.61))
   start=.111+.044*y+blend0*(.041+.015*sin(2*t-start_phase))
   start+=.006*sin(6*t+.392*start_phase)
   if long and y<.643:
    start=(.034 if st=='bob'else -.062)+.013*sin(3*t+start_phase)+.009*cos(7*t)
   if tucked:start=min(.178,start+.006)
   d=1+.033*sin(6*t-.612*k)+.018*cos(10*t-.44*k+start_phase)
   r=[.919,.983,1.004,1.04,1.043,.833,.49,.104][k]
   z=[start,start+.007,start+.022,(start+.197)*.5+.014,.201,.229,.248,.257][k]
   if long and k<4 and y<.643:
    r+=[.122,.176,.149,.109][k]
   if tucked:
    r*=.965
    if y>.25:r*=.929
   px=x*r*.081*d-.009*k/7
   py=.002+y*r*.103+.003*sin(4*t-.32*k)
   if y>.65 and k<5 and not tucked:py+=.006
   pts.append(p(px,py,z))
  rings.append(pts)
 a.loft(rings,ha,b,1.,.11,cap=False)
 inn=[blend(v,p(0,0,.132),.33)for v in rings[0]]
 a.loft([inn,rings[0]],ha,b,.765,.07)
 for j in range(0,24,2):
  if tucked and sin(j*tau/24)>.0:continue
  if not long and j in (0,12):continue
  path=[row[j] for row in rings]
  a.pipe(path[:5 if tucked else 7],.0025,ha,b,4,a.r.uniform(.671,1.43))
 if cfg.get('stubble'):
  profile=[]
  for z,rx,ry in [(.021,.027,.041),(.031,.043,.069),(.051,.064,.087),(.072,.071,.094)]:
   ring=[]
   for j in range(12):
    t=j*tau/12
    lift=max(.0,cos(t)**2-.29)*.047
    if sin(t)<0:lift+=.033
    ring.append(p(rx*cos(t),.012+ry*sin(t)+max(0,.046-z)*1.54,z+lift))
   profile.append(ring)
  a.loft(profile,ha,b,.468,.041)
 if st=='bun':
  a.ell(p,(.003,-.094,.162),.051,.042,.053,ha,b,n=10,m=6,t=.87)
  a.pipe([p(.042*cos(t),-.095+.015*cos(t),.168+.044*sin(t)) for t in seq(0,tau,10)[:-1]],
         .005,a.knit,b,5,.783,closed=True)
 if st in ('cap','beanie'):
  knit=a.knit
  if st=='beanie':
   a.profile(p,[(0,0,.134,.087,.111),(-.001,0,.174,.094,.122),
          (.002,0,.207,.091,.115),(.001,-.002,.237,.083,.101),(.003,-.014,.264,.066,.079),
          (.003,-.023,.279,.038,.049),(.004,-.026,.284,.011,.012)],knit,b,14,a.tint)
   a.profile(p,[(0,0,.128,.088,.111),(0,0,.131,.096,.12),
          (0,0,.173,.099,.125),(0,0,.18,.093,.118)],knit,b,14,a.tint*.928)
   if cfg['key']%2==0:
    a.ell(p,(.004,-.026,.294),.029,.029,.03,knit,b,10,5,a.tint)
  else:
   a.profile(p,[(0,0,.148,.084,.11),(0,0,.156,.091,.119),
             (0,0,.204,.09,.11),(0,0,.238,.068,.074),(0,0,.26,.024,.028)],knit,b,14,a.tint)
   a.ell(p,(0,.11,.159),.086,.068,.006,knit,b,11,4,a.tint*.93)
   a.ball(p(0,0,.26),.008,knit,b)
def hood(a,p):
 # Looking out of a soft 'tunnel' opening, with a dark inner seam around the
 # visible face. Cross section is a rounded cape returning over the shoulders.
 b='head';ma=a.coat
 rings=[]
 for j in range(9):
  ring=[]
  for k in range(16):
   t=tau*k/16
   x=cos(t);z=sin(t)
   d=1+.021*cos(4*t+.608*j)
   y=[-.144,-.126,-.073,.026,.096,.128,.139,.135,.104][j]
   h=[.121,.116,.113,.116,.115,.117,.121,.121,.121][j]
   rx=[.047,.084,.103,.112,.105,.094,.089,.084,.082][j]
   rz=[.084,.116,.145,.162,.16,.148,.137,.126,.119][j]
   # At the chin, draw the fabric back against the neck warmer.
   bottom=min(z,0)
   ring.append(p(x*rx*d,y+bottom*(.048 if j>3 else .02),h+rz*z*d))
  rings.append(ring)
 # x,z rings travel toward +Y, requiring reversed winding.
 a.loft(rings[:8],ma,b,a.tint,.178,cap=False,reverse=True)
 a.loft(rings[7:],a.lining,b,.591,.15,cap=False,reverse=True)
 a.loft([rings[0],[p(.007*cos(t),-.14,.121+.013*sin(t)) for t in seq(0,tau,16)[:-1]]],
        ma,b,a.tint,.18)
 a.pipe(rings[6],.0042,ma,b,5,a.tint*.742,closed=True)
 for s in [-1,1]:
  a.pipe([p(s*.041,.102,.009),p(s*.051,.098,-.038),p(s*.058,.091,-.11)],.0025,a.knit,b,4)
