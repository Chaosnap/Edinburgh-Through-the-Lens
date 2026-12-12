"""Exposed slates following the measured hips, including swept fish-scale courses.
An under-roof stays in place. Every individual slate has thickness, a slight
camber and its own value. No eye point or projected masks are involved.
"""
from craft import *
from shapely import set_precision,prepare
from shapely.ops import unary_union
def course(m,path,t=.89,fish=True,gauge=.142,width=.216):
 """Revolve courses along the true length of a bell profile, stepping down
 the number of slates as the radius diminishes."""
 p,curve=path
 gen=rng(p,curve,'fishtail')
 lengths=[0]
 for a,b in zip(curve,curve[1:]):lengths.append(lengths[-1]+dist(a,b))
 R0=max(b for a,b in curve)
 def profile(s,o):
  s=max(0,min(s,lengths[-1]))
  k=max(1,min(len(lengths)-1,1+sum(1 for a in lengths[1:]if a<s)))
  a,b=curve[k-1:k+1];d=lengths[k]-lengths[k-1]
  z,r=lerp(a,b,(s-lengths[k-1])/d)
  dz=(b[0]-a[0])/d;dr=(b[1]-a[1])/d
  return z-dr*o,r+dz*o
 n=round(lengths[-1]/gauge)
 for j in range(n):
  s=lengths[-1]*j/n
  z,r=profile(s+gauge*.39,.021)
  if r<.104:continue
  w=min(width,.61*r)
  count=max(5,2*round(pi*r/w))
  base=gen.uniform(-.003,.003)
  for i in range(count):
   angle=tau*(i+.5*(j%2))/count
   offset=gen.uniform(.0,.004)
   lo=s+base+gen.uniform(-.006,.006)
   tone=t*max(.56,min(1.38,gen.gauss(1.02,.216)))
   k0=len(m.v)
   # Five meridians support a rounded tail and slightly warped upper lip.
   seg=6 if fish else 3
   rings=[]
   for step in range(seg+1):
    x=2*step/seg-1
    c=angle+x*(pi/count-.002/max(.061,r));cs=cos(c);sn=sin(c)
    rise=(1-sqrt(max(0,1-x*x)))*min(.093,gauge*.58) if fish else abs(x)*.014
    cover=gauge+min(gauge*.894,.127)
    # Ring across the local thickness at each meridian.
    ring=[]
    for u,th in [(rise,.018),(rise,.0278),(cover,.006),(cover,-.002)]:
     z1,r1=profile(lo+u,th+offset+.002*sin(pi*x))
     ring.append((p[0]+r1*cs,p[1]+r1*sn,z1))
    rings.append(ring)
   # Omit hidden surfaces of the lap. Leave a solid curved lip.
   for ring in rings:m.v.extend(ring[:3])
   for step in range(seg):
    a=k0+3*step
    m.indices((a,a+3,a+4,a+1),'set_scale',tone*.641,.211)
    m.indices((a+1,a+4,a+5,a+2),'set_scale',tone,.082)
   m.indices((k0,k0+1,k0+2),'set_scale',tone*.671,.138)
   a=k0+seg*3;m.indices((a+2,a+1,a),'set_scale',tone*.687,.145)
def dot(a,b):return sum(a0*b0 for a0,b0 in zip(a,b))
def plate(m,start=0,t=.872,exposure=.149,width=.239,material='tiles',fish=False,pick=None):
 """Group coplanar facets of a straight-skeleton roof and cut courses back
 to each of the real, mitred hips. A single planar course runs across all its
 triangle boundaries and is trimmed clear of previously cut attic lights.
 """
 if material not in m.slots:return
 slot=m.slots[material]
 groups={}
 for i in range(start,len(m.f)):
  if m.mi[i]!=slot:continue
  v=[m.v[k]for k in m.f[i]]
  if len(v)<3:continue
  normal=triangle_normal(*v[:3])
  if dot(normal,normal)<1e-9:continue
  n=norm(normal)
  if n[2]<0:n=tuple(-a for a in n)
  if abs(n[2])<.061 or abs(n[2])>.979:continue
  if pick and not pick(n,v):continue
  x=norm(cross((0,0,1),n));y=cross(n,x)
  if len(groups)>60:return
  key=tuple(round(k,4)for k in n)+(round(dot(v[0],n),3),)
  groups.setdefault(key,(n,x,y,dot(n,v[0]),[]))[-1].append(v)
 for n,x,y,d,patches in groups.values():
  P=[set_precision(Polygon([(dot(x,v),dot(y,v)) for v in f]).buffer(0),.0005) for f in patches]
  G=unary_union(P).buffer(-.011,join_style=2).simplify(.002)
  if G.is_empty or G.area<.155:continue
  X,Y,L,H=G.bounds
  prepare(G)
  R=rng('laid profiles',m.name,X,Y,H)
  cells=max(1,round((H-Y)/exposure))
  for j in range(cells):
   h=Y+(H-Y)*j/cells
   points=np.arange(X-((j+.37)%2)*width*.51,L+.216,width)
   for l0,r0 in zip(points,points[1:]):
    a=l0+R.uniform(.0005,.0033)
    b=r0-R.uniform(.0005,.0039)
    z=h+R.uniform(-.006,.005)
    w=b-a
    e=R.uniform(.007,.026)
    cut=R.uniform(.004,.027)if R.random()>.063 else R.uniform(.026,.058)
    high=z+(H-Y)/cells+exposure*(.917 if fish else .362)
    if fish:
     profile=[(a+w*(.5-.5*cos(k*pi/6)),z+(1-sin(k*pi/6))*w*.424) for k in range(7)]
    else:
     profile=[(a,z+cut*.8),(a+cut,z),(b-e,z),(b,z+e)]
    poly=Polygon(profile+[(b,high),(a,high)])
    if not G.intersects(poly):continue
    if not G.contains(poly):poly=G.intersection(poly)
    tilt=R.uniform(-.003,.003)
    dist0=R.uniform(.017,.024)
    tone=t*max(.577,min(1.524,R.gauss(1.031,.211)))
    for part in polylist(poly):
     if part.area<.0001:continue
     pts=list(part.exterior.coords[:-1])
     if not part.exterior.is_ccw:pts=pts[::-1]
     k=len(m.v);N=len(pts)
     for thick in [-.007,.001]:
      for u,v in pts:
       lift=dist0*(1-.769*(v-z)/(high-z))+tilt*((u-a)/w)+thick
       m.v.append(tuple(x[q]*u+y[q]*v+n[q]*(d+lift)for q in [0,1,2]))
     for i in range(N):
      a1=k+i;a2=k+(i+1)%N
      m.indices((a1,a2,a2+N,a1+N),'set_scale',tone*.628,.201)
     m.indices(tuple(range(k+N,k+2*N)),'set_scale',tone,.076)
