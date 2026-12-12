"""Short-wheelbase panel van and its glazed Edinburgh taxi counterpart.
A high bonnet, recessed split grille and swept reflectors distinguish the van
in the far carriageway. Geometry and doors continue round the back."""
from traffic_shell import *
H=1.153;TOP=.731
FLOOR=.204
def lower(model):
 return Lower(model,
  [(-.968,.777),(-.949,.834),(-.888,.912),(-.779,.967),(-.601,.979),(-.174,.991),(.061,.998),(.552,.99),(1.493,.987),(2.283,.994),(2.946,.996),(3.188,.982),(3.361,.944),(3.482,.913),(3.587,.876),(3.698,.817),(3.799,.731),(3.841,.673),(3.864,.606)],
  [(-.968,1.112),(-.887,1.149),(-.71,H),(.331,H),(1.413,H),(2.817,H),(3.128,H),(3.368,1.097),(3.611,1.043),(3.795,.979),(3.864,.919)],
   H,.399,.361,.031,(-.786,2.981))
def cabin():
 return Cabin(TOP,lambda t:.939-.038*t-.023*t*t-.017*t**5,
    lambda t:-.919+.013*t+.037*t*t,
    lambda t:3.121-.608*t-.086*t*t,.047,.124,.113,.162,.094)
def glazing(m,ma,glazed):
 c=cabin()
 # The frame between cab and sliding door is vertical in real space. The
 # openings are mapped back to the swept side skin before triangulation.
 rear=c.aperture([(-.738,.064),(.274,.064),(.282,.656),(-.686,.656)],.067)
 centre=c.aperture([(.397,.063),(1.459,.063),(1.462,.657),(.397,.657)],.051)
 front=c.aperture([(1.57,.061),(2.847,.062),(2.728,.203),(2.482,.505),(2.273,.663),(1.576,.664)],.047)
 # Keep the right edge just short of the A-pillar through the full rake.
 front=front.intersection(box(.021,.039,c.L-.032,.681))
 f=rounded(0,.34,1.489,.595,.106)
 b=rounded(0,.337,1.501,.584,.091)
 c.body(m,H,ma,([rear,centre]if glazed else[])+[front],[b]if glazed else[],[f],GLASS2 if glazed else GLASS)
 if not glazed:
  # Recessed blind panels on the commercial body. Curtains are not used.
  for g in [rear,centre]:
   for side in [-1,1]:
    fn=lambda u,z,d:shift(c.side(u,z,d,side),(0,0,H))
    q=g.segmentize(.081)
    piping(m,fn,list(q.exterior.coords)[:-1],-.001,.008,ma)
    piping(m,fn,list(q.buffer(.019,resolution=2).exterior.coords)[:-1],.004,.006,ma)
  for s in [-1,1]:
   a=rounded(s*.369,.338,.636,.566,.065)
   fn=lambda u,z,d:shift(c.screen(u,z,d),(0,0,H))
   piping(m,fn,list(a.segmentize(.087).exterior.coords)[:-1],-.002,.008,ma)
   piping(m,fn,list(a.buffer(-.019,resolution=2).segmentize(.097).exterior.coords)[:-1],.003,.006,ma)
 for side in [-1,1]:
  # Longitudinal seams, channels in the roof and rubber gutter bead.
  for y in [-.722,.339,1.513]:
   fn=lambda z:shift(c.side(*c.uv(y,z),.004,side),(0,0,H))
   if y<0 and not glazed:continue
   m.pipe([fn(z)for z in seq(.012,.657,13)],.004,TRIM,6)
  m.pipe([shift(c.side(u,.701,.004,side),(0,0,H))for u in seq(0,c.L,17)],.012,SEAL,7)
  m.pipe([shift(c.side(u,.043,.001,side),(0,0,H))for u in seq(0,c.L,17)],.008,SEAL if glazed else ma,6)
  for x in [.331,.616]:
   h=H+TOP+.093-.086*(x/.892)**2
   m.pipe([(x*side,y,h-.069*(abs(y-.758)/1.512)**4) for y in seq(-.673,2.184,19)],.017,ma,7)
