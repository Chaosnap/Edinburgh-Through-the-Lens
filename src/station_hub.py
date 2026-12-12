"""The round corner at 31 and 33 Waverley Bridge.

The rear elevation retains three much sootier sandstone arches. Beside them
is the much paler blind timber bay visible in the original long lens view.
The two shopfronts step round the bend beneath one continuous curved cornice.
Reference: Historic Environment Scotland LB52352.
"""
from station_lib import *
from stone import voussoirs
from station_ramps import FLOOR
WEST=Wall(None,(-10.373,158.019),(-10.543,173.387))
NORTH=Wall(None,(-23.571,157.902),(-10.373,158.019))
SOUTH=Wall(None,(-14.278,176.875),(-24.19,176.357))
ROUND=[(-14.278+3.735*cos(t),173.387+3.488*sin(t))for t in seq(0,pi/2,48)]
PAINT='station_seaside';FASCIA='station_walltop';TRIM='station_sash';SKIRT='station_chest'
TOP=64.913
COUNTER=60.219
def crown(f,lo=0,hi=None,door=False):
 hi=f.L if hi is None else hi
 # Raised bead, fillets and a return drip below a timber dentil cornice.
 f.block(lo,hi,63.994,64.667,-.481,.067,PAINT,.804,.212)
 f.section(lo,hi,[(-.096,64.016),(.138,64.016),(.151,64.058),(.132,64.092),(.087,64.104),(.09,64.209),(.061,64.224),(.067,64.51),(.104,64.526),(.132,64.563),(.137,64.637),(.237,64.69),(.241,64.775),(-.113,64.775)],PAINT,.926,.211)
 f.block(lo,hi,64.737,64.785,-.286,.271,TRIM,.807,.269)
 f.block(lo,hi,64.759,64.978,-.439,.019,PAINT,.81,.301)
 n=max(2,round((hi-lo)/.095))
 for a,b in zip(seq(lo,hi,n),seq(lo,hi,n)[1:]):
  f.block(a+.012,b-.011,64.592,64.701,.079,.205,'station_putty',.818,.283)
 if not door:
  f.block(lo,hi,64.798,65.326,-.072,.126,FASCIA,.941,.135)
  f.block(lo,hi,65.309,65.346,-.081,.143,TRIM,.823,.338)
  f.block(lo,hi,64.804,64.837,-.006,.151,TRIM,.824,.289)
def upright(f,x,south=False,big=False):
 w=.185 if big else .132
 f.block(x-w,x+w,59.326,64.068,-.416,.116,PAINT,.938,.147)
 f.block(x-w-.021,x+w+.021,59.291,60.66,-.264,.143,TRIM,.882,.26)
 f.block(x-w-.027,x+w+.027,60.642,60.681,-.238,.17,'station_pigeon',.855,.179)
 f.block(x-w-.022,x+w+.022,60.677,61.589,-.046,.138,PAINT,.956,.169)
 if south:
  for u in seq(x-w+.027,x+w-.025,4):f.rod((u,.127,61.713),(u,.127,62.738),.011,'station_putty',6)
  f.windowframe(x,60.781,w*1.583,.671,.014,.124,.16,'station_putty')
 f.block(x-w-.023,x+w+.023,61.512,61.574,.05,.171,'station_putty',.941,.214)
 f.band(62.735,.071,.169,PAINT,x-w-.025,x+w+.026)
 f.band(62.806,.084,.196,PAINT,x-w-.048,x+w+.047)
 f.band(62.87,.038,.221,'station_putty',x-w-.067,x+w+.067)
 f.block(x-.051,x+.053,62.927,63.684,.066,.139,PAINT)
 f.extrusion([(x-.046,63.731),(x+.043,63.731),(x+.117,64.041),(x-.122,64.041)],.068,.168,'station_putty',.879,.19)
def routeglyph(f,x,d,z,w,ma):
 # Twin intersecting hoops echo the etched door furniture, cut as physical metal.
 r=w*.463
 f.tube(ngon(x,z,r,24),d,.017,ma,5,closed=True)
 for s in [-1,1]:
  f.tube([(x+cos(a)*r,z+s*.113+s*.071*sin(a*2.))for a in seq(0,pi,15)],d,.012,ma,5)
