"""Local coachbuilder's interpretation of the longer wheelbase Lothian Geminis.
The Airlink and Majestic share underframes, axle spacing and the stepped front
mask, with different side glazing, seats and roof. Cab is on the +X side.
"""
from traffic_core import *

AQUA=colour('aqua');BLUE=colour('tourblue');GREY=colour('airgrey')
STRAW=colour('saffron');GOLD=colour('goldline');SILV=colour('strip')
ROUTE=colour('route');LED=colour('led');STAFF=colour('rail');DECK=colour('step')
RUB=colour('fibre');NAVY=colour('bluecloth')
X=1.275;SX=1.128;AY=7.233;BY=-2.793;U=1.561;AX=5.392
H=4.395;TOP=4.087;LEDGE=3.178;FLOOR=2.471
D0=5.993;D1=7.163;C0=3.481;C1=-2.478
def base(tour):return BLUE if tour else AQUA
def toe(tour):return BLUE if tour else GREY
def crown(tour):return STRAW if tour else SILV
def air(tour):return WHITE if tour else GOLD
def brand(tour):return STRAW if tour else GREY

def front_y(z):
 # Lower glass is set back from the overhanging destination box. A boot line
 # on the bumper turns upwards towards both flanks.
 return float(np.interp(z,(.174,.199,.255,.411,.662,.917,1.12,2.154,2.278,2.326,2.359,2.394,2.447,2.676,3.206,3.588,4.121,4.234,4.319,4.395),
                           (7.819,7.934,7.982,7.997,7.964,7.897,7.861,7.782,7.762,7.746,7.875,7.96,7.977,7.982,7.956,7.904,7.753,7.699,7.643,7.546)))
def rear_y(z):
 return float(np.interp(z,(.174,.232,.661,1.207,1.986,3.424,4.114,4.302,H),(-3.041,-3.096,-3.134,-3.123,-3.109,-3.104,-3.083,-3.043,-2.936)))
def bend(u,z,d,front=True):
 s=(1 if u>=0 else -1)
 t=1 if front else -1
 y=front_y(z)if front else rear_y(z)
 k=.086 if front else .039
 if abs(u)<=SX:
  return u,y+t*(d-k*(u/SX)**2),z
 a=(abs(u)-SX)/(U-SX)*pi*.5
 axis=AY if front else BY
 x=SX+(X-SX+d)*sin(a)
 return s*x,axis+(y-t*k-axis+t*d)*cos(a),z
def nose(u,z,d=0):return bend(u,z,d)
def tail(u,z,d=0):return bend(u,z,d,False)
def roof(x):
 q=min(1,abs(x)/X)
 return H-.134*q*q-.174*(1-max(0,1-q*q)**.5)
def roofend(u):return roof(bend(u,4.,.0)[0])
def slope(u):
 return .582+.086*min(1,max(0,(abs(u)-.314)/.898))
def screen_low(u):return .948+.237*max(0,min(1,(abs(u)-.357)/.853))
def screen_high(u):return 4.242-.077*min(1,(u/.811)**2)-.179*max(0,min(1,(abs(u)-.684)/.503))
def ringus():
 q=[0,.181,.314,.357,.554,.568,.731,.873,1.003,1.064,1.113,SX,1.161,1.203,1.277,1.342,1.393,1.461,1.517,U]
 return [-u for u in reversed(q[1:])]+q
def surf(m,fn,us,low,high,ma,d=.0,k=2):
 rows=[]
 for t in seq(0,1,k):
  p=[]
  for u in us:
   a=low(u)if callable(low)else low
   b=high(u)if callable(high)else high
   p.append(fn(u,a+(b-a)*t,d))
  rows.append(p)
 start=len(m.f)
 wavy(m,rows,ma,reverse=fn==nose)
 if ma=='traffic_coachscreen':
  for j in range(k):
   for i in range(len(us)-1):
    u=(us[i]-us[0])/(us[-1]-us[0]);v=(us[i+1]-us[0])/(us[-1]-us[0])
    m.uv[start+j*(len(us)-1)+i]=[(v,1-j/k),(u,1-j/k),(u,1-(j+1)/k),(v,1-(j+1)/k)]
def patch(m,fn,points,d,ma,area=.007):
 skin(m,fn,Polygon(points),d,ma,fn==nose,area)
def trace(m,fn,points,d,rad,ma,n=5,closed=False):
 piping(m,fn,points,d,rad,ma,n,closed=closed)
