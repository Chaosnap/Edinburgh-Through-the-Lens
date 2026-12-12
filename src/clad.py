"""Upper infill, over the street-front turrets. Thin flashings, reveals,
formed trays, folded cloth, vents and outward balconies in metric geometry."""
from details import *
from shapely import get_parts
def rail(f,l,r,z,depth=.547,n=None,h=1.053):
 n=n or max(2,round((r-l)/1.176));ma='clad_patina'
 f.block(l-.024,r+.024,z-.129,z+.018,-.165,depth+.038,'clad_anthracite',.73)
 f.block(l-.026,r+.027,z-.036,z+.011,depth-.031,depth+.047,'clad_bead',.86)
 for g in (f.sub(l,r,depth),f.m.wall(f.at(l,.034),f.at(l,depth)),f.m.wall(f.at(r,depth),f.at(r,.034))):
  d=n if g.L>1.163 else 1
  for i in range(d):
   a=i*g.L/d+.006;b=(i+1)*g.L/d-.006
   g.panel(a,b,z+.046,z+h-.024,.003,'clad_laminate')
   for x in [a,b]:
    g.block(x-.005,x+.005,z+.031,z+h-.019,-.006,.01,'clad_edge')
    for v in [.093,.178]:
     g.rod((x+.044 if x==a else x-.044,-.026,z+v),(x+.044 if x==a else x-.044,.019,z+v),.018,'chrome',8)
  g.block(0,g.L,z+.011,z+.067,-.019,.019,'graphite')
  g.block(-.012,g.L+.011,z+h-.044,z+h,-.027,.024,'clad_bead')
  g.rod((0,0,z+h),(g.L,0,z+h),.018,'chrome',9)
def pleats(f,l,r,z,h,d,R,cloth='clad_sheer'):
 n=max(5,round((r-l)/.056));a=R.uniform(.0,tau)
 q=R.uniform(.017,.081)
 def piece(i,v):
  u=i/n;x=l+u*(r-l);t=1-v
  x+=q*(u-.5)*t*t
  e=.047*cos(a+i*1.829+.306*t)+.023*sin(3.164*i-1.126*t)
  return f.pos(x,d+e,h-(h-z)*t+.013*sin(a+.812*i)*t)
 for j in range(n):
  for v in [0,.39]:
   u=.39 if v==0 else 1.
   f.m.face([piece(j,v),piece(j+1,v),piece(j+1,u),piece(j,u)],cloth,R.uniform(.82,1.23))
def casings(f,l,r,z,h,count=2,style='sheer',R=None,tint=1):
 R=rng(f.a,'loft',l,r,z)if R is None else R
 ma='clad_bead';L=r-l
 d=-.179
 f.windowframe((l+r)/2,z,L,h-z,.072,d-.101,d+.033,'clad_anthracite')
 f.block(l-.054,r+.054,z-.052,z+.021,d-.133,.086,ma,.594)
 f.block(l-.065,r+.071,h-.036,h+.015,d-.101,.073,'clad_channel')
 # Each opening has a jamb return, rear wall, ceiling, floor and blinds.
 back=-R.uniform(1.276,1.819)
 f.block(l-.059,r+.046,z-.027,h+.015,back-.039,back,'room',R.uniform(.58,.992))
 for x in (l,r):f.block(x-.035,x+.035,z-.032,h+.021,back,d-.052,'blindroom',.729)
 for v in (z,h):f.block(l,r,v-.039,v+.036,back,d-.153,'shade',.456)
 for i in range(count):
  a=l+i*L/count;b=l+(i+1)*L/count
  if i:
   f.block(a-.042,a+.041,z,h,d-.052,d+.053,'clad_anthracite')
   f.block(a-.021,a+.021,z+.03,h-.042,d+.051,d+.063,ma,.57)
  f.windowframe((a+b)*.5,z+.052,b-a-.077,h-z-.094,.034,d-.052,d+.018,'clad_channel',.824)
  f.panel(a+.044,b-.044,z+.063,h-.056,d-.031+R.uniform(-.006,.007),'clad_window',tint*R.uniform(.802,1.01))
  if i==0 and h-z>1.557:
   f.rod((b-.089,-.267,z+.924),(b-.08,-.337,z+.924),.013,'chrome',8)
   f.rod((b-.082,-.331,z+.917),(b-.082,-.331,z+1.078),.019,'clad_bead',10)
  if style=='dark':continue
  if style in ('blind','warm'):
   low=R.uniform(.117,.661)if style=='blind'else R.uniform(.244,.51)
   y=h-low*(h-z)
   f.block(a+.031,b-.026,y,h,-.443,-.417,'netting',R.uniform(.477,1.031))
   f.rod((a+.041,-.411,y),(b-.044,-.411,y),.014,'clad_bead',9)
   for x in (a+.046,b-.046):f.rod((x,-.399,y-.123),(x,-.399,h-.062),.003,'linen',4)
  elif style=='louvres':
   for p in np.arange(z+.042,h-.017,.059):
    f.block(a+.016,b-.019,p,p+.046,-.484,-.433,'netting',.819+.109*cos(3.13*p))
  else:
   near=R.uniform(.004,.129);far=R.uniform(.03,.177)
   if style=='parted' and i==0:near=.55
   if style=='parted' and i==count-1:far=.38
   if style=='open' and not i%2:continue
   if style=='paired' and i==0:near=.553
   pleats(f,a+near*(b-a),b-far*(b-a),z+.039,h-.039,-.578,R)
   if R.random()<.43:pleats(f,a+.014,a+(b-a)*.173,z+.024,h-.063,-.731,R,'clad_wool')
  if style in ('warm','open') and i==0 and h-z>1.642:
   x=a+.5*(b-a);q=f.at(x,-1.03)
   f.m.cyl(q,z+1.54,h-.022,.006,'iron',5)
   f.m.cyl(q,z+1.326,z+1.539,.18,'curtainlit',15,r2=.122)
   f.m.ball((*q,z+1.367),.058,'amber',12,6)
