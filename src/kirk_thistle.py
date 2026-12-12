"""Lorimer's Thistle Chapel, south of the choir.
Integral tapered plinth, seven-sided east end, distinct rooms, ante-chapel,
separate light openings, wall and buttress masonry, crown and belfry.
"""
from kirk_annex import *
from kirk_shrine import gablet
from orders import shield

CH=[(-19.55,25.159),(-29.597,25.159),(-31.469,23.333),(-31.469,20.699),(-29.596,18.856),(-19.55,18.856)]
INSET=[(-19.36,19.01),(-19.36,25.958),(-17.445,25.986),(-17.445,23.732),(-18.211,23.718),(-18.38,20.59)]
ZE=86.841
DARK='kirk_soot'

def escutcheon(f,x,y,d,w,h,which=0,ma=TR):
 # Shaped heraldic relief, stiff-leaf border, individually formed coronet.
 # The principal crosses are literal. The remaining badges are variants
 # modelled from ordinary charges, not reconstructions of individual arms.
 def body(m):
  g=f.swap(m)
  shape=[(.0,-.503),(.234,-.384),(.379,-.232),(.438,.012),(.451,.413),(.242,.387),(.0,.472),(-.248,.388),(-.451,.424),(-.443,.017),(-.386,-.213),(-.226,-.37)]
  p=[(x+w*u,y+h*v)for u,v in shape]
  g.extrusion(p,d-.065,d+.035,ma,.941,.157)
  g.tube(p,d+.032,w*.035,DR,6,.937,.221,True)
  # Framing beads and prominent charges.
  def bar(s,e,r=1.):
   g.beam((x+w*s[0],y+h*s[1]),(x+w*e[0],y+h*e[1]),d+.029,d+.077,w*.074*r,ma,.963,.187)
  if which==0:
   for i in (-1,1):bar((-.278*i,-.291),(.344*i,.358),1.23)
  elif which==1:
   bar((0,-.401),(0,.398),1.159);bar((-.38,0),(.38,0),1.179)
  elif which==2:
   for i in (-1,1):bar((-.327*i,-.095),(0,.196),1.358)
   for u,v in [(-.238,.192),(.238,.192),(0,-.191)]:foliage(g,x+u*w,y+v*h,d+.069,.087*w,ma,1.078)
  elif which==3:
   for i in (-1,0,1):
    bar((-.267,.183*i),(.267,.183*i),.716)
   bar((-.271,-.268),(.313,.27),.84)
  elif which==4:
   rosette(g,x,y+.036,d+.079,w*.31,ma,.933)
  elif which==5:
   for u,v in [(-.187,.198),(.187,.198),(0,-.119)]:
    g.rod((x+w*u,d+.029,y+h*v),(x+w*u,d+.083,y+h*v),w*.106,ma,8,.979,.184)
  else:
   pts=bez([(x-.034*w,y-.31*h),(x-.327*w,y+.202*h),(x+.273*w,y-.082*h),(x-.043*w,y+.304*h)],11)
   g.tube(pts,d+.061,w*.063,ma,6,.907,.236)
   for sign in (-1,1):
    u=x+sign*.228*w
    g.rod((x,d+.038,y),(u,d+.063,y-.033*h),w*.058,DR,6)
    foliage(g,u,y,d+.069,w*.126,ma,1.02,4)
  # Coronets over the escutcheons.
  u=y+h*.586
  g.block(x-.325*w,x+.325*w,u-.039,u+.036,d-.064,d+.063,ma,.917,.216)
  for sign in (-2,-1,0,1,2):
   q=x+.148*w*sign
   g.rod((q,d+.031,u+.009),(q+.017*sign,d+.056,u+.158*h),w*.044,ma,5,.956,.223,r2=w*.029)
   m.ball(g.pos(q+.017*sign,d+.062,u+.154*h),.042*w,DR,6,3,.979,.19)
  for sign in (-1,1):
   v=x+sign*.508*w
   g.rod((x+sign*.241*w,d+.034,y-.438*h),(v,d+.067,y-.156*h),.025,DK,5)
   for i in range(4):
    z=y+(.156*i-.22)*h
    a=v+w*.073*sign*sin(.871*i)
    g.rod((a,d+.031,z-.075*h),(a-.043*w*sign,d+.051,z+.101*h),w*.038,DK,5,.914,.122,r2=.061*w)
  g.block(x-w*.442,x+w*.446,y-.603*h,y-.53*h,d-.109,d+.063,SM,.937,.243)
 joint(f.m.out,f.m.path,('crest',which,w,h,ma),'Carved arms  ·  '+str(which),f.pos(x,d,y),f.angle,body)

