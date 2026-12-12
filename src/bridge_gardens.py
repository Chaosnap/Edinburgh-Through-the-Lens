"""Recast garden boundary ironwork and open gates along both bridge returns.
Low spear bars and turned finials follow the curving and steeply sloping pavement.
"""
from craft import *
from geography import ways
from earthworks import walk
from bridge_structure import panel_section,segment
from bridge_rail import rounded
from bridge_furniture import STEEL,LEAD,AL,INK
from bridge_junction import disc
from bridge_transit import line
PAINT='bridge_charcoal';IRON='bridge_iron';CAP='bridge_pitch';BARE='bridge_bolt'
def level(p):
 x,y=p
 if 11.39<x<12.764 and 31<y<158.8:x=11.236
 return walk(x,y)
def limits():
 north=ways[88735461][0];south=ways[88735465][0]
 north=north[north.index((31.349,-19.769)):]
 south=south[south.index((22.644,179.176)):]
 return [(north[:-3],north[-2:]),(south[:south.index((15.302,172.029))],south[south.index((15.302,172.029))+1:])]
def post(m,p,z,gate=False):
 a=1.061 if gate else 1.
 k=1.241 if gate else 1.
 # Densely stepped stone socket, cast urn and weathering cap.
 prof=[(.119,.098),(.166,.098),(.178,.092),(.192,.081),(.219,.074),(.232,.069),(.25,.052),(.298,.05),(.323,.057),(.341,.059),(.364,.052),(.439,.046),(.494,.043),(1.325,.035),(1.354,.048),(1.397,.049),(1.404,.058),(1.433,.058),(1.461,.048),(1.529,.045)]
 m.lathe(p,[(z+h*a,r*k)for h,r in prof],PAINT,11)
 for h,r in [(1.436,.061),(.354,.06),(.182,.094),(.247,.072)]:m.cyl(p,z+h*a,z+h*a+.012,r*k,IRON,12)
 m.lathe(p,[(z+h*a,r*k)for h,r in [(1.471,.05),(1.534,.062),(1.547,.073),(1.567,.075),(1.589,.056),(1.614,.044),(1.634,.031),(1.675,.028)]],CAP,12)
 if gate:
  m.ball((*p,z+1.734),.104,CAP,14,8)
  m.lathe(p,[(z+h,r)for h,r in [(1.814,.052),(1.829,.064),(1.849,.051),(1.877,.022),(1.911,.004)]],IRON,11)
 else:
  m.ball((*p,z+1.659),.042,IRON,10,6,rz=.054)
  m.cyl(p,z+1.694,z+1.768,.021,PAINT,9,r2=.002)
 for t in [0,pi*.5,pi,pi*1.5]:
  q=xyplus(p,t+.325,.078*k)
  m.cyl(q,z+.171*a,z+.189*a,.01,LEAD,6)
def picket(m,p,z,h,heading,short=False,tone=1):
 # Each spear is hot-formed from a square shaft. Real thickness on the edge.
 f=m.wall(p,xyplus(p,heading,1))
 if short:
  m.cyl(p,z,h-.104,.011,IRON,6,tone)
  m.cyl(p,h-.129,h-.091,.017,CAP,6,tone,r2=.011)
  f.extrusion([(-.021,h-.077),(0,h-.101),(.021,h-.077),(0,h)],-.009,.009,PAINT,tone)
  return
 m.cyl(p,z,h-.19,.015,PAINT,7,tone)
 m.cyl(p,z,z+.033,.021,IRON,7,tone,r2=.016)
 m.lathe(p,[(h+u,r)for u,r in [(-.203,.015),(-.177,.021),(-.164,.029),(-.15,.031),(-.142,.024),(-.121,.016)]],CAP,7,tone)
 m.shell([[f.pos(i,j,h+k)for i,j in [(u,0),(0,-v),(-u,0),(0,v)]]for k,u,v in [(-.139,.014,.012),(-.116,.024,.019),(-.088,.022,.017),(-.001,.003,.003)]],IRON,tone)
