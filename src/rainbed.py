"""Survey-space road repairs, wet channels and local films. Asphalt work is
clipped to the rendered tarmac triangles. On rougher flagging the stone arrises
break the water plane. All features are fixed in metres and independent of views.
"""
from earthworks import *
from service import cut,catalogue
from bridge_marks import stamp,stripmark,surface_layout
from shapely import points as spoints,distance as separation
from shapely.ops import unary_union
from shapely.affinity import rotate
from shapely.geometry import MultiPoint
from functools import lru_cache
@lru_cache(None)
def tar_mask():
 return main.intersection(box(-24.7,-39.8,30.6,192.51)).difference(box(-12,68.211,14.3,110.181)).difference(cut('tarmac'))
def linepatch(m,points,thickness,R,tone=1.,branches=True):
 line=LineString(points);L=line.length
 n=max(5,round(L/R.uniform(.091,.21)))
 z=np.array([line.interpolate(i/n,normalized=True).coords[0] for i in range(n+1)])
 v=np.diff(z,axis=0,append=z[-1:]);v[-1]=v[-2]
 v/=np.maximum(.00001,np.linalg.norm(v,axis=-1)[:,None])
 normal=v[:,[1,0]]*[1,-1]
 positions=z+normal*np.array([thickness*(R.uniform(-.24,.226)+.243*sin(15.337*i/n)+.078*sin(i*.42))for i in range(n+1)])[:,None]
 width=np.array([thickness*R.uniform(.36,.675)for _ in range(n+1)])[:,None]
 def profile(scale):
  a=positions+scale*normal*width;b=positions-scale*normal*width
  return Polygon([*a,*b[::-1]]).buffer(0).intersection(tar_mask())
 stamp(m,profile(1.46),'street_line',.00119,tone*.908,.17)
 stamp(m,profile(1.),'street_seal',.00151,tone,.22)
 stamp(m,profile(.346),'street_crack',.001772,tone*.821,.408)
 if branches:
  for i in range(1,n-1):
   if R.random()>.054:continue
   sign=R.choice([1,-1])
   chain=[positions[i]]
   for j in range(R.randint(2,7)):
    chain.append(chain[-1]+normal[i]*sign*R.uniform(.027,.127)+v[i]*R.uniform(-.121,.221))
   stamp(m,stripmark(chain,R.uniform(.008,.027)).intersection(tar_mask()),'street_crack',.00183,tone,.546)
   for j in range(R.randint(1,6)):
    p=positions[i]+normal[i]*R.uniform(-.126,.107)+v[i]*R.uniform(-.132,.073)
    stamp(m,Point(*p).buffer(R.uniform(.007,.023),resolution=2).intersection(tar_mask()),'street_mastic',.00186,tone*.89,.33)
def expansion(m,y,R):
 l=kerb(y);r=kerb(y,1)
 for d,w,k,h in [(0,.168,'street_mastic',.00122),(-.049,.046,'street_seal',.00181),(.055,.051,'street_seal',.00184),(-.015,.031,'street_crack',.00196),(.0035,.0055,'street_edge',.00214)]:
  pts=[(x,y+.004*(x-.53)+d) for x in [l-.06,r+.06]]
  stamp(m,stripmark(pts,w).intersection(tar_mask()),k,h,R.uniform(.76,1.14),.29)