def demi(f,x,z,d,w=.636,kind=0,ma=DK):
 # The carved demi-angels in the cornice. Wings rise on either side of
 # the central figure; the lower part is concealed by the escutcheon.
 def body(m):
  g=f.swap(m)
  def at(u,y,v):return g.pos(x+w*u,d+w*y,z+w*v)
  m.ball(at(0,.158,.013),.218*w,ma,8,5,.919,.157,rz=w*.312)
  m.ball(at(0,.172,.315),.153*w,ma,9,5,.976,.214,rz=w*.196)
  m.ball(at(0,.307,.323),.038*w,ma,6,3,1,.183,rz=.058*w)
  for side in (-1,1):
   u=x+side*w*.079
   m.ball(at(side*.062,.302,.362),.024*w,SM,5,3,.84,.182,rz=.014*w)
   for i in range(3):
    m.ball(at(side*(.041+i*.046),.226,.472-.031*i),.062*w,ma,6,4,.852,.247)
   # Four tapered feathers to each wing, then hands holding the device.
   for i in range(4):
    s=(side*(.667+.151*cos(.771*i)),.079,.376-.179*i)
    m.rod(at(side*.115,.054,.086),at(*s),.12*w,ma,6,.933,.253,r2=.044*w)
    m.rod(at(side*.17,.147,.117),at(s[0],.09,s[2]),.023*w,DR,5,.926,.187,r2=.033*w)
   m.rod(at(side*.184,.158,.075),at(side*.234,.429,-.051),.077*w,ma,7,.927,.219)
   m.ball(at(side*.251,.417,-.047),.073*w,DR,6,4,.959,.141)
  if kind:
   q=[(-.573,.161),(-.381,.104),(0,.097),(.446,.153),(.592,.229),(.513,-.024),(.118,-.103),(-.459,-.137)]
   g.extrusion([(x+a*w,z+(b-.17)*w)for a,b in q][::-1],d+w*.316,d+w*.408,ma,.964,.148)
  else:
   p=[(0,-.478),(.14,-.378),(.211,-.241),(.228,.056),(0,.059),(-.231,.058),(-.211,-.238),(-.133,-.381)]
   q=[(x+u*w,z+v*w)for u,v in p]
   g.extrusion(q,d+.246*w,d+.428*w,ma,.964,.172)
   g.tube(q,d+.423*w,.033*w,ma,5,.93,.182,True)
   for sign in (-1,1):g.rod((x-.135*w*sign,d+.43*w,z-.286*w),(x+.171*w*sign,d+.43*w,z+.012*w),w*.017,DR,5,.997,.164)
 joint(f.m.out,f.m.path,('demi',w,kind,ma),'Angel corbel  ·  '+str(kind),f.pos(x,d,z),f.angle,body)

