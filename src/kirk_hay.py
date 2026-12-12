"""West door. Hay's recessed archivolts and Rhind's shallow reliefs are
built as architectural sculpture, so each part catches its own light in
raking views as well as from the centre of Parliament Square.
"""
from kirk_people import *
from shapely.geometry import LineString

CUT='kirk_portal'
LIGHT='kirk_alb'
DEEP='kirk_shadow'
BRONZED='kirk_imprint'
WARM='kirk_steps'
Y0=88.905
SPRING=Y0+2.342

def relief(g,x,d,z,e,a,tilt=0.):
 """Frame on the undercut face of one sloping moulding.
 Positive v heads away from the opening, h is clear of the stone ground.
 """
 c=cos(a);s=sin(a);j=sin(tilt);k=cos(tilt)
 def at(u,v,h):
  part=(v*k-h*j)*e
  return g.pos(x+c*u*e+s*part,d+(v*j+h*k)*e,z+s*u*e-c*part)
 return at

def openleaf(m,at,p,t,ma=CUT):
 # Enveloping cross section near the stem, a turned point and carved rib.
 rows=[]
 for i,(u,v,h,r)in enumerate(p):
  a=p[max(0,i-1)];b=p[min(len(p)-1,i+1)]
  N=norm((a[1]-b[1],b[0]-a[0]))
  rows.append([at(u+N[0]*r*q,v+N[1]*r*q,h+r*w)for q,w in ((-1,0),(.0,.61),(1,.0),(.0,-.61))])
 m.shell(rows,ma,t,.203)
def knot(m,at,v,t,ma):
 # Alternating carved designs on the outer and inner archivolts.
 def line(p,w,k=1.):m.pipe([at(*q)for q in p],w,ma,5,t*k,.149)
 if v%2:
  for s in [-1,1]:
   line([(-.41,.396*s,.137),(-.203,.167*s,.117),(-.074,.013*s,.159),(.121,-.214*s,.149),(.274,-.397*s,.136),(.411,-.36*s,.107),(.39,-.225*s,.113),(.294,-.203*s,.144)],.011*(1.04 if s>0 else .957))
   openleaf(m,at,[(-.147,.134*s,.073,.074),(-.219,.238*s,.123,.117),(-.206,.327*s,.151,.143),(-.114,.389*s,.164,.124),(-.054,.323*s,.137,.052)],t,ma)
   m.ball(at(.246,.258*s,.124),.013,ma,6,3,t,.233)
 else:
  for s in [-1,1]:
   openleaf(m,at,[(.383*s,.196*s,.079,.041),(.215*s,.329*s,.107,.095),(.003*s,.328*s,.144,.181),(-.16*s,.203*s,.184,.137),(-.184*s,.126*s,.142,.086)],t,ma)
   line([(-.484,.0,.105),(-.379,.236*s,.124),(-.281,.406*s,.124),(-.103,.447*s,.139),(.041,.357*s,.145),(.084,.214*s,.092)],.009,.937)
   line([(.0,.0,.138),(.12*s,.111*s,.167),(.17*s,.036*s,.212),(.062*s,-.122*s,.153)],.011)
  m.ball(at(.0,.0,.161),.023,ma,7,4,t,.182)
def rinceau(g,line,width,depth,angle,number,course):
 # Place the carved units at equal distances along the springing curve.
 # Increase the pitch a touch towards the outer orders.
 m=g.m;L=LineString(line)
 R=rng('stone plait',course,number)
 q=np.asarray(line)
 D=np.concatenate(([0.],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))))
 def at(s):return (np.interp(s,D,q[:,0]),np.interp(s,D,q[:,1]))
 for k in range(number):
  pos=(k+.5)/number*L.length
  x,y=at(pos);p=at(pos-.031);q1=at(pos+.031)
  a=atan2(q1[1]-p[1],q1[0]-p[0])
  place=relief(g,x,depth,y,width,a,angle)
  fresh=course==0 and k in (5,6,10)
  knot(m,place,course+k if course<2 else k if course==2 else 2,R.uniform(.896,1.183),LIGHT if fresh else CUT)
def order(g,x,y):
 # A solid stepped reveal. Four bands of undercut foliage are separated
 # by pale rolls and angular quirks, with another plain rib at the door.
 core=spring(x,y,1.229,1.883,46)
 def face_at(n):return -.846+n*.967
 sweep(g,core,[(0,-1.209),(.0,-.879),(.033,-.835),(.087,-.805),(.126,-.734),(.978,.081),(1.111,.164),(1.143,.139),(1.143,-1.209)],CUT,.862,.227)
 for n,d,r in [(.007,-.864,.028),(.044,-.843,.026),(.107,-.767,.037),(.136,-.736,.021)]:
  g.tube(inflate_path(core,n),d,r,CUT,7,.948,.167)
 # Split the casing at each voussoir. The original lighter corner stones
 # on the inner archivolt are modelled as small local replacements.
 for i in range(4):
  n=.237+.221*i
  d=face_at(n)
  arr=inflate_path(core,n)
  sweep(g,arr,[(-.086,d-.144),(-.085,d-.031),(-.067,d-.027),(-.047,d-.024),(.034,d+.046),(.068,d+.082),(.082,d+.084),(.081,d-.148)],DEEP,.645,.31)
  rinceau(g,arr,.162,d+.058,.732,36+6*i,i)
  for k in [-1,1]:
   u=n+.067*k
   g.tube(inflate_path(core,u),face_at(u)+.05,.019,CUT,7,1.023,.163)
 for i in range(5):
  n=.119+.221*i
  d=face_at(n)
  curve=inflate_path(core,n)
  sweep(g,curve,[(-.051,d-.103),(-.061,d-.025),(-.053,d+.031),(-.037,d+.033),(-.021,d+.074),(.001,d+.088),(.028,d+.084),(.056,d+.047),(.063,d+.053),(.065,d-.112)],CUT,1.017,.173)
  g.tube(curve,d+.071,.031,CUT,8,1.119,.134)
  g.tube(inflate_path(curve,.048),d+.05,.017,LIGHT,6,.948,.221)
  for j in range(0,len(curve),4):
   a,b=curve[max(0,j-1)],curve[min(j+1,len(curve)-1)]
   p=curve[j]
   k=norm((b[1]-a[1],a[0]-b[0]))
   A=shift(p,k,-.047);B=shift(p,k,.056)
   g.rod((A[0],d+.022,A[1]),(p[0],d+.101,p[1]),.005,DEEP,5,.993,.257)
   g.rod((p[0],d+.102,p[1]),(B[0],d+.066,B[1]),.005,DEEP,5,.877,.213)
 sweep(g,core,[(1.013,.01),(1.032,.171),(1.061,.233),(1.128,.281),(1.136,.306),(1.198,.316),(1.231,.266),(1.241,-.126),(1.036,-.131)],CUT,1.019,.197)
 g.tube(inflate_path(core,1.204),.308,.024,LIGHT,7,.981,.239)
