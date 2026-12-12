"""Wall-head cans, skews and wrought iron on the Cockburn Hotel."""
from orders import *
from roofscape import *
import snecked,hotel_lights,slating
def flue(f,x,idx):
 # The high shoulders continue into the apron of the attic storey.
 R=rng('old flue',x)
 top=80.344-.067*idx
 a=x-.734;b=x+.734;z=74.944
 front=.174;back=-1.164
 f.block(x-.887,x+.887,74.46,77.323,-1.089,.07,'set_stack',.819,.324)
 stack(f,x,-.403,76.907,top,b-a,1.193,0,'set_stack',1)
 # Four dressed faces, jointed lower base and central projection.
 for u,v,FS in [(a,b,front),(b,a,back)]:
  g=f.sub(u,v,FS)
  for k in range(11):
   bottom=z+k*(top-z)/11
   last=z+(k+1)*(top-z)/11
   t=-.085 if k<=4 else .002
   joints=[0.,g.L] if k%2==1 else[0.,g.L*R.uniform(.392,.585),g.L]
   for i,j in zip(joints,joints[1:]):
    g.block(i+.005+t,j-.005-t,bottom+.005,last-.004,-.132,.035-t*.41,'set_stack',R.uniform(.612,1.062),R.uniform(.098,.312))
  for s in [-1,1]:
   a0=g.L*.5+s*.687
   g.block(a0-.107,a0+.109,77.037,79.926,-.363,.132,'set_dark',1.04,.195)
   g.block(a0-.162,a0+.136,76.916,77.424,-.094,.146,'set_stack',.764,.209)
   g.block(a0-.167,a0+.166,77.193,77.319,.046,.183,'set_skew',.886,.344)
   mould(g,a0-.156,a0+.155,79.992,.68,'set_skew',.109,'drip')
   for k in range(7):
    lo=77.334+k*.373
    g.block(a0-.107,a0+.109,lo,lo+.366,.126,.152,'set_stack',R.uniform(.462,.915),.241)
  g.block(.389,g.L-.389,76.673,77.553,-.026,.186,'set_dark',.97,.227)
  for level,w,d0 in [(76.744,.354,.228),(76.837,.387,.256),(76.987,.441,.254),(77.076,.492,.318)]:
   g.block(g.L*.5-w,g.L*.5+w,level,level+.115,-.069,d0,'set_stack',.811,.283)
  mould(g,-.117,g.L+.103,78.089,.745,'set_dark',.132,'string',1.257,.322)
  mould(g,-.107,g.L+.097,79.912,.811,'set_skew',.14,'string',.74,.338)
  g.block(.169,g.L-.166,79.813,79.972,.044,.137,'set_dark',.976,.362)
  g.block(-.166,g.L+.166,80.13,80.344,-.113,.178,'set_dark',.96,.398)
 for side in [-1,1]:
  u=x+side*.771
  f.block(u-.051,u+.061,77.096,top-.163,-1.151,.303,'set_dark',.804,.261)
  for level in [77.684,78.081,79.949]:
   f.block(u-.103,u+.106,level,level+.103,back-.074,front+.188,'set_stack',.739,.296)
  # Ashlar shoulder, finished with a thin weathering beneath the raised panel.
  u=x+side*.816
  f.extrusion([(u-.127,76.93),(u+.126,76.93),(u-side*.071,77.761)],back,.138,'set_stack',.927,.284)
  console(f,x+side*.665,.128,76.429,.239,.532,'set_skew',1)
 f.block(x-.963,x+.963,top-.131,top+.046,-1.257,.423,'set_skew',.774,.288)
 f.block(x-.904,x+.904,top+.036,top+.162,-1.213,.378,'set_dark',.812,.416)
 for i in range(3):
  u=x+(i-1)*.458;y=-.262+R.uniform(-.101,.031)
  a=f.at(u,y);z0=top+.141
  rise=R.uniform(.302,.485)
  mat='terracotta' if i!=1 or idx else 'soot'
  f.m.lathe(a,[(z0,.197),(z0+.053,.186),(z0+.127,.142),(z0+rise-.082,.116),(z0+rise-.063,.145),(z0+rise,.14),(z0+rise,.101),(z0+.085,.091)],mat,14,.726,.143)
  f.m.cyl(a,z0+.152,z0+.154,.103,'void',12)
