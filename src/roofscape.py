"""Slate pitches, skews, ridges, lead flashing, attic rooms and chimney cans."""
from craft import *
from joinery import Light,sash,margins,gutter
from stone import coursing,mould,tooth,carved_roundel
from shapely.affinity import affine_transform
from shapely.ops import unary_union
def slate(m,pts,ma='tiles',t=1,w=.05):
 # U: along a row of slate. V: true climbing length along the pitch.
 a,b,c=pts[:3]
 n=norm(triangle_normal(a,b,c));u=norm(cross((0,0,1),n))
 if abs(n[2])>.99999:u=(1,0,0)
 v=cross(n,u)
 uv=[(sum(k*l for k,l in zip(q,u)),sum(k*l for k,l in zip(q,v))) for q in pts]
 m.face(pts,ma,t,w,uv)
def local_poly(g,f):
 x,y=f.a;u,v=f.ux,f.uy
 return affine_transform(g,[u,v,-v,u,-x*u-y*v,x*v-y*u])
def recess(f,x,w,depth=.89,lip=.345):
 return Polygon([f.at(x+i*w*.5,k) for i,k in [(-1,lip),(1,lip),(1,-depth),(-1,-depth)]])
def trim_slope(m,pts,ma,t,notches=None):
 """Cut interruptions in the eaves before fitting the attic lights."""
 if notches is None:
  slate(m,pts,ma,t)
  return
 poly=Polygon([q[:2]for q in pts])
 if poly.area<1e-6:return
 if not poly.intersects(notches):return slate(m,pts,ma,t)
 A=pts[0];a,b,c=triangle_normal(*pts[:3])
 if abs(c)<1e-9:return
 def lift(x,y):
  return x,y,A[2]-(a*(x-A[0])+b*(y-A[1]))/c
 for piece in polylist(poly.difference(notches)):
  if piece.area<1e-6:continue
  vs,ids=triangulate(piece)
  for face in ids.tolist():
   p=[lift(*vs[k].tolist())for k in face]
   if abs(triangle_normal(*p)[2])>1e-9:slate(m,p,ma,t)