def abutment(m,p,b,label='',small=False):
 # A gently battered pier, three weatherings, gable with finial at the parapet.
 r=.763 if small else .918
 d=1.201 if small else 1.368
 f=face(m,p,b,0,r);x=r*.5
 def body(t):
  g=f.swap(t)
  split_z(g,x,ZE-.713,88.437,r+.097,-.427,d+.084,'stug',.349,3,.372)
  plinth(g,x,(d-.249)*.5,87.588,r+.164,d+.628,.366,DARK,.911,.297)
  plinth(g,x,(d-.251)*.5,88.146,r+.105,d+.632,.423,DARK,.899,.374)
  for i,(z,h,s,e)in enumerate([(88.536,92.638,1.,.926),(92.776,95.634,.926,.819),(95.843,98.068,.819,.736),(98.217,99.272,.736,.722)]):
   # Taper each course back in plan rather than scaling a single giant prism.
   rows=seq(z,h,max(1,round((h-z)/.407)))
   for j,(u,v)in enumerate(zip(rows,rows[1:])):
    sy=s+(e-s)*j/(len(rows)-1)
    slope=.336*(i/3)
    front=d*sy-slope
    g.block(x-.5*r*sy,x+.5*r*sy,u+.004,v-.004,-.267,front,AS,.954+.158*sin(j*3.73+i),.214+.068*cos(j*1.117))
   if i<3:
    area=d*e-.336*(i/3)+.279
    plinth(g,x,area*.5-.249,h-.041,r*s*1.055,area+.136,.321,SM,.873,.349,[(0,.942),(.127,1.041),(.296,1.042),(.415,.997),(.961,.834),(1,.821)])
  edge=d*.712-.29
  # Gabled face on the angle, with a tiny pierced trefoil below the crockets.
  h0=99.232
  P=[(x-r*.397,h0),(x+r*.397,h0),(x,h0+.591)]
  g.extrusion(P,-.216,edge,DK,.901,.326)
  g.poly(quatrefoil(x,h0+.181,.153,3),edge-.033,edge+.023,SM,.829,.27)
  for i in [0,1]:
   g.beam(P[i],P[2],-.057,edge+.112,.115,DK,.914,.274)
   for u in [.063,.413,.72]:
    v,y=lerp(P[i],P[2],u)
    bloom(t,g.pos(v,edge+.036,y+.075),g.angle+(pi if i==0 else 0),.157,SM,.911,.293,0)
  crest_finial(t,g.at(x,edge+.011),g.angle,h0+.511,.582,SM,.866,1)
  for y in (93.148,95.894,98.113):
   k=d*.673 if y<95 else d*.514
   g.block(x-r*.349,x+r*.349,y,y+.085,k-.191,k+.056,DK,.873,.331)
 joint(m.out,m.path,('chapel pier',small),'Battered buttress  ·  gable and crockets',(*p,ZE),b,body)
 if label:
  escutcheon(f,x,93.039,d*.905-.11,.516,.644,1 if label=='ANNE'else 0,TR)
  f.sign(label,x,d*.902-.017,92.714,.612,.089,DK,font='carved',extrude=.014)

def vent(f,x):
 # The little projecting dormer in the battered plinth is now glazed.
 def body(m):
  g=f.swap(m)
  y=88.779
  c=[(x-.136,y),(x+.139,y),(x+.142,y+.341),(x,y+.578),(x-.141,y+.347)]
  g.extrusion(c,.436,1.098,'glazing',.786,.252)
  g.tube(c,1.112,.049,SM,5,.917,.216,True)
  for i in (-1,1):
   g.rod((x+i*.148,1.101,y),(x+i*.156,1.087,y+.361),.051,DK,6,.935,.268)
   g.beam((x+i*.223,y+.314),(x,y+.666),.167,1.193,.124,SM,.933,.329)
  g.rod((x,1.128,y+.018),(x,1.122,y+.493),.016,'rail',5)
  g.rod((x-.141,1.126,y+.243),(x+.137,1.126,y+.243),.016,'rail',5)
  crest_finial(m,g.at(x,1.09),g.angle,y+.581,.317,SM,.883,0)
 joint(f.m.out,f.m.path,('chapel','vent'),'Low ventilator  ·  glazed',f.pos(x,0,88.779),f.angle,body)

def basement(f,a,b,x):
 # The battered wall stands on a separate series of deep moulded courses.
 # Adjacent segments meet inside their shared buttress.
 z=ZE
 f.block(a,b,z-.641,88.324,-.512,1.316,'stug',.847,.327)
 layers=[(86.995,.191,1.533),(87.286,.172,1.487),(87.607,.208,1.453),(88.012,.161,1.419),(88.29,.143,1.389)]
 for y,h,d in layers:
  f.section(a,b,[(-.313,y-.162),(d-.132,y-.147),(d,y-.092),(d,y+.018),(d-.052,y+.032),(d-.106,y+h),(-.313,y+h)],DARK,.842+.061*cos(y*4.021),.364)
 for j,(y,Y)in enumerate(zip(seq(88.326,89.802,5),seq(88.326,89.802,5)[1:])):
  d=1.319*(1-(y-88.326)/1.479)
  D=1.319*(1-(Y-88.326)/1.479)
  f.section(a,b,[(-.137,y-.013),(d+.048,y+.005),(D+.048,Y-.004),(-.137,Y-.004)],DARK,.866+.055*cos(j*3.),.371)
  f.rod((a,d+.024,y-.001),(b,d+.024,y-.001),.028,SM,6,.812,.294)
 vent(f,x)

