"""Covered north stair, the public footbridge and the south access from Market Street.

The deep station is scenery beyond the bridge. The stairs join the two street
levels and the visible station floor, without fitting out the adjoining shops.
"""
from station_bounds import *
from station_track import *
from station_roof import strip,AL,CLIP,STEEL,PEARL
from shapely.geometry.polygon import orient
DECK=55.866
GRANITE='station_platform'
BUFF='station_concourse'
CLEAR='station_skylight'
STAINLESS='station_stainless'
CABLE='station_graphite'
TREAD='station_coolmetal'
STEPS=Wall(None,STEP_TOP,STEP_END)
LIFT=Wall(None,(-122.766,29.569),(-117.454,29.665))
MARKET=Wall(None,(-158.529,143.266),(-159.113,171.088))
SOUTH_TOP=grade(*MARKET.at(32.248))+.137
COVER=[(0.,70.369),(5.691,70.269),(18.363,66.167),(23.841,65.859),(37.726,66.04),(45.217,64.922),(61.083,61.731)]
def coverz(x):return float(np.interp(x,*zip(*COVER)))
def level(x):return float(np.interp(x,*zip(*STEP_LEVELS)))
def runway(f,a,b,l,r):
 return Polygon([f.at(x,d)for x,d in [(a,l),(a,r),(b,r),(b,l)]])
def ramp(f,l,r,a,b,h,z,d,t,ma):
 f.extrusion([(a,h-d),(b,z-d),(b,z+t),(a,h+t)],l,r,ma)
def passage(f,a,b,l,r,h,z,escalator=False,posts=3):
 # Fixed granite and moving metal treads both have real risers and nosing strips.
 # Stairs run from a (highest) to b (lowest), d increases toward the market side.
 if h<z:
  g=f.sub(b,a)
  return passage(g,0,g.L,-r,-l,z,h,escalator,posts)
 width=r-l;length=b-a
 n=round((h-z)/(.199 if escalator else .163))
 pitch=length/n;rise=(h-z)/n
 ramp(f,l,r,a,b,h,z,.395,-.024,TREAD if escalator else 'station_concrete')
 for j in range(n):
  x=a+j*pitch;y=h-j*rise
  f.block(x-.003,x+pitch,y-rise-.113,y,l,r,TREAD if escalator else GRANITE,.936+.056*cos(j*1.457),.157)
  f.block(x+pitch-.044,x+pitch+.004,y-.016,y+.003,l+.006,r-.006,'station_hi-vis' if escalator else 'station_pearl',.881,.224)
  if escalator:
   for d in [l+.025,r-.025]:f.block(x,x+pitch-.043,y-.002,y+.003,d-.013,d+.014,'station_hi-vis')
 if escalator:
  for d in [l,r]:
   ramp(f,d-.073,d+.073,a,b,h,z,.215,.178,STAINLESS)
   ramp(f,d-.037,d+.037,a,b,h,z,-.166,.811,CLEAR)
   ramp(f,d-.054,d+.054,a,b,h,z,-.795,.858,IRON)
   f.m.pipe([f.pos(x,d,y)for x,y in [(a-.309,h+.132),(a-.42,h+.174),(a-.457,h+.341),(a-.453,h+.657),(a-.394,h+.807),(a-.271,h+.887),(a,h+.879),(b,z+.879),(b+.277,z+.873),(b+.392,z+.816),(b+.456,z+.665),(b+.456,z+.341),(b+.396,z+.174),(b+.296,z+.127)]],.038,'station_rubber',8)
   for x,y,s in [(a,h,-1),(b,z,1)]:
    f.block(min(x,x+s*.457),max(x,x+s*.457),y-.081,y+.167,d-.083,d+.082,AL)
    f.block(min(x,x+s*.379),max(x,x+s*.379),y+.149,y+.82,d-.026,d+.026,CLEAR)
    f.rod((x+s*.456,d,y+.117),(x+s*.464,d,y+.117),.038,'station_green'if d==l else'station_tail',9)
  for x,y in [(a,h),(b,z)]:
   f.block(x-.039,x+.043,y-.141,y+.016,l+.016,r-.016,AL)
 else:
  for d in seq(l+.124,r-.127,posts-1):
   for x in seq(a,b,max(2,round(length/1.528))):
    y=h-(x-a)/length*(h-z)
    f.rod((x,d,y-.089),(x,d,y+.936),.026,STAINLESS,8)
   for v in [.664,.934]:
    f.m.pipe([f.pos(x,d,y)for x,y in [(a-.27,h+v-.087),(a-.32,h+v-.044),(a-.311,h+v),(a,h+v),(b,z+v),(b+.293,z+v),(b+.337,z+v-.037),(b+.31,z+v-.101)]],.024,STAINLESS,8)
  for x,y,k in [(a,h,-1),(b,z,1)]:
   f.block(min(x,x+k*.386),max(x,x+k*.386),y-.018,y+.011,l+.03,r-.028,'station_detectable')
