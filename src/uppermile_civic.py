"""The two sandstone civic buildings flanking Lawnmarket.
LB27598 and LB27674 have very different orders despite their shared scale.
"""
from uppermile_fabric import *
from bronze import organic

def allegory(f,x,z,d):
 # A low relief paraphrase of the Justice group carved by Alexander Carrick.
 f.extrusion([(x-.496,z+.083),(x+.522,z+.083),(x+.251,z+.613),(x+.389,z+1.253),(x,z+1.349),(x-.397,z+1.226),(x-.218,z+.657)],d-.024,d+.171,'aged',.911,.235)
 f.m.ball(f.pos(x,d+.123,z+1.523),.194,'dressdark',9,5,.792,.182,rz=.242)
 for sign in [-1,1]:
  f.beam((x+sign*.241,z+1.169),(x+sign*.661,z+.773),d-.016,d+.18,.161,'aged')
  f.beam((x+sign*.626,z+.782),(x+sign*.836,z+1.161),d-.026,d+.176,.118,'aged')
  t=x+sign*.848
  f.rod((t,d+.115,z+.121),(t,d+.115,z+1.446),.047,'aged',6)
  f.rod((t-.336,d+.107,z+1.373),(t+.336,d+.107,z+1.373),.034,'aged',6)
  for i in [-1,1]:
   u=t+.276*i
   f.rod((u,d+.112,z+1.374),(u,d+.112,z+.923),.018,'aged',5)
   f.m.lathe(f.at(u,d+.081),[(z+.819,.074),(z+.914,.189)],'aged',8)
  for j in range(4):
   a=x+sign*(1.078+j*.521)
   f.beam((a,z+.164),(a+sign*.497,z+.881-j*.125),d-.028,d+.118,.155-j*.025,'aged',.848,.163)

def pole(m,p,z,h,w):
 m.cyl(p,z,h,.062,'whitewood',8,r2=.041)
 m.ball((*p,h+.047),.087,'brass',8,4)
 # The saltire is cut as a folded sheet with a stitched double hem. Work in
 # fractional sail coordinates so the diagonals remain continuous in folds.
 def point(u,v):
  k=.23*sin(7*u+v)+.044*sin(18*u-2.5*v)
  return (p[0]+w*(u*.84+k*.441*u),p[1]+w*(u*.387-k*.912*u),h-.2-w*(.601*v+.149*u**1.7+.058*sin(6*u+1.41*v)*u))
 salt=unary_union([LineString([(0.,i),(1.,1.-i)]).buffer(.065) for i in (0,1)])
 for a,b in zip(seq(0,1,14),seq(0,1,14)[1:]):
  for i,j in zip(seq(0,1,4),seq(0,1,4)[1:]):
   patch=box(a,i,b,j)
   for part,ma in [(patch.intersection(salt),'whitewood'),(patch.difference(salt),'blue')]:
    for g in polylist(part):
     for poly in [list(g.exterior.coords[:-1])]:m.face([point(*q)for q in poly],ma)
 m.pipe([point(u,1) for u in seq(0,1,14)],.014,'whitewood',5)
def giant(f,x,d,z,h,w,ma='dress',ionic=False,roundcol=False):
 tip=z+h
 if roundcol:
  p=f.at(x,d)
  f.m.lathe(p,[(z,.66*w),(z+.201,.662*w),(z+.256,.57*w),(z+.307,.612*w),(z+.406,.548*w),(z+.473,.471*w),(tip-.634,.414*w),(tip-.561,.47*w),(tip-.466,.46*w),(tip-.322,.567*w),(tip-.217,.567*w)],ma,14,.917,.158)
  for a in seq(0,tau,11)[:-1]:
   A=xyplus(p,a,w*.467);B=xyplus(p,a,w*.414)
   f.m.rod((*A,z+.396),(*B,tip-.509),w*.026,ma,5,.824,.231)
 else:
  f.block(x-w*.5,x+w*.5,z,tip,-.057,d+.11,ma,.917,.137)
  if ionic:
   for i in row(w*.879,5,x-w*.44):f.block(i-.032,i+.032,z+.517,tip-.626,d+.089,d+.14,ma,.837,.19)
 extra=w*.536 if roundcol else .113
 for y,part,dx,dp in [(z,.174,.732,.102),(z+.179,.128,.659,.078),(z+.301,.128,.608,.043),(tip-.59,.103,.561,.046),(tip-.416,.231,.613,.092),(tip-.221,.224,.714,.146)]:
  f.block(x-w*dx,x+w*dx,y,y+part,-.101,d+extra+dp,ma,.963,.167)
 if ionic:
  for sign in [-1,1]:
   i=x+sign*w*.59
   f.rod((i,d-.167,tip-.352),(i,d+extra+.133,tip-.352),.176,ma,10)
   f.rod((i,d+extra+.124,tip-.352),(i,d+extra+.187,tip-.352),.095,'dressdark',8)

