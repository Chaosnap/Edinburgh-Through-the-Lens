"""Waverley Bridge hanging baskets, leaves, petunias and planter boxes.
The flowers are individual corollas formed in 3-D, randomly varied on trailing stems.
"""
from station_lib import *
LEAVES=['station_pineleaf','station_ivy','station_privet','station_fern','station_ivy']
FLOWERS=['station_heather','station_mauve','station_viola','station_lilac','station_rose','station_hydrangea']
def leaf(m,p,phi,L,W,H,c,k):
 # A curled six-point leaf with a central spine.
 direction=(cos(phi),sin(phi),0)
 across=(-sin(phi),cos(phi),0)
 tip=shift(shift(p,direction,L),(0,0,H))
 ridge=lerp(p,tip,.44)
 rib=shift(ridge,(0,0,L),.245)
 mid=shift(ridge,(0,0,L),.137)
 a=shift(mid,across,W)
 b=shift(mid,across,-W)
 for face in [(p,a,rib),(p,rib,b),(a,tip,rib),(rib,tip,b)]:
  m.face(face,c,k)
def flower(m,p,phi,r,k,c,R):
 # Axis follows a glancing view into the flower, and can droop over the wicker.
 axis=(cos(phi)*cos(k),sin(phi)*cos(k),sin(k));up=(-sin(phi),cos(phi),0);across=cross(axis,up)
 A=R.uniform(0,pi)
 def pt(a,d,z):return shift(shift(shift(p,axis,r*z),up,r*d*cos(a)),across,r*d*sin(a))
 n=5
 s1=[pt(a,.094,-1.03)for a in seq(A,A+tau,n)[:-1]]
 s2=[pt(a,.432,-.261)for a in seq(A,A+tau,n)[:-1]]
 s3=[pt(a,.628,-.058)for a in seq(A,A+tau,n)[:-1]]
 b=R.uniform(.68,1.44)
 m.shell([s1,s2,s3],c,b,cap=False)
 for i in range(n):
  u=A+i*tau/n;v=u+tau/n
  q=[s3[i],pt(u+.181,1.,.07),pt((u+v)*.5,1.105,.011),pt(v-.18,.968,.056),s3[(i+1)%n]]
  m.face(q,c,b*1.138)
 m.face(s2,'station_hydrangea',b*.94)
def planted(m,p,r,R,kind=0,small=False):
 x,y,z=p
 for j in range(21 if not small else 9):
  phi=tau*j/(21 if not small else 9)+R.uniform(-.135,.153)
  spacing=R.uniform(.2,.917)*r
  extent=R.uniform(.413,.833)*r
  droop=R.uniform(-1.723,.603)if j%3 else R.uniform(.117,.9)
  stem=(*xyplus((x,y),phi,spacing),z+.047)
  bend=(*xyplus((x,y),phi,spacing+extent*.6),z+R.uniform(.319,.731)*r)
  tip=(*xyplus((x,y),phi,spacing+extent),z+droop*r)
  m.pipe([stem,bend,tip],.0032,'station_pineleaf',3)
  for i in range(7):
   t=(i+1)/7
   a=lerp(bend,tip,t)
   orig=(a[0],a[1],a[2]+sin(pi*t)*r*.197)
   s=phi+R.uniform(-1.33,1.193)
   L=R.uniform(.052,.109)
   leaf(m,orig,s,L,L*.369,L*R.uniform(-.788,1.06),R.choice(LEAVES),R.uniform(.6,1.328))
   if (R.random()<.21 or i==6)and(kind!=2 or j%3):
    c=FLOWERS[R.choice(([0,0,2,4,4,1],[0,1,3,1,4,5],[3,5,5,3,4,5])[kind])]
    flower(m,shift(orig,(cos(s)*.038,sin(s)*.038,.014)),s,R.uniform(.022,.038),R.uniform(-.49,1.11),c,R)
 for j in range(35 if not small else 16):
  phi=R.uniform(0,tau);spacing=R.uniform(.0,r*.85)
  base=(*xyplus((x,y),phi,spacing),z+.038)
  tip=(*xyplus((x,y),phi,spacing+r*.397),z+R.uniform(.296,.765)*r)
  m.rod(base,tip,.0026,'station_ivy',3)
  a=lerp(base,tip,.713)
  for k in [1,-1]:
   leaf(m,a,phi+k*R.uniform(.58,1.188),R.uniform(.047,.082),.026,R.uniform(-.032,.047),R.choice(LEAVES),R.uniform(.7,1.44))
  if j%2==0:flower(m,tip,phi,R.uniform(.023,.036),R.uniform(.461,1.49),FLOWERS[R.choice([3,4,2,5,1])],R)
def basket(out,path,f,x,z,index):
 d=.653
 f.block(x-.052,x+.052,z-.425,z+.048,.003,.124,K)
 f.rod((x,.082,z),(x,.732,z),.016,K,8)
 f.rod((x,.063,z-.347),(x,.631,z-.02),.015,K,6)
 for k in [.071,.285]:coachbolt(f,x,.124,z-k,'iron',.014)
 f.m.ball(f.pos(x,.731,z),.033,K,8,4)
 f.tube(ngon(x,z-.038,.039,9),d,.009,K,6,closed=True)
 p=f.at(x,d)
 for j in range(3):
  a=tau*j/3+.151
  chain(f.m,(*p,z-.072),(*xyplus(p,a,.242),z-.651),K,.026,18)
  f.m.rod((*xyplus(p,a,.242),z-.651),(*xyplus(p,a,.117),z-.877),.007,K,5)
 m=make_instance(out,path,'hanging'+str(index%3),'Trailing petunias  ·  wire basket',(*p,z-.648),index*1.173)
 if m:
  with m:
   R=rng('petunias',index)
   m.lathe(p,[(z-.851,.111),(z-.81,.17),(z-.73,.219),(z-.687,.235),(z-.649,.246)],'station_bark',17)
   for h,r in [(.65,.255),(.738,.226),(.817,.181)]:
    m.pipe([(*v,z-h)for v in ngon(*p,r,18)],.008,K,5,closed=True)
   for a in seq(0,tau,15)[:-1]:
    m.pipe([(*xyplus(p,a,r),z-h)for h,r in [(.65,.255),(.738,.226),(.817,.181),(.854,.11)]],.005,K,4)
   planted(m,(*p,z-.653),.256,R,index%3)
def planter(out,path,f,x,d,z,index):
 key='trough'+str(index%2)
 q=f.pos(x,d,z)
 m=make_instance(out,path,key,'Wrought trough  ·  trailing heather',q,f.angle)
 if m:
  with m:
   t=align(q[:2],f.angle).swap(m)
   t.block(-.616,.614,z+.027,z+.506,-.226,.227,'station_bark')
   for side in [-1,1]:
    for i in range(5):
     y=z+.063+i*.093
     t.block(-.616,.615,y,y+.086,.226*side-.013,.226*side+.013,'station_oak',.646+.168*sin(i+index))
    t.block(side*.606-.027,side*.606+.027,z+.01,z+.514,-.246,.246,'station_stain')
    for y in [-.234,.234]:
     t.block(side*.538-.028,side*.538+.028,z,z+.511,y-.021,y+.02,IRON)
   R=rng('window flowers',index)
   for i in range(4):
    planted(m,t.pos(-.462+.313*i,.017*R.uniform(-1,1),z+.476),.214,R,(i+index)%3,True)
