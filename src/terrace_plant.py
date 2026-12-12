"""Seasonal canopy on the roof. The lower evergreens catch the light behind
the railings. Small growth, paving and fittings remain below eye level."""
from terrace_lib import *
from garden_trees import tree
def small_bush(m,p,z,k):
 R=rng('roof planting',k)
 # Separate twig and leaf geometry. Slender old shoots bend over the coping.
 bright=['station_privet','station_fern','station_ivy','station_brier'][k]
 for j in range([17,14,18,15][k]):
  a=j*2.39996+R.uniform(-.177,.177)
  spread=R.uniform(.057,.31);h=R.uniform(.153,.32)-.25*spread
  root=(*xyplus(p,a,.04),z-.031)
  end=(*xyplus(p,a,spread),z+h)
  mid=(*xyplus(p,a,.451*spread),z+h*.725)
  m.pipe([root,mid,end],.006,'station_bark',4)
  for u in range(7):
   t=.263+u*.111
   foot=lerp(mid,end,t)if t>.5 else lerp(root,mid,t+.37)
   angle=a+R.uniform(.37,1.21)*(-1 if u%2 else 1)
   d=R.uniform(.056,.111);s=R.uniform(.013,.031)
   up=R.uniform(.021,.056)
   tip=(*xyplus(foot,angle,d),foot[2]+up+R.uniform(-.047,.013))
   q=(*xyplus(foot,angle,d*.513),foot[2]+up*.838)
   wing=(*xyplus(q,angle+.5*pi,s),q[2]+R.uniform(-.011,.018))
   wing2=(*xyplus(q,angle-.5*pi,s),q[2]+R.uniform(-.011,.016))
   ma=bright if R.random()<.53 else R.choice(['station_pineleaf','station_ivy','station_russet'])
   m.face([foot,wing,tip,q],ma,R.uniform(.761,1.193),.084)
   m.face([foot,q,tip,wing2],ma,R.uniform(.597,1.116),.147)
  if j%5==0 and k in (1,2):m.ball(end,.021,'station_rose',6,4,.736,.13)
def beds(out,path):
 R=rng('market margin')
 count=0
 def bush(p,z,s=1.,k=None):
  nonlocal count
  count+=1
  if k is None:k=R.randrange(4)
  a=R.uniform(-pi,pi)
  scale=(s,s,s*R.uniform(.874,1.15))
  v=instance(out,path,'Holly '+str(k),'Roof planting %03d'%count,(*p,z),a,scale)
  if v:
   with v:small_bush(v,p,z,k)
 for g in PLANTERS:
  lo=g.buffer(-.267,join_style='mitre')
  a=lo.bounds
  h=street(g.centroid.x)+.49
  for j in range(9):
   for trial in range(18):
    p=(R.uniform(a[0],a[2]),R.uniform(a[1],a[3]))
    if lo.contains(Point(*p)):break
   if lo.contains(Point(*p)):bush(p,h,R.uniform(.814,1.37))
 # Pockets along the original rounded rim. Preserve the two entrance gaps.
 south=LineString(ANGLE)
 for s in seq(1.03,south.length-.91,35):
  p=south.interpolate(s).coords[0]
  q=south.interpolate(s+.368).coords[0]
  a=Wall(None,p,q).at(.0,-R.uniform(.764,1.277))
  if LAWN.buffer(-.173).contains(Point(a)):bush(a,67.191,R.uniform(.918,1.617))
 for j in range(12):
  p=(-11.94+R.uniform(-.691,.071),17.63+.848*j+R.uniform(-.153,.121))
  if STRIP.buffer(-.153).contains(Point(p)):bush(p,66.533,R.uniform(.691,1.245))
 # Wedge between the two approaches to street level.
 planter=cut([(-14.931,9.412),(-9.994,9.309),(-10.238,13.995),(-10.443,13.823)])
 for j in range(26):
  for trial in range(16):
   p=(-14.326+R.random()*4.015,9.613+R.random()*3.927)
   if planter.buffer(-.237).contains(Point(*p)):break
  if planter.buffer(-.224).contains(Point(*p)):bush(p,65.003,R.uniform(.831,1.254),j%4)
 # Dense planted scatter at the east end stays below the lift sightline.
 for j in range(14):
  p=(-126.921+R.uniform(-.481,.617),-4.71+j*2.365)
  if EAST_GARDEN.buffer(-.187).contains(Point(p)):bush(p,67.268,R.uniform(.865,1.645))
 # A few dried seed heads survive the cold along the two exposed lawns.
 with out.begin(path,'Wind-bent grasses  ·  shallow margins')as m:
  for g,z in [(STRIP,66.539),(LAWN,67.195),(ISLE,66.912)]:
   inside=g.buffer(-.263,join_style='mitre').difference(union(*PAVS))
   if not hasattr(inside,'exterior'):continue
   line=LineString(inside.exterior.coords)
   for i in range(round(line.length*1.7)):
    p=line.interpolate(R.uniform(.07,line.length-.04)).coords[0]
    h=R.uniform(.051,.181)
    for j in range(9):
     a=j*2.4;start=(*xyplus(p,a,R.uniform(.004,.03)),z-.024)
     end=(*xyplus(p,a,R.uniform(.012,.085)),z+h*R.uniform(.41,1.12))
     tip=(end[0]-.028,end[1]+.003,end[2])
     q=(*xyplus(start,a+1.571,.008),start[2])
     m.face([start,q,tip],R.choice(['station_privet','station_fern','station_russet','station_ivy']),R.uniform(.712,1.293))