def span(m,f,z1,z2,R):
 L=f.L;n=max(3,round(L/.181))
 def h(u):return z1+(z2-z1)*u/L
 # Weathered curb beneath each fence panel in cut blocks with dressed arrises.
 panel_section(f,-.027,L+.027,z1,z2,[(-.129,-.304),(.129,-.304),(.129,.136),(-.129,.136)],'darkjoint',.678,.59)
 count=max(1,round(L/.954))
 for i in range(count):
  l=L*i/count+.002;r=L*(i+1)/count-.002
  panel_section(f,l,r,h(l),h(r),[(-.127,-.161),(.129,-.161),(.139,.137),(.124,.164),(-.124,.164),(-.138,.148)],'coping',R.uniform(.644,.982),R.uniform(.287,.692))
 for high in [.419,1.407]:
  segment(f,-.024,L+.024,z1+high-.014,z2+high-.014,.028,-.022,.022,IRON,.836,.277)
  segment(f,-.024,L+.024,z1+high+.012,z2+high+.019,.006,-.024,.024,PAINT,.91,.332)
 for i in range(n):
  x=i*L/n
  if i:picket(m,f.at(x),h(x)+.162,h(x)+1.646,f.angle,tone=R.uniform(.849,1.124))
  v=x+.5*L/n
  picket(m,f.at(v),h(v)+.157,h(v)+.612,f.angle,True,R.uniform(.831,1.013))
  m.lathe(f.at(v),[(h(v)+q,r)for q,r in [(1.343,.001),(1.404,.014),(1.471,.002)]],CAP,4)
def wallrun(out,path,pts,name,first=True,last=True):
 rnd=rng('Crescent rail',name)
 with out.begin(path,name+'  ·  curb and spear railings')as m,out.begin(path,name+'  ·  cast urn posts')as j:
  for a,b in zip(pts,pts[1:]):
   n=max(1,round(dist(a,b)/2.44))
   for i in range(n):
    p=lerp(a,b,i/n);q=lerp(a,b,(i+1)/n)
    if p!=pts[0] or first:post(j,p,level(p))
    span(m,m.wall(p,q),level(p),level(q),rnd)
  if last:post(j,pts[-1],level(pts[-1]))
def connection(out,path):
 with out.begin(path,'South-west return  ·  granite strip',.003)as m:
  # The railway abutment pinches in below the pavement by the last pier.
  for y in seq(153.525,158.258,5)[:-1]:
   y1=y+.003;y2=y+.943
   f=m.wall((11.784,y1),(11.784,y2))
   panel_section(f,0,f.L,level(f.a),level(f.b),[(-.38,-.471),(.196,-.471),(.196,.021),(.079,.029),(-.374,-.008)],'kerb',.864,.296)
def return_chain(m,p,q):
 # Short chain retaining the open gate. Alternate oval links lie in perpendicular planes.
 h=dist(p,q)
 sag=.103
 count=max(4,round((h+.062)/.046))
 points=[]
 for j in range(count):
  u=(j+.5)/count
  x,y,z=lerp(p,q,u)
  points.append((x,y,z-4*sag*u*(1-u)))
 for i,c in enumerate(points):
  start=points[max(0,i-1)];end=points[min(i+1,count-1)]
  tangent=norm(vec(start,end))
  side=norm(cross(tangent,(0,0,1)))
  if i%2:side=norm(cross(side,tangent))
  m.pipe([shift(shift(c,tangent,.032*sin(t)),side,.014*cos(t))for t in seq(0,tau,10)[:-1]],.0043,IRON,5,closed=True)
def stop(m,p,z):
 m.lathe(p,[(z+h,r)for h,r in [(-.245,.098),(.016,.103),(.039,.094),(.061,.081),(.101,.063),(.136,.059),(.151,.067),(.178,.068),(.203,.061),(.516,.049),(.582,.064),(.601,.071),(.623,.069),(.637,.054),(.665,.047)]],PAINT,12)
 m.ball((*p,z+.689),.067,CAP,11,7,rz=.072)
 m.cyl(p,z+.601,z+.612,.073,BARE,12)
 for a in range(4):m.cyl(xyplus(p,a*pi*.5,.084),z+.019,z+.043,.01,LEAD,6)