def loft(r,x,k):
 bottom=74.463;head=76.406;peak=77.683
 w=1.663;u=x-.5*w;v=x+.5*w
 light=Light(x,74.669,1.104,1.585,1,1,'whitewood','bare')
 skin=Polygon([(u,bottom),(v,bottom),(v,head),(x,peak),(u,head)])
 face=r.sub(0,r.L,.041)
 face.poly(skin.difference(light.poly()),-.32,.03,'set_stack',1.023,.197)
 snecked.surround(face,light)
 hotel_lights.window(face,light,['open' if k!=1 else 'part'])
 face.windowframe(x,74.536,1.289,1.909,.078,-.043,.117,'set_skew',1.079,.161)
 face.block(x-.734,x+.736,bottom-.023,bottom+.105,-.133,.171,'set_dark',1.126,.276)
 for q in range(4):
  left=lerp((u,head),(x,peak),q/4);right=lerp((v,head),(x,peak),q/4)
  tip=lerp((u,head),(x,peak),(q+.96)/4);end=lerp((v,head),(x,peak),(q+.96)/4)
  face.extrusion([left,right,end,tip],-.199,.069,'set_edge',.834+.097*cos(q*2.973+k*1.511),.132+.02*q)
 # Dormer cheeks extend through the underlying roof, with exposed lead gutters.
 for s in [-1,1]:
  a=x+s*w*.5
  b=x+s*(w*.5-.101)
  face.block(b-.073,b+.074,bottom-.143,head+.024,-2.781,-.172,'set_gutter',.614,.169)
  A=face.pos(b,-.096,head+.02);B=face.pos(x,-.096,peak-.011)
  D=face.pos(b,-2.943,head+.017);C=face.pos(x,-2.946,peak-.065)
  slate(face.m,[A,B,C,D]if s<0 else[D,C,B,A],'tiles',.741)
  face.m.rod(A,D,.045,'set_gutter',9)
  for z,width,front in [(.026,.147,.167),(-.064,.071,.131)]:
   face.beam((a+s*.042,head+z),(x,peak+z),-.246,front,width,'set_dark',.963,.306)
  scroll(face,a+.015*s,head+.019,.133,.119,'set_stack',1,s)
  for u2 in [.19,.433,.717]:
   a2=lerp((a,head),(x,peak),u2)
   face.rod((a2[0],-.016,a2[1]+.012),(a2[0],.161,a2[1]+.071),.034,'set_skew',8,.986)
 face.m.rod(face.pos(x,-.126,peak-.048),face.pos(x,-3.108,peak-.102),.057,'set_gutter',9)
 face.block(x-.107,x+.107,peak-.047,peak+.109,-.188,.162,'set_skew',.848,.222)
 if k==1:
  face.tube(arc(x,peak+.441,.173,15,pi*.829,pi*2.171,rz=.213),.067,.041,'set_dark',8)
  face.rod((x,.066,peak+.091),(x,.066,peak+.293),.054,'set_stack',10)
 else:
  finial(face.m,face.at(x,.028),peak+.049,.451,'set_skew',11)
  face.m.ball(face.pos(x,.028,peak+.373),.119,'set_dark',13,6)
def frontroof(r):
 g=r.m
 y=74.389;h=79.027
 u=0.;v=r.L
 cut=unary_union([recess(r,x,1.443,1.671)for x in (2.393,7.018,11.729)])
 pts=[r.pos(u,.012,y),r.pos(v,.012,y),r.pos(v,-3.996,h),r.pos(u,-3.996,h)]
 rear=[pts[3],pts[2],r.pos(v,-7.412,75.076),r.pos(u,-7.412,75.076)]
 start=len(g.f)
 trim_slope(g,pts,'tiles',.743,cut)
 slate(g,rear,'tiles',.784)
 for x in (u,v):
  r.extrusion([(x-.041,y-.091),(x+.033,y-.091),(x+.035,h),(x-.032,h)],-4.057,-3.913,'set_gutter')
  a=r.pos(x,0,y);b=r.pos(x,-3.992,h);c=r.pos(x,-7.412,75.067);d=r.pos(x,-7.412,y-.188)
  g.face([a,b,c,d]if x==u else[d,c,b,a],'slate',.645,.244)
  g.rod(a,b,.048,'set_gutter',7,.814)
 slating.plate(g,start,.898,.131,.199,pick=lambda n,pts:n[1]<-.2)
 for a,b in zip(seq(.0,v,21),seq(.0,v,21)[1:]):
  r.rod((a,-3.993,h+.016),(b-.012,-3.993,h+.016),.086,'lead',9,.862)