def cornice(f,a,b,high=101.427,angle=False):
 # Dense carved undercroft, punctuated by a deep joint above each buttress.
 string(f,a,b,100.201,None,0,False,SM)
 n=max(3,round((b-a)/.359))
 for j in range(n):
  u=a+(b-a)*(j+.5)/n
  if j in (0,n-1):continue
  foliage(f,u,99.907,.106,.152,TR,.826+.087*cos(1.17*j),6)
  if j%2:bloom(f.m,f.pos(u,.169,99.713),f.angle-pi/2,.197,SM,.931,.291,0)
 p=(a+b)/2
 f.block(a,b,100.367,high-.172,-.319,.026,AS,1.141,.231)
 f.beam((a,high-.163),(b,high-.163),-.407,.116,.094,DK,.929,.278)
 f.beam((a,high-.067),(b,high-.067),-.47,.177,.13,SM,.931,.322)
 for i in range(3):
  f.block(a-.014,a+.046,100.193+i*.231,100.378+i*.231,-.161,.079,SM,.869,.271)
 if not angle:demi(f,p,99.943,.128,.771)

def recesses(f,x,w,which):
 N=3 if w<1.792 else 4
 span=2.236 if N==4 else 1.986
 if w<1.24:span=1.477;N=3
 d=span/N
 g=f
 g.block(x-span*.51,x+span*.51,92.683,93.834,-.123,.078,SM,.789,.314)
 for j in range(N):
  u=x+d*(j-(N-1)/2)
  escutcheon(g,u,93.139,.128,.389 if d<.581 else .46,.689,(j*3+which)%7,DK)
 for j in range(N+1):
  u=x+d*(j-N*.5)
  g.rod((u,.123,92.632),(u,.123,93.732),.039,DK,7,.965,.213)
 g.section(x-span*.534,x+span*.534,[(-.21,92.662),(.247,92.664),(.26,92.723),(.17,92.812),(-.161,92.816)],DK,.969,.265)
 g.section(x-span*.551,x+span*.551,[(-.22,93.614),(.153,93.614),(.221,93.691),(.337,93.704),(.339,93.764),(.229,93.856),(-.239,93.851)],SM,.952,.296)

