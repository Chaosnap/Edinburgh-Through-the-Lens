"""Sparse organic matter gathered along the Waverley kerbs after rain."""
from craft import *
from bridge_marks import surface_layout
from bridge_table import driving
from earthworks import walk,kerb
def pavement_z(x,y):
 return walk(x,y)+.002
def road_z(x,y):
 if 68.22<y<110.18:return driving(x,y)
 query=surface_layout()
 if query:
  tree,tiles,planes=query
  p=Point(x,y);hit=tree.query(p,predicate='intersects')
  if hit.size:
   a,b,c=planes[hit[0]]
   return float(a*x+b*y+c)
 return driving(x,y)
def leaf(m,p,R,onstone,kind):
 angle=R.choice([1.36,-1.771])+R.uniform(-1.108,.957)
 f=m.wall(p,xyplus(p,angle,1))
 L=R.uniform(.047,.137)
 W=L*R.uniform(.242,.431)
 rise=L*R.uniform(.027,.127)
 bow=R.uniform(-.131,.175)*L
 tint=R.uniform(.118,.992)
 age=R.random()
 z=road_z(*p) if not onstone else pavement_z(*p)
 grad=walk(p[0],p[1]+.5)-walk(p[0],p[1]-.5)
 def pt(u,d,h=0):
  x,y=f.at((u-.5)*L,d*W+bow*u*u)
  return x,y,z+grad*(y-p[1])+.00163+h
 shape=[[ (0,.02),(.142,.385),(.316,.668),(.395,.628),(.524,.872),(.686,.646),(.798,.552),(.939,.124),(1.,.01)],
        [(0,.031),(.169,.215),(.124,.652),(.268,.51),(.247,.888),(.401,.649),(.593,1.),(.579,.703),(.68,.513),(.82,.512),(.772,.301),(1.,.008)]][kind]
 for side in [-1,1]:
  q=[]
  for j,(u,d) in enumerate(shape):
   tmax=j/(len(shape)-1)
   width=d*R.uniform(.883,1.061)
   tip=rise*max(0.,u-.76)*3.52
   spine=pt(tmax,0,rise*.29*sin(pi*tmax)+tip)
   edge=pt(u,width*side,rise*d*R.uniform(.177,.742)+tip)
   if q:
    s0,e0=q
    v=[s0,spine,edge,e0]
    if side==1:v.reverse()
    m.face(v,'bridge_leaf',tint,age)
   q=spine,edge
 m.rod(pt(-.254,0,.0015),pt(.147,0,.0013),.00083,'bridge_leaf',4,tint*.685,age,r2=.00113)
def chip(m,p,R,onstone):
 z=pavement_z(*p) if onstone else road_z(*p)
 size=R.uniform(.0025,.012)
 n=R.randint(4,6);ang=R.uniform(0,tau)
 ring=[]
 for k in range(n):
  a=ang+k*tau/n
  x,y=xyplus(p,a,R.uniform(.53,1.22)*size)
  ring.append((x,y,z+R.uniform(-.0001,.0024)))
 m.shell([ring,[(.53*x+.47*p[0],.53*y+.47*p[1],h+size*R.uniform(.101,.451))for x,y,h in ring]],R.choice(['bridge_sill','grime','wornedge','bridge_joint']),R.uniform(.439,1.23),R.uniform(.08,.433))
def scatter(out,path):
 R=rng('Gutter drift',2019)
 for side in [0,1]:
  with out.begin(path,['Gutter · station side','Gutter · garden side'][side])as m:
   for i in range(53):
    y0=R.uniform(-.526,164.61)
    foliage=R.random()<(.351 if side==0 else .79)
    stone=R.random()<.398
    N=R.randint(3,12) if foliage else R.randint(4,17)
    if 69.<y0<109.:N//=2
    for k in range(N):
     y=y0+R.gauss(0,.393)
     d=R.expovariate(5.81 if stone else 7.17)
     x=kerb(y,side)+(1 if side==0 else -1)*(.041+min(.753,d))*(-1 if stone else 1)
     if stone and 69.6<y<108.731:x+=(-1 if side==0 else 1)*.241
     if foliage:leaf(m,(x,y),R,stone,int(R.random()<.35))
     else:chip(m,(x,y),R,stone)
def main(out,root):
 path=out.group(root+' / Gutter drift','Small fragments of leaf litter, fragments of stone and grit after rainfall. Both sides of the bridge only.')
 scatter(out,path)
