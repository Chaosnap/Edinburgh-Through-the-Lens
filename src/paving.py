"""Paving gangs: run curbs along the actual carriageway, cut Yorkstone flags,
form the toe of dropped crossings and lay individual granite setts around the bend.
This package expects the earthworks --detail bedding. Units are metres.
"""
from earthworks import *
from shapely import prepare
from shapely.affinity import rotate
from shapely.geometry.polygon import orient
from shapely.ops import substring
from functools import lru_cache
from service import cut as ironwork,at_road
import sys
heart=rotate(box(49.75,320.64,58.03,325.02),.068,origin=(53.89,322.83),use_radians=True)
regions=[
 ('Bridge  ·  Waverley',box(-12.61,-22.242,15.91,175.726),0),
 ('Cockburn  ·  round the corner',box(-15.271,193.11,9.816,216.319),-.016),
 ('Cockburn  ·  the café',box(-27.858,211.68,-7.968,231.458),-.54074),
 ('Cockburn  ·  above the close',box(-46.718,215.36,-23.229,240.11),-.243),
 ('Cockburn  ·  Craig’s',box(-85.78,221.572,-42.619,245.971),-.168),
 ('Market  ·  booking office',box(-53.092,164.773,62.18,211.415),.036),
 ('Close  ·  exchange',box(-36.153,219.335,14.992,305.178),-.037),
 ('Close  ·  the printworks',box(11.398,206.52,57.136,305.71),.021),
 ('Royal Mile  ·  Parliament Square',box(-53.255,297.974,8.661,349.142),-.067),
 ('Royal Mile  ·  the High Kirk',box(6.337,299.611,34.466,351.235),.0655),
 ('Royal Mile  ·  the Heart',box(31.027,300.101,71.041,343.614),.068),
 ('Princes Street  ·  the junction',box(-18.638,-49.35,33.94,4.531),.036),
 ('Gardens  ·  the statue',box(59.014,-21.91,93.818,7.063),.036),
]
cover=unary_union([g for _,g,_ in regions])
kerb_mask=unary_union([box(-54,170,63,209),box(-12.67,-37,14.33,176),box(-90,200,23,249),box(-75,-50,104,-20),box(-77,301,96,336)])
@lru_cache(None)
def curbmask():
 return run.buffer(.233,quad_segs=2,join_style=2,mitre_limit=1.66)