def panels(f,z,h,openings=(),ma='clad_anthracite',spacing=.596,band=1.35,depth=.018,front=0.,tint=1.,seam=True):
 # Panels are clipped around each opening. Keep separate cappings, clips,
 # leading edges and pressed seams for glancing light on side returns.
 R=rng(f.a,f.b,z,'Folded trays')
 holes=unary_union([box(a,u,b,v)for a,b,u,v,*_ in openings])
 skin=box(0,z,f.L,h).difference(holes)
 f.poly(skin,front-.283,front-.018,'clad_channel',.739,.152)
 nz=max(1,round((h-z)/band));nx=max(1,round(f.L/spacing))
 for i in range(nx):
  a=i*f.L/nx;b=(i+1)*f.L/nx
  t=R.uniform(.883,1.102)
  for k in range(nz):
   lo=z+k*(h-z)/nz;hi=z+(k+1)*(h-z)/nz
   p=box(a+.0041,lo+.0041,b-.0021,hi-.0065)
   p=p.difference(holes)
   if not p.is_empty:
    f.poly(p,front-.024,front+R.uniform(.0,.0031),ma,t*R.uniform(.958,1.057)*tint,R.uniform(.137,.324))
  if seam:
   for part in get_parts(LineString([(a,z),(a,h)]).difference(holes)):
    if part.geom_type!='LineString'or part.length<.024:continue
    p,q=part.bounds[1],part.bounds[3]
    f.block(a-.009,a+.012,p,q,front-.004,front+depth,ma,t*.726,.166)
    f.block(a-.008,a+.012,p,q,front+depth-.003,front+depth+.003,ma,t*1.216,.113)
 f.band(h-.061,.079,front+.07,ma,-.03,f.L+.017,front-.28)
 f.band(h-.013,.023,front+.08,'clad_bead',-.023,f.L+.023,front-.047,.75)
 for a,b,u,v,n,style in openings:
  casings(f.sub(0,f.L,front),a,b,u,v,n,style,R)
def evidence(f,x,y,w=.212):
 # A small flood-light junction plate and shadowed vents in the zinc.
 f.block(x-w*.5,x+w*.5,y-w*.544,y+w*.581,.009,.058,'clad_bead')
 f.block(x-w*.466,x+w*.466,y-w*.506,y+w*.536,.054,.064,'clad_channel')
 for z in seq(y-w*.442,y+w*.365,6):
  f.block(x-w*.424,x+w*.424,z,z+.017,.058,.082,'clad_anthracite')
