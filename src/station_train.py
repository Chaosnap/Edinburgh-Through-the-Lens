"""Two illustrative three-car ScotRail Class 170 units.
Bodies are chorded to the track at their bogie centres. Passenger glazing looks into
a simplified saloon. No livery images, billboards or photo cut-outs are used.
"""
from station_track import *
BLUE='station_turbostar';CAB='station_cab';STRIPE='station_saltire';MET='station_steelbody'
TYRE='station_rubber';SEAT='station_railseat';TRIM='station_railframe';GLASS='station_trainglass';BELLY='station_belly'
L=23.622
Z=HEAD
def bogie(out,path,f,x):
 p=f.pos(x,0,Z)
 m=make_instance(out,path,'bogie','Series 3 bogie  ·  axles and inboard springs',p,f.angle)
 if not m:return
 with m:
  f=f.swap(m)
  f.block(x-1.277,x+1.277,Z+.514,Z+.781,-.618,.613,IRON,.648,.371)
  for u in [x-1.247,x+1.247]:
   f.rod((u,-1.169,Z+.416),(u,1.169,Z+.416),.081,'station_railchair',9)
   for s in [-1,1]:
    d=WHEEL*s
    f.rod((u,d-.064,Z+.417),(u,d+.064,Z+.417),.416,TRIM,22,.882,.391)
    f.rod((u,d-.057,Z+.412),(u,d+.057,Z+.412),.426,'station_head',22,.711,.204)
    f.rod((u,d-.076,Z+.417),(u,d+.076,Z+.417),.317,'station_web',17,.578,.451)
    y=1.091*s
    f.rod((u,y-.092,Z+.417),(u,y+.092,Z+.417),.151,BELLY,12)
    f.rod((u,y-.105,Z+.417),(u,y+.105,Z+.417),.087,IRON,8)
    f.block(u-.243,u+.253,Z+.482,Z+.684,y-.101,y+.097,BELLY,.908,.245)
  for s in [-1,1]:
   d=s*.993
   f.extrusion([(x-1.587,Z+.312),(x-1.022,Z+.307),(x-.796,Z+.479),(x+.811,Z+.479),(x+1.068,Z+.302),(x+1.577,Z+.31),(x+1.609,Z+.598),(x+1.144,Z+.813),(x-.967,Z+.809),(x-1.575,Z+.581)],d-.063,d+.062,BELLY,.937,.272)
   for u in [x-.568,x+.568]:
    f.m.lathe(f.at(u,d),[(Z+y,r)for y,r in [(.564,.171),(.601,.247),(.676,.279),(.728,.237),(.78,.243),(.809,.202),(.914,.165)]],K,10,.942,.219)
    f.rod((u-.179,d+s*.119,Z+.288),(u+.109,d+s*.119,Z+.581),.057,ZINC,7,.695,.265)
def running_gear(f):
 f.block(1.648,L-.831,Z+.78,Z+1.012,-.933,.934,BELLY,.897,.314)
 for k,(u,v)in enumerate([(5.93,7.716),(7.882,9.554),(9.739,13.48),(13.71,15.047),(15.21,17.831)]):
  f.block(u,v,Z+.239+.048*cos(k),Z+.913,-1.018,1.017,BELLY,.938,.149)
  for s in [-1,1]:
   d=1.026*s
   for y in seq(Z+.396,Z+.793,5):
    f.block(u+.116,v-.118,y-.019,y+.019,d-.021,d+.021,IRON,.873,.236)
   f.rod((u+.114,d,Z+.382),(u+.114,d,Z+.763),.019,ZINC,6)
   f.rod((v-.103,d,Z+.382),(v-.103,d,Z+.763),.019,ZINC,6)
