"""Roof, fanlights and carved enrichments on Morham's north elevation."""
from carvings import *
from roofscape import *
def ash(x,z,ma,v,age,R):
 # Some stones stand out below the renewed sills. Smoke under the old projections.
 a=.076*(1+sin(.79*x+.728*z))+.087*max(0,cos(x*1.472-.376*z))
 if z>95.227:a+=.057
 if R.random()<.068:return 'hall_wash',v*R.uniform(.827,1.042),R.uniform(.011,.17)
 return 'hall_sand',v*R.uniform(.941,1.075),a+age
def panels(t,x,elevation,length):
 z=elevation
 # Three-band shims about the tripartite sash. These meet the segmental crown
 # and wrap the opening with alternating header and stretcher faces.
 for side in (-1,1):
  for k in range(7):
   u=x+side*(.917 if k%2 else .932);r=.136 if k%2 else .192
   low=z+length*k/7
   t.block(u-r,u+r,low+.011,low+length/7-.012,.018,.388 if k%2 else .429,'hall_sand',.998 if k%2 else .762,.193)
   b=x+1.987*side
   t.block(b-.138,b+.127,low+.011,low+length/7-.012,-.054,.184 if k%2 else .255,'hall_tarnish',1.188,.19)
  for a in [x+.769*side,x+1.849*side]:
   t.rod((a,.146,z+.06),(a,.146,z+length-.007),.029,'hall_wash',8,.831)
  t.block(x+side*1.466-.533,x+side*1.466+.535,z+length-.057,z+length+.173,-.021,.247,'hall_tarnish',1.116,.131)
 for k in range(13):
  a=pi*(k+.033)/13;b=pi*(k+.967)/13
  r=.937 if k%2 else 1.124
  if k==6:r=1.252
  ct=z+length+.051
  pts=[(x+u*cos(v),ct+.992*u*sin(v))for u,v in [(.732,a),(.732,b),(r,b),(r,a)]]
  t.extrusion(pts,.084,.291 if k%2 else .357,'hall_carving'if k%2 else 'hall_sand',1.194 if k%2 else .754,.134)
 t.tube(arc(x,z+length+.047,.709,23),.321,.038,'hall_cove',8)
 # Dark semicircular transom above the three lights with radial muntins.
 t.face(arcwindow(x,z+length-.023,1.408,z+length+.026,.705),-.044,'glass')
 for a in seq(.061,pi-.061,5):
  t.rod((x,-.034,z+length),(x+cos(a)*.688,-.021,z+length+.661*sin(a)),.014,'rail',6)
 for a,b in [(z+length-.162,z+length-.094),(z+length-.072,z+length+.035)]:
  t.block(x-.789,x+.793,a,b,-.079,.356,'hall_triglyph',.926,.264)
 for side in (-1,1):
  u=x+side*.643
  ivy(t,u,.329,z+length+1.075,.428,.409,'hall_carving',side,1.164)
def replace_panel(t,x,z):
 # Raised limestone tablet, double bead and inset field in the frieze.
 for v,off,d0,d1 in [(0,.107,.074,.147),(1,.071,.116,.172)]:
  t.windowframe(x,z-.019+v*.086,1.426-v*.19,1.093-v*.166,off,d0,d1,'hall_carving',1.041-.08*v,.123)
 t.block(x-.484,x+.483,z+.161,z+.945,-.021,.136,'hall_sand',1.126,.112)
 for side in [-1,1]:
  for e in [.178,.847]:
   t.rod((x+side*.458,.138,z+e),(x+side*.458,.157,z+e),.024,'brass',7)
