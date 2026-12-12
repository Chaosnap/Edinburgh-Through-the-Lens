"""Small returns just long enough for the sightlines down the two cross streets."""
from princes_lib import *
from shapely.geometry import MultiLineString
SIDE=[
 # OSM, indices on the parcel, bays, upper rows, top of shop, cornice, ridge, material
 (289077670,5,8,4,3,72.368,82.132,83.047,'render'),
 (84903655,3,6,3,4,72.603,86.813,88.657,'grey'),
 (289203053,0,4,6,4,73.183,88.976,91.503,'ashlar'),
 (289203051,12,14,4,6,74.189,97.681,98.623,'lime'),
 (289545765,2,0,3,5,72.409,91.624,94.614,'stone'),
 (289545763,6,3,3,5,72.839,92.461,94.661,'ashlar'),
 (289545760,18,11,7,5,73.716,91.855,94.446,'grey'),
 (289545759,7,5,16,5,73.833,96.374,97.749,'lime')]
PLATES=[(313578857,100.367),(434556933,98.744)]
def regular(f,n,rows,z,h,ma):
 R=rng('stAndrew',f.a)
 modern=ma=='lime'
 with Skin(f,-.019,f.L+.019,z-.191,h,ma,.961,.114 if modern else .201)as wall:
  for i,(s,k)in enumerate(pairs(seq(z,h,rows))):
   for a,b in pairs(seq(.292,f.L-.279,n)):
    w=min((b-a)*(.717 if modern else .589),2.47)
    lo=s+(.241 if modern else .579);hi=k-(.488 if modern else .543)
    wall.light((a+b)*.5,lo,hi,w,rows=1 if modern else 2,cols=2 if w>=2. or modern else 1,
         frame='anodised'if modern else 'sash',rim=.071,depth=.164,
         glass=R.choice(['stationglass','glazing','glass']) if modern else None,
         warm=.067,sill='grey'if not modern else False,detail=False)
   if i>0:
    f.block(-.049,f.L+.051,s-.104,s+.123,-.118,.168,'grey' if modern else 'dress',.981,.178)
  if modern:
   for x in seq(.294,f.L-.273,n):
    f.block(x-.102,x+.102,z,h,-.061,.162,'lime',.966,.13)
  else:
   for x in (.229,f.L-.216):
    f.block(x-.067,x+.067,z-.04,h,-.061,.122,'moulding',.934,.26)
    f.m.cyl(f.at(x,.157),z-.35,h-.245,.063,'zinc',6,.971,.119)
  band(f,z-.263,.022,'dress' if not modern else ma,.848,'belt')
  band(f,h-.396,.075,'dress' if not modern else ma,.991,'cornice',-.171,f.L+.177)
def shopreturn(f,k,z):
 signs={289077670:('McDonald’s','bottle'),84903655:('KFC','claret'),289203053:('TARTAN HOUSE','blackwood'),289545760:('TILES','bottle')}
 text,paint=signs.get(k,('','anodised' if k in [289545759,289203051] else 'bottle'))
 n=max(1,round(f.L/7.71))
 for i,(a,b)in enumerate(pairs(seq(0.,f.L,n))):
  base=walk(*f.at((a+b)*.5))
  display(f,a,b,base,z-.012,.017,text if i==0 else '',paint,'ivory',max(2,round((b-a)/2.184)),1)
  for x in [a+.14,b-.123]:f.block(x-.143,x+.126,base-.842,z,-.372,.189,'granite',.968,.258)
def meuse(f,h):
 regular(f,max(3,int(f.L/3.81)),5,72.916,h,'renderdark')
 for a,b in pairs(seq(0.,f.L,max(1,round(f.L/5.584)))):
  f.block(a,b,66.616,72.931,-.392,.014,'renderdark',.964,.24)
  f.block(a+.34,b-.34,66.478,71.923,.011,.057,'zinc',.931,.13)
  for z in seq(67.113,71.871,10):f.block(a+.351,b-.35,z,z+.041,.031,.085,'anodised')
