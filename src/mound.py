"""The Mound and distant western skyline in metres. Run after tools/build.py prepare."""
import json
from craft import *
from geography import nd,buildings,levels,select,ds,dt
from scipy.ndimage import map_coordinates,gaussian_filter
grid=np.load(base/'survey/mound.npz')
ground=grid['terrain']
surface=grid['surface']
R=rng("The Mound")
def zxy(x,y,data=ground):
 return float(map_coordinates(data,[[y+110],[x-117]],order=1,mode='nearest')[0])
def land(o):
 # Tie the western garden slopes into The Mound and the rock of the castle.
 # Domain includes only rays which hit the source scene's cropped horizon.
 with o.begin('Banks','Castle Rock   /   west ridge and west gardens',smooth=True) as m:
  u=np.r_[np.arange(207,325,2),np.arange(325,515,5),np.arange(515,736,3)]
  v=np.r_[np.arange(-95,184,3),np.arange(184,386,2)]
  x,y=np.meshgrid(u,v)
  z=ground[y+110,x-117]-.37-np.maximum(0.,249-x)*.023
  m.v=list(zip(x.ravel(),y.ravel(),z.ravel()))
  n=len(u)
  for j in range(len(v)-1):
   for i in range(n-1):
    k=j*n+i;ma='whinstone' if z[j,i]>86 else 'turf'
    m.indices((k,k+1,k+n),ma,.75,.18)
    m.indices((k+n,k+1,k+n+1),ma,.75,.18)
 with o.begin('Banks','Upper walk   /   east gardens extension') as m:
  f=m.wall((151.,9.07),(228.22,12.42))
  for a in range(28):
   u=a*f.L/28;v=(a+1)*f.L/28
   z=65.015-(a/28)*.57
   f.block(u-.006,v+.006,z-2,z-.08,-.29,.23,'ashlar',.82,.3)
   f.block(u-.012,v+.012,z-.16,z+.06,-.36,.3,'dress',.72,.32)
   f.block(u-.01,u+.28,z+.024,z+.98,-.24,.18,'smoke',.62)
   f.block(u-.03,u+.31,z+.977,z+1.121,-.29,.21,'dress',.8)
   f.block(u,v,z+.832,z+.942,-.21,.15,'dressdark',.7)
   for r in np.arange(u+.41,v-.06,.313):m.cyl(f.at(r),z,z+.9,.068,'smoke',5,.71)
   f.block(u,v,z-.23,z,-7.81,.01,'gravel')
 # Existing winter trees copied as true mesh instances, anchored by OSM and LiDAR.
 tips=[]
 for i,((x,y),t) in nd.items():
  if t.get('natural')!='tree':continue
  if not(152<=x<=225 and -16<y<95 or 119<x<229 and 128<=y<189 or 321<x<534 and 23<y<196):continue
  z=zxy(x,y)
  if y<12:z=64.95-(x-151)*.007
  h=np.max(surface[round(y)+108:round(y)+113,round(x)-119:round(x)-114])-z
  h=max(7,min(h,24))
  if h<8. and y<12:h=R.uniform(10,15)
  tips.append((str(i),x,y,z-.53,float(h),h*R.uniform(.59,.92),R.random()*tau))
 for j in range(68):
  x=R.uniform(314,592)
  y=R.uniform(14,76) if j<24 else R.uniform(152,220)
  z=zxy(x,y)
  h=R.uniform(10,23)
  tips.append(('Grove '+str(j),x,y,z-2.1,h,h*R.uniform(.71,1),R.random()*tau))
 # Crowns seen above the dip between the porticos on the west edge of the Mound.
 for j,(x,y,top) in enumerate([(315,61,73),(313,67,74),(317,73,76),(319,80,76),(313,86,78)]):
  z=zxy(x,y)-.86
  tips.append(('Mound '+str(j),x,y,z,top-z,(top-z)*.76,1.718*j))
 (cache/'grove.json').write_text(json.dumps(tips,default=float),'utf8')
