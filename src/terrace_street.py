"""Public signs, the pointed granite blades and kerbside shelters."""
from terrace_doors import *
from bridge_transit import bus_icon
def blade(f,z,apex,reverse=False,h=68.966):
 # A thin wedge, intersected by the horizontal polishing and joint courses.
 x=f.L-.068 if not reverse else .068
 a=(.0,h)if not reverse else (.0,apex-.063)
 b=(f.L,apex-.063)if not reverse else(f.L,h)
 poly=Polygon([(.0,z-.036),(f.L,z-.036),b,(x,apex),a]).buffer(.0)
 f.poly(poly,-.213,.012,D,.878,.138)
 for i,t in enumerate(np.arange(z+.021,apex,1.123)):
  part=poly.intersection(box(.009,t+.003,f.L-.011,t+1.119))
  if part.area>.0002:f.poly(part,.011,.042,D,.901+.149*cos(i*6.071),.092)
 f.block(.016,f.L-.016,z+.013,z+.167,-.216,.081,Z,.744,.199)
 f.block(.019,f.L-.018,z+.153,z+.264,-.221,.093,D,.921,.118)
 f.beam(a,b,-.219,.044,.032,CHAR,.947,.152)
 f.beam(a,b,.033,.057,.014,AL,.819,.143)
 f.block(x-.036,x+.036,z+.263,apex-.074,.013,.074,GR,.903,.137)
 f.block(x-.018,x+.019,z+.313,apex-.169,.074,.087,AL,.833,.149)
 u=f.L*.493
 f.sign('WAVERLEY',u,.069,z+1.848,f.L-.328,.293,HI,font='sans',tracking=1.042,extrude=.017)
 f.sign('M A L L',u,.069,z+1.473,f.L*.364,.136,HI,font='sans',tracking=1.071,extrude=.015)
 f.block(.224,f.L*.244,z+1.48,z+1.491,.042,.066,'station_gold')
 f.block(.749*f.L,f.L-.219,z+1.48,z+1.491,.042,.066,'station_gold')
 f.sign('PRINCES  STREET',u,.061,z+1.049,1.567,.089,AL,font='sans',extrude=.012,tracking=1.12)
