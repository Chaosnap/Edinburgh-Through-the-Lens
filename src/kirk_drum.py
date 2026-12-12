"""Visible stair within the lantern between the second and third galleries.
The lower steps, netting and pierced stone here are exterior silhouette. The
inside of the lower tower and the upper stair are outside the film's remit.
"""
from kirk_kemp import *

def segment(m,a,b,z,h,r,t,ma,light,w):
 # Make a curved stone block with full radial reveals at either end.
 n=max(3,round((b-a)*21.))
 start=len(m.f)
 m.shell([[(*point(u,v),s)for s,v in ((z,r),(h,r),(h,t),(z,t))]for u in seq(a,b,n)],ma,light,w)
 # Flat upper/lower courses and jambs remain sharp at the bed joints.
 for i in range(n):
  for k in [0,2]:m.round.append((start+1+i*4+k,start+2+i*4+k))

def well(m):
 # 59 visible rises. The outer handrail follows the rising treads. Remaining
 # newels above and below are represented only where seen from the gallery.
 n=59
 B=.182;R=1.054
 d=-tau/15.
 h=(UPPER-MID)/n
 start=SOUTH+.243
 m.cyl(POET,MID-.013,UPPER+.01,B,SO,22,.776,.316)
 for i in range(n):
  a=start+i*d
  k=MID+i*h
  q=[(a+d*t,j,t)for t,j in [(1.,B*.873),(1.,R),(.664,R),(.333,R),(.0,R),(.0,B*.873)]]
  underside=[(*point(t,j),k-.208+h*u)for t,j,u in q]
  top=[(*point(t,j),k+h)for t,j,u in q]
  m.shell([underside,top],BS,.868+.094*cos(1.718*i),.302)
  m.cyl(POET,k+.002,k+h-.002,B+.024,BL,16,.783+.056*sin(i*2.673),.253)
  p=point(a,B*.969);v=point(a,R*.963)
  m.rod((*p,k+h-.028),(*v,k+h-.028),.023,GR,6,.836,.291)
  if i%3==0:
   g=axis(m,a,.956)
   g.rod((0,-.023,k+.965),(0,.151,k+.967),.016,'iron',6)
   g.rod((0,.049,k+.891),(0,.101,k+.891),.036,'graphite',8)
   g.rod((0,.071,k+.864),(0,.012,k+.966),.014,'iron',6)
 m.pipe([(*point(start+d*i/4,.941),MID+h*i/4+.965)for i in range((n-5)*4+1)],.026,'graphite',8,.849,.204)

def gauze(f,p,d,pitch=.077,r=.0031):
 # Fine steel lattice is woven from rods, never a shadow image. Limit
 # density to the two lengths actually seen through the high openings.
 x,z,u,h=p.bounds;a=(x+u)/2
 for sign in [-1,1]:
  y1=z-(u-x)*.59;y2=h+(u-x)*.59
  for y in seq(y1,y2,max(2,round((y2-y1)/pitch))):
   line=LineString([(x-.043,y+sign*(x-.043-a)),(u+.043,y+sign*(u+.043-a))])
   ip=p.intersection(line)
   for q in getattr(ip,'geoms',[ip]):
    if q.geom_type!='LineString' or q.length<.029:continue
    i,j=q.coords[0],q.coords[-1]
    v=d+sign*r*.71
    f.rod((i[0],v,i[1]),(j[0],v,j[1]),r,'graphite',5,.721,.303)

def wing(m,a):
 # A segment of the hollow stair drum, bounded by narrow openings in the
 # cardinal directions. A broader entrance is left on the second landing.
 n=29;z=MID-.049;h=UPPER-.169
 b=.421;R=rng('masonry',a)
 for k,(lo,hi)in enumerate(zip(seq(z,h,n),seq(z,h,n)[1:])):
  extra=.017 if not k else 0.
  b1=.022 if k>26 else b
  ang=a+pi/4+(.162 if k%2 else -.151)
  for u,v in [(a+b1,ang),(ang,a+pi/2-b1)]:
   segment(m,u+.002,v-.002,lo+.002-extra,hi-.002,1.036,1.293,BL if k%5 else BS,R.uniform(.807,1.059),R.uniform(.236,.341))
 f=axis(m,a,1.068)
 for side in [-1,1]:
  shaft(m,f.at(.496*side,.018),z-.001,h-.432,.083,BS,.227,.927,8,True,False,.381,False)
 # The wrought ties are partly buried in the lower stone frame.
 for k in range(3):
  t=z+2.417+3.617*k
  crownline(f,0,t-.081,.242,1.272,BL,.276,.119,-.143,.834)
  f.rod((-.521,.066,t+.274),(.521,.066,t+.274),.019,'iron',6)
 start=MID+2.51
 end=UPPER-1.251
 for k in range(2):
  base=start+.27+3.609*k
  for j in [-1,1]:
   p=bez([(.521*j,base+.037),(.402*j,base+.437),(.061*j,base+.702),(.0,base+1.013)],6)
   roc(f,p,.071,.127,BL,.838,.291)
   p=[(x,2*(base+.511)-y)for x,y in p]
   roc(f,p,.081,.127,BL,.849,.283)
  quart(f,0,base+.503,.388,.154,.068,4,BS,pi/4,0)
 p=box(-.447,start,.447,end)
 gauze(f,p,.091,.069,.0041)
 f.rod((-.451,.034,MID+1.239),(.445,.034,MID+1.239),.026,'iron',7)
 f.rod((-.461,.082,start+.03),(.446,.082,end-.026),.029,'rail',7)