def wings(m,g,bot,top,ma,pitch=3.92,facade=True):
 tone=R.uniform(.69,.97)
 m.solid(g,bot-4.,top,ma,tone,.22)
 m.solid(g.buffer(.18,join_style='mitre'),top-.41,top+.112,'dressdark',tone,.23)
 h=R.uniform(1.17,2.53)
 m.solid(g.buffer(-.41,join_style='mitre'),top+.094,top+h-.582,'slate',tone)
 m.solid(g.buffer(-1.158,join_style='mitre'),top+h-.611,top+h,'slate',tone)
 if not facade:return
 ring=list(orient(g).exterior.coords)
 for a,b in zip(ring,ring[1:]):
  f=m.wall(a,b)
  if f.local((0,0))[1]<-10. or f.L<3:continue
  n=max(1,round(f.L/R.uniform(3.4,4.12)))
  if f.L>8:
   p=f.at(R.uniform(1,f.L-.9),-1.274);z=top+h+R.uniform(.782,2.865)
   m.xyzbox((*shift(p,(-.59,-.481)),top),(*shift(p,(.59,.481)),z),ma,tone,.25)
   m.xyzbox((*shift(p,(-.692,-.526)),z-.16),(*shift(p,(.692,.526)),z+.228),'smoke',tone)
   for dx in [-.304,.0,.304]:m.cyl((p[0]+dx,p[1]),z,z+R.uniform(.611,1.053),.135,'brick',6)
  for j in range(n):
   x=(j+.5)*f.L/n;w=min(.84,f.L/n*.26)
   for k,z in enumerate(np.arange(top-3.821,bot+.23,-pitch)):
    z=float(z)
    f.block(x-w,x+w,z,z+2.438,-.11,.077,'soot',.64,.17)
    f.panel(x-w+.11,x+w-.11,z+.115,z+2.294,.099,R.choice(['glass']*8+['warmroom','window','glazing']))
    f.block(x-w-.14,x+w+.14,z-.12,z+.076,-.12,.247,'dress',tone,.18)
    f.panel(x-w+.107,x+w-.107,z+1.126,z+1.232,.132,'smoke',.97,.17)
def turret(m,x,y,base,top,d,ma):
 f=m.wall((x-d*.5,y-d*.5),(x+d*.5,y-d*.5))
 f.block(0,d,base,top,-d,0,ma,.766,.27)
 for a in [top-4.8,top-.834,top-.138]:f.block(-.183,d+.183,a,a+.28,-d-.186,.186,'dressdark',.81,.13)
 for u in (0,d):
  for v in (0,d):
   m.cyl(f.at(u,-v),base+3,top+.481,.513,'dressdark',8,.917)
   m.cyl(f.at(u,-v),top+.48,top+4.186,.521,'aged',8,.741,r2=.044)
 for s in (f,m.wall(f.at(0,-d),f.at(0,0))):
  for x0 in np.linspace(1.21,d-1.21,3):
   for z in [top-4.32,top-11.7]:
    s.block(x0-.37,x0+.37,z,z+3.123,-.01,.071,'soot',.44)
    s.extrusion([(x0-.37,z+3.11),(x0+.37,z+3.11),(x0,z+3.71)],-.01,.08,'soot',.47)
def gallery(m,academy):
 # Physical columns and pediments define the two neoclassical profiles.
 if academy:
  f=m.wall((263.194,45.904),(265.57,-7.72));d=29.49;z=65.08
 else:
  f=m.wall((245.59,155.39),(249.38,74.98));d=26.067;z=66.286
 L=f.L
 f.block(-.41,L+.41,48,z+.327,-d-.468,1.84,'ashlar',.91)
 f.block(.1,L-.1,z,z+9.59,-d,.019,'courses',.987,.18)
 f.block(-.18,L+.18,z+9.47,z+10.293,-d-.222,.534,'dress',.967,.17)
 f.block(-.308,L+.308,z+10.153,z+10.651,-d-.34,.756,'dressdark',.968)
 f.block(-.131,L+.131,z+10.559,z+11.072,-d-.13,.526,'dress')
 f.block(.292,L-.292,z+10.92,z+11.288,-d+.182,.162,'slate')
 for v in [f,m.wall(f.at(L,0),f.at(L,-d)),m.wall(f.at(0,-d),f.at(0,0))]:
  ends=v.L<38;span=18.63 if ends else 12.8
  x=v.L*.5
  if academy and not ends:sites=(4,v.L-4)
  else:sites=(x,)
  for x0 in sites:
   width=7.01 if academy and not ends else span
   dep=6.078 if ends else 5.433 if not academy else 3.817
   a,b=x0-width/2,x0+width/2
   v.block(a-.353,b+.353,z-.029,z+.484,-.129,dep+.897,'dressdark')
   v.block(a-.172,b+.172,z+.483,z+.782,-.129,dep+.602,'dress')
   v.block(a,b,z+8.495,z+10.36,-.31,dep+.276,'buff',1.02,.11)
   v.block(a-.241,b+.24,z+10.294,z+10.731,-.21,dep+.49,'dress')
   h=z+10.728
   v.extrusion([(a-.18,h),(b+.18,h),(x0,h+width*.142)],-.014,dep+.311,'stone',.94,.17)
   v.extrusion([(a+1.18,h+.131),(b-1.18,h+.131),(x0,h+width*.142-.388)],dep+.123,dep+.364,'smoke',.873)
   for u in seq(a+.615,b-.615,max(2,round(width/2.555)-1)):
    v.block(u-.722,u+.722,z+8.024,z+8.544,dep-.712,dep+.718,'dress')
    m.lathe(v.at(u,dep),[(z+dh,r) for dh,r in [(.73,.635),(.874,.62),(1.,.547),(7.699,.474),(7.816,.538),(8.064,.631)]],'dress',10,.92,.13)
  if ends:continue
  for u in np.arange(1.531,v.L,3.452):
   v.block(u-.279,u+.279,z+.309,z+9.592,-.202,.426,'stone',.915,.23)
   if academy:v.block(u+.646,u+2.668,z+1.398,z+7.976,-.029,.082,'dressdark',.688,.3)
 for u in np.arange(3.112,L-6,9.057):
  f.block(u,u+6.282,z+11.012,z+12.611,-d+4,-4,'slate',1.086)
  f.block(u+.524,u+5.788,z+12.577,z+13.235,-d+5,-5,'glazing')