def pitched(m,shape,z,rise,a=None,b=None,hip=.0,ma='tiles',side='ashlar',shade=1,rich=1,overhang=.078,ridge=None,notches=None):
 """Clipped multi-pitch roof on an irregular real-world outline; actual wall returns."""
 if a is None:
  ring=shape.minimum_rotated_rectangle.exterior.coords
  a,b=max(zip(ring,ring[1:]),key=lambda ab:dist(*ab))
 f=m.wall(a,b)
 G=local_poly(shape.buffer(overhang,join_style=2,mitre_limit=1.6),f)
 G=G.simplify(.015)
 x0,y0,x1,y1=G.bounds
 ht=y1-y0
 yr=(y0+y1)/2 if ridge is None else ridge
 if ht<.2 or x1-x0<.2:return
 hip=max(0,min(hip,(x1-x0)*.495))
 H=z+rise
 P=[[(x0,y0),(x1,y0),(x1-hip,yr),(x0+hip,yr)],[(x1,y1),(x0,y1),(x0+hip,yr),(x1-hip,yr)]]
 if hip>0:P+=[[(x1,y0),(x1,y1),(x1-hip,yr)],[(x0,y1),(x0,y0),(x0+hip,yr)]]
 def roof(x,y):
  q=min((y-y0)/max(yr-y0,.01),(y1-y)/max(y1-yr,.01))
  if hip>0:q=min(q,(x-x0)/hip,(x1-x)/hip)
  return z+max(0,q)*rise
 def point(q):return f.pos(q[0],-q[1],roof(*q))
 for i,bounds in enumerate(P):
  for p in polylist(G.intersection(Polygon(bounds))):
   xy,faces=triangulate(p)
   v=[point(p) for p in xy.tolist()]
   for ia,ib,ic in faces.tolist():trim_slope(m,[v[ia],v[ib],v[ic]],ma,shade,notches)
   for ring in [p.exterior,*p.interiors]:
    for p1,p2 in zip(ring.coords,ring.coords[1:]):
     if dist(p1,p2)<.008:continue
     mid=Point(lerp(p1,p2,.5))
     if G.boundary.distance(mid)>.004:continue
     A=point(p1);B=point(p2)
     # Skews must stop at dormer jambs too. A continuous rail cutting the
     # sash is particularly conspicuous at a grazing angle up the street.
     pairs=[(A,B)]
     if notches is not None:
      pairs=[]
      span=LineString([A[:2],B[:2]])
      for piece in get_parts(span.difference(notches)):
       if piece.geom_type!='LineString' or piece.length<.002:continue
       pairs.append(tuple(lerp(A,B,span.project(Point(u),normalized=True)) for u in (piece.coords[0],piece.coords[-1])))
     for A,B in pairs:
      if side and min(A[2],B[2])>=z-.01 and max(A[2],B[2])>z+.002:
       m.face([(*A[:2],z-.098),(*B[:2],z-.098),B,A],side,.91,.135)
       if rich:m.rod(A,B,.098,'coping',square=True)
      if rich:m.rod((*A[:2],A[2]-.05),(*B[:2],B[2]-.05),.077,'lead' if rich>1 else 'soot',6,square=True)
 # Ridge and lead hip rolls stop at the outline, never over an internal court.
 lines=[LineString([(x0+hip,yr),(x1-hip,yr)])]
 if hip>0:lines+=[LineString([(p[2][0],yr),v]) for p in P[2:] for v in p[:2]]
 for line in lines:
  for part in get_parts(line.intersection(G)):
   if part.geom_type!='LineString' or part.length<.04:continue
   c,d=part.coords[0],part.coords[-1]
   m.rod(point(c),point(d),.083 if rich else .067,'lead' if hip else 'ridge',8 if rich else 5,.8,.12)
   if rich>1:
    for j in range(ceil(part.length/.44)):
     a1=point(lerp(c,d,j/ceil(part.length/.44)))
     a2=point(lerp(c,d,(j+.07)/ceil(part.length/.44)))
     m.rod(a1,a2,.104,'ridge',7)
 m.surface(shape if notches is None else shape.difference(notches),z-.088,'soot',flip=True)
def stack(f,x,d,z,top,width=1.32,depth=.62,pots=3,ma='smoke',detail=1):
 if top<z+.05:return
 R=rng('cans',f.a,x,d,z);l=x-width/2;r=x+width/2
 back=d-depth/2;front=d+depth/2;body='ashlar' if ma in ('smoke','stone','aged','dress') else ma
 f.block(l,r,z,top,back,front,body,.71,.245)
 if detail>0:
  for side,g in enumerate([f.sub(l,r,front),f.sub(r,l,back),Wall(f.m,f.at(r,front),f.at(r,back)),Wall(f.m,f.at(l,back),f.at(l,front))]):
   y=max(z,top-2.55)
   while y<top-.08:
    h=min(top-.036,y+R.uniform(.27,.41))
    n=max(1,int(g.L/.61)+R.choice([0,0,1]))
    for a,b in zip(seq(0,g.L,n),seq(0,g.L,n)[1:]):
     g.block(a+.004,b-.004,y+.005,h,-.024,R.uniform(.012,.032),ma,R.uniform(.61,.98),.29)
    y=h
 for y,h,i in [(top-.46,.075,.061),(top-.16,.118,.095),(top-.041,.10,.155),(top+.05,.073,.115)]:
  f.block(l-i,r+i,y,y+h,back-i,front+i,ma,.74,.27)
 if not pots:return
 for j in range(pots):
  p=f.at(l+width*(j+.5)/pots,d+R.uniform(-.031,.031))
  size=min(.151,width/pots*.351)
  h=R.uniform(.32,.61);base=top+.12
  pot=R.choice(['terracotta','pots','pots','soot','grime'])
  if detail:
   f.m.lathe(p,[(base,size*1.28),(base+.059,size*1.28),(base+.085,size),(base+h-.114,size*.84),(base+h-.10,size*1.04),(base+h-.056,size*1.04),(base+h-.046,size*.88),(base+h,size*.86),(base+h,size*.66),(base+h-.18,size*.64)],pot,10,.76,.29)
   f.m.cyl(p,base+h-.155,base+h-.151,size*.65,'void',9)
  else:f.m.cyl(p,base,base+h,size,pot,7,r2=size*.85)
