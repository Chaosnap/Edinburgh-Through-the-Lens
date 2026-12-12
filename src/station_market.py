"""31–39 Market Street and the Fruitmarket, above the suburban platforms.
Front elevations follow the existing grade with level warehouse floors behind.
The surviving station elevation is built over an older row of vaulted basements.
"""
from station_lib import *
from station_hub import NORTH
from station_ramps import FLOOR
from stone import voussoirs
TERMINUS=Wall(None,(-24.19,176.357),(-42.796,175.238))
HOTEL=Wall(None,(-42.796,175.238),(-77.444,176.067))
SHOPS=Wall(None,(-77.444,176.067),(-105.46,177.177))
GALLERY=Wall(None,(-108.037,177.125),(-138.069,176.127))
N1=Wall(None,(-42.19,158.86),(-23.609,159.24))
N2=Wall(None,(-60.39,160.65),(-42.19,158.86))
N3=Wall(None,(-77.52,160.46),(-60.39,160.65))
N4=Wall(None,(-106.14,161.11),(-77.52,160.46))
N5=Wall(None,(-138.15,161.79),(-108.62,161.21))
TIMBER='station_chest';FRAME='station_sign';ASH='station_sandcut'
def pavement(f,x):return grade(*f.at(x,.143))+.137
def station_rail(f,h,start=.15,stop=None):
 stop=f.L-.16 if stop is None else stop
 for u in [h+.459,h+.903]:f.rod((start,-.127,u),(stop,-.127,u),.027,'station_roofrail',6)
 for x in seq(start,stop,max(1,round((stop-start)/1.734))):
  p=f.at(x,-.127)
  f.m.cyl(p,h-.093,h+.989,.039,'station_roofrail',8,.867,.282)
  for k in [.107,.451,.904]:f.m.cyl(p,h+k-.038,h+k+.033,.063,'station_roofrail',8)
def cornice(f,z,dentils=True,rail=True):
 f.section(-.093,f.L+.092,[(-.53,z-.383),(.057,z-.383),(.129,z-.349),(.161,z-.316),(.146,z-.281),(.172,z-.223),(.314,z-.172),(.353,z-.064),(.347,z+.019),(-.473,z+.021)],'aged',.841,.389)
 f.block(-.06,f.L+.074,z-.052,z+.059,-.641,.382,'coping',.822,.436)
 if dentils:
  tooth(f,.013,f.L-.019,z-.327,round(f.L/.14),'dressdark',.089,.116,.102)
 if rail:station_rail(f,z+.021)
def division(f,x,z,h,d=.159,ma='station_roofrail'):
 p=f.at(x,d)
 f.m.cyl(p,z,h,.067,ma,9,.817,.226)
 for y in np.arange(z+.377,h-.152,1.819):
  f.m.cyl(p,y-.053,y+.051,.096,ma,8,.871,.279)
  f.block(x-.093,x+.093,y-.024,y+.024,-.032,d+.06,ma)
 f.rod((x,d,h-.249),(x,d+.149,h+.018),.066,ma,8)
