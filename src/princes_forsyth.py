"""No. 30, formerly R. W. Forsyth's. LB29503 and the surveyed roof profile."""
from princes_lib import *
KEY='forsyth'
TOWER=6.752
LOW=66.82
M='repair'
def maid(f,u,d,z,s=.96,ma='dress'):
 # Term figures support the gallery head. Simplified at the outer block's distance.
 m=proto(f,'Herm on the eaves gallery',f.pos(u,d,z),'herm'+str((s,ma)))
 if not m:return
 with m:
  g=f.swap(m)
  profile=[(0,.252),(.24,.28),(.46,.174),(1.37,.246),(1.57,.16),(1.92,.26),(2.04,.303),(2.22,.174),(2.29,.129)]
  m.lathe(g.at(u,d),[(z+h*s,x*s)for h,x in profile],ma,7,.928,.172)
  m.ball(g.pos(u,d,z+2.486*s),s*.208,ma,8,5,.93,.162,rz=s*.277)
  m.ball(g.pos(u,d-.067,z+2.644*s),s*.217,ma,7,4,.894,.199,rz=s*.164)
  for j in [-1,1]:
   g.rod((u+.18*j*s,d,z+2.06*s),(u+.382*j*s,d+.04,z+2.31*s),.087*s,ma,6,.94,.166)
   g.rod((u+.382*j*s,d+.04,z+2.31*s),(u+.254*j*s,d,z+2.79*s),.08*s,ma,6,.952,.171)
  g.block(u-.317*s,u+.317*s,z+2.748*s,z+2.903*s,d-.28*s,d+.28*s,ma,.976,.169)
def giant(f,l,r,z,h,d,edge=False):
 # Three recessed lights span both storeys. Windows in tower bays are set in paired jambs.
 c=(l+r)*.5;w=r-l
 inset=1.18 if edge else .778
 a=l+inset;b=r-inset
 with Skin(f,l,r,z,h,M,.94,.103,d,.484,[h-.57],[l,r])as s:
  if edge:
   for i,(x,y)in enumerate(pairs(seq(a,b,2))):
    s.light((x+y)*.5,z+.407,h-.716,y-x-.295,cols=2,rows=6,frame='blackwood',rim=.082,sill=M,stone=M,warm=.0)
  else:
   s.light(c,z+.297,h-.557,b-a,cols=5,rows=6,frame='casing',rim=.094,sill=M,stone=M,warm=.0)
 # Timber rail on intermediate floor. The continuous vertical bars pass behind.
 u=(z+h)*.5-.048
 f.block(a-.145,b+.145,u-.167,u+.203,d-.266,d-.042,'door',.961)
 f.block(a-.17,b+.17,u-.107,u+.138,d-.055,d+.047,'casing',.94)
 f.block(a-.22,b+.22,u+.069,u+.157,d-.057,d+.101,'blackwood')
 if edge:
  for x in (l+.453,r-.453):
   f.block(x-.324,x+.324,z,h-.313,d-.056,d+.091,M,.964,.167)
   for u in np.arange(z+.055,h-.7,.563):
    f.block(x-.367,x+.367,u,u+.523,d+.024,d+.157,M,.98,.164)
  f.block(a-.284,b+.284,h-.569,h-.448,d-.11,d+.127,M,1.,.194)
 else:
  repeat_columns(f,[l+.281,r-.281],d+.09,z,h-.426,.339,M)
def middle(f,l,r,d,edge):
 # Channelled rustication and the return of the giant order.
 c=(l+r)*.5
 a=l+1.229 if edge else l+.913
 b=r-1.229 if edge else r-.913
 with Skin(f,l,r,76.092,80.563,M,.956,.136,d,.487,[80.01],[l,r])as s:
  if edge:
   s.light(c,76.494,79.269,2.167,cols=2,rows=3,stone='dress',frame='casing',rim=.091,sill=M)
   repeat_columns(f,[c-1.417,c+1.417],d+.142,76.296,79.473,.156,M)
   pediment(f,c,d+.129,79.651,3.838,.666,M,True)
  else:
   for i,(a1,a2)in enumerate(pairs(seq(a,b,3))):
    s.light((a1+a2)*.5,76.615,79.596,a2-a1-.208,cols=1,rows=3,stone='dress',casing=.116,frame='blackwood',rim=.074,sill=M)
 for x,y in [(l,l+.927),(r-.927,r)]:
  for q,v in pairs(seq(76.079,80.063,9)):
   f.block(x+.015,y-.017,q+.013,v-.013,d-.078,d+.103,M,.969,.16+.142*sin(v))
 for x in (l+.297,r-.297):
  f.section(x-.237,x+.237,[(d,79.66),(d+.206,79.66),(d+.235,79.825),(d+.376,79.936),(d+.428,80.247),(d,80.247)],'dress',.935,.204)
