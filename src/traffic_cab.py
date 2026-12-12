"""Bespoke black and red Edinburgh taxis. Arched roof, high windshield,
ventilated hub caps, wrap-round bumpers, nearside luggage bay and glass partition.
"""
from traffic_shell import *
H=1.078
def lower(model):
 return Lower(model,
  [(-.873,.639),(-.856,.719),(-.831,.776),(-.786,.809),(-.707,.857),(-.578,.883),(-.423,.893),(.012,.902),(.506,.884),(1.423,.873),(2.31,.886),(2.898,.9),(3.187,.884),(3.31,.869),(3.401,.842),(3.492,.796),(3.537,.737),(3.566,.662)],
  [(-.873,.953),(-.841,1.015),(-.747,1.056),(-.583,1.078),(.621,1.08),(2.233,1.078),(2.426,1.071),(2.717,1.042),(3.192,1.011),(3.393,.968),(3.537,.907),(3.566,.831)],
  1.078,.393,.346,.028)
def cabin():
 return Cabin(.658,lambda t:.821-.043*t-.034*t*t-.019*t**5,
   lambda t:-.672+.085*t+.172*t*t,
   lambda t:2.467-.397*t-.035*t*t,.036,.108,.134,.167,.098)
def greenhouse(m,ma):
 c=cabin();bound=c.L
 gap=[(.051,.639),(.704,1.639),(1.726,bound-.056)]
 side=[rounded((l+r)*.5,.323,r-l,.526,.077 if i==0 else .045)for i,(l,r)in enumerate(gap)]
 rear=[rounded(0,.338,1.322,.473,.112)]
 front=[rounded(0,.324,1.321,.556,.083)]
 c.body(m,H,ma,side,rear,front)
def shell(m,car):
 l=lower(car.model);ma=mat(car)
 l.build(m,ma)
 # Fully rounded wing mirrors, metal stems and reflecting rear surfaces.
 for s in [1,-1]:
  l.handle(m,s,.409,.878);l.handle(m,s,1.434,.881)
  m.rod((s*.806,2.172,1.138),(s*.937,2.124,1.193),.028,TRIM,8)
  m.rod((s*.91,2.123,1.194),(s*.96,2.117,1.222),.031,TRIM,8)
  f=facing(m,False,2.131)
  f.poly(rounded(s*.96,1.229,.177,.124,.056),-.059,.034,ma)
  f.poly(rounded(s*.96,1.229,.169,.115,.049),.029,.041,SEAL)
  f.poly(rounded(s*.96,1.229,.151,.104,.044),.038,.043,TIN)
  # Rounded headlamp cowling blended into the wings and the front grille.
  t=facing(m,True)
  t.rod((s*.634,3.418,.774),(s*.634,3.563,.774),.169,ma,16,r2=.136)
  # Exterior of upright tail units sits on the curved rear wing.
  t=facing(m)
  lamp=[]
  for d,u,w,h in [(.684,.73,.203,.398),(.753,.75,.197,.383),(.797,.762,.179,.372),(.817,.765,.165,.354)]:
   lamp.append([t.pos(u*s+w*.5*cos(a),d,.706+h*.5*sin(a))for a in seq(0,tau,19)[:-1]])
  wavy(m,lamp,ma,closed=True,cap=True)
 # Curved boot pressing runs up over the rear scuttle. Both shut lines follow
 # the stamped edge all the way to the lower corners of the rear screen.
 t=facing(m)
 shape=[(.399,.601,.893),(.443,.615,.905),(.531,.62,.91),(.691,.619,.914),(.826,.615,.915),(.91,.611,.912),(.966,.606,.9),(1.011,.596,.865),(1.046,.59,.825),(1.069,.574,.773),(1.087,.57,.706),(1.088,.562,.667)]
 rows=[]
 for z,w,d in shape:
  q=[t.pos(k*w,d-.027*k*k,z+.013*(1-k*k))for k in seq(-1,1,22)]
  rows.append([t.pos(-w-.009,d-.057,z),*q,t.pos(w+.009,d-.057,z)])
 wavy(m,rows,ma)
 for i in [1,-2]:m.pipe([l[i]for l in rows],.0054,SEAL,6)
 m.pipe(rows[-1][1:-1],.004,SEAL,6)
 # Recessed lid handle, key cylinder and a chrome badge behind the plate.
 t.poly(rounded(0,.867,.597,.047,.019),.905,.942,ma)
 t.block(-.213,.213,.842,.849,.921,.944,SEAL)
 disc(t,0,.991,.892,.014,TIN,.025,11)
 disc(t,0,.991,.911,.008,TRIM,.011,10)
 bumpers(m,car.model,ma)
