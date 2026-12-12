"""Vehicle positions and nominal tyre clearances. For local checks after moving
the carriageways. A bus bumper or mirror can overhang a kerb by design."""
from traffic import *
from earthworks import run,market,cock
from shapely.affinity import affine_transform
from shapely.geometry import Point
from scipy.spatial.transform import Rotation as R
def roadshape(c,w=None,ext=0):
 m=c.model;a=m.width*.5 if w is None else w*.5
 return world(c,box(-a,-m.rear-ext,a,m.nose+ext))
def world(c,g):
 ca=cos(c.heading);sa=sin(c.heading)
 return affine_transform(g,[ca,-sa,sa,ca,c.x,c.y])
def contacts(c):
 z,pit,rol=c.pose;m=c.model
 mat=R.from_euler('xyz',[pit,rol,c.heading])
 for ax,t in [(0.,m.track),(m.wheelbase,m.fronttrack)]:
  offsets=[-(t*.5),t*.5]
  if ax==0 and c.model in [AIR,TOUR]:
   offsets=[v+a*(m.tyre+.003)*.5 for v in offsets for a in [-1,1]]
  for q in offsets:
   x,y,h=mat.apply((q,ax,c.suspension(q,ax)))+(c.x,c.y,z)
   u=Point(x,y)
   edge=run.exterior if run.geom_type=='Polygon'else run.boundary
   gap=u.distance(edge)*(1 if u.within(run)else-1)-m.tyre*.5
   yield gap,h-driving(x,y)
def verify():
 cars=list(layout())
 for c in cars:
  p=roadshape(c);bump=p.difference(run).area
  clear=min((p.distance(roadshape(v))for v in cars if v!=c))
  q=[p for p in contacts(c)]
  print(f'{c.title:26s} adjacent {clear:.3f} m  overhang {bump:.3f} m²  tread {min(v[0]for v in q):+.3f} m  contact {min(v[1]for v in q)*1000:+.2f}..{max(v[1]for v in q)*1000:+.2f} mm')
def check_skip():
 # Approximate skip.py with a conservative enclosure including skids, end caps
 # and projecting lugs. Check the whole swept rectangle including mirrors.
 from earthworks import track
 p=track(cock,29.236,2.781);a=2.095
 boundary=affine_transform(box(-1.988,-1.031,1.988,1.031),
   [cos(a),-sin(a),sin(a),cos(a),*p])
 c=next(c for c in layout() if c.model==HATCH);w=c.model.width*.5+.14
 swept=world(c,box(-w,-c.model.rear,w,c.model.nose+8))
 start=roadshape(c,w*2)
 print(f'Cockburn skip with mirrors. Start {start.distance(boundary):.3f} m. First 8 m {swept.distance(boundary):.3f} m.')
 assert swept.distance(boundary)>.3
def check_meshes():
 # Read only the geometry generated locally by traffic.py.
 source=cache/'traffic.bin'
 if not source.exists():return
 faces=0;verts=0;instances=0
 with source.open('rb')as stream:
  while True:
   try:r=pickle.load(stream)
   except EOFError:break
   if r['kind']=='COPY':instances+=1
   if r['kind']!='MESH':continue
   p=r['verts'].astype(float);counts=r['counts'];a=r['loops']
   start=np.cumsum(counts)-counts
   b=np.roll(a,-1);b[start+counts-1]=a[start]
   delta=np.linalg.norm(p[b]-p[a],axis=1)
   area=np.linalg.norm(np.add.reduceat(np.cross(p[a],p[b]),start,axis=0),axis=1)
   assert np.isfinite(p).all(),r['name']
   assert np.min(delta)>1e-6,r['name']
   assert np.min(area)>1e-11,r['name']
   if r['uvs']is not None:assert np.isfinite(r['uvs']).all(),r['name']
   faces+=len(start);verts+=len(p)
 print(f'Traffic geometry. {faces:,} source faces, {verts:,} points, {instances} linked objects. No collapsed edges or faces.')
if __name__=='__main__':verify();check_skip();check_meshes()