def finial(m,p,z,size=.6,ma='dress',n=9):
 m.lathe(p,[(z+size*h,r*size) for h,r in [(0,.14),(.12,.147),(.17,.098),(.25,.091),(.29,.137),(.34,.135),(.4,.083),(.57,.144),(.65,.153),(.82,.067),(.97,.037),(1,.006)]],ma,n,.92,.18)
def gable(f,x,z,width,peak,depth=3.8,style='crow',win=None,ma='stone',slate_ma='tiles',detail=1,topper=True,rake=.08,lower=0,blank=False):
 """An individual dormer or crow-stepped gable tied into the roof at the back."""
 n=max(4,round(width/.735))
 height=peak-z
 a=x-width*.5;b=x+width*.5
 border=stepshape(x,z,width,height,n) if style=='crow' else [(b,z),(x,peak),(a,z)]
 shape=Polygon([(a,z-lower),(b,z-lower)]+border[1:-1] if style!='crow' and lower==0 else [(a,z-lower),(b,z-lower)]+border[1:-1]+([(a,z)] if lower>0 else []))
 if lower>0:shape=Polygon([(a,z-lower),(b,z-lower)]+border)
 front=.066 if style!='timber' else .135
 holes=[] if win is None else [win.poly()]
 h=f.sub(0,f.L,front)
 if detail and width>2.9 and style!='timber':
  coursing(h,z-lower,peak,holes,ma,'sneck',.81,baseZ=z-5,sills=[peak-.3],exposure=1.45,rich=0,skin=shape)
 else:
  h.poly(shape.difference(unary_union(holes)),-.266,0,ma,.87,.215)
 if win:sash(h,win,1 if detail else 0,trim=style!='timber')
 if style=='crow':
  for j in range(n):
   for sign in [-1,1]:
    l=x+sign*width*.5*(1-j/n)
    r=x+sign*width*.5*(1-(j+1)/n)
    v=z+height*(j+1)/n
    f.block(min(l,r)-.035,max(l,r)+.035,v-.045,v+.071,-.435,front+.052,'coping',.69,.28)
    f.block(min(l,r)+.005,max(l,r)-.005,v-height/n-.03,v-.063,-.39,-.24,'soot',.8,.25)
 else:
  for sign in [-1,1]:
   c=x+sign*width*.5
   h.beam((c+sign*.055,z-.082),(x,peak+.066),-.205,.081,.14 if width>2 else .101,'coping' if style!='timber' else 'sash',.91,.14)
   if detail and style in ('dormer','timber'):
    h.beam((c+sign*.028,z-.155),(x,peak-.100),-.11,.047,.061,'dress' if style!='timber' else 'sash')
 if not blank:
  # Vertical cheeks return into the slate pitch. The actual roof intersects the attic.
  for sign in [-1,1]:
   l=x+sign*(width*.5-.12)
   f.block(l-.065,l+.065,z-lower-.036,z+.048,-depth,-.057,'slate' if lower else ma,.76,.21)
   p=f.pos(l,-.081,z+.024);q=f.pos(x,-.081,peak-.109);r=f.pos(x,-depth,peak-.109);s=f.pos(l,-depth,z+.024)
   slate(f.m,[p,q,r,s] if sign<0 else [s,r,q,p],slate_ma,.89,.104)
   f.m.rod(p,s,.068,'lead',6,.85)
  f.m.rod(f.pos(x,-.047,peak-.098),f.pos(x,-depth,peak-.098),.092,'ridge',8)
  f.extrusion([(a+.106,z-lower-.043),(b-.106,z-lower-.043),(b-.106,z+.029),(x,peak-.106),(a+.106,z+.029)],-depth-.003,-depth+.126,'slate',.78,.23)
 if topper:finial(f.m,f.at(x,-.08),peak+.025,.46 if width<3 else .64,'lead' if style=='timber' else 'dress')
 if win and detail and style in ('crow','stone') and peak-(win.z+win.h)>.92:
  carved_roundel(h,x,.115,(peak+win.z+win.h)*.5,.177 if width>2.8 else .101)