def bow(m,tour):
 # Wrapped lower panels. Dividing the front at actual changes of glass section
 # keeps the V-shaped lower windscreen free of a false horizontal frame.
 P=base(tour);Q=toe(tour);R=crown(tour);us=ringus()
 surf(m,nose,us,.183,.226,Q,k=2)
 surf(m,nose,us,.226,.433,Q,k=2)
 surf(m,nose,us,.433,slope,Q,k=2)
 surf(m,nose,us,slope,screen_low,P,k=3)
 trace(m,nose,[(u,slope(u))for u in us],.002,.012,air(tour),7)
 trace(m,nose,[(u,slope(u)-.017)for u in us],.002,.005,SEAL,6)
 for s in [-1,1]:
  def band(a,b):return sorted({s*a,s*b,*[u for u in us if a<s*u<b]})
  # Return panel behind the windscreen, smoked edge band, rubber seal.
  surf(m,nose,band(1.341,U),screen_low,2.322,SHADOW,k=7)
  surf(m,nose,band(1.152,1.341),screen_low,2.322,GLASS2,k=7)
  surf(m,nose,band(1.099,1.152),screen_low,2.322,DARK,k=7)
  trace(m,nose,[(s*1.1,z)for z in seq(screen_low(1.1),2.327,7)],.0,.009,SEAL)
  trace(m,nose,[(s*.624,.187),(s*.624,.331),(s*.626,.561),(s*.782,.938),(s*.871,1.068)],.005,.006,SEAL)
  trace(m,nose,[(s*.874,.733),(s*1.161,.774),(s*1.238,.861),(s*1.31,1.078),(s*1.515,1.13)],.003,.006,TRIM)
  # Headlight pods stand proud of the curved cladding.
  pod=[(s*u,z)for u,z in [(.849,.758),(1.142,.798),(1.213,.852),(1.281,1.07),(1.051,1.014),(.912,.919)]]
  patch(m,nose,pod,.006,P)
  trace(m,nose,pod,.009,.004,ALL,6,True)
  patch(m,nose,[(s*q,h)for q,h in[(.93,.909),(1.107,.946),(1.182,1.001),(1.091,.987)]],.011,DARK)
  f=facing(m,True)
  glass_light(f,s*1.062,.932,nose(1.062,.932)[1]+.019,.078)
  glass_light(f,s*1.016,.812,nose(1.016,.812)[1]+.017,.053,'traffic_reflector')
  f.poly(rounded(s*.951,.897,.126,.017,.008),7.79,7.846,AMBER)
  trace(m,nose,[(s*1.108,1.053),(s*1.212,1.078),(s*1.364,1.105),(s*1.521,1.115)],.004,.008,ALL)
 # Lower glass and black frit around all four edges.
 mid=sorted({-1.099,1.099,*[u for u in us if abs(u)<1.099]})
 def top_low(u):return screen_low(u)+.075
 surf(m,nose,mid,screen_low,top_low,DARK,k=1)
 surf(m,nose,mid,top_low,2.247,'traffic_coachscreen',k=7)
 surf(m,nose,mid,2.247,2.322,DARK,k=1)
 trace(m,nose,[(u,screen_low(u)+.002)for u in us],.003,.011,SEAL)
 trace(m,nose,[(u,top_low(u))for u in mid],.0,.009,TRIM)
 # Distinctive cantilevered destination box with a glazed front.
 for a,b in [(2.322,2.359),(2.359,2.394),(2.394,2.433)]:surf(m,nose,us,a,b,SHADOW,k=1)
 trace(m,nose,[(u,2.431)for u in us],.002,.009,DARK)
 surf(m,nose,mid,2.433,3.197,GLASS,k=4)
 surf(m,nose,mid,3.197,3.241,DARK,k=1)
 for s in [-1,1]:
  surf(m,nose,band(1.099,1.174),2.433,3.241,DARK,k=3)
  surf(m,nose,band(1.174,U),2.433,LEDGE,P,k=3)
  surf(m,nose,band(1.174,U),LEDGE,3.241,DARK,k=1)
  surf(m,nose,band(1.099,1.164),3.241,screen_high,DARK,k=4)
  surf(m,nose,band(1.164,1.394),3.241,screen_high,GLASS2,k=4)
  surf(m,nose,band(1.394,U),3.241,screen_high,SHADOW,k=4)
  trace(m,nose,[(s*1.099,z)for z in seq(2.433,screen_high(1.099),9)],.001,.011,SEAL,6)
 surf(m,nose,mid,3.241,screen_high,GLASS2,k=4)
 def crest(u):return screen_high(u)+.047
 surf(m,nose,us,screen_high,crest,DARK,k=1)
 surf(m,nose,us,crest,roofend,R,k=3)
 trace(m,nose,[(u,crest(u))for u in us],.004,.007,TRIM)
 # Route curtain with separate digit board, behind the curved glass.
 facing(m,True).block(-1.162,1.162,2.372,3.217,7.627,7.842,DARK)
 f=facing(m,True,7.847)
 f.block(-1.023,1.024,2.601,2.996,-.016,.012,PLASTIC)
 f.block(.303,.323,2.616,2.988,.01,.017,DARK)
 for z in [2.583,2.992]:f.block(-1.092,1.092,z,z+.011,-.011,.016,TRIM)
 if tour:
  f.sign('Majestic Tour',-.052,.022,2.803,1.848,.206,ROUTE,font='sans',extrude=.0013)
 else:
  f.sign('EXPRESS',-.08,.017,3.071,1.051,.121,ROUTE,font='narrow',extrude=.001)
  f.sign('City',-.355,.023,2.803,1.041,.219,LED,font='sans',extrude=.0016)
  f.sign('100',.651,.024,2.801,.666,.277,LED,font='sans',extrude=.0018)
  f.sign('24  HOURS  A  DAY',-.029,.017,2.504,1.254,.092,ROUTE,font='narrow',extrude=.001)
 f.sign('246'if tour else '503',.962,.017,2.499,.128,.058,ALL,font='sans',extrude=.0008)
 # System badge, plated bumper and the two stalks parked high on the glass.
 f=facing(m,True)
 f.sign('VOLVO',0,7.903,.981,.221,.036,ALL,font='sans',tracking=1.112,extrude=.001)
 if tour:
  f.sign('MAJESTIC',0,7.931,.862,.579,.086,WHITE,font='sans',extrude=.001)
  f.sign('TOUR',0,7.957,.705,.402,.074,WHITE,font='sans',extrude=.001)
  f.block(-.294,.293,.761,.779,7.894,7.956,STRAW)
 else:
  f.sign('Airlink',.061,7.959,.761,.401,.087,WHITE,font='light',extrude=.001)
  disc(f,-.219,.76,7.947,.066,GOLD,.009,18)
  f.beam((-.285,.751),(-.142,.787),7.956,7.969,.017,WHITE)
  f.beam((-.221,.769),(-.226,.818),7.957,7.969,.014,WHITE)
  f.beam((-.232,.768),(-.254,.701),7.957,7.969,.012,WHITE)
  patch(m,nose,[(-.198,.581),(-.156,.525),(.156,.525),(.198,.581)],.012,AQUA)
  for x in [-.111,-.05,.051,.11]:trace(m,nose,[(x,.566),(x*.904,.538),(x*.6,.566)],.017,.004,SILV)
 # High-mounted wiper linkages.
 for s in [-1,1]:
  a=nose(s*.669,2.268,.017);b=nose(s*.524,2.143,.047);c=nose(s*.322,2.113,.053)
  m.rod(nose(s*.669,2.268,-.003),a,.031,TRIM,8)
  m.rod(a,b,.011,SEAL,6);m.rod(b,c,.012,TRIM,6)
  trace(m,nose,[(v,2.109+.036*(s*v-.338))for v in seq(-.124*s,.834*s,6)],.046,.013,SEAL,7)
def mirrors(m):
 # Long yellow kerb-view arms and narrow offside mirrors. Housings, metal rods
 # and actual reflecting faces are connected to the A-pillars.
 for s in [-1,1]:
  v=7.27 if s>0 else 7.343
  p=1.472 if s>0 else 1.486
  f=facing(m,False,v)
  f.poly(rounded(s*p,2.017,.151,.361,.049),-.085,.017,TRIM)
  f.poly(rounded(s*p,2.017,.129,.338,.044),.015,.021,SEAL)
  f.poly(rounded(s*p,2.064,.115,.224,.038),.02,.024,TIN)
  f.poly(rounded(s*p,1.899,.115,.074,.023),.02,.024,ALL)
  m.pipe([(s*1.24,v-.31,2.426),(s*1.295,v-.28,2.445),(s*p,v-.048,2.442),(s*p,v+.019,2.403),(s*p,v+.019,2.137)],.017,TRIM,7)
  m.pipe([(s*1.24,v-.313,2.293),(s*1.348,v-.251,2.28),(s*p,v+.019,2.327)],.016,TRIM,7)
  m.xyzbox((1.234*s-.039,v-.373,2.251),(1.234*s+.039,v-.251,2.483),SEAL)