def standards(out,path):
 # Roof trees read as slim five-metre crowns, well below the street facades.
 # Four of five pointed planters have sizeable returns, plus the south-west tub.
 p0=(-37.215,-24.02)
 z0=street(p0[0])+.411
 with out.begin(path,'Tapered corner bed',.007)as m:
  p=cut([(-39.412,-25.806),(-35.321,-25.684),(-37.288,-22.465)])
  m.solid(p,z0-1.228,z0-.052,S,.877,.19)
  m.solid(p.buffer(.037,join_style='mitre').difference(p.buffer(-.196,join_style='mitre')),z0-.128,z0+.057,C,.931,.126)
  m.solid(p.buffer(-.151,join_style='mitre'),z0-.083,z0,'earth')
 specimens=[]
 for i,h,w in [(0,5.262,3.79),(1,5.661,3.493),(3,5.482,3.831),(4,4.859,3.377)]:
  p=PLANTERS[i].representative_point().coords[0]
  z=street(PLANTERS[i].centroid.x)+.49
  specimens.append((p,z,h,w))
 specimens.append((p0,z0,5.927,3.986))
 sets={}
 for i,(p,z,h,w)in enumerate(specimens):
  a=i*1.76
  kind=['ash','cherry'][i%2]
  label='Terrace crown %02d'%(i+1)
  if not kind in sets:
   token=tree(out,path,label,(*p,z-.023),h,w,kind,427+i*66,a,.181,1)
   sets[kind]=(token,a,h,w)
  else:
   token,t,oldh,oldw=sets[kind]
   out.repeat(path,label,token,(*p,z-.023),a-t,(w/oldw,w/oldw,h/oldh))
  with out.begin(path,'Tree collar %02d'%(i+1),.002)as m:
   for s in [-1.,1.]:
    q=xyplus(p,a,s*.231)
    m.cyl(q,z-.056,z+.861,.031,'station_teak',7,.97,.203)
    m.rod((*q,z+.761),(*p,z+.784),.017,CHAR,5,square=True)
   m.pipe([(*v,z+.023)for v in ngon(*p,.313,12)],.013,CHAR,5,closed=True)
def furniture(out,path):
 def bin_at(p,z):
  model=instance(out,path,'Bin','Litter basket',(*p,z))
  if model:
   with model as m:
    m.lathe(p,[(z+y,r)for y,r in [(-.033,.263),(.045,.263),(.099,.234),(.681,.243),(.728,.244)]],I,13,.917,.186)
    m.lathe(p,[(z+y,r)for y,r in [(.891,.253),(.921,.252),(.983,.172),(1.037,.065),(1.041,.019)]],I,13,.926,.134)
    for h in [.115,.68,.932]:m.cyl(p,z+h-.009,z+h+.009,.25,'station_gilt',13,.796,.311)
    m.cyl(p,z+.677,z+.911,.161,CHAR,12,.634,.191)
    for a in seq(.0,tau,4)[:-1]:m.cyl(xyplus(p,a,.223),z+.722,z+.905,.026,I,6)
    for a in seq(.0,tau,12)[:-1]:m.cyl(xyplus(p,a,.238),z+.132,z+.66,.006,CHAR,4)
 for i in [5803881569,5803881571,5803881573,5803881577,5803881583]:
  p=nd[i][0]
  if GROUND.contains(Point(p)):bin_at(p,roof_deck(*p))
 for t in [(-105.883,kerb(-105.883)+.746),(-80.571,kerb(-80.571)+.684)]:bin_at(t,walk(*t))
 # Benches and the bicycle hoops sit along the terrace edge, clear of the
 # covered stair and the continuous footpath to the lift.
 for i,p in enumerate([(-71.441,8.793),(-75.169,8.576),(-62.316,9.384),(-17.082,9.008),(-118.998,5.328),(-119.005,12.463)]):
  if i==3:continue
  z=roof_deck(*p)
  v=instance(out,path,'Bench','Roof seat',(*p,z),pi if i<3 else -pi*.51)
  if v:
   with v as m:
    f=m.wall(p,xyplus(p,pi,1.))
    for x in [-.729,.729]:
     f.block(x-.037,x+.037,z-.116,z+.431,-.189,.203,I)
     f.block(x-.031,x+.031,z+.36,z+.826,-.246,-.177,I)
     f.block(x-.028,x+.028,z+.434,z+.622,.119,.171,I)
     f.block(x-.028,x+.028,z+.582,z+.627,-.191,.184,I)
    for d in seq(-.151,.171,4):
     f.block(-.951,.951,z+.412,z+.458,d-.036,d+.036,'station_oak',.934,.177)
    for h in [.561,.683,.796]:f.block(-.951,.951,z+h-.052,z+h+.052,-.186,-.136,'station_panels',.879,.128)
 with out.begin(path,'Stainless steel cycle hoops')as m:
  for i in range(5):
   p=(-119.617,-2.536+i*.93);x,y=p;z=roof_deck(*p)
   pts=[(x-.392,y,z-.014),(x-.392,y,z+.702),(x-.315,y,z+.807),
        (x+.324,y,z+.807),(x+.392,y,z+.716),(x+.392,y,z-.042)]
   m.pipe(pts,.029,AL,8)
   m.rod((x-.392,y,z+.323),(x+.392,y,z+.323),.018,AL,6)
def main(out):
 path=out.group(PATH+' / Terrace planting','Measured street-side crowns, a few pockets of evergreen and the two main lawn margins.')
 standards(out,path+' / Young trees')
 beds(out,path+' / Ground cover')
 furniture(out,path+' / Street furniture')
