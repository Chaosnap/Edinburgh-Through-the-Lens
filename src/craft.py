"""Metric masonry, sweep and joinery tools. Coordinates in metres, height above OD.
Facade local horizontal axis follows the CCW perimeter, positive d faces the street.
Each part stays selectable, with a local pivot and properties in Blender.
"""
from pathlib import Path
from math import sin,cos,sqrt,hypot,pi,tau,atan2,acos,floor,ceil,radians,dist
from random import Random
import hashlib,os,pickle,sys,time
import numpy as np
from shapely.geometry import Polygon,LineString,Point,box,MultiPolygon
from shapely.geometry.polygon import orient
from shapely import get_parts
import mapbox_earcut as ear
base=Path(__file__).resolve().parents[1]
cache=base/'cache'
cache.mkdir(exist_ok=True)
def stable(*key):
 return int.from_bytes(hashlib.blake2b(str(key).encode(),digest_size=4).digest(),'little')
def rng(*key):return Random(stable(*key))
def seq(a,b,n):return [a+(b-a)*i/n for i in range(n+1)]
def centroid(p):
 return tuple(sum(v)/len(p) for v in zip(*p))
def polylist(g):
 if g.is_empty:return
 if g.geom_type=='Polygon':
  if g.area>1e-6:yield orient(g,1)
 elif hasattr(g,'geoms'):
  for part in g.geoms:yield from polylist(part)
def triangulate(poly):
 rings=[np.asarray(h.coords[:-1],np.float64)[:,:2] for h in [poly.exterior,*poly.interiors]]
 flat=np.concatenate(rings,0)
 ends=np.cumsum([len(p) for p in rings],dtype='uint32')
 return flat,ear.triangulate_float64(flat,ends).reshape(-1,3)
def triangle_normal(a,b,c):
 x,y,z=b[0]-a[0],b[1]-a[1],b[2]-a[2]
 i,j,k=c[0]-a[0],c[1]-a[1],c[2]-a[2]
 return y*k-z*j,z*i-x*k,x*j-y*i
def norm(p):
 h=sum(c*c for c in p)**.5
 return tuple(c/max(1e-10,h) for c in p)
def cross(a,b):return (a[1]*b[2]-b[1]*a[2],a[2]*b[0]-b[2]*a[0],a[0]*b[1]-b[0]*a[1])
def shift(v,d,k=1):return tuple(v[i]+d[i]*k for i in range(len(v)))
def lerp(a,b,t):return tuple(k*(1-t)+j*t for k,j in zip(a,b))
def vec(a,b):return tuple(j-k for k,j in zip(a,b))
def ngon(x,y,r,n=8,phase=0):return [(x+r*cos(phase+tau*i/n),y+r*sin(phase+tau*i/n)) for i in range(n)]
def xyplus(p,a,r):return p[0]+r*cos(a),p[1]+r*sin(a)
def arc(x,z,r,n=20,a=0,b=pi,rz=None):return [(x+r*cos(v),z+(r if rz is None else rz)*sin(v)) for v in seq(a,b,n)]
def rect(a,z,b,w):return [(a,z),(b,z),(b,w),(a,w)]
def arcwindow(x,low,w,head,rise=None,n=16):
 if rise is None:rise=w/2
 return [(x-w/2,low),(x+w/2,low)]+arc(x,head,w/2,n,rz=rise)
def pointed(x,low,w,head,rise,n=9):
 a=w/2
 R=(a*a+rise*rise)/(2*a)
 alpha=acos((R-a)/R)
 return [(x-a,low),(x+a,low)]+arc(x+a-R,head,R,n,0,alpha)+arc(x-a+R,head,R,n,pi-alpha,pi)[1:]
def stepshape(c,z,w,h,count=8):
 p=[]
 for j in range(count):
  p.extend([(c+w*.5*(1-j/count),z+h*j/count),(c+w*.5*(1-j/count),z+h*(j+1)/count)])
 return p+[(2*c-x,y) for x,y in p[::-1]]