def bundled(g,x,z):
 # Each side has seven shafts with individual wet toes, fillets, stone caps
 # and a rising throat which locks into the recessed orders overhead.
 y=SPRING
 for sign in [-1,1]:
  for j in range(7):
   n=j*.1726
   u=x+sign*(1.284+n)
   d=-.788+n*.976
   p=g.at(u,d)
   w=.077 if j!=6 else .088
   g.block(u-.107,u+.107,z-.134,y,-1.221,d-.021,CUT,.858,.264)
   seqs=[(z-.147,w*1.26),(z+.012,w*1.326),(z+.061,w*1.329),(z+.081,w*1.517),(z+.133,w*1.554),(z+.167,w*1.358),(z+.189,w*1.192),(z+.209,w*1.198),(z+.231,w*1.313),(z+.253,w*1.311),(z+.272,w),(y-.167,w),(y-.13,w*1.28),(y-.061,w*1.31),(y-.021,w*1.581),(y+.02,w*1.565)]
   g.m.lathe(p,seqs,LIGHT if j in (3,4) else CUT,12,1.056+.132*sin(j*2.362),.214)
   for k in range(1,5):
    h=z+.441*k
    g.m.lathe(p,[(h-.003,w),(h+.001,w+.002),(h+.007,w)],DEEP,12,.923,.26)
   # The lowest fretted frieze turns the corner around the capital.
   for a in [g.angle-pi+pi*j/4 for j in range(5)]:
    q=xyplus(p,a,.097)
    bloom(g.m,(*q,y-.104),a,.076,CUT,1.015,.232,1)
   g.m.lathe(p,[(y-.174,.071),(y-.16,.109),(y-.142,.113),(y-.119,.086)],LIGHT,11,.932,.219)
   g.m.lathe(p,[(y-.043,.089),(y-.022,.123),(y+.017,.136),(y+.061,.119),(y+.073,.1)],CUT,12,1.032,.23)
  # A pair of printed notices is protected in black-edged brass cases.
  u=x+sign*1.227
  q=g.at(u,-.932)
  f=face(g.m,q,g.angle if sign<0 else g.angle+pi,.0,.387)
  f.block(.0,.387,z+.843,z+1.323,-.082,.012,'iron',.944,.163)
  for k in (0,1):
   l=.017+k*.186
   f.block(l,l+.17,z+.854,z+1.293,.011,.019,'ivory',.893,.203)
   for j in range(9):
    h=z+1.267-.042*j
    f.block(l+.019,l+.147,h,h+.005,.018,.02,'graphite',.892,.183)
   f.sign('ST GILES',l+.087,.022,z+1.224,.148,.028,'umber',font='carved',extrude=.001)

def skids(f,x,z):
 # Skidmore iron in a grid of small pierced quatrefoils. The dark outer
 # hardware is pinned to the solid oak stiles and inset vertical boards.
 m=f.m
 d=-1.178;w=1.133;h=2.317
 R=rng('hinges')
 f.block(x-1.519,x+1.519,z-.181,z+h+.337,d-.362,d-.137,'blackroom')
 f.block(x-1.536,x+1.537,z-.272,z+.013,d-.446,-.421,'step',.87,.324)
 for side in [-1,1]:
  a=x+.657*side;l=a-w/2;r=a+w/2
  f.block(l-.036,r+.036,z-.046,z+h+.036,d-.184,d-.053,'umber')
  for j in range(9):
   b=l+j*w/9;c=l+(j+1)*w/9
   f.block(b+.002,c-.002,z+.014,z+h,d-.073,d,'kirk_oak',R.uniform(.866,1.293),R.uniform(.089,.271))
   f.block(b+.007,b+.013,z+.016,z+h-.012,d-.021,d+.005,'kirk_fumed',R.uniform(.731,.987),.19)
  for j in range(4):
   u=l+j*w/3
   f.block(u-.014,u+.014,z+.011,z+h-.001,d-.037,d+.022,'kirk_fumed',.942,.244)
   f.block(u-.005,u+.004,z+.039,z+h-.03,d+.006,d+.024,'iron',.839,.195)
  for k in range(7):
   u=z+.117+k*.344
   f.block(l+.004,r-.004,u-.064,u+.064,d-.032,d+.028,'kirk_fumed',.852+.087*cos(k*2.18),.317)
   f.block(l+.004,r-.004,u-.022,u+.022,d+.019,d+.037,BRONZED,.904,.16)
   for j in range(3):
    b=l+(j+.5)*w/3
    f.rod((b,d+.006,u),(b,d+.049,u),.019,BRONZED,7,.817,.224,r2=.014)
    for sign in [-1,1]:
     f.rod((b+.136*sign,d+.027,u),(b+.136*sign,d+.046,u),.012,'iron',6,.941,.241,r2=.006)
    if k==6:continue
    v=u+.172
    f.block(b-.161,b+.162,v-.004,v+.005,d-.006,d+.009,BRONZED,.814,.271)
    f.block(b-.004,b+.004,v-.126,v+.128,d-.006,d+.009,BRONZED,.894,.27)
    for sx in [-1,1]:
     for sy in [-1,1]:
      p=[(b,v),(b+sx*.102,v+sy*.013),(b+sx*.132,v+sy*.093),(b+sx*.098,v+sy*.104),(b+sx*.083,v+sy*.085),(b+sx*.101,v+sy*.063)]
      f.tube(p,d+.013,.0078,BRONZED,5,.901,.192)
      m.ball(f.pos(b+.116*sx,d+.008,v+.056*sy),.0094,BRONZED,6,3,.912,.184)
    f.rod((b,d+.008,v),(b,d+.026,v),.014,BRONZED,6,.718,.199)
   u0=l if side<0 else r
   f.rod((u0,d+.023,u-.064),(u0,d+.022,u+.057),.022,'iron',8,.883,.184)
  u=x+side*.261;v=z+1.142
  f.rod((u,d+.012,v),(u,d+.057,v),.069,'iron',16,.874,.233,r2=.045)
  f.rod((u,d+.043,v),(u,d+.093,v),.027,'brass',8,.781,.302)
  f.tube(ngon(u,v-.067,.072,20),d+.096,.012,BRONZED,7,.863,.204,True)
  f.rod((u,d+.026,v-.192),(u,d+.036,v-.192),.027,'railblack',8)
  f.rod((u,d+.031,v-.192),(u,d+.041,v-.192),.017,'brass',8,.747,.256)
  f.rod((u,d+.041,v-.19),(u,d+.043,v-.19),.009,'iron',6)
  f.windowframe(a,z+.005,1.217,2.321,.056,d-.283,d+.124,CUT,1.112,.174)
 # One central closed mullion, foot, curved bevels and carved capital.
 f.block(x-.083,x+.083,z-.099,z+h+.116,d-.281,d+.181,CUT,.923,.244)
 f.rod((x,d+.145,z+.123),(x,d+.145,z+h+.117),.066,CUT,8,.966,.197)
 for s in [-1,1]:f.rod((x+.061*s,d+.167,z+.117),(x+.061*s,d+.167,z+h+.015),.022,LIGHT,6,.913,.212)
 plinth(f,x,d+.051,z+.009,.31,.479,.173,LIGHT,.938,.251)
 foliage(f,x,z+h+.045,d+.193,.081,CUT,.961)

