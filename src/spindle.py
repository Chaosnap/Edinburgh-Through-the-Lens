"""No 9, with two corbelled gables, painted shop joinery and a record window."""
from lowerodd import *
def print_art(g,l,r,z,h,d,R,kind=1):
 w=r-l;c=(l+r)*.5
 ink,paper=R.choice([('pub_dark','pub_cream'),('pub_ivory','pub_sea'),('pub_coal','pub_moss'),('pub_ticket','pub_rose'),('pub_yellow','pub_charcoal'),('pub_ink','pub_ivory'),('pub_yellow','pub_claret'),('signwhite','pub_navy')])
 g.block(l,r,z,h,d-.012,d,paper)
 if kind==1:
  title=R.choice(['NORTH','SUB CITY','GROOVE','AFTER DARK','BEAT','FRESH','DEEP','BASS','SOUL','FUNK','JAZZ'])
  g.sign(title,c,d+.007,h-(h-z)*.149,w*.868,.112*w,ink,font='sans',extrude=.0014)
 else:title='VA'
 Y=z+(h-z)*.476
 for i in range(3):
  g.tube(arc(c,Y,(.154+.052*i)*w,18,0,tau)[:-1],d+.005,.0073*w,ink,4,closed=True)
 g.rod((c,d,Y),(c,d+.009,Y),w*.084,ink,13)
 for i in range(3):
  k=R.uniform(.393,.811)
  g.block(c-w*k*.5,c+w*k*.5,z+(.113+.024*i)*w,z+(.118+.024*i)*w,d,d+.006,ink)
def vinyl(g,x,d,z,r,ma,detail=1):
 g.rod((x,d-.021,z),(x,d,z),r,'pub_dark',34)
 if detail:
  for i in [.539,.698,.736,.92]:g.tube(arc(x,z,r*i,28,0,tau)[:-1],d+.003,.002,'graphite',4,closed=True)
 g.rod((x,d,z),(x,d+.006,z),r*.357,ma,20)
 g.rod((x,d+.006,z),(x,d+.009,z),r*.046,'pub_dark',7)
def showroom(f,j,z):
 L=f.L;R=rng('solushn')
 a=f.swap(j)
 shell(a,.169,L-.267,z,68.378,3.979,'pub_dark','pub_stain','pub_dove')
 # Two aisles facing a wall of record racks. The store signs and gig bills
 # are cut and printed shapes to retain legibility in oblique views.
 g=a.sub(0,L,-3.825)
 for v in range(5):
  y=z+.452+v*.417
  g.block(.196,L-.263,y-.049,y,-.062,.424,'pub_elm')
  for i in range(13):
   u=.264+i*.349
   if (v*13+i)%7:print_art(g,u,u+.331,y,y+.327,R.uniform(.181,.257),R,0)
   else:vinyl(g,u+.163,.267,y+.17,.164,'pub_yellow',0)
 for u in [.895,1.516,L-1.208,L-1.856]:
  a.block(u-.244,u+.248,z,z+.934,-3.163,-.802,'pub_elm')
  for i in range(6):
   d=-3.02+.361*i
   a.block(u-.222,u+.231,z+.749,z+1.137,d-.016,d+.016,'pub_tavern')
   print_art(a,u-.199,u+.201,z+.917,z+1.268,d+.036,R,0)
  a.m.out.light(a.m.path,'Record bin',a.pos(u,-2.447,67.264),[.834,.903,1],29,.33)
 for u in [.963,2.465,4.222]:
  a.block(u-.047,u+.047,68.265,68.421,-3.672,-.396,'rail')
  a.block(u-.038,u+.038,68.222,68.268,-3.568,-.524,'pearl')