def quarter(m,tour):
 q=toe(tour);p=base(tour);R=crown(tour);us=ringus()
 # Rear fascia, convoy lights, engine hatch and upper-deck window.
 surf(m,tail,us,.183,.228,q,k=2)
 surf(m,tail,us,.228,.644,q,k=2)
 surf(m,tail,us,.644,1.201,p,k=3)
 surf(m,tail,us,1.201,2.264,brand(tour),k=3)
 surf(m,tail,us,2.264,LEDGE,brand(tour),k=2)
 surf(m,tail,us,LEDGE,3.243,TRIM,k=1)
 mid=sorted({-1.063,1.063,*[u for u in us if abs(u)<1.063]})
 surf(m,tail,mid,3.243,4.142,GLASS2,k=4)
 surf(m,tail,mid,4.142,4.188,DARK,k=1)
 for s in [-1,1]:
  band=sorted({s*1.063,*[u for u in us if s*u>1.063]})
  surf(m,tail,band,3.243,lambda u:min(4.188,roofend(u)-.015),brand(tour),k=3)
 surf(m,tail,us,lambda u:min(4.188,roofend(u)-.015),roofend,R,k=2)
 f=facing(m)
 # Louvered engine casing, rear access panels, hinges and cutouts.
 f.poly(rounded(0,1.499,1.976,1.562,.032),3.015,3.138,SEAL)
 f.poly(rounded(0,1.499,1.949,1.535,.027),3.137,3.144,brand(tour))
 f.block(-.849,.849,1.345,2.18,3.142,3.151,SHADOW)
 for z in seq(1.378,2.183,16):
  f.section(-.851,.851,[(3.145,z-.016),(3.176,z-.036),(3.182,z-.024),(3.17,z-.012),(3.149,z+.004)],brand(tour))
 for q in [-.544,0,.544]:f.block(q-.011,q+.011,1.349,2.182,3.148,3.161,TRIM)
 for s in [-1,1]:
  f.poly(rounded(s*1.123,1.347,.209,.978,.078),2.942,3.115,TRIM)
  for z,ma in [(1.661,AMBER),(1.448,RED),(1.233,'traffic_reflector'),(1.022,'traffic_tail')]:
   disc(f,s*1.123,z,3.124,.079,SEAL,.019,17)
   disc(f,s*1.123,z,3.133,.067,ma,.019,17)
   disc(f,s*1.123,z,3.146,.044,ma,.015,15)
  disc(f,s*1.089,.508,3.109,.051,'traffic_tail',.026,17)
  f.block(s*.771-.05,s*.771+.05,.769,.814,3.138,3.171,'traffic_steel')
  f.rod((s*.894,3.184,.814),(s*.894,3.184,1.088),.011,ALL,6)
  f.block(s*.867-.044,s*.867+.044,1.084,1.115,3.14,3.188,TRIM)
  f.poly(rounded(.734*s,4.24,.154,.039,.013),2.901,3.052,'traffic_tail')
 f.block(-.839,.839,2.338,3.084,3.053,3.118,TRIM)
 f.block(-.807,.807,2.372,3.054,3.113,3.124,SHADOW)
 f.sign('MAJESTIC TOUR'if tour else'City   100',0,3.132,2.713,1.344,.218,ROUTE if tour else LED,font='sans',extrude=.0018)
 f.sign('Edinburgh Bus Tours'if tour else'Airlink',0,3.151,1.048,1.292,.128,WHITE,font='sans',tracking=1.063,extrude=.0012)
 f.sign('246'if tour else '503',.743,3.161,.878,.144,.057,WHITE,font='sans',extrude=.001)
 f.poly(rounded(0,4.092,.52,.049,.024),3.008,3.107,TRIM)
 f.poly(rounded(0,4.092,.468,.036,.016),3.1,3.111,RED)
def hood(m,tour):
 # Front and rear return pieces meet the crowned roof at the same points.
 q=crown(tour);us=ringus()
 for fn,y,r in [(nose,AY,True),(tail,BY,False)]:
  # One shared pin at either end of the taper. The first and last
  # strips close with triangles at the rain gutter.
  last=None;first=len(m.f)
  for t in (0,.3,.73,1):
   row=[]
   for j,u in enumerate(us):
    if last and j in (0,len(us)-1):
     row.append(last[j]);continue
    x,b,z=fn(u,roofend(u))
    row.append(len(m.v));m.v.append((x,y+(b-y)*t,z))
   if last:
    for j in range(1,len(row)):
     face=tuple(dict.fromkeys((last[j-1],last[j],row[j],row[j-1])))
     m.indices(face if r else face[::-1],q)
   last=row
  smooth(m,first)
 def canopy(l,r,sky=False):
  xs=sorted({0.,*[(1 if u>0 else -1)*abs(nose(u,4.)[0])for u in us if abs(u)>.4]})
  def sweep(x,z,d=0):return x,z,roof(x)+d
  span=.353
  for s in [-1,1]:
   leg=sorted({s*span,*[x for x in xs if x*s>span]})
   grid(m,sweep,leg,[l,r],q)
  if sky:
   a=l+.416;b=r-.43
   for c,d in [(l,a),(b,r)]:grid(m,sweep,[-span,span],[c,d],q)
   grid(m,sweep,[-span,span],[a,b],GLASS2)
   for x in [-span,span]:m.pipe([(x,v,roof(x))for v in [a,b]],.018,SEAL,6)
   for y in [a,b]:m.pipe([(x,y,roof(x))for x in [-span,span]],.018,SEAL,6)
  else:grid(m,sweep,[-span,0,span],[l,r],q)
 if tour:
  canopy(C0,AY,True);canopy(BY,C1)
  for y,dy in [(C0,.057),(C1,-.049)]:
   ax=[nose(u,4.)[0]for u in us]
   wavy(m,[[(x,y,roof(x)-dz)for x in ax]for dz in (0,.047)],BLUE,reverse=y<0)
   wavy(m,[[(x,y+d,roof(x)-.047)for x in ax]for d in (0,dy)],BLUE,reverse=y>0)
 else:
  canopy(BY,AY)
  # Roof lights and twin vent pods in the high-angle view.
  for i,y in enumerate([-1.584,1.508,5.124]):
   w=.94 if i==1 else .796;h=1.47 if i==1 else .813
   m.solid(rounded(0,y,w,h,.093),H-.117,H+.049,TRIM)
   m.solid(rounded(0,y,w-.045,h-.038,.094),H+.046,H+.063,SILV)
   if i!=1:m.solid(rounded(0,y,w-.112,h-.12,.083),H+.061,H+.07,'traffic_roofglass')
   else:
    for d in seq(y-.582,y+.58,13):m.xyzbox((-.351,d-.008,H+.061),(.351,d+.008,H+.079),PLASTIC)
  for y in [-2.056,5.945]:
   m.lathe((.394,y),[(H-.035,.101),(H+.011,.11),(H+.079,.071),(H+.087,.032)],SILV,11)
 for s in [-1,1]:
  m.ball((s*.873,6.877,roof(.873)+.004),.071,'traffic_reflector',10,5,rz=.032)

def film(m,s,g,d,ma):
 # Glazed and painted metal skins share a physical coordinate system along
 # both sides. Small offsets represent vinyl, window seals and plated strips.
 def loc(y,z,h):return s*(X+h),y,z
 skin(m,loc,g,d,ma,s<0,area=0,smoothing=False)