def district(o):
 for id,name in [(5182746,'National Gallery'),(5182745,'Royal Scottish Academy')]:
  with o.begin('Galleries',name,OSM=id) as m:gallery(m,id==5182745)
 with o.begin('Ridge','The Hub   /   spire and corner pinnacles',OSM=42997989) as m:
  wings(m,buildings[42997989][0].simplify(.51),90,111.6,'aged')
  turret(m,267.684,342.971,95,128.724,11.28,'smoke')
  m.cyl((267.684,342.971),128.5,132.38,5.611,'aged',8)
  m.cyl((267.684,342.971),132.38,164.86,5.668,'soot',8,.891,r2=.14)
  for a in np.arange(8)*pi/4:
   p=xyplus((267.684,342.971),a,5.68)
   m.cyl(p,127.3,133.65,.57,'dressdark',8)
   m.cyl(p,133.64,138.276,.61,'smoke',8,.8,r2=.06)
   m.rod((*p,132.41),(267.684,342.971,164.81),.294,'smoke',5,r2=.074)
 with o.begin('Ridge','New College   /   twin towers to the Mound',OSM=-306239) as m:
  wings(m,buildings[-306239][0].simplify(.753),79.8,98.114,'ashlar')
  for x in [264.2,274.511]:turret(m,x,238.829,82.069,114.96,6.513,'ashlar')
  turret(m,244.4,244.496,80,108.81,5.967,'aged')
  f=m.wall((246.558,235.63),(290.725,237.74))
  for u in seq(1.684,42.7,15):
   f.block(u-.236,u+.236,80.6,98.822,-.216,.511,'dressdark',.89)
   m.cyl(f.at(u,.21),98.61,101.596,.332,'smoke',6,r2=.035)
 with o.begin('Ridge','Princes Street to the west   /   Castlehill and Ramsay') as m:
  for i,(g,t) in select((152,-70,427,295),75).items():
   x,y=g.centroid.coords[0]
   if i in {5182746,5182745,-306239}:continue
   if not (x>184 and -71<y<-19 or 164<x<376 and 233<y<288):continue
   if g.geom_type!='Polygon':continue
   z=zxy(x,y);top=min(z+29,R.uniform(18,26)+z)if x>304 else max(z+9,min(z+30,levels(g,q=[59])[0]-2.1))
   wings(m,g.simplify(.726),z-.51,top,R.choice(['smoke','stone','ashlar','aged','buff']))
 with o.begin('Ridge','Castle Rock   /   Half Moon Battery and Crown Square') as m:
  # Principal masses measured from 0.5 m scanner returns, simplified from 650 m.
  for i,(x,y,u,v,z) in enumerate([(505,302,518,340,111.2),(525,263,560,286,119.4),(531,320,554,348,131.6),(550,334,575,369,142.31),(573,354,616,369,140.13),(598,330,620,353,139.77),(569,311,599,327,144.1),(573,263,598,292,131.46),(593,284,619,315,130.91),(642,285,667,344,134.7),(665,284,688,324,137.1),(602,225,646,248,119.16),(635,242,677,258,126.38)]):
   wings(m,box(x,y,u,v),z-17,z,'aged'if i%3 else 'smoke',4.95)
   m.xyzbox((x,y,83.71),(u,v,z-19),'whinstone',.69)
  for k in range(2):
   p=(562.51+k*5,349.887-k*3)
   m.cyl(p,139,146.18,2.1,'ashlar',8)
   m.cyl(p,146.176,153.58,2.35,'slate',8,r2=.23)
  m.cyl((553.6,313),95,133.21,19.44,'whinstone',22,.78,r2=17.416)
  m.cyl((553.6,313),132.934,134.21,17.914,'smoke',22,.781)
  for k in range(24):
   a=tau*k/24
   p,q=[xyplus((553.6,313),aa,17.392) for aa in (a,a+.159)]
   m.wall(p,q).block(0,2.7,134,135.17,-1,.452,'aged')
if __name__=='__main__':
 with File('mound') as o:
  land(o);district(o)