def vinyl_shop(f,m):
 L=f.L;x=L*.5
 z=64.843;H=68.447
 f.block(.016,L-.02,68.122,H,-.145,.097,'pub_azure')
 mould(f,.172,L-.173,68.041,.84,'pub_azure',.098)
 for u in [.162,1.991,L-1.968,L-.162]:
  f.block(u-.151,u+.15,64.16,H-.088,-.271,.141,'pub_azure',1.093,.096)
  f.block(u-.169,u+.168,64.086,z+.191,-.291,.178,'pub_azure',.984,.073)
  f.block(u-.123,u+.122,z+.237,H-.423,.135,.158,'azure',.947,.124)
 R=rng('Scottish beats')
 for i,(l,r)in enumerate([(.287,1.889),(L-1.869,L-.287)]):
  u=(l+r)/2
  display(f,l,r,z+.019,H-.341,'pub_azure',1,.773,.485,0)
  f.block(l-.047,r+.047,z+.146,z+.231,.042,.138,'pub_azure')
  f.block(l-.057,r+.062,z+.429,z+.492,.066,.165,'pub_azure')
  f.sign('UNDERGROUND',u,-.071,H-.819,.601,.049,'signwhite',font='sans',extrude=.003,tracking=1.338)
  f.sign('S O L U ’ S H N',u,-.072,H-.932,.723,.074,'signwhite',font='sans',extrude=.003)
  f.rod((u,-.1,H-.638),(u,-.075,H-.638),.126,'pub_cream',26)
  f.rod((u,-.074,H-.638),(u,-.069,H-.638),.08,'pub_ink',21)
  f.rod((u,-.069,H-.638),(u,-.065,H-.638),.039,'signwhite',18)
  f.sign('SPECIALISTS   IN   HIP HOP HOUSE'if not i else 'LATIN   AFRO   BROKEN   BEATS   JAZZ',u,-.079,67.183,1.409,.077,'pub_cream',font='narrow',extrude=.003)
  f.block(l+.068,r-.062,65.401,67.099,-.578,-.556,'pub_ink')
  for k in range(3):
   a=l+.108+.46*k
   for id,v in enumerate([65.493,66.016,66.539]):
    if R.random()<.274:vinyl(f,a+.191,-.379,v+.236,.211,R.choice(['pub_crimson','pub_azure','pub_dove']))
    else:print_art(f,a,a+.389,v,v+.437,-.287,R,1)
  for v in seq(z+.674,z+1.891,9):
   k=.104*R.random()
   f.block(l+.025,l+.098+k,v,v+.073,-.166,-.135,R.choice(['paper','pub_rose','pub_teal','pub_fir','pub_yellow']))
  for zz in [65.982,66.754]:
   f.m.out.light(f.m.path,'Sleeves',f.pos(u,-.171,zz),[.761,.876,1],3.42,.039,f.pos(u,-.461,zz-.151),(1.105,.415))
 # Deep doorway with white jambs and a glazed blue interior leaf.
 for s in [-1,1]:
  u=x+s*.565
  f.block(u-.051,u+.057,z-.25,H-.239,-1.193,.092,'pub_oat')
  f.block(u-.072,u+.074,z-.331,H-.118,-.17,.125,'pub_azure')
 f.block(x-.541,x+.532,z-.721,z,-1.346,.124,'step')
 f.block(x-.533,x+.531,z+.031,z+.155,-1.377,-.441,'pub_dove')
 f.block(x-.548,x+.553,67.332,H-.304,-1.278,.009,'pub_azure')
 f.block(x-.537,x+.537,67.369,H-.32,-.391,.029,'pub_charcoal')
 tradedoor(f.sub(0,L,-.974),x,z+.162,1.089,67.332,'pub_ink',1,'','sans',False,False)
 f.tube(arc(x,67.751,.168,33,0,tau)[:-1],.044,.008,'pub_cream',6,closed=True)
 f.sign('9',x,.046,67.756,.107,.17,'pub_ticket',font='sans')
 showroom(f,m,z)
 return [box(.117,z-.492,L-.118,H-.151)]