def warehouse_arch(f,x,width,z,spring,rise,door=False,ma='dress',wide=False,light=False,metal='station_sash',ornate=True):
 r=width*.5;l=x-r;q=x+r
 R=rng('Market Street',f.a,x)
 shape=arcwindow(x,z,width,spring,rise,24)
 # Two setbacks give the freight doors deep, interrupted reveals.
 for s in [-1,1]:
  v=x+s*r
  f.block(v-.087,v+.087,z-.021,spring+.011,-.174,.054,ma,.812,.349)
  f.block(v-.036,v+.036,z-.023,spring+.007,-.29,.025,'dressdark',.882,.282)
 sweep(f,[(r-.036,-.228),(r-.026,.029),(r+.13,.034),(r+.152,-.139)],x,spring,rise-.021,0,pi,22,ma,.839,.236)
 if ornate:
  n=19 if wide else 13
  path=arc(x,spring,r+.104,n,rz=rise+.104)
  outer=arc(x,spring,r+.312,n,rz=rise+.314)
  voussoirs(f,path,outer,ma,.046,-.117,.828,.017)
  if wide:
   sweep(f,[(r+.086,.001),(r+.101,.085),(r+.126,.107),(r+.171,.084),(r+.196,.048),(r+.212,.106),(r+.236,.113),(r+.261,.082),(r+.269,.0)],x,spring,rise+.086,0,pi,29,'aged',.94,.367)
   for s in [-1,1]:
    u=x+(r+.126)*s
    f.block(u-.282,u+.284,spring-.136,spring+.031,-.117,.17,'dressdark',.948,.416)
    f.block(u-.338,u+.338,spring-.042,spring+.051,-.106,.198,ma,.857,.348)
 # Deep dark case and small-paned upper light, built into the opening.
 f.extrusion(arcwindow(x,z+.012,width-.041,spring,rise-.017,21),-.562,-.496,'warmglass'if light else 'window',.911,.149)
 f.tube(arc(x,spring,r-.063,21,rz=rise-.056),-.43,.049,metal,6,.872,.266)
 f.windowframe(x,z,width-.061,spring-z+.014,.083,-.481,-.398,metal)
 f.block(l+.059,q-.058,spring-.068,spring+.053,-.462,-.373,metal)
 if door:
  f.block(l-.041,q+.049,z-.412,z+.068,-.388,.174,'step',.846,.276)
  top=min(z+2.493,spring-.06)
  f.block(l+.074,q-.075,z+.061,top,-.471,-.389,metal,.987,.122)
  f.windowframe(x,z+.137,width-.241,top-z-.243,.063,-.402,-.362,metal)
  for u in ([x]*1 if width<1.51 else [x-r*.418,x+r*.418]):
   d=(width-.482) if width<1.51 else r-.267
   f.block(u-d*.5,u+d*.5,z+.402,top-.239,-.389,-.37,'shopglass' if light else 'station_black')
   f.block(u-d*.44,u+d*.431,z+.471,z+.689,-.368,-.343,'station_zinc')
   f.rod((u+d*.326,-.321,z+.883),(u+d*.326,-.322,z+1.315),.018,ZINC,6)
  if top<spring-.278:f.block(l+.062,q-.064,top-.022,top+.098,-.481,-.361,metal)
 else:
  f.block(x-.031,x+.031,z+.046,spring+rise-.036,-.49,-.396,metal)
  f.block(l+.034,q-.035,(z+spring)*.5-.021,(z+spring)*.5+.042,-.484,-.371,metal)
  f.block(l-.163,q+.169,z-.124,z+.017,-.413,.129,'coping',R.uniform(.73,.975),.341)
 return shape
def upstairs(f,x,z,h,w,ma='dress',sash=TIMBER,light=False):
 a=x-w*.5;b=x+w*.5
 f.panel(a,b,z,h,-.28,'warmglass'if light else'window')
 f.block(a-.03,b+.03,z-.068,h+.059,-.633,-.546,'station_wash'if light else'shadowblue',.731,.261)
 f.windowframe(x,z+.012,w-.022,h-z-.031,.072,-.314,-.201,sash)
 f.block(x-.019,x+.02,z+.073,h-.056,-.27,-.204,sash)
 f.block(a+.06,b-.058,(z+h)*.5-.045,(z+h)*.5+.044,-.285,-.174,sash)
 for s in (-1,1):
  u=x+s*(w*.5+.061)
  f.block(u-.086,u+.086,z-.055,h+.127,-.089,.067,ma,.831,.195)
  f.section(u-.089,u+.092,[(-.013,z-.374),(.094,z-.331),(.11,z-.293),(.171,z-.234),(.261,z-.16),(.263,z-.117),(-.051,z-.117)],'dressdark',.813,.411)
 f.block(a-.179,b+.179,h,h+.137,-.077,.063,ma,.896,.196)
 f.block(a-.264,b+.259,z-.167,z-.024,-.082,.266,'dressdark',.911,.348)
 f.block(a-.277,b+.29,z-.065,z+.026,-.198,.299,'aged',.897,.306)
 return rect(a,z,b,h)
