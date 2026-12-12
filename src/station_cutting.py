"""The gardens cutting west of Waverley Bridge. Ends at the three mouths under The Mound.
The closing walls follow the railway land polygon and ground heights outside the formation.
"""
from station_track import *
from station_bloom import leaf,LEAVES
PORTAL=Wall(None,(205.071,126.973),(205.924,98.188))
def bore(f,c,r,z,rise):
 # A built-up arc of rubbed voussoirs around a narrower soot-darkened throat.
 m=f.m
 sweep(f,[(r-.156,-6.2),(r-.156,.016),(r+.056,.017),(r+.056,-6.2)],c,z,rise-.125,0,pi,32,'mass',.349,.844)
 sweep(f,[(r-.013,-.156),(r-.029,.044),(r+.009,.107),(r+.12,.178),(r+.179,.175),(r+.212,.105),(r+.244,-.129)],c,z,rise-.012,0,pi,34,'aged',.591,.667)
 n=19 if r<3 else 29
 R=rng('mound',c)
 for k in range(n):
  a,b=pi*(k+.003)/n,pi*(k+.997)/n
  top=.754 if k==n//2 else .63+.023*sin(k)
  d=.278 if k==n//2 else R.uniform(.157,.194)
  sweep(f,[(r+.163,.022),(r+.178,d-.019),(r+.217,d),(r+top-.042,d),(r+top,d-.041),(r+top,.014)],c,z,rise+.168,a,b,3,'stone'if k%3 else'buff',R.uniform(.661,.984),R.uniform(.314,.761))
 sweep(f,[(r+.604,.026),(r+.648,.116),(r+.699,.136),(r+.747,.113),(r+.778,.026)],c,z,rise+.61,0,pi,34,'smoke',.731,.417)
 for s in [-1,1]:
  x=c+r*s
  f.block(x-.153,x+.153,BED-.159,z+.014,-6.204,.011,'mass',.329,.898)
  y=x+.321*s
  for j,(l,h)in enumerate(zip(seq(BED-.167,z,9),seq(BED-.167,z,9)[1:])):
   f.block(y-.401,y+.401,l+.009,h,.011,.152+(.041 if j%2 else 0.),'aged'if j%3 else'smoke',R.uniform(.564,.873),R.uniform(.301,.643))
  f.block(y-.451,y+.451,z-.237,z-.18,.004,.196,'dressdark',.774,.615)
  f.block(y-.499,y+.499,z-.183,z+.036,.0,.262,'dress',.736,.512)
  f.block(y-.537,y+.537,z+.041,z+.124,.013,.315,'dressdark',.755,.463)
  # Continuous utility ducts and their brackets just within each bore.
  for offset in [.91,1.21,1.487]:
   f.rod((x-.189*s,-6.133,BED+offset),(x-.189*s,.056,BED+offset),.039,'station_rail',7,.598,.466)
 f.panel(c-r-.08,c+r+.08,BED-.127,z+rise+.241,-5.697,'void',.099,.86)
def portals(out,path):
 with out.begin(path,'The Mound  ·  three tunnel mouths',.006)as m:
  f=PORTAL.swap(m)
  holes=[]
  for c,r,z,rise in [(6.994,2.482,53.746,2.129),(15.979,4.299,52.819,3.251),(24.526,2.432,53.741,2.127)]:
   holes.append(Polygon(arcwindow(c,48.536,r*2,z,rise,32)))
   bore(f,c,r,z,rise)
  wall=box(-1.7,48.823,f.L+.92,57.028).difference(unary_union(holes))
  f.poly(wall,-6.253,.032,'ashlar',.586,.683,reveal='mass')
  # Crown, keystone, plinth and splayed weathered copings.
  f.block(-1.764,f.L+.987,56.876,57.126,-9.152,.186,'aged',.856,.471)
  f.block(-1.819,f.L+1.015,57.109,57.27,-9.182,.273,'dress',.733,.632)
  f.block(-1.747,f.L+.913,57.253,57.836,-.731,.123,'courses',.817,.472)
  f.block(-1.719,f.L+.952,57.226,57.455,-11.541,-.518,'earth')
  for x in [-1.585,2.113,10.538,21.297,f.L+.828]:
   f.block(x-.465,x+.465,48.964,57.011,-.091,.224,'ashlar',.719,.471)
   for j in range(13):
    z=49.184+.574*j
    f.block(x-.404,x+.404,z+.003,z+.564,.211,.282+.041*cos(j),'station_weatherstone',.713+.085*cos(x+j),.364)
   f.block(x-.542,x+.542,56.449,56.879,-.087,.421,'dressdark')
   f.block(x-.551,x+.551,57.146,57.946,-.839,.403,'stone')
   f.block(x-.604,x+.604,57.941,58.113,-.88,.486,'coping')
  for a,b in zip(seq(-1.853,f.L+1.008,19),seq(-1.853,f.L+1.008,19)[1:]):
   f.section(a+.006,b-.007,[(-.89,57.791),(.277,57.791),(.277,57.927),(.204,57.98),(-.812,57.98),(-.91,57.918)],'coping',.815+.103*cos(a),.438)
  f.block(-1.82,f.L+.985,48.362,BED-.01,-6.156,.123,'station_whinstone')
