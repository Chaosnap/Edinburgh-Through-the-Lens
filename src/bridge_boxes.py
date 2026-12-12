"""Small iron pavilions at the two garden entrances. The police box at Market
Street retains its Doric two-bay form, X glazing and open pediment (LB30239).
The north booth follows its survey footprint with a conjectural ticket interior.
"""
from craft import *
from earthworks import walk
from geography import ways
from bridge_junction import disc
from bridge_rail import rounded
from bridge_transit import line,shelter_map
from bridge_furniture import AL,IRON,STEEL,INK,WHITE
RED='bridge_poppy';RED2='bridge_claret';GRAPE='bridge_plaque'
CREAM='bridge_cream';LETTERS='bridge_menu';NAVY='bridge_blue';GOLD='bridge_gold'
def dimensions(cafe):
 data,_=ways[473365641 if cafe else 466961387]
 left,right=(data[0],data[3]) if cafe else (data[2],data[3])
 w=dist(left,right);b=dist(data[0],data[1]if cafe else data[3])
 # Pivot half way across the public face, d positive towards the footway.
 mid=lerp(left,right,.5);angle=atan2(right[1]-left[1],right[0]-left[0])
 z=walk(*mid)
 return mid,angle,w,b,z
def fitted(m,cafe):
 mid,angle,w,b,z=dimensions(cafe)
 f=m.wall(mid,xyplus(mid,angle,1))
 return f,w,b,z
def capital(f,x,z,w,ma,trim):
 f.block(x-.5*w,x+.5*w,z+.127,z+2.091,-.109,.053,ma)
 f.block(x-.5*w+.01,x+.5*w-.01,z+.172,z+2.027,.017,.068,ma)
 f.block(x-.5*w-.003,x+.5*w+.003,z-.255,z+.164,-.124,.071,trim)
 for k,h,sw,d in [(2.002,.026,.003,.068),(2.041,.023,.016,.084),(2.069,.029,.023,.101),(2.097,.033,.037,.111)]:
  f.block(x-.5*w-sw,x+.5*w+sw,z+k,z+k+h,.006,d,trim if k>=2.069 else ma)
 for side in [-1,1]:
  for h in [.242,1.953]:disc(f,x+side*(.5*w-.022),z+h,.075,.006,IRON,.009,7)
def xglass(f,x,z,w,h,ma,inner,trim):
 f.windowframe(x,z,w,h,.057,-.114,.021,ma)
 f.windowframe(x,z+.042,w-.086,h-.087,.019,-.087,.027,inner)
 f.block(x-.5*w+.048,x+.5*w-.048,z+.047,z+h-.046,-.051,-.043,'shopglass')
 for s in (-1,1):
  a=(x-s*(w*.5-.043),z+.046);b=(x+s*(w*.5-.043),z+h-.043)
  f.beam(a,b,-.036,.024,.064,ma)
  f.beam(a,b,.021,.033,.042,inner)
  f.beam(a,b,.03,.037,.014,ma)
  for p in (a,b):disc(f,*p,.047,.009,IRON,.011,6)
 disc(f,x,z+h*.5,.039,.034,ma,.012,12)
 disc(f,x,z+h*.5,.047,.019,inner,.014,11)
 f.block(x-.51*w,x+.51*w,z-.052,z+.023,-.081,.057,trim)
 f.block(x-.5*w,x+.5*w,z-.063,z-.038,-.017,.049,ma)
def bay(f,z,w,ma,inner,trim,door=False,open=False):
 f.block(-w*.5,w*.5,z-.269,z+.169,-.132,.024,trim)
 h=1.006 if open else 1.326
 f.block(-w*.5,w*.5,z+.131,z+h,-.111,-.011,ma)
 f.windowframe(0,z+.173,w-.067,h-.204,.02,-.029,.007,inner)
 f.block(-w*.5+.052,w*.5-.052,z+.202,z+h-.074,-.018,.002,ma)
 if not open:
  xglass(f,0,z+1.301,w,.712,ma,inner,trim)
  f.block(-w*.5,w*.5,z+2.009,z+2.117,-.132,.017,ma)
 else:
  f.block(-w*.5,w*.5,z+1.992,z+2.089,-.132,.017,ma)
  f.rod((-w*.5,-.086,z+1.989),(w*.5,-.086,z+1.989),.031,IRON,9)
 if door:
  for u in [-.5*w+.013,.5*w-.013]:
   f.block(u-.003,u+.003,z+.147,z+2.032,.001,.012,inner)
  for h in [.261,.969,1.849]:
   u=-.5*w+.019
   f.rod((u,.013,z+h-.044),(u,.013,z+h+.044),.012,'bridge_lead',8)
  x=.5*w-.084
  f.block(x-.021,x+.021,z+.91,z+1.057,.004,.022,inner)
  disc(f,x,z+.962,.026,.017,'bridge_bolt',.016,11)
  f.rod((x,.011,z+1.016),(x,.074,z+1.016),.009,STEEL,7)
  f.rod((x,.069,z+1.016),(x-.112,.076,z+1.016),.012,'bridge_bolt',8)
