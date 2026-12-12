"""Airport and sightseeing stances. Layered enamelled flags, vented timetable
cases, retractable queue belts and a compact shelter behind the tour berth.
"""
from craft import *
from bridge_rail import rounded
from bridge_furniture import decal,AL,IRON,LEAD,STEEL,WHITE,INK
from bridge_junction import disc,tube
from earthworks import walk
BLUE='bridge_airblue';SKY='bridge_airlink';RED='bridge_red';GOLD='bridge_signyellow';NAVY='bridge_bus'
def emblem(f,x,z,d,w,ma=WHITE):
 # Three elliptical silver turns making the airport interchange symbol.
 for a in [0,pi/3,-pi/3]:
  loop=[]
  for u in seq(0,tau,19):
   l=.463*w*cos(u);k=.196*w*sin(u)
   loop.append((x+l*cos(a)-k*sin(a),z+l*sin(a)+k*cos(a)))
  f.tube(loop,d,w*.037,ma,5,closed=True)
def bus_icon(f,x,z,d,w,h,ma=INK,bg=WHITE):
 def pt(u,t):return x+u*w,z+t*h
 def plate(l,b,r,a,e,mat):
  f.block(x+l*w,x+r*w,z+b*h,z+a*h,d+e-.0011,d+e,mat)
 silhouette=[(-.5,-.34),(-.5,.295),(-.482,.458),(-.41,.499),(.429,.499),(.462,.456),(.496,.1),(.5,-.237),(.484,-.33)]
 shape=Polygon([pt(u,t)for u,t in silhouette])
 f.poly(shape,d-.001,d+.0004,ma)
 for u in [-.334,.317]:
  disc(f,*pt(u,-.337),d+.001,h*.197,ma,.004,11)
  disc(f,*pt(u,-.337),d+.002,h*.083,bg,.002,9)
 for j in range(6):
  u=-.463+j*.127;plate(u,.052,u+.102,.346,.0013,bg)
 plate(.329,.043,.423,.357,.0013,bg)
 plate(.424,.046,.46,.294,.0015,bg)
 plate(.138,-.254,.241,.038,.0016,bg)
def line(f,text,x,z,d,w,h,ma,font='sans',**opts):
 f.sign(text,x,d,z,w,h,ma,font=font,extrude=.00094,**opts)
def flag(f,z,airport):
 h=.638 if airport else .96
 centre=.368;w=.54
 f.poly(rounded(centre,z-h*.5,w,h,.014),-.022,.022,LEAD)
 for s in [-1,1]:
  g=f.sub(0,s);c=centre*s;d=.026
  g.poly(rounded(c,z-h*.5,w-.009,h-.011,.012),.02,d,WHITE)
  g.block(c-.251,c+.251,z-.067,z-.062,d,d+.001,NAVY)
  line(g,'LOTHIAN BUSES',c-.009,z-.036,d+.003,.31,.027,'bridge_column')
  disc(g,c+.212,z-.037,d+.005,.035,GOLD,.006,14)
  line(g,'WA'if airport else'WT',c+.212,z-.035,d+.007,.047,.021,INK)
  bus_icon(g,c,z-.149,d+.001,.402,.105)
  g.block(c-.258,c+.258,z-.299,z-.222,d,d+.002,INK)
  line(g,'Waverley Bridge',c,z-.262,d+.006,.488,.047,WHITE)
  line(g,'Bus Stop',c,z-.339,d+.005,.319,.061,INK)
  if airport:
   line(g,'To Edinburgh Airport',c,z-.423,d+.005,.473,.04,INK)
   g.block(c-.258,c+.258,z-.631,z-.466,d,d+.002,BLUE)
   emblem(g,c-.186,z-.547,d+.005,.099,'bridge_railwhite')
   line(g,'Airlink',c+.061,z-.545,d+.005,.313,.091,'bridge_railwhite','light')
  else:
   for i,(text,ma)in enumerate([('Edinburgh Bus Tours',RED),('City Sightseeing','bridge_cherry'),('Edinburgh Tour','bridge_grass'),('The Majestic Tour','bridge_airblue'),('City centre','bridge_ochre')]):
    p=z-.444-i*.107
    g.block(c-.259,c+.259,p-.051,p+.051,d,d+.003,ma)
    line(g,text,c,p,d+.005,.431,.044,WHITE)
  for k in [-.232,+.232]:
   for v in [-.03,-h+.029]:disc(g,c+k,z+v,.03,.004,STEEL,.006,6)
