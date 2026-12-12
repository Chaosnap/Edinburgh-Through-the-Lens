"""Railway-side bulkhead and bridge access. The service road is driven under
the south lawn. The 3.2 m headroom mark and traffic direction come from the
posted access as mapped, while the shutter, conduit and scuppers are inferred."""
from terrace_doors import *
JAMB=R0+.256,R1-.251
EDGE_HEIGHT=65.501
BACKSTOP=-19.947
def apron(u):
 x,y=RAMP.at(u)
 return (bridge(y)-x)/(RAMP.uy-RAMP.ux/150.)+.007
def road(u,d):
 x,y=RAMP.at(u,min(apron(u),max(d,.0)))
 return shoulder(x,y)+min(d,.0)*.064
def rz(x,y):return road(*RAMP.local((x,y)))
def saw(f,a,b,d,z,h,width=.253):
 f.block(a,b,z,h,d-.024,d+.016,K,.938,.181)
 x=a-.467
 edge=box(a+.003,z+.004,b-.003,h-.004)
 while x<b:
  p=Polygon([(x,z),(x+width,z),(x+width+(h-z),h),(x+(h-z),h)])
  f.poly(p.intersection(edge),d+.013,d+.019,Y,.931,.191)
  x+=width*2.
def warning(f,x,d,z):
 f.rod((x,d-.054,z),(x,d+.029,z),.342,AL,34)
 f.rod((x,d+.021,z),(x,d+.044,z),.324,'station_red',32)
 f.rod((x,d+.039,z),(x,d+.049,z),.271,HI,32)
 for k in [1,-1]:
  f.extrusion([(x-.045,z+k*.239),(x+.045,z+k*.239),(x,z+k*.158)],d+.046,d+.057,K)
 f.sign('3.2 m',x,d+.061,z+.053,.381,.114,K,font='sans',extrude=.004)
 f.sign('10′-6″',x,d+.061,z-.086,.352,.089,K,font='sans',extrude=.004)
def gatepost(m,p,z):
 m.lathe(p,[(z-.076,.117),(z+.019,.115),(z+.043,.083),(z+.866,.081),(z+.893,.076),(z+.93,.011)],CHAR,12,.922,.264)
 for h in [.576,.824]:m.cyl(p,z+h-.076,z+h,.082,Y,12,.851,.148)
 for a in seq(.0,tau,4)[:-1]:m.cyl(xyplus(p,a,.091),z+.013,z+.036,.011,Z,6)
