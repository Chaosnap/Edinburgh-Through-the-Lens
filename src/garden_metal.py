"""Garden furniture. Reuse the bridge castings and preserve open passage."""
from garden_ground import *
from earthworks import track
from bridge_gardens import PAINT,IRON,CAP,BARE,seat,gateway,post,marker,level,limits
from bridge_structure import panel_section,segment

def sentry(m,p,z,h,t,is_short):
 points=[(z,.012),(h-.11,.011),(h-.09,.022),(h-.01,.003)]if is_short else [(z,.0153),(h-.142,.0153),(h-.112,.028),(h-.093,.027),(h-.013,.003)]
 m.lathe(p,points,IRON if is_short else PAINT,4,t,.264,phase=pi*.25,caps=False)

def perimeter(out,path):
 north=ways[88735461][0][::-1]
 north=north[north.index((31.349,-19.769)):north.index((151.107,-13.856))+1]
 south=[(24.709,180.408),(28.37,181.718),(32.468,182.257),(41.256,183.032),(104.548,188.509)]
 token='Park / urn'
 counter=0
 R=rng('Princes south fence')
 for coords,n in [(north,'Princes Street'),(south,'Market Street')]:
  with out.begin(path,n+'  ·  return in cut stone and iron',OSM='88735461' if n=='Princes Street'else'88735465')as m:
   for p,q in zip(coords,coords[1:]):
    if n=='Princes Street' and (40.<p[0]<45.1 or 107.5<p[0]<112.7):continue
    bays=max(1,round(dist(p,q)/2.501))
    for i in range(bays):
     l=lerp(p,q,i/bays);r=lerp(p,q,(i+1)/bays)
     f=m.wall(l,r)
     a,b=level(l),level(r)
     if i or (l!=coords[0] or n=='Market Street')and l[0]not in [45.61,112.738]:
      counter+=1
      name=f'Cast finial  ·  {counter:02d}'
      if counter==1:
       with out.begin(path,name,origin=(*l,a),prototype=token)as postmesh:post(postmesh,l,a)
      else:out.repeat(path,name,token,(*l,a))
     def h(u):return a+(b-a)*u/f.L
     panel_section(f,-.012,f.L+.012,a,b,[(-.122,-.38),(.122,-.38),(.122,.151),(-.122,.151)],'garden_hollow',.736,.552)
     for j in range(2):
      lo=f.L*j*.5+.004;hi=f.L*(j+1)*.5-.004
      panel_section(f,lo,hi,h(lo),h(hi),[(-.134,-.351),(.134,-.351),(.137,.147),(.123,.168),(-.123,.168),(-.136,.148)],'garden_border',R.uniform(.64,.962),R.uniform(.275,.62))
     for t in [.421,1.402]:segment(f,-.018,f.L+.018,a+t-.014,b+t-.014,.032,-.024,.024,IRON,.871,.289)
     bars=max(3,round(f.L/.179))
     for k in range(bars):
      u=f.L*k/bars
      if k:sentry(m,f.at(u),h(u)+.156,h(u)+1.631,R.uniform(.674,1.071),False)
      v=u+.5*f.L/bars
      sentry(m,f.at(v),h(v)+.159,h(v)+.607,R.uniform(.666,1.004),True)
  p=coords[-1];out.repeat(path,n+'  ·  corner urn',token,(*p,level(p)))
 for title,a,b in [('Livingstone gate',(40.531,-20.052),(45.61,-19.861)),('West gate',(107.738,-15.646),(112.738,-15.434))]:
  gateway(out,path,title,a,b,-1)
 marker(out,path,(38.865,-20.163),.065)

def guard(out,path):
 # Low two-rail guard on the valley side of the long walk below Scott.
 with out.begin(path,'Lower allée  ·  rolled rails and cast standards')as m:
  p0=None;h0=None
  for x in seq(22.231,147.194,52):
   y=float(np.interp(x,*np.asarray(MIDDLE.coords)[::-1].T))
   p=x,y+2.189
   z=finish(x,y+2.069)
   m.lathe(p,[(z+h,r)for h,r in [(-.531,.051),(.013,.048),(.069,.047),(.087,.035),(.144,.03),(.784,.023),(.825,.035),(.842,.038),(.855,.026),(.877,.029),(.891,.034),(.908,.018),(.913,.002)]],IRON,6,.912,.284)
   if p0:
    for v in (.342,.812):m.rod((*p0,h0+v),(*p,z+v),.021 if v>.6 else .015,PAINT,7,.912,.318,cap=False)
   p0=p;h0=z

def edging(out,path):
 R=rng('Garden channels')
 rail_margin=STEPS.buffer(.054)
 usable=unify(NORTH,SOUTH).buffer(-.116)
 prepare(rail_margin);prepare(usable)
 with out.begin(path,'Sandstone edgings  ·  separate worn stones')as m:
  for ring in get_parts(WALKS.boundary):
   line=ring.simplify(.017).segmentize(1.291)
   for p,q in zip(line.coords,list(line.coords)[1:]):
    if dist(p,q)<.042:continue
    x,y=lerp(p,q,.5);point=Point(x,y)
    if not usable.contains(point)or rail_margin.contains(point)or abs(offset(x,y))<.304 and x>20.86:continue
    if x>117. and y>39.:continue
    if x<13.91 and y<5.11 or x<15.433 and 169.<y<174.:continue
    f=m.wall(p,q)
    u=finish(*p);v=finish(*q)
    if FLAGS.contains(point):
     u=walk(*p)+.008;v=walk(*q)+.008
    deep=max(.241,u-lawn(*p)+.121,v-lawn(*q)+.121)
    amount=.035 if y<4.883 else .024
    w=.087 if y<7. or x<25. else .059
    top=amount+R.uniform(-.004,.003)
    shape=[(-w,-deep),(w,-deep),(w,top-.016),(w-.013,top),(-w+.013,top),(-w,top-.016)]
    panel_section(f,.002,f.L-.002,u,v,shape,'garden_border',R.uniform(.669,1.091),R.uniform(.178,.586))
 # A flush stone strip follows the hinges where each public path meets
 # the flagged pavement. The garden gate leaves remain fully open.
 with out.begin(path,'Gate thresholds  ·  riven slabs')as m:
  for left,right in limits():
   f=m.wall(left[-1],right[0])
   for j in range(6):
    a=j*f.L/6+.002;b=(j+1)*f.L/6-.002
    u=level(f.at(a));v=level(f.at(b))
    # North +d points into the garden, south -d points inwards.
    s=1 if left[-1][1]<30. else -1
    shape=[(-.171,-.167),(.171,-.167),(.171,.028+s*.018),(-.171,.028-s*.018)]
    panel_section(f,a,b,u,v,shape,'garden_border',R.uniform(.881,1.196),.223)

def seats(out,path):
 token='Garden / bench'
 for i,p in enumerate([(74.015,2.682),(77.368,2.689),(48.04,1.493),(51.222,1.574),(88.42,3.038),(136.084,6.123),(139.16,5.66),(143.976,6.),(146.71,6.167),(30.62,.178),(33.87,.285)]):
  z=walk(*p)if FLAGS.contains(Point(p))else finish(*p)
  name=f'Valley bench  ·  {i+1:02d}'
  if i:out.repeat(path,name,token,(*p,z))
  else:
   with out.begin(path,name,origin=(*p,z),prototype=token)as m:seat(m,p,A+pi,z)

def metal(out,root):
 path=out.group(root+' / Park furniture','Urn-finial railings, hinged gate leaves, seats overlooking the railway, and separate stone verges.')
 perimeter(out,path);guard(out,path);edging(out,path);seats(out,path)