def warehouse(out,path):
 f=TERMINUS
 with out.begin(path,'31 Market Street  ·  five openings over stepped thresholds',.001)as m:
  f=f.swap(m)
  holes=[]
  # Broad cart entries flank two windows. The eastern door belongs to number 32.
  data=[(2.371,3.644,1.124),(6.783,1.684,.842),(9.982,1.637,.819),(13.938,3.504,1.198),(17.456,1.427,.713)]
  for i,(x,w,h)in enumerate(data):
   z=pavement(f,x)
   door=i in (0,3,4)
   if not door:z+=.791
   spring=62.347 if i!=4 else 62.433
   holes.append(warehouse_arch(f,x,w,z,spring,h,door,'stone',i in (0,3),False,'station_black'))
   if i in (0,3):
    f.extrusion(arcwindow(x,z+2.386,w-.212,spring,h-.132,24),-.394,-.302,'station_black',.942,.213)
    for u in seq(x-w*.5+.179,x+w*.5-.168,23):
     a=(u-x)/(w*.5-.107)
     f.block(u-.008,u+.009,z+2.498,spring+(h-.139)*sqrt(max(0,1.-a*a)),-.313,-.296,'station_rail')
    for j,name in enumerate(['THE','EDINBURGH','DUNGEON']):
     f.sign(name,x,-.269,62.961-j*.274,[.467,1.419,1.589][j],[.16,.223,.247][j],'station_dungeon',font='carved',tracking=.977,extrude=.021)
    for k in [-1,1]:
     f.block(x+w*k*.336-.304,x+w*k*.336+.303,z+.264,z+2.365,-.357,-.31,K,.816,.176)
     f.sign('ENTRY'if i==0 else'EXIT',x+w*k*.336,-.303,z+1.79,.469,.102,WHITE,font='sans')
   elif i!=4:
    f.extrusion(arcwindow(x,z+.072,w-.224,spring,h-.114,19),-.416,-.344,'station_coach',.496,.212)
    f.sign('The Edinburgh',x,-.321,z+1.488,1.219,.102,WHITE,font='carved',extrude=.012)
    f.sign('DUNGEON',x,-.322,z+1.317,1.274,.167,'station_dungeon',font='carved',extrude=.012)
  coursing(f,57.586,65.029,holes,'buff','fine',.948,58.543,rich=1,front=.006,bond=.363)
  cornice(f,65.216)
  for u in [.356,8.373,16.137]:division(f,u,pavement(f,u)-.093,64.912,.169,'station_pigeon')
  tablet(f,1.631,.059,63.946,1.661,.186,'station_washlime','MARKET STREET',K,.011,'carved')
  for k in [0,1]:
   g=f.sub(8.427,8.427,.0,1.043)if k==0 else f.sub(8.427,8.427,1.043,.0)
   g.block(.122,.931,62.619,64.181,-.026,.021,K)
   g.sign('EDINBURGH',.517,.026,63.391,.72,.103,'station_dungeon',font='carved')
   g.sign('DUNGEON',.522,.026,63.229,.796,.114,'station_dungeon',font='carved')
  for h in [62.719,64.078]:f.rod((8.427,.01,h),(8.427,1.03,h),.024,K,6)
def hotel(out,path):
 with out.begin(path,'32–39  ·  ashlar openings and upper sashes')as m:
  f=HOTEL.swap(m)
  spacing=f.L/14.
  holes=[]
  for k in range(14):
   x=(k+.5)*spacing
   w=1.371 if k in (2,4)else 1.252
   holes.append(upstairs(f,x,62.162,64.296,w,'buff',WHITE,k in (2,9,10)))
   if k in (4,8,10):continue
   door=k in (3,6,9,11,12,13)
   z=pavement(f,x)+(.018 if door else .638)
   wider=k==9
   u=x+spacing*.5 if wider else x
   holes.append(warehouse_arch(f,u,3.349 if wider else 1.528,z,60.548 if not wider else 60.191,1.171 if wider else .764,door,'stone',wider,k in (1,5,7),K if k>1 else WHITE))
   if k==3:f.sign('33 · 34',u,-.337,60.678,.817,.139,WHITE,font='sans')
  coursing(f,55.824,65.035,holes,'buff','ashlar',.964,56.952,rich=1,front=.0,bond=.387)
  mould(f,.0,f.L,61.913,.584,'aged',.012,'string',.877,.253)
  cornice(f,65.203)
  for k in [0,4,7,11,14]:
   x=k*spacing
   division(f,x,pavement(f,x)-.1,64.961)
  f.sign("Belushi’s",4.481*spacing,.049,61.184,1.906,.381,'station_blue',font='carved',extrude=.043)
  x=12.127*spacing
  f.sign("ST CHRISTOPHER’S INNS",x,.064,61.597,4.724,.159,FRAME,font='sans',extrude=.026)
  for s in [-1,1]:
   q=f.sub(x+1.07,x+1.07,.037,.941)if s<0 else f.sub(x+1.07,x+1.07,.941,.037)
   q.rod((q.L*.5,.003,60.974),(q.L*.5,.082,60.974),.437,'station_blue',21)
   q.sign('Belushi’s',q.L*.5,.088,60.973,.731,.147,WHITE,font='carved',extrude=.009)
  for x in [2.23*spacing,6.84*spacing,10.91*spacing]:
   f.rod((x,.073,61.739),(x,1.378,62.256),.026,K,7)
   f.rod((x,.174,61.512),(x,.823,62.026),.019,K,6)
   f.block(x-.183,x+.188,62.108,62.262,1.196,1.491,'station_rail')
   f.block(x-.124,x+.13,62.086,62.11,1.217,1.433,'station_milky')