def front(f,w,z,ma,inner,trim,cafe,back=False):
 d=.231
 for t in [-1,0,1]:capital(f,t*(w*.5-.5*d),z,d,ma,trim)
 span=(w-3*d)*.5
 for side in (-1,1):
  u=side*(.5*span+d*.5)
  bay(f.sub(u,u+1),z,span+.016,ma,inner,trim,back and side<0,(not back and(side==1 or cafe)))
 # Entablature and the deep, fascia-mounted shop letters.
 f.block(-w*.5,w*.5,z+2.118,z+2.423,-.137,.079,ma)
 for v,k,dx,d,mat in [(2.108,.028,.025,.122,trim),(2.148,.016,.009,.088,inner),(2.403,.032,.042,.121,trim),(2.435,.04,.072,.147,trim)]:
  f.block(-w*.5-dx,w*.5+dx,z+v,z+v+k,-.112,d,mat)
 if not back:
  line(f,'WAVERLEY CAFE'if cafe else'EDINBURGH BUS TOURS',0,z+2.276,.095,w-.18,.179 if cafe else .146,LETTERS,'sans',tracking=1.03)
  if cafe:
   for u in [-.872,0,.871]:f.rod((u,.116,z+2.413),(u,.193,z+2.448),.009,AL,7)
 else:
  line(f,'WAVERLEY'if cafe else'TOUR TICKETS',0,z+2.282,.094,w*.656,.136,CREAM,'roman')
  for i in range(2):
   u=(i-.5)*w*.487
   f.block(u-.274,u+.274,z+.28,z+.559,-.009,.016,inner)
   for h in seq(.306,.538,8):f.block(u-.239,u+.239,z+h,z+h+.014,.015,.021,ma)
def end(f,w,z,ma,inner,trim,cafe,show):
 d=.262
 for t in [-1,1]:capital(f,t*(w*.5-.5*d),z,d,ma,trim)
 bay(f,z,w-2*d+.011,ma,inner,trim)
 f.block(-w*.5,w*.5,z+2.106,z+2.419,-.134,.069,ma)
 f.extrusion([(-w*.5,z+2.419),(w*.5,z+2.419),(0,z+2.731)],-.113,.069,ma)
 for t in [-1,1]:
  u=.5*w*t
  f.beam((u+.132*t,z+2.422),(0,z+2.768),-.147,.123,.084,trim)
  f.beam((u+.127*t,z+2.423),(0,z+2.777),.108,.136,.028,'bridge_paint')
  l,r=sorted([u+.146*t,u-.161*t])
  f.block(l,r,z+2.393,z+2.442,-.106,.105,trim)
  f.block(l-.034,r+.035,z+2.422,z+2.469,-.087,.124,trim)
  f.block(l-.012,r+.018,z+2.094,z+2.146,-.142,.134,trim)
 f.block(-.5*w-.072,.5*w+.072,z+2.09,z+2.128,-.037,.111,trim)
 if show or cafe:
  line(f,'WAVERLEY'if cafe else'EDINBURGH',0,z+2.511,.092,.64,.093,LETTERS)
  line(f,'CAFE'if cafe else'TICKETS',0,z+2.286,.122,.971,.253 if cafe else .167,LETTERS)
 else:
  f.tube(arc(0,z+2.362,.174,19,.753,5.536),.084,.013,'bridge_bolt',7)
  for a in seq(.812,5.477,17):
   f.rod((.176*cos(a),.081,z+2.362+.176*sin(a)),(.227*cos(a+.041),.109,z+2.362+.227*sin(a+.041)),.022,'bridge_bolt',6,r2=.004)
  line(f,'E',0,z+2.357,.101,.144,.209,trim,'roman')