def wing(out,path,entry):
 k,a,b,n,rows,z,h,ridge,ma=entry
 with out.begin(path,'Returns  ·  '+str(k),.004,OSM=str(k))as m:
  f=axis(m,k,a,b);fronts=[f]
  if k==289545759:
   g=axis(m,k,5,2);fronts.append(g);meuse(g,h-.944)
  if k==289545765:
   g=axis(m,k,5,4);fronts.append(g);meuse(g,h-.374)
  if k==289203051:
   g=axis(m,k,14,0);fronts.append(g);meuse(g,h-.47)
  body(m,k,64.038,h-.049,fronts,'renderdark'if ma!='lime'else 'grey',.924,.181,.392)
  regular(f,n,rows,z,h,ma)
  shopreturn(f,k,z)
  block=lot(k).buffer(-1.628 if ma=='lime'else -.881,join_style=2)
  m.solid(block,h-.214,ridge,'renderdark',.916,.199,top='lead')
  if ma=='lime':
   m.solid(block.buffer(-5.577,join_style=2),ridge-.035,ridge+1.394,'pewter',.918,.125,top='zinc')
   if k==289545759:
    f.block(4.545,18.197,96.072,100.235,-14.532,-7.664,'renderdark',.946,.214)
    f.block(4.391,18.338,100.093,100.429,-14.61,-7.511,'zinc')
  else:
   caproof(f,-.024,f.L-.017,.122,-8.766,h-.188,ridge+.108,2.784)
   for u in [.849,f.L-.841]:
    chimney(f,u,-5.479,h-.13,ridge+1.751,1.214,.873,3,'ashlar')
   if k==289203053:
    f.block(.389,5.518,h-.114,97.716,-19.862,-6.852,'grey',.894,.192)
    f.block(.618,5.063,97.531,99.317,-19.33,-7.386,'anodised')
def backplates(out,path):
 with out.begin(path,'Recessed plant floors  ·  Meuse Lane',.003)as m:
  for k,h in PLATES:
   if k==313578857:
    # Narrow footbridge over Meuse Lane. Retain a full open carriage clearance.
    p=lot(k).intersection(box(-24.,-143.,8.,-80.033))
    f=axis(m,k,5,13)
    m.solid(p,66.4,h-.804,'render',.935,.193,top='pewter')
    f.block(-.02,f.L,66.26,h-.761,-.378,.035,'renderdark',.919,.226)
    for x in centres(.152,f.L-.13,5):
     pane(f,x,94.885,h-1.313,1.667,.295,cols=2,rows=2,glass='stationglass',frame='anodised',detail=False)
    f.block(-.166,f.L+.139,h-.838,h-.546,-.382,.183,'zinc')
    m.solid(p.buffer(-1.82,join_style=2),h-.853,h+.165,'pewter',.905,.235,top='lead')
   else:
    p=lot(k)
    body(m,k,65.942,h,ma='grey',t=.899,w=.143)
    m.solid(p.buffer(-2.59,join_style=2),h-.028,h+1.274,'pewter',.919,.236,top='lead')
def vicinity():
 return unary_union([lot(i)for i in list(PLAN)+[q[0]for q in SIDE]+[k for k,h in PLATES]+[313576423]])
def rearY(x):
 return pavement.intersection(LineString([(x,-70.),(x,-35.)])).bounds[1]
def kerbY(x):
 # The local straight segments of the Princes Street kerb on either side of the bend.
 return -40.494+(x-77.)*(.03921 if x<80 else .03729)
def pavementZ(x,y):
 return grade(x,y)+(.137 if -18.64<x<33.94 and y>-49.37 else .108)
def throatZ(x,y):
 # A raised granite threshold carries people across the junction.
 v=y-kerbY(x)
 return grade(x,y)+.153*min(1.,max(0.,1.-v/1.581),max(0.,(v+9.427)/3.196))
def strip(m,line,width,ma,h=grade,thickness=.008):
 p=LineString(line).buffer(width*.5,cap_style=2)
 m.solid(p,lambda x,y:h(x,y)+.003,lambda x,y:h(x,y)+thickness,ma,.857,.097)