def broadcoat(m,s,tour):
 f=flank(m,s,s*X)
 a=AY if s>0 else D0
 P=base(tour);Q=brand(tour);D=toe(tour)
 # Real wheel arches with lined backs and tapered skirt returns.
 outer=box(BY,.183,a,1.197)
 for y in [0.,AX]:
  radius=.554
  arcpts=arc(y,.481,radius,23,pi,0)
  opening=[(y-radius,.164),*arcpts,(y+radius,.164)]
  outer=outer.difference(Polygon(opening))
  p=[(s*X,u,z)for u,z in opening]
  r=[(s*.714,u,z)for u,z in opening]
  wavy(m,[p,r],SHADOW,reverse=s>0)
  film(m,s,Polygon(opening),.714-X,SHADOW)
  m.pipe(p,.012,P,7)
  m.pipe([(s*(X-.013),u,z)for u,z in opening],.014,SEAL,5)
  m.rod((s*.692,y,.476),(s*.843,y,.476),.169,SHADOW,11)
  f.block((y-.584)*s-.023,(y-.584)*s+.023,.119,.429,-.298,-.016,RUBBER)
 film(m,s,outer,0,P)
 # Chassis skirt colour sweeps around the lower flank, clipped to the arches.
 if tour:
  body=Polygon([(BY,.63),(4.012,.63),(4.621,1.202),(BY,1.202)]).intersection(outer)
  film(m,s,body,.002,STRAW)
  line=LineString([(BY,.617),(4.018,.617),(4.641,1.202)]).buffer(.012,cap_style=2,join_style=2)
  film(m,s,line.intersection(outer),.0026,WHITE)
 else:
  aft=Polygon([(BY,1.197),(BY,.986),(4.126,.986),(4.261,1.197)]).intersection(outer)
  film(m,s,aft,.0017,GREY)
  stripe=LineString([(BY,.672),(3.871,.672),(3.616,.416),(1.876,.416)]).buffer(.025,cap_style=2,join_style=2)
  film(m,s,stripe.intersection(outer),.0025,GOLD)
  if s>0:
   edge=Polygon([(6.018,.182),(6.433,.668),(AY,.668),(AY,.182)]).intersection(outer)
   film(m,s,edge,.002,GREY)
   film(m,s,LineString([(6.018,.186),(6.433,.668),(AY,.668)]).buffer(.016,cap_style=2,join_style=2).intersection(outer),.003,GOLD)
 # Hinges, inspection doors and indicator lenses. Separation lines terminate
 # at the edges of the moulding, not through the wheel wells.
 for y in [-2.496,-1.195,.827,2.172,3.873,4.701,5.962]:
  if y+.006>=a:continue
  film(m,s,box(y-.003,.213,y+.003,1.189).intersection(outer),.004,TRIM)
 for z in [.274,.816]:film(m,s,box(BY,z-.003,a,z+.003).intersection(outer),.004,TRIM)
 for y in [-2.303,-.776,1.121,3.638,4.561]:
  f.poly(rounded(s*y,.837,.116,.043,.019),.002,.011,TRIM)
  f.poly(rounded(s*y,.837,.093,.031,.014),.008,.019,AMBER)
  f.block(s*y-.042,s*y+.042,.894,.912,.001,.015,ALL)
 # Rear cooling bank is open behind each grille.
 for lo,hi in [(.511,1.135),(1.277,1.985)]if s>0 else[(.773,1.339)]:
  u=s*-2.492
  f.block(u-.243,u+.243,lo,hi,.002,.008,SHADOW)
  n=int((hi-lo)/.063)
  for z in seq(lo+.033,hi,n):
   f.section(u-.244,u+.244,[(.006,z-.023),(.019,z-.028),(.022,z-.016),(.008,z+.001)],D if lo<.8 else Q)
 # Mid-height, engraved belt above the lower saloon glazing.
 film(m,s,box(BY,1.197,-2.165,2.348),0,Q)
 b=D0 if s<0 else AY
 for z in (1.193,2.347):
  l,h=sorted([-2.17*s,b*s]);f.block(l,h,z-.018,z+.021,-.043,.006,TRIM)
 # Windows along the lower saloon. The forward offside has driver glass and a
 # split stairwell. The nearside forms a through-glazed pair of folding doors.
 if s<0:
  cuts=[-2.167,-.803,.577,1.838,3.181,4.582,D0]
 else:
  cuts=[-2.167,-.803,.577,1.838,3.181,4.582,AX+.611,AY]
 for i,(y0,y1)in enumerate(zip(cuts,cuts[1:])):
  l,r=sorted((s*y0,s*y1))
  h=2.347;z=1.204
  if y1==AY:z=1.196
  f.panel(l,r,z,h,-.011,GLASS2 if i<4 else GLASS)
  f.block(l-.026,l+.024,z,h,-.074,.004,TRIM)
  f.block(r-.026,r+.024,z,h,-.074,.004,TRIM)
  if i<4:
   f.block(l,r,2.097,2.133,-.043,-.001,TRIM)
   f.block(l+.092,l+.219,2.201,2.246,-.016,.0,SEAL)
  if s>0 and y1==AY:
   f.block(l+.479,l+.507,z,2.357,-.041,.0,TRIM)
   f.windowframe(l+.252,1.483,.315,.366,.024,-.016,.01,ALL)
   f.sign('503'if not tour else'246',l+.911,.011,1.263,.143,.064,WHITE,font='sans',extrude=.0009)
  if s<0 and y1==D0 and not tour:
   f.block(l+.031,r-.031,2.024,2.324,-.124,-.019,TRIM)
   f.sign('100   City',.5*(l+r),-.014,2.176,1.132,.143,ROUTE,font='sans',extrude=.001)
 # The offside service continues from the waist into the stair glass. Its
 # coloured return is clipped at the corners of the driver opening.
 if s>0:
  a,b=(4.286,1.186),(5.004,2.358)
  fill=Polygon([(4.09,1.184),(4.711,1.184),(5.428,2.355),(4.815,2.358)])
  film(m,s,fill,.007,GREY if not tour else BLUE)
  for x in [.038,.087]:
   f.beam((a[0]+x,a[1]),(b[0]+x,b[1]),.004,.009,.046,GOLD if not tour else SILV)
  f.beam((a[0]+.112,.988),(a[0]+.239,1.221),.002,.007,.037,GOLD if not tour else SILV)
 # Mid-height panel extends into the cab. Inset diagonal stair window is
 # glazed through to the stair stringer.
 middle=box(BY,2.348,AY,LEDGE)
 if s>0:
  window=Polygon([(3.749,2.324),(4.279,3.192),(5.145,3.192),(5.656,2.324)])
  film(m,s,middle.intersection(window),-.012,GLASS2)
  middle=middle.difference(window)
  for pts in [[(3.742,2.348),(4.277,3.178)],[(5.651,2.348),(5.14,3.178)]]:
   f.beam(pts[0],pts[1],-.054,.004,.052,TRIM)
 film(m,s,middle,.0,Q)
 if s>0 and not tour:
  f.block(-2.737,-2.205,2.427,2.888,.0,.008,SHADOW)
  for z in seq(2.449,2.889,8):
   f.section(-2.742,-2.193,[(.006,z-.023),(.017,z-.025),(.021,z-.015),(.008,z+.001)],GREY)
 a=4.221 if s<0 else 5.691
 b=a+.548 if s<0 else a-.475
 edge=Polygon([(a,2.344),(b,LEDGE),(AY,LEDGE),(AY,2.344)])
 film(m,s,middle.intersection(edge),.002,P)
 line=LineString([(a,2.343),(b,LEDGE-.035),(AY,LEDGE-.035)]).buffer(.018,cap_style=2,join_style=2)
 film(m,s,middle.intersection(line),.003,air(tour))
 l,r=sorted([BY*s,AY*s]);f.block(l,r,LEDGE-.009,LEDGE+.013,-.046,.008,TRIM)
 # The fully glazed Airlink upper saloon and the short framed screens beside
 # the open deck on the sightseeing chassis.
 if tour:
  spans=[(BY,C1,TOP),(C1,C0,3.446),(C0,AY,TOP)]
 else:
  spans=[(BY,AY,TOP)]
 for start,end,z in spans:
  n=max(1,round((end-start)/1.318))
  for j in range(n):
   a=start+(end-start)*(j/n);b=start+(end-start)*((j+1)/n)
   l,r=sorted((a*s,b*s))
   f.panel(l,r,LEDGE,z,-.008,GLASS if tour else GLASS2)
   for u in (l,r):f.block(u-.018,u+.018,LEDGE,z,-.061,.004,DARK)
   f.block(l,r,z-.034,z,-.046,.006,TRIM)
   f.block(l,r,LEDGE,LEDGE+.032,-.038,.002,SEAL)
   if z==TOP and r-l>.638:
    f.block(l+.071,l+.217,z-.117,z-.059,-.012,.001,DARK)
    f.block(l+.123,l+.152,z-.109,z-.067,-.001,.003,WHITE)
  if z!=TOP:
   l,r=sorted((start*s,end*s))
   f.rod((l,-.041,z+.109),(r,-.041,z+.109),.022,ALL,9)
   for u in seq(l+.036,r-.036,n):f.rod((u,-.042,z-.012),(u,-.041,z+.113),.016,ALL,7)
   for y,d in [(C0,-1),(C1,1)]:
    tri=Polygon([(y,z),(y+d*.392,z),(y,TOP)])
    film(m,s,tri,-.008,GLASS2)
    f.beam((s*y,TOP),(s*(y+d*.392),z),-.037,.009,.045,TRIM)
    f.block(s*y-.034,s*y+.034,z,TOP,-.069,.005,TRIM)
    f.rod((s*y,-.034,TOP-.006),(s*(y+d*.401),-.034,z),.012,ALL,7)