def floret(f,x,z,d,r,b,ma=BS):
 # A carved three-lobed flower at the meeting of two rolls. The lobes are
 # pinched at the centre and turn forward at their outer edge.
 m=f.m
 for j in range(3):
  a=b+tau*j/3
  def point(u,v,w):
   return f.pos(x+r*(u*cos(a)-v*sin(a)),d+r*w,z+r*(u*sin(a)+v*cos(a)))
  rings=[]
  for u,v,h,w in [(0,.139,.0,.079),(.231,.18,.023,.096),(.547,.371,.013,.141),(.872,.296,.046,.111),(.979,.141,.174,.054),(.943,.039,.242,.024)]:
   ring=[point(u,v*cos(t),h+w*(sin(t)+.127*cos(t*3)))for t in seq(0,tau,8)[:-1]]
   rings.append(ring)
  k=len(m.f)
  m.shell(rings,ma,.951,.224)
  m.round.append((k+1,len(m.f)-1))
  m.pipe([point(0,0,.088),point(.24,.016,.122),point(.524,0,.136),point(.763,.0,.159)],.041*r,ma,5,.976,.246)
 m.ball(f.pos(x,d+.042*r,z),.123*r,ma,8,4,.946,.197)

def headwork(f,H,w,rise,shape):
 # The outer opening remains open. A deeply scooped trefoil and two pairs
 # of foliate recesses are cut into the small spandrel above the stair.
 m=f.m
 q=bez([(1.089,H-.653),(1.061,H-.117),(.331,H-.036),(.461,H+.344)],8)
 q+=bez([q[-1],(.711,H+.787),(.207,H+.889),(0,H+1.269)],11)[1:]
 p=q+[(-x,y)for x,y in q[-2::-1]]
 rib=Polygon(p+[(-1.19,H-1.347),(1.19,H-1.347)]).buffer(0)
 v=shape.intersection(box(-1.24,H-.647,1.24,H+rise+.092))
 holes=[quatrefoil(0,H+1.665,.293,3,pi/2,18)]
 for k in (-1,1):
  holes.append(quatrefoil(.568*k,H+.953,.233,3,pi*.624 if k>0 else pi*.376,15))
  holes.append(Polygon([(.716*k,H+.412),(.979*k,H+.268),(.913*k,H+.662)]))
 face=v.difference(rib).difference(unary_union(holes))
 f.poly(face,-.317,-.038,BL,.872,.276)
 arch_trim(f,p,.137,.097,.357,BS,.913,2)
 f.tube(inflate_path(p,.103),.071,.042,SO,7,.881,.221)
 for hole in holes:
  if len(hole.exterior.coords)>5:
   cell(f,list(hole.exterior.coords[:-1]),.051,.078,BS,1)
  else:f.tube(list(hole.exterior.coords[:-1]),.018,.021,BL,6,.926,.247,True)
 for sign in [-1,1]:
  x=.461*sign
  f.rod((x,-.193,H+.331),(x,.063,H+.332),.104,BL,9,.912,.239)
  floret(f,x,H+.325,.118,.183,pi if sign>0 else 0,BS if sign<0 else RE)
  f.rod((x-.023*sign,.077,H+.327),(x-.012*sign,.118,H+.321),.078,BS,8)
  for k in (-1,1):
   line=bez([(x,H+.323),(.591*sign,H+.332+.052*k),(.653*sign,H+.339+.167*k),(.823*sign,H+.341+.236*k)],6)
   roc(f,line,.072,.091,BL,.929,.265)
 # Seen from beneath, wire extends over the cusps and secondary light.
 gauze(f,v,-.341,.071,.0036)
 for y in [H-.39,H+.316,H+1.211]:
  x=1.104 if y<H else max(.0,1.119-(y-H)**2*.251)
  f.rod((-x,-.358,y),(x,-.358,y),.013,'iron',7)