def scrub(out,path,p,key,angle,scale):
 m=make_instance(out,path,'bindweed'+str(key),'Ivy and bramble runners',p,angle,(scale,scale,scale))
 if not m:return
 with m:
  R=rng('scrub',key)
  f=align(p[:2],angle).swap(m)
  for j in range(R.randint(8,15)):
   length=R.uniform(.38,1.53);x=R.uniform(-.623,.627)
   a=f.pos(x,-.123,p[2]+.083)
   a2=f.pos(x,R.uniform(.102,.189),p[2]+.042)
   b=f.pos(x+R.uniform(-.47,.472),R.uniform(.115,.213),p[2]-length)
   pts=[a]+[shift(lerp(a2,b,k),(R.uniform(-.048,.044),R.uniform(-.043,.047),R.uniform(-.048,.041)))for k in seq(.0,1.,max(4,round(length/.12)))]
   m.pipe(pts,.007,'station_bark',4)
   for k,pt in enumerate(pts):
    for s in [-1,1]:
     ma=R.choice(LEAVES)
     size=R.uniform(.114,.196)*(1.-.414*k/len(pts))
     leaf(m,pt,angle+(-pi*.175 if s==1 else pi*1.197)+R.uniform(-.566,.568),size,size*.56,R.uniform(-.113,.056),ma,R.uniform(.628,1.124))
def thicket(out,path,p,angle,key,scale):
 m=make_instance(out,path,'copse'+str(key),'Briar and dock on the coping',p,angle,(scale,scale,scale))
 if not m:return
 with m:
  R=rng('briar',key)
  bands=LEAVES+['station_brier','station_russet','station_dock']
  f=align(p[:2],angle).swap(m)
  for i in range(R.randint(8,13)):
   w=R.uniform(-.786,.754);d=R.uniform(-.219,.277)
   root=f.pos(w*.294,d*.428,p[2]-.086)
   elbow=f.pos(w*.563,d,p[2]+R.uniform(.112,.328))
   crown=f.pos(w+.046,d+.038,p[2]+R.uniform(.372,.669))
   m.rod(root,elbow,.013,'station_bark',4,r2=.009)
   m.rod(elbow,crown,.009,'station_bark',4,r2=.004)
   ma=R.choice(bands)
   for j in range(4):
    turn=R.uniform(0,tau)
    mid=lerp(elbow,crown,.243*j+.069)
    end=shift(mid,(cos(turn)*.327,sin(turn)*.302,R.uniform(.049,.231)))
    m.rod(mid,end,.005,'station_bark',4,r2=.002)
    for t in seq(.092,1.,4):
     point=lerp(mid,end,t)
     for s in [-1,1]:
      size=R.uniform(.085,.176)*(1.-.23*t)
      leaf(m,point,turn+R.uniform(.597,1.241)*s,size,size*R.uniform(.253,.483),R.uniform(-.064,.129),ma if R.random()<.78 else R.choice(bands),R.uniform(.599,1.249))
def bedding(f,heights,R,north):
 # Courses tied to the datum follow the long incline under a sloping cut coping.
 # Corners are chipped independently; one wall rises through up to thirty courses.
 z=BED-.153;k=0
 high=max(h for x,h in heights)
 def soffit(x):return float(np.interp(x,[u for u,v in heights],[v for u,v in heights]))-.149
 while z<high-.139:
  H=z+R.choice([.272,.316,.344,.371,.405,.419,.461])
  d=.117+.031*cos(k*2.991)
  c=0.
  while c<f.L-.078:
   width=R.uniform(.493,1.184)
   if c<.01 and k%2:width*=.504
   if f.L-c-width<.32:width=f.L-c
   r=c+width
   a=c+.012+R.uniform(-.005,.004)
   b=r-.011+R.uniform(-.005,.004)
   l=min(H-.008,soffit(a));h=min(H-.008,soffit(b))
   if min(l,h)>z+.083:
    # Face setbacks, mismatched pinning stone and discrete repairs above the toe.
    repair=R.random()<.026
    depth=R.uniform(.047,.104) if not repair else .113
    if l<H-.026 or h<H-.026:depth=min(depth,.12)
    err=R.uniform(.004,.016) if not repair else .006
    lo=z+.009
    rects=[(a,lo),(b,lo),(b,h),(a,l)]
    flat=[(a+err,lo+err),(b-err,lo+err),(b-err,h-err),(a+err,l-err)]
    if R.random()<.181:
     cut=R.uniform(.027,.064)
     flat=[(a+err,lo+err),(b-cut,lo+err),(b-err,lo+cut),(b-err,h-err),(a+cut,l-err),(a+err,l-cut)]
     rects=[(a,lo),(b-cut,lo),(b,lo+cut),(b,h),(a+cut,l),(a,l-cut)]
    cap=.5*(soffit(a)+soffit(b))
    age=R.uniform(.271,.514)+max(.0,1.9-(z-BED))*.134+max(.0,1.193-(cap-H))*.247
    ma='station_setts' if repair or R.random()<(.74 if north else .564) else 'station_basalt'
    ton=R.uniform(.809,1.124) if not repair else R.uniform(1.187,1.412)
    # Soften raking corners, leaving dark vertical slivers of visible bedding lime.
    rear=[f.pos(x,-.046,y)for x,y in rects]
    edge=[f.pos(x,depth-err,y)for x,y in rects]
    cleft=[f.pos(x+R.uniform(-.005,.006),depth+R.uniform(-.008,.011),y+R.uniform(-.005,.006))for x,y in flat]
    f.m.shell([rear,edge,cleft],ma,ton,age)
   c=r
  z=H;k+=1