def streets(out,path):
 p=box(-108.35,-129.8,182.44,-31.55).difference(princes.buffer(13.994))
 p=p.difference(vicinity().buffer(-.685,join_style=2))
 d=LineString(ways[4084023][0]).buffer(5.647)
 d=d.union(LineString(ways[826996107][0]).buffer(5.647))
 flare=Polygon([(71.312,-49.732),(83.077,-49.307),(83.732,-45.328),(85.572,-42.136),(88.041,-39.388),
                (87.889,-37.751),(67.674,-38.579),(67.821,-40.423),(70.318,-43.099),(71.186,-45.392)])
 d=d.union(flare).intersection(box(64.,-129.815,91.,-34.18))
 # Retain a thin common seam at the upper edge of the existing footpath.
 approach=Polygon([(66.055,kerbY(66.055)+1.603),(78.,kerbY(78.)+1.603),(89.414,kerbY(89.414)+1.603),(92.,-143.),(63.,-143.)])
 d=d.intersection(approach)
 e=LineString(ways[4084024][0]).buffer(4.128).intersection(box(-70.,-129.82,-34.,-77.431))
 meuse=LineString([(69.795,-72.636),(16.326,-75.61),(-13.252,-76.915),(-50.749,-77.471)]).buffer(2.191)
 mud=e.union(meuse)
 shape=p.difference(mud.buffer(-.021)).difference(d.buffer(-.04))
 with out.begin(path,'Rejoined flagstones and pavement thresholds')as m:
  paving(m,shape,pavementZ,'flags',1.797,w=.129,side='kerb',depth=.469,t=.966)
  paving(m,mud,grade,'tarmac',1.571,w=.196,side='tar',depth=.385,t=.94)
  paving(m,d,throatZ,'tar',1.614,w=.157,side='tar',depth=.351,t=.943)
  stripe=box(66.,-49.179,86.,-44.741).intersection(d)
  paving(m,stripe,lambda x,y:throatZ(x,y)+.009,'setts',.891,w=.172,t=.929)
  for line in [((71.845,-49.821),(73.146,-88.393),(74.081,-123.823)),((82.53,-49.384),(83.928,-88.079),(84.928,-123.959))]:
   for a,b in pairs(line):
    for x,y in pairs(seq(0.,1.,max(1,round(dist(a,b)*.38)))):
     strip(m,[lerp(a,b,x),lerp(a,b,y)],.081,'doubleyellow',throatZ)
  for u in np.arange(71.436,77.16,1.224):
   for d1 in (-.257,.0):strip(m,[(u,kerbY(u)+d1-.462),(u+.611,kerbY(u+.611)+d1-.462)],.108,'roadpaint',throatZ)
  for u in np.arange(-54.36,-123.709,-6.):
   x=77.413-.03379*(u+54.36)
   strip(m,[(x,u),(x+.103,u-2.997)],.112,'roadpaint',throatZ)
 with out.begin(path,'Crossing posts and street plates',.004)as m:
  for x in [-62.244,-59.775,-57.719,-55.339,-49.646,-47.184,-44.76,-42.251]:
   y=-51.434+.0388*(x+53.);z=pavementZ(x,y)
   p=(x,y)
   m.lathe(p,[(z-.113,.124),(z+.125,.121),(z+.207,.087),(z+.76,.076),(z+.802,.108),(z+.913,.114),(z+.949,.055)],'rail',8,.972,.097)
   m.cyl(p,z+.666,z+.735,.084,'ivory',8)
  for x,y,heading,label in [(-38.637,-60.566,-1.533,'SOUTH ST ANDREW ST'),(66.276,-54.124,1.610,'SOUTH ST DAVID ST')]:
   p=(x,y);f=m.wall(p,xyplus(p,heading,1.));z=walk(*p)
   f.block(-.321,1.321,z+3.167,z+3.632,-.243,.531,'blackwood')
   f.sign(label,.5,.543,z+3.397,1.529,.151,'ivory',font='sans')
def main(out):
 path=out.group(PATH+' / Side streets','The visible mouths of South St Andrew Street and South St David Street, plus the slot of Meuse Lane behind the hotel.')
 streets(out,path)
 for item in SIDE:wing(out,path,item)
 backplates(out,path)