def granite(out,path):
 # The survey has its sharpest return in the centre of the 12-step well.
 with out.begin(path,'Black granite  ·  western pen nib',.004)as m:
  p=(-55.054,-23.734);q=(-52.695,-25.963);r=(-50.519,-23.634)
  z=66.929
  g=Polygon([p,q,r])
  m.solid(g.buffer(.083,join_style='mitre'),65.305,z+.091,GR,.934,.183)
  m.solid(g.buffer(-.063,join_style='mitre'),z+.075,z+.164,C,.954,.136)
  for a,b,tip,side in [(p,q,74.976,False),(q,r,75.386,True)]:
   f=m.wall(a,b);blade(f,z,tip,side)
  f=m.wall(r,p)
  f.block(.0,f.L,z+.013,z+1.898,-.148,.042,D,.889,.163)
  # The two sloping polished pieces do not quite meet at the sharp corner.
  for a,b in [(.0,f.L*.476),(f.L*.524,f.L)]:
   f.block(a+.022,b-.022,z+.217,z+1.749,.028,.073,Z,.85,.153)
   f.block(a+.063,b-.066,z+.259,z+1.681,.067,.082,D,.844,.116)
  for x,s in [(1.13,1),(f.L-1.13,-1)]:
   f.sign('WAVERLEY',x,.094,z+1.282,1.741,.152,HI,font='sans',tracking=1.069,extrude=.011)
   f.sign('MALL',x,.092,z+1.006,1.097,.104,HI,font='sans',tracking=1.039,extrude=.008)
   arrow(f,x,.091,z+.669,.181,'station_gold',s)
  # A raised platform and lower guard around the open end of the stair well.
  f=m.wall(C_FLIGHTS[1][3],C_FLIGHTS[2][2])
  x,y=f.at(.0);x1,y1=f.at(f.L)
  for i,(u,v)in enumerate(chain(seq(.0,f.L,4))):
   for j,(a,b)in enumerate(chain(seq(C_BACK-.062,66.868,3))):
    f.block(u+.004,v-.005,a+.004,b-.005,.021,.078,G,.831+.077*sin(i*7.292+j),.211)
  parapet(m,[f.at(0),f.at(f.L)],66.804,67.149,G,C,.33,1.327)
  handrail(m,[(*f.at(.143),67.137),(*f.at(f.L-.124),67.137)],.878,AL,True)
 # The visitor service still occupied the roof-level office in 2018.
 with out.begin(path,'iCentre  ·  eastern wayfinding return',.004)as m:
  p=(-107.216,-26.596);q=(-105.405,-27.826);r=(-103.899,-26.466)
  x,y=q;z=roof_deck(x,y)
  g=Polygon([p,q,r])
  m.solid(g.buffer(.029,join_style='mitre'),z-.921,z+.133,G,.862,.179)
  for i,(a,b)in enumerate([(p,q),(q,r)]):
   f=m.wall(a,b);x=f.L*.5
   top=z+3.017
   al=(.0,z+1.636 if not i else top)
   ar=(f.L,z+1.636 if i else top)
   f.extrusion([(.0,z+.048),(f.L,z+.048),ar,al],-.152,.005,D,.903,.173)
   f.beam(al,ar,-.152,.014,.041,GR,.927,.119)
   f.rod((x,-.012,z+1.423),(x,.042,z+1.423),.292,'station_fir',24)
   f.sign('i',x,.064,z+1.425,.271,.392,HI,font='roman',extrude=.021)
   f.sign('VisitScotland',x,.019,z+.902,f.L-.291,.138,HI,font='sans',extrude=.012)
   f.sign('INFORMATION',x,.022,z+.643,f.L-.459,.081,'station_pearl',font='sans',extrude=.009)
  f=m.wall(r,p);f.block(.011,f.L-.012,z+.049,z+1.632,-.159,.012,G,.93,.114)
def silhouette(f,x,d,z,w,side):
 # Original geometric poster art on the two display cabinets.
 lo=x-w*.5;hi=x+w*.5
 hue='station_navy' if side else 'station_claret'
 line='station_signlit'
 f.block(lo,hi,z,z+1.637,d-.016,d,hue,.96,.111)
 f.windowframe(x,z+.048,w-.083,1.552,.011,d-.001,d+.008,'station_gold')
 if side:
  f.sign('E D I N B U R G H',x,d+.011,z+1.457,w-.145,.075,HI,font='sans',extrude=.0026)
  f.sign('ROYAL',x,d+.013,z+1.262,w-.252,.147,line,font='roman',extrude=.0026)
  f.sign('HISTORY',x,d+.011,z+1.054,w-.27,.117,line,font='roman',extrude=.0026)
  for j in range(11):
   y=z+.182+j*.023
   f.block(x-.246+j*.006,x+.251-j*.014,y,y+.006,d-.001,d+.009,AL)
  for j in range(6):
   u=lo+.153+j*.113
   h= z+.523+.037*cos(j*2.17)
   f.block(u,u+.114,z+.426,h,d-.002,d+.011,'station_gold')
   f.block(u,u+.031,h,h+.031,d-.001,d+.011,'station_gold')
   f.block(u+.077,u+.112,h,h+.031,d-.001,d+.011,'station_gold')
   if j in [1,3,4]:
    high=z+.703+(j==3)*.092
    f.block(u+.006,u+.116,h-.076,high,d+.01,d+.017,'station_gold')
    f.extrusion([(u-.007,high),(u+.127,high),(u+.057,high+.121)],d+.011,d+.018,'station_gold')
    f.block(u+.041,u+.083,h,high-.038,d+.015,d+.019,hue)
 else:
  f.sign('NATIONAL',x,d+.012,z+1.443,w-.184,.116,HI,font='roman',extrude=.003)
  f.sign('GALLERIES',x,d+.011,z+1.281,w-.182,.117,HI,font='roman',extrude=.003)
  f.sign('S C O T L A N D',x,d+.011,z+1.131,w-.29,.064,line,font='sans',extrude=.0026)
  for j in range(6):
   r=.291-.029*j
   f.tube(ngon(x,z+.713,r,14,.154*j),d+.014,.011,line if j%2 else 'station_gold',4,closed=True)
  for i in range(6):
   y=z+.192+.021*i
   f.block(x-.271,x+.229+.031*(i%3),y,y+.006,d-.002,d+.008,HI)
