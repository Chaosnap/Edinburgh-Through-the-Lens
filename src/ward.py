"""Looking from the Advocate's pend down to the Forth. The glass box, swan-neck
and rosettes are a single street fitting scaled from the sightline through the arch.
"""
from craft import *
from math import exp
from garden_trees import tree
from publican import floral
def wynd_light(f,x,z,d=1.28,s=1.,power=18):
 # The elbow, knuckle and cable roll are the silhouette of the hood.
 a=f.angle+pi*.25; m=f.m
 ma='rail';cast='bridge_columnhead';glint='bridge_bolt'
 p=f.at(x,d)
 def at(v,h,t=0):return f.pos(x+t*s,d+v*s,z+h*s)
 f.block(x-.094*s,x+.094*s,z-.376*s,z+.287*s,-.042,.082,cast)
 for u in [-.295,.217]:
  f.rod((x,-.027,z+u*s),(x,.124,z+u*s),.073*s,ma,12)
  f.rod((x,.122,z+u*s),(x,.153,z+u*s),.027*s,glint,6)
 for k in (-.752,-.426,-.184):
  m.rod(at(k,-.143),at(k+.033,-.143),.061*s,cast,12)
 m.pipe([f.pos(x,.076,z-.143*s)]+[at(-.183+.154*cos(q),.011+.154*sin(q))for q in seq(-pi/2,0,11)]+[at(-.029,.179)],.043*s,ma,12)
 for v0 in (-.21,-.097):
  points=[f.pos(x,.064,z+v0*s),at(-.328,v0),at(-.123,v0+.042),at(-.032,v0+.128)]
  m.pipe(points,.014*s,cast,8)
 for sign in (-1,1):
  points=[at(-.033,.069,.038*sign),at(-.064,.196,.188*sign)]
  points+=[at(-.099,.241-.052*cos(q),(.191+.048*sin(q))*sign)for q in seq(0,1.86*pi,11)]
  m.pipe(points,.0123*s,ma,7)
 def spin(b,h=ma,n=14,caps=True):
  m.lathe(p,[(z+v*s,r*s)for v,r in b],h,n,.919,.171,phase=a,caps=caps)
 spin([(.017,.031),(.048,.059),(.067,.064),(.073,.094),(.087,.096),(.094,.063),(.136,.056),(.164,.087),(.191,.121),(.217,.134)],cast,18)
 spin([(.182,.157),(.211,.238),(.223,.264),(.244,.252),(.267,.236)],ma,4)
 spin([(.258,.234),(.755,.331)],'rainpane',4,False)
 # Recessed warm mantle and burner behind the four glass panes.
 spin([(.232,.088),(.278,.08),(.312,.048),(.319,.073),(.343,.06),(.356,.077)],'brass',12)
 spin([(.33,.06),(.407,.039),(.443,.033)],'railblack',10)
 spin([(.364,.031),(.426,.043),(.494,.063),(.548,.065),(.58,.053),(.598,.034),(.607,.014)],'wynd_frost',18)
 for i in range(4):
  def corner(v,r):return (*xyplus(p,a+i*pi*.5,r*s),z+s*v)
  m.rod(corner(.244,.241),corner(.762,.339),.0158*s,ma,7)
  m.rod(corner(.261,.232),corner(.767,.323),.0067*s,'lead',5)
  m.rod(corner(.807,.397),corner(.91,.137),.011*s,cast,6)
  m.ball(corner(.81,.398),.019*s,ma,8,5)
 spin([(.736,.331),(.761,.368),(.783,.349),(.793,.411),(.808,.421),(.823,.376),(.842,.321),(.923,.124)],ma,4)
 spin([(.903,.102),(.916,.119),(.952,.119),(.966,.093),(.98,.121),(.998,.113),(1.011,.071),(1.053,.041),(1.065,.053),(1.094,.029)],cast,16)
 m.ball((*p,z+1.128*s),s*.061,ma,14,7,rz=.069*s)
 m.cyl(p,z+1.185*s,z+1.235*s,.024*s,glint,9,r2=.005*s)
 if power:m.out.light(m.path,'Apricot mantle',(*p,z+.687*s),(1.,.645,.348),power*.6,.077)
def panels(out,path):
 with out.begin(path,'Advocate’s Close   ·   upper lamp and anchor bolts')as j:
  f=j.wall((26.427,272.572),(25.311,289.002));x=13.992
  wynd_light(f,x,87.41,1.29,1.161,28)
  # Bracket feeds down and away from the mullion.
  j.pipe([f.pos(x,.084,87.175),f.pos(x,.112,86.566),f.pos(x+.071,.113,86.491),f.pos(x+.705,.117,86.442)],.012,'railblack',6)
  for z in [86.66,86.917]:f.block(x-.04,x+.041,z-.02,z+.02,.008,.129,'bridge_bolt')
  f.block(x+.602,x+.787,86.286,86.534,-.01,.164,'rail')
  f.windowframe(x+.699,86.295,.153,.211,.013,.163,.185,'lead')
  scrolled(j)
