"""Former Royal Exchange, outer wings, court and seven groin-vaulted openings."""
from morham import *
from streets import grade
def verge(f,h=105.31,ma='dressdark',d=.0,detail=1):
 mould(f,-.133,f.L+.116,h-.286,1.32,ma,d,'cornice')
 if detail:tooth(f,-.01,f.L+.02,h-.225,round(f.L/.221),ma,.318,.212,d)
 f.block(-.182,f.L+.172,h+.32,h+.881,d-.325,d+.158,ma,.885,.251)
 f.block(-.207,f.L+.198,h+.824,h+.977,d-.413,d+.284,'coping',.887,.196)
def terrace(out):
 path=out.group('07 / City Chambers / 16 · lower terrace','The boundary wall retains a second level above the shops and gives a basement entry from the street.',OSM='70870588')
 plan=[(-64.009,241.819),(-55.426,240.98),(-47.219,240.117),(-43.712,239.765),(-39.122,239.011),(-30.614,237.188),(-30.445,239.493),(-29.758,250.031),(-63.735,251.416)]
 with out.begin(path,'Terrace  ·  vermiculated stone and arch')as m,out.begin(path,'Terrace  ·  opening, grilles and roof guard')as j:
  P=Polygon(plan)
  m.solid(P,70.721,71.128,'mass',top='courtyard')
  G=[(plan[0],plan[2]),(plan[2],plan[3]),(plan[3],plan[5]),(plan[5],plan[6]),(plan[8],plan[0])]
  for k,(a,b) in enumerate(G):
   f=m.wall(a,b);t=f.swap(j);L=f.L;holes=[]
   if k==1:
    x=L/2;z=grade(*f.at(x,.35))+.273
    u=2.464;h=2.513;rise=.946
    holes.append(Polygon(arcwindow(x,z-.185,u,z+h,rise)))
    arch_trim(t,x,z,u,h,rise,'dress',.412)
    door(t,x,z,u,h,'greenwood',2,0,None,.146)
    t.face(arcwindow(x,z+h-.086,u,z+h,rise),-.179,'glass')
    for v in seq(.15,pi-.15,8):t.rod((x,-.137,z+h),(x+u*.5*cos(v),-.137,z+h+rise*sin(v)),.018,'sash',8)
    f.block(-.208,L+.201,70.383,71.302,-.231,.151,'stone',.93,.288)
    arms(t,x,69.997,.299,.739,'dressdark')
    for sign in [-1,1]:lamp(t,x+1.621*sign,z+2.393,.702,scale=.692,power=16)
   elif k in (0,2):
    n=5 if k==0 else 4
    for x in seq(1.992,L-1.824,n-1):
     slope=grade(*f.at(x,.319))
     z=max(68.451,slope+.891)
     v=Light(x,z,1.454,70.195-z,2,1,'olive','slim',.157,'dressdark',lit=.03)
     holes.append(v.poly());sash(t,v,1)
     for u in seq(x-.646,x+.646,9):
      f.block(u-.019,u+.019,z,70.13,-.029,.036,'iron')
     for h in [z+.131,70.002]:f.block(x-.76,x+.76,h,h+.043,-.027,.051,'iron')
    base=lambda y:grade(*f.at(y,.511))+.182
    for x in [.211,L-.183]:
     castpipe(t,x,base(x),71.465,.204,.074,detail=2)
    if not k:streetname(t,L-2.315,68.029,'COCKBURN STREET',1.875)
   coursing(f,64.439,70.846,holes,'grey','ashlar',.832,baseZ=grade(*f.at(L*.5,.122)),sills=[70.587],pipes=[.211,L-.183],exposure=1.311,rich=1)
   mould(t,-.073,L+.068,70.59,.879,'dressdark',.041,'cornice')
   t.band(71.047,.166,.292,'coping',-.084,L+.078,-.313)
   for x in seq(.137,L-.13,max(1,round(L/3.226))):
    t.block(x-.143,x+.144,71.181,71.951,-.23,.081,'dressdark',.914,.162)
    t.block(x-.183,x+.184,71.921,72.03,-.27,.119,'coping')
   railing(t.sub(0,L,-.066),71.198,.789,'rail',0,.163)