def north_steps(out,path):
 with out.begin(path,'Waverley Steps  ·  three flights and escalators',.002)as m:
  f=STEPS.swap(m)
  for (a,h),(b,z)in zip(STEP_LEVELS,STEP_LEVELS[1:]):
   if h==z:
    f.block(a-.037,b+.049,z-.559,z,-3.266,3.267,BUFF,.94,.126)
   else:
    passage(f,a,b,-3.213,-.061,h,z)
    passage(f,a,b,.036,1.448,h,z,True)
    passage(f,a,b,1.581,3.024,h,z,True)
   # Flush stone backing closes the narrow gap to the adjoining parcels.
   ramp(f,-3.347,-3.163,a,b,h,z,6.771,.098,'station_concrete')
   ramp(f,3.057,3.349,a,b,h,z,6.771,.197,'station_concrete')
   ramp(f,-3.255,3.268,a,b,h,z,14.861,-.214,'station_smoke')
  # The top step is flush with the local crown of the Princes Street pavement.
  f.block(-.041,.124,67.701,67.932,-3.194,3.198,'station_walk')
 with out.begin(path,'Oak lining and creased stainless steel fascia')as m:
  f=STEPS.swap(m)
  xx=sorted(set(seq(.0,61.05,34)+[x for x,z in STEP_LEVELS]))
  for a,b in zip(xx,xx[1:]):
   if b-a<.014:continue
   h=level(a);z=level(b);c=coverz(a);d=coverz(b)
   f.extrusion([(a,h-.299),(b,z-.299),(b,max(67.102,d+.041)),(a,max(67.102,c+.041))],3.155,3.47,'station_rail')
   ys=seq(55.719,70.609,10)
   for j,(l,r)in enumerate(zip(ys,ys[1:])):
    if l>max(67.08,c,d)or r<min(h,z)-.242:continue
    top=lambda x:min(r,max(67.06,coverz(x)+.008))
    if top(a)<=l or top(b)<=l:continue
    f.extrusion([(a+.003,l+.007),(b-.004,l+.007),(b-.003,top(b)-.004),(a+.003,top(a)-.004)],3.121,3.16,'station_maple',.824+.173*cos(a*7.11+j),.094)
   f.extrusion([(a,h-.13),(b,z-.13),(b,z+.18),(a,h+.18)],3.095,3.179,STAINLESS)
  for y in [62.06,65.763]:f.block(15.49,48.621,y-.039,y+.044,3.062,3.134,STAINLESS)
 with out.begin(path,'Glazed canopy on tree columns')as m:
  f=STEPS.swap(m)
  for i,((x,z),(u,h))in enumerate(zip(COVER,COVER[1:])):
   n=max(1,round((u-x)/1.711))
   for l,r in zip(seq(x,u,n),seq(x,u,n)[1:]):
    y=coverz(l);w=coverz(r)
    for a,b in [(-3.179,.0),(.0,3.163)]:
     m.face([f.pos(l,a,y),f.pos(l,b,y),f.pos(r,b,w),f.pos(r,a,w)],CLEAR,.969)
     f.rod((l,a,y-.136),(r,b,w-.136),.052,STAINLESS,6,square=True)
     f.rod((l,b,y-.136),(r,a,w-.136),.052,STAINLESS,6,square=True)
     f.rod((l,a,y-.015),(l,b,y-.015),.016,AL,4,square=True)
    for d in [-3.181,.0,3.165]:
     f.rod((l,d,y-.057),(r,d,w-.057),.078,AL,6)
  for u in [5.594,10.018,16.261,22.987,29.699,36.38,42.96,49.581,56.234]:
   h=coverz(u);z=level(u)
   crown=min(1.438,max(.26,h-z-2.193))
   f.rod((u,0,z-.257),(u,0,h-.158),.114,AL,12)
   for s in [-1,1]:
    for d in [-1.,1.]:
     f.rod((u,0,h-crown),(u+1.411*s,d*2.706,coverz(u+1.411*s)-.16),.059,AL,8)
   m.cyl(f.at(u),h-crown-.064,h-crown+.109,.165,STAINLESS,10)
   m.cyl(f.at(u),z-.109,z+.327,.161,'station_rail',10)
  for d in [-3.164,0,3.164]:
   f.rod((0,d,COVER[0][1]),(0,d,67.923),.047,STAINLESS,8)
  f.block(-.077,.07,70.14,70.351,-3.174,3.174,'station_rail')
  g=m.wall(f.at(0,-2.43),f.at(0,2.443))
  g.sign('W A V E R L E Y    S T E P S',g.L/2,.089,70.256,4.377,.137,PEARL,font='light')