def leaf(m,f,width,z,which):
 # Each swung leaf remains its own mesh with hinge origin.
 w=width
 for x in [0,w]:
  f.block(x-.028,x+.028,z+.111,z+1.616,-.037,.037,PAINT)
  m.lathe(f.at(x),[(z+h,r)for h,r in [(1.566,.041),(1.627,.039),(1.64,.049),(1.653,.039),(1.716,.028),(1.781,.004)]],IRON,8)
 for h in [.156,.356,1.246,1.53]:
  f.block(-.021,w+.022,z+h-.016,z+h+.016,-.028,.028,IRON)
  for side in [-1,1]:
   for u in [0,w]:disc(f.sub(0,side),u*side,z+h,.044,.012,LEAD,.016,7)
 n=round(w/.149)
 for i in range(1,n):
  u=w*i/n
  picket(m,f.at(u),z+.151,z+1.742-.108*sin(i*pi/n),f.angle,tone=.906)
 for i in range(n):
  u=(i+.5)*w/n
  picket(m,f.at(u),z+.181,z+.522,f.angle,True)
  pts=arc(u,z+1.393,w/(2*n)-.007,14,0,tau,rz=.133)
  f.tube(pts,0,.0096,PAINT,6,closed=True)
  if i%2==0:
   f.extrusion([(u-.043,z+1.388),(u,z+1.329),(u+.043,z+1.388),(u,z+1.445)],-.012,.012,IRON)
   disc(f,u,z+1.389,.016,.011,BARE,.031,7)
 f.beam((.032,z+.371),(w-.029,z+1.242),-.009,.009,.021,IRON)
 for h in [.394,1.351]:
  f.block(-.11,.163,z+h-.031,z+h+.031,-.047,.047,IRON)
  for u in [-.089,.123]:
   disc(f,u,z+h,.054,.011,BARE,.109,7)
  m.cyl(f.at(-.053),z+h-.079,z+h+.076,.034,LEAD,9)
 f.block(w-.128,w+.026,z+.772,z+1.09,-.057,.051,CAP)
 f.block(w-.104,w+.019,z+.788,z+1.069,.049,.06,IRON)
 for u in [w-.092,w-.013]:
  for h in [.818,1.046]:disc(f,u,z+h,.067,.006,BARE,.012,6)
 disc(f,w-.058,z+.861,.069,.018,BARE,.01,12)
 f.rod((w-.054,.042,z+.968),(w-.054,.123,z+.968),.014,LEAD,8)
 f.rod((w-.054,.124,z+.966),(w-.183,.123,z+.965),.014,BARE,8)
 # Cast stop and padlock chain, set behind the swung leaf.
 p=f.at(w-.232,which*.568)
 h=level(p);stop(m,p,h)
 pin=round((w-.222)*n/w)*w/n
 q=f.pos(pin-.032,which*.015,z+.641)
 f.tube(arc(pin-.032,z+.637,.03,11,0,tau),0,.006,CAP,6,closed=True)
 f.rod((pin,0,z+.611),(pin,0,z+.659),.02,PAINT,7)
 return_chain(m,q,(*p,h+.586))
def gateway(out,path,name,a,b,direction):
 v=norm(vec(a,b));n=(v[1]*direction,-v[0]*direction)
 length=dist(a,b)
 with out.begin(path,name+'  ·  hinge pillars')as m:
  for p in (a,b):
   z=level(p)
   m.cyl(p,z-.371,z+.134,.169,'granite',8)
   m.cyl(p,z+.126,z+.151,.148,'bridge_iron',10)
   post(m,p,z,True)
 for i,(p,s) in enumerate([(a,1),(b,-1)]):
  # Fold back just beyond the gate recess, keeping the through route free.
  start=shift(shift(p,v,s*.087),n,.061)
  q=shift(shift(start,n,1),v,-.412*s if direction==1 else -.563*s)
  w=.5*length-.141
  z=max(level(start),level(lerp(start,q,w)))+.021
  title=name+'  ·  open '+('left' if i==0 else'right')+' leaf'
  with out.begin(path,title,origin=(*start,z))as m:
   g=m.wall(start,q)
   # Choose the outside face for the retaining chain and rounded stop.
   leaf(m,g,w,z,s*direction)
def marker(out,path,p,a,h=1.041):
 with out.begin(path,'Garden notice  ·  enamel and gilt')as m:
  f=m.wall(p,xyplus(p,a,1));z=level(p)+h
  f.poly(rounded(0,z,.919,.494,.036),-.031,.046,IRON)
  f.poly(rounded(0,z,.905,.481,.035),.045,.051,'bridge_gold')
  f.poly(rounded(0,z,.888,.463,.024),.05,.055,'bridge_gardens')
  for text,u,w,k,font in [('CITY OF EDINBURGH',.16,.502,.031,'sans'),
                          ('East Princes Street',.069,.754,.074,'roman'),
                          ('Gardens',-.04,.517,.089,'roman'),
                          ('PLEASE KEEP TO THE PATHS',-.157,.582,.03,'narrow')]:
   line(f,text,0,z+u,.061,w,k,'bridge_paint',font)
  for x in [-.414,.414]:
   for t in [-.19,.19]:disc(f,x,z+t,.064,.009,BARE,.014,7)
  for x in [-.304,.304]:
   for t in [-.142,.142]:f.block(x-.021,x+.021,z+t-.041,z+t+.041,-.058,-.028,LEAD)