def saint(f,x,y,d):
 # St Giles and a hind on the inner tympanum. Scale and pose are those of
 # a small stone relief, not a freestanding figure. His right hand turns
 # over the hind's head and the other rests on the robes at the knee.
 g=Figure(f,y,.567,LIGHT,x,d)
 g.V([(.016,.026,.254,.188,.061),(.036,.031,.447,.277,.094),(.026,.051,.652,.252,.112),(.0,.049,.738,.197,.102),(-.045,.024,.887,.161,.117),(-.069,.036,1.043,.236,.111),(-.068,.053,1.105,.164,.093),(-.07,.076,1.154,.088,.0757)],18,3,.059,1.04)
 # Draped lap, diagonal folds and turned hem.
 g.back([
  [(-.187,.093,1.088),(-.079,.125,1.046),(.03,.153,1.034),(.129,.159,1.009),(.205,.132,.986)],
  [(-.188,.113,.879),(-.067,.177,.842),(.047,.177,.793),(.213,.206,.739),(.268,.193,.707)],
  [(-.172,.232,.663),(-.103,.311,.634),(.061,.326,.659),(.201,.277,.571),(.316,.231,.601)],
  [(-.142,.203,.477),(-.115,.252,.531),(.083,.29,.499),(.162,.268,.471),(.267,.211,.436)],
  [(-.159,.149,.271),(-.112,.21,.413),(.051,.236,.339),(.134,.225,.291),(.23,.177,.266)],
  [(-.157,.096,.156),(-.069,.183,.186),(.034,.191,.143),(.134,.148,.216),(.172,.073,.182)]],.981,N=22,M=24,ripple=.024,folds=4.26,edge=.016)
 for j in range(4):
  g.L([(-.129,.269,.666-.103*j),(-.038,.289,.587-.103*j),(.074,.306,.551-.103*j),(.204,.242,.601-.103*j)],.024,.907,CUT)
 g.V([(-.192,.069,1.062,.074),(-.301,.083,1.013,.086),(-.35,.097,.942,.081),(-.398,.107,.862,.077),(-.484,.179,.878,.046)],12,3,.067,.974)
 g.V([(.082,.074,1.012,.071),(.191,.066,.991,.087),(.294,.093,.863,.082),(.327,.135,.713,.092),(.294,.181,.691,.079)],12,3,.057,.933)
 g.V([(.298,.136,.729,.058),(.305,.187,.72,.056),(.258,.223,.699,.041),(.236,.248,.69,.03)],11,2,.028,.992)
 g.hand((-.412,.151,.884),(-.452,.16,.877),((-.512,.136,.836),(.662,-.631,.071)),1.,.818,1)
 g.hand((.237,.214,.71),(.239,.245,.677),((.192,.246,.601),(1.,.093,.462)),.964,.849,-1)
 g.V([(-.09,.052,1.115,.072),(-.102,.049,1.167,.071),(-.114,.054,1.203,.061)],10,2,.032,.953)
 g.head((-.127,.086,1.131),-.372,-.271,1.14,'duke',0)
 for sign in [-1,1]:
  g.L([(-.119+.109*sign,.087,1.156),(-.078+.191*sign,.124,1.079),(-.037+.139*sign,.163,.986),(-.063,.168,.908)],.026,.963,CUT)
  g.B((-.038+.11*sign,.203,.114),.061,.048,.904)
 g.V([(-.17,.152,1.181,.063),(-.157,.182,1.115,.069),(-.141,.188,1.047,.053),(-.145,.196,.967,.017)],11,3,.117,.911,CUT)
 g.L([(-.077+.182*sin(a),-.014,1.296+.182*cos(a)) for a in seq(0,tau,28)[:-1]],.018,1.063,LIGHT,6,True)
 # The hind at the saint's right. Fine legs cross the edge of the quatrefoil.
 herd=CUT
 g.V([(-.177,.167,.357,.042),(-.231,.143,.426,.106),(-.392,.14,.524,.121),(-.481,.148,.554,.099),(-.527,.144,.663,.072),(-.571,.132,.748,.054)],14,3,.033,.997,herd)
 g.V([(-.561,.15,.718,.049),(-.601,.176,.78,.059),(-.544,.176,.804,.058),(-.459,.164,.771,.047),(-.413,.156,.795,.023)],11,3,.029,1.061,herd)
 for i in [-1,1]:
  g.V([(-.453+i*.021,.155+i*.032,.519,.041),(-.417+i*.033,.177+i*.031,.399,.031),(-.343+i*.033,.205,.291,.023),(-.348+i*.028,.193,.224,.016),(-.312+i*.026,.187,.205,.012)],9,2,.021,.919,herd)
  g.V([(-.585,.159,.803,.019),(-.631+i*.041,.171,.854,.026),(-.657+i*.049,.178,.876,.005)],8,2,.014,.964,herd)
 g.B((-.552,.216,.798),.012,.012,.797,DEEP)
 g.B((-.421,.173,.793),.016,.011,.794,DEEP)
 g.L([(-.207,.143,.425),(-.271,.201,.347),(-.241,.237,.231),(-.194,.237,.117)],.024,.89,herd)

 # The open book lies against the saint's left forearm.
 for sign in [-1,1]:
  k=.032*sign
  P=Polygon([(x+.106+k-sign*.03,y+.371),(x+.106+k+sign*.026,y+.348),(x+.157+k+sign*.026,y+.394),(x+.167+k-sign*.032,y+.411)])
  f.poly(P,d+.099,d+.131,CUT,.896,.186)
  f.poly(P.buffer(-.004),d+.126,d+.143,LIGHT,1.048,.184)