def doors(m):
 # Nearside only. Double leaf with push bars, glazing and a full-width entrance
 # behind the moving panels.
 f=flank(m,-1,-X)
 a=-D1;b=-D0;u=.5*(a+b)
 f.block(-AY,a,.182,2.339,-.074,.002,SEAL)
 f.block(b,b+.031,.184,2.345,-.084,.001,SEAL)
 f.block(a,b,.181,.267,-.189,.002,TRIM)
 f.block(a,b,2.282,2.376,-.213,.008,TRIM)
 for l,r in [(a,u),(u,b)]:
  c=.5*(l+r)
  f.panel(l,r,.239,2.303,-.008,GLASS2)
  f.windowframe(c,.221,r-l,2.121,.05,-.061,.006,SHADOW)
  f.block(l,r,1.048,1.107,-.047,.004,TRIM)
  f.rod((c,-.117,.537),(c,-.117,1.988),.014,STAFF,7)
  for z in [.537,1.264,1.979]:f.rod((c,-.129,z),(r-.012,-.043,z),.015,STAFF,7)
  for z in (.479,1.471,2.168):
   f.block(r-.063,r-.011,z-.039,z+.042,-.018,.019,TRIM)
   disc(f,r-.039,z,.022,.009,ALL,.013,7)
  f.sign('PUSH',c,.004,1.157,.173,.038,WHITE,font='sans',extrude=.0009)
 f.poly(rounded(a+.167,.661,.144,.216,.009),-.009,.001,WHITE)
 f.sign('FARES',a+.167,.003,.731,.119,.024,PLASTIC,font='sans',extrude=.0007)
 for z in seq(.587,.698,5):f.block(a+.115,a+.226,z,z+.008,.0,.003,TRIM)
 m.xyzbox((-X+.043,D0+.023,.204),(-.607,D1,.318),SHADOW)
 m.xyzbox((-X+.044,D0+.038,.314),(-1.153,D1,.328),STAFF)
 # Wheelchair and assistance symbols in relief on the edge pillar.
 for z in [.332,.492,.652]:
  disc(f,-7.195,z,.009,.055,BLUE,.017,13)
  disc(f,-7.195,z+.026,.015,.01,WHITE,.011,8)
  f.tube([(-7.195,z+.014),(-7.193,z-.011),(-7.167,z-.011),(-7.161,z-.029)],.016,.005,WHITE,5)
  f.tube(arc(-7.199,z-.016,.021,9,.505*pi,1.935*pi),.016,.004,WHITE,5)

def crest(f,u,z,d,r):
 # Crown on the route badge, with actual negative spaces between the arches.
 def pos(x,y):return u+r*x,z+r*y
 f.beam(pos(-.59,-.417),pos(.59,-.417),d,d+.002,.124*r,WHITE)
 f.beam(pos(0,.359),pos(0,.739),d,d+.002,.086*r,WHITE)
 f.beam(pos(-.193,.568),pos(.193,.568),d,d+.002,.094*r,WHITE)
 for s in [-1,1]:
  pts=[(0,-.209),(0,.222),(.233,.342),(.531,.369),(.765,.259),(.793,.082),(.693,-.119),(.548,-.236),(.241,-.246),(0,-.203)]
  for p,q in zip(pts,pts[1:]):f.beam(pos(s*p[0],p[1]),pos(s*q[0],q[1]),d,d+.002,.086*r,WHITE)
def pictogram(f,k,u,z,d,r=.112):
 def p(a,b):return u+a*r,z+b*r
 def line(a,b,w=.066,c=WHITE):f.beam(p(*a),p(*b),d,d+.001,w*r,c)
 def face(pts,c=WHITE):
  f.poly(Polygon([p(*v)for v in pts]),d,d+.001,c,backside=False)
 if k==0: # New Town sash and dentil cornice
  face([(-.443,-.638),(.443,-.638),(.443,.476),(-.443,.476)])
  for x in (-.333,-.095,.139):
   for y in (-.571,-.234,.107):
    face([(x,y),(x+.16,y),(x+.16,y+.259),(x,y+.259)],BLUE)
  line((-.552,.563),(.552,.563),.122)
 elif k==1: # daisy and stem
  line((0,-.637),(0,.081),.097)
  for i in range(7):
   a=i*tau/7;v=cos(a);w=sin(a)
   line((.159*v,.218+.159*w),(.45*v,.218+.45*w),.144)
  disc(f,u,z+.219*r,d+.002,.094*r,WHITE,.003,9)
  face([(0,-.402),(.414,-.148),(.293,-.409),(0,-.564)])
 elif k==2:
  face([(-.703,-.278),(.749,-.105),(.433,-.47),(-.463,-.591)])
  for x in [-.426,-.117,.123]:
   line((x,-.244),(x,.051),.162)
  line((-.255,.07),(-.255,.622),.061)
  line((-.424,.424),(-.066,.424),.057)
  line((-.61,.012),(.348,.087),.056)
 elif k==3:crest(f,u,z,d,r)
 elif k==4:
  for q in [-1,1]:line((-.476,q*.454),(.476,-q*.454),.174)
 elif k==5:
  face([(-.633,-.46),(.653,-.46),(.596,.209),(.252,.151),(.238,.493),(-.286,.501),(-.314,.196),(-.599,.251)])
  for x in [-.452,-.126,.132,.392]:line((x,.074),(x,-.209),.077,BLUE)
 elif k==6: # park and three arches
  for x in [-.799,-.179,.441]:
   line((x,-.264),(x,.204),.202)
   line((x-.164,.226),(x+.128,.226),.383)
  line((-.964,.442),(.617,.442),.059)
  line((-.45,.49),(-.45,.782),.074)
 elif k==7:
  face([(-.921,-.361),(.869,-.361),(.869,.502),(.261,.502),(.131,.693),(-.183,.693),(-.317,.502),(-.921,.502)])
  for x in [-.796,-.446,-.071,.302,.594]:line((x,-.267),(x,.317),.149,GREY)
 elif k==8:
  for x in [-.593,-.16,.257]:
   f.tube(arc(u+x*r,z-.13*r,.209*r,6,0,pi),d,.059*r,WHITE,4)
   line((x-.211,-.123),(x-.211,-.355))
  for x in [-.78,.553]:
   line((x,-.271),(x,.499),.104)
   line((x-.082,.395),(x,.722),.088)
   line((x+.082,.395),(x,.722),.088)
  line((-.78,.412),(.553,.412),.091)
 elif k==9:
  line((-.446,-.412),(-.41,.518),.127)
  for a in [.19,.447,1.037,1.965,2.826,3.52]:
   line((-.419,.521),(-.419+.517*cos(a),.521+.317*sin(a)),.093)
  face([(.061,-.317),(.166,.119),(.597,.131),(.796,-.164),(.474,-.172),(.319,-.383),(.162,-.238)])
 else:
  face([(-.516,-.632),(-.321,-.61),(-.354,.471),(-.217,.732),(-.653,.747),(-.473,.457)])
  line((.15,-.246),(.762,.552),.106)
  line((.063,.191),(.472,.124),.084)
  line((.444,.13),(.536,-.302),.092)
  line((-.012,-.135),(.262,-.361),.096)