def frame(f,a,b,z,h,count,ma=FRAME,light=False):
 # Glazing is recessed to reveal the timber or steel casing, mullions and rails.
 f.block(a-.081,b+.081,z-.1,h+.072,-.713,-.635,'station_panels'if light else'shadowblue',.781,.193)
 f.windowframe((a+b)/2,z,b-a,h-z,.121,-.421,-.131,ma)
 for u,v in zip(seq(a+.101,b-.103,count),seq(a+.101,b-.103,count)[1:]):
  f.panel(u,v,z+.085,h-.081,-.283,'shopglass'if not light else'warmglass')
  f.block(u-.047,u+.047,z+.07,h-.087,-.323,-.164,ma)
  f.block(u+.011,v+.016,h-.675,h-.596,-.328,-.164,ma)
  if h-z>2.311:
   f.block(u,v,z,z+.334,-.276,-.135,ma)
   f.windowframe((u+v)*.5,z+.05,v-u-.109,.239,.022,-.161,-.099,'station_sash')
 return rect(a,z,b,h)
def depot(out,path):
 with out.begin(path,'Fruitmarket  ·  retained merchant frontage and warehouse doors')as m:
  f=SHOPS.swap(m);holes=[]
  step=f.L/10.
  for i in range(10):
   u=(i+.5)*step
   if i<8:
    holes.append(upstairs(f,u,61.874,64.29,1.197,'buff',TIMBER))
   else:
    w=.991
    for z,h in [(62.633,63.812),(57.708,59.973)]:
     holes.append(frame(f,u-w*.5,u+w*.5,z,h,1,FRAME))
     for y in seq(z+.117,h-.074,12):f.block(u-.419,u+.42,y,y+.038,-.138,-.07,'station_sash')
  for k in (0,7):
   x=(k+.5)*step
   holes.append(warehouse_arch(f,x,1.613,pavement(f,x)+.022,60.142,.795,True,'stone',False,False,FRAME))
  x=step
  for a,b in [(x+.102,x+step*3-.213),(x+3*step+.23,x+6*step-.144)]:
   z=max(pavement(f,a),pavement(f,b))
   holes.append(frame(f,a,b,z+.093,60.923,5,FRAME,False))
   f.block(a-.142,b+.157,z-.316,z+.108,-.209,.093,FRAME)
  coursing(f,55.938,64.998,holes,'stone','fine',.973,56.669,rich=1,front=.03,bond=.423)
  f.block(step-.195,7*step+.112,60.93,61.43,-.204,.193,FRAME)
  f.block(step-.23,7*step+.141,61.387,61.485,-.064,.394,'station_rail')
  tooth(f,step-.191,7*step+.083,61.313,92,'station_rail',.13,.081,.174)
  f.sign('Fruitmarket',step*2.32,.223,61.151,1.782,.243,'station_letter',font='sans')
  for k in [0,3.981,8]:
   x=k*step
   division(f,x,pavement(f,x),64.941)
  mould(f,.0,f.L,61.753,.51,'aged',.071,'string',.817,.311)
  cornice(f,65.183)
  # A narrow projecting pink cloth with raised black geometric mark.
  u=step*.953
  for h in [61.856,64.716]:f.rod((u,.021,h),(u,1.159,h),.023,K,6)
  for q in [f.sub(u,u,.203,1.143),f.sub(u,u,1.143,.203)]:
   q.block(0,q.L,61.921,64.653,-.012,.008,'station_banner')
   for a,h in [(.144,62.346),(.144,62.568),(.367,62.568),(.591,62.346)]:
    q.block(a,a+.218,h,h+.213,.008,.016,K)
   q.sign('Fruitmarket',.47,.021,62.086,.726,.119,K,font='sans',extrude=.006)