def passenger(f,x,q,count,s):
 if q-x<.123:return
 z=Z
 d=1.343
 if s<0:
  g=f.sub(q,x,-d);q=q-x;x=0
 else:
  g=f.sub(x,q,d);q=q-x;x=0
 g.block(0,q,z+1.651,z+1.783,-.102,.001,BLUE)
 g.block(0,q,z+2.991,z+3.193,-.117,-.009,BLUE)
 g.block(0,q,z+1.766,z+1.83,-.076,-.006,TRIM)
 g.block(0,q,z+2.926,z+3.013,-.093,-.002,TRIM)
 g.block(0,.103,z+1.676,z+3.104,-.128,.004,BLUE)
 g.block(q-.103,q,z+1.676,z+3.104,-.128,.004,BLUE)
 for a,b in zip(seq(.1,q-.1,count),seq(.1,q-.1,count)[1:]):
  g.block(a-.009,a+.046,z+1.783,z+2.98,-.067,.003,K)
  g.block(b-.046,b+.009,z+1.783,z+2.98,-.067,.003,K)
  g.panel(a+.037,b-.035,z+1.805,z+2.965,-.016,GLASS)
  if (count>=4 and abs(a-.1)<.112)or count==1:
   g.block(a+.054,b-.053,z+2.619,z+2.643,-.054,.008,K)
def doors(f,u,s):
 q=f.sub(u-.791,u+.791,1.342) if s>0 else f.sub(u+.791,u-.791,-1.342)
 q.block(-.067,q.L+.067,Z+1.081,Z+3.172,-.129,.003,TRIM)
 for a,b in [(.0,.777),(.801,q.L)]:
  x=(a+b)*.5
  q.block(a,b,Z+1.094,Z+3.141,-.018,.012,MET)
  q.windowframe(x,Z+1.683,.394,1.189,.032,.011,.021,K)
  q.block(x-.181,x+.18,Z+1.699,Z+2.849,.012,.031,'stationglass')
  q.block(a+.094,b-.081,Z+1.127,Z+1.146,.012,.022,'station_hi-vis')
 q.block(-.027,q.L+.026,Z+.996,Z+1.069,-.128,.097,'station_zinc')
 q.block(-.017,q.L+.016,Z+1.041,Z+1.069,.091,.112,'station_hi-vis')
 q.rod((-.111,.003,Z+1.82),(-.111,.044,Z+1.82),.062,ZINC,8)
 q.rod((-.111,.036,Z+1.82),(-.111,.059,Z+1.82),.041,'station_green',8)
def seatpair(f,u,s):
 v=.753*s
 f.block(u-.253,u+.223,Z+1.479,Z+1.594,v-.396,v+.397,SEAT,.931,.195)
 f.block(u-.231,u-.122,Z+1.493,Z+2.238,v-.409,v+.402,SEAT,.957,.151)
 f.block(u-.246,u-.103,Z+2.183,Z+2.336,v-.371,v+.374,'station_railframe',.889,.193)
 f.block(u-.104,u-.043,Z+1.112,Z+1.538,v-.282,v+.279,TRIM)