def panel_content(f,z,d,airport,face):
 # Vary the four faces. Information hierarchy remains legible up close without
 # referring to any printed graphic asset.
 R=rng('Bridge timetables',z,face)
 accent=SKY if airport else RED
 bg=BLUE if airport else NAVY
 f.block(-.146,.146,z-.411,z+.411,d-.015,d,WHITE)
 f.block(-.143,.143,z+.231,z+.408,d-.002,d+.001,bg)
 if airport:
  emblem(f,-.088,z+.355,d+.004,.056)
  line(f,'Airlink',.036,z+.355,d+.005,.172,.046,'bridge_railwhite','light')
  line(f,'Airport   100',0,z+.274,d+.005,.236,.037,'bridge_railwhite')
 else:
  line(f,'EDINBURGH',0,z+.352,d+.005,.238,.038,WHITE)
  line(f,'BUS TOURS',0,z+.292,d+.005,.192,.028,GOLD)
 f.block(-.143,.143,z+.182,z+.229,d,d+.002,accent)
 title=['From this stop','Waverley Bridge','Every day','City centre'][face]
 line(f,title,0,z+.204,d+.005,.218,.019,WHITE)
 if face in [0,2]:
  f.block(-.142,.142,z-.327,z+.181,d,d+.001,'bridge_flyer' if airport else 'bridge_railwhite')
  for j,msg in enumerate((['City Centre','Haymarket','Murrayfield','Corstorphine','Gyle','Airport']if airport else['Waverley','Royal Mile','Grassmarket','Castle','New Town','Holyrood'])):
   v=z+.139-j*.078
   u=-.098
   if j<5:f.block(u-.003,u+.003,v-.084,v,d+.001,d+.003,WHITE if airport else RED)
   disc(f,u,v,d+.006,.015,bg,.005,8)
   disc(f,u,v,d+.008,.006,WHITE,.004,8)
   line(f,msg,.021,v,d+.006,min(.173,.021*len(msg)),.021,WHITE if airport else NAVY,'narrow')
   for q in range(3):
    f.block(-.031,R.uniform(.043,.107),v-.021-.004*q,v-.019-.004*q,d+.003,d+.005,'bridge_patchgrey')
 else:
  for j in range(4):
   v=z+.171-j*.127
   f.block(-.138,.137,v-.032,v,d+.001,d+.003,bg if j%2 else accent)
   line(f,['Monday • Friday','Saturday','Sunday','After midnight'][j],-.002,v-.015,d+.005,.215,.014,WHITE)
   for k in range(5):
    for q in range(4):
     start=-.129+.067*q
     f.block(start,start+R.uniform(.024,.061),v-.054-.012*k,v-.049-.012*k,d+.002,d+.004,'bridge_column')
 f.block(-.143,.143,z-.407,z-.336,d+.001,d+.003,bg)
 line(f,'Edinburgh',0,z-.371,d+.005,.186,.026,WHITE,'narrow')
def shelter_map(f,x,z,d,w,h):
 # Original vector street plan with alternating colours for the four routes.
 R=rng('Route map',x,z)
 f.block(x-w*.5,x+w*.5,z-h*.5,z+h*.5,d-.021,d,WHITE)
 x0=x-.5*w;z0=z-.5*h
 def pt(a,b):return x0+a*w,z0+b*h
 f.block(x0,x0+w,z0+.881*h,z0+h,d,d+.001,NAVY)
 line(f,'EXPLORE EDINBURGH',x,z0+.944*h,d+.005,w*.904,h*.045,WHITE)
 f.block(x0+.06*w,x0+.94*w,z0+.232*h,z0+.858*h,d,d+.001,'bridge_patchgrey')
 # Princes Street Gardens, Old Town ridge and part of Holyrood Park.
 for points in [[(.147,.563),(.157,.652),(.52,.636),(.673,.594),(.595,.546)],[(.64,.331),(.74,.438),(.912,.466),(.917,.256),(.764,.271)]]:
  f.poly(Polygon([pt(*p)for p in points]),d+.001,d+.002,'bridge_grass')
 for v in [.703,.732,.77,.808,.834]:f.beam(pt(.102,v),pt(.702,v-.031),d+.002,d+.003,.012*w,WHITE)
 for u in seq(.128,.749,7):f.beam(pt(u,.679),pt(u+.024,.852),d+.002,d+.003,.012*w,WHITE)
 for q in range(20):
  u=R.uniform(.126,.83);v=R.uniform(.422,.516)
  f.beam(pt(u,v),pt(u+.026,v-.116),d+.002,d+.003,.006*w,WHITE)
 routes=[[ (.124,.672),(.736,.647),(.746,.493),(.309,.512),(.261,.433),(.405,.374),(.742,.431)],
          [(.237,.672),(.302,.576),(.378,.522),(.66,.483),(.861,.455),(.844,.389),(.365,.36),(.129,.478)],
          [(.53,.664),(.537,.826),(.803,.825),(.871,.701),(.592,.573),(.334,.558)]]
 for i,(route,ma)in enumerate(zip(routes,[RED,BLUE,'bridge_darkgreen'])):
  pts=[pt(*p)for p in route];D=d+.003+i*.0012
  for a,b in zip(pts,pts[1:]):f.beam(a,b,D,D+.001,w*.015,ma)
  for p in pts:disc(f,*p,D+.003,w*.015,ma,.003,7)
 for i,(name,u,v)in enumerate([('CASTLE',.213,.518),('PRINCES STREET',.409,.69),('WAVERLEY',.63,.605),('ROYAL MILE',.49,.479)]):
  f.sign(name,*[pt(u,v)[0],d+.012,pt(u,v)[1]],min(14,len(name))*.017*w,h*.019,INK,font='narrow',extrude=.0008)
 for k,(title,ma)in enumerate([('City Sightseeing',RED),('Majestic Tour',BLUE),('Edinburgh Tour','bridge_darkgreen')]):
  h1=z0+(.181-k*.056)*h
  f.block(x0+.062*w,x0+.294*w,h1-.017*h,h1+.017*h,d+.001,d+.004,ma)
  line(f,title,x+.084*w,h1,d+.005,.43*w,.022*h,INK)