def rainleader(f,x,z,h,R):
 # Cast pipes with sleeve couplings, jointing bands, swan neck and rainwater head.
 m=f.m
 d=.328
 p=f.at(x,d)
 m.cyl(p,z-.067,h-.471,.068,'station_rail',9,.741,.697)
 for y in seq(z+.368,h-.663,max(1,round((h-z)/2.486))):
  m.cyl(p,y-.032,y+.073,.082,'station_black',8,.893,.478)
  f.block(x-.116,x+.121,y-.022,y+.034,.062,.272,'station_rail',.847,.759)
 if h-z>1.62:
  m.lathe(p,[(h-.517,.077),(h-.466,.148),(h-.369,.173),(h-.351,.19),(h-.322,.19),(h-.295,.144)],'station_rail',8,.771,.63)
  f.block(x-.127,x+.131,h-.436,h-.296,.061,.334,IRON,.741,.639)
def garden_height(f,u,north):
 x,y=f.at(u)
 if north:
  # The LiDAR pixels along the face blend the rail bed and the lawn. The actual
  # top of the cliff is sampled just back from the exposed face, on the turf.
  grade0=max(grade(*f.at(u,d))for d in [-2.98,-3.88,-4.45])
  if x>194.:
   grade0=max(grade0,54.067+(x-194.)*.26)
  if x<16.:
   grade0=min(grade0,60.722)
  return max(BED+.977,grade0+.284)
 t=grade(*f.at(u,-.786))
 # Smooth places where tree returns temporarily dropped into the formation.
 if 58.86<x<64.27:t=max(t,54.745-.009*(x-59.))
 if 113.6<x<121.73:t=max(t,54.056+.009*(x-113.6))
 if x>188.:t=max(t,53.264+(x-188.)*.222)
 if x<15.:t=min(t,59.623)
 return max(BED+.977,t+.293)