def shell(out,path):
 with out.begin(path,'Cullalo ashlar  ·  seven traceried lights')as m,out.begin(path,'Sloping plinth and cornice')as t,out.begin(path,'Royal escutcheons and carved parapet')as j:
  # Set out the long sides from the measured south buttresses. Shorten the
  # northern lights to clear the 15th-century portal of the antechapel.
  for i,(p,q)in enumerate(zip(CH,CH[1:])):
   f=wall(m,p,q);g=f.swap(t);h=f.swap(j)
   if i==0:
    X=[.51,3.651,6.813,f.L]
   elif i==4:
    X=[0.,3.235,6.377,9.545]
   else:X=[0.,f.L]
   ww=1.737 if i in (0,4)else 1.126 if i==2 else 1.47
   Y=93.826 if i!=4 else 94.697
   W=[Window((a+b)/2,Y,ww,99.028,1 if i==2 else 2,'thistle',1.127 if i==2 else 1.518)for a,b in zip(X,X[1:])]
   base=86.012 if i!=4 else 92.221
   coursing(f,base,100.591,[x.poly()for x in W],AS,'ashlar',1.148,baseZ=ZE,sills=[87.552,89.805,92.747,Y-.226,99.667],pipes=[],exposure=1.202,rich=1,bond=.33)
   if i==4:
    f.block(0,2.209,86.19,92.228,-.639,-.042,AS,.933,.267)
    split_z(g,1.457,86.184,92.226,1.478,-.493,.108,AS,.207,111,.442)
   for k,(a,b)in enumerate(zip(X,X[1:])):
    x=(a+b)/2
    W[k].model(g)
    if i!=4:
     basement(g,a-.173,b+.166,x)
     recesses(h,x,ww,2*i+k)
    cornice(h,a+.066,b-.066,101.341 if i==2 else 101.385,i==2)
    # Regular notches stop at a lower coping.
    if k or i in (1,2,3,4):
     h.block(a-.133,a+.133,100.729,101.074,-.412,.102,DK,.844,.219)
     h.block(a-.149,a+.147,101.034,101.131,-.429,.128,SM,.904,.25)
    if i in (0,4) and k<2:
     u=b
     abutment(j,g.at(u),g.angle-pi/2,'',False)
   if i==0:abutment(j,g.at(.481),g.angle-pi/2,'',False)
   if i==2:
    # The east parapet rises around a canopied sculpture of St Andrew.
    x=g.L/2
    for y,width in [(101.122,2.189),(101.642,1.658),(102.047,1.097)]:
     split_z(g,x,y,y+.61,width,-.524,.064,AS,.201,6,.341)
     g.beam((x-width/2-.012,y+.557),(x+width/2+.016,y+.557),-.526,.138,.117,SM,.904,.271)
    p=g.at(x,.198)
    g.m.lathe(p,[(99.808,.116),(99.91,.342),(100.04,.469),(100.138,.492),(100.179,.41)],DK,8,.889,.259,ANGLE+pi/8)
    g.poly(head(x,100.067,.748,102.277,.392),-.018,.097,SM,.817,.277)
    garment(g,x,.228,100.17,1.742,'abbot',8,TR)
    # Two symbolic fish and a heraldic saltire.
    for k in [-1,1]:
     m.ball(g.pos(x+.088*k,.502,101.147),.057,DR,7,4,1.013,.169,rz=.207)
     g.rod((x+.082*k,.513,100.977),(x+.078*k,.51,100.931),.011,TR,5,r2=.072)
    demi(g,x,99.788,.241,.749,1)
    g.sign('ST ANDRAEAS',x,.557,99.539,.641,.082,DR,font='carved',extrude=.01)
    gablet(g,x,101.997,1.069,.617,DK,SM,1)
    for side in (-1,1):
     u=x+.267*side
     demi(g,u,102.169,.278,.481,0)
     crest_finial(g.m,g.at(u,.31),g.angle,102.489,.528,SM,.942,1)
  # Deep radial abutments on all canted corners.
  for idx,ang in [(1,pi*.623),(2,pi*.869),(3,pi*1.127),(4,pi*1.377)]:
   abutment(j,xy(*CH[idx]),ANGLE+ang,('JAMES VII'if idx==2 else'ANNE'if idx==3 else''),True)
  # Asphalt-lined flat roof, perimeter flashings and low ridges at the joints.
  G=site(CH).buffer(-.167,join_style=2)
  m.solid(G,99.774,100.466,'graphite',.857,.236)
  for p,q in zip(G.exterior.coords,G.exterior.coords[1:]):
   t.rod((*p,100.495),(*q,100.495),.092,'lead',7,.829,.257)
  for i in range(1,6):
   x=-29.644+1.817*(i-.5)
   t.rod((*xy(x,19.048),100.487),(*xy(x,24.974),100.487),.024,'ridge',6,.748,.259)