def bumpers(m,model,ma):
 for f in [False,True]:
  # Stamped bumpers, corner returns formed around the fenders.
  sign=1 if f else -1;y=model.nose if f else -model.rear
  c=.676 if f else .694
  def path(delta,z):
   a=(.173 if f else .191)-delta
   b=y-sign*(.174 if f else .182)
   p=[]
   p.append((c+a,y-sign*.39,z))
   for t in seq(0,pi*.5,6):p.append((c+a*cos(t),b+sign*a*sin(t),z))
   for u in seq(.585,-.585,7):p.append((u,y-sign*(delta+.011*(u/.69)**2),z))
   for t in seq(pi*.5,pi,6):p.append((-c+a*cos(t),b+sign*a*sin(t),z))
   p.append((-c-a,y-sign*.39,z))
   return p
  layers=[(.086,.194),(.044,.217),(.017,.248),(.003,.33),(.003,.398),(.012,.43),(.024,.488),(.054,.493),(.125,.471)]
  wavy(m,[path(u,z)for u,z in layers],ma,reverse=not f)
  m.pipe(path(.005,.319),.006,SEAL,6)
  m.pipe(path(.011,.443),.009,PLASTIC,7)
  t=facing(m,f,y)
  if f:
   t.block(-.392,.392,.245,.428,-.084,.014,SEAL)
   for k in range(3):
    t.block(-.501,.501,.239+k*.034,.249+k*.034,-.011,.004,SHADOW)
   for s in [-1,1]:
    t.poly(rounded(s*.61,.392,.185,.058,.027),-.012,.012,AMBER)
    disc(t,s*.49,.365,.012,.049,SHADOW,.018,13)
  else:
   m.rod((-.597,-.789,.184),(-.597,-.929,.16),.034,'traffic_steel',11)
   m.rod((-.597,-.909,.164),(-.597,-.934,.159),.026,SHADOW,9)
def finish(m,model):
 l=lower(model);c=cabin()
 l.seams(m,[.132,1.243,2.251],.978)
 for side in [-1,1]:
  m.pipe([l.outside(side,y,.492,.012)for y in seq(.405,2.465,15)],.016,TRIM,7)
  m.pipe([l.outside(side,y,1.031,.006)for y in seq(-.594,2.447,18)],.006,TIN,6)
  m.pipe([(x*side,y,l.crown(x,y)+.004)for x,y in [(.476,2.415),(.482,2.724),(.474,3.04),(.46,3.269),(.405,3.462),(.356,3.533)]],.0047,SEAL,5)
  m.pipe([shift(c.side(c.L-.336,z,.009,side),(0,0,H))for z in seq(.063,.589,8)],.013,TRIM,6)
  p=l.outside(side,2.489,.895,.008)
  m.rod(p,shift(p,(.009*side,0,0)),.024,AMBER,10)
  m.rod((side*.734,.071,.312),(side*.727,-.336,.203),.027,SHADOW,7)
 c.trim(m,H,[.667,1.677]);c.wipes(m,H)

 # Taxi light over the front screen and a sprung roof aerial at the rear.
 t=facing(m,True)
 t.poly(rounded(0,1.779,.422,.127,.059),1.934,2.146,TRIM)
 t.poly(rounded(0,1.784,.354,.079,.037),2.144,2.153,'traffic_taxi')
 m.lathe((0,-.228),[(1.779,.027),(1.816,.024),(1.829,.018),(1.864,.013)],TRIM,9)
 m.rod((0,-.228,1.849),(0,-.331,2.221),.005,SEAL,6,r2=.002)
 m.ball((0,-.331,2.221),.006,SEAL,6,4)
 # Curved radiator surround. Perforated chrome ribs follow the crown.
 outline=rounded(0,.727,.721,.596,.089)
 t.poly(outline,3.402,3.585,SEAL)
 t.poly(outline.buffer(-.012),3.579,3.612,ALL)
 t.poly(outline.buffer(-.037),3.602,3.622,SHADOW)
 for u in seq(-.302,.302,21):
  h=.224+.031*max(0,1-(u/.318)**6)
  t.block(u-.005,u+.005,.727-h,.727+h,3.618,3.637,'traffic_steel')
 t.tube(list(outline.exterior.coords)[:-1],3.602,.013,TIN,7,closed=True)
 t.rod((-.028,3.587,1.022),(.028,3.587,1.022),.011,TIN,7)
 for s in [-1,1]:
  glass_light(t,s*.634,.775,3.578,.128,HEAD)
  t.block(s*.639-.052,s*.639+.052,.835,.848,3.59,3.601,TIN)
 rear=facing(m)
 rear.poly(rounded(0,.757,.608,.171,.022),.907,.927,SHADOW)
 # Rear licence plate and a separate municipal permit holder.
 rear.poly(rounded(0,.551,.264,.179,.015),.899,.924,TRIM)
 rear.block(-.123,.123,.467,.631,.921,.929,WHITE)
 for x in [-.109,.109]:
  for z in [.478,.62]:disc(rear,x,z,.928,.004,PLASTIC,.007,5)
 for u in [-.47,.468]:
  rear.block(u-.081,u+.081,.534,.586,.877,.912,TIN)
  rear.block(u-.076,u+.076,.538,.582,.909,.914,TRIM)
 rear.poly(rounded(0,.929,.081,.029,.014),.91,.92,ALL)
 disc(flank(m,-1,-.88),.124,.872,.012,.067,TRIM,.009,18)
 disc(flank(m,-1,-.88),.124,.872,.017,.059,PLASTIC,.009,18)