def keyblock(f,x,y,w,trend=.0):
 for j in [-1,0,1]:
  dx=x+j*.284;d=.088 if j else .171
  f.extrusion([(dx-.138,y),(dx+.138,y),(dx+.157+.124*j,y+.445+trend),(dx-.157+.124*j,y+.445+trend)],-.055,d,'dress',.916,.121)
def rustication(f,z,h,holes,width=1.53):
 # Horizontal and alternating vertical V joints are visible from St Giles.
 n=max(1,round((h-z)/.456));H=(h-z)/n
 cut=unary_union(holes)
 L=f.L
 for j in range(n):
  y=z+j*H;i=0
  while i<L-.001:
   k=i+width*(.53 if i==0 and j%2 else 1.)
   if k>L-.314:k=L
   tile=box(i+.011,y+.017,k-.011,y+H-.018)
   if cut.intersects(tile):tile=tile.difference(cut)
   for part in polylist(tile):
    f.poly(part,-.046,.073,'boss',.91+.079*cos(j*4+i*.233),.152)
   i=k
def apron(f,x,y,w):
 for v in [y,y+.511]:
  f.block(x-w*.5,x+w*.5,v,v+.108,-.09,.196,'dressdark',.813,.243)
 for j in row(w,round(w/.25),x-w/2):
  f.m.lathe(f.at(j,.065),[(y+.061,.093),(y+.223,.086),(y+.372,.049),(y+.513,.083),(y+.576,.094)],'dress',6,.821,.164)