def carcass(out,path,cafe):
 ma,inner,trim=(RED,RED2,CREAM) if cafe else (GRAPE,NAVY,'bridge_columnridge')
 with out.begin(path,'Cast-iron box  ·  Doric piers and bays',.004)as m:
  f,w,b,z=fitted(m,cafe)
  # Floor and underframe span the grade without a floating plinth.
  f.block(-.5*w,.5*w,z-.291,z+.152,-b,0,trim)
  f.block(-.5*w,.5*w,z+2.089,z+2.414,-b,.008,ma)
  front(f,w,z,ma,inner,trim,cafe)
  front(f.sub(0,-1,-b),w,z,ma,inner,trim,cafe,True)
  for s in [-1,1]:
   g=m.wall(f.at(.5*w*s,-.5*b),f.at(.5*w*s,-.5*b-s))
   end(g,b,z,ma,inner,trim,cafe,s==1)
  # Lead-seamed ridge and individual folded sheets over the open pediments.
  for s in [-1,1]:
   t=-.5*b
   d=t+s*(.5*b+.138)
   f.section(-.5*w-.119,.5*w+.119,[(d,z+2.459),(d,z+2.506),(t,z+2.814),(t,z+2.749)],'bridge_lead')
   for u in seq(-.5*w-.107,.5*w+.107,7):
    f.rod((u,t,z+2.804),(u,d,z+2.498),.014,'bridge_lead',8)
   f.rod((-.5*w-.126,d,z+2.479),(.5*w+.126,d,z+2.479),.035,trim,9)
  f.rod((-.5*w-.143,-.5*b,z+2.814),(.5*w+.143,-.5*b,z+2.814),.033,'bridge_dingy',9)
  if not cafe:
   for u in [-.5*w-.084,.5*w+.084]:
    m.lathe(f.at(u,-b*.5),[(z+h,r)for h,r in [(2.761,.068),(2.854,.063),(2.866,.042),(2.884,.03),(2.94,.023),(2.952,.041),(2.99,.012)]],NAVY,12)
    m.ball(f.pos(u,-b*.5,z+2.975),.046,'bridge_bolt',11,6)
def awning(out,path):
 with out.begin(path,'Café  ·  rolled striped canvas')as m:
  f,w,b,z=fitted(m,True)
  f.rod((-w*.539,.164,z+2.469),(w*.539,.164,z+2.469),.049,'bridge_gum',10)
  f.rod((-w*.531,1.289,z+2.133),(w*.531,1.289,z+2.133),.036,CREAM,10)
  for s in [-1,1]:
   u=s*w*.498
   f.block(u-.047,u+.047,z+2.266,z+2.49,.046,.176,STEEL)
   for h in [2.303,2.459]:disc(f,u,z+h,.187,.014,IRON,.019,7)
   f.rod((u,.162,z+2.312),(u-.309*s,.686,z+2.18),.016,CREAM,9)
   f.rod((u-.309*s,.686,z+2.181),(u,1.292,z+2.127),.016,CREAM,9)
   m.ball(f.pos(u-.309*s,.686,z+2.182),.023,STEEL,9,5)
  stripes=seq(-.523*w,.523*w,41)
  for i,(l,r) in enumerate(zip(stripes,stripes[1:])):
   mat='bridge_paint'if i%2 else'bridge_olive'
   h=.006*cos(i*.619)
   top=[(.161,z+2.514),(.314,z+2.451+h),(.618,z+2.349+h),(.892,z+2.259+h),(1.289,z+2.174),(1.324,z+2.141),(1.323,z+2.092+h)]
   f.section(l,r,top+[(u-.002,v-.005)for u,v in reversed(top)],mat)
   if i%4==2:
    f.rod((l,.148,z+2.485),(r,.148,z+2.485),.054,mat,9)
def cup(m,p,z,h,ma='bridge_railwhite',top=True):
 r=.371*h
 m.cyl(p,z,z+h,r*.727,ma,12,r2=r)
 m.cyl(p,z+h-.014,z+h,r+.002,ma,13)
 if top:
  m.cyl(p,z+h,z+h+.008,r*1.096,IRON,13,r2=r*1.06)
  m.cyl(p,z+h+.006,z+h+.013,r*.938,IRON,13,r2=r*.866)
 m.cyl(p,z+h*.303,z+h*.67,r*.861,'bridge_paint',12,r2=r*.96)