def service(out,path):
 a,b=JAMB
 with out.begin(path,'Inbound ramp  ·  under the station lawn')as m:
  f=RAMP.swap(m)
  for u,v in chain(seq(R0,R1,10)):
   for d,e in chain([-23.071,-18.208,-12.847,-5.146,-.011,.437,None]):
    q=apron(u)if e is None else e;r=apron(v)if e is None else e
    g=Polygon([f.at(u,d),f.at(v,d),f.at(v,r),f.at(u,q)])
    m.solid(g,49.791,rz,'tar',.728+.121*cos(2.*v+d),.284)
  f.block(R0-.084,R1+.061,65.673,65.969,-23.04,.091,GR,.81,.216)
  f.block(R0-.051,R1+.061,60.346,65.718,-23.146,-22.719,GR,.757,.224)
  # Narrow safety refuges cast into the ramp sides.
  for j,(x,t)in enumerate([(R0,.414),(R1,-.416)]):
   g=outline(f,x,x+t,-22.861,.142)
   m.solid(g,liftz(rz,-.071),liftz(rz,.113),G,.847,.252)
   g=outline(f,x+t,x+t-.072*(1 if not j else -1),-19.877,.145)
   m.solid(g,liftz(rz,.018),liftz(rz,.128),C,.778,.332)
   for n,(d,e)in enumerate(chain(seq(-22.986,.173,8))):
    r=x+.144*(1 if not j else -1)
    f.block(min(x,r),max(x,r),60.202,65.721,d+.006,e-.006,'station_concrete',.852+.072*sin(n*27.281+j),.218)
    f.block(min(x,r)-.079,max(x,r)+.079,60.202,65.667,d-.081,d+.077,GR,.84,.212)
   d0=road(x,.0)+.94
   for h in [d0,d0+.154]:
    l=x+.162*(1 if not j else -1)
    f.rod((l,-15.6,h-.91),(l,-.246,h),.023,AL,6)
   for h in [64.635,64.782,65.119]:
    l=x+.227*(1 if not j else -1)
    f.rod((l,-21.94,h-.17),(l,-.091,h),.032,Z,6)
   g=outline(f,x+t*1.33,x+t*1.33+.063,-17.238,-.411)
   m.solid(g,liftz(rz,-.005),liftz(rz,.006),Y,.774,.219)
  for d in [-2.196,-5.387,-9.066,-13.408,-17.774]:
   f.block(a-.067,b+.092,65.459,65.817,d-.147,d+.152,GR,.746,.223)
   for x in [a+1.32,b-1.38]:
    f.block(x-.679,x+.677,65.372,65.565,d-.099,d+.124,Z,.88,.173)
    f.block(x-.601,x+.611,65.365,65.402,d-.061,d+.064,'station_fluor',.883,.139)
    if d>-12:
     out.light(path,'Loading bay  ·  fluorescent',f.pos(x,d,65.327),(.772,.907,1.),11.46,.321,target=f.pos(x,d-.33,road(x,d)),size=(1.131,.141))
  # A drain laid into the asphalt, falling with the kerb.
  g=outline(f,a+.128,b-.118,.201,.413)
  m.solid(g,liftz(rz,-.031),liftz(rz,.006),CHAR,.627,.252)
  for u in seq(a+.13,b-.119,98):
   z=road(u,.34)
   f.block(u-.011,u+.011,z-.016,z+.011,.209,.412,Z,.836,.24)
  # A central dashed strip visible through the opening.
  for d in seq(-20.,-2.283,9):
   m.solid(outline(f,8.547,8.613,d,d+.786),liftz(rz,-.008),liftz(rz,.008),HI,.617,.317)
 with out.begin(path,'Ribbed rear shutter and safety chain',.003)as m:
  f=RAMP.swap(m)
  floor=road(8.61,BACKSTOP)
  f.block(a-.31,b+.33,floor-.261,65.694,BACKSTOP-.17,BACKSTOP,CHAR,.76,.171)
  slat(f,a+.131,b-.124,floor,65.237,BACKSTOP+.168,'station_rail')
  saw(f,a+.139,b-.126,BACKSTOP+.164,floor+.873,floor+1.047)
  tray(f,7.346,9.717,BACKSTOP+.248,floor+1.57,floor+2.371,D,Z)
  f.sign('DELIVERIES',8.531,BACKSTOP+.257,floor+2.073,2.014,.163,HI,font='sans',extrude=.013)
  f.sign('AUTHORISED  ACCESS',8.531,BACKSTOP+.257,floor+1.791,1.875,.086,HI,font='sans',extrude=.008)
 with out.begin(path,'Header  ·  clearance and impact strips',.0042)as m:
  f=RAMP.swap(m)
  for j,(l,r)in enumerate([(R0-.284,a+.052),(b-.038,R1+.337)]):
   f.block(l,r,61.541,66.326,-.886,.227,G,.881,.214)
   f.block(l-.026,r+.026,61.519,62.551,-.391,.263,GR,.877,.286)
   f.block(l+.151,r-.178,62.318,65.497,.224,.259,CHAR,.921,.178)
   for u,v in chain(seq(62.393,65.322,8)):
    f.extrusion([(l+.151,u+.039),(r-.178,u+.152),(r-.178,u+.293),(l+.151,u+.18)],.253,.271,Y,.819,.235)
   p=f.at((l+r)*.5,.711)
   gatepost(m,p,road((l+r)*.5,.711))
  f.block(R0-.339,R1+.391,EDGE_HEIGHT,66.427,-.949,.247,GR,.879,.197)
  f.block(R0-.39,R1+.451,66.329,66.463,.087,.299,C,.826,.127)
  saw(f,a,b,.245,EDGE_HEIGHT,EDGE_HEIGHT+.174,.225)
  f.block(a-.091,b+.112,65.718,66.285,.231,.271,D,.866,.111)
  warning(f,6.087,.279,65.984)
  f.sign('WAVERLEY  MALL',8.94,.292,66.139,3.608,.159,HI,font='sans',extrude=.013,tracking=1.098)
  f.sign('S E R V I C E     A C C E S S',8.94,.292,65.887,3.567,.128,AL,font='sans',extrude=.013)
  for x in [a+.177,b-.216]:
   f.block(x-.164,x+.158,65.964,66.169,.25,.397,CHAR,.974,.163)
   f.rod((x,.354,66.069),(x,.424,66.069),.067,'station_signal',9)
  # A small return grille, conduits and dark rubber buffers.
  f.block(R1+.285,RAMP.L,61.618,66.334,-.075,.063,S,.937,.145)
  slat(f,R1+.392,RAMP.L-.129,64.816,65.702,.119,Z)
  f.block(R1+.426,RAMP.L-.252,62.631,63.451,.069,.241,CHAR)
  f.block(R1+.456,RAMP.L-.295,62.693,63.386,.235,.257,Z,.957,.184)
  f.block(R1+.506,R1+.572,63.147,63.228,.246,.273,K)
  for x in [R1+.456,R1+.521,R1+.588]:
   f.rod((x,.103,63.397),(x,.103,65.471),.021,Z,6)