def gospel(f,x,d,z,i):
 # The winged symbols are only 20 cm wide at the true scale.
 g=Figure(f,z,.116,CUT,x,d)
 quart(f,x,z,.124,d-.036,.028,4,LIGHT,detail=1)
 quart(f,x,z,.101,d-.027,.013,4,DEEP)
 for sign in (-1,1):
  for j in range(4):
   q=j*.179
   g.V([(sign*.114,.041,q-.336,.033),(sign*.376,.019,q-.266,.123),(sign*.553,-.072,q-.141,.073),(sign*.727,-.231,q+.028,.016)],6,1,.056,.912)
  g.V([(sign*.146,.019,-.173,.07),(sign*.188,.241,-.303,.086),(sign*.243,.237,-.479,.071),(sign*.178,.11,-.568,.061)],6,1,.026,.957)
 g.V([(.0,-.166,-.616,.05),(.0,-.051,-.411,.164),(.0,.056,.021,.236),(.0,.0,.304,.16),(.0,.014,.481,.061)],7,2,.149,1.092)
 g.B((.0,.112,.336),.189,.217,1.123,n=7,N=4)
 if i==3:
  g.V([(.0,.187,.334,.093),(.147,.318,.364,.082),(.288,.376,.277,.048),(.317,.292,.178,.021)],6,1,.038,1.091)
 else:
  g.V([(.0,.159,.427,.082),(-.021,.219,.311,.136),(-.012,.319,.134 if i==2 else .202,.104),(.021,.292,.087 if i==2 else .161,.042)],7,2,.031,.996)
 for s in [-1,1]:
  g.B((s*.089,.298,.334),.029,.021,.791,DEEP,6,3)
  if i==0:g.L([(s*.062,.187,.433),(s*.17,.11,.419),(s*.165,.156,.217),(s*.201,.237,.238)],.054)
  if i==1:
   for j in range(4):g.L([(s*.132,.132,.376-j*.061),(s*.237,.114,.347-j*.084),(s*.172,.159,.19-j*.081)],.061)
  if i==2:g.V([(s*.093,.078,.419,.081),(s*.313,.096,.417,.072),(s*.421,.134,.519,.061),(s*.437,.141,.689,.014)],7,2,.03,1.133)
def winged(f,x,y,d,side):
 # A half-length angel below each shoulder, with folded arms, feathered
 # wings laid behind the figure, and a pointed vesica for the inscription.
 g=Figure(f,y,.422,LIGHT,x,d)
 for s in (-1,1):
  for j in range(6):
   k=(j-2.5)*.119
   g.V([(s*.127,-.019,.77+k*.591,.02),(s*.271,.044,.784+k*.71,.054),(s*(.314+.042*cos(k*7)),.039,.771+k*.83,.061),(s*(.342+.043*cos(k*6)),.056,.686+k*.913,.047),(s*(.347+.034*cos(k*5)),.025,.592+k,.008)],8,2,.035,.876,CUT)
  g.L([(s*.131,.036,.949),(s*.274,.049,1.016),(s*.392,.034,.941),(s*.427,.017,.868)],.029,.976,CUT)
 g.V([(.0,.011,.054,.011,.018),(.0,.013,.192,.117,.058),(.0,.037,.383,.158,.074),(.0,.042,.654,.18),(.0,.061,.834,.179),(.0,.082,.925,.112),(.0,.076,.951,.064)],13,3,.068,1.083)
 g.head((-.009*side,.096,.925),-.211*side,-.061,1.36,'bare',0)
 g.V([(-.016*side,.049,1.259,.043),(-.018*side,.059,1.216,.117),(.0,.024,1.143,.136),(.0,-.068,1.017,.143)],11,2,.141,.939,CUT)
 for s in [-1,1]:
  g.L([(s*.08,.138,1.19),(s*.127,.084,1.091),(s*.145,.132,.984),(s*.103,.118,.944)],.026,.886,CUT)
  g.V([(s*.117,.056,.829,.071),(s*.188,.083,.777,.079),(s*.196,.104,.607,.077),(s*.127,.149,.561,.053),(s*.02,.19,.671+s*.037,.061),(-s*.092,.191,.757+s*.017,.036)],9,2,.066,1.037)
  g.V([(-s*.037,.197,.734+s*.027,.033),(-s*.089,.224,.762+s*.022,.047),(-s*.123,.21,.794,.028)],8,2,.092,1.098)
  g.L([(s*.046,.163,.729),(s*.094,.171,.619),(s*.147,.148,.54),(s*.143,.128,.402),(s*.043,.076,.222)],.017,.916,CUT)
  g.L([(s*.061,.153,.597),(s*.086,.19,.513),(s*.104,.148,.418),(s*.038,.131,.291),(.0,.104,.172)],.019,.947,CUT)
 g.L([(.181*cos(a),.021,1.104+.172*sin(a)) for a in seq(0,tau,23)[:-1]],.018,1.121,LIGHT,6,True)
 u=y+.312
 def mandorla(W,H):
  p=bez([(x,u-H),(x-W*1.38,u-H*.276),(x-W*1.318,u+H*.268),(x,u+H)],25)
  return p+[(2*x-b,t)for b,t in p[-2:0:-1]]
 for k,(w,h,th) in enumerate([(.188,.328,.023),(.258,.378,.022),(.277,.389,.017)]):
  band=mandorla(w,h)
  if k==0:f.poly(Polygon(band),d-.095,d-.039,DEEP,.948,.319)
  cell(f,band,d+.018,th,LIGHT,0)
 annulus=Polygon(mandorla(.263,.377)).difference(Polygon(mandorla(.188,.322)))
 f.poly(annulus,d-.094,d+.007,LIGHT,.997,.165)
 words='BLESSED ARE THE PURE IN HEART' if side<0 else 'BLESSED ARE THE MERCIFUL'
 guide=mandorla(.222,.357)
 L=LineString(guide+[guide[0]])
 # Individual relief capitals follow the two sides of the frame.
 for j,letter in enumerate(words):
  if letter.isspace():continue
  a=((j+.5)/len(words)*.799+.101)*L.length
  e=L.interpolate(a);p=L.interpolate(a-.009);q=L.interpolate(a+.009)
  theta=atan2(q.y-p.y,q.x-p.x)
  f.sign(letter,e.x,d+.014,e.y,.033,.036,CUT,font='carved',extrude=.007,tilt=theta)