def counter(out,path,cafe):
 with out.begin(path,'Service  ·  counter and fittings',.0023)as m:
  f,w,b,z=fitted(m,cafe);span=(w-.693)*.5
  u=span*.5+.116
  f.block(-w*.5+.124,w*.5-.112,z+.886,z+.967,-b+.112,-.787,'oak')
  f.block(-w*.5+.176,w*.5-.178,z+.964,z+1.643,-b+.047,-b+.21,'casing')
  for h in [1.19,1.461,1.673]:
   f.block(-w*.5+.156,w*.5-.161,z+h,z+h+.046,-b+.117,-b+.327,'oak')
  f.block(-w*.5+.12,w*.5-.122,z+1.962,z+2.096,-b+.091,-.176,'bridge_paint')
  for v in [-u,u]:
   f.block(v-.255,v+.255,z+1.95,z+1.964,-.597,-.423,'bridge_lamp')
  # Small amber work light behind each serving hatch.
  out.light(path,'Counter light',f.pos(.071,-.583,z+1.769),[1.,.628,.331],9.02 if cafe else 6.51,.235)
  for centre in [-u,u]if cafe else [u]:
   f.block(centre-.5*span,centre+.5*span,z+.94,z+1.011,-.38,.013,'mahogany')
   f.block(centre-.5*span-.023,centre+.5*span+.023,z+.983,z+1.034,-.31,.265,'oak')
   f.block(centre-.5*span-.027,centre+.5*span+.027,z+1.01,z+1.044,-.311,.262,'tan')
   for side in [-1,1]:
    v=centre+side*.36*span
    f.rod((v,.013,z+.742),(v,.228,z+.995),.017,'bridge_gardens',7)
   for v in [centre-.183,centre+.164]:
    f.block(v-.078,v+.074,z+.388,z+.452,-.81,-.694,'bridge_column')
  # Small steel card reader on a tilting cradle, with individual keys.
  x=u+.212
  f.block(x-.052,x+.052,z+1.042,z+1.084,-.062,.063,'bridge_base')
  f.section(x-.043,x+.043,[(-.073,z+1.148),(-.073,z+1.176),(.067,z+1.094),(.063,z+1.075)],IRON)
  f.section(x-.036,x+.036,[(-.061,z+1.162),(-.061,z+1.171),(-.003,z+1.136),(-.003,z+1.131)],'bridge_airlink')
  for l in [-.021,0,.021]:
   for d in [.014,.031,.048]:
    h=z+1.137-d*.571
    f.block(x+l-.006,x+l+.006,h-.011,h+.001,d-.006,d+.006,'bridge_patchgrey' if l<.01 else 'bridge_red')
  if cafe:
   # Espresso machine, group heads, portafilters and drip grid.
   f.block(-.968,-.162,z+.969,z+1.079,-1.218,-.789,IRON)
   f.block(-.964,-.166,z+1.071,z+1.396,-1.233,-.992,'bridge_chrome')
   f.block(-.954,-.171,z+1.312,z+1.466,-1.209,-.797,'bridge_lead')
   for q in [-.842,-.527,-.252]:
    disc(f,q,z+1.391,-.768,.037,AL,.03,12)
    m.cyl(f.at(q,-.859),z+1.278,z+1.344,.053,'bridge_chrome',11)
    f.rod((q,-.855,z+1.296),(q+.079,-.689,z+1.284),.011,INK,8)
    cup(m,f.at(q,-.862),z+1.073,.112,'bridge_paint',False)
   for j in range(12):
    u0=-.914+j*.061
    f.block(u0,u0+.021,z+1.073,z+1.081,-.982,-.799,STEEL)
   for j in range(6):
    for k in range(1+j%2):
     cup(m,f.at(-.851+j*.114,-1.01),z+1.467+k*.081,.092,CREAM,False)
   for j in range(8):
    for k in range(3+j%4):cup(m,f.at(-.907+j*.109,-.009),z+1.043+k*.016,.103,CREAM,False)
   for j in range(6):
    p=f.at(.116+j*.125,-b+.208)
    m.cyl(p,z+1.23,z+1.414,.053,'bridge_copper' if j%2 else 'bridge_olive',10)
    m.cyl(p,z+1.398,z+1.424,.055,'bridge_bolt',10)
   for j in range(4):
    cup(m,f.at(.112+j*.104,.111),z+1.044,.115 if j%2 else .136,RED if not j else CREAM)
   f.block(.163,.514,z+1.041,z+1.087,-.157,.028,'mahogany')
   # Pastry display with a low glazed lid and alternating rows of buns.
   f.block(-.834,-.232,z+1.042,z+1.079,.036,.229,'tan')
   for i in range(5):
    for j in range(2):
     m.ball(f.pos(-.779+i*.115,.097+j*.075,z+1.113),.047,'ochrewood' if (i+j)%2 else 'oak',9,6,rz=.032)
   f.block(-.834,-.232,z+1.071,z+1.181,.233,.238,'window')
   f.block(-.834,-.232,z+1.179,z+1.186,.017,.238,'window')
   for v in [-.831,-.235]:f.block(v-.009,v+.009,z+1.071,z+1.186,.023,.24,'window')
  else:
   f.block(u-.342,u-.101,z+1.043,z+1.066,-.084,.17,IRON)
   for j in range(4):
    f.block(u-.334,u-.109,z+1.058+j*.008,z+1.066+j*.008,-.072,.163,['bridge_airblue','bridge_red','bridge_grass','bridge_signwhite'][j])
   f.block(-.218,.337,z+1.08,z+1.494,-.467,-.376,IRON)
   f.block(-.194,.31,z+1.106,z+1.465,-.466,-.368,'bridge_blue')
   line(f,'EDINBURGH',.059,z+1.352,-.365,.421,.061,WHITE)
   line(f,'BUS TOURS',.059,z+1.232,-.365,.351,.042,GOLD)
   for j in range(11):
    v=-.093+j*.097
    f.block(v,v+.084,z+1.237,z+1.427,-b+.211,-b+.263,['bridge_airblue','bridge_red','bridge_grass','bridge_signwhite'][j%4])