def westbay(f,a,b,index,door=False,south=False):
 x=(a+b)*.5
 r=(b-a)*.5-.117
 z=62.845
 h=min(1.056,r*.946)
 y=COUNTER
 rect0=box(a,62.814,b,64.099)
 cut=Polygon(arcwindow(x,59.67,r*2,z,h,24))
 f.poly(rect0.difference(cut),-.349,.064,PAINT,.931,.131)
 sweep(f,[(r-.015,-.033),(r-.015,.114),(r+.011,.141),(r+.043,.147),(r+.068,.112),(r+.087,.119),(r+.098,.149),(r+.124,.133),(r+.137,.018)],x,z,h-.013,0,pi,23,PAINT,.884,.208)
 for s in [-1,1]:
  u=x+s*r
  f.block(u-.026,u+.026,60.512,62.877,-.197,.091,TRIM,.947,.186)
 if not door:
  f.block(a-.022,b+.021,59.331,60.629,-.331,.022,SKIRT,.889,.334)
  f.block(a,b,60.587,60.714,-.283,.114,'station_pigeon',.873,.279)
  f.block(a,b,60.704,60.745,-.233,.099,TRIM)
  f.panel(x-r,x+r,60.736,z,-.072,'shopglass')
  f.block(x-r,x+r,62.553,62.647,-.122,.014,TRIM)
  # Transoms carry signs in real curved frames; no printed window cards.
  back=['station_travel','station_tour','station_coachblue','station_coachblue','station_chest','station_coachblue'][index%6]
  f.extrusion(arcwindow(x,62.629,(r-.021)*2,z,h-.023,24),-.099,-.035,back)
  if south:
   if index==2:f.sign('TravelHub',x,-.012,63.112,r*1.548,.244,WHITE,font='sans',extrude=.008)
   else:routeglyph(f,x,-.015,63.056,.522,WHITE)
  elif index==0:
   routeglyph(f,x-1.014,-.004,63.111,.286,WHITE)
   f.sign('Lothian Buses',x+.133,-.007,63.126,r*1.214,.232,WHITE,font='sans',extrude=.009)
  elif index==1:
   for t,i in [('EDINBURGH',0),('BUS TOURS',1)]:
    f.sign(t,x,-.011,63.321-i*.272,1.716,.221,K,font='sans',extrude=.006)
  elif index==3:
   f.sign('Edinburgh Trams',x,-.008,63.115,r*1.464,.217,WHITE,font='light',extrude=.006)
  elif index==5:
   f.sign('EDINBURGH BUS TOURS',x,-.007,63.177,r*1.503,.152,WHITE,font='sans',extrude=.006)
   f.block(x-r,x+r,62.739,62.846,-.02,.005,'station_tour')
  if not south:
   # Backlit cream frames inside the displays, with small ticket dispensers.
   f.block(x-.381,x+.397,60.654,61.812,-.876,-.68,'station_pigeon')
   f.windowframe(x,60.798,.984,1.572,.147,-.784,-.641,'station_milky')
   f.block(x-.347,x+.347,61.037,62.188,-.712,-.591,'station_chest')
   f.block(x-.287,x+.294,61.412,61.687,-.628,-.583,'station_signlit')
   f.block(x-.128,x+.116,61.176,61.246,-.603,-.566,K)
   for j in range(5):
    f.block(x-.213,x+.218,61.483+j*.029,61.49+j*.029,-.584,-.576,'station_coachblue')
  else:
   f.block(x-.639,x+.641,60.824,61.632,-.772,-.069,'station_chest')
   f.windowframe(x,60.884,1.128,.66,.028,-.127,-.064,'station_white')
 else:
  f.block(a,b,59.411,y+.012,-.372,.164,'step',.891,.141)
  f.extrusion(arcwindow(x,62.831,r*2,z,h,22),-.107,-.083,'window')
  f.panel(x-r,x+r,y+.037,z,-.108,'shopglass')
  f.windowframe(x,y+.01,r*2,z-y+.033,.057,-.164,-.049,TRIM)
  f.block(a+.151,b-.145,62.607,62.654,-.124,-.036,WHITE)
  routeglyph(f,x,-.069,61.648,r*1.864,'station_letter')
  f.block(x-r+.091,x-r+.166,60.957,61.962,-.061,.041,'station_stainless')
  f.block(x-r+.12,x-r+.199,61.039,61.294,-.027,.037,B)