def scrolled(m):
 # A second bracket glimpsed under the first, reaching from the lower flight.
 f=m.wall((27.479,254.594),(26.427,272.572));x=16.13
 wynd_light(f,x,84.47,.914,.818,17.)
 for h in [84.14,84.54]:
  f.block(x-.094,x+.104,h-.067,h+.068,-.124,.122,'rail')
 for side in (-1,1):
  m.pipe([f.pos(x,.448-.361*cos(t),84.266-.27*sin(t))for t in seq(.003,pi,16)],.013,'rail',7)
  points=[]
  for t in seq(-.44,2.6*pi,35):
   r=.198*exp(-.158*(t+.44))
   points.append(f.pos(x+.012*side,.406+side*(.187+r*cos(t)),84.088+.88*r*sin(t)))
  m.pipe(points,.013,'rail',7)
def rim(out,path):
 R=rng(285.11,'ballasted upper court')
 with out.begin(path,'Parapet   ·   rolled flashings and gravel')as m:
  f=m.wall((36.407,274.411),(29.473,274.153))
  for i in range(10):
   l=f.L*i/10
   f.block(l+.001,l+f.L/10-.007,83.954,83.988,-.476,.103,'lead',R.uniform(.756,1.182),.211)
  # Loose aggregate around the skylights with debris piled at the kerb.
  for i in range(3034):
   x=R.uniform(.453,f.L-.467);d=R.uniform(-18.639,-.448)
   if x<f.L-1.149:d*=R.uniform(.696,1.)
   y=83.638;w=R.uniform(.013,.043)
   u=f.pos(x,d,y)
   ma=R.choice(['mossstone','step','grey','lime','grime'])
   p0=f.pos(x-w,d-.011,y);p1=f.pos(x+.016,d-w,y-.002)
   p2=f.pos(x+w,d+.008,y);p3=f.pos(x,d+.704*w,y-.001)
   peak=f.pos(x-.007,d,y+R.uniform(.009,.032));T=R.uniform(.583,1.14)
   for u,v in [(p0,p1),(p1,p2),(p2,p3),(p3,p0)]:m.face([u,v,peak],ma,T,.26)
  # Garden and fern clumps come into view above the boundary stones.
  q=m.wall((28.445,292.901),(29.484,274.129))
  for u,z,w in [(3.016,86.22,.896),(5.234,85.564,.809),(8.767,84.846,.708),(11.717,83.985,1.103),(17.712,82.539,.984)]:
   q.block(u-w/2,u+w/2,z-2.885,z-.03,-1.053,-.454,'rubble',.681,.314)
   q.block(u-w/2-.02,u+w/2+.019,z-.073,z+.039,-1.074,-.426,'mossstone',.882,.241)
   for k in range(5):
    floral(m,q.at(u+R.uniform(-.38,.38),R.uniform(-.809,-.428)),z+.037,R.uniform(.138,.337),'pub_ivy',None,5)
def square(out):
 path=out.group('07 / High Street / The kirkyard   ·   winter','Leafless trees beside Parliament Square. Locations inferred from the heights and crown outlines.')
 for i,(x,y,z,h,w) in enumerate([(-18.407,322.801,86.638,9.676,7.518),(-9.434,324.542,86.853,8.97,7.111)]):
  tree(out,path,'St Giles   /   '+str(i+1),(x,y,z-.052),h,w,'lime'if not i else 'sycamore',1867+923*i,.83+1.731*i,.057,quality=2)
  with out.begin(path,'Radial guards and iron grates '+str(i+1))as m:
   for k in range(18):
    a=2*k*pi/18;b=a+tau/18-.026
    m.solid(Polygon([xyplus((x,y),ang,r)for ang,r in [(a,.321),(a,.894),(b,.894),(b,.321)]]),z-.042,z+.008,'grime',.943,.112)
    m.rod((*xyplus((x,y),a,.318),z+.012),(*xyplus((x,y),a,.893),z+.012),.013,'rail',5)
   for k in seq(.298,.88,8):m.pipe([(*p,z+.012) for p in ngon(x,y,k,36)],.017 if k<.325 or k>.852 else .009,'rail',6,closed=True)
   for k in range(17):
    a=k*.538
    p=xyplus((x,y),a,.517+.293*cos(k*3.082))
    m.ball((*p,z+.034),.032,'grime',5,3,rz=.005)
def main(out):
 path=out.group('05 / Advocate’s Close / The lamp at the pend','South head of the stair seen from the arched passage.')
 panels(out,path);rim(out,path);square(out)
if __name__=='__main__':
 with File('ward') as out:main(out)