def wall_run(out,path,f,north,i,R):
 # This front is above the OSM formation line. Fill the surveyed edge behind it
 # down to the ballast, so a reverse view under the bridge also has real returns.
 m=f.m
 xx=seq(.0,f.L,max(1,round(f.L/1.612)))
 heights=[(u,garden_height(f,u,north))for u in xx]
 # Small isolated low lidar samples cannot cut holes in the coping line.
 for sweep_no in range(2):
  heights=[(x,max(h,min(heights[j-1][1],heights[j+1][1])-.051)if j>0 and j<len(heights)-1 else h)for j,(x,h)in enumerate(heights)]
 bedding(f,heights,R,north)
 previous=FLOOR
 for j,((l,h),(r,z))in enumerate(zip(heights,heights[1:])):
  a,b=h-.143,z-.143
  x=(l+r)/2
  fy=f.at(x)[0]
  f.extrusion([(l,48.486),(r,48.486),(r,b),(l,a)],-1.086,.028,'station_smoke',R.uniform(.717,.949),R.uniform(.389,.646))
  # Lead away from the cap into the compacted soil behind the wall. The ordinary
  # terrain surface takes over less than five metres beyond the railway boundary.
  dx=-4.271 if north else -1.247
  top=[f.pos(l,-.773,a-.064),f.pos(r,-.773,b-.064),f.pos(r,dx,grade(*f.at(r,dx))-.096),f.pos(l,dx,grade(*f.at(l,dx))-.096)]
  low=[(X,Y,48.443)for X,Y,Z in top]
  m.shell([low,top],'earth',.977,.234)
  coping=R.choice(['mossstone','mossstone','aged','station_basalt'])
  f.extrusion([(l+.008,a-.031),(r-.008,b-.031),(r-.008,z+.114),(l+.008,h+.114)],-.921,.221,coping,R.uniform(.801,1.126),R.uniform(.352,.599))
  f.extrusion([(l+.009,a-.083),(r-.009,b-.083),(r-.009,b-.026),(l+.009,a-.026)],-.475,.173,'station_basalt',.91,.45)
  # Occasional buttress quoins and pipes, rather than a regular stockade.
  if j%5==2 and min(h,z)>BED+1.9 and R.random()<.697:
   for k,(y,H)in enumerate(zip(seq(BED-.108,a,round((a-BED)/.553)),seq(BED-.108,a,round((a-BED)/.553))[1:])):
    w=.278 if k%2 else .344
    f.block(x-w,x+w,y+.008,H-.008,.009,.266+.043*cos(k),'station_basalt',R.uniform(.675,1.19),.478)
   f.block(x-.378,x+.382,a-.161,a+.089,.011,.329,'aged',.847,.411)
  elif min(z,h)>BED+2.514 and R.random()<.097:
   rainleader(f,x,BED+.073,(z+h)*.5,R)
  # Guards on the nineteenth-century wall include intermediate strained wire.
  for v,ra,ma in [(.267,.015,IRON),(.542,.019,IRON),(.924,.012,IRON),(1.231,.028,'station_black')]:
   f.rod((l,-.349,h+v),(r,-.349,z+v),ra,ma,6,.838,.438)
  f.block(l-.026,l+.029,h+.087,h+1.258,-.404,-.305,IRON,.843,.379)
  f.block(l-.071,l+.066,h+.081,h+.167,-.476,-.261,IRON,.779,.364)
  if j%4==2:f.rod((l,-.346,h+1.188),(r-.414,-.346,z+.119),.019,IRON,5,.774,.601)
  # Foliage gathers at changes of slope and at the feet of the trees.
  rate=.568+.253*sin(fy*.174+1.2)+.139*sin(fy*.738)
  if north:rate+=.157
  if fy<38:rate+=.148
  rise=.5*(h+z)
  if R.random()<rate:
   amount=R.uniform(.842,2.077) if not north else R.uniform(.703,1.823)
   amount=min((rise-BED-.176)*.58,amount)
   scrub(out,path+' / Ivy',f.pos(x,.143,rise+.087),R.randint(0,6),f.angle,amount)
  if R.random()<rate+.087:
   amount=R.uniform(.687,1.537 if north else 1.691)
   thicket(out,path+' / Brambles',f.pos(x,-.727,rise-.021),f.angle,R.randint(0,4),amount)
  if R.random()<.41:
   thicket(out,path+' / Brambles',f.pos(x-R.uniform(.184,.557),-.334,rise+.092),f.angle,R.randint(0,4),R.uniform(.412,.863))
  # Grey concrete troughs have individual lifting lids and occasional pin bushes.
  gap=Point(f.at((l+r)/2)).distance(CENTRES)
  if gap>2.573:
   f.block(l+.009,r-.009,BED-.038,BED+.188,.321,.714,'station_concrete',R.uniform(.634,.885),.374)
   f.block(l+.013,r-.013,BED+.18,BED+.248,.311,.725,'station_walk',R.uniform(.621,.887),.564)
  if gap>3.681 and R.random()<.184:
   thicket(out,path+' / Brambles',f.pos(x,.924,BED+.015),f.angle,R.randint(0,4),R.uniform(.568,1.013))
def corners(out,path):
 # The bridge wall ends are slightly skewed from the railway land parcel.
 # Build stone returns up to each face, just below the public kerbs.
 with out.begin(path,'Skew returns to both Waverley Bridge abutments')as m:
  for k,(p,q)in enumerate([((11.789,153.55),(11.793,154.941)),((12.405,50.077),(12.352,51.27))]):
   f=m.wall(p,q)
   z=grade(*q)-.125
   f.block(-.083,f.L+.072,48.252,z,-.576,.056,'ashlar',.771,.639)
   for j,(a,b)in enumerate(zip(seq(48.789,z,20),seq(48.789,z,20)[1:])):
    for x,X in [(-.024,f.L*.64),(f.L*.64,f.L+.036)]if j%2 else [(-.024,f.L+.036)]:
     f.block(x+.007,X-.009,a+.008,b-.009,.049,.114+.027*cos(4.67*j),'station_basalt',.898+.157*cos(2.841*j),.493)
   f.block(-.076,f.L+.093,z-.138,z+.047,-.365,.164,'coping',.791,.441)