def tympanum(f,x,y):
 d=-1.035
 f.poly(head(x,y+2.318,2.69,y+4.482,2.108),d-.398,d,CUT,.817,.268)
 cy=y+3.574
 clover=quatrefoil(x,cy,.51,4,pi/2,26)
 outline=list(clover.exterior.coords[:-1])
 f.poly(clover,d-.03,d+.023,DEEP,.889,.296)
 for a,t in [(1.136,.033),(1.098,.071),(1.019,.023),(.938,.026)]:
  cell(f,[(x+(u-x)*a,cy+(v-cy)*a)for u,v in outline],d+.114 if a>1 else d+.09,t,CUT if a>1.1 else LIGHT,1)
 saint(f,x+.038,y+3.163,d+.058)
 z=y+2.374
 # The little arch returns at the central mullion, turning into a sprig
 # at the cusp. Foliate tiles occupy the triangular residual stonework.
 for s in [-1,1]:
  v=x+.646*s
  winged(f,v,z+.048,d+.068,s)
  for j in [-1,1]:
   i=int(1+s)+int((j+1)/2)
   gospel(f,v+j*.379,d+.081,z+.159,i)
  a=bez([(v+.581,z-.043),(v+.624,z+.126),(v+.469,z+.332),(v+.306,z+.354)],13)
  b=bez([a[-1],(v+.285,z+.65),(v+.047,z+.731),(v,z+.873)],14)
  c=a+b[1:]
  p=c+[(2*v-u,h)for u,h in c[-2::-1]]
  for n,dep,w,ma in [(-.042,.126,.05,CUT),(.0,.149,.042,LIGHT),(.051,.078,.018,DEEP),(.097,.127,.057,CUT),(.122,.141,.019,LIGHT)]:
   roc(f,inflate_path(p,n),w,d+dep,ma,1.042,.177,False,1)
  sp=inflate_path(p,.136)
  for j in range(2,len(sp)-2,5):
   a,b=sp[j]
   foliage(f,a,b,d+.07,.044,CUT,1.143)
  crest_finial(f.m,f.at(v,d+.096),f.angle,z+.949,.244,CUT,1.011,0)
  f.section(v-.574,v+.58,[(d-.127,z-.067),(d+.061,z-.067),(d+.112,z-.042),(d+.113,z-.026),(d+.074,z+.017),(d-.066,z+.017)],LIGHT,.981,.204)
  ring=Polygon([(v-.602,z-.076),(v+.602,z-.076)]+c+[(2*v-u,h)for u,h in c[-2::-1]]).buffer(.114)
  upper=head(x,z,2.443,y+4.244,1.882)
  for j in range(14):
   base=z+.188+.116*j
   for i in range(10):
    u=x+s*(.049+.132*i+.066*(j%2))
    sample=Point(u,base)
    if ring.contains(sample)or clover.buffer(.052).contains(sample)or not upper.contains(sample):continue
    lo=[(u-.066,base),(u,base+.059),(u+.066,base),(u,base-.059)]
    f.tube(lo,d+.017,.007,CUT,5,.949,.201,True)
    foliage(f,u,base,d+.006,.043,CUT,1.158,4)
 bloom(f.m,f.pos(x,d+.094,y+2.614),f.angle-pi/2,.126,CUT,.863,.218,1)
 f.rod((x,d+.084,y+2.627),(x,d+.071,y+2.969),.023,CUT,7,.981,.181)