def exchange(out,path):
 with out.begin(path,'Bureau de change  ·  plate glass and cash desk',.0032)as m:
  f=RAMP.swap(m)
  z=62.432
  f.block(-.086,R0-.111,61.936,66.391,-.067,.102,S,.957,.14)
  for l,r in [(-.017,.386),(4.385,4.862)]:
   for i,(u,v)in enumerate(chain(seq(62.141,66.401,7))):
    f.block(l,r,u+.004,v-.005,-.037,.287,C,.918+.063*sin(u*12.071),.183+.052*cos(u))
  a,b=.338,4.43
  f.block(a,b,z-.241,z+.007,-.032,.606,G,.873,.117)
  f.block(a,b,z,65.59,.089,.121,K,.84,.179)
  f.block(a,b,65.181,66.369,.097,.261,GR,.847,.185)
  slat(f,a,b,65.428,66.187,.304,AL)
  f.block(a+.024,b-.082,z+.16,z+.916,.121,.267,'station_red',.897,.137)
  f.block(a+.049,2.918,z+.886,z+.97,.137,.352,AL,.815,.136)
  for i in [.691,1.961]:
   f.block(i,i+.536,z+1.05,z+1.446,.131,.213,'station_warm')
   f.block(i+.011,i+.512,z+1.089,z+1.411,.184,.244,K)
   for k in range(5):
    h=z+1.139+.054*k
    f.block(i+.071,i+.429-.027*(k%3),h,h+.019,.235,.253,'station_led')
  for x in [.428,1.716,2.863,4.339]:
   f.block(x-.052,x+.051,z,64.891,.288,.406,CHAR,.973,.152)
   f.block(x-.033,x+.032,z+.012,64.829,.389,.428,AL,.85,.136)
  for a1,b1 in [(.475,1.663),(1.764,2.812)]:
   f.block(a1,b1,z+.093,64.782,.312,.346,'shopglass')
   f.block(a1,b1,z+.013,z+.337,.287,.426,CHAR)
   f.block(a1,b1,z+.836,z+.946,.319,.406,'station_red',1.02,.153)
  doors(f,2.906,4.301,z,64.846,.379,CHAR,False)
  tray(f,.186,4.591,.501,64.749,65.501,'station_red',Z)
  f.sign('No1  CURRENCY',2.391,.525,65.204,3.502,.256,HI,font='sans',extrude=.023,tracking=1.019)
  f.sign('BUREAU   DE   CHANGE',2.39,.523,64.937,2.098,.106,HI,font='sans',extrude=.011)
  tray(f,.715,1.451,.418,63.522,64.491,'station_red',AL)
  f.sign('0%',1.086,.435,64.217,.497,.212,HI,font='sans',extrude=.007)
  f.sign('commission',1.085,.434,63.989,.578,.067,HI,font='sans',extrude=.005)
  f.block(.879,1.294,63.792,63.857,.413,.429,Y)
  f.block(.402,4.356,64.678,64.723,.421,.552,'station_fluor')
  out.light(path,'Exchange window',f.pos(1.931,.577,64.583),(1.,.762,.539),7.,.194,target=f.pos(1.937,.721,62.392),size=(2.095,.296))

