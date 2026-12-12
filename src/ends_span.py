"""The sliver of the south span visible down Market Street.
The arches continue north across the railway outside the modeled approach.
"""
from craft import *
from geography import ways,buildings
from stone import mould
from bridge_structure import segment
from joinery import Light,sash
from roofscape import pitched,roofcone
from shapely.ops import unary_union

def abutment(out,root):
 path=out.group(root+' / Market Street  ·  last bay','Visible end of the southern arch of North Bridge above Market Street. No extension north across the platforms.',HES='LB30035',OSM='380552925')
 pt=ways[380552925][0]
 q=pt[5];a=pt[4]
 def line(y):return lerp(a,q,(y-a[1])/(q[1]-a[1]))
 start=165.268;stop=199.152
 with out.begin(path,'Skew of the south arch  ·  6 iron girders and entablature')as m:
  f=m.wall(line(start),line(stop));end=f.L
  span=53.1;entry=191.531;centre=entry-span*.5
  A=entry-start
  def deck(x):return 72.782+x*.032
  def arch(x):return deck(x)-14.784+11.255*sqrt(max(0.,1.-((x+start-centre)/(span*.5))**2))
  # The existing profile of Market Street must remain open to the sky
  # below the arch at its southern springing.
  segment(f,.0,end,deck(0.)-.823,deck(end)-.823,.832,-24.16,.082,'bridge_under')
  segment(f,.0,end,deck(0.)-.126,deck(end)-.126,.183,-24.197,.138,'tar')
  for d in [-.023,-4.784,-9.623,-14.487,-19.318,-24.107]:
   g=f.sub(.0,A,d)
   edge=d in (-.023,-24.107)
   wide=.267 if edge else .178
   h=1.237 if edge else .772
   vals=seq(0.,A,24)+[A-.314,A-.105,A-.021]
   vals.sort()
   for l,r in zip(vals,vals[1:]):
    u,v=arch(l),arch(r)
    segment(g,l,r,u,v,h,-wide,wide,'whitewood' if edge else 'iron',.729)
    for level in [0.,h-.118]:
     segment(g,l,r,u+level,v+level,.127,-wide-.051,wide+.051,'oxblood' if edge else 'graphite',1.242)
  for l in seq(.0,A,12):
   u=arch(l);top=deck(l)
   f.block(l-.085,l+.085,u+.216,u+.458,-24.142,.152,'graphite')
   f.block(l-.137,l+.137,top-.956,top-.701,-24.158,.094,'iron')
   for d in [-4.784,-9.623,-14.487,-19.318]:
    f.block(l-.072,l+.072,u+.745,top-.876,d-.163,d+.163,'rail')
  # Cast spandrel arcade alongside a cream and red outer flange.
  head=lambda x:deck(x)-1.681
  for i in range(14):
   l=A*i/14;r=A*(i+1)/14
   c=(l+r)*.5;H=head(c)
   if H-arch(l)<1.924:continue
   p=[(l,arch(l)+.941),(r,arch(r)+.941),(r,head(r)+.414),(l,head(l)+.414)]
   opening=Polygon(arcwindow(c,arch(r)-.292,r-l-.301,H-.623,.709,9))
   f.poly(Polygon(p).difference(opening),-.128,.088,'bluegrey',1.629,.247)
   f.tube(arc(c,H-.623,(r-l-.243)*.5,10,rz=.729),.11,.077,'whitewood',5)
   f.block(l-.069,l+.069,arch(l)+.839,H-.644,-.237,.148,'bluegrey',1.373)
   f.block(l-.109,l+.109,H-.758,H-.614,-.163,.171,'brass')
  for height,w,d,ma in [(-1.43,.469,.312,'bluegrey'),(-1.031,.176,.389,'oxblood'),(-.857,.883,.406,'slateblue'),(-.133,.216,.469,'whitewood'),(.013,.237,.408,'slateblue'),(.229,1.273,.178,'bluegrey'),(1.46,.113,.331,'oxblood'),(1.561,.189,.384,'whitewood')]:
   segment(f,0,end,deck(.0)+height,deck(end)+height,w,-.263,d,ma,1.107)
  for l,r in zip(seq(.0,end,17),seq(.0,end,17)[1:]):
   u=deck(l);v=deck(r)
   segment(f,l+.098,r-.091,u+.536,v+.536,.661,.155,.228,'lead',1.383)
   f.block(l-.082,l+.082,u+.135,u+1.568,-.306,.317,'slateblue')
   segment(f,l+.084,r-.073,u+1.185,v+1.185,.069,.18,.273,'oxblood')
   for x in [l,l+.94]:
    f.block(x-.149,x+.149,u-1.103,u-.404,.116,.493,'iron')
    f.block(x-.16,x+.16,u-.439,u-.323,.082,.516,'dress')
  f.block(A-.022,end+.144,53.67,72.842,-24.172,.159,'ashlar',.761,.313)
  for v in [A+1.271,end-.971]:
   f.block(v-1.064,v+1.063,55.39,74.293,-.215,.512,'courses',.789,.266)
   for z in [60.832,71.886,73.431]:mould(f,v-1.237,v+1.231,z,1.086,'dressdark',.508,'cornice')
   f.block(v-1.123,v+1.124,73.987,75.334,-.508,.546,'mass')
   f.block(v-1.217,v+1.221,75.233,75.477,-.597,.652,'smoke')
  # The three nearest lamp standards on the approach.
  for x in [2.186,18.972,31.741]:
   p=f.at(x,-.237);z=deck(x)
   m.cyl(p,z-.044,z+6.238,.087,'rail',7)
   g=m.wall(p,f.at(x,-2.412))
   g.rod((.0,.0,z+6.038),(1.193,.0,z+5.897),.043,'graphite',6)
   g.block(1.073,1.477,z+5.644,z+5.921,-.123,.123,'rail')
   g.block(1.104,1.434,z+5.543,z+5.648,-.088,.088,'ivory')
 with out.begin(path,'Scotsman Steps  ·  short return up to the abutment')as m:
  g=buildings[288924177][0]
  m.solid(g,56.845,73.901,'mass',.913,.353)
  for a,b in zip(g.exterior.coords,g.exterior.coords[1:]):
   if max(a[1],b[1])>200.43 or dist(a,b)<1.3:continue
   if not g.exterior.is_ccw:a,b=b,a
   f=m.wall(a,b)
   mould(f,.0,f.L,73.396,.977,'smoke',.0,'cornice')
   for j in range(max(1,round(f.L/2.081))):
    x=f.L*(j+.5)/max(1,round(f.L/2.081))
    for z in [59.078,63.541,67.934]:
     f.block(x-.514,x+.514,z,z+2.52,-.081,.033,'glass')
     f.windowframe(x,z-.107,1.233,2.797,.123,.013,.106,'smoke')
   for z in [62.572,67.094,71.33]:mould(f,.0,f.L,z,.69,'dressdark')
  # Only the north wall visible from Market Street and a short roof return.
  # Do not overlap the station premises on the opposite side of the street.
  p=(-170.777,191.18);q=(-154.648,191.449)
  g=buildings[289728726][0].intersection(box(-194.963,190.092,-154.49,205.131))
  f=m.wall(p,q)
  m.solid(g.difference(Polygon([f.at(u,d)for u,d in [(-.05,-.4),(f.L+.22,-.4),(f.L+.22,1.),(-.05,1.)]])),57.71,91.627,'ashlar',.827,.318)
  lights=[]
  for j in range(5):
   x=f.L*(.5+j)/5.
   for k,z in enumerate([59.004,64.368,69.12,74.043,78.949,83.382,87.622]):
    lights.append(Light(x,z,1.772,2.851,2,1,'sash','bare',.622 if not k else .0))
  f.poly(box(.0,57.713,f.L,91.641).difference(unary_union([v.poly()for v in lights])),-.448,.0,'courses',.879,.314)
  for v in lights:sash(f,v,-1,trim=False)
  for z in [63.528,73.342,82.469,91.107]:
   mould(f,-.11,f.L+.092,z,.989,'dress',.025,'cornice')
  pitched(m,g,91.582,6.31,p,q,hip=2.226,ma='tiles',shade=.812,rich=0)
  for x in [1.294,f.L-1.336]:
   pt=f.at(x,-1.462)
   m.cyl(pt,64.0,93.77,1.78,'ashlar',9)
   roofcone(m,pt,93.711,100.486,1.947,9,ma='zinc',ribs=False)