def caps(f,x,y,w,h,short=False):
 # A canopy has an ogee shell with a trefoil opening, crockets, three
 # thin front shafts with independent bases, and one turned corbel.
 foot=.39 if short else .0
 h-=.084
 e=y+foot
 g=ogive(x,y+h-w*.529,w*.887,w*.535,9)
 p=[(x+w*.4435,e+.016)]+g+[(x-w*.4435,e+.016)]
 f.poly(Polygon(p),.112,.204,DEEP,.616,.315)
 roc(f,p,.072,.318,CUT,1.067,.231,False,1)
 arch_trim(f,g,.037,.312,.128,CUT,.944,2)
 cusp(f,x,y+h-w*.574,w*.816,w*.477,.343,.036,LIGHT,detail=1)
 for k in [-1,1]:
  col=x+k*w*.481
  base=e+.019;top=y+h-w*.551
  at=f.at(col,.364)
  f.m.lathe(at,[(base+j*(top-base),r) for j,r in ((.0,.042),(.064,.047),(.103,.029),(.153,.022),(.839,.023),(.849,.037),(.869,.037),(.913,.042),(.971,.051),(1.012,.055))],CUT,8,.997,.216)
  f.m.lathe(at,[(top-.081,.037),(top-.064,.051),(top-.047,.046)],LIGHT,8,1.139,.17)
  bloom(f.m,(*at,top-.039),f.angle-pi/2,.065,CUT,.951,.266,1)
  for i in range(2):
   u=x+k*w*(.301-.173*i)
   v=y+h-w*(.157-.107*i)
   bloom(f.m,f.pos(u,.329,v),f.angle+pi*.5*(k-1),.081,CUT,.951,.213,0)
  f.rod((col,.365,top+.011),(col-.138*k,.366,y+h-.101),.021,CUT,6,1.076,.238)
 crest_finial(f.m,f.at(x,.298),f.angle,y+h-.028,.322,CUT,1.049,1)
 p=f.at(x,.372)
 f.block(x-.091,x+.091,e-.024,e+.102,.107,.376,CUT,.893,.211)
 f.m.lathe(p,[(e-.029,.093),(e+.013,.115),(e+.068,.141),(e+.082,.167),(e+.104,.171),(e+.12,.166),(e+.143,.184)],CUT,8,.911,.182)
 for u in [-.091,.0,.091]:foliage(f,x+u,e+.055,.514-.47*abs(u),.052,LIGHT,1.106)
def bible(g,u,d,z,delta=.0):
 for side in [-1,1]:
  def p(w,t,a):return g.at(u+side*w,d+.06*w+a+delta*side*w,z+t-.052*w)
  for i,ma in enumerate((CUT,LIGHT)):
   lo=.0 if i==0 else .008
   hi=.115 if i==0 else .106
   h=.084 if i==0 else .072
   a=-.021 if i==0 else .003
   g.m.shell([[p(lo,-h,a),p(hi,-h,a),p(hi,h,a+.014),p(lo,h,a+.014)],[p(lo,-h,a+.024),p(hi,-h,a+.024),p(hi,h,a+.038),p(lo,h,a+.038)]],ma,.958,.213)
  for s in [-1,1]:
   g.L([(u+side*.021,d+.048,z+.043*s),(u+side*.082,d+.059+delta*.076*side,z+.041*s-.008)],.005,.935,CUT)
def occupant(f,x,z,h,i):
 # Six monarchs and two seated queens, then four clerics. The small
 # statues read from the ground through different profiles and poses.
 queen=i in (3,4);clergy=i>7
 g=Figure(f,z,h,LIGHT,x,.323)
 R=rng('rhind',i)
 sway=R.uniform(-.027,.027)
 abbr=.222 if queen else 0
 front=.11 if queen else 0
 def hq(k):return k-abbr
 if queen:
  g.V([(.009,.111,.053,.124,.061),(-.004,.146,.127,.153,.073),(.033,.163,.242,.173,.066),(.044,.112,.261,.174,.067),(.013,.063,.366,.093,.069)],12,3,.085,.913)
  for k in [-1,1]:
   g.V([(.061*k,.014,.252,.093),(.09*k,.131,.257,.073),(.117*k,.197,.206,.076),(.132*k,.186,.138,.051),(.141*k,.213,.038,.044)],9,3,.061,1.032)
  g.back([[(-.164,.15,.357),(.031,.18,.327),(.163,.117,.331)],[(-.187,.254,.238),(.0,.283,.186),(.184,.256,.223)],[(-.128,.267,.087),(.009,.231,.035),(.151,.237,.139)]],.863,CUT,10,11,.009,3.8,.012)
 elif i in (0,2,5,7):
  for s in [-1,1]:
   g.V([(.093*s,.072,.416,.078),(.078*s,.063,.31,.073),(.093*s,.096,.231,.058),(.087*s,.101,.151,.048),(.104*s,.112,.054,.038),(.111*s,.168,.036,.046)],10,2,.055,1.015)
   g.B((s*.095,.141,.226),.033,.051,.941)
  g.V([(.011,.046,.311,.159,.099),(.006,.051,.437,.155,.139),(sway,.059,.554,.104,.107)],13,2,.057,.948,CUT)
 else:
  g.V([(.012,.033,.032,.213,.147),(-.019,.049,.152,.178,.119),(.017,.036,.391,.153,.116),(sway,.052,.518,.115,.092)],14,3,.109,1.031)
  for j in range(5):
   v=(j-2)*.067
   g.L([(v+.011,.133+.034*cos(j),.038+.018*abs(j-2)),(v*.897-.023,.158,.213),(v*.594,.153,.373),(sway+.47*v,.119,.486)],.017,.921)
  for s in [-1,1]:g.B((s*.089,.164,.029),.044,.026,.934,CUT)
 g.V([(sway,.064,hq(.388),.135,.072),(sway,.048,hq(.547),.123,.092),(sway,.063,hq(.671),.139,.089),(sway,.055,hq(.741),.156,.095),(sway,.043,hq(.791),.069,.057),(sway,.044,hq(.838),.04,.031)],12,3,.061,1.027)
 g.back([[(-.168,.058,hq(.732)),(.009,.074,hq(.739)),(.168,.052,hq(.721))],[(-.198,.02,hq(.583)),(.011,-.026,hq(.547)),(.196,.004,hq(.536))],[(-.19,.051,.124),(.037,-.019,.039),(.238,.049,.074)]],.951,CUT,10,11,.011,3.67,.014)
 # Faces all look out towards the street, with a slight downward tilt.
 g.head((sway,.077,hq(.793)),R.uniform(-.287,.297),R.uniform(-.311,-.12),.718,'bare',0)
 if i in (0,7):
  g.V([(sway,.013,.872,.084,.086),(sway,.012,.921,.101,.106),(sway,.013,.976,.078,.061),(sway,.017,1.028,.009,.014)],10,2,.039,.964,CUT)
  g.L([(sway-.087,.092,.882),(sway,.172,.912),(sway+.086,.1,.882)],.017,1.089,LIGHT)
 elif i in (8,9):
  g.V([(sway,.032,.915,.095,.091),(sway,.033,.929,.114,.108),(sway,.022,.974,.083,.076),(sway,.025,.993,.014,.026)],9,2,.018,.829,CUT)
 elif i==10:
  g.V([(sway,.053,.926,.084,.086),(sway,.04,.997,.064,.074),(sway,.046,1.071,.014,.041)],10,2,.029,1.049,LIGHT)
 elif i!=11:
  p=f.at(x+sway*h,.323+.05*h)
  g.m.lathe(p,[(z+h*hq(t),w*h)for t,w in [(.918,.082),(.937,.083),(.946,.092),(.958,.089),(.978,.094)]],CUT,10,1.044,.193)
  for j in range(7):
   a=tau*j/7
   g.B((sway+.081*cos(a),.057+.081*sin(a),hq(.976)),.017,.029,1.114,n=6,N=3)
 for sign in [-1,1]:
  g.L([(sway+sign*.051,.082,hq(.921)),(sway+sign*.072,.057,hq(.869)),(sway+sign*.084,.071,hq(.819)),(sway+sign*.109,.043,hq(.772))],.031 if queen else .022,.931,CUT)
  g.L([(sway,.166,hq(.514)),(sway+sign*.081,.181,hq(.677)),(sway+sign*.069,.117,hq(.776))],.018,.941,CUT)
  aim=[(-.144,.186,.568),(.137,.221,.682)][int(sign>0)]
  if i==1:aim=(sign*.123,.203,.598)
  if i in (3,8,9,11):aim=(sign*.102,.209+front,.624)
  if i in (2,5,6):aim=(sign*.042,.18,.652-sign*.05)
  if i==4:aim=(sign*.119,.198,.577+.066*sign)
  if i==10:aim=(sign*.147,.193,.742-.066*sign)
  high=aim[2]-abbr
  g.V([(sway+sign*.084,.05,hq(.714),.056),(sway+sign*.144,.073,hq(.702),.057),(sway+sign*.171,.082,hq(.572),.047),(sign*.16,.112,hq(.519),.059),(*aim[:2],high,.037)],9,3,.087,1.023)
  g.B((aim[0],aim[1]+.016,high+.032),.032,.044,1.082)
 if i in (1,3,8,9,11):bible(g,.003,.179+front,hq(.676),R.uniform(-.337,.278))
 if i==6:
  g.L([(-.084,.166,.47),(.0,.173,.605),(.026,.154,.669),(.094,.171,.737)],.028,.941,CUT)
 if i==10:
  g.L([(.181,.181,.02),(.144,.198,.842)],.013,.928,CUT)
  g.L([(.097+.047*cos(t),.198,.844+.047*sin(t))for t in seq(.0,1.333*pi,12)],.012,.988,CUT)
 if i in (1,2,5,8,9,10,11):
  l=.119 if i==9 else .214
  g.V([(sway,.14,.839,.033,.014),(sway,.135,.79,.064,.03),(sway+.007,.154,.751,.05,.029),(sway+.016,.164,.519+l,.011,.019)],9,2,.109,.874,CUT)
 if i==11:
  for j in range(9):
   a=(j-4)*.311
   g.B((sway+.083*sin(a),.049+.089*cos(a),.776),.028,.039,.958,n=6,N=3)