def high_court(out,root):
 roof=103.752
 path=out.group(root+' / 02   The High Court','The former Sheriff Court. Doric centre, bold lower joints, giant courtroom windows.',OSM='69907227',HES='LB27598')
 shape=polygon(69907227).simplify(.073)
 with out.begin(path,'Darney stone   ·   seven bays, lateral entrances')as m,out.begin(path,'Carrick   ·   pilasters and modillions',.006)as j,out.begin(path,'Court roofs   ·   the attic and flag')as r:
  for f in facades(m,shape):
   x,y=f.at(f.L/2)
   central=y>305.6 and f.L>9
   front=y>303.
   sides=f.L>30.
   end=not front and not sides and f.L>10
   g=f.swap(j);L=f.L;mid=L*.5
   holes=[]
   if L>2.03:
    n=3 if central else 9 if sides else 5 if end else 1
    for i,u in enumerate(row(L,n)):
     entry=(central or sides)and i==n//2
     if entry:
      ht=92.628
      here=ground(f.at(u,.317))
      d=1.183
      holes.append(box(u-d,here-.183,u+d,ht))
      g.block(u-d-.06,u+d+.06,here-.502,ht+.061,-.816,-.739,'blackwood')
      for side in [-1,1]:
       a=u+side*d
       g.block(a-.13,a+.13,here-.414,ht,-.784,.076,'soot',.783,.153)
       g.windowframe(u+d*.5*side,here,d,ht-here,.127,-.776,-.664,'ink')
       g.block(u+d*.5*side-.368,u+d*.5*side+.368,here+.78,ht-.421,-.675,-.662,'glass')
       for k in range(7):
        yk=89.344+.498*k
        g.block(min(a+side*.721,a),max(a+side*.721,a),yk,yk+.468,-.05,.206,'dressdark'if k%2==0 else 'dress',1.,.117)
      g.block(u-1.362,u+1.362,here-.416,here+.049,-.812,.166,'step')
      for k in range(5):
       p=(k-2.5)*.471;q=p+.461
       g.extrusion([(u+p,ht),(u+q,ht),(u+1.382*q,93.601),(u+1.382*p,93.601)],-.056,.243 if k==2 else .132,'dress',.944,.143)
      g.block(u-1.591,u+1.591,93.637,93.943,-.064,.176,'dressdark')
      if central:
       g.sign('HIGH  COURT  OF  JUSTICIARY',u,.185,93.788,2.826,.115,'brass',font='roman')
     else:
      low=89.985 if front else 89.369
      w=.724 if central and i!=1 else 1.512
      a,b=reveal(g,holes,u,low,w,92.761-low,'sash','glass',(2 if w<1 else 4,5),None)
      g.block(a-.095,b+.095,low-.184,low,-.053,.128,'dressdark')
      keyblock(g,u,92.762,w,.137)
      if not front and y<286:
       reveal(g,holes,u,86.885,1.402,1.465,'iron','glass',(3,2),None)
     giantwindow=1.667 if front else 1.472
     reveal(g,holes,u,94.576,giantwindow,3.787 if front else 3.279,'sash','glass',(4,7 if front else 6),None)
     keyblock(g,u,98.363 if front else 97.855,1.563,.264)
     if not central or i!=1:
      wide=1.114 if central or front and L<4.76 else 1.443
      reveal(g,holes,u,100.023,wide,1.105 if wide<1.2 else 1.847,'sash','glass',(3,3),None)
     else:
      g.block(u-1.042,u+1.042,100.196,101.126,-.083,.098,'dressdark')
      g.block(u-.996,u+.996,100.249,101.076,.093,.13,'buff')
      arc1=arc(u,98.309,1.292,18)
      g.tube(arc1,.028,.07,'dressdark',6)
     if front and (L<4.76 or central and i!=1):apron(g,u,93.958,1.813)
    if sides:
     for u in seq(mid-L/6,mid+L/6,3):giant(g,u,.169,94.324,7.551,.752)
     g.block(mid-6.831,mid+6.831,101.877,102.571,-.071,.274,'dress',.921,.174)
   shell(f,83.038,roof,holes,'buff' if front else 'courses',1.077 if front else 1.08,.046,real=front,bond=.481)
   if front or sides:
    rustication(g,88.858 if front else 86.127,93.731,holes)
   for h,t in [(89.652,.78),(93.557,1.341)]:
    if h<90 and (central or sides):
     for l,r0 in [(-.09,mid-1.228),(mid+1.228,L+.09)]:mould(g,l,r0,h,t,'dressdark',.071,'string',.912,.149)
    else:mould(g,-.093,L+.093,h,t,'dressdark',.071,'string',.912,.149)
   g.block(-.03,L+.03,93.846,94.481,-.056,.028,'dressdark',.826,.192)
   mould(g,-.119,L+.118,94.321,.834,'dress',.088,'string')
   mould(g,-.139,L+.143,102.633,1.13,'aged',.063,'cornice',.769,.19)
   g.block(-.132,L+.132,103.249,103.769,-.295,.154,'dressdark',.836,.156)
   g.block(-.157,L+.157,103.732,103.866,-.339,.192,'coping',.777,.194)
   if central:
    for u in seq(.262,L-.262,3):giant(g,u,.18,94.292,7.572,.729)
    g.block(-.26,L+.26,101.823,102.728,-.122,.324,'dress',.983,.12)
    mould(g,-.436,L+.437,101.852,.689,'dressdark',.312,'string')
    for a in row(L,7):
     for dx in [-.149,0.,.149]:
      g.block(a+dx-.066,a+dx+.067,102.014,102.67,.291,.392,'dressdark')
      g.block(a+dx-.053,a+dx+.053,101.797,101.889,.353,.457,'dress')
    tooth(g,-.26,L+.26,102.609,18,'dress',.178,.187,.367)
    crest(g,mid,103.227,L+1.313,2.667,.482,'dressdark',0)
    allegory(g,mid,103.294,.476)
    pole(r,(98.495,304.079),105.506,113.214,2.047)
   if front and x>108. and L>3:
    g.block(L-2.037,L-.172,93.906,94.248,.067,.101,'whiting')
    g.sign('LAWNMARKET',L-1.104,.112,94.076,1.617,.177,'ink')
  r.solid(shape.buffer(-.15),103.229,103.718,'lead',.773,.174)
  f=r.wall((108.218,304.648),(88.656,305.977));L=f.L
  for x0,x1,dep,back in [(-.018,L+.027,-.116,-9.45),(4.769,L-4.769,-9.429,-37.056)]:
   f.block(x0,x1,103.579,105.589,back,dep,'courses',1.026,.153)
   f.block(x0-.057,x1+.057,105.527,105.697,back-.054,dep+.056,'coping',.889,.163)
  for u in [1.75,L-1.75]:
   for k in range(6):
    f.block(u-.431,u+.431,103.612,104.039,-12.5-k*4.62,-10.52-k*4.62,'graphite')
    f.block(u-.38,u+.38,104.025,104.139,-12.412-k*4.62,-10.577-k*4.62,'glazing')
 hume(out,path)