def rox_wing(f,base=88.89):
 L=f.L
 panels(f,base,96.421,[
  (.127,3.248,89.128,91.114,2,'paired'),
  (.126,3.254,91.594,93.805,2,'parted'),
  (4.956,5.836,89.542,90.677,1,'louvres'),
  (4.965,5.858,92.683,93.602,1,'blind'),
  (.153,.789,94.563,95.33,1,'louvres'),
  (1.162,2.109,94.539,95.978,1,'dark'),
  (2.265,3.408,94.537,95.979,1,'dark')],spacing=.583,band=1.732,depth=.017,front=.047)
 for i,z in enumerate((89.117,91.588)):
  rail(f,.135,3.25,z,.488 if not i else .527,n=3,h=.926 if not i else .961)
  if i:
   f.block(2.61,3.036,z+.245,z+.503,.007,.358,'clad_wool')
   f.rod((2.557,.336,z+.496),(3.075,.336,z+.496),.023,'chrome',8)
 for x,y in [(3.732,91.235),(6.634,95.186)]:evidence(f,x,y)
 for k in range(2):
  f.rod((.941,.036,94.37+k*.075),(.941,.146,94.396+k*.074),.022,'pewter',8)
 f.block(-.041,L+.056,96.373,96.424,-4.078,.15,'clad_anthracite')
 f.block(.755,L-.109,96.383,97.232,-5.986,-1.071,'clad_anthracite')
 aft=f.sub(.767,L-.126,-1.042);panels(aft,96.413,97.378,spacing=.581,band=1.835,depth=.014)
 f.block(.734,L-.113,97.218,97.361,-6.032,-1.036,'clad_anthracite')
 f.block(.177,L-.139,88.723,88.861,-.066,.193,'clad_channel')
def rox_connect(f):
 L=f.L
 panels(f,93.331,96.411,[(.115,L-.112,93.467,95.666,5,'paired')],spacing=1.097,band=1.52,front=.024)
 rail(f,.037,L-.058,93.41,.613,4,.968)
 rail(f,-.036,L+.051,88.407,.809,4,.93)
 f.block(.022,.092,88.283,96.475,-.171,.084,'clad_channel')
 f.block(L-.093,L-.015,88.271,96.482,-.144,.158,'clad_russet')
 f.block(-.042,L+.047,96.315,96.411,-4.122,.133,'clad_anthracite')
def recesses(f):
 for x in (.188,.891,2.811,5.396,6.362):
  f.rod((x,.018,88.216),(x,.102,88.216),.073,'clad_channel',9)
  f.rod((x,.103,88.216),(x,.116,88.216),.047,'black',9)
 for x in (3.893,4.081):
  f.rod((x,.074,87.611),(x,.074,88.872),.026,'rust',9,.58)
  for y in (87.734,88.741):f.rod((x,-.01,y),(x,.132,y),.028,'clad_bead',10)
def rose(x,z,ma,v,d,r):
 if z<84.2:return ma,v,d
 if z>87.87:return 'honey',v*.901,d*.778
 k=r.uniform(.171,.537)+.164*sin(x*1.39+z*.889)
 if x>1.8 and x<5.378 and z>86.221:k+=.352
 if z<85.553:k+=.117
 return 'ashpit',v*.916,k
def darkbay(x,z,ma,v,d,r):
 if z<87.846:return ma,v,d
 return 'ashpit',v*.875,r.uniform(.323,.806)

def top_view(f):
 # Pale new finish above the older lift shaft on the north return.
 l,r=3.01,4.455
 p=box(0,81.352,f.L,86.316)
 holes=[box(l,85.134,r,86.316)]
 g=p.difference(unary_union(holes))
 f.poly(g,-.317,.012,'clad_pale')
 casings(f,l,r,85.137,86.311,2,'parted')
 for x in (2.02,6.713):
  f.rod((x,.067,81.294),(x,.067,86.311),.053,'graphite',10)
  for z in seq(81.448,86.167,4):f.rod((x,-.036,z),(x,.117,z),.079,'clad_channel',8)