def dais(f,t,x,piers):
 # Access landings between the balustrade and main roof. The large chimney
 # dressings are visible through gaps, as distinct masonry rather than one plane.
 L=f.L
 f.block(-.021,L+.012,101.338,101.516,-2.38,-.31,'lead',.722)
 R=rng('Town house attic')
 for l,u,base,top,depth in [(-.115,1.279,100.751,102.868,-.131),(2.116,3.503,101.234,103.154,-1.912),(L-3.363,L-2.106,101.354,103.081,-2.371),(L-1.352,L+.077,100.88,102.969,-.186)]:
  g=f.sub(l,u,depth)
  g.block(.0,g.L,base,top,-1.141,.157,'hall_cove',.837,.21)
  for a,b in zip(seq(base,top,4),seq(base,top,4)[1:]):
   g.block(-.053,g.L+.051,a+.009,b-.008,-1.198,.2,'hall_triglyph',R.uniform(.841,1.137),.298)
  g.block(-.126,g.L+.129,top-.113,top+.05,-1.255,.352,'hall_cove',.97,.313)
  g.block(-.072,g.L+.071,top+.047,top+.114,-1.19,.27,'hall_lichen',.881,.36)
  for y in (top-.423,top-.362):g.band(y,.029,.243,'hall_lichen',-.052,g.L+.056,-1.137,.896)
  if l>1 and l<L-2.115:
   g.block(.211,g.L-.212,top,top+.414,-1.021,.127,'hall_tarnish',1.275,.291)
   urn(f.m,g.at(g.L*.5,-.395),top+.417,.779,'hall_lichen')
 # The clockwork of the original pediment is obscured by a central plinth.
 f.block(x-1.22,x+1.212,101.476,103.362,-1.348,.199,'hall_tarnish',.812,.219)
 f.block(x-1.471,x+1.469,103.227,103.437,-1.46,.264,'hall_cove',.847,.176)
 f.block(x-1.357,x+1.356,103.412,103.514,-1.398,.246,'hall_lichen',.795,.297)
 # Moulded pediment and enriched drilled modillions behind projecting skews.
 for s in (-1,1):
  a=(x+2.948*s,101.389);b=(x,102.967)
  t.beam(a,b,.851,1.214,.116,'hall_tarnish',.798,.336)
  for index in range(10):
   u,z=lerp(a,b,(index+.54)/10)
   d=.126*(1 if s<0 else -1)
   t.beam((u+d,z-.186-.076),(u-d,z-.186+.076),.682,1.123,.141,'hall_carving',1.107,.153)
  t.beam((a[0],a[1]+.07),(b[0],b[1]+.07),.36,1.23,.083,'hall_lichen',.915,.246)
  for j in range(3):
   u=x+s*(1.269+j*.279)
   if j!=2:ivy(t,u,.839,101.512-.06*j,.289,.468-.114*j,'hall_tarnish',s)
 # The dark, drilled central boss and carved flower.
 t.rod((x,1.061,101.993),(x,1.13,101.993),.28,'hall_dark',22)
 t.tube(ngon(x,101.993,.224,27),1.142,.047,'hall_carving',9,closed=True)
 carved_roundel(t,x,1.157,101.993,.172,'hall_dark',10)
 # Cornice line below the baluster sockets. Cut stone under a lead weathering.
 for a,b in zip(seq(-.236,L+.236,14),seq(-.236,L+.236,14)[1:]):
  t.block(a+.006,b-.006,101.267,101.436,.154,.926,'hall_triglyph',R.uniform(.714,1.147),R.uniform(.114,.467))
 t.block(-.251,L+.255,101.422,101.534,-.429,.942,'hall_cove',.792,.347)
 t.block(-.249,L+.254,101.527,101.568,-.419,.954,'hall_lichen',.748,.362)
 tooth(t,-.224,L+.215,101.079,45,'hall_wash',.216,.21,.588,1)
 for u in piers:
  t.block(u-.429,u+.429,94.206,94.39,.219,.739,'hall_cove',.898,.317)
  t.block(u-.396,u+.398,94.383,94.467,.249,.741,'hall_triglyph',.982,.254)
def sootline(t,x,radius=.611):
 # Oeil-de-boeuf, six interlacing coats of banded ornament, watered cill.
 z=92.133
 p=t.sub(0,t.L,.028)
 p.tube(ngon(x,z,radius-.027,42),-.109,.043,'whiting',8,closed=True)
 for w in (-.321,.321):
  a=radius*sqrt(1-w*w)-.018
  p.rod((x+w*radius,-.087,z-a),(x+w*radius,-.086,z+a),.019,'whiting',6)
  p.rod((x-a,-.087,z+w*radius),(x+a,-.086,z+w*radius),.019,'whiting',6)
 for s in (-1,1):
  u=x+s*.847
  p.block(u-.172,u+.172,z-.784,z+.533,-.121,.084,'hall_cove',.943,.21)
  for i in range(5):
   a=z+.357-.213*i
   v=u+s*.047*cos(i*1.312)
   ivy(p,v,.168,a-.117,.192+.067*(i%2),.296,'hall_carving',s,.887,0)
   p.m.ball(p.pos(v,.238,a-.113),.071,'hall_tarnish',7,4,.877,.286,rz=.098)
  scroll(p,u,z+.657,.204,.232,'hall_cove',1,s,pi*.163)
  console(p,x+s*.461,.136,z-1.273,.276,.467,'hall_tarnish',0)
 p.block(x-.978,x+.971,z-.897,z-.753,-.181,.416,'hall_triglyph',.918,.242)
 p.block(x-1.023,x+1.013,z-.817,z-.742,-.196,.432,'hall_cove',.93,.328)
 mould(p,x-.991,x+.991,z-1.064,.825,'hall_carving',.259,'string')
 for a in (.169,.292,.525):
  p.block(x-a,x+a,z+.946-a*.317,z+1.164-a*.32,.028,.248,'hall_tarnish',1.071)