def top(f,l,r,d,edge):
 c=(l+r)*.5
 with Skin(f,l,r,89.179,93.167,M,.981,.156,d,.46,[92.732],[l,r])as s:
  if edge:
   for u in (c-1.072,c+1.072):
    s.light(u,89.723,92.415,1.604,cols=2,rows=3,stone=M,frame='umber',sill=M)
    band(f,92.535,d+.038,M,.68,'string',u-1,u+1)
   for x in (l+.419,r-.419):f.block(x-.197,x+.197,89.264,92.939,d-.025,d+.209,M,.91,.256)
  else:
   for a,b in pairs(seq(l+.453,r-.453,3)):
    s.light((a+b)*.5,89.649,92.632,b-a-.258,cols=2,rows=3,stone=M,frame='umber',casing=.114)
   for x in seq(l+.473,r-.473,3):
    maid(f,x,d+.18,89.946,.96)
    f.block(x-.319,x+.319,89.364,90.012,d-.054,d+.407,M,.953,.184)
 pedestals(f,l+.018,r-.018,d+.339,89.311,90.273,17,M,2 if edge else 1)
def hall(f,l,r,d,edge,side,bay):
 # Pilastered shopfront within Burnet's large proscenium. Individual tenant names are period cues.
 a=l+.448;b=r-.448
 name=('TOPMAN'if bay==1 else 'TOPSHOP'if bay==3 else '')if not side else ('TOPSHOP' if bay==0 else '')
 display(f,a,b,LOW,71.895,d-.095,name,'blackwood','signwhite',3,1 if bay in (0,2)else -1,True)
 with Skin(f,l,r,71.843,76.169,M,.97,.151,d)as s:
  s.light((l+r)*.5,72.033,75.649,b-a-.118,cols=6,rows=3,frame='ink',rim=.071,depth=.324,detail=False,glass='stationglass')
 if side:
  f.block(l,r,LOW-2.,71.88,d-.673,d-.529,'granite')
 for x in (l+.247,r-.247):
  f.block(x-.245,x+.245,LOW-.736,75.98,d-.444,d+.165,M,.893,.208)
  f.block(x-.257,x+.257,LOW-.826,LOW+.542,d-.462,d+.231,'granite',.89,.37)
 repeat_columns(f,seq(a+.25,b-.25,3),d+.069,71.886,75.799,.191,'granite')
 band(f,71.814,d,'dress',.706,'string',l,r)
def street(f,side):
 split=[0,TOWER,13.895,f.L] if side else [0,7.987,14.623,21.246,f.L-TOWER,f.L]
 for i,(a,b)in enumerate(pairs(split)):
  edge=(not side and i in (0,4))or(side and i==0)
  d=.262 if edge else 0.
  hall(f,a,b,d,edge,side,i)
  middle(f,a,b,d,edge)
  giant(f,a,b,80.511,88.744,d,edge)
  top(f,a,b,d,edge)
  for z,w,k in ((75.796,.89,'belt'),(80.104,1.021,'cornice'),(80.704,.61,'string'),(88.013,.822,'belt'),(88.452,1.582,'cornice'),(92.699,1.028,'cornice')):
   band(f,z,d+.132,M,w,k,a-.016,b+.019)
  tooth(f,a,b,88.366,11,'dress',.452,.389,d+.129,1)
  f.block(a,b,93.177,93.613,d-.342,d+.222,M,.976,.204)
  f.block(a-.041,b+.037,93.556,93.716,d-.473,d+.336,'coping',.96,.182)
  if i in (1,len(split)-2):
   p=f.at(a+.083,d+.143);f.m.cyl(p,LOW+.084,88.304,.064,'pewter',7,.93,.168)
def sphere(m,p):
 # Gilded openwork orbital meridians, inclined zodiac belt and three supports.
 r=1.216;h=107.751
 m.lathe(p,[(104.42,.736),(104.76,.747),(104.89,.658),(105.116,.503),(105.223,.681),(105.385,.697),(105.434,.534),(106.47,.193),(106.552,.317)],'lead',12,.973,.126)
 m.cyl(p,106.526,h+r+.114,.046,'gold',8)
 for ang in np.arange(0,pi,pi/4):
  m.pipe([(*xyplus(p,ang,r*cos(q)),h+r*sin(q))for q in seq(0,tau,24)[:-1]],.035,'gold',5,closed=True)
 def orbit(a,v=.0,rad=1.276):
  t=.472
  return (p[0]+rad*cos(a)*cos(t)-v*sin(t),p[1]+rad*sin(a),h+rad*cos(a)*sin(t)+v*cos(t))
 m.shell([[orbit(a,v,ra)for a in seq(0,tau,36)[:-1]]for v,ra in [(-.194,1.251),(-.194,1.312),(.194,1.312),(.194,1.251),(-.194,1.251)]],'brass',.984,.15,cap=False)
 for v in [-.176,.176]:m.pipe([orbit(q,v,1.334)for q in seq(0,tau,32)[:-1]],.032,'gold',5,closed=True)
 for a in seq(0,tau,12)[:-1]:
  m.ball(orbit(a,0,1.348),.115,'gold',7,4,1.04)
 for ang in seq(.22,.22+tau,3)[:-1]:
  for s in [-1,1]:
   m.rod((*xyplus(p,ang+s*.324,.484),105.387),(*xyplus(p,ang,.712),105.902),.104,'pewter',6,r2=.161)
   m.rod((*xyplus(p,ang+s*.174,.832),106.153),(*xyplus(p,ang+s*.442,.829),106.828),.096,'pewter',6,r2=.071)
  m.ball((*xyplus(p,ang,.755),106.004),.249,'pewter',7,5,rz=.353)
  m.ball((*xyplus(p,ang,.885),106.356),.189,'pewter',8,5,rz=.23)
 m.ball((*p,h+r+.105),.113,'gold',7,4)