def menu(f,x,z,w,h,d):
 f.block(x-.5*w,x+.5*w,z,z+h,d-.032,d,'bridge_charcoal')
 f.windowframe(x,z,w,h,.021,d-.009,d+.013,'oak')
 line(f,'WAVERLEY',x,z+.889*h,d+.004,.793*w,.076*h,'bridge_paint','roman')
 line(f,'CAFE',x,z+.789*h,d+.005,.437*w,.057*h,GOLD)
 for i,(item,price)in enumerate([('Espresso','1.80'),('Americano','2.20'),('Flat white','2.60'),('Cappuccino','2.60'),('Breakfast Tea','1.90'),('Hot chocolate','2.80'),('Scone & jam','2.40')]):
  v=z+h*(.674-i*.081)
  line(f,item,x-.121*w,v,d+.004,min(.047*len(item),.5)*w,.039*h,WHITE,'italic')
  line(f,price,x+.284*w,v,d+.004,.169*w,.036*h,WHITE,'italic')
def south_signs(out,path):
 with out.begin(path,'Waverley Café  ·  lettering, shelves and menu')as m:
  f,w,b,z=fitted(m,True)
  g=m.wall(f.at(w*.5,-b*.5),f.at(w*.5,-b*.5-1))
  line(g,'30',-.591,z+2.281,.111,.132,.087,'bridge_bolt','roman')
  f.poly(rounded(0,z+1.699,.195,.19,.017),.057,.084,'bridge_red')
  line(f,'illy',0,z+1.7,.089,.143,.116,WHITE,'italic')
  for j in range(4):
   u=-w*.5+.13
   f.block(u-.081,u+.081,z+.709+j*.219,z+.88+j*.219,.047,.104,[NAVY,GOLD,'bridge_airblue','bridge_railwhite'][j])
  menu(f,-.539,z+.223,.603,.706,.022)
  # Pavement easel stands to the west of the serving counter, clear of the path.
  p=f.at(-1.721,.632);h=walk(*p)
  t=m.wall(p,xyplus(p,f.angle+.247,1))
  for u in [-.269,.269]:
   for s in [-1,1]:
    t.rod((u,.27*s,h-.067),(u,.009*s,h+1.006),.019,'oak',6,square=True)
   t.rod((u,-.188,h+.411),(u,.188,h+.411),.004,AL,6)
  t.rod((-.297,0,h+.991),(.297,0,h+.991),.026,'bridge_bolt',9)
  menu(t,0,h+.199,.577,.792,.043)
  # Small flower shelf, enamel pails and basket hooks by the railings.
  g.block(-.716,-.27,z+.951,z+.99,.063,.453,'oak')
  g.block(-.732,-.26,z+.988,z+1.019,.052,.454,'tan')
  for x in [-.642,-.454]:
   m.cyl(g.at(x,.237),z+1.02,z+1.159,.059,'bridge_aluminium',11,r2=.083)
   m.cyl(g.at(x,.237),z+1.148,z+1.174,.086,AL,12)
   m.cyl(g.at(x,.237),z+1.173,z+1.177,.076,'earth',10)
   R=rng('Waverley herb',x)
   for i in range(18):
    h=R.uniform(.073,.183);d=R.uniform(.192,.296)
    dx=R.uniform(-.091,.091)
    g.rod((x,d,z+1.171),(x+dx,d,z+1.169+h),.002,'bridge_grass',4)
    for j in range(3):
     m.ball(g.pos(x+dx+R.uniform(-.021,.021),d+R.uniform(-.018,.018),z+1.172+h+R.uniform(-.016,.017)),.015,'bridge_rose'if i%2 else'bridge_cream',6,4)