def stairhead(out,path):
 with out.begin(path,'West gable  ·  crow steps and projecting window')as m,out.begin(path,'West window  ·  corbelling and leadwork')as t:
  f=wall(m,CH[-1],CH[0]);g=f.swap(t)
  x=f.L*.5-.137
  # The high west window breaks forward of the gable line.
  coursing(f,92.573,101.213,[],AS,'ashlar',1.104,baseZ=ZE,sills=[94.169,99.982],exposure=1.225,rich=0,bond=.397)
  for i in range(7):
   u=f.L*.5-.411*i
   y=101.184+.579*i
   split_z(g,f.L*.5,y-.046,y+.608,u*2,-.463,.013,AS,.183,3,.315)
   for j in (-1,1):
    v=f.L/2+j*(u-.222)
    g.block(v-.274,v+.274,y+.493,y+.661,-.542,.117,DK,.927,.277)
   if i==6:
    g.block(f.L/2-u,f.L/2+u,y+.494,y+.651,-.534,.101,DK,.912,.25)
  # Hexagonal cant under the window. The centre light is wider than either return.
  p0=f.at(x,.181)
  m.lathe(p0,[(93.539,.194),(93.823,.702),(94.178,1.01),(94.346,1.431),(94.409,1.57),(94.544,1.58)],DK,6,.968,.167,ANGLE+pi/6)
  for i in [-1,0,1]:
   b=f.angle-pi/2+i*pi/3
   a=face(m,p0,b,1.286,1.484)
   v=Window(.742,94.652,1.049,99.021,1,'thistle',.956)
   coursing(a,94.396,99.782,[v.poly()],AS,'ashlar',1.181,baseZ=94.221,sills=[94.616],exposure=1.184,rich=0,bond=.329)
   v.model(a.swap(t))
   string(a.swap(t),-.056,1.537,99.886,None,0,False,SM)
   demi(a.swap(t),.719,99.598,.136,.513)
  t.lathe(p0,[(99.773,1.628),(99.941,1.566),(100.794,.296),(100.866,.286)],SM,6,.933,.259,ANGLE+pi/6)
  for i in range(6):
   q=xyplus(p0,ANGLE+pi/6+pi*i/3,1.583)
   t.rod((*q,99.944),(*p0,100.961),.054,'lead',6)
  quart(g,f.L*.5,102.557,.566,.156,.169,4,DK,pi/2,1)
  rosette(g,f.L*.5,102.572,.147,.286,TR,.949)
 with out.begin(path,'Turnpike  ·  spirelet and cusped stair lantern')as m:
  p=xy(-19.19,24.88);r=1.263
  a=ANGLE+pi/8
  G=Polygon(ngon(*p,r,8,a))
  m.solid(G.buffer(-.023,join_style=2),86.066,104.086,'darkjoint',.768,.169)
  m.lathe(p,[(86.065,r+.213),(87.083,r+.217),(87.187,r+.249),(87.299,r+.249),(87.332,r+.187),(87.61,r+.176),(87.641,r+.218),(87.789,r+.214),(87.816,r+.107),(88.181,r+.088),(88.237,r+.164),(88.353,r+.16),(88.527,r+.008)],SM,8,.921,.357,a)
  for k,(u,v)in enumerate(zip(G.exterior.coords,G.exterior.coords[1:])):
   f=m.wall(u,v);x=f.L*.5
   if k not in (3,4):
    for i,(z,h)in enumerate(zip(seq(87.345,101.222,36),seq(87.345,101.222,36)[1:])):
     f.block(.002,f.L-.002,z+.004,h-.004,-.233,.018,AS,.94+.168*sin(k*1.888+i*2.061),.221+.077*cos(k*1.69+i*.573))
    if k%2==1:
     z=93.357+(k%3)*1.756
     f.block(x-.116,x+.118,z,z+1.283,.018,.044,'void')
     f.windowframe(x,z,.338,1.302,.078,-.068,.087,DK)
   # The head is expressed as a little ring of cusped lancets.
   f.block(.012,f.L-.012,101.172,104.219,-.231,.044,AS,.919,.267)
   f.poly(head(x,101.579,.669,103.674,.516),.042,.081,SM,.867,.279)
   arch_trim(f,crown(x,101.538,.642,103.682,.449),.123,.176,.237,DK,.932,2)
   cusp(f,x,103.163,.616,.477,.171,.074,DK,detail=1)
   p0=f.at(.051,.09)
   m.rod((*p0,101.238),(*p0,103.681),.062,DK,7,.956,.244)
   bloom(m,(*p0,103.81),f.angle-pi/2,.379,SM,.915,.313,1)
   string(f,-.064,f.L+.067,104.223,None,0,False,SM)
  for i in range(6):
   z=104.176+i*.271
   R=1.461-.211*i
   m.lathe(p,[(z,R),(z+.053,R+.019),(z+.318,R-.18)],'slate',8,.893+.116*sin(i*1.463),.266,a)
  for i in range(8):
   u=xyplus(p,a+i*pi/4,1.504)
   m.rod((*u,104.174),(*p,106.006),.039,'lead',6,.909,.263)
  crest_finial(m,p,a,105.799,.818,SM,.861,1)