def coursestone(m,pts,fn,ma,R,t=1.,age=.16,bevel=.006,dz=0.,thick=.091,gap=.004,stirstone=False,chain=None):
 # No texture-displaced contact. Each recessed joint is a real valley whose
 # four corners follow the same analytic street surface as the adjacent pieces.
 n=len(pts)
 if n<3:return
 signed=sum(a[0]*b[1]-a[1]*b[0]for a,b in zip(pts,pts[1:]+pts[:1]))
 if abs(signed)<.002:return
 if signed<0:pts=pts[::-1]
 # Axes still follow the paving gang, but occasional frost-broken corners,
 # irregular hand work and decades of wheel wear break the grid.
 if n==4 and stirstone:
  adjusted=[]
  for i,p in enumerate(pts):
   q=pts[i-1];s=pts[(i+1)%4]
   if R.random()>.47 or min(dist(p,q),dist(p,s))<.054:adjusted.append(p);continue
   crack=R.uniform(.009,.028)
   k0=min(.31,crack*R.uniform(.521,1.386)/dist(p,q))
   k1=min(.35,crack*R.uniform(.718,1.268)/dist(p,s))
   adjusted.extend([lerp(p,q,k0),lerp(p,s,k1)])
  pts=adjusted;n=len(pts)
 g0=[];g1=[];g2=[]
 b=bevel*R.uniform(.69,1.177);jit=R.uniform(-.0019,.0019)
 for i,(x,y)in enumerate(pts):
  l,k=pts[i-1];s,u=pts[(i+1)%n]
  r=hypot(x-l,y-k);p=hypot(x-s,y-u)
  if r<1.e-5 or p<1.e-5:return
  vx=(l-x)/r+(s-x)/p;vy=(k-y)/r+(u-y)/p
  scale=min(1.,min(p,r)*.276/(b+gap))
  e=scale*(gap+(R.uniform(-.002,.002)if stirstone else 0))
  lo=x+vx*e;lt=y+vy*e
  chord=(b*R.uniform(.432,1.63)if stirstone else b)*scale
  hi=lo+vx*chord;ht=lt+vy*chord
  z=fn(lo,lt)+dz+jit+R.uniform(-.0013,.0013)
  slope=R.uniform(.41,.956) if stirstone else .957
  g0.append((lo,lt,z-thick));g1.append((lo,lt,z-slope*chord))
  g2.append((hi,ht,z if not stirstone else z+R.uniform(-.0018,.0018)))
 # Buried undersides are unnecessary in these closed joints.
 v=len(m.v);m.v.extend(g0+g1+g2)
 def where(p):
  s,(x,y,l,r)=chain
  u=p[0]-x;w=p[1]-y
  return (u*l+w*r,s+w*l-u*r)
 for k in range(n):
  a=v+k;h=(k+1)%n;c=v+h
  m.indices((a,c,c+n,a+n),ma,t*.778,age+.123)
  uv=[where(p)for p in [g1[k],g1[h],g2[h],g2[k]]]if chain else None
  m.indices((a+n,c+n,c+n*2,a+n*2),ma,t*.938,age+.127,uv)
 m.indices(tuple(range(v+2*n,v+3*n)),ma,t,age,[where(p)for p in g2]if chain else None)
def meander(g,s,eps=.181):
 # Tangent and right normal in the horizontal plane, including the lead at junctions.
 x,y=g.interpolate(s).coords[0]
 a,b=g.interpolate(max(0.,s-eps)).coords[0]
 q,r=g.interpolate(min(g.length,s+eps)).coords[0]
 d=max(.00001,hypot(q-a,r-b))
 return x,y,(r-b)/d,(a-q)/d
def displace(p,x):
 return (p[0]+x*p[2],p[1]+x*p[3])
def stones_at_kerb(out):
 path=out.group('01 / Ways and drainage / Kerbs','Sandstone and granite curb units. Cut to length on the outer radii. Crossfalls below the pavement crown.')
 skip=box(-8.08,69.691,9.679,108.71)
 R=rng('old kerbs')
 for k,group in enumerate(polylist(run)):
  group=orient(group,1)
  edges=LineString(group.exterior.coords).intersection(kerb_mask).difference(skip)
  lns=[edges]if edges.geom_type=='LineString'else list(getattr(edges,'geoms',[]))
  with out.begin(path,'Dressed aprons %02d'%k)as m:
   for j,g in enumerate(lns):
    if g.length<.19:continue
    K=list(g.simplify(.012).coords)
    # Keep the actual miter at a kerb return, absorb the narrow final piece.
    limits=[0];acc=0
    for p,q in zip(K,K[1:]):
     length=dist(p,q)
     for step in seq(0,length,max(1,round(length/R.uniform(.831,1.242))))[1:]:
      if acc+step-limits[-1]>.123:limits.append(acc+step)
     acc+=length
    limits[-1]=g.length
    cross=[meander(g,s,.134)for s in limits]
    for a,b in zip(cross,cross[1:]):
     if dist(a[:2],b[:2])<.033:continue
     pts=[displace(a,-.012),displace(a,.236),displace(b,.236),displace(b,-.012)]
     value=R.uniform(.742,1.29)
     if R.random()<.063:value*=1.23
     coursestone(m,pts,walk,'street_kerb',R,value,R.uniform(.157,.408),.012,.001,.273,.003)
