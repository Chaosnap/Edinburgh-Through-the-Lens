"""Platform furnishings and exterior awnings.

Each awning has a measured heading, projection beyond Waverley Bridge and
ridge height. Tubular rafters, cast valance, lighting and notices are separate.
"""
from station_track import *
from station_roof import strip,AL,CLIP,STEEL,PEARL
# First and last transverse widths from the clipped DSM. The hips fall at about 29°,
# leaving a tapering flat cap on the diverging roads. The double-width on the first
# awning is quite conspicuous, hence three distinct roof surfaces plus the end hip.
AWNINGS=[('19',(12.086,66.309),(71.064,78.61),(8.296,5.878),56.019),
         ('17·18',(12.124,78.156),(41.724,83.274),(7.043,6.323),56.056),
         ('15·16',(12.167,96.438),(41.853,98.579),(5.501,4.072),56.066),
         ('13·14',(12.071,110.557),(41.998,110.751),(7.348,5.989),56.478)]
EAVE=54.841
PANEL='station_sheet'
APRON='station_apron'
def old_column(out,path,p,h,white=False):
 ma=PEARL if white else E
 z=FLOOR
 m=make_instance(out,path,'awning shaft'+str(white),'Rain drum and cast post',(*p,z),scale=(1,1,h-z))
 if m:
  with m:
   m.lathe(p,[(z-.072,.239),(z+.128,.251),(z+.253,.184),(z+.36,.178),(z+.405,.191),(z+.437,.184),(z+.496,.14),(h-.576,.119),(h-.529,.136),(h-.487,.139),(h-.422,.126),(h-.262,.234),(h-.221,.246),(h-.159,.251),(h-.151,.283),(h,.297)],ma,14,.929,.186)
   for a in seq(0,tau,10)[:-1]:
    m.rod((*xyplus(p,a,.136),z+.516),(*xyplus(p,a,.115),h-.569),.011,ma,5)
   f=align(p).swap(m)
   f.block(-.286,.286,h-.103,h+.013,-.28,.284,ma)
   m.lathe(p,[(h-.327,.192),(h-.262,.249),(h-.228,.246)],B,16,.841,.278)
def valance(f,h,R):
 L=f.L
 f.block(-.06,L+.053,h-.573,h-.008,-.069,.052,E,.878,.213)
 f.block(-.083,L+.078,h-.127,h+.039,-.151,.12,'station_pine',.961,.382)
 f.block(-.096,L+.081,h-.063,h+.039,.095,.153,'station_fir',1.047,.223)
 f.block(-.07,L+.058,h-.144,h-.111,.037,.094,'station_pine',.92,.349)
 # Deep vertical tongues finish in a shallow ornamental point.
 xs=seq(-.036,L+.031,round(L/.166))
 for l,r in zip(xs,xs[1:]):
  u=(l+r)*.5;h0=h-.576-R.uniform(.008,.021)
  d=R.uniform(.056,.074)
  f.extrusion([(l+.003,h-.136),(l+.004,h0+.019),(u,h0-.027),(r-.004,h0+.019),(r-.003,h-.136)],.046,d,'station_fir',R.uniform(.826,1.216),R.uniform(.079,.416))
 f.block(-.072,L+.067,h-.53,h-.493,.027,.091,'station_pine',.85,.274)
 for x in seq(.114,L-.113,max(1,round(L/3.46))):
  f.block(x-.038,x+.038,h-.519,h-.109,.059,.092,'station_fir',R.uniform(.924,1.209),.295)