def bend(out,path):
 with out.begin(path,'Radius at Market Street  ·  fanlights and bent sheets')as m:
  for i,(a,b)in enumerate(zip(ROUND,ROUND[1:])):
   f=m.wall(a,b)
   crown(f,-.021,f.L+.019)
   t=i%24
   y=62.856
   h=63.832
   zs=[y+(h-y)*sqrt(max(0.,1.-((k/24-.5)*2)**2))for k in [t,t+1]]
   f.extrusion([(-.005,62.589),(f.L+.006,62.589),(f.L+.006,zs[1]),(-.005,zs[0])],-.107,-.067,'station_coachblue'if i<24 else 'station_travel')
   f.extrusion([(-.008,zs[0]),(f.L+.009,zs[1]),(f.L+.009,64.085),(-.008,64.085)],-.218,.064,PAINT,.913,.197)
   f.beam((-.018,zs[0]),(f.L+.019,zs[1]),.028,.144,.09,'station_putty')
   f.block(-.015,f.L+.017,59.478,60.728,-.349,.036,SKIRT,.877,.294)
   f.block(-.027,f.L+.018,60.687,60.744,-.193,.089,'station_pigeon')
   f.panel(-.003,f.L+.004,60.737,62.604,-.072,'shopglass')
   f.block(-.014,f.L+.018,62.551,62.624,-.112,.001,TRIM)
   if i==24:upright(f,.0,True)
   if t%8==0:f.block(-.023,.025,60.713,62.595,-.164,-.013,'station_sash')
   if t==12:
    f.block(-.496,.504,60.698,61.481,-1.131,-.563,'station_chest')
    f.block(-.541,.542,61.463,61.553,-1.114,-.541,'station_letter')
    f.block(-.254,.253,61.521,61.941,-.937,-.873,'station_sign')
    f.block(-.178,.176,61.634,61.839,-.894,-.868,'station_milky')
    f.block(-.542,.541,62.319,62.413,-.936,-.739,'station_signlit')
   word='CITY TOURS' if i<24 else 'TICKETS'
   letter=t-(24-len(word))//2
   if 0<=letter<len(word) and word[letter]!=' ':
    f.sign(word[letter],f.L*.5,-.059,63.123,min(.086,f.L*.78),.14,WHITE,font='sans',extrude=.006)