def route_film(m,tour,s):
 f=flank(m,s,s*X)
 if tour:
  l,r=(-4.057,2.362)if s<0 else(-2.355,3.608)
  labs=[('GEORGIAN','NEW TOWN'),('ROYAL BOTANIC','GARDEN EDINBURGH'),('THE ROYAL','YACHT BRITANNIA'),('PALACE OF','HOLYROODHOUSE'),('SCOTTISH','PARLIAMENT'),('EDINBURGH','OLD TOWN')]
  f.block(l,r,2.887,2.917,.001,.004,WHITE)
  f.block(l,r,2.893,2.911,.003,.006,BLUE)
  for i,u in enumerate(seq(l,r,len(labs)-1)):
   disc(f,u,2.902,.006,.139,WHITE,.004,18)
   disc(f,u,2.902,.008,.13,BLUE,.004,18)
   pictogram(f,i,u,2.903,.009,.128)
   for j,text in enumerate(labs[i]):
    f.sign(text,u,.008,2.665-j*.103,1.099,.068,BLUE,font='sans',tracking=1.013,extrude=.0008)
  # Two-line tour crest immediately above the doors.
  u=(-5.979 if s<0 else 6.354)
  crest(f,u,3.031,.007,.089)
  f.sign('MAJESTIC',u,.01,2.863,1.041,.102,WHITE,font='sans',extrude=.001)
  for d in [-1,1]:f.block(u+d*.351-.13,u+d*.351+.124,2.653,2.678,.002,.009,STRAW)
  f.sign('TOUR',u,.01,2.669,.395,.084,WHITE,font='sans',extrude=.001)
  u=1.498*s
  f.tube(arc(u,.946,.162,19,0,tau)[:-1],.004,.006,WHITE,5,closed=True)
  f.sign('HOP ON',u,.009,1.022,.654,.087,BLUE,font='sans',extrude=.0009)
  f.sign('HOP OFF',u,.01,.886,.717,.084,BLUE,font='sans',extrude=.0009)
  # Headphone pictogram and small language flags.
  u=3.017*s
  for i in range(2):
   for j in range(5):
    y=u+(j-2)*.157;z=1.035-i*.107
    a,b,c=[(colour('flagred'),WHITE,BLUE),(BLUE,WHITE,BLUE),(DARK,colour('flagred'),YEL),(BLUE,WHITE,colour('flagred')),(GOLD,colour('flagred'),BLUE),(colour('flagred'),YEL,colour('flagred')),(colour('flaggreen'),WHITE,colour('flagred')),(WHITE,BLUE,colour('flagred')),(WHITE,colour('flagred'),WHITE),(colour('flagred'),YEL,colour('flagred'))][i*5+j]
    for p,col in enumerate([a,b,c]):
     if j%2:f.block(y-.069+p*.046,y-.023+p*.046,z-.041,z+.04,.002,.005,col)
     else:f.block(y-.069,y+.069,z-.041+p*.027,z-.014+p*.027,.002,.005,col)
    if j==1 and not i:
     for v in [-1,1]:f.beam((y-.065,z-v*.036),(y+.065,z+v*.036),.005,.006,.011,WHITE)
  y=u-.523
  f.tube(arc(y,.98,.068,11,0,pi),.005,.005,BLUE,5)
  for d in [-1,1]:f.block(y+d*.071-.011,y+d*.071+.011,.916,.984,.002,.007,BLUE)
 else:
  l,r=(-3.735,1.989)if s<0 else(-1.998,3.576)
  pts=[(v,2.696+.049*sin((v-l)*2.649)+.037*cos((v-l)*3.519))for v in seq(l-.378,r+.27,67)]
  for a,b in zip(pts,pts[1:]):f.beam(a,b,.002,.005,.023,WHITE)
  for i,(lab,y)in enumerate(zip(['WAVERLEY','SHANDWICK','HAYMARKET','EDINBURGH ZOO','AIRPORT'],seq(l,r,4))):
   z=2.696+.049*sin((y-l)*2.649)+.037*cos((y-l)*3.519)
   pictogram(f,i+6,y,z+.117,.006,.198)
   f.sign(lab,y,.007,z-.109,1.081,.056,WHITE,font='sans',extrude=.0009)
  u=(-5.895 if s<0 else 6.427)
  disc(f,u-.376,2.773,.008,.112,GOLD,.006,17)
  f.beam((u-.491,2.725),(u-.243,2.834),.007,.011,.017,WHITE)
  f.beam((u-.447,2.86),(u-.322,2.676),.007,.011,.017,WHITE)
  f.sign('Airlink',u+.127,.012,2.773,.733,.143,WHITE,font='light',extrude=.0014)
 # Fleet number and legal lettering just ahead of the drive axle.
 y=4.412*s
 f.sign('Lothian Buses',y,.009,.515,.488,.039,WHITE,font='sans',extrude=.0007)
 f.sign('Edinburgh  EH7',y,.009,.458,.435,.03,WHITE,font='sans',extrude=.0007)
 for i in range(6):
  u=s*(-2.701+.103*i)
  f.block(u-.029,u+.029,2.318,2.331,.0,.004,ALL)