def awning(out,path,name,p,q,width,z):
 f=Wall(None,p,q)
 R=rng('Fascia',name)
 L=f.L;h=EAVE
 w0,w1=width
 b=lambda x:(w0+(w1-w0)*x/L)*.5
 reach=min((z-h)/.57,w1*.5-.059)
 apron=lambda x:b(x)-reach
 pitch=(z-h)/reach
 hinge=L-reach
 xs=seq(.813,hinge-.229,max(2,round((hinge-.919)/6.972)))
 path=out.group(path+' / '+name,'Galvanised tin and the tapered leadwork on the flat. Peak '+str(z)+' m above datum.')
 with out.begin(path,'Tapered standing seams and hip flashings')as m:
  f=f.swap(m)
  def cover(coords,top,ma,t=.928,w=.193,gauge=.126):
   v=Polygon([f.at(x,d)for x,d in coords])
   if v.area<1.e-5:return
   high=(lambda x,y:top(*f.local((x,y))))if callable(top) else (lambda x,y:top)
   m.solid(v,lambda x,y:high(x,y)-gauge,high,ma,t,w,bottom='station_pearl')
  # Broad caps have soldered laps and a few local repairs with broken alignment.
  seams=seq(0,hinge,round(hinge/2.443))
  for l,r in zip(seams,seams[1:]):
   a,e=apron(l),apron(r)
   cover([(l,-a),(r,-e),(r,e),(l,a)],z,APRON,R.uniform(.791,1.086),R.uniform(.161,.427))
   f.block(l-.019,l+.038,z-.018,z+.017,-a,a,'station_sheet',R.uniform(.57,.85),.31)
   if a>.388 and R.random()<.33:
    c=R.uniform(-.49,.49)*e
    q0=R.uniform(.116,.339)
    v=R.uniform(l+.076,r-.913)
    cover([(v,c-q0),(v+.841,c-q0*.896),(v+.793,c+q0*.651),(v-.014,c+q0)],z+.007,APRON,R.uniform(.553,.899),R.uniform(.31,.568),.013)
  # Hipped western face and folded seam ribs. Each sloped side is divided into
  # full sheets with independent tones and oxidation, no projected texture.
  cover([(hinge,-apron(hinge)),(L,-b(L)),(L,b(L)),(hinge,apron(hinge))],lambda x,d:h+pitch*(L-x),PANEL,.948,.193)
  for d in seq(-b(L)+.132,b(L)-.132,round(w1/.371)):
   a=max(0.,abs(d)-apron(hinge))/(b(L)-apron(hinge))
   f.rod((hinge+a*reach,d,z-(z-h)*a+.017),(L,d,h+.017),.017,PANEL,4,.874,.213,square=True)
  for s in (-1,1):
   top=lambda x,d:h+pitch*(b(x)-s*d)
   inner=lambda x:s*(apron(x)+max(0.,x-hinge))
   panels=seq(0,hinge,max(2,round(hinge/.386)))+seq(hinge,L,max(2,round(reach/.386)))[1:]
   for l,r in zip(panels,panels[1:]):
    coords=[(l,b(l)*s),(r,b(r)*s)]
    if r<L-.001:coords+=[(r,inner(r))]
    coords+=[(l,inner(l))]
    cover(coords,top,PANEL,R.uniform(.821,1.029),R.uniform(.098,.302))
    f.rod((l,inner(l),top(l,inner(l))+.009),(l,s*b(l),h+.024),.017,PANEL,4,R.uniform(.736,.938),.238,square=True)
   f.rod((0,apron(0)*s,z),(hinge,apron(hinge)*s,z),.044,PANEL,4,.884,.289,square=True)
   f.rod((hinge,apron(hinge)*s,z),(L,b(L)*s,h+.016),.049,PANEL,4,.764,.278,square=True)
 with out.begin(path,'Collected rainwater and tongue-board valance')as m:
  f=f.swap(m)
  for s in (-1,1):
   g=f.sub(0,L,b(0),b(L))if s==1 else f.sub(L,0,-b(L),-b(0))
   valance(g,h,R)
   for delta in [.254,.849,1.627]:
    a=delta*s
    y=h+pitch*delta
    f.rod((0,s*b(0)-a,y-.232),(L-delta,s*b(L-delta)-a,y-.232),.085,E,4,.93,.256,square=True)
   for x in xs:
    d=b(x)*s
    f.rod((x,0,z-.189),(x,s*apron(x),z-.189),.066,E,4,square=True)
    f.rod((x,s*apron(x),z-.192),(x,d,h-.146),.072,E,4,square=True)
    f.rod((x,0,h-.181),(x,d,h-.191),.064,E,4,square=True)
    f.rod((x,.226*s,h-.176),(x,d*.562,h+.195),.047,E,4,square=True)
    f.rod((x,d*.521,h-.132),(x,d*.521,h+.391),.034,E,4,square=True)
    g=m.wall(f.at(x,.029*s),f.at(x,d))
    g.extrusion([(0,h-1.245),(0,h-.168),(1.246,h-.168)]+[(1.246-1.082*cos(t),h-1.27+1.07*sin(t))for t in seq(pi/2,0,8)],-.047,.043,E,.877,.196)
    g.tube([(1.246-1.071*cos(t),h-1.256+1.06*sin(t))for t in seq(pi/2,0,11)],0,.034,E,6)
   for i,(l,r)in enumerate(zip(xs,xs[1:])):
    u=(l+r)/2;d=s*b(u)*.548
    f.block(u-.946,u+.946,h-.314,h-.179,d-.093,d+.089,'station_pearl')
    f.block(u-.883,u+.889,h-.362,h-.29,d-.051,d+.047,'station_fluor')
    for v in [u-.747,u+.747]:f.rod((v,d,h-.192),(v,d,h+.246),.018,IRON,4)
    if (i+(s>0))%3==0:
     # Downpipes turn along the beam and drain beside the principal column.
     v=l+.189
     m.pipe([f.pos(v,d,y)for d,y in [(s*b(l),h-.062),(s*(b(l)-.235),h-.306),(s*.368,h-.464),(s*.076,h-.773),(s*.076,FLOOR+.002)]],.056,E,8,.912,.253)
     for y in [FLOOR+.181,FLOOR+1.577,h-.922]:m.cyl(f.at(v,s*.076),y-.043,y+.042,.078,'station_pine',8)
  valance(m.wall(f.at(L,b(L)),f.at(L,-b(L))),h,R)
  for s in [-1,1]:
   f.rod((0,s*.107,z-.191),(hinge,s*.107,z-.191),.085,E,4,square=True)
   f.rod((hinge,s*.107,z-.191),(L,s*.107,h-.191),.085,E,4,square=True)
  for x in xs:old_column(out,path,f.at(x),h-.204)
  for l,r in zip(xs,xs[1:]):
   for v in [h-.177,h-.428]:
    f.block(l,r,v-.046,v+.048,-.071,.072,E,.974,.215)
   bars=seq(l,r,max(2,round((r-l)/.938)))
   for a,bx in zip(bars,bars[1:]):
    f.rod((a,0,h-.405),((a+bx)*.5,0,h-.174),.03,E,4,square=True)
    f.rod(((a+bx)*.5,0,h-.174),(bx,0,h-.405),.03,E,4,square=True)
  # Plate suspended from the front beam below the hipped roof.
  g=f.sub(L-.067,L-.067,b(L)-.3,-b(L)+.3)
  for v in [-.937,.937]:g.rod((g.L/2+v,0,h-.816),(g.L/2+v,0,h-.293),.026,IRON,6)
  tablet(g,g.L/2,.064,h-.946,2.128,.411,'station_navy','Edinburgh Waverley',WHITE,.015)
 furnish_awning(out,path,f,xs,h,name)