def crown(f):
 g=f.sub(f.L-TOWER,f.L)
 p=g.at(TOWER*.5,-3.127)
 m=f.m
 g.block(-.189,g.L+.226,92.628,97.031,-6.559,.224,M,.898,.166)
 for q in [g,m.wall(g.at(g.L,0),g.at(g.L,-TOWER)),m.wall(g.at(g.L,-6.54),g.at(0,-6.54)),m.wall(g.at(0,-6.54),g.at(0,0))]:
  # A short upper storey supports the high balustrade of the tower.
  band(q,93.251,.181,M,1.197,'belt',-.26,q.L+.26)
  q.block(.169,q.L-.157,94.113,96.264,-.132,.348,'dress',.826,.262)
  for x in centres(.456,q.L-.456,3):
   pane(q,x,94.163,96.171,1.376,.613,cols=2,rows=2,stone=M,sill=M,depth=.254,detail=False)
  for x in (.352,q.L-.352):
   q.block(x-.331,x+.331,93.79,96.452,.061,.448,M,.954,.146)
   q.block(x-.385,x+.385,95.958,96.298,.047,.539,M,.941,.116)
  band(q,96.202,.294,M,1.523,'cornice',-.593,q.L+.593)
  pedestals(q,-.219,q.L+.269,.295,97.05,98.247,16,M,2)
  urn(q,q.L+.187,.276,98.351,1.163,M)
  urn(q,q.L*.5,.274,98.351,.793,M)
 phase=f.angle+pi/8
 profile=[(96.983,3.231),(98.468,3.173),(98.621,3.286),(98.903,3.283),(99.027,3.005),
          (101.288,3.008),(101.506,3.232),(101.728,3.261),(101.798,3.44)]
 m.lathe(p,profile,M,8,.939,.141,phase)
 circle=ngon(*p,3.017,8,phase)
 for a,b in pairs(circle+circle[:1]):
  q=m.wall(a,b)
  pane(q,q.L/2,99.081,101.226,1.324,.251,rise=.611,rows=2,cols=2,stone='dress',casing=.158,sill=M,depth=.183,glass='glass')
  repeat_columns(q,[.161],.082,98.945,101.487,.157,M)
 m.cyl(p,101.797,104.71,3.406,'lead',8,.893,.227,r2=.762,phase=phase)
 for a in seq(phase,tau+phase,8)[:-1]:m.rod((*xyplus(p,a,3.419),101.794),(*xyplus(p,a,.765),104.756),.05,'zinc',6)
 sphere(m,p)
def main(out):
 path=zone(out,KEY,'30  ·  Forsyth’s','Corner of South St Andrew Street. Giant Ionic order, projecting eaves gallery, octagonal cupola and restored armillary sphere.')
 with out.begin(path,'Forsyth’s  ·  steel-frame block and service roofs')as m:
  f=axis(m,KEY);g=axis(m,KEY,4,2)
  body(m,KEY,64.52,93.241,[f,g],'render',1.,.106,.419)
  corner(m,f,g,64.97,93.586,.237,.234,M)
  f.block(.139,f.L-.197,93.172,94.028,-20.946,-.126,'render',.974,.169)
  f.block(.613,f.L-6.855,94.02,94.781,-4.018,-1.326,'zinc',.923,.191)
  f.block(.817,f.L-7.075,94.003,95.285,-18.71,-7.387,'pewter',.862,.148)
  f.block(.796,f.L-7.014,95.192,95.414,-18.753,-7.263,'zinc',.854,.142)
  for x in [2.5,5.03,10.653,12.11,24.056]:f.block(x,x+1.542,95.383,96.024,-11.18,-8.034,'anodised')
  f.block(4.416,8.551,77.841,84.524,-28.765,-21.1,'render',1.,.133)
 with out.begin(path,'Burnet’s five bays  ·  Princes Street',.007)as m:street(axis(m,KEY),False)
 with out.begin(path,'South St Andrew Street  ·  three returns',.007)as m:street(axis(m,KEY,4,2),True)
 with out.begin(path,'Octagonal lantern and Gilbert Bayes globe',.006)as m:crown(axis(m,KEY))