def sides(out,path):
 pts=ways[529035076][0]
 paths=[pts[30:48]+[PORTAL.at(.417)], [PORTAL.at(26.803)]+pts[53:59]]
 for side,points in enumerate(paths):
  R=rng('cutting',side)
  for i,(p,q)in enumerate(zip(points,points[1:])):
   with out.begin(path+' / Retaining walls',('Princes Street' if side else 'Market Street')+'  ·  '+str(i+1))as m:
    wall_run(out,path,m.wall(p,q),bool(side),i,R)
 corners(out,path+' / Retaining walls')
def signals(out,path):
 # The markers hang on slim suspended brackets so that no posts occupy the rail corridors.
 for p,t in nd.values():
  if t.get('railway')!='signal' or not SECTOR.contains(Point(p)):continue
  x,y=p
  if x<-160 or y>152:continue
  line=min(TRACKS.values(),key=lambda g:g.distance(Point(p)))
  # Register the hanging heads to the nearest available crossbeam over the same road.
  if x>12:
   xx=min((23.,46.,77.,98.,123.),key=lambda u:abs(u-x))
   g=LineString([(xx,43.),(xx,151.)])
   opts=[v for v in get_parts(CENTRES.intersection(g)) if v.geom_type=='Point']
   yy=min(opts,key=lambda v:abs(v.y-y)).y
   p=(xx,yy);line=min(TRACKS.values(),key=lambda g:g.distance(Point(p)))
  s=line.project(Point(p));a=course(line,s,.55)
  if cos(a)<0:a+=pi
  if int(t['ref'][1:])%2:a+=pi
  b=54.788
  q=xyplus(p,a+pi*.5,1.357)
  m=make_instance(out,path,'aspect','Signal head and contrast panel',(*q,b),a)
  if m:
   with m:
    f=align(q,a+pi/2).swap(m)
    f.block(-.215,.215,b-.413,b+.419,-.274,.009,'station_rail')
    f.block(-.298,.298,b-.459,b+.475,-.029,.032,K)
    f.block(-.232,.232,b-.716,b-.441,-.267,.033,'station_graphite')
    f.block(-.207,.207,b-.681,b-.468,.031,.044,WHITE)
    for y in seq(b-.355,b+.341,7):f.block(-.143,.152,y-.014,y+.014,-.296,-.247,'station_black')
    for k in [-1,0,1]:
     z=b+.273*k
     f.rod((0,.018,z),(0,.184,z),.125,K,10)
     f.rod((0,.179,z),(0,.198,z),.088,'station_tail' if k==-1 else 'station_rail',10)
     f.block(-.138,.138,z+.105,z+.136,.049,.291,K)
  with out.begin(path,'Signal bracket  ·  '+t['ref'])as m:
   f=align(q,a+pi/2).swap(m)
   f.sign(t['ref'],0,.047,b-.562,.321,.141,K,font='sans',extrude=.003)
   top=57.015 if x>12 and p[0]>=116. else (57.972 if x>12 else (55.267 if y>146 else (59.123 if x>-12 else 58.689)))
   f.block(-.044,.044,b+.286,top,-.19,-.082,IRON)
   if x>12:
    if abs(q[0]-p[0])>.12:m.rod(f.pos(0,-.141,top-.031),(p[0],q[1],top),.059,ZINC,4,square=True)
   elif x<-12 and y<146:
    from station_roof import R,valley
    u,v=R.local(q)
    d=min((valley(i)for i in range(14)),key=lambda j:abs(v-j))
    m.rod(f.pos(0,-.141,top-.076),R.pos(u,d,top),.061,IRON,4,square=True)