def register(t,iron,path):
 # The temporary visitor attraction banner seen on the hotel balustrade.
 # A rail in front of the centre bay ties the two short wings of the balcony.
 f=iron;L=f.L
 for y in (66.192,67.201):
  f.rod((.134,1.228,y),(L-.094,1.236,y),.027,'set_wood',9)
 for x in (1.446,2.985,4.718,5.375,8.662,9.327,11.33,12.31):
  p=f.at(x,1.211)
  f.m.lathe(p,[(66.119,.074),(66.224,.08),(66.302,.036),(66.949,.033),(66.99,.061),(67.133,.052),(67.16,.097),(67.22,.104),(67.263,.041),(67.357,.029)],'rail',9,.689)
  f.m.ball((*p,67.416),.112 if x in (1.446,4.718,8.662,11.33) else .093,'set_wood',12,6)
 # Profiled cast-iron bracing, screws and small quatrefoil bosses.
 for a,b in [(.114,5.353),(8.731,13.928)]:
  n=round((b-a)/.437)
  for x in seq(a+.199,b-.203,n):
   q=f.sub(0,L,1.216)
   for i in range(4):
    u=x+.094*cos(i*pi/2);v=66.821+.094*sin(i*pi/2)
    q.tube(ngon(u,v,.083,9),.004,.013,'iron',5,closed=True)
   q.rod((x,-.045,66.823),(x,.014,66.823),.034,'rail',9)
 for x in seq(.614,L-.836,10):
  for i in range(4):
   z=65.994-.132*i
   t.block(x-.134,x+.142,z-.137,z+.014,-.043,1.187-.244*i,'set_stack',.819,.169)
  t.block(x-.184,x+.171,65.887,65.994,-.047,1.266,'set_dark',.82,.286)
 f.block(-.003,L-.006,66.013,66.144,1.14,1.29,'set_gutter',.737,.353)
 # Split the textile at its two tied outer hems. Each spans real hardware.
 out=f.m.out
 with out.begin(path,'Iron tie-downs  ·  Market Street theatre banner',.0016)as m:
  g=f.swap(m)
  a=.413;b=11.236;y=66.339
  def at(u,v):
   z=y+v*.733-.012*cos(u*2.873)
   wave=sin(8.616*u+v*.72)*.005+.011*sin(1.3*u+1.421*v)
   curl=sin(7.971*u+v*.42)*(.024*v**6+.013*(1-v)**5)
   return u,1.323+wave+curl,z
  N=78
  for j in range(6):
   v=j/6
   for i in range(N):
    x=a+(b-a)*i/N
    h=x+(b-a)/N
    dark=i<12 or i>=62
    ma='set_wood' if dark else 'canvas_ivory'
    if (i==12 or i==61)and j%3==1:ma='set_wood'
    m.face([g.pos(*at(u,q))for u,q in [(x,v),(h,v),(h,v+1/6),(x,v+1/6)]],ma,.907+.067*cos(1.386*i+v))
  for k in [0,1]:
   m.pipe([g.pos(*at(u,k))for u in seq(a,b,N)],.013,'canvas_rope',5)
   for u in seq(a+.038,b-.035,13):
    pos=g.pos(*at(u,.048+.904*k));q=g.pos(u,1.211,66.212+.986*k)
    m.rod(pos,q,.012,'iron',6)
    g.rod((u,1.29,y+.033+.664*k),(u,1.364,y+.033+.664*k),.023,'brass',8,.518)
  # Text remains editable. Spacing and ghosted colours are interpreted from the view.
  for x,s,w in [(1.183,'DUNGEON',1.371),(10.128,'DUNGEON',1.781)]:
   g.sign('THE   EDINBURGH',x,1.35,y+.555,w*.639,.076,'canvas_ivory',font='roman',tracking=1.256,extrude=.003)
   g.sign(s,x,1.354,y+.328,w,.279,'red',font='carved',tracking=1.011,extrude=.003)
  g.sign('11 LIVE ACTOR SHOWS',3.845,1.346,y+.396,3.263,.226,'blackwood',font='narrow',extrude=.004,tracking=1.063)
  g.sign('2 THRILLING RIDES',7.375,1.345,y+.394,2.818,.227,'blackwood',font='narrow',extrude=.004,tracking=1.062)
  x=5.688
  for sign in (-1,1):
   g.rod((x-.111*sign,1.36,y+.273),(x+.115*sign,1.36,y+.514),.022,'set_wood',6)
   g.m.ball(g.pos(x+.126*sign,1.363,y+.516),.026,'set_wood',8,4)
  g.rod((x,1.339,y+.391),(x,1.361,y+.391),.068,'set_wood',10)
 for a in (.716,5.171,8.978):
  # Small wet edge hooks laced on to the advertisement.
  t.block(a-.086,a+.087,67.04,67.235,1.18,1.306,'iron')
  t.rod((a,1.189,67.208),(a,1.379,67.157),.012,'rust',6,.661)
 # Metal name plate, repair tablet and a lamp aimed down at the balcony.
 for x in [4.097,9.864]:
  snecked.profile(t,x,68.706,.622,.504,'set_edge')
  t.block(x-.224,x+.224,68.801,69.125,.131,.155,'set_dark',.612,.372)
  t.rod((x-.114,.141,69.284),(x-.103,.465,69.532),.023,'iron',8)
  g=t.sub(x-.296,x+.296,.416)
  g.block(.0,g.L,69.453,69.562,-.089,.078,'iron')
  g.block(.062,g.L-.062,69.423,69.455,-.069,.059,'canopy')
 t.block(5.339,8.704,69.64,69.745,1.128,1.347,'set_gutter',.763,.273)
 t.block(5.381,8.669,69.72,69.766,1.154,1.341,'hall_lichen',.867,.344)