def hume(out,path):
 # The seated sitter faces the street; right hand rests on the upright book.
 p=(106.209,309.186);z=ground(p)
 with out.begin(path,'Hume   ·   stacked base and bronze')as m:
  f=m.wall(p,(105.211,309.253))
  for i in range(5):
   y=z+.347*i
   for l,h in [(-.836,-.001),(.012,.836)] if i%2 else [(-.836,.836)]:
    f.block(l,h,y-.37 if not i else y,y+.328,-.943,.934,'boss',.831+.093*cos(i+l),.186)
  f.block(-.813,.813,z-.243,z+1.728,-.923,.902,'darkjoint',.702,.223)
  z+=1.718
  f.block(-.843,.843,z,z+.087,-.944,.927,'bronzebase')
  f.block(-.483,.483,z+.059,z+.929,-.831,-.011,'patinated')
  for sign in [-1,1]:
   f.block(sign*.534-.07,sign*.534+.07,z+.065,z+1.016,-.849,.085,'patinated')
   f.rod((sign*.533,-.897,z+1.012),(sign*.533,.12,z+1.012),.087,'patinated')
  def volume(a,n=11,ridge=.016):
   organic(m,[(*f.pos(x,d,z+h),b,c)for x,d,h,b,c in a],'patinated',n,(f.ux,f.uy,0),2,ridge)
  volume([(0,-.18,.891,.344,.272),(.002,-.317,1.14,.387,.361),(.047,-.387,1.459,.324,.296),(.036,-.449,1.826,.441,.267),(.032,-.427,1.96,.354,.19),(-.013,-.397,2.083,.143,.138)],14)
  volume([(0,-.368,1.974,.127,.107),(-.027,-.325,2.202,.193,.183),(-.035,-.366,2.387,.197,.203),(-.025,-.412,2.516,.139,.151),(-.013,-.431,2.568,.066,.089)])
  m.ball(f.pos(-.061,-.132,z+2.289),.043,'patinated',8,4,rz=.068)
  for i in range(11):
   a=pi*(i*.127-.169)
   m.ball(f.pos(-.016+.146*cos(a),-.42-.133*sin(a),z+2.431+.04*sin(i)),.064,'patinated',7,4)
  for s in [-1,1]:
   x=.236*s;d=.353 if s<0 else .191
   volume([(x,-.226,1.101,.246,.203),(x,.107,1.041,.224,.224),(x,d,.904,.234,.204),(x,d+.069,.714,.213,.209),(x,d+.239,.347,.204,.141),(x,d+.388,.174,.261,.083),(x,d+.562,.151,.132,.067)],15,.083)
  volume([(-.284,-.363,1.824,.138,.137),(-.463,-.27,1.73,.131,.117),(-.569,.042,1.477,.09,.108),(-.539,.396,1.523,.076,.064),(-.531,.461,1.539,.087,.087)])
  volume([(.37,-.424,1.831,.156,.153),(.496,-.442,1.55,.143,.163),(.614,-.271,1.238,.132,.112),(.501,.087,1.269,.062,.071),(.408,.186,1.216,.076,.063)])
  f.section(-.764,-.287,[(.302,.905+z),(.406,.894+z),(.534,1.512+z),(.406,1.54+z)],'patinated')
  for i in range(6):
   off=i*.05
   m.pipe([f.pos(.292,-.494,z+1.938),f.pos(.313,-.19,z+1.889-off),f.pos(.171,-.085,z+1.569-off),f.pos(-.282,.007,z+1.361-off)],.034,'patinated',6)
  for i in range(5):m.ball(f.pos(-.236+(i-2)*.049,.879,z+.153),.027,'brass',6,4)
  f.sign('H U M E',0,.942,z-.587,1.173,.182,'bronzebase',font='roman')