def stop_flag(m,f,x,z,code):
 f=f.sub(x,x+1.,.417)
 m.lathe(f.a,[(z-.061,.065),(z+.067,.062),(z+.122,.047),(z+3.192,.043),(z+3.221,.046)],CHAR,11,.932,.132)
 h=z+3.188
 f.block(.064,.604,h-.767,h,-.024,.023,AL)
 for u in [h-.038,h-.717]:
  f.block(.007,.109,u-.022,u+.022,-.035,.037,AL)
  m.cyl(f.a,u-.026,u+.026,.056,AL,10)
 for s in [-1,1]:
  g=f.sub(0,s);x=.333*s
  g.block(x-.257,x+.257,h-.751,h-.012,.022,.031,HI)
  g.block(x-.251,x+.251,h-.106,h-.097,.031,.034,'bridge_bus')
  g.sign('LOTHIAN BUSES',x-.041,.034,h-.057,.322,.041,'bridge_column',font='sans',extrude=.0016)
  g.rod((x+.19,.029,h-.055),(x+.19,.038,h-.055),.041,'bridge_signyellow',14)
  g.sign(code,x+.19,.04,h-.057,.055,.026,K,font='sans',extrude=.002)
  bus_icon(g,x,h-.187,.036,.391,.114)
  g.block(x-.254,x+.254,h-.363,h-.274,.031,.036,K)
  g.sign('Princes Street',x,.038,h-.317,.453,.047,HI,font='sans',extrude=.0014)
  g.sign('Bus Stop',x,.037,h-.429,.357,.056,K,font='sans',extrude=.002)
  g.sign('Waverley Steps',x,.036,h-.524,.421,.043,K,font='sans',extrude=.0013)
  for j,col in enumerate(['bridge_red','bridge_bus','bridge_grass','bridge_airblue','bridge_ochre']):
   u=x-.227+j*.092
   g.block(u,u+.068,h-.703,h-.602,.029,.037,col)
   for v in [h-.662,h-.633]:g.block(u+.016,u+.053,v,v+.008,.037,.04,HI)
def screen(f,x,z,d,side):
 f.block(x-.567,x+.567,z+.168,z+2.136,d-.001,d+.085,CHAR,.928,.136)
 f.windowframe(x,z+.191,1.103,1.919,.031,d+.083,d+.113,AL)
 f.windowframe(x,z+.227,1.017,1.836,.047,d+.083,d+.118,K)
 silhouette(f,x,d+.118,z+.294,.914,side)
 f.block(x-.462,x+.462,z+.288,z+1.95,d+.147,d+.151,'window',.91,.084)
 f.block(x-.009,x+.009,z+1.978,z+2.008,d+.09,d+.123,'station_led')
def seat(f,a,b,z):
 f.block(a,b,z+.359,z+.433,-.497,-.148,AL,.88,.17)
 for d in seq(-.482,-.174,5):
  f.block(a,b,z+.433,z+.46,d-.026,d+.025,'station_panels',.881,.189)
 for u in seq(a+.073,b-.073,max(2,round((b-a)/.755))):
  f.block(u-.019,u+.019,z+.114,z+.428,-.554,-.494,CHAR)
  f.rod((u,-.52,z+.158),(u,-.221,z+.404),.017,Z,5,square=True)
  f.block(u-.026,u+.026,z+.401,z+.599,-.454,-.406,Z)
  f.block(u-.026,u+.026,z+.587,z+.616,-.475,-.203,AL)
