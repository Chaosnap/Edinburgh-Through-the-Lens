"""Random rubble with pinnings and snecks. Shared deformations on both sides
of the joint allow head joints to end against irregular beds."""
from stone import *
from math import copysign
def roughcast(f,z0,z1,holes=(),ma='smoke',tone=1,baseZ=None,sills=(),pipes=(),exposure=1,rich=1,skin=None,course=.149,dye=None,mortar='point'):
 m=f.m
 if baseZ is None:baseZ=z0
 R=rng('random rubble',m.name,f.a,f.b,z0)
 hull=box(0,z0,f.L,z1) if skin is None else skin
 openings=[p if hasattr(p,'bounds')else Polygon(p)for p in holes]
 if holes:hull=hull.difference(unary_union(openings))
 if hull.is_empty:return
 x0,a,x1,b=hull.bounds
 n=max(1,round((x1-x0)/course));h=max(1,round((b-a)/(course*.929)))
 # The mortar rises almost flush to the stones over the old lime work.
 f.poly(hull,-.469,-.0074,mortar,tone*.946,.084,reveal='dressdark')
 bank=getattr(m.out,'exposure',None)
 uv=bank.add(hull.bounds,[v.bounds for v in openings],sills,pipes,baseZ,stable('rough',f.a,z0),exposure) if bank else None
 prepare(hull)
 ix=(x1-x0)/n;iz=(b-a)/h
 filled=np.zeros((h+1,n+1),np.bool_);filled[:,-1]=1;filled[-1]=1
 # Nodes receive random local shifts and a low amplitude long-wave course drift.
 offset=[R.uniform(-.057,.057)for j in range(n+1)]
 phase=[R.uniform(-3,3)for j in range(h+1)]
 def grid(i,j):
  u=x0+i*ix;y=a+j*iz
  x=u+(.009*cos(7.27*y+i)+.012*sin(i*2.1-y*3.95)+offset[i]*.639 if 0<i<n else 0.)
  z=y+(.018*sin(4.28*u+phase[j])+.011*sin(7.382*u+phase[j]*2.32) if 0<j<h else 0.)
  return x,z
 for j in range(h):
  i=0
  while i<n:
   if filled[j,i]:i+=1;continue
   w=R.choices([1,2,3,4,5,6,7],[6,18,24,29,13,8,2])[0]
   for u in range(1,w+1):
    if filled[j,i+u]:w=u;break
   dh=R.choices([1,2,3,4],[29,45,22,4] if w>2 else [47,45,7,1])[0]
   for k in range(1,dh):
    if np.any(filled[j+k,i:i+w]):dh=k;break
   filled[j:j+dh,i:i+w]=True
   corners=[grid(i,j),grid(i+w,j),grid(i+w,j+dh),grid(i,j+dh)]
   i+=w
   xmin=min(q[0]for q in corners);xmax=max(q[0]for q in corners);zmin=min(q[1]for q in corners);zmax=max(q[1]for q in corners)
   if not hull.intersects(box(xmin,zmin,xmax,zmax)):continue
   pts=[];ymean=(zmin+zmax)*.5;xc=(xmin+xmax)*.5
   # Most sandstone fractures along the bed, leaving either an arris or two oblique breaks.
   high=rich>=2 or (rich and ymean<baseZ+5.57)
   gap=R.uniform(.004,.0155)
   for k,p in enumerate(corners):
    x,z=p
    p=(x+copysign(gap,xc-x),z+copysign(gap,ymean-z))
    if R.random()<(.842 if high else .552):
     cp=[]
     for s in [-1,1]:
      q=corners[(k+s)%4]
      cp.append(lerp(p,q,min(R.uniform(.146,.413),R.uniform(.016,.107)/max(.001,dist(p,q)))))
     pts.append(cp[0])
     if high and R.random()<.174:pts.append(lerp(p,(xc,ymean),R.uniform(.088,.269)))
     pts.append(cp[1])
    else:pts.append(p)
   poly=Polygon(pts)
   if not poly.is_valid:poly=poly.buffer(0)
   if not hull.contains(poly):poly=hull.intersection(poly)
   if poly.is_empty:continue
   shade=tone*min(1.446,max(.557,R.gauss(1.056,.186)))
   am=R.choices([ma,'grey','brown','stug','ochre','aged','repair'],[69,6,6,4,6,6,3])[0]
   age=R.uniform(.039,.178)+max(0,min(1,(baseZ+.972-ymean)))*.185
   if dye:am,shade,age=dye(xc,ymean,am,shade,age,R)
   stoneface(f,poly,am,R,shade,age,uv,high,R.uniform(-.003,.014),False)