def pressings(out):
 path=out.group('04 / Cockburn Street / 9 · Underground Solu’shn','Twin crowsteps on a corbelled string, bipartite first-floor light, deep blue recessed door.',HES='LB28571',OSM='289919560')
 with out.begin(path,'Paired gables  ·  joints and roll margins')as m,out.begin(path,'Cobalt  ·  painted shop and returns',.0046)as j,out.begin(path,'Vinyl bins, gig flyers and sleeves')as inn,out.begin(path,'Gablets and stepping corbels')as r:
  f=m.wall(C,D);g=f.swap(j);t=f.swap(r);L=f.L
  holes=vinyl_shop(g,inn)
  # Bipartite window is visible immediately above the record shop.
  x=L*.482
  p=Light(x,69.379,2.327,2.112,2,2,'sash','roll',trim='dress')
  holes.append(p.poly());sash(g,p,1)
  for u in [x-.608,x+.615]:
   g.block(u-.476,u+.47,69.146,69.304,-.09,.161,'pale',.899)
  g.block(x-.088,x+.086,69.326,71.554,-.233,.093,'dress')
  for u in [x-.073,x+.073]:g.rod((u,.111,69.392),(u,.111,71.431),.024,'dressdark',7)
  for u in [.09,L-.151]:g.block(u-.15,u+.15,67.727,68.811,-.044,.123,'pub_azure')
  for u in [.131,L-.153]:castpipe(g,u,68.561,76.402,.112,.052,'rail',0,2)
  mould(t,-.016,L+.077,68.398,.771,'dressdark',.093)
  cable(t,68.551,68.603,.274,2)
  g.rod((.11,.156,67.981),(.11,.165,68.595),.047,'pub_azure')
  # Angled sign plate above the blue part of the drain.
  g.block(L-.713,L-.23,68.471,68.693,-.138,.186,'railblack')
  g.sign('9   COCKBURN ST',L-.476,.192,68.582,.415,.057,'pub_ticket',font='sans',extrude=.002)
  for i in range(12):
   u=(i+.5)*L/12
   z=71.547
   for k in range(3):
    t.block(u-.122-.018*k,u+.122+.018*k,z+.112*k,z+.111*(k+1),-.217,.111+.083*k,'dressdark',.882+.077*sin(i*2.27+k),.171)
  mould(t,-.096,L+.082,71.878,.887,'dressdark',.216,'string')
  coursing(f,61.482,71.972,holes,'stone','sneck',1.099,baseZ=64.788,sills=[68.396,69.237,71.768],pipes=[.141,L-.147],exposure=1.226,rich=2)
  # The two small upper-storey windows share a proud, shallowly overhanging wall.
  a=f.sub(-.034,L+.029,.213);b=a.swap(j);q=a.swap(r)
  wins=[]
  for i,x in enumerate([L*.259,L*.764]):
   v=Light(x,72.739,1.082,2.058,2,1,'sash','roll',trim='dressdark',lit=.051)
   sash(b,v,1);wins.append(v.poly())
   # Paired, thin finialled crowsteps with a real return into the pitch.
   top=79.633 if i==0 else 79.697
   gable(q,x,75.559,L*.507,top,4.846,'crow',Light(x,75.945,.934,1.49,2,1,'sash','slim',trim='dressdark'),'stone','tiles',1,True)
   for side in [-1,1]:
    u=x+(L*.238)*side
    q.block(u-.138,u+.136,75.291,75.884,-.347,.149,'dressdark',.862,.155)
    q.beam((u,75.331),(u-.153*side,75.798),-.39,.187,.146,'dress')
  coursing(a,71.921,75.579,wins,'stug','sneck',1.121,baseZ=69.369,sills=[72.486,75.431],exposure=1.286,rich=1)
  b.block(-.026,a.L+.04,71.922,72.049,-.321,.121,'dress')
  # Rendered cheeks wrap around the projection.
  for u in [.051,a.L-.066]:q.block(u-.057,u+.067,72.01,75.844,-.441,.057,'dressdark')
  body=Polygon([C,D,R3,R2]);m.solid(body,71.807,71.98,'blackroom')
  servants(m,j,r,[R3,R2],[60.327,64.974,68.864,72.667],75.671,'rubble')
  for a0,a1 in [(R2,C),(D,R3)]:
   q=m.wall(a0,a1);q.block(0,q.L,57.566,75.635,-.136,-.016,'ashlar')
  cuts=unary_union([recess(f,x,1.366,1.716)for x in [L*.259,L*.764]])
  pitched(r,body,75.551,4.301,C,D,.035,'tiles','rubble',.841,1,.079,notches=cuts)
  stack(t,.364,-5.124,78.805,81.228,1.267,.738,4,'smoke')
  # A timber pavement bin is kept against the window and off the clear walk.
  h=grade(*g.at(.786,.496))+.154
  g.block(.216,1.547,h,h+.324,.241,.741,'pub_sienna')
  for u in seq(.299,1.445,13):
   g.block(u-.044,u+.041,h+.132,h+.391,.346,.639,'pub_port'if int(u*100)%2 else 'pub_dark')
  board(g,.888,.761,h+.034,1.036,.263,[('VINYL     £5',1.5,'ivory','sans')],'pub_ink','pub_blackboard','pub_ticket',.1)