def structure(m):
 # One low-floor chassis. The upper floor has an actual cut-out for the
 # stairwell and a continuous projecting nose beneath the forward bench.
 m.xyzbox((-1.174,-2.994,.192),(1.173,-.557,1.211),SHADOW)
 m.xyzbox((-.691,-2.794,.204),(.697,7.881,.404),SHADOW)
 m.xyzbox((-1.219,.581,.192),(1.213,4.804,.314),SHADOW)
 m.xyzbox((-1.243,5.942,.251),(1.217,7.259,.327),SHADOW)
 m.xyzbox((-1.248,-1.994,1.125),(1.246,.309,1.182),DECK)
 m.xyzbox((-1.249,.588,.366),(1.243,4.802,.401),DECK)
 m.xyzbox((-.722,.475,.365),(.714,5.953,.401),DECK)
 m.xyzbox((-1.233,5.911,.296),(1.225,7.26,.329),DECK)
 for i in range(4):
  z=.433+i*.188
  m.xyzbox((-.791,.227,z-.173),(.794,1.247-i*.193,z),DECK)
  m.xyzbox((-.792,1.205-i*.193,z-.007),(.795,1.248-i*.193,z+.005),STAFF)
 for s in [-1,1]:
  for y in [0.,AX]:
   x=s*.982
   m.xyzbox((x-.252,y-.559,1.04),(x+.252,y+.557,1.128),TRIM)
   for d in [-1,1]:m.xyzbox((x-.248,y+d*.552-.016,.353),(x+.248,y+d*.552+.016,1.124),TRIM)
   m.xyzbox((x-.253,y-.562,1.093),(x+.252,y+.557,1.147),DECK)
  x=s*1.171
  m.xyzbox((x-.064,-2.146,1.029),(x+.064,5.953,1.183),PLASTIC)
  m.xyzbox((x-.065,-2.134,1.159),(x+.066,5.947,1.193),DECK)
  for l,r in ([(-2.727,3.789),(5.681,7.36)]if s>0 else[(-2.727,7.36)]):
   m.xyzbox((x-.064,l,2.491),(x+.064,r,3.161),TRIM)
  m.xyzbox((x-.066,-2.708,3.137),(x+.066,7.375,3.174),DECK)
  m.rod((s*.622,-2.116,2.229),(s*.622,3.549,2.229),.016,STAFF,7)
  for y in [-1.773,.729,2.618,3.486]:
   m.rod((s*.622,y,2.229),(s*.622,y,2.4),.016,STAFF,6)
   m.rod((s*.366,y,1.089 if y<.66 else .409),(s*.366,y,2.257),.017,STAFF,7)
   m.rod((s*.366,y,2.263),(s*.622,y,2.229),.016,STAFF,6)
 # Stair stringer on the driver side. Bottom at the boarding platform.
 floor=box(-1.244,-3.038,1.243,7.562).difference(box(.337,3.929,1.263,6.03))
 m.solid(floor,2.344,FLOOR,DECK)
 # The lower flight starts aft of the offside steer wheel. The stringer
 # clears the axle at full height without blocking the rim from outside.
 for i in range(11):
  y=3.941+i*.19;z=.379+(i+1)*.19
  m.xyzbox((.304,y,z-.227),(1.141,y+.191,z),DECK)
  m.xyzbox((.307,y-.004,z-.011),(1.137,y+.024,z+.004),STAFF)
  if i>4 and z-.227>1.11:m.xyzbox((.314,y,1.111),(1.129,y+.19,z-.211),TRIM)
  if i<5:m.xyzbox((.316,y,.407),(1.135,y+.189,z-.126),TRIM)
 m.pipe([(.312,3.978,1.122),(.311,4.027,1.284),(.311,5.925,3.282),(.311,6.058,3.341),(.311,6.083,3.265),(.311,6.083,2.426)],.021,STAFF,8)
 m.pipe([(1.045,4.081,1.322),(1.046,5.957,3.252),(1.061,6.085,3.289)],.019,STAFF,7)
 for y,z in [(4.224,1.505),(4.896,2.216),(5.522,2.846),(5.993,3.294)]:
  for x in (.313,1.045):m.rod((x,y,z-.84),(x,y,z),.017,STAFF,6)
 m.xyzbox((.331,5.987,.371),(1.227,6.041,2.326),SEAL)
 m.rod((.31,5.974,.407),(.31,5.974,2.426),.019,STAFF,7)
 for y in [5.95,6.239]:
  m.rod((-1.061,y,.329),(-1.056,y,2.395),.017,STAFF,7)
 m.rod((-.499,5.961,.324),(-.492,5.961,2.327),.019,STAFF,7)
 # Nearside low-floor luggage storage with a lip on each open shelf.
 for z in [.569,.941,1.303,1.684]:
  m.xyzbox((-1.137,4.248,z-.034),(-.474,5.944,z),DECK)
  m.xyzbox((-.487,4.249,z-.02),(-.446,5.938,z+.019),ALL)
 for y in [4.287,5.911]:
  for x in [-1.092,-.492]:m.rod((x,y,.38),(x,y,1.727),.019,ALL,7)
  m.rod((-1.098,y,1.721),(-.488,y,1.721),.019,ALL,7)
 for x in [-.685,.663]:
  for l,r in [(-2.166,3.522),(6.079,7.133)]:
   m.xyzbox((x-.086,l,2.317),(x+.082,r,2.349),ALL)
   m.xyzbox((x-.066,l+.048,2.31),(x+.066,r-.049,2.324),colour('striplight'))
def cab(m):
 # Cockpit sits between the front wheel and the wraparound glazing.
 m.xyzbox((.107,6.067,.272),(1.149,7.514,.563),PLASTIC)
 upholstery(m,.633,6.603,.698,.539,FABRIC)
 m.xyzbox((.303,6.394,.518),(.894,6.853,.709),TRIM)
 m.xyzbox((.014,6.167,.384),(.094,7.166,1.267),TRIM)
 f=facing(m,True)
 f.block(-1.038,1.018,.874,1.011,7.329,7.792,TRIM)
 f.poly(rounded(-.619,1.137,.902,.371,.086),7.181,7.642,SEAL)
 f.block(-1.084,-.125,.523,1.121,7.238,7.642,TRIM)
 f.block(-.408,-.009,1.267,1.337,7.333,7.543,PLASTIC)
 f.block(-.111,.171,.329,.86,6.986,7.347,PLASTIC)
 f.block(.078,.199,.856,1.134,7.166,7.414,TRIM)
 f.block(.094,.368,.922,1.204,6.953,7.167,SHADOW)
 f.block(.096,.376,1.189,1.243,6.949,7.169,STAFF)
 steering(m,.64,7.075,1.109,.217)
 g=facing(m)
 g.block(.213,.468,1.166,1.388,-7.359,-7.157,TRIM)
 g.block(.222,.459,1.187,1.373,-7.163,-7.148,'traffic_fare')
 g.block(-.35,-.088,.98,1.163,-6.965,-6.932,ALL)
 g.block(-.335,-.108,1.038,1.139,-6.945,-6.926,'traffic_fare')
 g.panel(.054,1.093,1.053,2.318,-6.213,GLASS2)
 g.windowframe(.567,1.054,1.121,1.287,.047,-6.239,-6.19,SEAL)
 k=flank(m,-1,.084)
 k.panel(-7.036,-6.171,1.116,2.294,.0,GLASS2)
 k.windowframe(-6.604,1.107,.902,1.227,.04,-.019,.021,TRIM)
 m.rod((.067,7.137,.615),(.066,7.136,2.384),.023,STAFF,7)
 m.rod((-.817,7.405,.748),(-.811,7.408,2.387),.018,STAFF,7)
 m.rod((-.817,7.395,1.119),(.078,7.395,1.119),.019,STAFF,7)
 m.rod((-.817,7.398,.714),(.072,7.398,.714),.019,STAFF,7)
 m.rod((-.817,7.398,1.377),(-1.068,6.926,1.377),.019,STAFF,7)
 # Driver sun visor, rear view and the lower partition under the window.
 m.xyzbox((-.034,7.599,1.983),(1.071,7.633,2.294),TRIM)
 m.rod((0,7.598,2.133),(-.132,7.418,2.018),.016,TRIM,6)
 g.poly(rounded(-.159,2.019,.207,.134,.031),-7.413,-7.369,TRIM)
 g.poly(rounded(-.159,2.019,.19,.121,.031),-7.376,-7.364,ALL)