def backarch(f,x,y,r,h,w,ma='dress',blind=False):
 # The shutter in the fourth bay of the old classical elevation is legible in the
 # telephoto view. The three preceding windows retain their slender Georgian glazing.
 if blind:
  f.extrusion(arcwindow(x,y,r*2,h,r,22),-.314,-.118,'station_chest')
  for s in [-1,1]:f.block(x+r*s-.054,x+r*s+.054,y-.04,h+.018,-.153,.037,ma)
  for l,b in zip(seq(y,h,7),seq(y,h,7)[1:]):
   f.block(x-r+.032,x+r-.032,l+.006,b-.003,-.121,-.059,'station_frosted',.857+.052*sin(l*7),.226)
  f.extrusion(arcwindow(x,h-.032,2*r-.077,h,r-.045,17),-.111,-.076,'station_bluegrey')
  for a in seq(.369,pi-.369,5):
   f.rod((x,-.032,h),(x+cos(a)*(r-.047),-.032,h+sin(a)*(r-.047)),.012,'station_chest',5)
  f.block(x-r-.026,x+r+.027,h-.061,h+.031,-.065,.029,'station_chest')
 else:
  f.extrusion(arcwindow(x,y,r*2-.071,h,r-.034,21),-.312,-.286,'window')
  f.extrusion(arcwindow(x,y,r*2-.043,h,r-.021,21),-.586,-.501,'station_smoke',.473,.296)
  f.windowframe(x,y,r*2-.011,h-y+.039,.064,-.321,-.224,'station_sash')
  f.tube(arc(x,h,r,21),-.247,.047,'station_sash',8)
  for a in seq(y+.438,h-.468,max(1,round((h-y)/.464)-2)):
   f.block(x-r+.061,x+r-.058,a-.017,a+.017,-.289,-.238,'station_putty',.588,.432)
  for a in [-.46,.0,.46]:
   v=x+r*a
   f.block(v-.019,v+.019,y+.044,h+r*sqrt(1.-a*a)-.044,-.285,-.234,'station_putty',.638,.393)
  f.block(x-r+.036,x+r-.034,h-.085,h-.011,-.288,-.216,'station_pigeon',.618,.441)
 for sign in [-1,1]:
  v=x+r*sign
  f.block(v-w*.393,v+w*.393,y-.021,h+.011,-.193,.054,ma,.83,.291)
  f.block(v-w*.616,v+w*.617,h-.081,h+.043,-.178,.143,ma,.878,.324)
 sweep(f,[(r-.05,-.158),(r-.061,.019),(r-.016,.087),(r+.008,.126),(r+.053,.141),(r+.076,.107),(r+.117,.079),(r+.129,.114),(r+.16,.112),(r+.176,.034),(r+.196,-.054)],x,h,r-.051,0,pi,24,ma,.863,.291)
 f.block(x-r-.121,x+r+.119,y-.136,y-.041,-.119,.119,ma,.84,.412)
 f.block(x-r-.15,x+r+.154,y-.06,y+.025,-.293,.154,'coping',.814,.473)