def drip(f,x,z):
 # Curling lintel spouts at the feet of the three gablets.
 g=Figure(f,z,.36,CUT,x,.196)
 g.V([(.0,.0,.016,.291),(.0,.341,.101,.271),(.0,.569,.027,.191),(.0,.893,.145,.197),(.0,1.212,.21,.151),(.0,1.273,.183,.102)],11,3,.077,.966)
 g.V([(.0,.879,.129,.211),(.0,.907,.361,.237),(.0,.84,.536,.188),(.0,.822,.613,.072)],11,3,.141,.981)
 for s in [-1,1]:
  g.V([(s*.133,.773,.396,.089),(s*.208,.731,.568,.071),(s*.281,.746,.687,.019)],7,2,.113,.919)
  g.V([(s*.112,.129,.146,.112),(s*.209,.293,.273,.138),(s*.218,.462,.239,.112),(s*.23,.617,.021,.11),(s*.14,.621,-.296,.071),(s*.121,.761,-.321,.061)],8,3,.084,.968)
  g.B((s*.096,1.119,.354),.047,.043,1.063)
  g.B((s*.108,1.14,.356),.035,.026,.814,DEEP)
  g.L([(s*.047,1.067,.46),(s*.189,1.101,.39),(s*.201,.977,.206),(s*.146,.912,.104)],.047,.864)
 g.L([(-.161,.974,.121),(.0,1.068,-.057),(.0,1.212,-.039),(.0,1.223,.054)],.074,.858)
 g.V([(.0,.893,.131,.137),(.0,1.111,.091,.107),(.0,1.289,.113,.068)],8,2,.048,.741,DEEP)
