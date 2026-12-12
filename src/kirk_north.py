"""Royal Mile. Two historic entrances on a shallow, graded threshold.
The mapped doors are 2.16 apart. There is no high stair between them
and the line of granite posts in the 50 cm surface model.
"""
from kirk_hay import CUT,LIGHT,DEEP,BRONZED,rinceau
from kirk_annex import surround
from kirk_aisles import *
from kirk_shrine import foliage
HALF=1.081
BASE=87.561
TRIM='kirk_wash'
DARK='kirk_damp'
OAK='kirk_fumed'
RAW='kirk_oak'
def placard(f,x,z,i):
 # Raised brass lettering. Only the cathedral's name, location and
 # identity are given. There is no invented timetable on the noticeboard.
 f.block(x-.272,x+.272,z,z+.868,.039,.159,'railblack',.917,.213)
 f.block(x-.231,x+.231,z+.031,z+.829,.148,.164,'navy',.669,.242)
 f.windowframe(x,z-.012,.551,.89,.032,.105,.179,'kirk_imprint',.971,.228)
 f.windowframe(x,z+.043,.439,.77,.005,.148,.171,'brass',.792,.169)
 for s in [-1,1]:
  for v in [.018,.852]:
   f.rod((x+s*.257,.137,z+v),(x+s*.257,.19,z+v),.008,'brass',6,.843,.152)
 f.sign('ST GILES’',x,.168,z+.643,.379,.082,'brass',font='carved',extrude=.005)
 f.sign('CATHEDRAL',x,.168,z+.561,.369,.064,'brass',font='carved',tracking=1.081,extrude=.005)
 f.block(x-.154,x+.154,z+.484,z+.489,.161,.172,'brass',.866,.281)
 for k,word in enumerate(['HIGH KIRK','OF EDINBURGH'] if i<0 else ['CHURCH','OF SCOTLAND']):
  f.sign(word,x,.168,z+.411-.083*k,.312+.047*k,.051,'brass',font='carved',tracking=1.107,extrude=.005)
 # A small floral device in the foot of the brass surround.
 foliage(f,x,z+.173,.159,.04,'brass',.973,4)
 for s in [-1,1]:
  f.block(x+.074*s-.021,x+.074*s+.021,z+.171,z+.175,.167,.17,'brass',.897,.223)
def lock(g,x,z,d,side):
 # Trefoil plate, pull ring, spindle, and a narrow keyhole.
 a=x-.454*side
 for u in [-.044,0,.044]:
  g.rod((a+u,d+.033,z),(a+u,d+.057,z),.036,'iron',8,.905,.167)
 g.rod((a,d+.033,z-.081),(a,d+.056,z+.084),.039,BRONZED,7,.947,.171)
 g.rod((a,d+.054,z),(a,d+.139,z),.018,'brass',8,.81,.211)
 g.rod((a,d+.111,z),(a,d+.133,z),.039,BRONZED,9,.814,.233)
 g.tube(ngon(a,z-.091,.079,18),d+.137,.012,BRONZED,8,.884,.199,True)
 g.rod((a,d+.01,z-.237),(a,d+.063,z-.237),.037,BRONZED,10,.927,.203)
 g.rod((a,d+.054,z-.237),(a,d+.064,z-.237),.023,'brass',8,.824,.212)
 g.rod((a,d+.058,z-.238),(a,d+.069,z-.238),.009,'iron',6,.652,.189)