def parapet(f,balade):
 L=f.L;R=rng('paired high stacks')
 # Raised wall behind the visible parapet, bridged over the original roof light.
 f.block(-.826,7.158,100.78,108.678,-19.846,-18.975,'hall_mortar',.771,.286)
 h=f.sub(.486,5.84,-18.871)
 coursing(h,101.105,108.599,[],'hall_sand','ashlar',1.03,baseZ=100.462,rich=1,dye=ash,exposure=1.083,mortar='hall_mortar')
 f.block(-.847,7.183,108.411,108.748,-19.822,-18.673,'hall_carving',.858,.199)
 balade(f,.427,5.948,108.716,.823,'hall_cove',-19.162)
 for l in [-.826,7.158]:
  stack(f,l,-18.89,100.83,112.557,2.63,1.437,5,'hall_flue',1)
  for wall in (f.sub(l-1.315,l+1.312,-18.139),f.sub(l+1.311,l-1.315,-19.624),f.m.wall(f.at(l+1.309,-18.135),f.at(l+1.309,-19.619)),f.m.wall(f.at(l-1.309,-19.618),f.at(l-1.309,-18.135))):
   z=101.014
   for i in range(19):
    top=z+.423 if i<18 else 109.738
    n=2+i%2 if wall.L>1.875 else 1+i%2
    div=[0.]+[a+R.uniform(-.192,.174)for a in seq(0,wall.L,n)[1:-1]]+[wall.L]
    for a,b in zip(div,div[1:]):
     wall.block(a+.005,b-.004,z+.005,top-.008,-.045,.038,'hall_flue',R.uniform(.787,1.103),R.uniform(.071,.37))
    z=top
  for v in [108.578,109.514,110.399,111.643]:
   f.block(l-1.376,l+1.376,v,v+.083,-19.652,-18.032,'hall_tarnish',.841,.184)
  sgn=-1 if l<0 else 1
  p=f.sub(l-3.315 if sgn<0 else l+1.22,l-1.22 if sgn<0 else l+3.315,-18.338)
  A=(0,105.753);B=(p.L,105.753);C=(p.L if sgn<0 else 0,108.641)
  coursing(p,105.71,108.66,[],'hall_sand','ashlar',.983,baseZ=105.645,rich=1,skin=Polygon([A,B,C]),dye=ash,mortar='hall_mortar')
  p.beam(A if sgn<0 else B,C,-1.147,.124,.151,'hall_cove',.928,.254)
 # Two transverse stacks on the higher pitch. Pot bases and separate aprons
 # are built around the former chimney openings.
 for a,b,height,k in [(1.437,3.292,105.889,-2.014),(L-.394,L+.239,106.091,-6.285),(L-.47,L+.291,106.379,-15.182),(L-3.589,L-2.389,105.385,-9.676)]:
  z=101.329
  f.block(a,b,z,height,k-1.29,k,'hall_cove',.842,.266)
  n=round((height-z)/.395)
  for j in range(n):
   y=z+(height-z)*j/n
   f.block(a-.026,b+.035,y,y+(height-z)/n-.012,k-1.311,k+.045,'hall_triglyph',R.uniform(.653,1.087),R.uniform(.226,.422))
  for h,w in [(height-.31,.104),(height-.128,.187),(height+.025,.131)]:
   f.block(a-w,b+w,h,h+.142,k-1.339-w,k+w,'hall_cove',R.uniform(.69,1.102),.322)
  for j in range(3):
   u=f.at((a+b)/2,k-.17-.405*j)
   f.m.lathe(u,[(height+.152,.163),(height+.217,.147),(height+.29,.124),(height+.423,.098),(height+.451,.125),(height+.493,.12),(height+.493,.076),(height+.267,.071)],'hall_lichen',11,.856,.266)
  f.block(a-.146,b+.126,103.065,103.248,k-1.417,k+.139,'lead',.657)