def north_face(out,path):
 with out.begin(path,'Waverley Bridge view  ·  blind timber bay and surviving stone windows')as m:
  f=NORTH.swap(m)
  cut=f.L-2.241
  dark=f.sub(0,cut)
  width=dark.L/3.
  holes=[]
  for k in range(3):
   x=width*(k+.51)
   y=61.289;h=63.271;r=.674
   holes.append(arcwindow(x,y,r*2,h,r,25))
   backarch(dark,x,y,r,h,.219,'aged')
   voussoirs(f,arc(x,h,r+.169,13),arc(x,h,r+.386,13),'aged',.055,-.087,.724,.034)
   f.block(x-r-.306,x+r+.311,60.422,60.536,-.078,.096,'smoke',.678,.471)
   f.block(x-r-.29,x+r+.29,60.575,61.063,-.145,.016,'station_smoke',.895,.483)
  coursing(dark,60.076,64.924,holes,'smoke','fine',.761,60.104,exposure=1.131,rich=1,front=.011,bond=.328)
  u=[width*(k+.51)for k in range(3)]
  for a,b in zip([0]+[p+.68 for p in u],[p-.68 for p in u]+[cut]):
   mould(dark,a,b,63.196,.618,'aged',.027,'string',.715,.542)
  f.block(-.026,cut,64.241,64.428,-.081,.139,'smoke',.631,.516)
  f.block(-.027,cut+.081,64.426,64.469,-.148,.171,'aged',.721,.456)
  # Moulded brackets support the soot-darkened cap.
  tooth(dark,.035,cut-.02,64.535,33,'aged',.191,.223,.074,1)
  f.section(-.196,cut+.151,[(-.497,64.655),(.122,64.655),(.161,64.719),(.272,64.762),(.328,64.799),(.383,64.878),(.387,64.961),(.337,65.019),(-.39,65.019)],'aged',.633,.462)
  # Interlaced ribbon in the partly sheltered frieze.
  for i in [-1,1]:
   pts=[(u,64.352+i*.053*cos((u-.04)/.201*pi))for u in seq(.047,cut-.054,204)]
   f.tube(pts,.159,.016,'station_smoke',5,.737,.329)
  n=f.sub(cut,f.L)
  o=n.L*.51
  y=61.956;r=.531;h=63.368
  n.poly(box(-.027,60.048,n.L,64.726).difference(Polygon(arcwindow(o,y,r*2,h,r,22))),-.389,-.008,'station_putty',.913,.262)
  backarch(n,o,y,r,h,.211,'station_washlime',True)
  n.block(.024,n.L-.066,60.178,61.743,-.038,.051,'station_putty',.821,.303)
  n.windowframe(o,60.486,n.L-.354,1.026,.039,.047,.083,'station_washlime',.856,.284)
  n.block(.0,n.L+.09,63.257,63.362,.031,.113,'station_washlime',.797,.239)
  n.block(-.082,n.L+.077,64.229,64.535,-.279,.106,'station_putty',.746,.294)
  n.block(-.047,n.L+.091,64.517,64.582,-.213,.158,'station_washlime',.813,.281)
  n.block(-.088,n.L+.225,64.625,64.751,-.117,.227,'station_pigeon',.883,.291)
  n.block(-.087,n.L+.214,64.739,64.871,-.374,.218,'station_pigeon',.792,.336)
  for x in [.055,n.L-.084]:
   n.block(x-.099,x+.106,60.106,64.656,-.312,.103,'station_putty',.839,.219)
   n.block(x-.123,x+.119,63.308,63.393,-.027,.144,'station_washlime')
  # Heavy shaft tying the extension into the bridge abutment, with short downpipe.
  n.block(n.L-.108,n.L+.118,59.957,61.607,-.289,.151,PAINT,.752,.374)
  m.cyl(n.at(.026,.171),59.683,64.799,.066,IRON,10,.756,.387)
  for z in [60.631,62.163,63.811,64.401]:m.cyl(n.at(.026,.171),z,z+.087,.082,IRON,10)
  n.rod((.026,.17,64.427),(.287,.27,64.854),.066,IRON,8)
  for l,b in [(51.087,54.922),(55.21,59.981)]:
   f.block(-.017,f.L+.03,l-.722,b+.132,-.763,-.024,'mass',.663,.557)
   for x in seq(.957,cut-.786,3):
    z=l+.441;spring=b-1.129;r=.612
    f.extrusion(arcwindow(x,z,2*r,spring,r,14),.007,.019,'station_sash',.683,.143)
    sweep(f,[(r,.011),(r,.133),(r+.239,.129),(r+.244,.011)],x,spring,r,0,pi,14,'aged',.701,.387)
    f.block(x-r-.051,x+r+.05,z-.094,z,.006,.133,'smoke')
    for u in [x-r,x,x+r]:f.block(u-.046,u+.047,z+.026,spring,.0,.085,'station_wash')
    f.block(x-r-.067,x+r+.067,spring-.073,spring+.041,.003,.101,'aged')
   f.block(-.099,f.L+.067,b-.109,b+.183,-.718,.117,'mass',.772,.394)
  f.block(-.09,f.L+.167,48.553,50.663,-1.291,.126,'rubble',.719,.511)
  # The bridge parapet terminates just before a worked ashlar pier at the corner.
  q=m.wall((-10.388,157.164),(-10.376,158.1))
  q.block(0,q.L,49.22,60.909,-.317,.122,'ashlar',.751,.361)
  q.block(.031,q.L,60.767,60.976,-.427,.164,'coping',.752,.324)
  q.block(.025,q.L,60.977,61.077,-.466,.188,'coping',.824,.296)
  for h in [64.976,65.266,65.585]:
   f.rod((.021,-.21,h),(cut,-.21,h),.029,'station_roofrail',7)
  for u in seq(.064,cut-.128,9):m.cyl(f.at(u,-.21),64.913,65.719,.036,'station_roofrail',7)
  # Bus tour header on the parapet is separate from the newer curved shop fascia.
  f.block(2.141,cut-.396,65.21,65.873,-.266,-.102,'station_coachblue',.879,.163)
  f.block(2.114,cut-.371,65.832,65.893,-.288,-.068,'station_rail')
  f.sign('EDINBURGH BUS TOURS',(cut+1.734)*.5,-.096,65.557,5.585,.196,'station_letter',font='sans',tracking=1.036,extrude=.007)
  for x in [2.326,6.2,cut-.581]:f.block(x-.061,x+.061,64.78,65.872,-.324,-.238,'station_rail')