class File:
 def __init__(self,key):
  self.key=key;self.name=cache/(key+'.bin');self.tmp=self.name.with_suffix('.work')
  self.file=self.tmp.open('wb')
  self.n=self.v=self.f=0
  self.t=time.monotonic()
 def push(self,**kw):
  pickle.dump(kw,self.file,5)
  self.n+=1
 def group(self,path,desc='',**props):
  self.push(kind='GROUP',path=path,desc=desc,props=props)
  return path
 def end(self):
  self.file.close()
  # On Windows a parallel preview may still be reading the previous version.
  for retry in range(50):
   try:self.tmp.replace(self.name);break
   except PermissionError:
    if retry==49:raise
    __import__('time').sleep(.25)
  print(f'{self.key} | {self.n:,} records   {self.v:,} verts   {self.f:,} faces   {self.name.stat().st_size/1e6:.1f} MB   {time.monotonic()-self.t:.2f} s',flush=True)
 def __enter__(self):return self
 def __exit__(self,kind,err,tb):
  if err:self.file.close()
  else:self.end()
 def begin(self,path,name,bevel=0.,**kw):return Mesh(self,path,name,bevel,**kw)
 def lettering(self,path,name,s,at,dir,width,height,ma='ivory',font='roman',extrude=.008,tracking=1.0,**kw):
  self.push(kind='TEXT',path=path,name=name,s=s,at=at,dir=dir,width=width,height=height,ma=ma,font=font,extrude=extrude,tracking=tracking,**kw)
 def light(self,path,name,at,color,watts,radius=.18,target=None,size=None):
  self.push(kind='LIGHT',path=path,name=name,at=at,color=color,watts=watts,radius=radius,target=target,size=size)
 def repeat(self,path,name,source,at,angle=0,scale=(1,1,1)):
  self.push(kind='COPY',path=path,name=name,source=source,at=at,angle=angle,scale=scale)