def lift(out,path):
 with out.begin(path,'Paired glazed lift to Princes Street')as m:
  g=orient(LIFT_CUT)
  m.solid(g,50.421,DECK-.026,'station_concrete')
  m.solid(g.buffer(.069,join_style='mitre'),70.586,70.78,AL)
  m.solid(g.buffer(-.313,join_style='mitre'),70.763,70.961,'station_zinc')
  for f in facades(m,g,.551):
   for x in seq(.041,f.L-.038,max(1,round(f.L/1.362))):
    f.block(x-.051,x+.053,DECK-.049,70.61,-.08,.012,AL)
   levels=[DECK,58.358,60.531,62.762,64.764,LIFT_DECK,69.38,70.591]
   for z,h in zip(levels,levels[1:]):
    f.block(-.028,f.L+.024,z-.046,z+.067,-.144,.021,STEEL)
    f.panel(.019,f.L-.023,z+.047,h-.043,-.047,CLEAR)
   if f.L>4:
    y=DECK if f.ux<0 else LIFT_DECK
    for x in [1.437,3.902]:
     f.block(x-.717,x+.716,y+.018,y+2.308,-.063,.023,'station_coolmetal')
     f.windowframe(x,y,1.571,2.383,.086,-.063,.071,AL)
     f.block(x-.012,x+.012,y,y+2.354,.019,.031,'station_black')
     tablet(f,x,.078,y+2.658,1.02,.307,'station_navy','Lift',WHITE,.012)
  f=LIFT.swap(m)
  for x in [.217,2.581,2.741,5.082]:
   for d in [-.349,-2.402]:
    f.block(x-.078,x+.076,DECK,70.636,d-.062,d+.061,STEEL)
  for x,y in [(1.376,LIFT_DECK),(3.871,DECK)]:
   f.block(x-1.096,x+1.086,y-.237,y+.094,-2.701,-.192,AL)
   f.block(x-1.071,x+1.065,y+.118,y+2.244,-2.55,-.27,'station_trainglass')
   f.block(x-1.096,x+1.086,y+2.221,y+2.479,-2.71,-.194,AL)
   for t in range(4):f.rod((x+.068*t,-1.046,y+2.459),(x+.068*t,-1.045,70.623),.014,IRON,5)
  f.block(-.149,5.461,LIFT_DECK-.321,LIFT_DECK,-.039,1.129,BUFF)

def guard(f,h,ma=E,glass=False):
 if f.L<.168:return
 n=max(1,round(f.L/1.41))
 xx=seq(0,f.L,n)
 for x in xx:f.block(x-.032,x+.031,h-.11,h+1.184,-.044,.043,ma)
 for z in [.147,1.064,1.184]:
  f.block(-.024,f.L+.024,h+z-.022,h+z+.025,-.028,.028,STAINLESS if z>1.1 else ma)
 if glass:
  for a,b in zip(xx,xx[1:]):f.panel(a+.037,b-.037,h+.11,h+1.131,.0,CLEAR)
 else:
  for x in seq(.06,f.L-.061,max(1,round(f.L/.153))):
   f.block(x-.011,x+.011,h+.097,h+1.101,-.012,.013,ma)
 f.block(-.021,f.L+.029,h-.046,h+.104,-.078,.079,ma)