def french_institute(out,root):
 path=out.group(root+' / 03   Lothian Chambers','Three bay return to Lawnmarket, Ionic portico to George IV Bridge and the projecting Venetian windows to Parliament Square.',HES='LB27674',OSM='42407061')
 shape=polygon(42407061).simplify(.073);cornice=103.324
 with out.begin(path,'French Institute  ·  rusticated basement and ashlar')as m,out.begin(path,'Venetian bays   ·   ionic order and pediments',.008)as j,out.begin(path,'Parapet, flag and high vents')as r:
  for f in facades(m,shape):
   x,y=f.at(f.L/2);L=f.L;mid=L/2;g=f.swap(j)
   front=y<330.
   east=f.uy<-.85 and x<86.
   west=f.uy>.85 and x>109.8
   advanced=front and 94.3<x<102.3
   hero=front or east or x<93. and y<338.
   holes=[]
   if L>2.72:
    n=1 if front or west else 3 if east else max(1,round(L/2.922))
    if y>364:n=4
    W=L/n
    for i,a in enumerate(row(L,n)):
     entry=west and 343.<y<346
     low=89.632 if front else 88.92
     if not entry:
      reveal(g,holes,a,low,1.38,92.59-low,'sash','glass',(3,4),'dressdark')
      keyblock(g,a,92.6,1.38,.206)
     else:
      z=ground(g.at(a,.522))
      holes.append(Polygon(arcwindow(a,z-.23,2.145,91.535)))
      g.block(a-1.188,a+1.188,z-.383,92.668,-.734,-.321,'ink')
      g.windowframe(a,z,1.942,3.115,.138,-.396,-.212,'oak')
      for sign in [-1,1]:
       u=a+sign*.46
       g.block(u-.354,u+.353,z+.522,91.281,-.274,-.213,'glass')
       giant(g,a+sign*1.289,.317,z,93.262-z,.454,'dress',False,True)
      g.block(a-1.354,a+1.354,z-.5,z+.07,-.729,.774,'step')
      crest(g,a,93.261,3.85,1.022,.411,'dress',1,True)
     if east or advanced:
      # Venetian triple with actual arched head, voussoir surround and transoms
      width=1.484;b=95.294;k=98.185
      holes.append(Polygon(arcwindow(a,b,width,k)))
      g.block(a-.751,a+.751,b,98.969,-.242,-.205,'glass')
      g.windowframe(a,b,width,k-b,.072,-.257,-.106,'sash')
      g.tube(arc(a,k,.71,14),-.133,.04,'sash',5)
      for u in [a-.263,a+.263]:g.block(u-.023,u+.023,b,k,-.204,-.141,'sash')
      for u in seq(b+.503,k-.469,4):g.block(a-.74,a+.74,u-.025,u+.027,-.211,-.14,'sash')
      for u in seq(0,pi,6)[1:-1]:
       g.rod((a,-.138,k),(a+.712*cos(u),-.138,k+.712*sin(u)),.024,'sash',5)
      g.tube(arc(a,k,.86,15),.096,.111,'dress',7)
      for s in [-1,1]:
       reveal(g,holes,a+s*1.372,b,.611,k-b,'sash','glass',(1,5),'dress')
       giant(g,a+s*.916,.078,b-.055,k-b+.086,.242,'dress',False,True)
      g.block(a-1.893,a+1.893,b-.113,b,-.166,.235,'dress')
     else:
      reveal(g,holes,a,95.036,1.359,3.155,'sash','glass',(3,5),'dress',1)
      for sign in [-1,1]:
       u=a+sign*.772
       for y2 in [95.38,96.562,97.684]:
        g.block(u-.187,u+.187,y2,y2+.28,.033,.133,'dress',.864,.154)
      crest(g,a,98.493,2.14,.674,.186,'dress',0,i%2==0)
     reveal(g,holes,a,100.165,1.227,1.887,'sash','glass',(3,4),'dress',1 if hero else 0)
     if W>2.44:apron(g,a,94.032,1.827)
    if not west:
     for a in [.268,L-.268]:giant(g,a,.124,94.239,8.182,.493,'dress',True)
    if east:
     for a in [W,2*W]:
      for u in [a-.413,a+.413]:giant(g,u,.194,94.188,8.226,.584,'dress',True,True)
    if advanced:
     crest(g,mid,103.741,L+.42,1.979,.491,'dressdark',1)
     for a in [1.114,L-1.114]:giant(g,a,.272,94.211,8.243,.642,'dress',True,True)
     for a in [.844,L-.844]:pipe(g,a,88.812,93.804,.108)
   shell(f,82.266,104.097,holes,'stone'if hero else 'courses',1.087,.041,real=front)
   if L>2.1:rustication(g,88.694 if front else 87.521,93.519,holes,1.441)
   mould(g,-.12,L+.118,93.404,1.174,'dressdark',.013,'belt',.88,.186)
   mould(g,-.146,L+.134,94.393,1.166,'dress',.096,'string',.944,.137)
   g.block(-.022,L+.029,102.424,103.117,-.028,.109,'dressdark',.943,.161)
   mould(g,-.109,L+.128,102.412,.666,'dress',.101,'string')
   if L>2.0:tooth(g,0,L,103.171,round(L/.382),'dressdark',.205,.217,.12)
   parapet(g,cornice,-.134,L+.145,'dressdark',L>2.7 and not advanced,.095,1.209)
   if L<=2.7:
    g.block(-.107,L+.114,103.988,104.865,-.196,.122,'dressdark')
  f=j.wall((109.886,339.107),(110.319,348.888))
  for u in seq(.468,f.L-.468,3):giant(f,u,.774,94.143,8.37,.852,'dress',True,True)
  f.block(-.518,f.L+.518,102.491,103.495,-.076,1.402,'dressdark')
  mould(f,-.628,f.L+.627,103.366,1.204,'dressdark',1.37,'cornice')
  crest(f,f.L*.5,104.002,f.L+1.284,2.445,1.52,'dressdark',1)
  f.block(-.544,f.L+.516,93.739,94.183,-.614,1.471,'dressdark')
  f.block(-.59,f.L+.587,94.16,94.268,-.477,1.496,'coping')
  for u in row(f.L-1.45,3,.725):apron(f.sub(0,f.L,1.194),u,94.224,2.787)
  r.solid(shape.buffer(-.108),103.819,104.083,'lead',.743,.177)
  w=r.wall((90.782,329.616),(107.545,328.571))
  w.block(1.927,w.L-1.448,104.044,105.174,-27.374,-2.124,'ashlar')
  w.block(1.868,w.L-1.408,105.137,105.254,-27.466,-2.037,'coping')
  w.block(-5.916,2.114,104.027,106.144,-20.757,-10.177,'ashlar')
  w.block(-6.022,2.166,106.113,106.232,-20.848,-10.075,'coping')
  for u,d in [(3.471,-5.531),(10.433,-6.225),(11.744,-22.368),(-4.671,-13.311)]:
   stack(w,u,d,105.116,107.291,1.353,.701,2,'smoke',0)
  pole(r,(87.018,343.983),106.154,110.321,1.789)
