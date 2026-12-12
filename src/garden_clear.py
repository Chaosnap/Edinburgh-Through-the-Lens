"""Read-only check of clearance under the individual park trees.
Samples real branch, bark and attached spray vertices after object transforms.
"""
from garden_plan import locations
from earthworks import *
from shapely import contains_xy,prepare
from sight import records
from collections import defaultdict
def crowns():
 sources={}
 for r in records('garden'):
  if r['kind']not in ['COPY','MESH']:continue
  if not r['path'].endswith(('canopy','Outer buds')):continue
  if r['kind']=='MESH':
   v=r['verts'].astype(float)
   if 'prototype'in r['props']:
    sources[r['props']['prototype']]=v-np.array(r['origin'])
  else:
   a=r['angle']
   R=np.array([[cos(a),sin(a),0],[-sin(a),cos(a),0],[0,0,1.]])
   v=(sources[r['source']]*r['scale'])@R+r['at']
  yield r['name'],v
from garden_routes import footways,walk_levels
def audit():
 park,winter=footways()
 for g in (park,winter,run):prepare(g)
 roots={str(i):p for i,p,form,h,w,a in locations()}
 issues=defaultdict(list);lows=defaultdict(lambda:100.);count=0;sites=0
 for name,v in crowns():
  sites+=1;count+=len(v)
  namekey=name.split('·')[1].strip()
  x,y,z=v.T
  a,b=roots[namekey]
  h=z-walk_levels(x,y)
  h[np.hypot(x-a,y-b)<.458]=100.
  for tag,g,z0 in [('street',winter,2.162),('path',park,2.162),('vehicles',run,4.58)]:
   j=np.where((h<7.21)&(h>-.781))[0]
   j=j[contains_xy(g,x[j],y[j])]
   if not len(j):continue
   now=j[np.argmin(h[j])]
   lows[tag]=min(lows[tag],h[now])
   if h[now]<z0:issues[(tag,namekey)].append((float(h[now]),len(j),*v[now],name))
 print(sites,'objects',count,'vertices')
 for tag,z in lows.items():print(tag,'lowest clearance',round(float(z),3))
 for (tag,station),hits in sorted(issues.items()):
  h,n,x,y,z,name=min(hits)
  print('%-8s %-13s  %2d parts   %.2fm above (%.2f,%.2f)   %.2f   %s'%(tag,station,len(hits),h,x,y,z,name))
if __name__=='__main__':audit()