def footbridge(out,path):
 # Paths 233937572 and 38873217. The central shafts and the transfer lobby
 # are clear of through lines and beneath the lower chord of each truss.
 bridge=Wall(None,(-156.221,34.217),(-158.931,164.575))
 cross=Wall(None,(-119.986,34.952),(-156.221,34.217))
 main=Wall(None,(-132.855,30.433),(-133.328,52.9))
 escalator=Wall(None,(-154.59,106.149),(-154.351,94.198))
 parts=[runway(bridge,-2.247,bridge.L,-2.248,2.248),
        runway(cross,-2.546,cross.L+.316,-2.034,2.242),
        runway(main,-.106,main.L+2.11,-2.168,2.164),
        runway(STEPS,60.881,63.241,-3.225,3.227),
        runway(LIFT,-.061,LIFT.L+.041,-5.287,.067),
        box(-158.816,104.733,-153.208,108.088),
        box(-156.428,32.003,-151.11,34.641),
        box(-166.382,136.891,-157.91,139.28),
        box(-161.84,161.449,-155.731,164.574)]
 stairs=[((-135.457,52.854),(-145.656,52.659),3.914),
         ((-158.452,34.266),(-168.097,34.295),3.134),
         ((-160.121,110.929),(-171.512,110.832),2.686),
         ((-166.339,138.097),(-178.668,137.921),2.173),
         ((-160.882,152.16),(-168.602,151.996),2.714)]
 # Small horizontal overlap at the landing is hidden by the nosing of each flight.
 g=unary_union(parts).buffer(.058,join_style='mitre').buffer(-.058,join_style='mitre').simplify(.019)
 clear=[runway(STEPS,59.872,62.1,-3.318,3.317),runway(LIFT,-.21,LIFT.L+.21,-3.136,.29),
        box(-162.106,164.029,-155.382,166.325),runway(escalator,.897,2.296,-1.437,1.417)]
 with out.begin(path,'Transfer flights and west escalators')as m:
  for a,b,w in stairs:
   f=m.wall(a,b)
   passage(f,0.,f.L,-.5*w,.5*w,DECK,FLOOR,False,3 if w>3.5 else 2)
   clear.append(runway(f,-.319,.586,-w*.53,w*.53))
  f=escalator.swap(m)
  for l,r in [(-1.294,-.067),(.067,1.294)]:passage(f,1.43,f.L,l,r,DECK,FLOOR,True)
 with out.begin(path,'Waverley footbridge  ·  deck, side beams and parapets')as m:
  m.solid(g,DECK-.423,DECK-.077,STEEL,.964,.188)
  m.solid(g,DECK-.087,DECK,BUFF)
  wires=g.boundary.difference(unary_union(clear))
  for c in get_parts(wires):
   if c.geom_type!='LineString':continue
   for a,b in zip(c.coords,list(c.coords)[1:]):
    if dist(a,b)<.145:continue
    f=m.wall(a,b)
    f.block(.0,f.L,DECK-.424,DECK-.067,-.051,.062,'station_fir')
    guard(f,DECK,STAINLESS if a[1]>142 else E,a[1]>142)
  for X,yy in [(bridge,[.142,12.64,24.12,37.41,51.731,65.416,78.73,91.07,102.762,115.12]),
               (cross,[.927,10.2,23.7,34.98]),(main,[6.118,17.145])]:
   f=X.swap(m)
   for u in yy:
    p=f.at(u)
    if Point(p).distance(CENTRES)<2.124:continue
    m.lathe(p,[(FLOOR-.122,.271),(FLOOR+.1,.266),(FLOOR+.256,.183),(DECK-.844,.167),(DECK-.618,.253),(DECK-.415,.352)],'station_fir',10)
    f.block(u-.256,u+.256,DECK-.613,DECK-.412,-2.114,2.116,'station_fir')
    for s in [-1,1]:f.rod((u,0,DECK-1.536),(u,1.762*s,DECK-.632),.073,E,6)
  for x in [3.754,19.82,37.821,57.661,78.413,95.284,117.253]:
   f=bridge.sub(x,x,1.87,-1.87,m)
   for u in [.337,f.L-.337]:f.rod((u,.0,DECK+2.457),(u,0,58.743),.022,IRON,6)
   tablet(f,f.L/2,.041,DECK+2.451,3.196,.334,'station_navy','↑  Princes Street   ·   Way out',WHITE,.009)
   h=f.sub(f.L,0,-.002)
   tablet(h,h.L/2,.041,DECK+2.451,3.196,.334,'station_navy','↑  Market Street   ·   Way out',WHITE,.009)