def rear_lights(m,brakes,high):
 f=facing(m)
 for s in [-1,1]:
  u=s*.767
  f.poly(rounded(u,.706,.154,.361,.073),.789,.843,PLASTIC)
  f.poly(rounded(u,.704,.134,.337,.066),.84,.859,'traffic_darkred')
  f.poly(rounded(u,.699,.125,.304,.061),.856,.871,'traffic_tail')
  f.poly(rounded(u,.742,.122,.096,.027),.868,.881,'traffic_reflector')
  f.poly(rounded(u,.615,.117,.105,.049),.867,.883,'traffic_tail' if brakes else 'traffic_darkred')
  disc(f,u,.605,.882,.038,RED if brakes else 'traffic_tail',.009,17)
  disc(f,u,.608,.887,.017,'traffic_brake' if brakes else'traffic_darkred',.009,14)
  f.poly(rounded(u,.754,.084,.012,.005),.878,.883,AMBER)
  for i in range(7):
   v=.57+.012*i;f.block(u-.039,u+.039,v,v+.0015,.885,.896,'traffic_tail')
 if high:
  f.poly(rounded(0,1.713,.31,.043,.017),.477,.522,TRIM)
  f.poly(rounded(0,1.713,.247,.024,.011),.518,.529,RED)
def interior(m):
 # Right-hand driver's seat and luggage platform opposite, two jump seats,
 # high passenger bench behind the glazed divider with individual headrests.
 m.xyzbox((-.788,-.466,.321),(.788,2.313,.435),SHADOW)
 m.xyzbox((-.759,-.512,.38),(.758,-.078,.697),PLASTIC)
 m.xyzbox((-.724,-.364,.633),(.722,.196,.753),FABRIC)
 for x in [-.482,0,.482]:upholstery(m,x,.029,.642,.465,'traffic_leather')
 upholstery(m,.406,1.721,.609,.505,'traffic_leather')
 m.xyzbox((-.717,1.461,.414),(-.063,2.23,.593),PLASTIC)
 for x in [-.591,-.433,-.257]:m.xyzbox((x,1.446,.59),(x+.057,2.245,.61),SHADOW)
 for x in [-.437,.422]:
  m.xyzbox((x-.191,.963,.482),(x+.189,1.111,1.043),FABRIC)
  for s in [-1,1]:m.rod((x+.174*s,.954,.476),(x+.174*s,.954,1.047),.014,'traffic_rail',6)
 m.xyzbox((-.746,1.114,.391),(.747,1.18,1.128),PLASTIC)
 # Laminated glass partition.
 f=facing(m)
 f.panel(-.712,.711,1.134,1.693,-1.135,GLASS)
 f.windowframe(0,1.101,1.459,.607,.031,-1.167,-1.113,TRIM)
 f.block(-.063,-.051,1.114,1.713,-1.163,-1.116,SEAL)
 m.xyzbox((-.741,2.18,.475),(.744,2.404,1.104),PLASTIC)
 m.xyzbox((.194,2.132,.929),(.611,2.326,1.147),SHADOW)
 steering(m,.397,2.023,1.026,.183)
 f.block(-.069,.091,1.081,1.202,-2.285,-2.197,SEAL)
 f.block(-.058,.082,1.092,1.187,-2.201,-2.193,'traffic_fare')
 m.rod((0,2.074,1.689),(0,2.027,1.581),.009,TRIM,6)
 f.poly(rounded(0,1.568,.212,.069,.027),-2.043,-2.009,TRIM)
 f.poly(rounded(0,1.568,.189,.056,.021),-2.016,-2.005,ALL)
 for s in [-1,1]:
  m.rod((.73*s,.976,1.173),(.73*s,.977,1.571),.011,'traffic_rail',6)
  m.rod((.73*s,1.07,1.173),(.73*s,1.071,1.571),.011,'traffic_rail',6)
  m.rod((.725*s,.969,1.568),(.723*s,1.079,1.568),.011,'traffic_rail',6)