def shelter(out,path,code,l,r,off):
 # Two compact steel-and-glass shelters behind the actual kerb. The rear
 # barrier is broken into individual lights and the upper support tapers.
 with out.begin(path,code+'  ·  westbound glass shelter and bench',.0023)as m:
  p=(l,kerb(l)+off);q=(r,kerb(r)+off)
  f=m.wall(p,q)
  z=walk(*f.at(f.L*.5))
  head=z+2.362
  fg=seq(.055,f.L-.055,6)
  for i,u in enumerate(fg):
   a=f.at(u,-.552);base=walk(*a)
   m.lathe(a,[(base-.061,.078),(base+.042,.086),(base+.073,.064),(head-.234,.054),(head,.067)],Z,11,.89,.202)
   for h in [z+.246,z+2.103]:f.rod((u,-.653,h),(u,-.47,h),.032,AL,8)
   f.section(u-.036,u+.036,[(-.609,head-.184),(-.549,head-.288),(.294,head-.132),
             (.651,head-.091),(.659,head-.014),(-.653,head-.038)],AL,.952,.123)
   f.block(u-.022,u+.026,head-.036,head+.039,-.663,.661,CHAR,.921,.173)
   f.rod((u,-.536,head-.399),(u,.289,head-.092),.026,AL,8)
  for j,(a,b)in enumerate(chain(fg)):
   f.block(a+.013,b-.013,z+.139,head-.137,-.494,-.483,'station_skylight',.981,.084)
   f.block(a+.009,b-.009,head-.043,head+.014,-.646,.646,A,.941,.13)
   for d in [-.652,.65]:
    f.block(a-.01,b+.01,head-.117,head+.028,d-.046,d+.047,Z,.907,.179)
    f.block(a,b,head-.144,head-.116,d-.038,d+.035,AL,.894,.101)
   for u in seq(a+.075,b-.073,12):
    f.rod((u,-.489,z+1.12),(u,-.477,z+1.12),.009,HI,6)
   f.block(a+.061,b-.063,head-.146,head-.127,.391,.444,'station_fluor',.61,.123)
  seat(f,fg[1]+.11,fg[3]-.083,z)
  seat(f,fg[3]+.087,fg[-2]-.123,z)
  stop_flag(m,f,f.L-.741 if code=='PP'else .174,z,code)
  # Small electronic expected-arrivals strip against the rear pane.
  u=f.L*.551
  f.block(u-.695,u+.694,z+1.712,z+2.109,-.474,-.335,CHAR)
  f.windowframe(u,z+1.731,1.347,.369,.02,-.343,-.326,K)
  f.sign('Princes Street',u-.194,-.322,z+2.009,.771,.066,'station_led',font='sans',extrude=.0016)
  f.sign(code,u+.517,-.322,z+2.008,.131,.064,'station_led',font='sans',extrude=.0016)
  for j in range(3):
   for i in range(7):
    x=u-.562+.127*i;h=z+1.788+.063*j
    f.block(x,x+.103-.027*((i+j)%3),h,h+.014,-.338,-.321,'station_led')
    f.block(u+.483,u+.556,h,h+.016,-.338,-.321,'station_led')
  for j,u in enumerate([.087,f.L-.085]):
   g=m.wall(f.at(u,-.551),f.at(u,.551))
   for a in [.128,.981]:
    g.block(a-.064,a+.065,z-.101,z+.204,-.057,.058,CHAR)
   screen(g,.55,z,.0,(j+(code=='PQ'))%2)
   screen(g.sub(g.L,.0),g.L-.55,z,.0,(j+(code=='PP'))%2)
def main(out):
 path=out.group(PATH+' / South pavement','The two Princes Street kerbside stops and the granite markers at the sunken entrances.',OSM='502533463 · 502533464')
 granite(out,path+' / Stone signs')
 for params in PRINCES_STOPS:shelter(out,path+' / Shelters',*params)