def dormer(f,x,z,width=1.48,height=2.31,ma='stone',style='dormer',group=1,depth=3.7,detail=1,paint='sash'):
 w=width-.51 if style!='timber' else width-.26
 win=Light(x,z+.186,w,height*.562,1,group,paint,'slim')
 gable(f,x,z+height*.653,width,z+height,depth,style,win,ma,detail=detail,lower=height*.66)
def roofcone(m,p,z,h,r,sides=8,phase=0,ma='tiles',ribs=True,t=1):
 poly=ngon(*p,r,sides,phase)
 for a,b in zip(poly,poly[1:]+poly[:1]):
  slate(m,[(*a,z),(*b,z),(*p,h)],ma,t)
  if ribs:m.rod((*a,z+.012),(*p,h+.03),.049,'silver',6)
 m.lathe(p,[(z-.185,r*.97),(z-.092,r*1.024),(z,r*1.019),(z+.094,r*.978)],'lead',sides,.8,.14,phase)
 m.lathe(p,[(h-.41,.13),(h-.103,.093),(h,.044),(h+.31,.036)],'lead',10)
 m.ball((*p,h+.33),.09,'brass',10,5)

def scots(m,shape,z,rise,slope=1.05,ma='tiles',shade=1,rich=1,overhang=.136,side='ashlar',notches=None):
 # Slates stop at the ridge of a true straight skeleton, including the re-entrant
 # bays. Where large spans would produce a fictitious high point, return the
 # slopes into the traditional sheet-lead flat.
 import py_straight_skeleton as ss
 g=shape.buffer(overhang,join_style=2,mitre_limit=1.85).simplify(.018)
 for piece in polylist(g):
  try:
   sk=ss.compute_skeleton(list(piece.exterior.coords[:-1]),[list(r.coords[:-1]) for r in piece.interiors])
   faces=sk.get_faces()
   if not faces:raise ValueError()
  except Exception:
   pitched(m,piece,z,rise,hip=4.7,ma=ma,side=side,shade=shade,rich=rich,overhang=0,notches=notches)
   continue
  def point(v):return (v.position.x,v.position.y,z+v.time*slope)
  cap=z+rise
  def clip(points,upper):
   S=[]
   for a,b in zip(points[-1:]+points[:-1],points):
    above=a[2]>=cap;nxt=b[2]>=cap
    if above!=nxt:S.append(lerp(a,b,(cap-a[2])/(b[2]-a[2])))
    if upper==nxt:S.append((*b[:2],cap) if upper else b)
   return S
  for face in faces:
   vs=[point(sk.nodes[i]) for i in face[:-1]]
   tri,ids=triangulate(Polygon([p[:2] for p in vs]))
   for v in ids.tolist():
    pts=[vs[i] for i in v]
    if triangle_normal(*pts)[2]<0:pts=pts[::-1]
    a=clip(pts,False)
    if len(a)>2:trim_slope(m,a,ma,shade,notches)
    b=clip(pts,True)
    if len(b)>2:
     m.face(b,'zinc',shade*.86,.22)
     if rich:
      for p,q in zip(a,a[1:]+a[:1]):
       if p[2]>=cap-.0001 and q[2]>=cap-.0001:m.rod(p,q,.061,'lead',6)
  for e,u in sk.arc_iterator():
   a,b=point(e),point(u)
   if min(a[2],b[2])>=cap:continue
   if a[2]>cap:a=lerp(b,a,(cap-b[2])/(a[2]-b[2]))
   if b[2]>cap:b=lerp(a,b,(cap-a[2])/(b[2]-a[2]))
   m.rod(a,b,.076 if rich else .061,'lead' if max(a[2],b[2])-min(a[2],b[2])>.28 else 'ridge',7 if rich else 5,.77,.127)
  m.solid(piece if notches is None else piece.difference(notches),z-.148,z+.001,side,.71,.291,top='soot',bottom='soot')