def outside(out,path):
 with out.begin(path,'Curved glazed shopfront  ·  timber astragals, cornice, fascia',.002)as m:
  for i,f in enumerate([WEST.swap(m),SOUTH.swap(m)]):
   crown(f)
   pts=seq(0,f.L,4)if i else [0,3.079,6.095,7.682,10.556,12.242,f.L]
   for k,(a,b)in enumerate(zip(pts,pts[1:])):
    westbay(f,a,b,k,k in (2,4) and i==0,i)
   for j,u in enumerate(pts):upright(f,u,i,j in [0,len(pts)-1])
   f.sign('TravelHub',1.738 if i==0 else 5.402,.153,65.065,2.763,.274,WHITE,font='light',extrude=.013)
   if i==0:
    m.cyl(f.at(.132,.256),60.013,64.734,.061,'station_pigeon',9)
    for z in [60.56,61.897,63.666]:m.cyl(f.at(.132,.256),z,z+.093,.074,'station_sash',9)
    f.rod((3.147,.127,63.883),(3.146,.389,63.778),.043,'station_pigeon',8)
    f.rod((3.171,.356,63.751),(3.34,.631,63.652),.098,'station_pearl',9)
   else:
    f.block(f.L-.381,f.L-.224,59.284,64.668,-.059,.197,'station_putty')
    f.rod((f.L-.361,.231,59.578),(f.L-.361,.231,64.865),.071,'station_pigeon',10)
 bend(out,path)
def structure(out,path):
 g=buildings[70826505][0]
 with out.begin(path,'Warehouse courses, roof membrane and shop recesses')as m:
  m.solid(g.buffer(-.026),48.744,60.106,'mass',.753,.429)
  m.solid(g.buffer(-.068),60.103,COUNTER,'station_cement')
  m.solid(g.buffer(-.077),64.048,64.836,'station_pigeon',.866,.391)
  m.solid(g.buffer(-.114),64.829,64.893,'station_zinc',.734,.358)
  m.solid(g.buffer(-2.117),COUNTER-.034,64.063,'station_wash',.683,.281)
  m.wall((-24.19,176.357),(-23.571,157.902)).block(0,18.56,59.412,64.785,-.512,-.026,'ashlar',.764,.361)
  for f in [WEST.swap(m),SOUTH.swap(m)]:
   f.block(.084,f.L-.086,63.783,64.082,-2.341,-.322,'station_putty')
   f.block(.373,f.L-.28,63.752,63.782,-1.549,-1.261,'station_signlit')
  for x,y in [(-17.038,166.855),(-17.51,170.263),(-19.143,166.994),(-22.293,159.391)]:
   f=align((x,y),.058).swap(m)
   f.block(-.649,.681,64.871,65.323,-.533,.534,'station_spandrel')
   f.block(-.691,.734,65.296,65.411,-.577,.578,'station_zinc')
   for h in seq(64.948,65.297,6):f.block(-.519,.542,h-.017,h+.014,.531,.564,'station_rail')
   m.cyl((x,y),65.411,65.456,.367,'station_rail',17)
  for y in [160.11,174.052]:
   f=m.wall((-23.297,y),(-12.256,y))
   f.block(0,f.L,64.886,64.978,-.057,.066,'station_spandrel')
def main(out):
 path=out.group(PATH+' / 31–33 · Waverley Bridge','Timber and glazed shopfronts to Waverley Bridge and Market Street. Three rear stone windows and the blind fourth bay of the extension face Princes Street.',OSM='70826505',HES='LB52352')
 structure(out,path)
 north_face(out,path)
 outside(out,path)