def market_gate(out,path):
 f=MARKET
 u=f.L-6.521
 with out.begin(path,'3 Market Street  ·  station gate and stair')as m:
  f=f.swap(m)
  # Height at the outer doors follows the street datum. Two side balustrades
  # carry on to the lower level of the station footbridge.
  passage(f,u,f.L,-3.026,3.031,DECK,SOUTH_TOP,False,4)
  f.block(f.L-.028,32.197,SOUTH_TOP-.416,SOUTH_TOP,-4.777,4.897,BUFF)
  f.block(u-.196,f.L-.023,BED-.124,DECK-.168,-4.814,4.866,'station_basalt',.811,.58)
  f.block(f.L-.032,32.131,BED-.218,SOUTH_TOP-.273,-4.814,4.866,'station_setts',.803,.541)
  for d in [-4.539,4.584]:
   f.extrusion([(u,DECK-.09),(f.L,SOUTH_TOP-.11),(f.L,SOUTH_TOP),(u,DECK)],min(d,d*.65),max(d,d*.65),'station_walk')
  levels=[(-.061,58.728),(15.512,58.715),(20.886,61.921),(32.131,62.041)]
  for (a,h),(b,z)in zip(levels,levels[1:]):
   for left,right in [(-4.64,-.026),(.0,4.815)]:
    ramp(f,left,right,a,b,h,z,.044,.029,CLEAR)
    for d in [left,right]:strip(m,f.at(a,d),f.at(b,d),h,z,.114,.271,AL,dz=-.117)
   for t in seq(.0,1.,max(1,round((b-a)/1.63))):
    x=a+(b-a)*t;y=h+(z-h)*t
    f.block(x-.051,x+.049,y-.278,y-.029,-4.663,4.821,'station_purlin')
    for d in [-4.57,4.742]:
     lo=DECK if x<u else min(SOUTH_TOP,DECK+(SOUTH_TOP-DECK)*(x-u)/6.521)
     f.block(x-.057,x+.057,lo-.024,y-.153,d-.057,d+.057,AL)
  for s in [-1,1]:
   d=-4.589 if s<0 else 4.767
   for (a,h),(b,z)in zip(levels,levels[1:]):
    lo=DECK if a<u else DECK-.045
    f.face([(a,lo),(b,lo),(b,z-.212),(a,h-.212)],d,CLEAR)
    f.block(a,b,lo-.349,lo+.402,d-.136,d+.139,STEEL)
  f.block(0,u+.024,DECK-.427,DECK-.018,-4.621,-2.207,BUFF)
  f.block(0,u+.024,DECK-.427,DECK-.018,2.207,4.839,BUFF)
  g=f.sub(32.04,32.04,4.96,-4.831)
  c=g.L*.5
  gateway(g)
  # Short street wall between the new gate and the Fruitmarket.
  g=m.wall((-154.127,175.41),(-138.063,176.098))
  ys=seq(0,g.L,13)
  for a,b in zip(ys,ys[1:]):
   h=grade(*g.at(a,-.114))+.137;z=grade(*g.at(b,-.114))+.137
   g.extrusion([(a,BED-.314),(b,BED-.314),(b,z+1.327),(a,h+1.327)],-.14,.519,'courses',.764,.442)
   g.extrusion([(a+.006,h+1.31),(b-.005,z+1.31),(b-.005,z+1.452),(a+.006,h+1.452)],-.173,.557,'coping')
   g.block(a-.032,a+.032,h+1.427,h+2.754,.121,.189,'station_black')
   for x in seq(a+.069,b-.079,8):
    dz=(x-a)/(b-a)*(z-h)
    g.block(x-.011,x+.011,h+dz+1.448,h+dz+2.659,.137,.162,'station_black')
   for z0 in [1.51,2.58,2.684]:g.rod((a,.151,h+z0),(b,.151,z+z0),.02,IRON,6)