def north_signs(out,path):
 with out.begin(path,'Tour ticket office  ·  tariffs and folded guides')as m:
  f,w,b,z=fitted(m,False)
  g=m.wall(f.at(w*.5,-b*.5),f.at(w*.5,-b*.5-1))
  # Narrow tartan enamel bands around the sign case, as in the heritage survey.
  for t,x in [(f,-.57),(f,.57),(g,0)]:
   t.block(x-.412,x+.412,z+.203,z+.912,.009,.023,NAVY)
   for j in range(7):
    a=x-.364+j*.122
    t.block(a-.017,a+.017,z+.203,z+.912,.023,.024,'bridge_claret')
    t.block(a+.019,a+.024,z+.203,z+.912,.023,.025,STEEL)
    v=z+.235+j*.102
    t.block(x-.41,x+.41,v-.012,v+.012,.024,.026,'bridge_claret')
    t.block(x-.41,x+.41,v+.015,v+.018,.024,.027,'bridge_railwhite')
  x=-.568
  f.block(x-.341,x+.341,z+.251,z+1.212,.028,.052,GRAPE)
  line(f,'Buy attraction &',x,z+1.132,.06,.517,.058,LETTERS)
  line(f,'tour tickets here',x,z+1.051,.06,.531,.057,LETTERS)
  for j,(msg,ma)in enumerate([('City Tours','bridge_rose'),('Royal Edinburgh','bridge_airblue'),('Dynamic Earth','bridge_grass'),('Edinburgh Castle','bridge_ochre'),('Day Tours','bridge_cherry')]):
   h=z+.906-.129*j
   f.block(x-.294,x+.294,h-.053,h+.054,.051,.058,ma)
   line(f,msg,x,h,.062,.497,.041,WHITE)
  shelter_map(f,.574,z+.573,.034,.613,.621)
  g.block(-.362,.362,z+.258,z+1.171,.026,.061,GRAPE)
  for j,(msg,mat)in enumerate([('Open top',WHITE),('CITY',GOLD),('TOURS',GOLD),('Hop on • Hop off',WHITE)]):
   line(g,msg,0,z+1.041-.184*j,.071,[.453,.451,.514,.601][j],[.081,.173,.139,.054][j],mat)
  # A shelf of folded guides in individual pockets below the hatch.
  for h in [1.193,1.45,1.706]:
   f.block(-.101,.101,z+h,z+h+.044,.057,.143,AL)
   f.block(-.079,.078,z+h+.022,z+h+.208,.084,.115,
           'bridge_airblue'if h<1.4 else 'bridge_rose'if h>1.6 else 'bridge_grass')
   f.block(-.093,.093,z+h+.041,z+h+.106,.136,.141,'window')
   line(f,'TOUR',0,z+h+.169,.122,.12,.031,WHITE)
def main(out,root):
 for cafe,name in [(False,'North · Ticket office'),(True,'South · Waverley Café')]:
  path=out.group(root+' / '+name,'Cast-iron street kiosk by the garden railings. Historic exterior, interpreted service fittings.',OSM='473365641'if cafe else'466961387')
  carcass(out,path,cafe);counter(out,path,cafe)
  if cafe:awning(out,path);south_signs(out,path)
  else:north_signs(out,path)