def screen(f,x,d,z,place,number,time0,body=True):
 # A two-line amber departure monitor with a genuine face and rear casing.
 w=2.462
 f.block(x-w*.5,x+w*.5,z-.342,z+.343,d-.182,d,IRON)
 f.windowframe(x,z-.291,w-.14,.604,.049,d-.013,d+.029,K)
 f.block(x-w*.5+.082,x+w*.5-.082,z-.271,z+.288,d,d+.006,'void')
 if body:
  f.sign(time0,x-.851,d+.024,z+.149,.436,.104,'station_led',font='sans')
  f.sign(place,x+.035,d+.024,z+.149,1.184,.111,'station_led',font='sans')
  f.sign('On time',x+.891,d+.024,z+.149,.384,.093,'station_led',font='light')
  f.sign('ScotRail    ·    Please stand behind the yellow line',x,d+.024,z-.136,2.046,.084,'station_led',font='sans')
 if number:
  base=x-.006
  f.block(base-.363,base+.362,z-1.11,z-.323,d-.724,d+.005,'station_navy')
  f.block(base-.368,base+.367,z-1.098,z-.973,d-.731,d+.016,'station_blue')
  f.sign(number,base,d+.029,z-.66,.524,.424,WHITE,font='sans')
def displays(out,path,x,y,a,k,place,time0,height=54.061,maxz=58.701):
 p=(x,y,height)
 m=make_instance(out,path,'screen'+str((place,time0,k)),'Platform '+k+'  ·  display case',p,a)
 # Lettering is an editable curve and remains individual even when boxes can be instanced.
 obj=m or out.begin(path,'Platform '+k+'  ·  second board')
 with obj:
  f=align(p[:2],a).swap(obj)
  screen(f,0,.093,height,place,k,time0)
  q=f.sub(1.243,-1.243,-.094)
  q.panel(.078,2.404,height-.314,height+.312,.006,'station_navy')
  q.sign('Edinburgh',1.241,.016,height,1.664,.221,WHITE,font='sans')
  for u in [-.971,.971]:
   f.rod((u,0,height+.312),(u,0,maxz),.024,IRON,6)