class Mesh:
 def __init__(self,out,path,name,bevel=0,origin=None,smooth=False,**props):
  self.out,self.path,self.name,self.props=out,path,name,props
  self.bevel,self.origin,self.smooth=bevel,origin,smooth
  self.reset()
 def reset(self):
  self.v=[];self.f=[];self.slots={};self.mi=[];self.round=[]
  self.tint=[];self.age=[];self.uv={};self.default=1.;self.patina=0.
 def __enter__(self):return self
 def __exit__(self,k,e,tb):
  if not e:self.end()
 def end(self):
  if not self.f:return
  v=np.array(self.v,'f')
  counts=np.fromiter(map(len,self.f),'i',count=len(self.f))
  total=int(counts.sum())
  import itertools
  corners=np.fromiter(itertools.chain.from_iterable(self.f),'i',count=total)
  uvs=None
  if self.uv:
   uvs=np.zeros((total,2),'f')
   starts=np.cumsum(counts)-counts
   for k,u in self.uv.items():uvs[starts[k]:starts[k]+counts[k]]=u
  values=[]
  for arr,zero in [(self.tint,1.),(self.age,0.)]:
   a=np.array(arr,'f')
   values.append(a if np.any(a!=zero) else None)
  sm=None
  if self.round:
   sm=np.full(len(self.f),self.smooth,'?')
   for a,b in self.round:sm[a:b]=True
  self.out.push(kind='MESH',path=self.path,name=self.name,props=self.props,verts=v,loops=corners,counts=counts,uvs=uvs,slots=list(self.slots),indices=np.array(self.mi,'i'),tone=values[0],age=values[1],origin=self.origin,bevel=self.bevel,smooth=self.smooth,smoothing=sm)
  self.out.v+=len(v);self.out.f+=len(self.f)
  self.reset()
 def indices(self,ids,ma,t=None,w=None,uv=None):
  if len(ids)<3:return
  if uv is not None:self.uv[len(self.f)]=uv
  self.f.append(ids);self.mi.append(self.slots.setdefault(ma,len(self.slots)))
  self.tint.append(self.default if t is None else t)
  self.age.append(self.patina if w is None else w)
 def face(self,pts,ma,t=None,w=None,uv=None):
  i=len(self.v);self.v.extend(pts)
  self.indices(tuple(range(i,len(self.v))),ma,t,w,uv)
 def shell(self,rings,ma,t=None,w=None,cap=True,close=True,reverse=False,caps=None):
  n=len(rings[0]);k=len(self.v)
  if n<2:return
  for ring in rings:self.v.extend(ring)
  if cap:self.indices(tuple(range(k,k+n)) if reverse else tuple(range(k+n-1,k-1,-1)),caps[0] if caps else ma,t,w)
  for j in range(len(rings)-1):
   for i in range(n if close else n-1):
    a=k+i;b=k+(i+1)%n
    self.indices((b,a,a+n,b+n) if reverse else (a,b,b+n,a+n),ma,t,w)
   k+=n
  if cap:self.indices(tuple(range(k+n-1,k-1,-1)) if reverse else tuple(range(k,k+n)),caps[1] if caps else ma,t,w)
 def xyzbox(self,a,b,ma,t=None,w=None):
  x,y,z=a;u,v,h=b
  pts=rect(x,y,u,v)
  self.shell([[(i,j,k) for i,j in pts] for k in (z,h)],ma,t,w)
 def solid(self,g,z,h,ma,t=None,w=None,top=None,bottom=None,walls=True):
  za=(lambda x,y:z) if not callable(z) else z
  zb=(lambda x,y:h) if not callable(h) else h
  for p in polylist(g):
   v,f=triangulate(p)
   i=len(self.v);n=len(v);vs=v.tolist()
   self.v.extend([(x,y,za(x,y)) for x,y in vs]);self.v.extend([(x,y,zb(x,y)) for x,y in vs])
   for a,b,c in f.tolist():
    if bottom!=False:self.indices((i+a,i+c,i+b),bottom or ma,t,w)
    if top!=False:self.indices((i+n+a,i+n+b,i+n+c),top or ma,t,w)
   if walls:
    for r in [p.exterior,*p.interiors]:
     m=len(r.coords)-1
     for j in range(m):
      a=i+j;b=i+(j+1)%m
      self.indices((a,b,b+n,a+n),ma,t,w)
     i+=m
 def surface(self,g,z,ma,t=None,w=None,uv=None,flip=False):
  for p in polylist(g):
   v,f=triangulate(p)
   i=len(self.v);pts=v.tolist()
   self.v.extend([(x,y,z(x,y) if callable(z) else z) for x,y in pts])
   for a,b,c in f.tolist():
    ids=(a,c,b) if flip else (a,b,c)
    self.indices(tuple(i+j for j in ids),ma,t,w,[uv(*pts[k]) for k in ids] if uv else None)
 def lathe(self,p,profile,ma,n=12,t=None,w=None,phase=0,caps=True,angle=tau):
  x,y=p
  ang=seq(phase,phase+angle,n)
  close=abs(angle-tau)<1e-6
  if close:ang.pop()
  cs=[(cos(a),sin(a)) for a in ang]
  rings=[[(x+max(r,.0004)*u,y+max(r,.0004)*v,z) for u,v in cs] for z,r in profile]
  start=len(self.f)
  self.shell(rings,ma,t,w,caps,close)
  if n>=9:self.round.append((start+int(caps),len(self.f)-int(caps)))
 def cyl(self,p,z,h,r,ma,n=12,t=None,w=None,r2=None,phase=0):
  self.lathe(p,[(z,r),(h,r if r2 is None else r2)],ma,n,t,w,phase)
 def ball(self,p,r,ma,n=12,m=7,t=None,w=None,rz=None):
  x,y,z=p;rz=r if rz is None else rz
  self.lathe((x,y),[(z+rz*sin(a),r*cos(a)) for a in seq(-pi/2,pi/2,m)],ma,n,t,w,caps=False)
 def rod(self,a,b,r,ma,n=8,t=None,w=None,r2=None,cap=True,square=False):
  axis=vec(a,b)
  if max(map(abs,axis))<1e-6:return
  d=norm(axis);right=norm(cross(d,(0,0,1) if abs(d[2])<.95 else (0,1,0)))
  up=cross(d,right)
  cs=[(-1,-1),(1,-1),(1,1),(-1,1)] if square else ngon(0,0,1,n)
  rings=[]
  for p,k in [(a,r),(b,r if r2 is None else r2)]:
   rings.append([(p[0]+k*(right[0]*x+up[0]*y),p[1]+k*(right[1]*x+up[1]*y),p[2]+k*(right[2]*x+up[2]*y)) for x,y in cs])
  start=len(self.f)
  self.shell(rings,ma,t,w,cap)
  if n>=7 and not square:self.round.append((start+int(cap),len(self.f)-int(cap)))
 def pipe(self,points,r,ma,n=8,t=None,w=None,closed=False,cap=True):
  if len(points)<2:return
  if closed and dist(points[0],points[-1])<1e-6:points=points[:-1]
  cs=ngon(0,0,1,n);rings=[];side=None
  for j,p in enumerate(points):
   prev=points[j-1] if j or closed else p
   nxt=points[(j+1)%len(points)] if j+1<len(points) or closed else p
   d=norm(shift(norm(vec(prev,p)),norm(vec(p,nxt))))
   if side is None or abs(sum(a*b for a,b in zip(d,side)))>.999:side=(0,0,1) if abs(d[2])<.9 else (0,1,0)
   right=norm(cross(d,side));side=cross(right,d)
   rings.append([(p[0]+r*(right[0]*x+side[0]*y),p[1]+r*(right[1]*x+side[1]*y),p[2]+r*(right[2]*x+side[2]*y)) for x,y in cs])
  if closed:rings.append(rings[0])
  start=len(self.f)
  cap=cap and not closed
  self.shell(rings,ma,t,w,cap,reverse=True)
  if n>=6:self.round.append((start+int(cap),len(self.f)-int(cap)))
 def wall(self,a,b):return Wall(self,a,b)
