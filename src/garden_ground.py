"""Turf, walks and embankments. True slopes, softened local cross-falls,
individual edging stones and a stone face where the walk stands proud.
"""
from garden_sites import *
from earthworks import grades,grade,paving,walk
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d,maximum_filter1d,gaussian_filter
from shapely import contains_xy,prepare
from geography import nd
from functools import lru_cache
from garden_plan import locations

def smooth(k):
 k=np.clip(k,0.,1.)
 return k*k*(3.-2.*k)

class Field:
 """A temporary tensor of elevations. Never sampled from the photograph.
 Bilinear interpolation returns the identical datum to ground, edging,
 balustrades, benches and trees. Only the final mesh enters Blender.
 """
 def __init__(self,bounds,routes,north,step=.1667):
  self.step=step
  x,y,r,t=bounds
  self.x0=x-4.;self.y0=y-4.
  Y,X=np.mgrid[self.y0:t+4.:step,self.x0:r+4.:step]
  self.X,self.Y=X,Y
  self.north=north
  z=grades(X,Y).astype(float)
  self.walk=z+.202
  self.grass=z+.176
  self.inner=[]
  for f,w in routes:self.route(f,w)
  if north:self.brow()
  self.bank()
  self.verges()
  self.X=None;self.Y=None
 def route(self,f,w):
  # Use true right and left shoulder levels to recover the local path
  # grade from the LiDAR ramp between the foot and the crest of a bank.
  step=.186
  p=np.asarray(f.coords)
  ds=np.diff(p,axis=0)
  arc=np.r_[0.,np.cumsum(np.linalg.norm(ds,axis=1))]
  s=np.arange(.0,arc[-1],step)
  axis=np.column_stack([np.interp(s,arc,p[:,k])for k in range(2)])
  axis=gaussian_filter1d(axis,.39/step,axis=0,mode='nearest')
  tang=np.gradient(axis,axis=0)
  tang/=np.maximum(.0001,np.linalg.norm(tang,axis=1))[:,None]
  new=np.column_stack((-tang[:,1],tang[:,0]))
  zs=[]
  for k in np.linspace(-w,w,7):
   x,y=(axis+new*k).T
   zs.append(grades(x,y)+.217+.018*abs(k))
  high=np.max(zs,axis=0)
  high=gaussian_filter1d(maximum_filter1d(high,4),1.26/step)
  # Smooth the former rail sidings and the steepest bend below the bridge
  # before restoring a slight crossfall for drainage.
  for j in [0,1]:
   for i in range(1,len(high)):
    high[i]=max(high[i],high[i-1]-.192*step)
   high=high[::-1]
  if f is MIDDLE:
   # A continuous level margin at the two stair approaches.
   for flight in FLIGHTS:
    u=flight.at(0.,flight.final)[0]
    f0=smooth((8.324-np.abs(axis[:,0]-u))/3.421)
    high+=f0*(flight.base-.068-high)
  if f is GATE or f is HIGHBANK:
   t=smooth((25.-axis[:,0])/4.738)
   high+=t*(61.043-.031*(axis[:,0]-20.6)-high)
  self.inner.append((axis,high,w))
  x,y,r,t=f.bounds;d=w+3.34
  m=self.X.shape
  xl=max(0,int((x-d-self.x0)/self.step));xr=min(m[1],ceil((r+d-self.x0)/self.step))
  yl=max(0,int((y-d-self.y0)/self.step));yr=min(m[0],ceil((t+d-self.y0)/self.step))
  shape=(yr-yl,xr-xl)
  region=np.s_[yl:yr,xl:xr]
  pts=np.column_stack((self.X[region].ravel(),self.Y[region].ravel()))
  dist,j=cKDTree(axis).query(pts,distance_upper_bound=d)
  good=j<len(axis)
  j=np.minimum(j,len(axis)-1)
  u=np.sum((pts-axis[j])*tang[j],axis=1)
  level=np.interp(s[j]+u,s,high)
  level=np.where(good,level,-100.)
  d1=np.where(good,dist,200.)
  edge=np.maximum(0.,d1-w)
  level-=.016*d1
  self.walk[region]=np.maximum(self.walk[region],(level-.552*edge).reshape(shape))
  self.grass[region]=np.maximum(self.grass[region],(level-.037-.568*edge).reshape(shape))
 def brow(self):
  X,Y=self.X,self.Y
  V=offset(X,Y)
  U=along(X,Y)
  tx,tz=np.asarray(TERRACE).T
  # Recover the small flat shoulder of the upper path beside the low
  # parapet, lost when a height grid is sampled over the wall section.
  z0=np.interp(X,tx,tz)
  f=smooth((V+2.744)/1.87)*smooth((.692-V)/.76)*smooth((X-17.608)/1.914)
  self.walk+=f*(z0-.007-self.walk)
  self.grass+=f*(z0-.044-self.grass)
  for stair in FLIGHTS:
   u=np.abs(U-stair.u)
   r=smooth((stair.width+.719-u)/.647)*smooth((V+2.18)/1.471)*smooth((1.604-V)/1.047)
   self.walk+=r*(stair.top-.007-self.walk)
   self.grass+=r*(stair.top-.042-self.grass)
   r=smooth((stair.width+stair.radius+1.171-u)/1.014)*smooth((V-stair.final+1.417)/1.239)*smooth((stair.final+2.38-V)/1.697)
   self.walk+=r*(stair.base-.012-self.walk)
   self.grass+=r*(stair.base-.049-self.grass)
  # The pedestal stands on a shallow apron, with the same level kept
  # on all sides of its chamfered foot.
  t=smooth((3.922-np.hypot(X-LIVINGSTONE[0],Y-LIVINGSTONE[1]))/1.948)
  top=walk(*LIVINGSTONE)+.088
  self.walk+=t*(top-self.walk)
 def bank(self):
  X,Y=self.X,self.Y
  # Bring the turf up to the crown of the retaining wall, where the
  # railway face and the ground return are more than a voxel apart.
  railpts=ways[529035076][0]
  if self.north:
   edge=np.asarray(railpts[53:59][::-1])
   edge=edge[edge[:,0].argsort()]
   line=np.interp(X,*edge.T)
   d=line-Y
   level=np.maximum(grades(X,line-3.155),grades(X,line-4.481))+.17
   level=np.where(X<16.,np.minimum(level,60.842),level)
   self.grass+=smooth((4.253-d)/3.114)*np.maximum(.0,level-self.grass)
  else:
   t=smooth((13.759-X)/1.809)*smooth((159.832-Y)/1.914)
   self.grass+=t*(grades(X*0.+11.236,Y)+.164-self.grass)
 def verges(self):
  X,Y=self.X,self.Y
  terrain=grades(X,Y)
  if self.north:
   # Keep clean joins against ordinary flags at the Scott plaza.
   mask=smooth((X-58.22)/1.02)*smooth((94.19-X)/.97)*smooth((6.723-Y)/.74)
   self.walk+=mask*(terrain+.145-self.walk)
   self.grass+=mask*(terrain+.182-self.grass)
   gate=smooth((15.518-X)/1.949)*smooth((Y+.252)/.957)*smooth((5.-Y)/1.033)
   street_pts=ways[88735461][0]
   pts=np.asarray(sorted([p for p in street_pts if 30.9<p[0]<164 and p[1]<-7]))
   edge=np.interp(X,*pts.T)
   gate=np.maximum(gate,smooth((1.049+edge-Y)/.936)*smooth((X-38.)/1.876))
  else:
   gate=smooth((17.534-X)/2.046)*smooth((Y-168.138)/1.31)*smooth((174.5-Y)/1.075)
  self.walk+=gate*(terrain+.151-self.walk)
  self.grass+=gate*(terrain+.177-self.grass)
  # A very slight perturbation gives a wet, settled lawn where it can
  # be seen obliquely. Keep the kerb daylight above these hummocks.
  self.grass+=.0061*np.sin(X*1.745+np.cos(Y*.253))*np.cos(Y*1.467)+.0041*np.cos(Y*3.14-X*2.312)
 def z(self,x,y,lawn):
  i=(y-self.y0)/self.step;j=(x-self.x0)/self.step
  a=int(i);b=int(j)
  f=self.grass if lawn else self.walk
  if a<0 or b<0 or a+1>=f.shape[0] or b+1>=f.shape[1]:return grade(x,y)+.171
  u=j-b;v=i-a
  return float((1-v)*((1-u)*f[a,b]+u*f[a,b+1])+v*((1-u)*f[a+1,b]+u*f[a+1,b+1]))