def outline(m,car):
 l=lower(car.model);ma=mat(car);c=cabin()
 l.build(m,ma)
 for s in [-1,1]:
  # Sliding tracks, crisp door break and painted upper swage.
  for y in [.351,1.501,2.709]:
   p=[l.outside(s,y,z,.005)for z in seq(l.floor(y)+.012,l.height(y),11)]
   m.pipe(p,.0046,SEAL,5)
  m.pipe([l.outside(s,y,1.035,.003)for y in seq(-.724,3.073,17)],.009,ma,6)
  m.pipe([l.outside(s,y,.927,.009)for y in seq(-.767,1.329,13)],.007,TRIM,6)
  m.pipe([l.outside(s,y,.912,.01)for y in seq(-.761,1.327,12)],.012,PLASTIC,6)
  k=flank(m,s)
  fn=lambda y,z,d:l.outside(s,y,z,d)
  shape=Polygon([(.408,.397),(2.453,.397),(2.561,.552),(.503,.545)])
  skin(m,fn,shape,.012,TRIM,s<0,.009)
  rim(m,fn,shape.segmentize(.071),.012,-.009,TRIM)
  m.pipe([l.outside(s,y,.414,.016)for y in seq(.447,2.464,11)],.007,SEAL,6)
  for y in [1.329,1.68]:l.handle(m,s,y,.993)
  disc(k,s*1.682,.849,.987,.016,ALL,.012,10)
  disc(k,s*2.47,1.041,.963,.026,AMBER,.036,10)
  # A triangular quarterlight mount and extended folding mirrors.
  fn=lambda u,z,d:shift(c.side(u,z,d,s),(0,0,H))
  triangle_glaze=c.aperture([(2.348,.026),(2.886,.026),(2.47,.432)],.029)
  skin(m,fn,triangle_glaze,.016,SEAL,s<0,.003)
  rim(m,fn,triangle_glaze.segmentize(.044),.016,-.016,SEAL)
  m.rod((s*.895,2.493,1.263),(s*1.067,2.438,1.312),.043,TRIM,8,r2=.054)
  t=facing(m,False,2.48)
  t.poly(rounded(s*1.074,1.414,.185,.282,.053),-.091,.023,SEAL)
  t.poly(rounded(s*1.074,1.424,.163,.241,.052),.022,.027,TRIM)
  t.poly(rounded(s*1.074,1.46,.143,.152,.037),.024,.031,TIN)
  t.poly(rounded(s*1.074,1.342,.144,.059,.017),.023,.032,ALL)
  t=facing(m,True,2.48)
  t.poly(rounded(s*1.073,1.428,.179,.233,.052),.084,.113,TRIM)
  t.poly(rounded(s*1.073,1.343,.173,.037,.016),.11,.119,'traffic_reflector')
  # Parallel stamped ribs narrowing towards the grille.
  for d,r in [(.018,.006),(.066,.009)]:
   pts=[]
   for y in seq(3.142,3.797,15):
    x=(.772-.469*(y-3.142)-d)*s
    pts.append((x,y,l.crown(x,y)-.001))
   m.pipe(pts,r,ma,6)
  m.pipe([(s*x,y,l.crown(x,y)+.005)for x,y in [(.773,3.071),(.74,3.243),(.671,3.431),(.603,3.561),(.509,3.747),(.442,3.849)]],.0045,SEAL,5)
  for x in [.454]:
   m.ball((x*s,3.24,l.crown(x,3.24)),.019,TRIM,7,4,rz=.009)
def bumpers(m,ma,glazed):
 # Rounded return plates at the four wheel quarters. Both leave the actual
 # wheel arches clear and have moulded lower lips.
 for front in [True,False]:
  def path(z,off):
   p=[]
   s=1 if front else -1
   y=3.939 if front else -1.012
   a=.593 if front else .78
   r=.318 if front else .189
   y2=y-s*r
   side=y-s*(.565 if front else .571)
   for h in [side,(side+y2)*.5]:p.append((a+r+off,h,z))
   for t in seq(0,pi/2,9):p.append((a+(r+off)*cos(t),y2+s*(r+off)*sin(t),z))
   mid=p+[ (u,y+s*(off-.007*(u/a)**2),z)for u in seq(a-.046,0,8) ]
   return mid+[(-x,h,v)for x,h,v in reversed(mid[:-1])]
  layers=[(.194,-.049),(.216,-.021),(.264,-.008),(.355,.003),(.451,.0),(.507,-.023),(.517,-.069)]
  wavy(m,[path(z,d)for z,d in layers],ma if glazed else TRIM,reverse=not front)
  m.pipe(path(.241,-.008),.009,SEAL,6)
  m.pipe(path(.475,-.003),.009,TRIM,6)
  if front:
   t=facing(m,True)
   for s in [-1,1]:
    p=[(s*.619,3.936,.356),(s*.733,3.911,.363),(s*.844,3.834,.376)]
    for i in range(3):m.pipe([(x,y,z-i*.033)for x,y,z in p],.012,SEAL,6)
    if glazed:glass_light(t,s*.647,.377,3.913,.049,'traffic_reflector')
  else:
   t=facing(m)
   t.poly(rounded(0,.459,1.199,.069,.017),.957,1.026,TRIM)
   for s in [-1,1]:t.poly(rounded(s*.721,.324,.166,.049,.021),.984,1.028,'traffic_tail')
   m.rod((-.523,-.902,.188),(-.517,-1.048,.17),.031,TRIM,9)
   m.rod((-.518,-1.021,.175),(-.517,-1.057,.169),.024,SHADOW,8)
