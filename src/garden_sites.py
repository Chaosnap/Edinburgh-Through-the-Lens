"""Survey plan shared by terrace, slopes and banks. Local v is positive
down the slope from the centre of the long Gothic parapet. Local u is west.
"""
from craft import *
from geography import ways
from earthworks import gardens,railway,unify,square
from dataclasses import dataclass
A=.041347
CA,SA=cos(A),sin(A)
E0=(41.914,4.889)
def plan(u,v,at=E0):
 return at[0]+u*CA-v*SA,at[1]+u*SA+v*CA
def along(x,y):
 return CA*(x-E0[0])+SA*(y-E0[1])
def offset(x,y):
 return CA*(y-E0[1])-SA*(x-E0[0])
def corridor(u,v,a,b):
 return Polygon([plan(x,y)for x,y in rect(u,v,a,b)])
TERRACE=[(18.55,63.735),(20.317,63.93),(23.314,64.339),(28.416,64.687),
 (34.189,64.991),(39.311,65.089),(44.412,65.089),(59.,65.039),(65.,65.004),
 (86.11,64.989),(94.31,65.012),(106.53,65.042),(112.04,65.042),(123.71,64.908),
 (134.31,64.723),(149.71,64.556)]
_tx,_th=np.array(TERRACE).T
def brow(x):return float(np.interp(x,_tx,_th))
@dataclass(frozen=True)
class Flight:
 label:str
 u:float
 width:float
 top:float
 base:float
 osm:int
 start:float=.476
 final:float=7.354
 radius:float=3.046
 arc_end:float=7.456
 count:int=21
 @property
 def run(self):return (self.final-self.start)/(self.count-1)
 @property
 def rise(self):return (self.top-self.base)/self.count
 @property
 def curve(self):return self.arc_end-self.radius
 @property
 def length(self):return self.curve+self.radius*pi*.5
 def at(self,x,v):return plan(x+self.u,v)
 def foot(self,v):
  h=min(self.radius,max(0.,v-self.curve))
  return self.width+self.radius-sqrt(max(.0,self.radius**2-h*h))
 def xy(self,s,sign=1,d=0.):
  k=max(.0,(s-self.curve)/self.radius)
  v=min(s,self.curve)+(self.radius-d)*sin(k)
  u=self.width+self.radius-(self.radius-d)*cos(k)
  return self.at(sign*u,v)
 def angle(self,s,sign=1):
  return A+.5*pi-sign*max(.0,(s-self.curve)/self.radius)
 def ground(self,s):
  v=min(s,self.curve)+self.radius*sin(max(.0,(s-self.curve)/self.radius))
  r=(v-.154)/(self.final-.154)
  return self.top+(self.base-self.top)*min(1.,max(0.,r))
 def mask(self):
  # Cut to the buried face of the stone cheek, not through the bottom
  # landing. The splayed ends are circular in plan.
  edge=[self.at(self.width,-.394)]
  edge.extend(self.xy(s)for s in seq(self.curve,self.length,22))
  edge.append(self.at(self.foot(self.arc_end),self.arc_end+.435))
  other=[self.at(-self.foot(self.arc_end),self.arc_end+.435)]
  other.extend(self.xy(s,-1)for s in seq(self.length,self.curve,22))
  other.append(self.at(-self.width,-.394))
  return Polygon(edge+other)
EAST=Flight('East  ·  Livingstone',.0,2.377,65.089,61.566,5584986)
WEST=Flight('West  ·  lime avenue',67.254,2.446,65.042,61.544,5584988)
FLIGHTS=[EAST,WEST]
STEPS=unify(*(f.mask()for f in FLIGHTS))
def patch(i):
 return Polygon(ways[i][0]).buffer(0)
def trail(i):return LineString(ways[i][0])
def cut(p,x1,x2):
 return p.intersection(box(x1,-101.,x2,234.))
def curved(line,w):
 return line.buffer(w,quad_segs=4)
NORTH_LIMIT=150.962
SOUTH_LIMIT=104.581
NORTH=gardens.intersection(box(11.714,-23.,NORTH_LIMIT,93.)).difference(railway.buffer(.868,quad_segs=2))
SOUTH=gardens.intersection(box(11.639,132.,SOUTH_LIMIT,197.)).difference(railway.buffer(.854,quad_segs=2))
# The original flagstones are kept around the four staircases of the
# monument and directly under the little wooden ticket office.
PLAZA=Polygon([(66.767,-16.064),(86.18,-15.394),(85.674,4.611),(66.116,3.937)])
FLAGS=box(59.17,-21.62,93.32,6.318)
HIGH=unify(*(patch(i)for i in [238843297,238843301,313245457])).difference(PLAZA)
TREE_RING=Point(16.02,-.771).buffer(1.014,quad_segs=8)
TOP_FOOT=unify(corridor(-46.,-29.,117.,.018),Polygon([(13.1,2.),(23.92,1.5),(23.98,4.56),(20.11,5.8),(19.286,7.382),(17.011,9.78),(14.221,7.539),(13.1,4.373)]))
TOP_FOOT=TOP_FOOT.difference(patch(313245460).intersection(box(12.,0.,25.,7.53)))
TOP=TOP_FOOT.intersection(NORTH).difference(HIGH)
CROSS1=trail(5584990)
CROSS2=trail(5584992)
CROSS3=trail(5584993)
# Extend the lower allée up to the next path junction.
MIDDLE=LineString([(160.3,18.904),(126.284,17.671)]+ways[23970955][0])
LOWER=LineString([(159.971,32.014)]+ways[5584992][0])
GATE=LineString([(15.247,171.985)]+list(reversed(ways[5584995][0][:-1]))+list(reversed(ways[5584994][0][:-1])))
HIGHBANK=trail(5584996)
NORTH_ROUTES=[(CROSS1,1.391),(MIDDLE,2.112),(LOWER,1.366),(CROSS3,1.321)]
SOUTH_ROUTES=[(GATE,1.396),(HIGHBANK,1.232)]
NORTH_PATHS=unify(TOP,*[curved(g,w)for g,w in NORTH_ROUTES])
# A generous margin into each landing, including the ends of the bowed
# copings. Warm corners keep the walks tangent to the stair piers.
LANDINGS=unify(*(corridor(f.u-f.width-f.radius-.186,f.final-.101,f.u+f.width+f.radius+.186,f.final+1.813)for f in FLIGHTS))
NORTH_PATHS=unify(NORTH_PATHS,LANDINGS).buffer(.538,quad_segs=4).buffer(-.538,quad_segs=4).intersection(NORTH)
SOUTH_PATHS=unify(*[curved(g,w)for g,w in SOUTH_ROUTES]).buffer(.613,quad_segs=5).buffer(-.613,quad_segs=5).intersection(SOUTH)
GATES=unify(
 Polygon([(13.31,.718),(15.862,.697),(16.96,4.18),(12.879,4.315)]),
 Polygon([(13.94,170.24),(16.939,170.14),(19.72,170.334),(17.577,173.14),(15.91,173.296)]))
WALKS=unify(NORTH_PATHS,SOUTH_PATHS,GATES.intersection(unify(NORTH,SOUTH))).difference(TREE_RING)
LAWN=unify(NORTH,SOUTH).difference(WALKS.buffer(-.098,quad_segs=2)).difference(STEPS.buffer(-.043,quad_segs=2)).difference(GATES.buffer(-.017))
TAR=WALKS.difference(FLAGS).difference(STEPS.buffer(-.046,quad_segs=2))
LIVINGSTONE=(42.639,-9.938)
