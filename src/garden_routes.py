"""A clearance envelope for pedestrian routes, the bridge and the park railings."""
from earthworks import *
from shapely import contains_xy,prepare
def footways():
 paths={5584985:2.,5584986:2.,5584988:2.,5584990:1.43,5584992:1.29,5584993:1.27,5584994:1.51,
  5584995:1.66,5584996:1.39,5585002:1.62,23970955:1.72,458873175:1.83,1571204314:1.63}
 walks=unary_union([LineString(ways[k][0]).buffer(w)for k,w in paths.items()])
 plaza=box(66.,-15.8,86.,3.8)
 from garden_sites import WALKS,STEPS
 return walks.union(plaza).union(WALKS).union(STEPS).buffer(-.03),pavement.difference(gardens.buffer(-.069))

def walk_levels(x,y):
 from garden_ground import fields
 z=grades(x,y).astype(float)+.211
 for f in fields():
  i=(y-f.y0)/f.step;j=(x-f.x0)/f.step
  mask=(i>0.)&(j>0.)&(i<f.walk.shape[0]-1)&(j<f.walk.shape[1]-1)
  if not np.any(mask):continue
  near=map_coordinates(f.walk,[i[mask],j[mask]],order=1,mode='nearest')
  z[mask]=np.maximum(z[mask],near+.027)
 return z

def clear_tips():
 park,winter=footways()
 passage=park.union(winter).buffer(.164)
 barred=unary_union([LineString(ways[i][0]).buffer(.144)for i in (88735461,88735465)])
 passage=passage.union(barred)
 cars=run.buffer(.234)
 for g in (passage,cars):prepare(g)
 def approve(v):
  x,y,z=v.T
  h=z-walk_levels(x,y)
  if h.min()>4.92:return True
  if h.min()<.017:return False
  for g,target in [(passage,2.253),(cars,4.886)]:
   j=np.where(h<target)[0]
   if len(j)and contains_xy(g,x[j],y[j]).any():return False
  return True
 return approve

def arch(pos,x,y,z):
 # Curvature of the lower scaffold where there are paths, and the old
 # exposed tree at the end of the bridge which arches above both lanes.
 a,b,c=pos
 r=hypot(x-a,y-b)
 if r<.556:return z
 if b<60 and a<18 and b>39:
  lift=2.712+2.398*ease((12.25-x)/3.591)
 elif b>130:
  lift=2.72+.247*ease((y-b)*.312)
 elif b>17 and b<26 and 74<a<80:
  lift=2.341+2.563*ease((b-y)/3.976)
 else:lift=2.784
 target=c+lift*ease((r-.435)/1.837)
 return .5*(z+target+sqrt((z-target)**2+.122))