def front(m,ma,glazed):
 t=facing(m,True)
 # A broad intake and three recessed blades in the lower moulding.
 poly=Polygon([(-.614,.301),(-.586,.503),(-.414,.694),(-.341,.709),(.341,.709),(.414,.694),(.586,.503),(.614,.301)]).buffer(-.035).buffer(.035,quad_segs=3)
 t.poly(poly,3.706,3.941,TRIM)
 t.poly(poly.buffer(-.026),3.916,3.948,SEAL)
 for i in range(4):
  z=.51+.049*i;b=.563-.048*i
  t.section(-b,b,[(3.942,z-.007),(3.957,z-.011),(3.965,z-.004),(3.96,z+.008),(3.942,z+.012)],ALL if glazed else PLASTIC)
 for i in [-.272,-.078,.078,.272]:t.block(i-.01,i+.01,.444,.693,3.943,3.959,SHADOW)
 t.block(-.54,.54,.466,.504,3.909,3.964,TRIM)
 t.poly(rounded(0,.377,.742,.123,.022),3.934,3.968,TRIM)
 t.poly(rounded(0,.251,.663,.058,.025),3.932,3.958,SHADOW)
 # Separated high grille. The taxi variant has a full-height dark inset with
 # plated sides, closer to the later converted people-carriers.
 upper=Polygon([(-.438,.917),(.438,.917),(.368,.804),(-.366,.804)]).buffer(-.012).buffer(.012,quad_segs=3)
 t.poly(upper,3.836,3.909,TRIM)
 t.poly(upper.buffer(-.009),3.906,3.916,SHADOW)
 t.block(-.361,.361,.826,.849,3.898,3.918,ALL)
 if glazed:
  bridge=Polygon([(-.442,.883),(-.496,.648),(.496,.648),(.442,.883)])
  t.poly(bridge,3.795,3.929,SHADOW)
  for i in range(3):t.block(-.461,.461,.718+.073*i,.745+.073*i,3.926,3.941,'traffic_steel')
  t.tube([(-.573,.483),(-.519,.638),(-.444,.902),(.442,.902),(.521,.647),(.573,.483)],3.936,.017,TIN,7)
 t.poly(rounded(0,.853,.174,.073,.035),3.889,3.941,ALL)
 t.poly(rounded(0,.853,.155,.057,.027),3.94,3.947,'traffic_tourblue')
 t.tube([(-.064,.849),(-.036,.86),(-.018,.852),(.002,.858),(.026,.856),(.059,.861)],3.95,.002,WHITE,5)
 for s in [-1,1]:
  # The reflector sweeps from the flat nose back into the wing. A lower
  # seam follows the bumper return, while the tip rises beside the pillar.
  edge=[(.431,.768),(.469,.905),(.581,.961),(.739,1.007),(.869,1.055),(.918,1.092),(.903,1.021),(.855,.812),(.764,.764),(.507,.731)]
  def at(x,z,d):
   y=float(np.interp(x,[.401,.493,.571,.635,.703,.754,.802,.847,.889,.929],[3.899,3.893,3.881,3.865,3.828,3.787,3.738,3.669,3.575,3.458]))
   q=max(.01,min(1,(x-.571)/.339))
   return s*(x+.387*d*q),y+d-(z-.802)*q*.337,z
  headlamp(m,at,edge,s>0,[(.563,.836,.092,.087,True),(.739,.862,.079,.063,False)],
     [(.658,.943),(.742,.953),(.805,.972)],
     [(.462,.791),(.491,.768),(.617,.771),(.718,.782),(.804,.814)])
  t.rod((s*.569,3.829,.839),(s*.569,3.891,.839),.037,HEAD,12)
  m.pipe([(s*.907,3.44,1.046),(s*.857,3.614,.823),(s*.86,3.612,.65),(s*.876,3.601,.519)],.005,TRIM,6)