def portal_bridge(out,path):
 # Service galleries approaching the tunnel mouths over the four open roads.
 with out.begin(path,'Western overheads and bracket supports')as m:
  for index,x in enumerate((23.,46.,77.,98.,123.)):
   # Check the available verge against both edge tracks at each crossing, preventing
   # poles on the track centres where the fan crosses west of the bridge.
   ls=LineString([(x,30),(x,156)])
   pts=sorted(v.y for v in get_parts(CENTRES.intersection(ls))if v.geom_type=='Point')
   if not pts:continue
   y=pts[0]-2.14;Y=pts[-1]+2.26
   edge=LineString([(x,30),(x,163)]).intersection(AREA).bounds
   y=max(edge[1]+.23,y);Y=min(edge[3]-.47,Y)
   f=m.wall((x,y),(x,Y))
   z=57.968 if x<103 else 56.997
   for s in [-1,1]:
    for h in [0,.822]:
     f.block(-.169,f.L+.169,z+h-.047,z+h+.047,s*.296-.037,s*.296+.037,'station_zinc',.835,.178)
   n=max(1,round(f.L/2.494))
   for l,r in zip(seq(0,f.L,n),seq(0,f.L,n)[1:]):
    for s in [-1,1]:
     f.rod((l,s*.298,z+.817),((l+r)*.5,s*.298,z),.034,ZINC,4,square=True)
     f.rod(((l+r)*.5,s*.298,z),(r,s*.298,z+.817),.034,ZINC,4,square=True)
    f.rod((l,-.298,z),(l,.298,z+.817),.032,ZINC,4,square=True)
   supports=[.0,f.L]
   if f.L>39.:
    gaps=[(q-p,p,q)for p,q in zip(pts,pts[1:])if q-p>5 and .233<(p+q-2*y)*.5/f.L<.797]
    if gaps:
     _,p,q=max(gaps);supports.append((p+q)*.5-y)
   for t in supports:
    plinth(f,t)
    f.block(t-.167,t+.166,FLOOR+.261,z+.816,-.052,.064,ZINC)
    for d in [-.144,.144]:
     f.block(t-.191,t+.191,FLOOR+.238,z+.86,d-.044,d+.044,ZINC)
    for s in [-1,1]:
     if t+s*2.026<.0 or t+s*2.026>f.L:continue
     f.rod((t,.009,z-1.714),(t+s*2.036,.009,z-.019),.074,ZINC,4,square=True)
   for u in pts:
    t=u-y
    f.rod((t,-.056,z),(t,-.056,55.652),.031,'station_rail',6)
    f.rod((t+1.066,-.056,55.218),(t+.048,-.056,54.813),.021,'station_zinc',6)
    f.rod((t,-.056,55.718),(t+1.066,-.056,55.238),.031,'station_rail',6)
    for k in range(4):
     h=z-.117-.105*k
     m.cyl(f.at(t,-.056),h-.039,h+.039,.084,'station_black',7)
def main(out):
 path=out.group(PATH+' / East Princes Street Gardens','Cutting towards The Mound. Single, double and single bores. The model ends just inside the three portals, short of the Scottish National Gallery.',OSM='529035076')
 portals(out,path)
 sides(out,path)
 portal_bridge(out,path)
 signals(out,path)
 modern_portals(out,path)
 substation(out,path)
 verge(out,path)

def plinth(f,t):
 # Foundation, asphalt joint, holding-down bolts and angle fillets.
 top=FLOOR+.283
 f.block(t-.372,t+.378,BED-.041,top,-.389,.387,'station_basalt',1.048,.476)
 f.block(t-.401,t+.407,top-.091,top-.021,-.408,.399,'station_concrete',.927,.399)
 f.block(t-.349,t+.348,top-.023,top+.051,-.319,.324,'station_zinc',.804,.391)
 for s in [-1,1]:
  for d in [.244,-.244]:
   x=t+s*.274
   f.m.cyl(f.at(x,d),top+.04,top+.127,.038,'station_railchair',6)
   f.m.cyl(f.at(x,d),top+.048,top+.091,.054,'station_rail',6)
  f.extrusion([(t+s*.102,top+.035),(t+s*.306,top+.035),(t+s*.133,top+.397)],-.028,.025,ZINC)
def modern_portals(out,path):
 # Shorter modern beams in front of the Mound, on the OSM abscissae. At the
 # tunnel approach the support moves 0.81m to preserve the loading gauge.
 with out.begin(path,'Later box-section gantries in the four-road throat')as m:
  for i in [1446281922,1446281923,1446281924]:
   p,q=ways[i][0]
   if i==1446281923:q=(q[0],q[1]+.814)
   f=m.wall(p,q);L=f.L;z=57.017
   for x in [.0,L]:
    plinth(f,x)
    for d in [-.148,.148]:f.block(x-.189,x+.189,FLOOR+.308,z+.631,d-.019,d+.021,'station_aluminium',.811,.258)
    f.block(x-.024,x+.023,FLOOR+.304,z+.588,-.141,.146,'station_zinc',.916,.221)
    for d in [-.153,.153]:
     f.block(x-.184,x+.188,z-.062,z+.632,d-.027,d+.031,'station_purlin')
     for a in [-.129,.131]:
      for h in [.033,.213,.393,.541]:
       f.rod((x+a,d-.059,z+h),(x+a,d+.059,z+h),.027,IRON,6)
    f.block(x-.229,x+.229,z+.599,z+.656,-.207,.214,'station_aluminium')
   f.block(-.128,L+.127,z+.04,z+.552,-.031,.031,'station_coolmetal',.873,.276)
   for y in [.026,.549]:
    f.block(-.138,L+.134,z+y-.025,z+y+.023,-.188,.19,'station_aluminium',.917,.268)
   for x in seq(.184,L-.181,max(1,round(L/2.373))):
    f.block(x-.022,x+.022,z+.036,z+.528,-.135,.131,ZINC)
   line=LineString([p,q])
   for pt in get_parts(CENTRES.intersection(line)):
    if pt.geom_type!='Point':continue
    x=line.project(pt);s=1 if x<.5*L else -1
    f.block(x-.088,x+.089,z-.077,z+.054,-.237,.222,'station_rail')
    f.rod((x-.628*s,0,z+.014),(x+.246*s,0,55.248),.023,IRON,6)
    f.block(x-.703*s-.118,x-.703*s+.118,z-.031,z+.011,-.115,.113,'station_rail')
    f.rod((x,0,z-.029),(x,0,54.806),.036,ZINC,6)
    f.rod((x+.782*s,0,55.159),(x+.027*s,0,54.817),.025,IRON,6)
    for h in seq(55.614,56.147,5):m.cyl(f.at(x),h-.029,h+.033,.086,'station_rail',8)
  for key in [13270279969,13270279970,13270279971]:
   p=nd[key][0]
   gap=Point(p).distance(CENTRES)
   if gap<1.84:continue
   f=align(p,1.604).swap(m)
   plinth(f,0)
   f.block(-.118,.117,FLOOR+.308,57.759,-.117,.121,'station_coolmetal',.843,.192)
   for h in [55.129,57.196]:
    f.rod((0,0,h),(gap+.517,0,55.309),.038,'station_aluminium',6)
   f.rod((gap,0,55.284),(gap-.096,0,54.691),.033,'station_rail',6)