def roadwork(out):
 path=out.group('01 / Ways and drainage / Rolled asphalt','Repair seams, pitch ribbons, patches and threshold breaks. Follow the actual road mesh.')
 R=rng('Seal and feather')
 with out.begin(path,'Resurfaced trenches, manhole collars and potholes')as m:
  for x,y,w,h,a in [(-.774,31.13,3.042,1.887,-.054),(3.91,45.979,1.55,4.442,.052),(-.742,59.442,1.653,.564,-.064),(-.671,65.071,1.166,2.441,-.053),(-2.43,115.156,1.369,6.865,.007),(1.232,129.731,2.611,1.631,-.046),(-1.156,148.,1.317,4.758,-.016),(-.697,159.779,1.316,1.724,.041),(4.678,164.093,.587,5.864,-.169),(2.615,175.935,7.937,.524,.11),(-2.801,182.061,1.526,5.254,-.188),(-5.807,184.613,6.051,.892,.084),(6.647,183.39,1.363,2.943,-.214)]:
   shape=rotate(box(x-w*.5,y-h*.5,x+w*.5,y+h*.5),a,origin=(x,y),use_radians=True)
   edge=shape.boundary.buffer(R.uniform(.02,.056),quad_segs=2,join_style=2)
   mask=tar_mask()
   stamp(m,shape.intersection(mask),'patch',.00072,R.uniform(.72,1.29),R.uniform(.06,.39))
   stamp(m,edge.intersection(mask),'street_line',.00093,R.uniform(.897,1.146),.224)
  for k,p,a,s,t,w,h,g in catalogue():
   if s!='tarmac':continue
   stamp(m,g.buffer(R.uniform(.073,.218),quad_segs=2).intersection(tar_mask()),'patch',.00079,t,.359)
   stamp(m,g.buffer(.023,quad_segs=2).intersection(tar_mask()),'street_crack',.00107,t,.452)
 with out.begin(path,'Sealed joints · parallel ruts and transverse seams')as m:
  expansion(m,68.088,R);expansion(m,110.307,R)
  repairs=[
   ([(1.989,4.044),(1.768,16.58),(1.084,36.32),(.876,49.11),(.494,64.5),(.442,68.0)],.078),
   ([(5.681,17.71),(5.62,31.32),(5.126,56.93),(4.594,66.17),(4.424,68.083)],.066),
   ([(-1.962,25.22),(-1.82,45.44),(-2.098,66.94)],.056),
   ([(.479,110.411),(.287,117.522),(.17,125.4),(.025,131.835),(.084,148.),(-.016,153.432)],.113),
   ([(3.989,110.441),(3.678,133.),(3.537,146.616),(3.779,151.856)],.081),
   ([(-3.138,112.183),(-2.704,118.218),(-2.837,148.417)],.063),
   ([(-.016,153.433),(.379,160.286),(.484,166.765),(.687,171.23)],.047),
   ([(-3.65,156.903),(-1.092,156.845),(-.104,157.132),(.265,157.151)],.044),
   ([(-9.237,181.817),(-4.286,181.891),(-2.11,182.8),(.23,186.4),(2.38,187.082),(7.61,186.92)],.062),
   ([(2.11,190.55),(2.35,187.1),(3.16,186.93),(7.43,185.71),(14.45,185.42),(27.93,185.35)],.067)]
  for points,w in repairs:linepatch(m,points,w,R,R.uniform(.735,1.071))
def spill(p,length,width,a,R,rough=1.):
 # Interference between wide scallops and a more jagged perimeter breaks
 # silhouettes without relying on an opacity card or screen-space masks.
 n=max(23,round((length+width)*16))
 h=R.uniform(.0,tau)
 vs=[]
 c,s=cos(a),sin(a)
 for i in range(n):
  b=i*tau/n
  r=1+rough*(.139*sin(3*b+h)+.119*sin(5*b+.695*h)+.087*sin(9*b+2.871*h)+R.uniform(-.093,.099))
  x=.5*length*r*cos(b);y=.5*width*r*sin(b)
  vs.append((p[0]+x*c-y*s,p[1]+x*s+y*c))
 return Polygon(vs).buffer(0)
def fillet(m,k,p,strength,R):
 # A continuous field is stored as metres to the actual perimeter. Rays
 # traverse the substrate until the deepest part of the pool is reached.
 v0=len(m.v);f0=len(m.f)
 z=R.uniform(.00141,.00339) if k=='setts' else R.uniform(.00153,.00315)
 # The film retained the water pass from before the service ramp was lowered.
 # For a revised surface conforming to that later edit, use walk(x,y) here.
 fn=(lambda x,y:walk(x,y,dock=False)) if k=='flags' else grade
 step=.121 if p.area>.175 else .059
 paving(m,p,lambda x,y:fn(x,y)+z,'street_water',step,w=strength)
 if len(m.v)==v0:return
 pts=np.asarray(m.v[v0:]);xy=spoints(pts[:,:2])
 if k=='tar':
  tree,tiles,planes=surface_layout()
  ids,tris=tree.query(xy,predicate='intersects')
  if len(ids):
   abc=np.asarray([planes[i]for i in tris])
   pts[ids,2]=(pts[ids,:2]*abc[:,:2]).sum(1)+abc[:,2]+.00345
   m.v[v0:]=pts.tolist()
 reach=separation(xy,p.boundary)
 uv=[(v,z)for v in reach.tolist()]
 for i in range(f0,len(m.f)):m.uv[i]=[uv[j-v0]for j in m.f[i]]