def seats(m,x,y,z,tour):
 # A pair of upholstered seats on a common pedestal. The open deck has pale
 # plastic shoulder loops, blue pads and through hand holds.
 for u in [x-.228,x+.228]:
  upholstery(m,u,y,z,.428,RUB if tour else NAVY,True)
  if tour:
   f=facing(m)
   f.poly(rounded(u,z+.461,.336,.416,.067),-(y-.262),-(y-.335),BLUE)
   f.tube(arc(u,z+.534,.195,9,0,pi),-y+.319,.024,RUB,7)
   # Rolled blue pads on the passenger side of the white seat shells.
   g=facing(m,True)
   q=rounded(-u,z+.431,.344,.413,.085)
   def at(x,h,d):return -x,y-.101-(h-z)*.149+d,h
   skin(m,at,q,0,BLUE,False,.004)
   rim(m,at,q,0,-.041,BLUE)
   m.xyzbox((u-.188,y-.169,z+.139),(u+.188,y+.179,z+.178),BLUE)
  m.xyzbox((u-.146,y-.102,z-.268),(u+.146,y+.097,z+.009),TRIM)
 m.rod((x-.414,y-.156,z-.214),(x+.414,y-.156,z-.214),.031,ALL,8)
def saloon(fleet,path,tour):
 # Groups follow the rear axle and remain instanced, even across different buses.
 def pair(x,y,z,openair=False):
  fleet.component(path,'Upper deck  ·  seats'if z>2 else 'Sitting pair',
   'tour seats'if openair else 'air seats',lambda m:seats(m,x,y,z,openair),origin=(x,y,z))
 for s in [-1,1]:
  for y in [-1.638,-.862,-.112,1.648,2.408,3.171]:
   pair(s*.678,y,1.437 if y<.214 else .666)
  for y in [-2.53,-1.79,-1.05,-.31,.43,1.17,1.91,2.65,3.39,4.13,4.87,5.61,6.35,7.09]:
   if s==1 and 3.1<y<6.227:continue
   pair(s*.692,y,FLOOR+.262,tour)
def service(m,tour):
 # Upper light channels, stanchions at aisles and the weather strip around
 # the sightseeing canopy. These parts are also visible in the reverse shot.
 roof0=C0+.12 if tour else BY+.237
 for s in [-1,1]:
  x=.682*s
  m.xyzbox((x-.063,roof0,4.202),(x+.063,7.212,4.293),RUB)
  m.xyzbox((x-.047,roof0+.014,4.193),(x+.047,7.197,4.205),colour('striplight'))
  m.rod((s*.865,7.489,3.239),(s*.868,7.487,4.031),.014,TRIM,6)
  m.pipe([(s*1.076,6.327,2.569),(s*1.081,6.292,3.219),(s*1.076,6.227,3.256),(s*.374,6.219,3.256),(s*.328,6.223,3.211),(s*.328,6.227,2.576)],.018,STAFF,6)
  for y in [3.017,1.578,-.632]:
   if tour:continue
   m.rod((s*.422,y,4.213),(s*.422,y,4.364),.019,TRIM,6)
   m.rod((s*.473,y,2.529),(s*.473,y,3.202),.016,STAFF,6)
 if not tour:
  for s in [-1,1]:m.rod((s*.422,-2.496,4.214),(s*.422,7.175,4.214),.014,STAFF,7)
 m.pipe([(-1.047,7.469,3.082),(-1.047,7.473,3.306),(-.989,7.475,3.343),(.989,7.475,3.343),(1.047,7.473,3.306),(1.047,7.469,3.082)],.018,STAFF,7)
 f=facing(m)
 f.block(-1.09,1.09,2.417,3.151,-7.559,-7.501,PLASTIC)
 f.sign('PLEASE REMAIN SEATED',0,-7.493,3.023,.752,.046,WHITE,font='sans',extrude=.0007)
def deck_lights(out,path,tour):
 # Warm interior fluorescents. The open rear deck is deliberately unlit.
 for y,z,h,n in [(1.051,2.285,5.691,7.4),(5.849,2.251,2.211,4.6),(5.682,4.13,2.332,5.7)]:
  out.light(path,'Deck light',(-.158,y,z),(1.,.857,.712),n,.04,(-.158,y+.03,z-1.666),(1.073,h))
 if not tour:
  out.light(path,'Upper deck',(.03,1.261,4.12),(1.,.836,.706),13.916,.039,(0,1.2,2.878),(1.463,6.011))
def build(fleet,car,path):
 tour=car.model.name=='Majestic'
 word='Tour'if tour else 'Airlink'
 fleet.component(path,'Mask  ·  screens, headlights, destination box',word+' face',lambda m:bow(m,tour))
 fleet.component(path,'Hinged engine panel and rear deck',word+' rear',lambda m:quarter(m,tour))
 fleet.component(path,'Roof  ·  canopy and skylights',word+' roof',lambda m:hood(m,tour))
 for s in [-1,1]:
  fleet.component(path,'Offside  ·  stair window'if s>0 else'Nearside  ·  saloon glazing',word+' flank '+str(s),lambda m:broadcoat(m,s,tour))
  fleet.component(path,'Itinerary  ·  '+('driver'if s>0 else'door'),word+' film '+str(s),lambda m:route_film(m,tour,s))
 fleet.component(path,'Stairs and accessible deck','bus chassis',structure)
 fleet.component(path,'Driver cab, partition, meter and visor','bus cab',cab)
 fleet.component(path,'Entrance  ·  grab rails and split doors','bus doors',doors)
 fleet.component(path,'Near and offside mirrors','bus wing mirrors',mirrors)
 saloon(fleet,path,tour)
 fleet.component(path,'Upper fittings  ·  aisle lighting',word+' overhead',lambda m:service(m,tour))
 deck_lights(fleet.out,path,tour)
 with fleet.out.begin(path,'Registration')as m:
  plate(facing(m,True),0,.312,8.008,car.plate,True)
  plate(facing(m),0,.43,3.152,car.plate)
 fleet.wheels(path,car,'bus')
 lamps(fleet.out,path,True,7.892,.933,1.059,8.712 if tour else 7.582)
 lamps(fleet.out,path,False,-3.146,1.442,1.12,3.25)