class Wall:
 def __init__(self,m,a,b):
  self.m=m;self.a=a;self.b=b;self.L=hypot(b[0]-a[0],b[1]-a[1]);self.ux=(b[0]-a[0])/max(1.e-8,self.L);self.uy=(b[1]-a[1])/max(1.e-8,self.L)
 @property
 def angle(self):return atan2(self.uy,self.ux)
 def at(self,x,d=0):return self.a[0]+self.ux*x+self.uy*d,self.a[1]+self.uy*x-self.ux*d
 def pos(self,x,d,z):return self.a[0]+self.ux*x+self.uy*d,self.a[1]+self.uy*x-self.ux*d,z
 def local(self,p):
  x=p[0]-self.a[0];y=p[1]-self.a[1]
  return self.ux*x+self.uy*y,self.uy*x-self.ux*y
 def sub(self,x,u,d=0,d2=None,m=None):return Wall(m or self.m,self.at(x,d),self.at(u,d if d2 is None else d2))
 def swap(self,m):return Wall(m.m if isinstance(m,Wall) else m,self.a,self.b)
 def face(self,coords,d,ma,t=None,w=None,uv=None):
  self.m.face([self.pos(x,d,z) for x,z in coords],ma,t,w,uv)
 def panel(self,l,r,z,h,d,ma,t=None,w=None,uv=None):
  self.face(rect(l,z,r,h),d,ma,t,w,uv)
 def block(self,l,r,z,h,back,front,ma,t=None,w=None):
  if h-z<.00005 or r-l<.00005 or front-back<.00005:return
  a=self.at(l,front);b=self.at(r,front);c=self.at(r,back);e=self.at(l,back)
  self.m.shell([[(x,y,v)for x,y in (a,b,c,e)] for v in (z,h)],ma,t,w)
 def extrusion(self,coords,back,front,ma,t=None,w=None):
  self.m.shell([[self.pos(x,d,z) for x,z in coords] for d in (back,front)],ma,t,w)
 def poly(self,g,back,front,ma,t=None,w=None,reveal=None,backside=True):
  for part in polylist(g):
   v,f=triangulate(part)
   i=len(self.m.v);n=len(v);pts=v.tolist()
   self.m.v.extend([self.pos(x,back,z) for x,z in pts]);self.m.v.extend([self.pos(x,front,z) for x,z in pts])
   for a,b,c in f.tolist():
    if backside:self.m.indices((i+a,i+c,i+b),ma,t,w)
    self.m.indices((i+n+a,i+n+b,i+n+c),ma,t,w)
   for r in [part.exterior,*part.interiors]:
    count=len(r.coords)-1
    for j in range(count):
     a=i+j;b=i+(j+1)%count
     self.m.indices((a,b,b+n,a+n),reveal or ma,t,w)
    i+=count
 def section(self,l,r,profile,ma,t=None,w=None):
  # Positive winding in (out,height) gives -u, reverse to extrude along +u.
  sign=sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(profile,profile[1:]+profile[:1]))
  self.m.shell([[self.pos(x,d,z) for d,z in profile] for x in (l,r)],ma,t,w,reverse=sign>0)
 def band(self,z,h,d,ma,l=0,r=None,back=-.09,t=None,w=None):
  self.block(l,self.L if r is None else r,z,z+h,back,d,ma,t,w)
 def beam(self,a,b,back,front,width,ma,t=None,w=None):
  x,y=a;u,v=b
  L=hypot(u-x,v-y)
  if L<1e-6:return
  i=-(v-y)*width/(2*L);j=(u-x)*width/(2*L)
  self.extrusion([(x-i,y-j),(u-i,v-j),(u+i,v+j),(x+i,y+j)],back,front,ma,t,w)
 def tube(self,coords,d,r,ma,n=8,t=None,w=None,closed=False):
  self.m.pipe([self.pos(x,d,z) for x,z in coords],r,ma,n,t,w,closed)
 def rod(self,a,b,r,ma,n=8,t=None,w=None,**kw):
  self.m.rod(self.pos(*a),self.pos(*b),r,ma,n,t,w,**kw)
 def sign(self,s,x,d,z,width,height,ma='ivory',**kw):
  self.m.out.lettering(self.m.path,s,s,self.pos(x,d,z),(self.ux,self.uy),width,height,ma,**kw)
 def windowframe(self,x,z,width,h,th,back,front,ma,t=None,w=None):
  l=x-width*.5;r=x+width*.5
  self.block(l,l+th,z,z+h,back,front,ma,t,w)
  self.block(r-th,r,z,z+h,back,front,ma,t,w)
  self.block(l+th,r-th,z,z+th,back,front,ma,t,w)
  self.block(l+th,r-th,z+h-th,z+h,back,front,ma,t,w)
def facades(m,g,minlen=0):
 for p in polylist(g):
  for ring in [p.exterior,*p.interiors]:
   for a,b in zip(ring.coords,ring.coords[1:]):
    if dist(a,b)>minlen:yield Wall(m,a,b)