def rear(m,ma,glazed):
 f=facing(m)
 # Rear doors sit under the swept roof. A black tailgate is glazed. The white
 # delivery body has two solid leaves, hinges and an overlapping return.
 for s in [-1,1]:
  x=s*.848
  lens=rounded(x,.893,.138,.539,.057)
  f.poly(lens,.799,.982,TRIM)
  f.poly(lens.buffer(-.009),.978,.997,'traffic_tail')
  f.poly(rounded(x,.867,.112,.109,.018),.995,1.005,'traffic_reflector')
  f.poly(rounded(x,.927,.112,.041,.013),1.001,1.011,AMBER)
  f.poly(rounded(x,.778,.099,.078,.027),.997,1.017,RED if glazed else 'traffic_tail')
  for z in [.694,1.024,1.101]:f.block(x-.051,x+.051,z-.006,z+.006,.993,1.014,'traffic_darkred')
  m.pipe([(s*.735,-.964,.513),(s*.725,-.979,.834),(s*.736,-.965,1.135),(s*.708,-.91,1.689),(s*.689,-.866,1.874)],.005,SEAL,6)
 if not glazed:
  m.pipe([(0,-1.002,.512),(0,-1.006,.876),(0,-.987,1.116),(0,-.967,1.229),(0,-.929,1.786),(0,-.918,1.866)],.007,SEAL,6)
  for s in [-1,1]:
   for z in [.612,1.628]:
    f.block(s*.735-.054,s*.735+.054,z-.051,z+.048,.837,.966,ma)
    f.block(s*.735-.046,s*.735+.046,z-.019,z+.017,.962,.977,PLASTIC)
 else:
  f.poly(rounded(0,1.843,.361,.061,.017),.887,.918,SEAL)
  f.poly(rounded(0,1.842,.331,.033,.012),.916,.927,RED)
  m.pipe([(.089,-.981,1.219),(-.258,-.994,1.271)],.012,SEAL,7)
  m.pipe([(-.606,-.956,1.265),(-.311,-.984,1.28),(.079,-.991,1.269)],.009,TRIM,7)
 u=0 if glazed else -.36
 f.poly(rounded(u,.803,.657,.166,.029),.965,1.017,TRIM)
 f.poly(rounded(u,.917,.446,.067,.023),.968,1.023,ma)
 f.poly(rounded(u,.902,.175,.041,.016),1.021,1.039,SEAL)
 f.poly(rounded(u,1.062,.124,.052,.024),.976,1.009,ALL)
 f.poly(rounded(u,1.062,.112,.046,.022),1.007,1.013,'traffic_tourblue')
def interior(m):
 m.xyzbox((-.901,1.349,.368),(.895,3.003,.517),DECK)
 m.xyzbox((-.869,2.523,.496),(.867,3.135,1.171),TRIM)
 m.xyzbox((.141,2.415,.741),(.778,2.738,1.239),SHADOW)
 f=facing(m)
 f.block(-.19,.103,.823,1.187,-2.731,-2.47,SEAL)
 f.block(-.164,.086,1.005,1.132,-2.503,-2.458,'traffic_fare')
 for x in [-.482,.453]:
  upholstery(m,x,2.016,.661,.52,FABRIC)
  m.xyzbox((x-.171,1.809,.492),(x+.174,2.194,.668),PLASTIC)
 steering(m,.463,2.407,1.153,.196)
 m.rod((0,2.414,1.869),(0,2.356,1.737),.011,TRIM,6)
 f.poly(rounded(0,1.747,.214,.077,.031),-2.381,-2.317,TRIM)
 f.poly(rounded(0,1.747,.193,.064,.021),-2.319,-2.313,TIN)
 c=cabin()
 screen_wipers(m,lambda u,z,d:shift(c.screen(u,z,d,True),(0,0,H)),1.003,.042,.048)