def florid(f,x,z,w,h,side):
 # Small pitched gable, heraldic left and right, and central portrait.
 shape=Polygon([(x-w/2,z),(x+w/2,z),(x,z+h)])
 f.poly(shape,-.17,.183,CUT,.852,.238)
 for s in [-1,1]:
  a=(x+s*w*.5,z);b=(x,z+h)
  f.beam(a,b,.131,.289,.153,CUT,1.046,.218)
  f.beam((a[0]-s*.113,z),(x,z+h-.132),.164,.338,.053,LIGHT,.972,.191)
  f.beam((a[0]+s*.091,z+.013),(x,z+h+.122),.171,.338,.066,CUT,.981,.237)
  f.beam((a[0]+s*.154,z+.037),(x,z+h+.197),.193,.312,.073,CUT,.952,.238)
  A=lerp(a,b,.084);B=lerp(a,b,.94)
  rinceau(f,[A,B],.116,.297,.021,16 if side==0 else 10,2)
  for j in range(3 if side==0 else 2):
   d=(j+.603)/(3.527 if side==0 else 2.611)
   u,v=lerp(a,b,d)
   n=f.angle+pi*.5*(s-1)
   bloom(f.m,f.pos(u+.101*s,.217,v+.111),n,.18,CUT,1.042,.238,1)
   f.m.pipe([f.pos(u+sign*.192*s,.231,v+sign*.064+.139)for sign in [-.6,.0,.6]],.037,CUT,6,.923,.177)
 k=1 if side==0 else .826
 crest_finial(f.m,f.at(x,.182),f.angle,z+h+.013,k*.964,CUT,.957,1)
 if side:
  shield(f,x,z+h*.398,.201,w*.254,.426*h,CUT)
  if side<0:
   for s in (-1,1):f.rod((x-.144,.452,z+h*.397+s*.141),(x+.144,.452,z+h*.397-s*.141),.029,LIGHT,6,1.088,.21)
  return
 arch=spring(x,z+.047,.772,.873,26)
 f.poly(Polygon(arch),.139,.217,DEEP,.736,.191)
 f.tube(arch,.247,.052,CUT,8,.909,.197)
 arch_trim(f,inflate_path(arch,.061),.128,.298,.121,LIGHT,.976,2)
 # Relief head within a bed of trefoils.
 for t in seq(.05,pi-.05,8):
  u=x+.557*cos(t)
  v=z+.021+.601*sin(t)
  quart(f,u,v,.146,.261,.036,4,CUT,detail=0)
  foliage(f,u,v,.253,.082,LIGHT,.947,6)
 p=z+.219
 f.rod((x,.186,p),(x,.259,p),.31,CUT,11,.907,.204)
 f.tube(ngon(x,p,.298,21),.26,.027,LIGHT,6,.918,.228,True)
 g=Figure(f,p-.19,.871,LIGHT,x,.284)
 g.head((.0,.035,.043),.021,-.28,1.298,'bare',0)
 for a in seq(.038,pi-.038,8):
  g.L([(.153*cos(a),.019,.151+.143*sin(a)),(.197*cos(a),.067,.147+.194*sin(a)),(.231*cos(a),.041,.151+.174*sin(a))],.042,.982,CUT)
 for s in [-1,1]:
  g.L([(s*.062,.137,.112),(s*.082,.149,.051),(s*.067,.106,.019),(.0,.138,-.041)],.037,.941,CUT)
def west(out,parent):
 path=out.group(parent+' / West doorway','William Hay and John Rhind. Recessed oak doors, carved archivolts, angels and individual clerics, queens and kings.')
 p,q,*_=ENDS['west']
 z=Y0
 with out.begin(path,'Portal  ·  four inhabited archivolts',.002)as m:
  f=wall(m,p,q);x=f.L*.5
  order(f,x,SPRING)
 with out.begin(path,'West door  ·  bundled shafts and capitals',.003)as m:
  f=wall(m,p,q)
  bundled(f,x,z)
 with out.begin(path,'Oak and ironwork  ·  paired leaves',.002)as m:
  skids(wall(m,p,q),x,z)
 with out.begin(path,'Tympanum  ·  St Giles and the hind',.002)as m:
  tympanum(wall(m,p,q),x,z)
 with out.begin(path,'Rhind  ·  sills and spandrels',.004)as m:
  f=wall(m,p,q)
  inv=inflate_path(spring(x,SPRING,1.229,1.883,31),1.107)
  clear=Polygon([(inv[0][0],z-.071)]+inv+[(inv[-1][0],z-.071)])
  ext=box(x-3.331,z-.026,x+3.331,z+5.709).difference(clear)
  f.poly(ext,-.628,.132,DEEP,.863,.194)
  for i in range(9):
   b=z+2.345+.379*i
   for j in range(7):
    l=x-3.66+j*1.101+.216*(i%2)
    unit=box(l+.004,b+.003,l+1.096,b+.374)
    f.poly(unit.intersection(ext),.114,.173,CUT,.978+.083*cos(i*8.12+j*3.27),.156)
  for side in [-1,1]:
   b=x+side*2.875
   split_z(f,b,z-.083,z+2.334,.941,-.613,.298,CUT,.163,8,.364)
   f.block(b-.489,b+.489,z+2.232,z+2.392,-.277,.418,CUT,.993,.241)
   rinceau(f,[(b-.421,z+2.311),(b+.429,z+2.311)],.139,.416,.0,6,2)
   l=x+side*2.616;r=x+side*3.079
   u,v=sorted((x+side*2.014,x+side*3.319))
   f.section(u,v,[(.063,z+3.837),(.323,z+3.838),(.351,z+3.881),(.432,z+3.919),(.437,z+3.966),(.104,z+3.973)],LIGHT,.974,.204)
  L=x-3.318;R=x+3.318
  f.section(L,R,[(.041,z+5.564),(.273,z+5.567),(.306,z+5.593),(.398,z+5.639),(.403,z+5.774),(.361,z+5.807),(.117,z+5.812)],CUT,.983,.131)
  for t in [5.639,5.797]:f.rod((L,.412,z+t),(R,.412,z+t),.021,LIGHT,7,.996,.169)
  rinceau(f,[(L,z+5.708),(R,z+5.708)],.136,.407,.0,44,2)
 labels=['Alexander I','David I','Alexander III','St Margaret','Margaret Tudor','Robert the Bruce','James I','James IV','Gavin Douglas','John Knox','William Forbes','Alexander Henderson']
 for i,name in enumerate(labels):
  upper=i<8
  centre=i in (3,4)
  loc=(i-3.5)*.456+(-1.452 if i<4 else 1.452)if upper else[-3.077,-2.614,2.614,3.077][i-8]
  u=x+loc;y=z+3.966 if upper else z+2.392
  w=.456 if upper else .461;h=1.366 if upper else 1.281
  with out.begin(path,'Rhind  ·  '+name,.001)as m:
   f=wall(m,p,q)
   occupant(f,u,y+(.504 if centre else .111),.767 if upper else .811,i)
   key=('canopy',upper,centre)
   joint(out,path,key,'Canopy  ·  '+name,f.pos(u,.0,y),f.angle,lambda a:caps(f.swap(a),u,y,w,h,centre),bevel=.002)
 with out.begin(path,'Crockets and portrait  ·  triple canopy',.003)as m:
  f=wall(m,p,q)
  florid(f,x,z+5.798,2.811,1.427,0)
  for side in [-1,1]:
   florid(f,x+2.33*side,z+5.798,1.842,.913,side)
   for u in (x+1.407*side,x+3.24*side):drip(f,u,z+5.771)