def portal_light(out,path,p,q,h=56.38,watts=174):
 f=Wall(None,p,q)
 with out.begin(path,'Suspended strip lamps')as m:
  f=f.swap(m)
  for x in seq(0,f.L,2):
   f.block(x-1.182,x+1.182,h,h+.137,-.146,.143,'station_pearl')
   f.block(x-1.144,x+1.144,h-.066,h+.011,-.118,.118,'station_fluor')
   for u in (x-.916,x+.916):
    f.rod((u,0,h+.107),(u,0,59.116),.021,IRON,6)
  out.light(path,'Bridge soffit',f.pos(f.L*.5,0,h-.14),(1.,.815,.641),watts,target=f.pos(f.L*.5,0,51.104),size=(f.L*.79,2.86))
def under_bridge(out,path):
 for i,(a,b)in enumerate([((-7.941,61.285),(9.361,65.259)),((-8.106,74.152),(9.572,76.976)),((-8.447,91.126),(9.038,94.222)),((-8.623,110.188),(9.087,110.5)),((-7.998,124.633),(8.963,124.247)),((-8.117,136.552),(8.984,136.651))]):
  portal_light(out,path,a,b,56.531-.11*i,264)
  u,v=a
  y=v-.354
  out.light(path,'Opal undercroft',(-20.,y,56.862),(.89,.905,1.),189,target=(-20.,y,50.871),size=(16.24,5.168))
 for x,y in [(-43.63,90.16),(-77.41,89.65),(-76.84,125.85),(-42.63,125.441)]:
  out.light(path,'High bay strip',(x,y,57.491),(1.,.839,.649),281,target=(x,y,51.086),size=(10.64,6.523))
 # A narrow pair of duty boards sits on the concourse side of each portal.
 for i,(x,y,n,t,p)in enumerate([(-12.237,61.298,'19','11:37','Dundee'),(-12.746,73.372,'18','11:42','Stirling'),(-12.566,91.773,'15','11:58','Aberdeen'),(-12.541,111.593,'14','12:06','Glasgow Queen St'),(-12.323,124.341,'11','12:08','Haymarket'),(-12.18,138.26,'10','12:12','Carlisle')]):
  displays(out,path,x,y,-pi/2,n,p,t,54.3,59.794)
def main(out):
 path=out.group(PATH+' / West canopies','Four open platform awnings in the gardens cutting. Measured ridge levels approximately 56.0 m OD on the first three and 56.48 m on the fourth.')
 for name,p,q,w,z in AWNINGS:awning(out,path,name,p,q,w,z)
 under_bridge(out,path+' / Under Waverley Bridge')

 open_platforms(out,path+' / Platform furniture')