def markings(m,car,no):
 f=facing(m)
 plate(f,0,.753,.934,car.plate)
 f.sign('CITY  OF  EDINBURGH',0,.933,.602,.196,.015,DARK,font='sans',extrude=.0007)
 f.sign(str(6214+no*63),0,.933,.553,.157,.062,TRIM,font='sans',extrude=.0012)
 f.sign('TX4',-.468,.917,.56,.111,.026,YEL,font='sans',extrude=.0012)
 f.sign('BRONZE',.467,.917,.56,.134,.026,YEL,font='roman',extrude=.0012)
 if car.paint=='currant':
  # Narrow, off-white fleet script on the boot of the central cab.
  f.sign('CITY CABS',-.328,.922,.931,.316,.056,WHITE,font='italic',extrude=.0012)
  f.sign('EDINBURGH TAXIS',.344,.922,.93,.352,.042,WHITE,font='sans',extrude=.0009)
  for q in [-.556,-.491]:
   f.beam((-.518,.916),(q,.972),.902,.916,.018,WHITE)
  f.beam((-.517,.834),(-.517,.921),.903,.916,.024,WHITE)
 if no==2:
  f.poly(rounded(.229,1.253,.411,.071,.012),.672,.685,'traffic_fibre')
  f.sign('EDINBURGH TAXIS',.228,.686,1.252,.351,.031,DARK,font='sans',extrude=.0007)
 t=facing(m,True)
 plate(t,0,.362,3.667,car.plate,True)
 t.sign('TAXI',0,2.158,1.784,.247,.056,DARK,font='sans',extrude=.0011,tracking=1.16)
 for s in [-1,1]:
  u=1.742*s
  g=flank(m,s,.878*s)
  g.sign('EDINBURGH',u,.018,.787,.348,.043,WHITE,font='sans',extrude=.001)
  g.sign('TAXI  '+str(6214+no*63),u,.021,.714,.327,.049,WHITE,font='roman',extrude=.001)
  g.rod((u+.251*s,.001,.754),(u+.251*s,.015,.754),.059,WHITE,15)
  g.rod((u+.251*s,.011,.754),(u+.251*s,.019,.754),.048,'traffic_taxi',15)
  g.sign('E',u+.251*s,.023,.754,.046,.054,TRIM,font='roman',extrude=.0013)
def build(fleet,car,path):
 no=int(car.title[:2]);model=car.model;out=fleet.out
 fleet.component(path,'Coachwork  ·  TX4','cab shell',lambda m:shell(m,car))
 fleet.component(path,'Cabin  ·  screens and curved roof','cab glass',lambda m:greenhouse(m,mat(car)))
 fleet.component(path,'Trim  ·  lights and brightwork','cab trim',lambda m:finish(m,model))
 fleet.component(path,'Interior  ·  divider and jump seats','cab interior',interior)
 fleet.wheels(path,car,'cab')
 with out.begin(path,'Hackney carriage  ·  fleet and number plates')as m:markings(m,car,no)
 fleet.component(path,'Tail lamps  ·  pressed lens','cab tail '+('high'if no==3 else 'brake'if no==1 else 'running'),lambda m:rear_lights(m,no in [1,3],no==3))
 lamps(out,path,True,3.592,.78,.634,4.5 if no==1 else .938)
 lamps(out,path,False,-.88,.615,.767,1.786 if no==1 else 1.421 if no==3 else .454)