def principal(f,t,j,iron):
 # North wall seen rising across the curve of Cockburn Street.
 L=f.L;xs=seq(1.539,L-1.588,11);holes=[]
 v0=71.149
 for i,x in enumerate(xs):
  for k,(z,h) in enumerate([(72.168,1.879),(75.682,1.76),(79.049,2.078),(82.521,2.131),(86.467,2.414),(90.645,2.373),(94.837,2.518),(99.179,2.511),(103.442,1.586)]):
   if k<3 and i%4==1:continue
   w=1.217 if k not in (0,1) else 1.072
   style='slim' if k!=6 else 'gibbs'
   if k==7:style='classic'
   win=Light(x,z,w,h,3 if k>2 else 2,1,'sash',style,trim='dressdark')
   sash(j,win,0 if k>1 else 1)
   holes.append(win.poly())
   if i in (0,1,5,6):
    for a in [x-.97,x+.97]:t.block(a-.085,a+.085,z-.4,z+h+.4,-.006,.107,'dressdark',.886,.174)
 for x in [1.454,14.12,L-1.691]:
  if min(abs(u-x)for u in xs)<1.23:continue
  door(t,x,v0+.114,1.393,2.846,'ink',2,.621,'dressdark')
  holes.append(box(x-.695,v0,x+.695,v0+2.953))
 for z,s in [(74.846,.663),(81.862,.768),(89.89,.866),(94.292,1.079),(98.417,.884),(102.914,.826)]:
  mould(t,-.08,L+.092,z,s,'dressdark')
 for x in [.256,L*.225,L*.5,L*.784,L-.364]:
  castpipe(iron,x,v0+.11,105.733,.154,.069,detail=1)
 coursing(f,68.762,105.879,holes,'smoke','ashlar',1.067,baseZ=71.122,sills=[74.89,82.08,90.124,94.461,98.629,103.12,105.33],pipes=[.256,L*.225,L*.5,L*.784,L-.364],exposure=1.036,rich=0)
 verge(t,105.365)
def east_of_stairs(f,t,j,iron):
 L=f.L;holes=[];pipes=[1.857,L-.641];ground=lambda x:grade(*f.at(x,.6))
 for i,x in enumerate(seq(1.193,L-1.367,8)):
  for k,(z,h) in enumerate([(75.86,1.877),(79.44,1.992),(82.863,2.171),(86.483,2.401),(90.724,2.346),(94.832,2.427),(99.346,2.521),(103.567,1.356)]):
   if z<ground(x)+.545 or i==4 and k<6:continue
   p=Light(x,z,1.243,h,3,1,'sash','tab' if k==2 else 'gibbs' if k==4 else 'slim',trim='dressdark')
   holes.append(p.poly());sash(j,p,1 if k<4 else 0)
 for x in pipes:castpipe(iron,x,ground(x)+.112,105.881,.197,.078,detail=2)
 x=L*.5-.09
 z=ground(x)+.276
 holes.append(box(x-.795,z-.126,x+.795,z+3.165))
 door(t,x,z,1.592,3.165,'navy',2,.591,'dressdark')
 for v in [-1,1]:
  lamp(iron,x+v*1.171,z+2.614,.88,scale=.767,power=18)
  t.block(x+1.348*v-.161,x+1.348*v+.166,z+1.127,z+1.649,.024,.126,'brass')
 for z in [78.727,82.285,89.73,94.135,98.729,103.015]:
  mould(t,0,L,z,.966,'dressdark')
 coursing(f,70.681,105.849,holes,'stone','ashlar',.953,baseZ=79.783,sills=[78.93,82.492,94.341,98.935,103.219,105.292],pipes=pipes,exposure=1.197,rich=1)
 verge(t,105.186)