def streetname(out,path,p,a):
 with out.begin(path,'Market Street  ·  white name plate')as m:
  f=m.wall(p,xyplus(p,a,1));z=level(p)+1.146
  f.poly(rounded(0,z,1.613,.303,.039),-.037,.031,IRON)
  f.poly(rounded(0,z,1.594,.28,.03),.028,.037,'bridge_white')
  line(f,'MARKET   STREET',0,z,.043,1.421,.169,INK,'roman',tracking=1.12)
  for x in [-.753,.753]:
   for h in [-.1,.1]:disc(f,x,z+h,.044,.007,BARE,.013,7)
def seat(m,p,a,z):
 f=m.wall(p,xyplus(p,a,1))
 # Cambered seat, hardwood slats and a swept, sloping back.
 for i,d in enumerate([-.142,-.051,.04,.131,.223]):
  h=.421+.28*(d-.046)**2
  f.section(-.94,.94,[(d-.039,z+h-.016),(d+.041,z+h-.016),(d+.042,z+h+.015),(d+.037,z+h+.021),(d-.036,z+h+.021),(d-.039,z+h+.014)],'bridge_slats',.69+.103*i,.253)
  for x in [-.763,.763]:
   m.cyl(f.at(x,d),z+h+.019,z+h+.026,.008,BARE,6)
 for j in range(4):
  h=.487+j*.107;d=-.161-j*.029
  f.section(-.945,.945,[(d-.017,z+h-.048),(d+.019,z+h-.043),(d-.006,z+h+.047),(d-.042,z+h+.044)],'bridge_slats',.717+j*.094,.215)
  for x in [-.772,.772]:disc(f,x,z+h,d+.025,.009,BARE,.029,7)
 for u in [-.769,.769]:
  t=m.wall(f.at(u),f.at(u,1))
  for sign in [-1,1]:
   d=.187*sign
   h=level(t.at(d))
   m.cyl(t.at(d),h-.092,h+.027,.053,CAP,9,r2=.048)
   m.cyl(t.at(d),h+.024,h+.084,.036,IRON,9,r2=.024)
   t.tube([(d,h+.029),(d*.986,z+.155),(d*.854,z+.217),(d*.617,z+.302),(d*.423,z+.354),(.001,z+.402)],0,.022,PAINT,8)
   t.tube([(d,z+.432),(d+.017,z+.505),(d+.021,z+.592),(d-.015,z+.633)],0,.019,PAINT,7)
  t.rod((-.173,0,z+.387),(.248,0,z+.387),.022,IRON,8)
  t.tube([(-.212,z+.408),(-.223,z+.5),(-.255,z+.646),(-.317,z+.892)],0,.021,PAINT,7)
  t.tube([(-.246,z+.639),(-.185,z+.647),(.18,z+.641),(.228,z+.611),(.237,z+.59)],0,.028,CAP,8)
  pts=arc(.039,z+.528,.102,19,0,tau)
  t.tube(pts,0,.013,PAINT,7,closed=True)
  t.tube(arc(.019,z+.259,.074,16,0,tau),0,.011,IRON,6,closed=True)
  for d,h in [(.232,.599),(-.297,.896)]:m.ball(t.pos(d,0,z+h),.028,CAP,8,6)
 f.rod((-.761,0,z+.338),(.761,0,z+.338),.018,PAINT,8)
 f.block(-.155,.155,z+.659,z+.714,-.214,-.191,BARE)
 for x in [-.137,.137]:disc(f,x,z+.69,-.185,.004,AL,.01,6)
def benches(out,path):
 seats=[((12.058,31.668),-pi/2+.016),((11.918,44.107),-pi/2+.016),((11.161,161.612),-pi/2-.049)]
 for j,(p,a) in enumerate(seats):
  with out.begin(path,'Bench  ·  cast feet and slats %d'%(j+1),.0019)as m:seat(m,p,a,level(p))
def main(out,root):
 path=out.group(root+' / Garden ironwork','East Princes Street Gardens. Spear bars, double leaves, sockets and gate chains, extending to Market Street.')
 north,south=limits()
 connection(out,path)
 for pair,name,direction in [(north,'North entrance',1),(south,'South entrance',-1)]:
  l,r=pair
  wallrun(out,path,l,name+' •  west',True,False)
  wallrun(out,path,r,name+' •  bridge',False,True)
  gateway(out,path,name,l[-1],r[0],direction)
 marker(out,path,(13.088,5.738),-pi/2+.016,.989)
 marker(out,path,lerp(south[1][0],south[1][1],.47),atan2(-1.774,-.87),1.038)
 streetname(out,path,lerp(south[0][0],south[0][1],.542),atan2(-1.72,-2.618))
 benches(out,path)
