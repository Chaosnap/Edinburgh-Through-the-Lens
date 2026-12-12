"""The two crossing islands, Belisha lamps and enamel signage."""
from craft import *
from earthworks import grade,walk
from bridge_rail import rounded
from shapely import affinity
from shapely.ops import unary_union
BLACK='bridge_charcoal';WHITE='bridge_signwhite';AL='bridge_dingy';DARK='bridge_iron'
def tube(m,p,z,h,r,ma=AL,base=.067,n=12):
 m.cyl(p,z-.212,z+h,r,ma,n)
 m.cyl(p,z+h,z+h+.023,r+.003,'bridge_lead',n,r2=.72*r)
 m.cyl(p,z-.006,z+.027,r*1.6,DARK,n,r2=1.23*r)
 if base>0:m.cyl(p,z+.021,z+base,r*1.25,ma,n,r2=r*1.01)
def disc(f,x,z,d,r,ma,h=.006,n=36):
 f.rod((x,d-h,z),(x,d,z),r,ma,n)
def fix(f,x,z,w,r=.043):
 # Double stainless-steel bands and channel rails, visible on the back of a sign.
 f.block(x-w*.5,x+w*.5,z-.033,z+.036,r+.004,r+.048,AL)
 for s in [1,-1]:
  f.block(x-w*.5,x+w*.5,z+.023*s-.005,z+.023*s+.005,r-.002,r+.021,'bridge_chrome')
  u=x+s*.062
  f.block(u-.013,u+.013,z-.027,z+.03,-.013,r+.016,'bridge_dingy')
  f.rod((u,-.023,z),(u,.048,z),.009,'bridge_bolt',6)
 f.m.cyl(f.at(x),z-.022,z+.022,r+.006,'bridge_lead',12)
def restricted(m,pt,theta,z):
 f=m.wall(pt,xyplus(pt,theta,1))
 tube(m,pt,z,3.21,.04,AL,.207)
 h=z+2.953;r=.394
 for w in [-.169,.169]:fix(f,0,h+w,.583)
 disc(f,0,h,.117,r,'bridge_lead',.034)
 disc(f,0,h,.121,r-.006,WHITE)
 disc(f,0,h,.126,r-.032,'bridge_red')
 f.block(-.31,.31,h-.067,h+.071,.126,.129,WHITE)
 for u in [-.251,.251]:
  for v in [-.163,.163]:disc(f,u,h+v,.13,.007,'bridge_dingy',.004,6)
 # Perforated white strip around the skirt of the pole.
 for v in [.221,.279,.331]:m.cyl(pt,z+v,z+v+.01,.0415,BLACK,8)
def flash(m,p,z,h=3.49,dim=False):
 # The opal amber globe has a fluted spigot and a sheet-metal collar.
 m.lathe(p,[(z-.18,.137),(z+.031,.133),(z+.066,.116),(z+.084,.114),(z+.129,.095),(z+.292,.092),(z+.393,.084),(z+.412,.064),(z+.447,.056)],'bridge_pitch',16)
 for a in [0,pi/2,pi,pi*1.5]:
  m.cyl(xyplus(p,a+.643,.123),z+.024,z+.069,.011,AL,6)
 n=11
 m.cyl(p,z+.374,z+h-.11,.055,BLACK,12,r2=.048)
 for i,(a,b) in enumerate(zip(seq(.398,h-.269,n),seq(.398,h-.269,n)[1:])):
  if i%2==0:
   m.cyl(p,z+a,z+b,.056,WHITE,14)
 for v in [.36,.43,h-.477,h-.232]:
  m.cyl(p,z+v-.016,z+v+.016,.062,'bridge_pitch',14)
 m.lathe(p,[(z+h+k,r)for k,r in [(-.31,.049),(-.239,.068),(-.215,.073),(-.197,.093),(-.158,.101),(-.141,.089),(-.117,.083)]],BLACK,17)
 m.lathe(p,[(z+h+k,r)for k,r in [(-.168,.097),(-.146,.103),(-.141,.109),(-.137,.103)]],AL,18)
 ma='bridge_yellow' if dim else 'bridge_amber'
 m.ball((*p,z+h),.163,ma,24,13,rz=.166)
 # Two fine lens seams are modelled separately from the globe.
 for v in [-.013,.011]:m.cyl(p,z+h+v,z+h+v+.003,.164,ma,28,.849,.17)
 m.cyl(p,z+h+.162,z+h+.168,.034,BLACK,10)
 m.out.light(m.path,'Diffuse glow below beacon',(*p,z+h-.218),[1.,.371,.091],4.2 if dim else 7.2,.123)
def oval_points(start,end,r,steps=13):
 axis=atan2(end[1]-start[1],end[0]-start[0])
 for p,a in [(end,axis-pi/2),(start,axis+pi/2)]:
  for ang in seq(a,a+pi,steps):yield xyplus(p,ang,r)