def arcade(f,t,j,screen=True,depth=6.166):
 # Seven masonry throats with transverse vaulting on the Royal Mile side.
 L=f.L;x=L/2;top=91.133 if screen else 91.615
 spring=top-(1.741 if screen else 1.912)
 base=84.419
 counts=np.array([.726,2.7,1.001,3.182,1.111,2.646,.863,2.667,.861,2.646,1.112,3.182,1.,2.7,.726])
 stops=np.r_[0,np.cumsum(counts*L/counts.sum())]
 openings=[];centres=[];piers=[]
 for i in range(7):
  l,r=stops[1+2*i:3+2*i];u=(l+r)/2;w=r-l;R=w*.5;centres.append(u)
  p=arcwindow(u,base-.054,w,spring,R,24)
  openings.append(Polygon(p));piers.append((stops[2*i],l))
  zz=grade(*f.at(u,-depth*.5))+.137
  # Gates read as real traversable passages throughout their depth.
  for g in ([t,Wall(t.m,t.at(2*u,-depth),t.at(2*u-L,-depth))] if screen else [t]):
   # Rear wall tangent is reversed, keeping u in each local system.
   arch_trim(g,u,zz-.041,w,spring-zz+.041,R,'dressdark' if not screen else 'dress',.313)
   pnts=arc(u,spring,R+.035,17)
   a=top+.161
   topcurve=[]
   for k,(a1,b) in enumerate(pnts):
    dx=(a1-u)
    topcurve.append((u+dx*1.2,b+.251+.16*sin(pi*k/17)))
   voussoirs(g,pnts,topcurve,'dressdark',.087,-.164,.92,.155)
   if i in [1,5]:
    carved_roundel(g,u,.222,spring+R+.169,.156,'gothic',8)
  # Plinth blocks, impost mouldings and order at the mouth.
  for sign,y in [(-1,l),(1,r)]:
   d=.18
   if not screen or i in (0,1,2,5,6):
    t.block(y-.176,y+.176,zz-.36,zz+.229,-depth,.09,'grime')
    t.block(y-.215,y+.215,zz+.189,zz+.318,-depth,.188,'coping')
   f.block(y-.088,y+.089,base,spring,-depth+.311,-.291,'dressdark',.822,.207)
   for q in [zz+.56,spring-.143]:
    t.block(y-.142,y+.142,q,q+.153,-depth+.212,-.197,'dress',.847,.225)
  # Crown of each vault: intersection of two pitched semicircular barrels.
  # Three wall planes close its sides and the soffit has an actual intrados.
  sides=22;A=seq(pi,0,sides)
  m0=7 if screen else 4
  us=seq(.21,depth-.19,m0)
  start=len(f.m.v)
  for s in us:
   for theta in A:
    y=u+R*cos(theta);z=spring+R*sin(theta)
    if screen:
     ylat=abs((s-depth*.5)/(depth*.427))
     z=max(z,spring+R*sqrt(max(0,1-ylat**2)))
    f.m.v.append(f.pos(y,-s,z))
  for k in range(m0):
   for a in range(sides):
    q=start+k*(sides+1)+a
    f.m.indices((q,q+sides+1,q+sides+2,q+1),'dressdark',.839 if (a//3)%2 else .774,.145)
  if screen:
   for s in [.529,depth-.425]:
    for l1,r1 in zip(A,A[1:]):
     p=f.pos(u+R*cos(l1),-s,spring+R*sin(l1));q=f.pos(u+R*cos(r1),-s,spring+R*sin(r1))
     f.m.rod(p,q,.044,'dressdark',6,.961,.164)
   if i in [1,3,5]:
    j.m.cyl(f.at(u,-depth*.482),top-.517,top-.063,.033,'iron',8)
    j.m.lathe(f.at(u,-depth*.482),[(top-.993,.183),(top-.545,.25)],'lampglow',6)
    j.m.cyl(f.at(u,-depth*.482),top-.548,top-.463,.312,'iron',6,r2=.035)
    j.m.cyl(f.at(u,-depth*.482),top-1.099,top-.979,.095,'iron',6,r2=.212)
    j.m.out.light(j.m.path,'Arcade lighting',f.pos(u,-depth*.482,top-1.21),[1.,.61,.261],37,.286)
  else:
   back=f.sub(0,L,-depth)
   back.face(arcwindow(u,zz-.233,w+.11,spring,R+.069),-.265,'ashlar')
   if i in (1,3,5):
    door(back,u,zz+.284,w-.833,spring-zz-.34,'mahogany',2,.451,'dressdark',.148)
    back.face(arcwindow(u,spring-.097,w-.528,spring,R-.196),-.134,'glass')
    for a in seq(0,pi,9):
     back.rod((u,-.083,spring),(u+(R-.298)*cos(a),-.083,spring+(R-.192)*sin(a)),.017,'ivory',7)
   else:
    win=Light(u,zz+.583,w-.593,spring-zz+.393,2,1,'sash','slim',.935)
    sash(back.sub(0,L,.083),win,1)
   j.m.out.light(j.m.path,'Loggia glow',f.pos(u,-depth*.523,spring+.085),[1,.706,.416],18,.271)
 piers.append((stops[-2],stops[-1]))
 dressed_band(f,base,top+.291,openings,'dress' if screen else 'dressdark',.376,tone=.955)
 if screen:
  back=Wall(f.m,f.at(L,-depth),f.at(0,-depth))
  dressed_band(back,base,top+.291,openings,'dressdark',.388)
 for i,(l,r) in enumerate(piers):
  d=-depth-.021 if screen else -depth-.146
  f.block(l,r,base,spring+.041,d+.344,-.314,'dressdark',.916,.149)
  for k in range(11):
   z=84.621+(spring-84.621)*k/11
   f.block(l-.016,r+.016,z,z+(spring-84.621)/11-.014,d+.297,-.287,'dressdark',.784+.093*cos(i*3.83+k*17.11),.175)
  for y in [spring-.41,spring-.139]:
   t.block(l-.105,r+.105,y,y+.158,d-.064,.217,'dress',.874,.143)
  if i in (2,5):
   t.block(l-.086,r+.092,base,top+.271,.015,.121,'dressdark',1.043,.181)
   for k in range(13):
    y=base+(top+.256-base)*k/13;t.block(l-.107,r+.111,y+.006,y+(top+.256-base)/13-.01,.034,.196,'dress',.9,.125)
   mould(t,l-.255,r+.258,top+.071,1.103,'dressdark',.172,'cornice')
   mould(t,l-.205,r+.196,spring-.142,.89,'dress',.123,'string')
   z=grade(*f.at((l+r)/2,.5))+.163
   t.block(l-.13,r+.113,z-.621,z+.381,-.128,.26,'grime',.89,.144)
 # Returns at both short ends
 for u in [0,L]:
  f.block(u-.113,u+.116,base,top+.354,-depth-.214,.172,'ashlar',.83,.165)
 mould(t,-.159,L+.172,top+.118,1.042,'dressdark',.103,'cornice')
 t.block(-.252,L+.222,top+.41,top+.825,-depth-.41,.359,'coping',.87,.174)
 t.block(-.336,L+.356,top+.792,top+.941,-depth-.469,.467,'dress',.891,.221)
 if screen:
  xs=[.388,(piers[1][0]+piers[1][1])*.5,(piers[2][0]+piers[2][1])*.5,x-1.682,x+1.682,(piers[5][0]+piers[5][1])*.5,(piers[6][0]+piers[6][1])*.5,L-.388]
  balustrade(t,0,L,top+.914,xs,accents=[xs[1],xs[2],xs[5],xs[6]],h=.877)
  t.block(x-1.723,x+1.723,top+.837,top+1.71,-.613,.312,'grime',.818,.319)
  t.block(x-1.876,x+1.876,top+1.647,top+1.811,-.76,.381,'dressdark',.843,.211)
  for u in [x-1.98,x+1.98]:
   scroll(t,u,top+1.343,.294,.313,'grime')
  arms(t,x,top+1.804,.046,1.335,'dressdark')
  t.sign('1903',x,.324,top+1.31,.664,.214,'dress',font='carved',extrude=.017)
  back=Wall(t.m,t.at(L,-depth),t.at(0,-depth))
  balustrade(back,0,L,top+.927,xs,h=.831)
  # Stone of Remembrance: fitted slab and projecting, battered base below the centre.
  mid=grade(*f.at(x,.296))+.137
  for i,(w,d,y,h) in enumerate([(4.626,2.116,-.421,.556),(4.009,1.592,.117,.143),(3.56,1.272,.22,.162),(3.224,.932,.33,.881)]):
   t.block(x-w/2,x+w/2,mid+y,mid+y+h,-d*.5+.302,d*.5+.302,'grey' if i==3 else 'step',1.141,.054)
  t.sign('THEIR  NAME  LIVETH  FOR  EVERMORE',x,.781,mid+.775,2.607,.089,'grime',font='carved',extrude=.006)
  for u in [centres[2],centres[4]]:
   railing(j.sub(u-1.446,u+1.446,.141),grade(*f.at(u,.166))+.154,.853,'rail',0,.138)
  pole=f.at(x-3.418,-2.869)
  j.m.cyl(pole,top+.871,top+6.135,.058,'sash',9,r2=.024)
  j.m.ball((*pole,top+6.157),.054,'brass',8,5)
  for i in range(20):
   a=i/20;b=(i+1)/20
   for k in range(11):
    y=k/11
    pts=[f.pos(x-3.418-1.823*u,-2.869+u*.31*sin(10*u+.618*v),top+5.918-v*1.045-.318*u-.221*sin(u*3.81)) for u,v in [(a,y),(b,y),(b,y+.091),(a,y+.091)]]
    j.m.face(pts,'crimson' if .078<y<.812 else 'gold')
 else:
  balustrade(t,0,L,top+.906,[(a+b)*.5 for a,b in piers],'dressdark',h=.837)

def court_front(f,t,j,iron,roof):
 L=f.L;x=L/2
 arcade(f,t,j,False,3.09)
 upper=f.sub(0,L,-2.816)
 for l in [0,L]:
  g=f.sub(l,l,.066,-3.036)
  g.block(0,g.L,91.817,105.828,-.238,.186,'ashlar',.841,.217)
  for z in [92.713,96.784,101.068]:mould(g,-.108,g.L+.122,z,1.074,'dressdark',.114)
  verge(g,103.918)
  f.block(l-.162,l+.16,91.991,105.648,-2.917,.398,'dressdark',.88,.177)
 xs=seq(1.773,L-1.838,6)
 holes=[]
 for k,(z,h) in enumerate([(93.077,2.728),(97.403,2.738),(101.723,1.939)]):
  for i,u in enumerate(xs):
   if 2<=i<=4 and k==2:continue
   v=Light(u,z,1.396,h,2 if k==0 else 1,1,'sash','gibbs' if k==0 else 'classic' if k==1 else 'slab',trim='dressdark')
   holes.append(v.poly());sash(upper.swap(j),v,1)
   if k==0 and i==3:tympanum(upper.swap(t),u-1.19,u+1.19,z+h+.433,z+h+.945,'dressdark',.086,.328,'round',1)
   if k==1 and i in (0,6):
    for sign in [-1,1]:console(upper.swap(t),u+.796*sign,.055,z+h-.084,.256,.46,'dressdark')
 for i in [-1.5,-.5,.5,1.5]:
  u=x+i*(xs[2]-xs[1])
  order(upper.swap(t),u,92.347,9.12,.904,.311,'dressdark','corinthian',False,1)
  upper.swap(t).block(u-.617,u+.617,101.309,102.937,-.023,.613,'dressdark',.942,.164)
  mould(upper.swap(t),u-.674,u+.684,102.421,1.131,'dressdark',.434,'cornice')
 for u in xs[2:5]:
  upper.swap(t).windowframe(u,101.417,1.438,.853,.111,-.099,.107,'dressdark')
  upper.swap(t).block(u-.624,u+.625,101.492,102.173,-.069,.036,'gothic')
 coursing(upper,91.852,104.364,holes,'stone','ashlar',.983,baseZ=86.349,sills=[92.823,96.762,101.44,103.837],pipes=[.271,L-.277],exposure=1.227,rich=0)
 for u in [.182,L-.269]:
  castpipe(upper.swap(iron),u,92.123,104.691,.192,.076,detail=1)
 for z in [92.713,96.784,101.068]:
  mould(upper.swap(t),0,L,z,.996,'dressdark')
 verge(upper.swap(t),103.918)
 g=upper.swap(t)
 a=x-5.963;b=x+5.965
 tympanum(g,a,b,102.984,105.942,'dressdark',.375,.823,'triangle',1)
 arms(g,x,103.637,.998,1.036,'dressdark',False)
 for sign in [-1,1]:
  for i in range(5):
   u=x+sign*(1.331+i*.623);s=1.-i*.142
   scroll(g,u,103.449+s*.237,.904,.411*s,'gothic',sign=sign)
   ivy(g,u,.886,103.482,.54*s,.947*s,'dressdark',sign)
 for u in [a,x,b]:urn(t.m,g.at(u,.354),105.95 if u==x else 103.457,1.065)
 for u in [xs[1],xs[5]]:
  lantern_post(iron.m,f.at(u,.511),85.834,2.11,.93,power=33)
def court_side(f,t,j,iron,flip=0):
 L=f.L;holes=[];xs=seq(1.89,L-1.876,8)
 for i,u in enumerate(xs):
  z=grade(*f.at(u,.32))+.261
  if i==2+4*flip:
   hh=89.278
   holes.append(Polygon(arcwindow(u,z-.059,2.029,hh,1.016)))
   arch_trim(t,u,z,2.032,hh-z,1.016,'dressdark',.387)
   door(j,u,z,2.022,hh-z,'mahogany',2,.345,'dressdark',.181)
   j.face(arcwindow(u,hh-.046,2.032,hh,1.016),-.174,'glass')
   for a in seq(.053,pi-.056,10):j.rod((u,-.092,hh),(u+cos(a),-.092,hh+sin(a)),.021,'sash',7)
   for sign in [-1,1]:lamp(iron,u+sign*1.331,z+2.61,.843,scale=.776,power=27)
  else:
   p=Light(u,z+.521,2.169,90.146-z-.521,1,3,'sash','slim',.991,'dressdark')
   holes.append(p.poly());sash(j,p,1)
   for i2 in range(4):
    v=89.316+.181*i2
    j.tube(arc(u,89.154,.231*i2+.184,17),-.118,.016,'sash',6)
  for k,(z,h) in enumerate([(93.04,2.746),(97.462,2.704),(101.837,2.103)]):
   p=Light(u,z,1.332,h,1 if k<2 else 2,1,'sash','gibbs' if k==0 else 'classic' if k==1 else 'slab',trim='dressdark',shade=.912)
   sash(j,p,1 if k<2 else 0);holes.append(p.poly())
 pipes=[.277,L-.27,(xs[3]+xs[4])/2]
 for x in pipes:castpipe(iron,x,grade(*f.at(x,.25))+.164,105.117,.199,.074)
 dressed_band(f,84.38,91.34,holes,'dressdark',.48,.0,1.032)
 coursing(f,91.34,104.747,holes,'stone','ashlar',.961,baseZ=85.84,sills=[91.41,92.733,97.24,101.49,104.388],pipes=pipes,exposure=1.174,rich=0)
 for z,sc,kind in [(91.085,1.342,'belt'),(92.661,1.08,'string'),(97.032,.896,'string'),(101.518,.714,'string')]:mould(t,-.03,L+.03,z,sc,'dressdark',0,kind)
 verge(t,104.382)
def street_return(f,t,j,iron,mode=1):
 L=f.L;xs=seq(1.412,L-1.412,2);x=xs[1];holes=[]
 z=grade(*f.at(x,.43))+.313
 for i,u in enumerate(xs):
  if i==1:
   if mode==0:
    w=2.202
    holes.append(Polygon(arcwindow(u,z-.041,w,z+2.76)))
    arch_trim(t,u,z,w,2.76,w*.5,'dress',.492)
    door(t,u,z,w,2.76,'mahogany',2,0,None,.147)
    t.face(arcwindow(u,z+2.732,w,z+2.76),-.148,'glass')
    for a in seq(.046,pi-.046,9):t.rod((u,-.113,z+2.76),(u+(w*.5-.04)*cos(a),-.113,z+2.76+(w*.5-.04)*sin(a)),.019,'sash',9)
   else:
    w=1.792
    holes.append(box(u-w*.5,z-.031,u+w*.5,z+3.166))
    door(t,u,z,w,3.166,'forest',2,.77,'dress',.142)
    tympanum(t,u-1.294,u+1.294,z+3.751,z+4.442,'dressdark',.137,.364,'round')
   for sign in [-1,1]:
    lamp(iron,u+sign*1.29,z+2.658,.791,scale=.809,power=18)
    banner(iron,u+sign*1.337,94.133,.178,2.858,.947,'saltire' if sign==1 else 'union')
  else:
   for b,h in [(z+.636,1.824),(z+3.351,1.324)]:
    p=Light(u,b,1.181,h,1,1,'sash','slab',trim='dressdark')
    holes.append(p.poly());sash(j,p,1)
  for k,(ht,h) in enumerate([(93.109,2.76),(97.852,2.534),(102.114,2.053)]):
   v=Light(u,ht,1.239,h,1 if k<2 else 3,1,'sash',['gibbs','classic','slab'][k],trim='dress')
   holes.append(v.poly());sash(j,v,1)
   if i==1 and k==0:tympanum(t,x-1.111,x+1.111,96.348,96.888,'dress',.182,.231)
 dressed_band(f,84.218,91.728,holes,'dress',.485)
 coursing(f,91.728,105.194,holes,'buff','ashlar',.976,baseZ=z,sills=[92.48,97.118,101.611,104.702],pipes=[.312,L-.378],exposure=.936,rich=0)
 for a,s,k in [(91.445,1.167,'belt'),(92.773,1.023,'string'),(97.327,.938,'string'),(101.581,.933,'string')]:
  mould(t,-.172,L+.156,a,s,'dressdark',.023,k)
 verge(t,104.886,'dress')
 castpipe(iron,L-.217,z-.21,105.18,.159,.075)

def exchange(out):
 path=out.group('07 / City Chambers / The Royal Exchange','John Adam and John Fergus’s courtyard, later wings and Edwardian screen. The arches are open solids with curved soffits.',HES='LB17597',OSM='−1013995')
 A=(-65.011,249.034);B=(-29.913,249.482);C=(-10.971,253.248);D=(-9.959,280.268);E=(-18.288,280.708);F=(-22.198,280.91);G=(-21.69,288.789);H=(-18.766,288.561)
 I=(-17.691,304.541);J=(-26.612,305.132);K=(-26.655,304.618);L=(-52.91,306.351);M=(-52.879,306.873);N=(-62.171,307.486);O=(-62.398,292.992);P=(-63.966,293.083);Q=(-64.882,270.679);R=(-63.11,270.574)
 t0=(-29.904,265.216);t1=(-55.641,266.927);t2=(-53.774,300.198);t3=(-27.198,298.424)
 with out.begin(path,'Royal Exchange  ·  ashlar shell')as m,out.begin(path,'Royal Exchange  ·  dressed stone & crest',.004)as t,out.begin(path,'Royal Exchange  ·  timber and glass',.003)as j,out.begin(path,'Royal Exchange  ·  cast-iron rainwater goods and lights')as r,out.begin(path,'Royal Exchange  ·  hips, returns and cans')as roof:
  def fs(a,b):return tuple(v.wall(a,b)for v in [m,t,j,r])
  principal(*fs(A,B))
  # The low north wing abuts two walls of the earlier, taller roof, and
  # has its own narrow lead apron turning in against the chimney-breasts.
  for a0,b0 in [(B,(-29.757,254.54)),((-29.757,254.54),C)]:
   r0=m.wall(a0,b0)
   coursing(r0,99.667,105.628,[],'hall_flue','ashlar',.893,baseZ=99.621,rich=1,exposure=1.15,mortar='grime')
   r0.band(105.194,.449,.079,'hall_cove',0,r0.L,-.346,.927)
   r0.band(105.556,.074,.191,'lead',0,r0.L,-.338,.928)
   r0.rod((.013,.151,105.501),(r0.L-.017,.151,105.501),.079,'iron',9)
  east_of_stairs(*fs(C,D))
  court_front(*fs(t0,t1),roof)
  court_side(*fs(t1,t2))
  court_side(*fs(t3,t0),1)
  for a,b in [(D,F),(F,G),(G,H),(H,I),(N,O),(O,P),(P,Q),(Q,R),(R,A)]:
   f,g,y,w=fs(a,b)
   wa=f.L;holes=[]
   if wa>2.66:
    for x in seq(1.459,wa-1.452,max(1,round(wa/2.82)-1)) if wa>4.5 else [wa*.5]:
     for z in [77.3,81.43,84.548,87.964,91.521,94.86,99.147,103.534]:
      if z<grade(*f.at(x,.55))+.631 or (a==H and b==I):continue
      p=Light(x,z,1.124,1.612 if z>103 else 2.063,2,1,'sash','slim',trim='dressdark')
      holes.append(p.poly());sash(y,p,0 if a not in [D,G] else 1)
   f.poly(box(0,68.724,wa,105.111).difference(unary_union(holes)),-.378,0,'ashlar',.883,.194)
   if wa>=2.36:
    for z in [85.358,90.824,94.248,98.541,102.985]:mould(g,-.027,wa+.028,z,.767,'dressdark')
    castpipe(w,.287,grade(*f.at(.287,.25))+.129,105.741,.153,.068,detail=1)
   verge(g,104.816,detail=0)
  for a,b in [(J,K),(L,M)]:
   f=m.wall(a,b);f.block(0,f.L,84.183,105.877,-.371,.037,'ashlar')
  street_return(*fs(I,J),1)
  street_return(*fs(M,N),0)
  # Room floors and roof plates stay out of the open courtyard.
  profiles=[
   Polygon([A,B,(-29.757,254.54),C,(-10.514,264.099),(-30.111,262.545),(-55.84,264.248),(-63.547,265.372)]),
   Polygon([(-63.957,263.993),(-55.84,264.096),t2,(-52.994,299.917),M,N,O,P,Q,R]),
   Polygon([(-30.126,262.342),(-10.62,262.353),D,F,G,H,I,J,t3])]
  for i,p in enumerate(profiles):
   if not p.is_valid:p=p.buffer(0)
   m.solid(p.buffer(-.174,join_style=2),104.893,105.665,'soot')
   m.solid(p.buffer(-.378,join_style=2),91.898,92.027,'room')
   m.solid(p.buffer(-.422,join_style=2),84.038,84.309,'dark')
   scots(roof,p,105.574,4.906 if i!=2 else 3.391,.848,ma='silverslate'if i==0 else 'tiles',overhang=-.065)
  from flagwave import fabric
  # Projecting chimney breast on the north return. The staff is clamped
  # high above a narrow parapet head and a short maintenance guardrail.
  t1=roof.wall((-29.834,249.637),(-29.612,256.817))
  t1.block(-.027,t1.L,105.225,111.092,-.963,-.024,'ashlar',.671,.177)
  R=rng('high skew flags')
  for k in range(13):
   z=105.29+k*.446
   pts=[0.]+[x+R.uniform(-.236,.26)for x in seq(.0,t1.L,7)[1:-1]]+[t1.L]
   for aa,bb in zip(pts,pts[1:]):
    t1.block(aa+.007,bb-.008,z,z+.441,-.119,.051,'smoke',R.uniform(.517,.965),R.uniform(.129,.582))
  t1.block(-.092,t1.L+.103,110.977,111.21,-1.057,.121,'soot',.872,.334)
  for v in (.164,2.157,4.034,6.678):
   t1.block(v-.167,v+.168,106.033,111.176,-1.136,.089,'grime',.764,.395)
  t1.band(111.17,.106,.161,'coping',-.192,t1.L+.175,-1.123,.771)
  crest=t1.sub(.178,1.611,-.414)
  crest.block(-.03,.485,111.174,111.569,-.303,.363,'soot')
  for z in [107.916,109.819,111.37]:
   t1.rod((.098,-.336,z),(-.08,-.346,z),.043,'iron',9)
  pp=t1.at(-.057,-.349)
  roof.cyl(pp,107.872,115.847,.051,'pewter',10,r2=.021)
  roof.ball((*pp,115.862),.063,'gold',9,4)
  fabric(out,path,'Above the royal exchange  ·  a furled blue saltire',(pp[0]-.046,pp[1],114.39),1.652,1.067,'saltire',-2.3,-.891,.377)
  g=roof.wall((-42.773,255.878),(-30.54,255.891))
  for u in seq(.093,g.L-.087,7):
   g.rod((u,.0,105.563),(u,0,110.917),.023,'rail',7)
   g.block(u-.081,u+.075,109.106,109.392,-.095,.087,'lead')
  for z in [110.653,110.895]:g.rod((.021,0,z),(g.L,0,z),.021,'rail',8)
  for x,y,w,h,z in [(-60.142,259.234,1.97,111.217,105.22),(-53.595,256.686,1.734,111.034,105.23),(-33.647,256.025,1.612,111.418,105.338),(-62.115,281.705,1.614,110.517,105.23),(-57.346,292.106,1.799,110.487,105.61),(-25.688,293.321,1.564,110.692,105.147),(-20.037,299.127,1.742,110.255,105.11),(-22.074,264.61,1.397,109.861,105.41)]:
   stack(roof.wall((x-.011,y-1),(x+.011,y+1)),1,.0,z,h,w,.836,4,'smoke',1)
  # Low stair hall at the head of the close, aligned with the lit passage.
  a=(-18.735,288.553);b=(-11.926,288.119);c=(-12.368,280.339);d=(-18.699,280.675)
  g=m.wall(b,a);bore=g.L-1.438
  m.solid(Polygon([a,b,c,d]),82.106,91.303,'ashlar',.823,.239)
  k=g.swap(t).sub(0,g.L,.237)
  door(k,bore,86.241,1.768,2.925,'ink',2,.632,'dressdark',.142)
  k.block(bore-1.305,bore+1.305,89.522,89.991,-.196,.284,'forest')
  k.sign('THE  REAL   MARY  KING’S  CLOSE',bore,.295,89.727,2.415,.146,'gold',font='carved')
  k.block(bore-1.312,bore+1.312,89.443,89.548,-.271,.706,'rail')
  lamp(k,bore-1.34,88.688,.743,scale=.775,power=17)
  for x in [1.038,3.194]:
   k.windowframe(x,86.61,1.687,2.541,.137,-.238,.146,'dressdark')
   framed_glass(k,x-.745,x+.745,86.688,89.061,3,'olive','glass',.011,False,[87.436,88.232])
  mould(k,-.256,g.L+.287,90.602,1.266,'dressdark',kind='cornice')
  for h in [m.wall(c,b),m.wall(a,d)]:h.band(90.865,.382,.191,'dressdark')
  m.solid(Polygon([a,b,c,d]).buffer(.246,join_style=2),91.198,91.455,'zinc')
 with out.begin(path,'Screen  ·  seven archways and cross-vaults')as m,out.begin(path,'Screen  ·  arms, balusters and urns',.003)as t,out.begin(path,'Screen  ·  fittings and lanterns')as j:
  arcade(m.wall(K,L),t.wall(K,L),j.wall(K,L),True,6.195)