def substation(out,path):
 # Low grey felt roof in the notch of the railway boundary. The meter-high
 # projection to the front and the shallow hip are taken from the measured roof.
 shell=[(154.681,127.36),(158.186,126.631),(161.184,125.318),(171.687,124.181),(174.018,124.462),(181.411,123.951),(182.211,128.667),(155.457,131.747)]
 p=Polygon(shell)
 h=56.883
 with out.begin(path,'Railway service block  ·  East Princes Street Gardens',.006)as m:
  m.solid(p.buffer(.072,join_style='mitre'),49.167,50.104,'station_basalt',.911,.446)
  m.solid(p,50.068,h-.452,'courses',.928,.358)
  m.solid(p.buffer(.162,join_style='mitre'),h-.493,h-.272,'station_rail',.761,.412)
  q=p.buffer(.287,join_style='mitre')
  m.solid(q,h-.302,h-.233,'station_zinc',.941,.356)
  top=p.buffer(-.316,join_style='mitre')
  m.solid(top,h-.259,h,'station_apron',.936,.347)
  pts=list(q.exterior.coords)[:-1];rim=list(top.exterior.coords)[:-1]
  if len(pts)==len(rim):
   m.shell([[(*a,h-.241)for a in pts],[(*a,h)for a in rim]],'station_rail',.927,.438,cap=False,reverse=not q.exterior.is_ccw)
  for i,(a,b)in enumerate(zip(shell,shell[1:]+[shell[0]])):
   f=m.wall(a,b)
   f.block(-.063,f.L+.062,h-.923,h-.731,-.011,.084,'station_basalt',.956,.473)
   f.block(-.112,.139,FLOOR-.608,h-.302,-.113,.128,'station_weatherstone',.827,.329)
   if i>5:continue
   n=max(1,round(f.L/2.323))
   for x in seq(.0,f.L,n)[:-1]:
    u=x+.5*f.L/n
    if i in (1,2,3,5):
     f.windowframe(u,52.19,1.37,2.317,.118,-.016,.149,'station_sand',.837,.362)
     f.block(u-.581,u+.58,52.31,54.394,.011,.092,'station_fir',.699,.356)
     for level in seq(52.416,54.361,15):
      f.block(u-.56,u+.559,level-.043,level+.011,.079,.138,'station_copper',.68,.357)
     f.block(u-.796,u+.798,52.116,52.261,-.073,.229,'station_weatherstone',.812,.416)
    else:
     f.block(u-.674,u+.675,50.091,52.481,-.103,.079,'station_pine')
     f.windowframe(u,50.098,1.465,2.552,.072,.008,.114,'station_patina')
     f.block(u-.023,u+.023,50.129,52.479,.023,.112,'station_patina')
     f.block(u-.139,u+.151,51.457,51.659,.079,.116,'station_hi-vis')
     f.block(u-.911,u+.927,49.422,49.775,-.071,.922,'station_concrete',.841,.564)
     f.block(u-.871,u+.879,49.727,49.944,-.119,.69,'station_concrete',.814,.512)
     f.block(u-.862,u+.868,49.913,50.123,-.086,.385,'station_concrete',.914,.432)
   rainleader(f,.182,BED,h+.123,rng('back',i))
  f=m.wall((155.16,129.385),(181.686,126.677))
  for x in seq(.875,f.L-.648,8):
   f.block(x-.019,x+.017,h-.018,h+.013,-1.27,1.216,'station_rail',.872,.541)
  for x in [3.664,14.173,22.441]:
   p=f.at(x,-.526)
   m.lathe(p,[(h-.04,.327),(h+.109,.329),(h+.128,.194),(h+.477,.174),(h+.5,.284),(h+.549,.281)],'station_coolmetal',9,.81,.441)