def saloon(f,cab):
 low=2.192 if cab else .284
 high=L-.284
 # Tumblehome and roof camber have separate cross sections; openings between them are genuine.
 bottom=[(-1.13,.819),(-1.247,.937),(-1.333,1.258),(-1.341,1.784),(-1.242,1.784),(-1.204,1.134),(1.204,1.134),(1.242,1.784),(1.341,1.784),(1.333,1.258),(1.247,.937),(1.13,.819)]
 roof=[(-1.343,3.08),(-1.326,3.214),(-1.215,3.397),(-.961,3.56),(-.471,3.714),(0,3.752),(.471,3.714),(.961,3.56),(1.215,3.397),(1.326,3.214),(1.343,3.08),(1.218,3.08),(1.107,3.148),(-1.11,3.148),(-1.219,3.08)]
 f.section(low,high,[(x,Z+y)for x,y in bottom],BLUE)
 f.section(low,high,[(x,Z+y)for x,y in roof],BELLY,.987,.119)
 f.block(low,high,Z+1.117,Z+1.159,-1.183,1.18,SEAT)
 f.block(high-.081,high,Z+1.055,Z+3.221,-1.274,1.274,BLUE)
 if not cab:f.block(low,low+.08,Z+1.055,Z+3.221,-1.274,1.274,BLUE)
 for s in [-1,1]:
  for a,b,count in [(low,5.158,2 if cab else 3),(6.737,15.974,5),(17.552,high,3)]:
   passenger(f,a,b,count,s)
   for u in seq(a+.42,b-.428,max(1,round((b-a)/.897)-1)):
    seatpair(f,u,s)
  for u in [5.947,16.762]:doors(f,u,s)
  f.block(low,high,Z+3.148,Z+3.192,min(1.316*s,1.345*s),max(1.316*s,1.345*s),'station_hazard')
  f.block(low,high,Z+3.113,Z+3.158,.577*s-.054,.577*s+.061,'station_signlit')
  # Real painted dot pattern and livery band, mapped on the curved skirting by position only.
  for u,side in [(5.94,-1),(5.94,1),(16.76,-1),(16.76,1)]:
   for j in range(18):
    x=u+side*(.898+j*.159)
    if x<low+.124 or x>high-.124:continue
    for k in range(4):
     z=Z+1.157+k*.156
     radius=.068*(1.-j/21.)
     d=(1.332+.016*(z-Z-1.15))*s
     q=align(f.at(x,d),f.angle+(pi if s<0 else 0)).swap(f.m)
     q.face(ngon(.0,z,radius,8),.014,'station_stripe' if (j+k)%4 else STRIPE,.956,.057)
  if cab:
   q=f.sub(2.09,5.032,1.354)if s>0 else f.sub(5.032,2.09,-1.354)
   q.block(.143,q.L-.119,Z+2.962,Z+2.991,-.015,.013,'station_hi-vis')
  f.block(6.811,15.955,Z+3.342,Z+3.477,.927*s-.023,.927*s+.027,IRON)
 # Roof vents, hinged engine panels and trailing concertina.
 for u in [4.117,9.253,15.591,20.007]:
  f.block(u-1.345,u+1.352,Z+3.618,Z+3.748,-.623,.626,IRON,.945,.146)
  for j in range(9):
   x=u-.883+j*.227
   f.block(x-.033,x+.032,Z+3.738,Z+3.791,-.484,.483,'station_railframe')
 f.block(high-.086,L+.019,Z+1.057,Z+3.362,-.701,.701,K)
 if not cab:f.block(-.046,low+.046,Z+1.024,Z+3.362,-.701,.701,K)
 for x in seq(high,L-.018,4):f.block(x-.023,x+.023,Z+.991,Z+3.404,-.754,.756,TYRE)
 running_gear(f)
def cab_points(h):
 # height, front setback, boundary of windscreen/colour panel, outer half-width
 row=[(.822,.342,.713,1.092),(1.038,.283,.651,1.151),(1.127,.224,.624,1.163),(1.266,.193,.766,1.174),(1.57,.157,.894,1.196),(1.804,.183,.994,1.201),(1.843,.192,.992,1.192),(2.662,.511,.951,1.197),(3.068,.709,.924,1.168),(3.12,.733,.919,1.161),(3.227,.816,.899,1.107),(3.384,.925,.764,1.029),(3.451,.989,.527,.94),(3.583,1.146,.353,.749),(3.715,1.609,.237,.319),(3.755,2.194,.037,.058)]
 return [float(np.interp(h,[q[0]for q in row],[q[i]for q in row]))for i in range(1,4)]