def gateway(f):
 # Historic Market Street portal. The south stair was replaced, but the carved
 # gate, paired balls and rolled terminals survive alongside the glass building.
 c=f.L*.5;z=SOUTH_TOP;m=f.m
 f.block(-.057,c-1.875,z-.098,z+1.351,-.726,.191,'ashlar',.849,.433)
 f.block(c+1.873,f.L+.177,z-.098,z+1.351,-.711,.191,'ashlar',.839,.471)
 for s in [-1,1]:
  x=c+s*2.154
  f.block(x-.273,x+.277,z-.198,z+3.781,-.92,.22,'station_setts',.929,.419)
  for j in range(10):
   h=z+.357*j
   f.block(x-.297,x+.293,h+.006,h+.351,-.841,.303,'dress' if j%3 else 'dressdark',.865+.076*sin(j*3.71),.284+.161*sin(j*1.886))
  for j in range(3):
   f.block(x-.314-j*.011,x+.312+j*.011,z+3.021+j*.039,z+3.059+j*.039,-.897,.342+j*.011,'dressdark',.917,.348)
  f.block(x-.362,x+.361,z+3.697,z+3.816,-.818,.393,'dress',.823,.328)
  f.block(x-.196,x+.196,z+3.779,z+4.068,-.464,.113,'aged',.847,.347)
  p=f.at(x,-.19)
  m.lathe(p,[(z+3.938,.234),(z+3.996,.271),(z+4.033,.264),(z+4.046,.214),(z+4.114,.112),(z+4.187,.066)],'dressdark',12,.816,.342)
  m.ball((*p,z+4.318),.211,'mossstone',16,10,.723,.528)
  u=x+s*.512
  f.block(u-.251,u+.251,z+1.538,z+2.301,-.738,.201,'dressdark',.886,.401)
  f.rod((u,-.739,z+2.313),(u,.236,z+2.313),.269,'aged',18,.814,.429)
  scroll=[(u+s*(.237-.016*t)*cos(t),z+2.313+(.237-.016*t)*sin(t))for t in seq(.27,11.221,36)]
  f.tube(scroll,.251,.028,'dress',6,.947,.381)
  f.extrusion([(x+s*.221,z+2.31),(u+s*.135,z+2.434),(x+s*.423,z+2.599),(x+s*.297,z+3.063),(x+s*.231,z+3.062)],-.77,.174,'aged')
  a,b=(x+.286,f.L+.172)if s==1 else(-.064,x-.27)
  f.block(a,b,z+1.293,z+1.467,-.777,.251,'coping')
  for v in seq(a+.054,b-.064,round((b-a)/.118)):
   y=z+2.717+max(.0,1.-abs(v-x)*.627)*.449
   m.cyl(f.at(v,-.254),z+1.466,y,.013,K,5)
   m.cyl(f.at(v,-.254),y-.033,y+.111,.026,K,5,r2=.0)
  for y in [z+1.563,z+2.461,z+2.553]:f.rod((a,-.253,y),(b,-.253,y),.021,K,6)
 for a,b,d,ma in [(2.661,2.729,.24,'dressdark'),(2.718,3.081,.133,'dress'),(3.079,3.136,.211,'dressdark'),(3.133,3.521,.116,'aged'),(3.506,3.589,.231,'dress'),(3.575,3.726,.37,'moulding'),(3.711,3.794,.423,'coping')]:
  r=2.526 if a>3.5 else 1.994
  f.block(c-r,c+r,z+a,z+b,-.918,d,ma,.846,.399)
 f.sign('EDINBURGH WAVERLEY',c,.207,z+2.919,3.386,.194,'station_opal',font='sans',tracking=1.101,extrude=.028)
 # A small enamelled National Rail cube projects from the eastern jamb.
 x=c-2.15
 f.block(x-.21,x+.21,z+2.436,z+3.139,.461,.884,'station_pearl')
 for y in [z+2.522,z+3.051]:f.rod((x,.271,y),(x,.617,y),.016,STAINLESS,6)
 for t in [.0,.5*pi,-.5*pi]:
  a=align(f.at(x,.676),f.angle+t).swap(m)
  a.block(-.212,.212,z+2.407,z+2.67,.197,.217,'station_navy')
  a.sign('Edinburgh',0,.222,z+2.569,.302,.059,WHITE,font='sans')
  a.sign('Waverley',0,.222,z+2.499,.285,.057,WHITE,font='sans')
  a.panel(-.148,.154,z+2.768,z+2.993,.219,'station_red')
  for y in [z+2.831,z+2.926]:a.block(-.126,.127,y-.011,y+.011,.218,.226,WHITE)
  for s in [1,-1]:
   y=z+2.879+s*.047
   a.beam((-.031*s,y+.044),(.056*s,y),.217,.227,.022,WHITE)
   a.beam((-.031*s,y-.044),(.056*s,y),.217,.227,.022,WHITE)
def main(out):
 p=out.group(PATH+' / Public crossings','Waverley Steps, footbridge and stair to Market Street. Accessible outlines only. Retail units and working lift mechanisms are omitted.',OSM='577519823 · 458824572 · 233937572 · 38873217 · 226874677')
 north_steps(out,p+' / Waverley Steps')
 lift(out,p+' / Lifts')
 footbridge(out,p+' / Footbridge')
 market_gate(out,p+' / Market Street')