def bench(out,path,p,angle,n=4):
 # Slats and metal arms, joined back-to-back on a shared base.
 obj=make_instance(out,path,'station bench'+str(n),'Back-to-back timber seating',(*p,FLOOR),angle)
 if not obj:return
 with obj:
  f=align(p,angle).swap(obj)
  z=FLOOR;w=n*.604
  for s in [-1,1]:
   for k in range(6):
    d=s*(.142+.069*k);h=z+.441+.016*cos(k*1.357)
    f.block(-w*.5,w*.5,h-.039,h,d-.031,d+.031,'station_teak',.824+.112*sin(k*1.394),.287)
   for k in range(5):
    d=s*(.167-.0137*k);h=z+.562+k*.077
    f.block(-w*.5,w*.5,h-.029,h+.038,d-.022,d+.026,'station_panels',.983+.085*sin(k*2.113),.225)
   for x in seq(-.5*w+.024,.5*w-.024,n):
    obj.pipe([f.pos(x,s*d,z+h)for d,h in [(.357,.431),(.363,.616),(.341,.656),(.298,.669),(.139,.669),(.117,.651),(.129,.48)]],.023,'station_coolmetal',7)
  for x in [-w*.35,w*.35]:
   f.block(x-.085,x+.085,z-.023,z+.046,-.411,.414,'station_rail')
   for s in [-1,1]:
    f.rod((x,s*.28,z+.023),(x,s*.103,z+.374),.031,'station_rail',4,square=True)
    f.rod((x,s*.079,z+.374),(x,s*.042,z+.886),.031,'station_rail',4,square=True)
   f.block(x-.043,x+.043,z+.339,z+.399,-.49,.491,'station_rail')
def stopboard(out,path,p,angle,label=False):
 obj=make_instance(out,path,'station name','ScotRail nameboard',(*p,FLOOR),angle)
 z=FLOOR
 sign=obj or out.begin(path,'Station name  ·  Edinburgh Waverley')
 with sign:
  f=align(p,angle).swap(sign)
  if obj:
   for v in [-1.257,1.257]:
    f.block(v-.084,v+.084,z-.053,z+2.331,-.078,.078,'station_navy')
    f.block(v-.113,v+.113,z,z+.131,-.107,.103,'station_graphite')
   f.block(-1.26,1.26,z+1.678,z+2.327,-.072,.072,'station_navy')
  for a in [f,f.sub(0,-1)]:
   if obj:a.panel(-1.197,1.194,z+1.922,z+2.008,.073,'station_stripe')
   a.sign('Edinburgh Waverley',0,.078,z+2.161,2.117,.194,WHITE,font='sans',extrude=.0028)
   a.sign('Way out',-.758,.079,z+1.812,.578,.113,'station_hi-vis',font='sans',extrude=.0028)
   if label:a.sign(label,.873,.078,z+1.802,.314,.131,WHITE,font='sans',extrude=.0028)
def litter_bin(out,path,p,angle):
 z=FLOOR
 obj=make_instance(out,path,'waste','Litter and mixed recycling',(*p,z),angle)
 if not obj:return
 with obj:
  f=align(p,angle).swap(obj)
  for k in [-1,1]:
   x=k*.247
   ma='station_navy' if k<0 else 'station_blue'
   f.block(x-.236,x+.234,z+.011,z+.943,-.256,.247,ma,.89,.332)
   f.block(x-.244,x+.244,z+.081,z+.147,-.259,.254,'station_graphite')
   f.block(x-.242,x+.241,z+.921,z+.962,-.263,.25,'station_rail')
   for s in (-1,1):
    d=s*.247
    f.panel(x-.138,x+.136,z+.724,z+.864,d+.007*s,'void')
    f.panel(x-.138,x+.138,z+.552,z+.661,d+.009*s,'station_pearl')
def furnish_awning(out,path,f,xs,h,name):
 z=FLOOR
 for k,(a,b)in enumerate(zip(xs,xs[1:])):
  c=(a+b)*.5
  if name=='13·14' and abs(f.at(c)[0]-23.)<1.77:continue
  if k%4==1:
   stopboard(out,path,f.at(c),f.angle,name.replace('·',' | '))
  else:
   n=4 if b-a<6.871 else 5
   bench(out,path,f.at(c),f.angle,n)
  if k%3==0:litter_bin(out,path,f.at(b-1.047),f.angle)
 # Lit running-in signs and a few legible duty numbers at the outer column.
 with out.begin(path,'Overhead platform numbers')as m:
  g=f.swap(m);c=xs[-1]-.465
  for s,num in zip([1,-1],reversed(name.split('·'))):
   d=s*.621
   g.rod((c,d,h-.689),(c,d,h-.156),.026,IRON,6)
   g.block(c-.267,c+.267,h-1.171,h-.629,d-.267,d+.267,'station_navy')
   g.block(c-.273,c+.273,h-1.164,h-1.096,d-.273,d+.273,'station_blue')
   for theta in range(4):
    v=align(f.at(c,d),f.angle+.5*pi*theta).swap(m)
    v.sign(num,0,.271,h-.851,.373,.304,WHITE,font='sans',extrude=.003)