def strap(f,x,z,d,k,side):
 # Pins, leaf tips and riveted braces are independent of the timber below.
 u=x+.676*side;v=x-.282*side
 f.rod((u,d+.028,z-.096),(u,d+.028,z+.094),.026,BRONZED,8,.961,.243)
 f.rod((u,d+.031,z+.068),(u,d+.031,z+.087),.032,'iron',9,.928,.237)
 shape=[(.694,-.046),(.493,-.048),(.416,-.033),(.107,-.021),(-.184,-.024),(-.216,-.04),(-.324,.0),(-.216,.04),(-.184,.024),(.107,.021),(.416,.033),(.493,.048),(.694,.046)]
 f.poly(Polygon([(x+side*a,z+b)for a,b in shape]),d+.014,d+.044,BRONZED,.906,.235)
 for sign in [-1,1]:
  span=.191 if k in (0,3) else .246
  pts=bez([(u,d+.037,z),(u-.204*side,d+.037,z),(u-.332*side,d+.034,z+sign*span),(u-.579*side,d+.033,z+sign*span)],9)
  pts+=bez([pts[-1],(u-.811*side,d+.037,z+sign*span),(u-.708*side,d+.045,z+.043*sign),(u-.628*side,d+.039,z+sign*(span-.084)),(u-.718*side,d+.044,z+sign*(span-.061))],9)[1:]
  f.m.pipe([f.pos(*p)for p in pts],.012,BRONZED,6,.914,.201)
  a,h,y=pts[-1]
  f.rod((a,d+.019,y),(a,d+.049,y),.021,'iron',6,.893,.217)
  for u1,o,h1 in [pts[4],pts[8],pts[13]]:f.rod((u1,d+.021,h1),(u1,d+.057,h1),.011,'iron',6,.721,.236)
 for i in range(7):
  a=u-i*.144*side
  f.rod((a,d+.031,z),(a,d+.057,z),.013,BRONZED,7,.936,.186,r2=.008)
def innerdoor(f,x,z,i):
 d=-.317
 w=1.489;r=w*.5
 y=90.394
 P=head(x,z-.076,1.884,91.951,1.403)
 f.poly(P,d-.396,d-.181,'blackroom',.881,.327)
 f.block(x-r-.091,x+r+.091,z-.061,y-.012,d-.238,d-.064,'umber',.784,.18)
 R=rng('north door',i)
 for j in range(10):
  u=x-r+j*w/10;v=u+w/10
  ma=RAW if R.random()<.213 else OAK
  tone=R.uniform(.436,.629)if ma==RAW else R.uniform(.853,1.123)
  f.block(u+.003,v-.003,z+.017,y-.033,d-.089,d,ma,tone,R.uniform(.141,.306))
  f.block(u+.006,u+.015,z+.02,y-.034,d-.032,d+.012,ma,tone*.916,.201)
 for a in (x-r+.042,x+r-.042):
  f.block(a-.052,a+.052,z+.009,y-.043,d-.058,d+.029,OAK,.956,.147)
 f.block(x-r,x+r,z+.017,z+.167,d-.038,d+.027,'umber',.904,.24)
 f.block(x-r,x+r,z+.148,z+.167,d+.017,d+.032,'lead',.884,.287)
 for k,a in enumerate([.359,.991,1.831,2.492]):strap(f,x,z+a,d,k,i)
 lock(f,x,z+1.237,d,i)
 f.windowframe(x,z-.043,w+.129,y-z+.097,.081,d-.181,d+.092,'casing',.926,.207)
 # The lintel separates the door from the small fixed lights above.
 f.block(x-r-.036,x+r+.036,y-.113,y+.049,d-.227,d+.078,OAK,.904,.223)
 f.block(x-r-.033,x+r+.032,y-.058,y-.029,d+.061,d+.099,'rail',.937,.217)
 f.section(x-r-.033,x+r+.033,[(d+.027,y-.121),(d+.07,y-.121),(d+.093,y-.11),(d+.094,y-.093),(d+.114,y-.082),(d+.106,y-.068),(d+.072,y-.049),(d+.041,y-.042)],OAK,.838,.212)
 f.section(x-r-.031,x+r+.031,[(d+.018,y-.034),(d+.094,y-.036),(d+.103,y-.019),(d+.102,y+.004),(d+.074,y+.016),(d+.068,y+.039),(d+.031,y+.053)],OAK,.916,.193)
 pane=P.intersection(box(x-.917,y+.017,x+.919,91.911))
 f.poly(pane,d-.104,d-.031,'glazing',.781,.179)
 for sign in (-1,1):
  for a in seq(x-1.94,x+1.94,19):
   g=LineString([(a,y+.023),(a+1.113*sign,91.932)])
   section=pane.intersection(g)
   if section.length<.018 or section.geom_type!='LineString':continue
   p,q=section.coords[0],section.coords[-1]
   f.rod((p[0],d-.009,p[1]),(q[0],d-.009,q[1]),.008,'lead',6,.916,.227)
 # A small narrowing timber order rises to meet the apex.
 line=spring(x,y,.752,1.317,13)
 f.tube(line,d+.021,.032,OAK,8,.794,.185)
 cusp(f,x,y+.021,1.436,1.201,d+.028,.054,'rail',detail=1)
 for s in [-1,1]:
  f.rod((x+.719*s,d+.028,y),(x+.698*s,d+.028,y+.288),.028,OAK,8,.783,.182)
  f.rod((x+.717*s,d+.028,y+.122),(x+.715*s,d+.028,y+.174),.037,'iron',8,.911,.242)
 # Continuously moulded rear jamb and weathered worn sill.
 f.poly(head(x,z-.097,1.827,91.91,1.373).difference(head(x,z-.134,1.451,91.708,1.313)),d-.31,.042,DARK,.862,.181)
 f.block(x-.946,x+.946,z-.333,z+.004,d-.32,.089,DARK,.851,.291)
 f.block(x-.844,x+.843,z-.064,z+.011,d-.149,d+.19,'wornedge',.821,.293)