def breast(out,path):
 # The stone wall above the north platform arcade is highly visible from
 # Waverley Bridge. Keep rapid changes of register at plinth and cap.
 with out.begin(path,'Railway return  ·  facing and long flush sill',.004)as m:
  R=rng('north side cladding')
  for f,z,span in [(BROW.swap(m),66.319,20),(m.wall(STATION[4],STATION[5]),66.931,1)]:
   f.block(-.032,f.L+.036,54.513,z-.037,-.213,.127,GR,.773,.293)
   for j,(u,v)in enumerate(chain(seq(.0,f.L,span))):
    x=(u+v)*.5;stone=R.uniform(.865,1.042)
    # The service vents occur between structural pilasters, with occasional
    # blank replacement panels at the stair and lift cores.
    vent=j%5 in (0,1,4)and span>1
    lo=62.427
    for k,(a,b)in enumerate(chain(seq(u+.137,v-.137,4))):
     for i,(y,h)in enumerate(chain([59.437,60.152,60.881,61.58,62.33,63.048,63.818,64.54,65.29,65.974,z-.077])):
      if vent and 1<=k<=2 and 5<=i<=7:continue
      f.block(a+.004,b-.004,y+.006,h-.006,.116,.211,S,stone*R.uniform(.764,1.077),R.uniform(.041,.342)+.251*(i<4))
    if vent:
     w=(v-u-.274)*.25
     a=x-w;b=x+w
     f.block(a-.026,b+.029,63.025,65.314,.105,.178,D,.827,.276)
     f.windowframe(x,63.057,w*2.,2.236,.095,.156,.296,Z,.853,.255)
     f.block(x-.038,x+.035,63.077,65.274,.201,.327,Z,.791,.177)
     for y in seq(63.156,65.102,13):
      f.section(a+.088,b-.088,[(.18,y+.045),(.295,y),(.299,y+.026),(.186,y+.094)],CHAR,R.uniform(.784,.917),.298)
     f.block(a-.043,b+.052,62.996,63.061,.177,.367,G,.895,.266)
    if j in [2,5,8,12,17]:
     f.block(x-.483,x+.483,63.896,64.204,.156,.297,Z,.82,.162)
     f.block(x-.441,x+.441,63.928,64.129,.267,.308,'station_milky',.517,.224)
    for t in [u,v]:
     if t==v and j<span-1:continue
     f.block(t-.142,t+.142,59.167,z-.046,.104,.246,G,.786,.196)
     f.block(t-.16,t+.16,65.798,z-.115,.166,.311,C,.829,.224)
     f.block(t-.193,t+.189,61.883,62.312,.168,.347,GR,.793,.275)
     if j%2 or j==0:
      p=f.at(t,.315)
      m.cyl(p,59.922,65.919,.074,Z,10,.865,.33)
      f.block(t-.145,t+.146,65.702,65.951,.237,.425,Z,.825,.293)
      for h in seq(60.389,65.493,4):
       m.cyl(p,h-.028,h+.027,.088,GR,10,.842,.236)
       f.block(t-.12,t+.118,h-.024,h+.024,.189,.299,Z,.827,.273)
    for t,h,r,w,ma in [(61.902,.259,.244,.139,G),(62.194,.129,.315,.207,C),
                        (65.871,.062,.348,.186,GR),(65.932,.159,.339,.155,C),
                        (66.103,.084,.28,.123,G)]:
     f.block(u+.006,v-.006,t,t+h,w,r,ma,R.uniform(.722,1.074),.236)
    f.block(u-.004,v+.004,z-.134,z+.124,-.256,.337,GR,.912,.188)
    for a,b in chain(seq(u,v,3)):
     f.block(a+.003,b-.003,z+.112,z+.213,-.299,.379,C,R.uniform(.808,1.066),.192)
     f.section(a+.006,b-.006,[(.354,z+.156),(.402,z+.148),(.413,z+.193),(.36,z+.218)],AL,.819,.263)
 with out.begin(path,'Bridge shoulder  ·  stepped masonry tailpiece',.004)as m:
  # The bridge stanchion at (−9.55,31.00) belongs to bridge.bin.
  p=STATION[0];q=STATION[1]
  box0=Polygon([(-10.866,30.221),p,(-9.574,31.718),(-10.48,31.942),(-11.293,31.613)])
  m.solid(box0,50.224,61.886,'station_weatherstone',.855,.286)
  block=Polygon([(-11.046,30.264),(-10.486,30.258),(-10.497,30.896),(-11.101,30.932)])
  m.solid(block,61.78,66.332,G,.871,.189)
  m.solid(block.buffer(.063,join_style='mitre'),66.321,66.532,C,.926,.209)
  trace=[(-10.718,30.542),(-9.614,30.967)]
  parapet(m,trace,61.744,63.214,G,C,.414,.741)
  for u,h in [(61.923,62.086),(62.782,62.891),(63.112,63.181)]:
   parapet(m,trace,u,h,GR,None,.486,.747,.034,.0)
def main(out):
 path=out.group(PATH+' / Rail-side service','Canted bulkhead above the north railway arcade. The service opening descends under the roof terrace. Rear shutter and desk are interpretative.',OSM='393297056 · 393297057 · 14180295314')
 service(out,path+' / Access lane')
 exchange(out,path+' / Exchange')
 breast(out,path+' / Platform flank')