def openlight(out,path,p,angle):
 obj=make_instance(out,path,'twin fluorescent','Paired platform lights',(*p,FLOOR),angle)
 if not obj:return
 with obj:
  f=align(p,angle).swap(obj)
  z=FLOOR;h=z+4.764
  obj.lathe(p,[(z-.054,.189),(z+.094,.182),(z+.131,.13),(z+.742,.124),(z+.847,.087),(h-.112,.059),(h-.036,.082),(h+.059,.083)],'station_coolmetal',10,.939,.215)
  for s in [-1,1]:
   d=s*.53
   f.rod((0,0,h-.067),(0,d,h-.016),.043,'station_coolmetal',6)
   f.block(-.468,.464,h-.059,h+.071,d-.166,d+.161,'station_pearl',.89,.266)
   f.block(-.421,.414,h-.088,h-.055,d-.131,d+.129,'station_milky')
def open_platforms(out,path):
 # Positions lie between the OSM through roads, with the last few lamps and
 # stop markers following the converging islands beyond the roof.
 wayside=[('19',(74.147,79.369),(109.84,87.102),[.0,.432,.873]),
          ('17 · 18',(45.996,83.82),(85.103,89.762),[.026,.418,.877]),
          ('15 · 16',(44.693,99.476),(109.667,102.101),[.016,.317,.639,.93]),
          ('13 · 14',(44.244,111.347),(109.752,112.682),[.112,.393,.668,.919]),
          ('11 · 12',(15.527,124.959),(61.362,122.133),[.041,.373,.681,.941])]
 for name,p,q,stations in wayside:
  f=Wall(None,p,q)
  for i,v in enumerate(stations):
   x=f.L*v
   openlight(out,path,f.at(x),f.angle)
   if i==0 and name!='19':stopboard(out,path,f.at(x+3.682),f.angle)
   if i==1 and name not in ('17 · 18','11 · 12'):
    bench(out,path,f.at(x-3.292),f.angle,3)
  with out.begin(path,'White stop marker  ·  '+name)as m:
   z=FLOOR
   g=align(f.at(f.L-1.52),f.angle+pi/2).swap(m)
   g.block(-.051,.051,z-.018,z+2.158,-.046,.041,'station_coolmetal')
   for a in [g,g.sub(0,-1)]:
    tablet(a,0,.091,z+2.074,.387,.414,'station_blue','S',WHITE,.012)
   # Galvanised maintenance gates across the narrow end of the island.
   g=f.sub(f.L-.322,f.L-.322,.838,-.838,m)
   for x in seq(0,g.L,13):
    g.block(x-.021,x+.021,z+.071,z+1.123,-.025,.024,E,.952,.27)
   for x in [0,g.L]:g.block(x-.049,x+.049,z-.072,z+1.168,-.057,.061,E)
   for u in [.118,1.12]:g.block(-.054,g.L+.051,z+u-.033,z+u+.038,-.042,.044,E)
   tablet(g,.838,.07,z+.843,.621,.191,WHITE,'No entry',K,.013)
 # Flashings at the fixing of the outermost central support.
 with out.begin(path,'Leadwork beneath first gantry shoe')as m:
  f=m.wall((22.431,110.712),(23.573,110.721))
  f.block(.033,1.111,56.374,56.531,-.427,.427,'station_zinc',.868,.397)
  f.block(.18,.966,56.48,56.691,-.333,.336,'station_rail',.894,.418)
  for x in [.231,.907]:
   for d in [-.271,.271]:m.cyl(f.at(x,d),56.667,56.739,.036,'station_zinc',6)