def detectable(g,mask,m,kind,R,z=0.):
 if not mask.intersects(g):return
 pieces=[g] if mask.contains(g)else polylist(g.intersection(mask))
 for p in pieces:
  if p.area<.018:continue
  # Soft-drained warning flags retain individual truncated cones.
  pts=list(p.exterior.coords)[:-1]
  coursestone(m,pts,walk,kind,R,R.uniform(.806,1.062),.27,.006,z,.076,.0024)
def crossing_data():
 # x,y of the pavement-side toe, direction into walk, centre-line width.
 return [(-3.662,170.597,pi-.105,3.234),(6.746,169.498,-.105,3.234),(-5.531,-14.455,pi+.012,3.669),(10.208,-14.298,.012,3.669),(-9.87,-27.114,pi*.5+.036,3.195),(-9.015,-43.881,-pi*.5+.036,3.195)]
def cut_crossings(out):
 cuts=[];R=rng('blisters')
 with out.begin('01 / Ways and drainage / Kerbs','Warning surfaces · six dropped crossings')as m:
  for j,(x,y,a,span)in enumerate(crossing_data()):
   f=m.wall((x,y),xyplus((x,y),a,3.))
   length=.4*round(span/.4);start=-length*.5
   for k in range(round(length/.4)):
    for l in range(2):
     v=start+.4*k;u=.246+.4*l
     panel=Polygon([f.at(u,v),f.at(u,v+.4),f.at(u+.4,v+.4),f.at(u+.4,v)])
     cuts.append(panel)
     detectable(panel,pavement,m,'street_redflag'if j>=2 else 'street_buff',R,.003)
     for e in range(6):
      for n in range(6):
       p=f.at(u+.041+e*.064,v+.041+n*.064)
       z=walk(*p)
       if pavement.contains(Point(p)):
        m.cyl(p,z-.009,z+.0085,.0123,'street_redflag'if j>=2 else 'street_buff',6,.946,.16,r2=.0089)
 return unary_union(cuts).buffer(.003)
def pavement_bays(out,warning):
 # Several different flagging gangs aligned the long joints to the building
 # line. Allow the last flag at a corner to be cut exactly to the next bay.
 path=out.group('01 / Ways and drainage / Stone flags','Individual worn stone flags, staggered footways and an independent course cut across the junctions. Slopes use the surveyed finished grade.')
 mask=pavement.intersection(cover).difference(curbmask()).difference(heart).difference(warning).difference(ironwork('flags'))
 for n,(title,area,a)in enumerate(regions):
  # Each clipped part is finished before proceeding to the next plan area.
  g=clean(mask.intersection(area),.017)
  mask=mask.difference(area)
  if g.area<.2:continue
  prepare(g);R=rng('flag',title)
  with out.begin(path,title)as m:
   cx,cy=area.centroid.coords[0];ca=cos(a);sa=sin(a)
   def plan(u,v):return (cx+ca*u-sa*v,cy+sa*u+ca*v)
   l,bot,r,top=rotate(g,-a,origin=(cx,cy),use_radians=True).bounds
   l-=cx;r-=cx;bot-=cy;top-=cy
   y=bot-.072;j=0
   while y<top:
    w=R.choice([.61,.609,.613,.599,.624,.62,.741,.534])if n!=0 else R.choice([.61,.605,.631,.66,.702])
    u=l-(1 if j%2 else .5)*R.uniform(.732,1.081)
    while u<r:
     v=u+R.choice([.854,.941,.981,1.174,1.218,1.207,1.021,1.197,1.36])
     if v<r and R.random()<.0767:v=u+R.uniform(.322,.648)
     coords=[plan(u,y),plan(v,y),plan(v,y+w),plan(u,y+w)]
     tile=Polygon(coords)
     if g.intersects(tile):
      seed=R.uniform(.736,1.238)
      if R.random()<.046:seed*=R.choice([.652,1.234])
      typ='street_york'if n not in(0,11)else 'street_flags'
      if R.random()<.024:typ='street_mend'
      age=R.uniform(.039,.203)
      for piece in ([coords] if g.contains(tile) else [list(k.exterior.coords)[:-1] for k in polylist(tile.intersection(g).simplify(.012))if k.area>.016]):
       coursestone(m,piece,walk,typ,R,seed,age,.007 if n else .0049,0.,.092,.0031)
     u=v
    j+=1;y+=w
  print('FLAGS',title,round(g.area,1),flush=True)