def nose(f):
 m=f.m
 hh=[.822,1.038,1.127,1.266,1.57,1.804,1.843,2.662,3.068,3.12,3.227,3.384,3.451,3.583,3.715,3.755]
 def part(h,s,j):
  x,w,y=cab_points(h)
  if j<=6:
   d=w*j/6
   return f.pos(x+.159*d*d,s*d,Z+h)
  if j<=8:
   d=w+(y-w)*(j-6)*.5
   return f.pos(x+.159*d*d+.061*(j-6)**2,s*d,Z+h)
  # Blend from the domed windscreen edge into the main saloon section.
  u=(j-8)/4
  d=float(np.interp(h,[.822,.937,1.258,3.16,3.214,3.397,3.56,3.714,3.755],[1.135,1.247,1.332,1.343,1.326,1.215,.961,.471,.027]))
  a=x+.159*y*y+.244
  return f.pos(a+(2.199-a)*u,s*(y+(d-y)*(1.-(1.-u)**2)),Z+h)
 # Share actual vertices across the swept nose so curved enamel picks up an unbroken reflection.
 vertices={}
 def vertex(p):
  if p not in vertices:
   vertices[p]=len(m.v)
   m.v.append(p)
  return vertices[p]
 for s in [-1,1]:
  start=len(m.f)
  for l,r in zip(hh,hh[1:]):
   for j in range(12):
    ma=BLUE
    if j<6:
     if 1.127<=l<1.804 or 3.12<=l<3.451:ma=CAB
     if 1.804<=l<3.12:ma=GLASS if 1.843<=l<3.068 else TYRE
    if j>=10 and 1.843<=l<3.068:ma=GLASS
    pts=[part(l,s,j),part(l,s,j+1),part(r,s,j+1),part(r,s,j)]
    m.indices(tuple(vertex(p)for p in (pts if s>0 else pts[::-1])),ma,.982,.123)
  m.round.append((start,len(m.f)))
  # Driver's door and the stepped white Saltire dots.
  q=f.sub(1.422,2.235,1.361)if s>0 else f.sub(2.235,1.422,-1.361)
  q.windowframe(q.L/2,Z+1.507,q.L-.097,1.579,.047,-.082,-.008,K)
  q.panel(.066,q.L-.066,Z+1.569,Z+3.018,-.013,GLASS)
  q.block(.041,q.L-.03,Z+1.149,Z+1.516,-.066,-.014,BLUE)
  q.rod((.132,.0,Z+1.343),(.132,.033,Z+1.343),.023,ZINC,6)
  for j in range(10):
   for k in range(11):
    if abs(j-3.5)+abs(k-6)*.645>5.1:continue
    h=1.583+k*.139
    x=1.419-j*.107
    x0,w,y=cab_points(h)
    a=x0+.159*y*y+.244
    u=(x-a)/(2.199-a)
    if not .021<u<.991:continue
    d=y+(1.341-y)*(1.-(1.-u)**2)
    t=align(f.at(x,(d+.011)*s),f.angle+(pi if s<0 else 0)).swap(m)
    t.face(ngon(0,Z+h,.048 if k<8 else .039,8),.008,WHITE)
  # Service lights, sanders, buffers, wipers.
  for y,h,r,glow in [(.813,1.245,.068,'station_tail'),(.977,1.366,.079,'station_zinc')]:
   dx=.287 if y<.9 else .339
   p=f.pos(dx+.389,s*y,Z+h)
   q=f.pos(dx,s*y,Z+h)
   m.rod(p,q,r+.036,BLUE,14)
   m.rod(q,f.pos(dx-.022,s*y,Z+h),r+.023,TYRE,14)
   m.rod(f.pos(dx-.016,s*y,Z+h),f.pos(dx-.033,s*y,Z+h),r+.012,'station_stainless',14)
   m.rod(f.pos(dx-.03,s*y,Z+h),f.pos(dx-.036,s*y,Z+h),r,glow,14)
  for i in [-1,1]:f.rod((.121,.652*s+.021*i,Z+1.868),(.555,.048*s,Z+2.813),.009,K,5)
  f.rod((.342,.18*s,Z+2.337),(.649,.103*s,Z+2.985),.015,K,6)
  shape=[(.24,.445),(.263,.85),(.331,1.021),(.484,1.127),(.846,1.213),(1.514,1.221),(1.846,1.138),(1.946,.665),(1.143,.421)]
  m.solid(Polygon([f.at(v,s*j)for v,j in shape]),Z+.544,Z+.892,BLUE,.967,.161)
  m.solid(Polygon([f.at(v+.018,s*j*.992)for v,j in shape]),Z+.496,Z+.552,BELLY,.923,.233)
  f.rod((.241,.49*s,Z+.741),(.295,.951*s,Z+.741),.027,'station_pine',7)
  f.rod((.312,.872*s,Z+.529),(.349,.954*s,Z+.303),.029,IRON,7)
  f.rod((-.034,.258*s,Z+.357),(.619,.467*s,Z+.414),.036,BELLY,6)
 # Driver's panel, blinds and coupled automatic buffers.
 f.block(.413,2.239,Z+1.503,Z+1.809,-.928,.927,BELLY)
 f.block(2.183,2.204,Z+1.078,Z+3.238,-1.263,1.263,TRIM)
 f.block(.021,.234,Z+.498,Z+.883,-.341,.338,K)
 f.rod((-.127,0,Z+.636),(.232,0,Z+.636),.133,ZINC,10)
 f.rod((-.197,0,Z+.636),(-.106,0,Z+.636),.18,IRON,10)