def copper(f):
 # Orange copper oriel, balconied return and full-depth perimeter joint.
 L=f.L
 glass=[(.241,2.561,87.876,90.022,2,'open'),(2.891,4.318,86.497,87.264,2,'parted'),(6.185,11.289,87.834,90.003,4,'open')]
 panels(f,86.231,91.275,glass,spacing=.669,band=1.657,depth=.017)
 for a,b,n in [(.154,2.799,2),(6.021,11.583,4)]:
  rail(f,a,b,87.759,.763,n,.998)
  g=f.sub(a-.093,b+.091,.777)
  g.block(.0,g.L,89.972,90.118,-.924,.047,'clad_channel')
  panels(g,90.054,91.288,spacing=.764,band=1.429)
  for v in [f.m.wall(g.at(0,-.793),g.at(0)),f.m.wall(g.at(g.L),g.at(g.L,-.793))]:
   panels(v,90.037,91.277,spacing=.411,band=1.266)
 h=f.sub(2.712,6.026,.887)
 panels(h,87.497,91.681,[(2.014,2.704,88.114,90.437,1,'paired')],'clad_russet',.535,1.357,.011,.04,1.057,False)
 h.block(1.932,2.778,88.009,88.134,-.117,.151,'clad_bead')
 for a,b in [(h.at(0,-.914),h.at(0,.036)),(h.at(h.L,.036),h.at(h.L,-.93))]:
  g=f.m.wall(a,b);panels(g,87.497,91.666,[],'clad_russet',.456,1.371,.018,0,.967,False)
 h.block(-.016,h.L+.018,87.393,87.515,-.911,.064,'clad_russet')
 h.block(-.029,h.L+.036,91.634,91.757,-.933,.084,'clad_russet')
 h.block(-.038,h.L+.028,87.447,87.476,-.914,.118,'clad_bead',.68)
 for x in [1.82,2.89]:h.rod((x,.033,88.101),(x,.126,88.101),.013,'chrome',8)
 # Terrace has a folded bench, a planter, a drain and powder-coated corner posts.
 for x in [6.591,8.851]:
  f.block(x-.046,x+.044,87.791,90.006,.613,.653,'clad_channel')
 for x in (7.343,8.396):
  for d in (.176,.539):f.rod((x,d,87.787),(x,d,88.211),.021,'clad_bead',7)
 for k in range(6):
  d=.129+.0731*k
  f.block(7.243,8.467,88.21,88.266,d,d+.067,'umber',.784)
 f.block(10.257,11.059,87.801,88.098,.145,.48,'clad_bead')
 f.block(10.225,11.083,88.074,88.109,.119,.503,'clad_channel')
 # Recessed duct at roof level.
 f.block(3.093,6.841,91.263,91.914,-5.027,-1.675,'clad_bead')
 for i in range(8):f.block(4.78,6.773,91.435+i*.044,91.447+i*.044,-1.709,-1.666,'clad_channel')
def folded_roof(r):
 # Two lapped lean-to pitches in the setback between the retained walls.
 # The edge flashing remains in silhouette over the rust-coloured box.
 f=r.wall((16.61,244.177),(27.867,244.376));L=f.L
 profile=[(0,90.218),(L,90.218),(L,92.723),(4.068,95.935),(0,93.307)]
 small=box(5.383,91.447,6.993,93.425)
 f.poly(Polygon(profile).difference(small),-.366,.057,'clad_anthracite',.952)
 casings(f,5.383,6.993,91.447,93.425,2,'parted')
 f.block(5.231,7.071,91.31,91.439,-.099,.296,'clad_bead')
 for x,y in [(0,93.307),(L,92.723)]:
  f.beam((x,y),(4.068,95.935),-.39,.187,.089,'clad_channel')
  a=(4.068,95.913);b=(x,y-.022)
  n=max(3,round(dist(a,b)/.603))
  for j in range(n):
   p=lerp(a,b,j/n);q=lerp(a,b,(j+1)/n)
   r.face([f.pos(p[0],.082,p[1]),f.pos(q[0],.082,q[1]),f.pos(q[0],-9.721,q[1]),f.pos(p[0],-9.721,p[1])][::1 if x==L else -1],'clad_lead',1+.106*cos(j*3.214))
   f.rod((p[0],.071,p[1]),(p[0],-9.732,p[1]),.021,'zinc',6)
  f.block(x-.093,x+.087,90.304,y,-9.741,.019,'clad_anthracite')
 g=f.sub(0,L,-9.634)
 g.extrusion(profile,-.116,.017,'clad_anthracite')
 f.beam((.04,90.277),(6.106,93.384),.145,.202,.091,'clad_bead')
 f.beam((6.106,93.384),(10.985,91.274),.146,.2,.093,'clad_bead')
 for x in (1.414,3.269):evidence(f,x,92.593,.304)