def stop_case(m,p,a,z,airport):
 h=z+1.476
 for k in range(4):
  t=m.wall(p,xyplus(p,a+k*pi/2,1))
  t.windowframe(0,h-.46,.373,.921,.031,.141,.18,IRON)
  t.windowframe(0,h-.427,.323,.853,.012,.139,.163,STEEL)
  panel_content(t,h,.148,airport,k)
  t.block(-.148,.148,h-.417,h+.417,.169,.173,'window')
  for u in [-.168,.168]:
   for v in [-.431,.402]:disc(t,u,h+v,.188,.007,STEEL,.01,6)
 t=m.wall(p,xyplus(p,a,1))
 t.block(-.185,.185,h-.461,h-.452,-.181,.182,IRON)
 t.block(-.19,.19,h+.455,h+.485,-.184,.184,IRON)
 t.block(-.184,.184,h+.484,h+.495,-.175,.175,STEEL)
def stance(out,path,idx,p,a,airport):
 x,y=p;z=walk(*p)
 h=z+(3.592 if airport else 3.648)
 with out.begin(path,idx+'  ·  flag and post',.0014)as m:
  f=m.wall(p,xyplus(p,a,1))
  tube(m,p,z,h-z,.047,IRON,.152,15)
  m.cyl(p,h-.043,h-.036,.051,AL,15)
  m.ball((*p,h+.014),.048,LEAD,13,7,rz=.037)
  for u in [h-.056,h-(.585 if airport else .858),z+2.096,z+2.24]:
   m.cyl(p,u-.014,u+.014,.051,AL,16)
   f.block(-.014,.106,u-.012,u+.012,-.012,.015,STEEL)
   for s in [-1,1]:disc(f.sub(0,s),s*.067,u,.02,.008,AL,.006,6)
  flag(f,h,airport)
  decal(f,0,z+.818,.047,.05,.086,-.191,'bridge_patchgrey',rng('Bridge WA',idx),True)
 with out.begin(path,idx+'  ·  four-sided timetable case')as j:stop_case(j,p,a,z,airport)
def retractable(out,path):
 with out.begin(path,'WA  ·  retractable queuing belts')as m:
  R=rng('Waverley belts')
  locs=[(8.886,111.791),(8.868,113.995),(8.887,116.196),(8.884,118.308),(8.862,120.583),(8.84,122.725)]
  heights=[walk(*p)+R.uniform(.914,.963)for p in locs]
  for p,z in zip(locs,heights):
   v=walk(*p)
   m.lathe(p,[(v-.019,.154),(v+.009,.16),(v+.023,.151),(v+.033,.085),(v+.035,.038),(v+.056,.032)],AL,15)
   m.cyl(p,v+.049,z,.024,AL,12)
   m.cyl(p,z-.082,z+.031,.037,'bridge_tread',13)
   m.cyl(p,z+.03,z+.039,.037,STEEL,11)
   m.ball((*p,z+.041),.029,AL,10,5,rz=.006)
  # The textile straps sag between unequal posts, with a slight half twist.
  for i,(a,b) in enumerate(zip(locs,locs[1:])):
   if i==2:continue
   rows=[]
   f=m.wall(a,b)
   sag=R.uniform(.052,.141)
   for u in seq(.01,.99,11):
    v=heights[i]*(1-u)+heights[i+1]*u-4*sag*u*(1-u)-.017
    shift=.005*sin(u*tau)
    d=.009*sin(u*pi)
    rows.append([f.pos(f.L*u,q+shift+t*d,v+t*.024)for q,t in [(-.002,-1),(-.002,1),(.002,1),(.002,-1)]])
   m.shell(rows,'bridge_tread')