def coach(out,path,i,f,number,destination):
 cab=i!=1
 m=make_instance(out,path,'cab'if cab else'saloon','Driving motor' if cab else'Motor standard',(*f.a,Z),f.angle)
 if m:
  with m:
   saloon(f.swap(m),cab)
   if cab:nose(f.swap(m))
 for x in [L/2-7.414,L/2+7.414]:bogie(out,path,f,x)
 with out.begin(path,'Fleet numbers and saloon lettering')as m:
  f=f.swap(m)
  for s in [-1,1]:
   q=f.sub(9.066,13.666,1.349)if s>0 else f.sub(13.666,9.066,-1.349)
   q.sign('ScotRail',q.L/2,.019,Z+1.426,1.764,.291,WHITE,font='light',extrude=.0017)
   for t in [-1,1]:
    q.beam((.821,Z+1.422-.192*t),(1.17,Z+1.422+.192*t),-.005,.017,.069,WHITE)
  if cab:
   q=m.wall(f.at(.082,-.697),f.at(.164,.682))
   q.sign(number,q.L*.5+.438,-.005,Z+1.634,.462,.079,TRIM,font='sans',extrude=.002)
   q=m.wall(f.at(.867,-.914),f.at(.864,.077))
   q.block(.014,q.L-.022,Z+2.717,Z+3.023,-.093,.019,K)
   q.sign(destination,q.L*.5,.032,Z+2.843,.853,.117,'station_led',font='light')
def train(out,path,i,x,number,destination):
 g=TRACKS[i]
 if g.coords[0][0]>g.coords[-1][0]:g=LineString(list(g.coords)[::-1])
 s=g.project(g.intersection(LineString([(x,31),(x,152)])))
 for k in range(3):
  a=s+(k+.5)*L
  p=g.interpolate(a-7.414).coords[0];q=g.interpolate(a+7.414).coords[0]
  if k==2:p,q=q,p
  r=Wall(None,p,q)
  f=r.sub(r.L/2-L/2,r.L/2+L/2)
  coach(out,path,k,f,number,destination)
def main(out):
 path=out.group(PATH+' / Stabled units','ScotRail Turbostar. Individually chorded, three linked vehicles in each train. Fleet numbers and destinations are illustrative.')
 train(out,path+' / 170 413',4247059,-35.964,'170413','Perth')
 train(out,path+' / 170 433',69932399,16.167,'170433','Dundee')