def entry(out,path):
 p,q,*_=ENDS['north']
 with out.begin(path,'North transept  ·  High Street portals',.004)as m,out.begin(path,'North transept  ·  twin oak leaves',.002)as t:
  f=wall(m,p,q);x=f.L*.5+.09;g=f.swap(t)
  z=BASE
  # A shallow stone threshold follows the street. It retains two separate
  # wearing stones under the doors. The outer lip is a pale turned bevel.
  f.block(x-2.483,x+2.483,z-.364,z-.108,-.54,.446,DARK,.806,.353)
  for j in range(6):
   u=x-2.518+j*.839;v=u+.835
   f.section(u,v,[(-.503,z-.348),(.496,z-.349),(.496,z-.06),(.487,z-.026),(.461,z-.011),(-.092,z),(-.503,z)],'step',.889+.112*cos(j*4.61),.212)
  top=93.291
  shell=head(x,z-.069,4.481,top,2.475)
  slots=[head(x+HALF*j,z-.091,1.781,91.928,1.384)for j in (-1,1)]
  infill=shell.difference(unary_union(slots))
  f.poly(infill,-.641,.094,TRIM,.863,.293)
  for k,(u,v) in enumerate(zip(seq(z,top,14),seq(z,top,14)[1:])):
   for i in range(5):
    t0=x-2.77+1.081*i+.351*(k%2)
    block=box(t0+.003,u+.003,t0+1.076,v-.003)
    f.poly(block.intersection(infill),.044,.117,CUT,.932+.117*sin(i+k*4.217),.197+.061*cos(2*k+i*.911))
  for i in (-1,1):
   u=x+i*HALF
   innerdoor(g,u,z,i)
   surround(g,u,z,1.486,91.708,1.314,.038,.781,TRIM,2)
   curve=ogive(u,90.495,1.924,1.414,13)
   roc(g,curve,.122,.259,TRIM,.948,.244,False,1)
   roc(g,inflate_path(curve,.091),.068,.219,CUT,.922,.184)
   crest_finial(t,g.at(u,.246),g.angle,91.873,.641,TRIM,.925,1)
   for sign in [-1,1]:
    for k in (3,6,9):
     X,v=curve[k if sign>0 else -k-1]
     bloom(t,g.pos(X+sign*.084,.257,v+.096),g.angle+pi*.5*(sign-1),.133,TRIM,.929,.209,1)
   # Short pieces of iron protect the lower hinge side.
   H=u+.753*i
   g.rod((H,-.313,z+.006),(H,-.312,z+.168),.078,'iron',8,.719,.266)
  # Arch, central tracery, blind shield, jamb shafts and capital stops.
  high=spring(x,90.681,2.047,2.281,27)
  outer=inflate_path(high,.441)
  voussoirs(f,high,outer,TRIM,.203,-.348,.939,.041)
  arch_trim(f,high,.391,.361,.416,TRIM,.909,3)
  f.tube(inflate_path(high,.426),.326,.057,DARK,7,.943,.311)
  f.tube(inflate_path(high,.271),.374,.031,CUT,6,.913,.224)
  rinceau(f,inflate_path(high,.193),.123,.294,.187,59,2)
  inner=quatrefoil(x,92.108,.476,4,pi/2,24)
  f.poly(inner,.049,.166,DEEP,.784,.292)
  quart(f,x,92.108,.476,.254,.071,4,CUT,pi/2,1)
  quart(f,x,92.108,.519,.24,.037,4,TRIM,pi/2,0)
  # A small saltire boss at the centre of the quatrefoil.
  f.rod((x,.142,92.108),(x,.206,92.108),.263,CUT,15,.933,.181)
  f.tube(ngon(x,92.108,.234,19),.221,.034,TRIM,6,.942,.226,True)
  for sign in [-1,1]:
   f.rod((x-.136,.237,92.108-.136*sign),(x+.136,.237,92.108+.136*sign),.038,LIGHT,7,1.027,.247)
   for k in [-1,1]:foliage(f,x+.026*sign,92.108+k*.332,.156,.081,CUT,.976,5)
   foliage(f,x+.336*sign,92.108,.157,.091,CUT,.981,5)
   u=x+sign*2.241
   split_z(f,u,z-.27,90.761,.468,-.391,.244,TRIM,.228,12,.396)
   plinth(f,u,.154,z-.094,.556,.629,.464,DARK,.932,.311)
   plinth(f,u,.113,90.548,.511,.601,.244,TRIM,.933,.222)
   for k in range(3):
    a=u+(k-1)*.116;d=.261+.059*(k==1)
    m.lathe(f.at(a,d),[(z+.196,.087),(z+.28,.089),(z+.311,.071),(z+.354,.089),(z+.381,.058),(90.463,.058),(90.511,.076),(90.572,.079),(90.619,.087)],CUT,10,.921+.071*cos(k),.234)
    bloom(m,f.pos(a,d+.062,90.529),f.angle-pi/2,.099,TRIM,.992,.246,1)
   crest_finial(m,f.at(u,.194),f.angle,90.73,.637,TRIM,.941,0)
   placard(g,x+sign*2.813,89.051,sign)
  split_z(f,x,z-.086,90.58,.287,-.619,.248,CUT,.182,62,.371)
  m.lathe(f.at(x,.266),[(z-.06,.144),(z+.072,.189),(z+.198,.174),(z+.264,.128),(z+.293,.143),(z+.318,.141),(z+.389,.102),(90.251,.102),(90.282,.139),(90.316,.151),(90.403,.119),(90.511,.183),(90.543,.173),(90.571,.118)],CUT,14,.921,.229)
  for i in range(-2,3):
   a=f.angle-pi/2+.619*i
   point=xyplus(f.at(x,.266),a,.116)
   bloom(m,(*point,90.362),a,.131,CUT,.947,.211,1)
  plinth(f,x,.16,90.48,.559,.691,.153,TRIM,.92,.202)
  for sign in [-1,1]:
   p=bez([(x+sign*.113,90.596),(x+sign*.097,91.211),(x+sign*.364,91.471),(x+sign*.127,91.597)],13)
   roc(f,p,.044,.207,CUT,.944,.192)