def cupboard(f,x,z,w,height,side,R):
 ma=R.choice(['station_fir','station_pine','station_patina'])
 f.block(x-w*.587,x+w*.587,z-.06,z+.172,-.394,.347,'station_basalt',.985,.533)
 f.block(x-w*.5,x+w*.5,z+.131,z+height,-.329,.287,ma,.921,.277)
 f.block(x-w*.543,x+w*.543,z+height-.062,z+height+.041,-.351,.332,'station_graphite')
 f.windowframe(x,z+.186,w-.119,height-.278,.029,.273,.311,'station_rail')
 if w>.862:f.block(x-.014,x+.015,z+.199,z+height-.124,.299,.319,'station_graphite')
 for y in seq(z+.233,z+.457,4):f.block(x-w*.367,x+w*.367,y-.009,y+.009,.272,.319,'station_rail')
 w0=min(.23,w*.36)
 f.block(x-w0*.5,x+w0*.5,z+height-.397,z+height-.231,.291,.334,'station_hi-vis')
 f.block(x+w*.213,x+w*.263,z+.622,z+.754,.278,.352,'station_zinc')
def verge(out,path):
 # Service cabinets and parallel pipes lie in the wider southern verge. The
 # line of inspection covers is only modelled on that side, away from trains.
 R=rng('verge fittings')
 groups=[((22.683,150.436),(29.328,149.221)),((47.334,147.837),(56.46,146.648)),((67.173,143.271),(73.23,142.674)),((88.391,141.575),(92.911,140.349)),((112.512,135.103),(116.883,134.234)),((133.715,131.473),(139.742,129.806))]
 with out.begin(path,'Side cabinets, inspection covers and weathered parapet runs')as m:
  for i,(a,b)in enumerate(groups):
   f=m.wall(a,b)
   z=BED+.028
   f.block(-.321,f.L+.473,z-.12,z,-.619,.597,'station_basalt',.732,.447)
   u=.276
   while u<f.L-.581:
    width=R.uniform(.597,1.171)
    height=R.uniform(1.18,1.978)
    cupboard(f,u+width*.5,z,width,height,i,R)
    u+=width+R.uniform(.137,.741)
   if i in (0,2,4):
    for x in seq(.238,f.L-.219,max(2,round(f.L/1.614))):
     f.block(x-.057,x+.057,z-.046,z+.041,.678,1.233,'station_darkoak',.737,.476)
    for d in [.791,1.115]:
     f.rod((-.054,d,z+.111),(f.L+.041,d,z+.111),.071,'station_railchair',8,.874,.568)
     f.rod((-.06,d,z+.111),(-.052,d,z+.111),.056,'void',8)
   else:
    for x in seq(.472,f.L-.625,max(1,round(f.L/1.184))):
     f.block(x-.493,x+.486,z-.032,z+.053,.676,1.25,'station_walk',R.uniform(.61,.94),.551)
   if i in [0,2,3,5]:
    g=f.sub(-.24,f.L+.262,1.462)
    for x in seq(0,g.L,round(g.L/.141)):
     g.block(x-.011,x+.013,z+.097,z+1.988,-.018,.023,E,.897,.328)
    for x in [0,g.L/2,g.L]:g.block(x-.054,x+.052,z-.123,z+2.058,-.044,.057,E)
    for y in [.161,1.811]:
     g.block(-.012,g.L+.023,z+y-.016,z+y+.021,-.026,.02,E)
  pts=ways[529035076][0]
  for i,(a,b)in enumerate(zip(pts[30:43],pts[31:44])):
   f=m.wall(a,b)
   for j,d in enumerate([1.111,1.268]):
    f.block(-.041,f.L+.061,BED-.046,BED+.067,d-.076,d+.062,'station_railchair' if j else 'station_sleeper',R.uniform(.633,.882),.516)
    for x in seq(.154,f.L-.113,max(1,round(f.L/1.178))):
     f.block(x-.041,x+.041,BED-.054,BED+.119,d-.104,d+.103,IRON,.847,.519)
   # The paler lids are raised just clear of the dark housing.
   for l,r in zip(seq(.0,f.L,max(1,round(f.L/1.357))),seq(.0,f.L,max(1,round(f.L/1.357)))[1:]):
    f.block(l+.009,r-.009,BED-.029,BED+.106,1.463,1.812,'station_basalt',.973,.491)
    f.block(l+.018,r-.017,BED+.099,BED+.159,1.445,1.826,'station_concrete',R.uniform(.578,.847),.487)