def watered(out):
 R=rng('The last eleven millimetres')
 path=out.group('01 / Ways and drainage / Rainwater','Separate layers of water above the aggregate or setts. The exposed stone crown interrupts the edge of the film.')
 W={'tar':[],'flags':[],'setts':[]}
 def pool(k,p,l,w,a=.5*pi):
  W[k].append(spill(p,l,w,a,R))
  if l<.6:return
  for i in range(R.randint(3,7)):
   u=R.uniform(-.64,.64);v=R.uniform(-.81,.86)
   q=(p[0]+u*l*cos(a)-v*w*sin(a),p[1]+u*l*sin(a)+v*w*cos(a))
   W[k].append(spill(q,R.uniform(.081,.422),R.uniform(.039,.176),a+R.uniform(-.7,.71),R,.743))
 for s in [0,1]:
  sign=(-1 if s else 1)
  for y in [12.,21.1,33.9,48.,52.7,61.2,65.68,112.,117.71,121.471,129.,134.11,139.384,142.97,148.44,154.7,164.,167.71]:
   y+=R.uniform(-1.325,1.329)
   p=(kerb(y,s)+sign*R.uniform(.089,.312),y)
   pool('tar',p,R.uniform(1.229,6.193),R.uniform(.226,.762))
  for y in [21.7,39.1,53.4,66.22,71.8,75.18,92.,99.,108.,116.,121.,131.,137.,142.3,149.2,155.9,160.7,166.]:
   y+=R.uniform(-1.16,1.143)
   p=(kerb(y,s)-sign*R.uniform(.671,2.052),y)
   pool('flags',p,R.uniform(1.029,4.296),R.uniform(.529,2.38))
 for k,x,y,l,w,a in [
    ('flags',-5.942,147.71,6.21,2.44,1.591),('flags',-5.412,152.11,5.492,1.89,1.527),
    ('flags',6.39,105.3,6.563,2.767,1.592),('flags',6.751,110.494,4.537,1.76,1.217),('flags',8.613,121.8,4.766,2.874,1.656),
    ('tar',5.56,114.747,7.473,1.735,1.53),('tar',3.806,116.71,5.767,.866,1.619),
    ('tar',1.831,151.446,2.94,.686,1.712),('tar',-.762,114.87,1.772,.603,1.767),('tar',-1.496,136.642,2.819,1.249,1.421),
    ('tar',3.678,184.46,3.95,1.421,.113),('tar',-5.761,178.534,2.97,1.523,-.224),
    ('flags',-3.576,193.54,2.134,.774,-.11),('flags',-6.25,167.545,3.07,1.176,1.335),
    ('flags',11.251,311.621,2.61,.836,-.1),('flags',21.823,320.341,3.344,1.833,.082),
    ('flags',-15.43,319.11,5.476,1.796,-.08),('flags',-32.97,322.214,3.581,1.616,-.181),
    ('flags',-25.43,308.243,2.069,.536,-.02),('flags',-.853,270.262,2.468,.95,.166)]:
  pool(k,(x,y),l,w,a)
 for side in [-1,1]:
  for g,zero,range_s in [(cock,0,(12.,104.)),(mile,mile.project(Point(0,313.05)),(-53.,61.))]:
   a,b=range_s
   for i in range(28):
    s=zero+R.uniform(a,b);theta=bearing(g,s)
    if i%3:pool('setts',track(g,s,side*R.uniform(2.871,3.786)),R.uniform(.651,3.446),R.uniform(.227,.917),theta+R.uniform(-.268,.361))
    if i%4:pool('flags',track(g,s,side*R.uniform(4.733,5.93)),R.uniform(.718,2.867),R.uniform(.266,1.253),theta+R.uniform(-.44,.437))
 for k,pl in W.items():
  g=unary_union(pl).buffer(.012,quad_segs=2).buffer(-.012,quad_segs=2)
  if k=='tar':g=g.intersection(tar_mask())
  if k=='setts':g=g.intersection(setts.buffer(-.073)).difference(cut('setts'))
  if k=='flags':g=g.intersection(pavement.buffer(-.076)).difference(cut('flags'))
  g=g.simplify(.009)
  with out.begin(path,'Pooled rain · '+k.title())as m:
   for p in polylist(g):
    if p.area<.003:continue
    fillet(m,k,p,R.uniform(.727,1.025),R)
if __name__=='__main__':
 with File('rainbed')as out:roadwork(out);watered(out)