def granite_rows(out):
 # A coursed band laid across each road. Make the cutting plan in chainage.
 # The row length changes on the inside of the turn. Short channel pieces run
 # parallel to both margins and meet the narrower field stones at the spring.
 path=out.group('01 / Ways and drainage / Stone setts','Worn granite road. Individual rough arrises pick up the high sky. Shore courses change length as the inside radius tightens.')
 plans=[('Lower Cockburn',cock,8.472,93.262,3.85,.149,.252),
        ('Upper Cockburn',cock,93.262,124.66,3.85,.196,.342),
        ('Royal Mile · east',mile,mile.project(Point(-50.266,316.51)),mile.project(Point(7.,313.319)),4.05,.187,.326),
        ('Royal Mile · west',mile,mile.project(Point(7.,313.319)),mile.project(Point(69.24,317.12)),4.05,.178,.339)]
 irons=ironwork('setts');prepare(irons)
 for n,(name,line,start,end,radius,depth,length)in enumerate(plans):
  R=rng('setts',name)
  W=radius-.25
  s=start;j=0
  slab=meander(line,s,.343)
  with out.begin(path,name)as m:
   while s<end-.002:
    step=R.uniform(.909,1.107)*depth
    b=end if end-s<step*1.579 else s+step
    right=meander(line,b,.343)
    # Row widths vary, half-blocks at alternate margins break vertical joints.
    count=round(2*W/length)
    sizes=[R.uniform(.773,1.191)for _ in range(count)]
    if j%2:sizes[0]*=.471;sizes.append(.501)
    cuts=[-radius+.002,-W]
    for u in sizes:cuts.append(cuts[-1]+u*2*W/sum(sizes))
    cuts.append(radius-.002)
    for k,(l,r)in enumerate(zip(cuts,cuts[1:])):
     edge=k==0 or k==len(cuts)-2
     p,q,r1,t0=displace(slab,l),displace(slab,r),displace(right,r),displace(right,l)
     points=[p,q,r1,t0]
     value=R.uniform(.664,1.379) if not edge else R.uniform(.757,1.003)
     if R.random()<.041:value*=R.choice([.626,1.412])
     age=R.uniform(.318,.623) if edge else R.uniform(.03,.168)
     typ='street_gutter' if edge else 'street_pink' if R.random()<.044 else 'street_sett'
     label=(s,slab) if max(abs(l),abs(r))>radius-.562 and n<2 else None
     shape=Polygon(points)
     if irons.intersects(shape) or (not n and s<15.88 and not setts.contains(shape)):
      for part in polylist(shape.intersection(setts).difference(irons)):
       if part.area>.0015:
        coursestone(m,list(part.exterior.coords)[:-1],grade,typ,R,value,age,.008,-.002,.075,.0018,False,label)
      continue
     coursestone(m,points,grade,typ,R,value,age,.0108 if not edge else .0083,0. if not edge else -.0032,.081,.0027,True,label)
    s=b;slab=right;j+=1
  print('SETTS',name,j,flush=True)
def finish(out,parts='kgf'):
 if 'k'in parts:
  stones_at_kerb(out)
  warning=cut_crossings(out)
 else:warning=Polygon()
 if 'f'in parts:pavement_bays(out,warning)
 if 'g'in parts:granite_rows(out)
if __name__=='__main__':
 with File('paving')as out:finish(out,sys.argv[1]if len(sys.argv)>1 else 'kgf')