def carriage(m,taxi):
 m.xyzbox((-.882,-.927,.369),(.877,1.613,.496),PLASTIC)
 m.xyzbox((-.721,-.968,.496),(.727,1.597,.517),DECK)
 if taxi:
  for y in [.104,1.021]:
   for x in [-.487,.419]:
    if x<0 and y<.5:continue
    m.xyzbox((x-.188,y-.162,.516),(x+.186,y+.142,.684),TRIM)
    upholstery(m,x,y,.679,.51,colour('leather'))
  m.xyzbox((-.761,1.507,.507),(.745,1.558,1.096),PLASTIC)
  f=facing(m)
  f.panel(-.764,.748,1.113,1.795,-1.539,GLASS)
  f.windowframe(-.008,1.097,1.521,.717,.029,-1.564,-1.506,SEAL)
  for x in [-.662,-.176]:
   m.rod((x,-.731,.537),(x,.847,.537),.016,ALL,6)
  for y in [.014,.767]:
   m.rod((-.79,y,.723),(-.79,y,1.591),.019,colour('rail'),7)
  m.xyzbox((-.747,-.857,.52),(-.116,-.72,1.06),TRIM)
 else:
  m.xyzbox((-.891,1.526,.506),(.891,1.586,1.831),RUB)
  for x in seq(-.74,.746,9):m.xyzbox((x-.018,1.571,.551),(x+.018,1.607,1.742),TRIM)
DECK=colour('step');RUB=colour('fibre')
def badges(m,car,taxi):
 f=facing(m)
 u=0 if taxi else -.36
 plate(f,u,.799,1.024,car.plate)
 f.sign('CUSTOM',.486,1.011,.663,.268,.032,ALL,font='sans',tracking=1.094,extrude=.001)
 if not taxi:f.sign('290',.488,1.011,.594,.111,.036,ALL,font='sans',extrude=.001)
 else:
  f.poly(rounded(.0,.604,.254,.149,.014),.974,1.017,WHITE)
  f.sign('EDINBURGH',0,1.021,.644,.193,.022,TRIM,font='sans',extrude=.0008)
  f.sign('7186',0,1.022,.586,.139,.051,DARK,font='sans',extrude=.001)
 t=facing(m,True)
 plate(t,0,.38,3.969,car.plate,True)
 if not taxi:return
 t.poly(rounded(0,1.921,.437,.139,.068),2.229,2.583,TRIM)
 t.poly(rounded(0,1.929,.367,.089,.043),2.579,2.591,'traffic_taxi')
 t.sign('TAXI',0,2.597,1.929,.229,.066,TRIM,font='sans',tracking=1.137,extrude=.0014)
 t.sign('P  7186',-.616,3.084,1.287,.191,.042,'traffic_taxi',font='sans',extrude=.0009)
 for s in [-1,1]:
  k=flank(m,s,s*.987)
  k.sign('TAXI',s*.762,.018,.754,.706,.123,'traffic_strip',font='sans',extrude=.001,tracking=1.153)
  for a,b in [(-.784,.34),(.346,1.471), (1.54,2.263)]:
   l,r=sorted([s*a,s*b])
   k.block(l,r,.623,.638,-.008,.005,'traffic_steel')
   k.block(l,r,.858,.869,-.008,.005,'traffic_steel')
  k.poly(rounded(s*1.972,.769,.442,.191,.074),-.016,.008,TRIM)
  k.sign('CITY CABS',s*1.972,.012,.787,.346,.048,WHITE,font='sans',extrude=.001)
  k.sign('EDINBURGH',s*1.972,.012,.718,.286,.043,WHITE,font='sans',extrude=.0009)
def build(fleet,car,path):
 taxi=car.paint=='onyx'
 ma=mat(car);code='Tourneo'if taxi else 'Transit'
 fleet.component(path,'Tall body  ·  '+code,'van body',lambda m:outline(m,car))
 fleet.component(path,'Glazing and rain channels',code+' loft',lambda m:glazing(m,ma,taxi))
 fleet.component(path,'Wraparound bumpers',code+' returns',lambda m:bumpers(m,ma,taxi))
 fleet.component(path,'Headlights, intake and swept lamps',code+' grilles',lambda m:front(m,ma,taxi))
 fleet.component(path,'Back doors, hinges and lamp clusters',code+' tail',lambda m:rear(m,ma,taxi))
 fleet.component(path,'Dashboard, steering and jump seats','van interior',interior)
 fleet.component(path,'Cargo or passenger bay',code+' bay',lambda m:carriage(m,taxi))
 with fleet.out.begin(path,'Official plates and cab markings')as m:badges(m,car,taxi)
 fleet.wheels(path,car,'van')
 lamps(fleet.out,path,True,3.911,.834,.563,2.57 if taxi else 7.17)
 lamps(fleet.out,path,False,-1.021,.784,.849,1.704 if taxi else 1.201)