def refuge(m,a,b,r=.724):
 R=rng('island',a)
 N=12
 def shape(d):return list(oval_points(a,b,d,N))
 def ff(d,h):return [(*p,grade(*p)+h)for p in shape(d)]
 G=Polygon(shape(r-.152))
 m.shell([ff(r-.016,-.092),ff(r,.061),ff(r-.003,.089),ff(r-.023,.116)],'bridge_sill',.865,.245,cap=False)
 # Granite edge built up in separate tapering quadrants.
 inner=shape(r-.163);outer=shape(r-.019)
 for i in range(len(outer)):
  e=(i+1)%len(outer)
  L=dist(outer[i],outer[e]);n=max(1,round(L/.778))
  for j in range(n):
   l=(j+.004)/n;h=(j+.996)/n
   g=Polygon([lerp(outer[i],outer[e],l),lerp(outer[i],outer[e],h),lerp(inner[i],inner[e],h),lerp(inner[i],inner[e],l)])
   m.solid(g,lambda x,y:grade(x,y)+.051,lambda x,y:grade(x,y)+.122,'bridge_sill',R.uniform(.787,1.189),.205)
 m.solid(G,lambda x,y:grade(x,y)-.028,lambda x,y:grade(x,y)+.117,'bridge_channel',.86,.264)
 u=a[0]-.722;v=a[1]-.774
 # Blister paving inset at the refuge nose.
 for i in range(7):
  for j in range(19):
   x=u+i*.261;y=v+j*.231
   rect0=box(x+.003,y+.003,x+.258,y+.228)
   patch=rect0.intersection(G.buffer(-.011))
   if patch.area<.001:continue
   m.solid(patch,lambda x,y:grade(x,y)+.107,lambda x,y:grade(x,y)+.124,'bridge_apron',R.uniform(.821,1.129),.22)
def keep_left(m,p,theta):
 x,y=p;z=grade(*p)+.122
 f=m.wall(p,xyplus(p,theta,1))
 # Cast rubber mounting flange bolted into the island.
 f.block(-.212,.212,z,z+.05,-.165,.169,BLACK)
 f.block(-.184,.184,z+.047,z+.091,-.149,.142,'bridge_pitch')
 for u in [-.163,.163]:
  for d in [-.113,.113]:m.cyl(f.at(u,d),z+.05,z+.079,.018,AL,6)
 shape=[(-.094,z+.054),(.096,z+.054),(.161,z+.178),(.183,z+.332),(.172,z+.646),(.151,z+.858),(.124,z+.891),(-.121,z+.891),(-.158,z+.854),(-.176,z+.637),(-.18,z+.344),(-.164,z+.181)]
 f.extrusion(shape,-.079,.094,'bridge_island')
 f.poly(rounded(0,z+.404,.31,.43,.03),.094,.102,'bridge_signyellow')
 for d in [.104]:
  disc(f,0,z+.712,d,.158,WHITE,.012,30)
  disc(f,0,z+.712,d+.006,.138,'bridge_signblue',.009,30)
  f.beam((.064,z+.776),(-.064,z+.648),d+.005,d+.012,.047,WHITE)
  f.extrusion([(-.09,z+.624),(.03,z+.641),(-.074,z+.745)],d+.005,d+.016,WHITE)
 rear=f.sub(0,-1,0)
 disc(rear,0,z+.712,.088,.154,'bridge_white',.014,30)
 disc(rear,0,z+.712,.093,.119,'bridge_signyellow',.008,30)
 for u in [-.084,.084]:
  for k in [.652,.777]:disc(rear,u,z+k,.097,.006,AL,.005,6)
 rear.poly(rounded(0,z+.407,.286,.312,.032),.078,.082,'bridge_signyellow')
 for d in [-.084,.115]:f.block(-.106,.106,z+.149,z+.219,d-.003,d+.002,WHITE)
 for z1 in [.288,.487]:
  f.rod((-.154,-.096,z+z1),(-.154,.10,z+z1),.008,AL,6)
  f.rod((.154,-.096,z+z1),(.154,.10,z+z1),.008,AL,6)
def mouth(out,path):
 group=out.group(path+' / Market Street','Three Belisha beacons, a split refuge and the mouth of Cockburn Street.')
 with out.begin(group,'Zebra  ·  granolithic refuges and chevrons')as m,out.begin(group,'Crossing  ·  amber globes and mounting hardware')as j,out.begin(group,'Cockburn Street  ·  entry restriction signs')as t:
  # Leave a pedestrian-width central slot between the two raised noses.
  refuge(m,(1.313,164.377),(1.731,167.523),.681)
  refuge(m,(1.68,172.468),(1.89,173.821),.637)
  keep_left(j,(1.303,164.546),-.167)
  keep_left(j,(1.886,173.896),pi-.071)
  for p,h in [((-5.562,172.683),3.526),((11.513,168.065),3.54)]:
   flash(j,p,walk(*p),h)
  p=(1.684,172.591)
  flash(j,p,grade(*p)+.124,3.648,True)
  for p,a in [((-3.109,192.663),-.049),((6.423,192.917),.078)]:
   restricted(t,p,a,walk(*p))
def main(out,path):mouth(out,path)