def ante(out,path):
 shape=[(-27.437,18.893),(-27.437,13.207),(-19.434,13.108),(-19.484,18.913)]
 with out.begin(path,'Ante-chapel  ·  medieval arch and thirteen steps')as m,out.begin(path,'Royal Door  ·  mouldings, heraldic frieze and handrails')as t:
  f=wall(m,shape[0],shape[1]);g=f.swap(t)
  x=3.534;z=88.987
  y=91.253;r=1.122
  P=Polygon(arcwindow(x,z-.177,r*2,y,r,25))
  coursing(f,86.121,94.487,[P],AS,'ashlar',1.091,baseZ=86.774,sills=[89.241,92.671],exposure=1.198,rich=1,bond=.326)
  # The old round arch was reused when Lorimer rebuilt the vestibule.
  g.poly(P,-.709,-.454,'umber',.682,.262)
  for i in range(16):
   u=x-r+2*r*(i+.5)/16
   high=y+sqrt(max(.0,r*r-(u-x)**2))
   g.block(u-.066,u+.066,z-.079,high,-.447,-.321,'umber',.792+.069*cos(i),.227)
  for i in (-1,1):
   u=x+i*r*.5
   oak(g,u,z,r-.074,y-z-.026,-.211,6,0,'umber',i)
   g.rod((x+i*.031,-.192,z),(x+i*.031,-.192,y+r-.047),.027,'rail',7)
  for k in range(3):
   q=r+k*.153
   d=-.077+.151*k
   u=arc(x,y,q,23,0,pi)
   v=arc(x,y,q+.178,23,0,pi)
   voussoirs(g,u,v,SM,d,-.383,.941,.021)
   arch_trim(g,[(x+q,z-.081)]+u+[(x-q,z-.081)],.164,d+.073,.203,DK,.942,3)
   g.tube(arc(x,y,q+.158,24),d+.081,.043,SM,7,.884,.292)
  for side in (-1,1):
   u=x+side*1.651
   split_z(g,u,z-.327,y+.107,.333,-.314,.273,AS,.244,8,.361)
   plinth(g,u,.121,y-.177,.461,.556,.257,DK,.857,.261)
  stair(g,x,z,3.513,6.941,13,2.117,guards='sides',walls=True,abut=2.399)
  f.block(1.406,f.L,92.873,94.303,-.129,.136,DK,.881,.241)
  f.beam((1.405,92.986),(f.L,92.986),-.236,.237,.143,SM,.872,.266)
  string(f,1.273,f.L+.027,94.726,None,0,False,SM)
  demi(g,x,93.761,.128,.976,0,DK)
  for side in (-1,1):
   u=x+side*1.498
   escutcheon(g,u,93.527,.186,.701,.853,0 if side<0 else 1,DK)
   quart(g,u,93.578,.627,.223,.057,4,DK,pi/2,0)
   for j in (-1,0,1):
    v=x+side*.863;zz=93.584+j*.294
    foliage(g,v,zz,.162,.133,DK,.952,5 if j else 6)
  # Inner flashing and a weathered roof behind the parapet.
  flat(m,shape,94.027)
  f.block(.007,1.526,86.142,94.399,-.464,.038,AS,.957,.254)
  g=wall(t,shape[2],shape[3]);g.block(0,g.L,86.441,94.071,-.26,.016,AS,.863,.26)
  m.solid(site(INSET),92.312,92.884,RC,.921,.222)

def chapel(out,parent):
 path=out.group(parent+' / Order of the Thistle','Robert Lorimer, 1909–1911. Canted east end, heraldic carving, spiral-stair lantern and the ante-chapel with an older round-headed doorway.')
 shell(out,path);stairhead(out,path);ante(out,path)
 # The older Moray entrance also carries a demi-angel with an escutcheon.
 with out.begin(parent+' / Transepts and side rooms','Angel below the Moray oriel')as m:
  f=wall(m,(19.738,13.278),(19.726,20.018))
  demi(f,f.L*.464,94.233,.548,1.026,0,DK)
