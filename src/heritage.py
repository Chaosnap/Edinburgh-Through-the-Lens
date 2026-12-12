"""Warriston’s Close / ashlar, pinning rubble, re-pointed heads and old sash details."""
from craft import *
from stone import *
from riven import roughcast
from joinery import *
def coal(x,z,ma,v,d,r):
 # Rebuilt stairs and dormer copings shelter several courses either side of
 # the roof pitch. Ferruginous blocks are dispersed through the rough face.
 patina=r.uniform(.029,.161)
 if r.random()<.13:patina+=r.uniform(.063,.286)
 return 'honey',v*r.uniform(.873,1.148),d*.56+patina
def repair(x,z,ma,v,d,r):
 # The cornice divides the irregular rubble from fine ashlar. Several
 # bays show replacement stone among blackened older stretchers.
 s=.18*sin(.92*x+.63*z)+.165*sin(.866*x-1.37*z)
 band=.138*max(0,min(1,(86.946-z)/1.48))+.231*max(0,min(1,(z-88.35)/.59))
 k=max(0,min(.779,r.gauss(.486,.104)+s*.71+band*.486))
 if r.random()<.107:k=r.uniform(.064,.264)
 if z<80.747:k=r.uniform(.21,.69)
 return 'ashpit',v*r.uniform(.906,1.078),d*.54+k
def crown(f,g,L,top,eave,count):
 R=rng('Crown north')
 for sign in (-1,1):
  for i in range(count):
   l=L*.5+sign*L*.5*(1-i/count)
   u=L*.5+sign*L*.5*(1-(i+1)/count)
   ht=eave+(top-eave)*(i+1)/count
   a=min(l,u);b=max(l,u)
   depth=R.uniform(.037,.086)
   g.block(a-.003,b-.002,ht-.155,ht+.071,-.484,depth,'smoked',R.uniform(.621,1.042),.544)
   g.block(a-.007,b+.008,ht+.066,ht+.122,-.493,depth+.031,'smoked',R.uniform(.576,.897),.713)
   g.block(a+.008,b-.006,ht-.289,ht-.157,-.338,depth-.033,'coal',.882,.57)
   if R.random()<.527:
    g.block(a,b,ht+.119,ht+.139,-.444,depth-.048,'lichen',.394,.544)
def early(f,t,holes,skin,pipes,top,L):
 datum=89.163
 lower=box(0,69.605,L,datum)
 upper=skin.difference(lower)
 coursing(f,69.605,datum,holes,'ashpit','ashlar',1.15,baseZ=72.689,pipes=pipes,sills=[81.627,85.323,89.096],exposure=.972,rich=2,skin=lower,dye=repair,mortar='grime')
 roughcast(f,datum,top,holes,'honey',1.189,baseZ=87.351,pipes=pipes,sills=[89.128,92.45],exposure=.513,rich=2,skin=upper,course=.135,dye=coal,mortar='pinning')
 mould(t,-.071,L+.047,datum-.168,.725,'smoked',.012,'string',.958,.361)
 mould(t,0,L,80.638,.51,'smoked',.04,'drip',.94,.215)
 # Local stepped quoins bond the rough front to the retained east wall.
 R=rng('Part-rebuilt quoins')
 for i in range(14):
  z=datum+.166+i*.396
  for l,u in [(.015,.402+.277*(i%2)),(L-.372-.282*((i+1)%2),L-.016)]:
   t.block(l,u,z,z+.384,-.148,.054,'honey',R.uniform(.714,1.311),R.uniform(.061,.36))
def crowns(f,v):
 # An old relieving arch remains over the first row of tall lights, with
 # radial joints and a short sloping pair of stones that carry the lintel.
 x,z,w=v.x,v.z+v.h+.242,v.w
 for k in range(9):
  a=pi*(k+.016)/9;b=pi*(k+.984)/9
  pts=[]
  for u,rx,rz in [(a,w*.469,.126),(b,w*.469,.126),(b,w*.676,.502),(a,w*.676,.502)]:
   pts.append((x+cos(u)*rx,z+sin(u)*rz))
  f.extrusion(pts,-.028,.13 if k==4 else .104,'smoked',.978+.195*cos(13.62*k),.421)
 f.tube(arc(x,z,w*.649,21,rz=.482),.115,.022,'coal',7)
def lights(f,t,v,i,chamber=0):
 # The white centre stile and deep sill catch light from the sky. Several
 # windows retain fine glazing bars and linen rollers behind the outer sash.
 R=rng('crowstep glass',i,chamber)
 l=v.x-.5*v.w;r=v.x+.5*v.w;z=v.z;top=z+v.h
 if chamber==3:crowns(t,v)
 for side,u in [(-1,l),(1,r)]:
  t.block(u-.029,u+.029,z+.009,top-.018,-.131,-.021,'whiting',R.uniform(1.18,1.42))
  if chamber in (2,3):
   for j in range(5):
    a=z+j*v.h/5
    b=a+v.h/5
    x=u+side*R.uniform(.119,.243)
    t.block(min(u,x),max(u,x),a+.003,b-.004,-.041,.098,'ashpit',R.uniform(.761,1.146),R.uniform(.117,.826))
  else:
   t.block(u-.052,u+.052,z-.018,top+.036,-.18,.074,'whiting',1.05)
 t.block(l-.107,r+.107,z-.084,z+.007,-.122,.218,'whitewood'if chamber<4 else 'lime',1.12)
 t.block(l-.121,r+.124,z-.143,z-.089,-.099,.194,'coal',.828,.316)
 # Pulley boxes, centre catch and a slender brass sash lift.
 mid=z+v.h*.5
 for u in [l+.078,r-.078]:
  t.block(u-.008,u+.008,mid+.056,top-.049,-.033,-.017,'whiting')
 t.block(v.x-.063,v.x+.062,mid+.007,mid+.052,-.083,-.035,'brass')
 if chamber==3:
  lo=z+v.h*(.524 if i!=2 else .271)
  t.block(l+.028,r-.028,lo,top-.031,-.349,-.322,'netting',.766 if i==1 else .589)
  t.rod((l+.028,-.316,lo),(r-.029,-.316,lo),.011,'whitewood',6)
 if chamber>=4:
  a=(z+.175 if i==0 else z+v.h*.832 if i==1 else z+.078) if chamber==4 else (z+.376 if i!=2 else z+.693)
  t.block(l+.026,r-.026,a,top-.015,-.333,-.296,'netting',.74 if i==2 else .98)
  t.block(l+.024,r-.024,a-.021,a+.012,-.308,-.267,'whitewood')
 if chamber==2 and i in [0,1]:
  pos=t.at(v.x+.164,-.689)
  t.m.lathe(pos,[(z+v.h*.56,.154),(z+v.h*.57,.163),(z+v.h*.615,.054),(z+v.h*.632,.06)],'pearl',12)
  t.m.ball((*pos,z+v.h*.55),.057,'lantern',10,6)
  t.m.cyl(pos,z+v.h*.624,top-.018,.006,'rail',6)