def modern(out,path):
 with out.begin(path,'Gallery  ·  glass lobby, concrete lintels and cantilever')as m:
  f=GALLERY.swap(m)
  holes=[]
  for i,(a,b)in enumerate([(1.006,4.813),(5.097,9.974),(10.335,14.773),(15.071,19.541),(19.862,24.838),(25.132,29.211)]):
   z=pavement(f,(a+b)*.5)
   holes.append(frame(f,a,b,z+.051,60.513,3,FRAME,i in (2,4)))
   holes.append(frame(f,a, b,61.818 if i!=4 else 60.736,64.131,3,'station_pigeon'))
   f.block(a-.13,b+.121,64.115,64.351,-.026,.175,'aged')
   if i==4:
    for u,h in [(a+.364,58.974),(a+.364,59.304),(a+.693,59.304),(a+1.022,58.974)]:
     f.block(u,u+.327,h,h+.321,-.276,-.263,WHITE)
  coursing(f,56.617,65.125,holes,'buff','ashlar',1.,57.316,rich=0,front=.013,bond=.524)
  for z in [60.65,64.468]:
   f.block(-.079,f.L+.153,z-.076,z+.083,-.144,.943,'station_rail')
   f.block(-.063,f.L+.071,z+.021,z+.103,.925,1.014,'station_zinc')
  for u in seq(.183,f.L-.169,7):
   f.rod((u,.833,pavement(f,u)),(u,.833,60.611),.044,'station_spandrel',7)
   f.rod((u,.839,64.116),(u,.226,64.453),.028,'station_zinc',5)
  f.sign('Fruitmarket',12.19,.951,60.593,2.817,.271,'station_white',font='sans',extrude=.008)
  for x in [2.121,13.221,18.229,24.673]:f.block(x-.044,x+.044,64.611,66.074,-.97,.67,'station_spandrel')
  f.block(2.288,f.L-.733,64.681,66.123,-1.748,-1.281,'canopy')
  f.block(2.066,f.L-.594,66.022,66.167,-14.441,.771,'station_spandrel')
  f.block(2.082,f.L-.551,66.139,66.264,-14.417,.778,'station_zinc')

def north_row(out,path,f,index):
 h=65.079 if index<4 else 65.641
 with out.begin(path,'Over the tracks  ·  warehouse '+str(index+1))as m:
  f=f.swap(m)
  count=round(f.L/3.116)
  step=f.L/count
  # Older coal-blackened retaining courses and lower openings overlooking the rails.
  f.block(-.026,f.L+.027,48.711,56.171,-1.131,.002,'mass',.665,.472)
  f.block(-.047,f.L+.043,55.911,56.203,-1.125,.121,'aged',.824,.441)
  f.block(-.024,f.L+.024,56.191,57.815,-.941,-.026,'rubble',.746,.394)
  holes=[]
  for k in range(count):
   x=(k+.5)*step
   r=.716
   if (index+k)%4!=2:
    f.extrusion(arcwindow(x,50.846,r*2,53.096,r,13),.023,.091,'station_railframe',.741,.418)
    f.tube(arc(x,53.096,r,13),.074,.092,'station_smoke',6)
    f.windowframe(x,50.788,r*2,2.372,.123,.046,.143,'station_smoke')
    for v in seq(-r+.149,r-.147,4):
     f.block(x+v-.023,x+v+.032,50.991,53.095,.092,.118,'station_rail')
   for row in range(2):
    z=58.343+3.566*row;cap=z+1.831
    if (k+row*3+index)%6==1:continue
    rect1=frame(f,x-.677,x+.672,z,cap,2,FRAME,(k+row+3*index)%7==1)
    holes.append(rect1)
    f.block(x-.758,x+.751,z-.097,z+.014,-.071,.147,'coping',.77,.429)
   if k%4==1:division(f,x+step*.479,50.421,h-.121,.196,'station_patina')
  f.poly(box(-.033,57.761,f.L+.042,h-.219).difference(unary_union([Polygon(a)for a in holes])), -.456,.013,'ashlar',.792,.354)
  cornice(f,h,False,index<4)
  if index in (2,3):
   f.block(.184,f.L-.148,60.913,61.213,-.088,.209,'dressdark',.723,.411)
   for x in seq(.248,f.L-.232,10):
    f.block(x-.087,x+.092,60.658,60.974,-.082,.221,'aged',.721,.527)