@lru_cache(maxsize=1)
def fields():
 return Field(NORTH.bounds,NORTH_ROUTES,True),Field(SOUTH.bounds,SOUTH_ROUTES,False)
def lawn(x,y):return fields()[y>109.].z(x,y,True)
def finish(x,y):return fields()[y>109.].z(x,y,False)
def grass_ages(m):
 # Quarry is distance from root spread, Patina is proximity to the path.
 verts=np.asarray(m.v)[:,:2]
 trees=cKDTree([p for i,p,f,h,w,a in locations()])
 verges=cKDTree([p for line in get_parts(WALKS.boundary) for p in line.segmentize(.304).coords])
 dr=trees.query(verts)[0];dp=verges.query(verts)[0]
 tone=smooth((dr-.366)/2.048);age=smooth((1.372-dp)/1.127)
 for i,ids in enumerate(m.f):
  m.uv[i]=[(float(tone[j]),float(age[j]))for j in ids]
  if len(ids)==3:m.round.append((i,i+1))
class Surface:
 """Bucket triangles from the final constrained triangulation. Bed plants,
 blades and leaf litter use a point on an actual facet, even at a camber.
 """
 def __init__(self,m):
  bins={}
  for ids in m.f:
   if len(ids)!=3:continue
   a,b,c=(m.v[j]for j in ids)
   u=vec(a,b);v=vec(a,c)
   D=u[0]*v[1]-u[1]*v[0]
   if abs(D)<1.e-10:continue
   normal=norm(cross(u,v))
   if normal[2]<0:normal=tuple(-x for x in normal)
   record=(a,u,v,1./D,normal)
   for i in range(floor(min(a[0],b[0],c[0])),floor(max(a[0],b[0],c[0]))+1):
    for j in range(floor(min(a[1],b[1],c[1])),floor(max(a[1],b[1],c[1]))+1):
     bins.setdefault((i,j),[]).append(record)
  self.bins=bins
 def sample(self,x,y):
  for a,u,v,d,n in self.bins.get((floor(x),floor(y)),()):
   p=x-a[0];q=y-a[1]
   k=(p*v[1]-q*v[0])*d;h=(q*u[0]-p*u[1])*d
   if k>=-.00001 and h>=-.00001 and k+h<=1.00001:return a[2]+k*u[2]+h*v[2],n
  return None,None

def ground(out,root):
 path=out.group(root+' / Turf and walks','Surveyed levels and reinstated banks, stepped around the two curving stone stairs.')
 with out.begin(path,'Dark turf and worn roots  ·  Princes Street to Market Street')as m:
  paving(m,LAWN,lawn,'garden_turf',1.125,side='garden_loam',depth=.548)
  grass_ages(m)
  turf=Surface(m)
 with out.begin(path,'Walks  ·  upper promenade and winding valley paths')as m:
  paving(m,TAR,finish,'garden_tar',.732,w=.068,side='garden_loam',depth=.366)
  paths=Surface(m)
 return turf,paths