def shelter(out,path):
 # Rear wall follows the fall of the footway. OSM indicates no seating here.
 p=(12.094,20.684);angle=-pi/2+.014
 z=walk(*p)
 with out.begin(path,'WT  ·  curved waiting shelter',.0024)as m:
  f=m.wall(p,xyplus(p,angle,1))
  for u in [-1.651,-.531,.531,1.651]:
   v=walk(*f.at(u))
   f.block(u-.042,u+.042,v-.08,z+2.331,-.067,.071,'bridge_gardens')
   f.block(u-.052,u+.052,v-.068,v+.217,-.083,.089,IRON)
   for d in [-.116,.116]:
    f.block(u-.041,u+.041,v-.021,v+.022,d-.055,d+.055,STEEL)
    m.cyl(f.at(u,d),v+.011,v+.033,.013,LEAD,6)
   f.rod((u,0,z+2.011),(u,.322,z+2.417),.023,IRON,8)
   for u1 in [-.031,.031]:
    disc(f,u+u1,z+2.089,.08,.009,AL,.009,6)
  for l,r in [(-1.651,-.531),(-.531,.531),(.531,1.651)]:
   for h in [.239,.974,2.184]:f.block(l,r,z+h-.026,z+h+.026,-.038,.039,'bridge_gardens')
   f.block(l+.033,r-.032,z+.263,z+2.187,-.007,.003,'window')
   for u in seq(l+.086,r-.086,10):
    disc(f,u,z+1.269,.006,.016,WHITE,.007,7)
  # Narrow side screens, restrained frames, adjustable foot pads.
  for s in [-1,1]:
   u=s*1.651
   t=m.wall(f.at(u),f.at(u,.984))
   v=walk(*t.at(.838))
   t.block(.818,.879,v-.08,z+2.335,-.036,.036,'bridge_gardens')
   for h in [.251,.966,2.184]:t.block(0,.842,z+h-.024,z+h+.023,-.027,.027,'bridge_gardens')
   t.block(.014,.854,z+.258,z+2.173,-.005,.006,'window')
   for u1 in seq(.114,.729,7):disc(t,u1,z+1.269,.012,.017,WHITE,.006,8)
  profile=arc(.492,z+2.323,.761,16,.06,pi-.06,rz=.19)
  for u in [-1.662,-.53,.531,1.662]:
   m.pipe([f.pos(u,d,v)for d,v in profile],.035,'bridge_gardens',9)
  for d in [-.264,1.249]:
   f.block(-1.771,1.771,z+2.229,z+2.377,d-.043,d+.043,'bridge_gardens')
   f.block(-1.771,1.771,z+2.241,z+2.269,d-.052,d+.052,LEAD)
   f.block(-1.771,1.771,z+2.335,z+2.346,d-.047,d+.047,'bridge_gold')
  for l,r in [(-1.738,-.533),(-.533,.533),(.533,1.738)]:
   f.section(l,r,[(d,v+.022)for d,v in profile]+[(d,v+.039)for d,v in reversed(profile)],'canopy')
  line(f,'WAVERLEY BRIDGE',0,z+2.302,1.301,1.643,.069,'bridge_paint','roman',tracking=1.2)
  for u in [-1.389,1.389]:disc(f,u,z+2.304,1.305,.039,'bridge_gold',.018,14)
  f.block(-.444,.444,z+.633,z+1.907,-.042,.076,'bridge_gardens')
  f.windowframe(0,z+.649,.866,1.242,.027,.051,.114,STEEL)
  shelter_map(f,0,z+1.268,.084,.795,1.178)
  f.block(-.393,.393,z+.688,z+1.851,.101,.105,'window')
  # Short rail for leaning beneath the glazed rear panel.
  for l,r in [(-1.632,-.563),(.562,1.624)]:
   f.rod((l,.152,z+.932),(r,.152,z+.932),.037,LEAD,10)
   for j in [l+.041,r-.039]:f.rod((j,.041,z+.926),(j,.174,z+.926),.029,STEEL,8)
def main(out,root):
 path=out.group(root+' / Bus stances','Interpretation of the pre-restriction Airlink and sightseeing berths. Signs modelled in relief, including both directions of each flag.')
 stance(out,path,'WA · Airlink',(7.285,110.389),-.019,True)
 stance(out,path,'WT · Tours',(9.263,18.131),-.012,False)
 retractable(out,path)
 shelter(out,path)