def bulk(out,path):
 with out.begin(path,'Interlocking roofs and side returns')as m:
  for i,key in enumerate([70826503,70826507,70826506]):
   g=buildings[key][0]
   r=65.069 if i==0 else 65.053 if i==1 else 65.011
   # Make the wall returns follow the survey, including the narrow courtyard
   # introduced into the former fruit store and the sloping service road.
   for f in facades(m,g,.205):
    if abs(f.uy)<.68:continue
    f.block(-.037,f.L+.051,48.797,r-.07,-.872,.005,'ashlar',.746,.274)
   m.solid(g.buffer(-.017),r-.373,r,'station_zinc',.758,.451)
   m.solid(g.buffer(-.218),r-.519,r-.215,'ashlar',.877,.314)
   m.solid(g.buffer(-.913),48.655,r-.101,'station_wash',.498,.321)
   # Linked plant is concentrated on the unseen service side of the eaves.
   f=[TERMINUS,HOTEL,SHOPS][i].swap(m)
   n=3 if i==0 else 6
   for j in range(n):
    x=f.L*(j+.6)/n
    d=-8.617-.916*cos(j+i)
    if i==2 and x>f.L-2:continue
    f.block(x-.784,x+.849,r-.047,r+.317,d-.616,d+.612,'station_spandrel',.733,.232)
    f.block(x-.826,x+.892,r+.297,r+.379,d-.657,d+.668,'station_zinc')
    for k in [-.435,.425]:
     m.cyl(f.at(x+k,d),r+.377,r+.461,.294,IRON,13)
     for a in [-.187,.0,.181]:
      f.block(x+k+a-.014,x+k+a+.016,r+.463,r+.493,d-.249,d+.249,'station_zinc')
    if j%3==0:
     f.block(x-.572,x+.671,r+.017,r+.276,d-5.55,d-.411,'station_aluminium',.729,.268)
     for y in seq(d-5.124,d-.878,5):f.block(x-.6,x+.703,r+.017,r+.316,y-.027,y+.027,'station_zinc')
  # Narrow recess between the former merchants' warehouse and gallery.
  f=m.wall(SHOPS.b,GALLERY.a)
  f.block(-.126,f.L+.158,56.391,61.22,-7.736,-7.54,'ashlar')
  f.block(-.19,f.L+.169,56.216,57.125,-9.094,.124,'station_concrete')
  f.block(-.263,f.L+.273,60.889,61.141,-7.764,-.226,'station_zinc')
  f.block(-.049,f.L+.054,57.064,59.738,-2.139,-2.071,'station_sash')
  for u in seq(.113,f.L-.116,14):f.block(u-.028,u+.032,57.113,59.741,-2.101,-2.019,'station_rail')
def main(out):
 p=out.group(PATH+' / Market Street warehouses','Two-sided street wall above the suburban platforms. Warehouse openings and the later glazed gallery occupy four separate levels of the falling street.',OSM='70826503 · 70826507 · 70826506',HES='LB52353')
 bulk(out,p)
 warehouse(out,p)
 hotel(out,p)
 depot(out,p)
 modern(out,p)
 for i,f in enumerate([N1,N2,N3,N4,N5]):north_row(out,p+' / Platforms 8 and 9',f,i)
