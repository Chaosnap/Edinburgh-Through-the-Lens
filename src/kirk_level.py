"""Above the first gallery. Four leaded lights beneath the first open
arcade. The flight seen through the upper arches is a real winding stair.
"""
from kirk_kemp import *

def floor(m,z,R,c,ma=BL):
 pts=[(-c,-R),(c,-R),(R,-c),(R,c),(c,R),(-c,R),(-R,c),(-R,-c)]
 m.solid(Polygon([plan(x,y)for x,y in pts]),z-.417,z+.003,ma,.832,.278)
def iron(f,l,r,d,z,h=.639,run=.337):
 n=max(2,round((r-l)/run))
 for x in seq(l,r,n):
  f.m.pipe(bez([f.pos(x,d+.088,z),f.pos(x,d+.172,z+h*.35),f.pos(x,d-.013,z+h*.746),f.pos(x,d+.092,z+h*.938)],6),.014,'pewter',6)
 for u,w in [(.057,.019),(.916,.027)]:f.rod((l,d+.088,z+h*u),(r,d+.088,z+h*u),w,'pewter',7)
def canted(m,p,a,z,h,r,b=8,ma=BS,course=.381,age=.291):
 # Circumferential, real jointed work sets off the angled stones.
 n=max(1,round((h-z)/course));R=rng('taper',a,p,z,h)
 m.cyl(p,z,h,r*.987,'kirk_lime',b,.787,age,phase=a)
 for u,v in zip(seq(z,h,n),seq(z,h,n)[1:]):
  m.cyl(p,u+.003,v-.003,r*R.uniform(.994,1.006),ma if R.random()>.214 else randomstone(R),b,R.uniform(.821,1.079),age*R.uniform(.748,1.241),phase=a)
def museum_glass(f):
 z=LOWER+3.985;y=MID-1.813;rise=1.947
 R=1.048
 u=y-rise
 clear=head(0,z,R*2,y,rise)
 outer=box(-2.634,LOWER-.114,2.634,MID-.189)
 paneled_cut(f,outer.difference(clear),.026,-.461,BS,.381,.928,.293)
 leaded(f,0,z,R*2,y,rise,-.318,'kirk_clear',2)
 support(f,0,z,R*2,y,u,rise,1)
 # Roberts's quatrefoils above two pointed lights.
 g=crown(0,z,R*2,y,rise,13)
 arch_trim(f,g,.213,.139,.414,BL,.965,3)
 f.tube(inflate_path(g,.138),.061,.049,BS,6,.893,.284)
 for sign in (-1,1):
  x=sign*.52
  a=ogive(x,u-.573,1.061,1.471,8)
  roc(f,a,.115,-.117,BS,.968,.194,False,1)
  quart(f,x,u+.299,.428,-.099,.096,3,BS,pi/2,1)
  cusp(f,x,u-.682,.99,.721,-.159,.091,BL,detail=1)
  shaft(f.m,f.at(sign*1.03,-.056),z,u+.017,.081,BL,.223,.973,6,False)
 f.rod((0,-.172,z),(0,-.172,u-.406),.083,BS,8)
 quart(f,0,u+1.11,.581,-.107,.086,4,BS,pi/4,1)
 f.tube(ngon(0,u+1.11,.681,21),-.117,.074,BS,7,.972,.246,True)
 # High label and foliage. Deep rebated transom.
 q=inflate_path(g[1:-1],.26)
 roc(f,q,.135,.208,BL,.938,.263,False,1)
 for i,(x,h)in enumerate(q):
  if i%2==1 and i not in (1,13,25):
   bloom(f.m,f.pos(x,.115,h+.082),f.angle-pi*.5,.216,BL,.924,.248,0)
 crest_finial(f.m,f.at(0,.109),f.angle,y+.222,.873,BL,.943,1)
 crownline(f,0,z-.258,.257,2.512,BL,.269,.148)
 for sign in [-1,1]:
  # Narrow tabernacles aligned with the corner piers.
  u=sign*1.679
  shaft(f.m,f.at(u,.159),z-2.963,y+.463,.154,BS,.258,.936,8,True)
  shaft(f.m,f.at(u-.201*sign,.143),z-1.796,y-.716,.066,BL,.264,.887,6,False)
  plinth(f,u,.172,z-.232,.484,.548,.253,BL,.893,.237)
  author(f,u,z+.17,.264,.587,1.711,'queen'if sign>0 else'abbot',8+sign,1)
 # Blind trefoil panels and fine cornice over the carved finial.
 for k in range(5):
  u=(k-2)*.641
  q=ogive(u,MID-1.063,.592,.637,6)
  roc(f,q,.089,.114,BL,.937,.289)
  cusp(f,u,MID-1.146,.578,.61,.119,.051,BS,detail=0)
  bloom(f.m,f.pos(u,.123,MID-.521),f.angle-pi/2,.19,BS,.958,.218,1)
 crownline(f,0,MID-.684,.568,5.371,BL,.241,.179)
 dental(f,-2.159,2.159,MID-.624,.167,.247,BS)
 # Second gallery, at the base of the open trellis.
 pierced(f,-1.813,1.813,MID-.034,.86,None,BL,.112,.166,.192,5,.121,1)
 iron(f,-1.798,1.795,.067,MID+.865,.529,.372)

def museum(m,a):
 f=axis(m,a,3.021)
 museum_glass(f)
 for sign in [-1,1]:
  x=2.074*sign
  g=f
  split_z(g,x,LOWER+.003,MID-.326,.564,-.731,.417,BS,.284,5,.384,.003)
  for side in [-1,1]:
   shaft(m,g.at(x+side*.22,.457),LOWER+.12,MID-.265,.068,BL,.249,.955,6,False)
  for z in [LOWER+2.097,MID-3.216]:
   plinth(g,x,.261,z,.773,.863,.31,BL,.871,.29)
  v=ogive(x,MID-2.64,.484,.631,5)
  roc(f,v,.091,.517,BL,.897,.215)
  cusp(f,x,MID-2.625,.477,.458,.451,.077,BL,detail=0)
  plinth(f,x,.164,MID-.299,.734,.992,.591,BL,.899,.211)
  split_z(f,x,MID+.074,MID+1.217,.538,-.394,.431,BS,.239,12,.327)
  plinth(f,x,.051,MID+1.159,.623,.899,.241,BL,.937,.283)

def side_pier(m,a):
 # Large diagonal pilaster anchors the inclined thrust. A pair of satellite
 # pinnacles emerges above the rail of the second gallery.
 p=point(a,3.597)
 q=point(a,3.566)
 canted(m,p,a+pi/8,LOWER-.069,MID+.031,.739,8,BS,.347,.262)
 m.lathe(p,[(z,r)for z,r in [(LOWER-.042,.718),(LOWER+.256,.871),(LOWER+.316,.837),(LOWER+.411,.734)]],BL,8,.891,.224,a+pi/8)
 for i in [-1,1]:
  g=axis(m,a+i*pi/4,.547,p)
  shaft(m,g.at(.141*i,.063),LOWER+.109,MID-.183,.127,BS,.262,.921,7,True,True,.397)
  shaft(m,g.at(-.242*i,.038),LOWER+.109,MID-.183,.086,BL,.249,.939,7,False)
  crest_finial(m,g.at(-.248*i,.071),g.angle,MID-1.058,.342,BL,.928,0)
 s=axis(m,a,.571,p)
 author(s,.0,MID-2.327,.237,.732,1.709,'abbot',9,1)
 m.lathe(p,[(MID+v,r)for v,r in [(-.677,.618),(-.546,.767),(-.47,.813),(-.34,.884),(-.227,.918),(.088,.918),(.214,.738),(.266,.766)]],BL,8,.882,.266,a+pi/8)
 for k in range(8):
  b=a+k*pi/4
  f=axis(m,b,.818,p)
  cell(f,ngon(0,MID+.451,.311,12),.033,.081,BL,0)
  quart(f,0,MID+.448,.296,.041,.065,4,BS,pi/4,0)
 m.lathe(p,[(MID+v,r)for v,r in [(.091,.849),(.772,.836),(.799,.916),(.905,.926),(1.042,.577)]],BL,8,.893,.24,a+pi/8)
 for k in [-1,1]:
  u=point(a+k*pi/2,.393,q)
  z=MID+.863
  canted(m,u,a+pi/4,z,z+2.781,.366,4,BS,.356,.259)
  for j in (0,1,2,3):
   b=a+pi*.5*j
   f=axis(m,b,.249,u)
   shaft(m,f.at(-.212,.041),z+.071,z+2.517,.056,BL,.274,.927,6,False)
   g=ogive(0,z+1.788,.455,.639,6)
   roc(f,g,.083,.087,BL,.91,.261)
   cusp(f,0,z+1.78,.38,.533,.119,.051,BL,detail=0)
   bloom(m,f.pos(0,.11,z+2.334),b,.139,BL,.899,.211,0)
  m.lathe(u,[(z+v,r)for v,r in [(2.57,.337),(2.657,.461),(2.769,.446),(2.881,.341)]],BL,4,.844,.267,a+pi/4)
  crocketed(m,u,a,z+2.789,2.613,.553,BL,7,4,.886,.298,1)
  # Upper projecting tabernacles nearly reach the next stage.
  v=point(a,3.176);v=point(a+pi/2,k*.217,v)
  shaft(m,v,MID+.319,MID+3.771,.213,BS,.302,.892,7,True)
  crocketed(m,v,a,MID+3.664,3.847,.376,BL,8,4,.879,.257,1)

def museum_piercing(m,a):
 # No glass in the tall gallery opening. The winding stair and the opposite
 # opening are visible through the tracery, even from ground level.
 f=axis(m,a,1.921)
 # Two guard ties behind the gallery mullions and a short cross brace cast
 # a silhouette through the open stage below its carved apex.
 for s in (-1,1):
  f.rod((s*1.083,-.627,MID+.148),(s*1.081,-.631,UPPER-.529),.059,'iron',7)
  f.rod((s*1.102,-.687,MID+1.136),(-s*1.116,-.687,MID+4.203),.031,'iron',6)
  shaft(m,f.at(s*.948,-.363),MID+.611,UPPER-2.519,.114,BS,.267,.966,8,False)
 y=UPPER-.771
 z=MID+.083
 rise=2.243;w=2.406
 H=y-rise
 shape=head(.0,z-.576,w,y,rise,14)
 E=box(-1.98,z-.194,1.98,UPPER-.217).difference(shape)
 paneled_cut(f,E,.219,-.543,BS,.372,.892,.294)
 b=spring(0,H,w*.5,rise,14)
 G=[(w*.5,z)]+b+[(-w*.5,z)]
 for i,(d,r,u)in enumerate([(-.196,-.159,.179),(.091,-.029,.192),(.281,.079,.181)]):
  P=inflate_path(G,r)
  arch_trim(f,P,u,d,.209,BL if i!=1 else BS,.935,2)
  f.tube(P,d-.058,.045,BS,6,.913,.251)
 hood=inflate_path(b,.242)
 roc(f,hood,.186,.378,BL,.897,.239,False,1)
 for k in range(2,len(hood)-2,2):
  x,t=hood[k]
  bloom(m,f.pos(x,.334,t+.053),a,.217,BL,.923,.23,0)
 # The cut trefoils and netting are seen against the sky from the Old Town.
 from kirk_drum import headwork
 headwork(f,H,w,rise,shape)
 for k in [-1,1]:
  shaft(m,f.at(k*1.283,.195),z-.042,H,.113,BS,.239,.956,7,True)
  shaft(m,f.at(k*1.563,.15),z-.042,UPPER-.617,.142,BL,.237,.927,7,True)
  shaft(m,f.at(k*1.838,.12),z-.079,UPPER-.676,.086,BS,.274,.93,7,False)
  crownline(f,k*1.629,H-.133,.278,.658,BL,.267,.311)
  for j in [0,1]:
   q=f.at(k*(1.529+.316*j),.181)
   bloom(m,(*q,H-.171),a,.252,BL,.938,.259,1)
  for q,z1,h1 in [(k*1.814,z+1.982,2.36),(k*1.84,z+4.996,2.11)]:
   plinth(f,q,.128,z1,.354,.513,.31,BL,.904,.297)
   crocketed(m,f.at(q,.13),f.angle,z1+.227,h1,.314,BL,5,4,.941,.211,0)
 crownline(f,.0,UPPER-.527,.471,3.991,BL,.286,.303)
 dental(f,-1.877,1.886,UPPER-.549,.298,.218,BS)
 pierced(f,-1.542,1.542,UPPER+.013,.819,None,BS,.117,.318,.178,4,.094,1)
 iron(f,-1.533,1.532,.196,UPPER+.832,.554,.317)

def mezzanine(m,a):
 # Octagonal corner stop on the third gallery. Two rounded turrets at each
 # of the four angles carry legible arrises beyond the upper stair drum.
 p=point(a,2.46)
 shaft(m,p,MID-.116,UPPER-.524,.417,BS,.263,.943,9,True,True,.38)
 m.lathe(p,[(UPPER+u,r)for u,r in [(-.818,.364),(-.622,.433),(-.431,.724),(-.143,.814),(.044,.853),(.171,.824),(.807,.823),(.872,.914),(1.029,.893),(1.152,.707)]],BL,8,.936,.289,a+pi/8)
 for b in (a,a+pi/4,a-pi/4):
  g=axis(m,b,.733,p)
  quart(g,0,UPPER+.439,.282,.126,.089,4,BS,pi/4,0)
  bloom(m,g.pos(.0,-.122,UPPER-.468),b,.254,BL,.873,.291,1)
 for k in (-1,1):
  b=a+k*pi/2
  u=point(b,.432,p)
  z=UPPER+.943
  shaft(m,u,z,z+1.114,.287,BS,.193,.965,8,True)
  for i in range(5):
   f=axis(m,a+i*tau/5,.224,u)
   path=ogive(.0,z+.46,.358,.474,5)
   roc(f,path,.044,.064,BL,.922,.229)
   cusp(f,0,z+.443,.312,.417,.054,.041,BL,detail=0)
  crocketed(m,u,a,z+1.117,1.935,.604,BL,6,5,.901,.312,1)

def flying_stair(m):
 from kirk_drum import well
 well(m)

def lantern(m,a):
 # Solid stair lantern, three vertical tiers of slit lights on each cardinal
 # side. Deep jambs can be seen from the street when looking steeply up.
 z=UPPER;y=HIGH-1.097
 g=axis(m,a,.973)
 F=box(-.424,z-.171,.424,y+.276)
 openings=[]
 for j,b in enumerate([z+.918,z+3.294,z+5.771]):
  v=Window(0,b,.348,b+1.312,1,'clear',.328,0,0)
  openings.append(v.poly())
  v.model(g,False)
  q=ogive(0,b+1.129,.43,.596,6)
  roc(g,q,.081,.163,BL,.927,.242)
  crest_finial(m,g.at(0,.119),a,b+1.684,.376,BL,.931,0)
 paneled_cut(g,F.difference(unary_union(openings)),.034,-.538,BS,.346,.925,.236)
 # Half columns along each arris.
 for sign in (-1,1):
  shaft(m,g.at(sign*.353,.073),z+.039,y+.179,.086,BS,.242,.932,7,True)
 q=ogive(0,y-.622,.724,.608,5)
 roc(g,q,.083,.153,BL,.896,.227)
 cusp(g,0,y-.654,.65,.514,.128,.067,BL,detail=0)
 c=axis(m,a+pi/4,.973)
 blocks(c,-.445,.445,z-.084,y+.362,-.443,.016,BS,.92,.239,.367)
 q=ogive(0,y-.671,.694,.654,6)
 roc(c,q,.101,.146,BL,.928,.217)
 cusp(c,0,y-.703,.671,.6,.127,.067,BL,detail=0)

def turret(m,a):
 # The four slender outlying buttresses die away in tapering paired towers
 # just below the strongly projected octagonal fourth gallery.
 z=UPPER;u=point(a,1.746)
 plinth(axis(m,a,0,u),0,0,z-.127,1.13,1.102,.434,BL,.941,.272)
 canted(m,u,a+pi/4,z+.219,z+4.267,.681,4,BS,.329,.24)
 for sign in (-1,1):
  shaft(m,point(a+sign*pi/4,.692,u),z+.241,z+4.377,.097,BS,.294,.959,6,True)
  f=axis(m,a+sign*pi/2,.494,u)
  shaft(m,f.at(0,.01),z+.349,z+3.944,.08,BL,.239,.918,6,False)
  panelled(f,0,.811,z+1.549,z+3.991,.074,BS,2)
 f=axis(m,a,.473,u)
 P=ogive(0,z+2.921,.731,1.214,8)
 roc(f,P,.137,.161,BL,.884,.227,False,1)
 cusp(f,0,z+2.937,.659,.993,.147,.086,BS,detail=1)
 for k in [-1,1]:
  q=f.at(k*.301,.124)
  shaft(m,q,z+.29,z+2.978,.081,BS,.257,.951,6,False)
  bloom(m,(*q,z+3.011),a,.226,BS,.978,.241,1)
 plinth(f,0,-.44,z+4.214,1.019,1.03,.417,BL,.919,.265)
 for side in (-1,1):
  p=point(a+side*pi/2,.238,u)
  canted(m,p,a+pi/4,z+4.571,z+6.693,.336,4,BS,.373,.257)
  for b in [a,a+side*pi/2]:
   g=axis(m,b,.217,p)
   q=ogive(0,z+5.793,.43,.591,5)
   roc(g,q,.061,.064,BL,.914,.267)
   cusp(g,0,z+5.766,.363,.513,.06,.041,BL,detail=0)
   for s in (-1,1):shaft(m,g.at(.196*s,.046),z+4.583,z+5.831,.047,BL,.214,.917,6,False)
  crocketed(m,p,a,z+6.61,2.288,.476,BL,7,4,.923,.296,1)
 g=radius(m,a)
 g.beam((.894,z+4.671),(1.614,z+4.773),-.31,.311,.412,BL,.898,.214)
 g.beam((.934,z+5.394),(1.628,z+4.881),-.278,.272,.218,BS,.962,.271)

def druid(m,a):
 # Small kneeling figures and scrolls below the cornice.
 p=point(a,1.068);g=axis(m,a,0,p)
 z=HIGH-1.084
 m.ball(g.pos(0,.119,z+.316),.217,BS,8,5,.908,.278,rz=.319)
 m.ball(g.pos(0,.193,z+.643),.146,BS,12,7,.941,.211,rz=.189)
 # Carved faces peer out from under the top parapet. The curls and small
 # resting hands break the straight underside of the upper gallery.
 for s in (-1,1):
  for j in range(4):
   m.ball(g.pos(s*(.073+.016*j),.292-.018*j,z+.748-.051*j),.041,BL,7,4,.933,.267,rz=.076)
  g.rod((s*.016,.324,z+.688),(s*.082,.306,z+.68),.017,BL,7,.913,.223)
  m.ball(g.pos(.046*s,.33,z+.653),.011,SO,6,3,.774,.257)
  g.rod((s*.163,.356,z+.319),(s*.094,.377,z+.334-.027*s),.043,BS,8,.904,.171,r2=.027)
  g.rod((s*.106,.268,z+.114),(s*.13,.233,z-.012),.067,BL,8,.942,.264,r2=.038)
  m.ball(g.pos(.13*s,.267,z-.018),.049,BL,6,4,.913,.26,rz=.031)
 g.rod((0,.327,z+.671),(0,.366,z+.602),.023,BS,6,.93,.222,r2=.031)
 for s in [-1,0,1]:
  g.rod((s*.046,.338,z+.562),(s*.019,.325,z+.453-.047*(s==0)),.029,BL,6,.891,.267,r2=.008)
 for sign in (-1,1):
  m.ball(g.pos(sign*.114,.184,z+.12),.127,BL,7,4,.916,.228,rz=.162)
  g.rod((sign*.13,.211,z+.483),(sign*.177,.361,z+.342),.063,BS,6,.887,.277)
  m.ball(g.pos(sign*.161,.344,z+.293),.067,BS,7,4,.949,.231)
  m.ball(g.pos(sign*.159,.133,z+.723),.066,BL,6,3,.886,.267,rz=.108)
 g.rod((-.217,.374,z+.348),(.214,.374,z+.259),.037,GR,6,.89,.251)
 m.ball(g.pos(0,.293,z+.577),.073,BL,6,4,.923,.263,rz=.114)
 g.block(-.186,.186,z-.014,z+.041,-.041,.33,BL,.827,.306)
 p0=g.at(0,.073)
 m.lathe(p0,[(z-.341,.037),(z-.223,.087),(z-.128,.14),(z-.05,.22),(z+.04,.218)],BL,8,.927,.27,a+pi/8)
 for s in (-1,0,1):
  b=a+.793*s
  bloom(m,(*point(b,.144,p0),z-.129),b,.174,BS,.921,.266,1)

def watch(m,a):
 # Flared upper landing, cantilevered above kneeling corbels. Four small
 # rectangular luminaires break the skyline on their original short stalks.
 for i in [0,1]:
  b=a+i*pi/4
  druid(m,b+pi/8)
  g=axis(m,b,1.387)
  pierced(g,-.572,.572,HIGH+.01,.689,None,BS,.096,.019,.227,2,.077,1,True)
  iron(g,-.502,.503,-.082,HIGH+.691,.488,.246)
  p=g.at(.558,.022)
  shaft(m,p,HIGH-.034,HIGH+1.294,.124,BS,.259,.919,6,False)
  buttress_crest(g,.559,HIGH+1.132,.008,.384,1.276,BL,1)
  if i==0:
   g.rod((0,.0,HIGH+.107),(0,.608,HIGH+.086),.037,'iron',6)
   g.rod((0,.052,HIGH+.073),(0,.554,HIGH+.23),.019,'iron',6)
   g.rod((0,.003,HIGH+.048),(0,.141,HIGH+.051),.091,'iron',8)
   g.rod((0,.607,HIGH+.074),(0,.603,HIGH+.543),.036,'iron',6)
   g.block(-.099,.097,HIGH+.47,HIGH+.695,.542,.687,'graphite',.888,.258)
   g.block(-.091,.088,HIGH+.52,HIGH+.66,.531,.553,'glazing',.874,.256)

def tip(m):
 # Octagonal sandstone spire. The ribs and crockets reduce with the taper.
 z=HIGH
 m.lathe(POET,[(z+v,r)for v,r in [(-1.372,.974),(-1.237,1.034),(-1.011,1.052),(-.823,1.155),(-.761,1.183),(-.348,1.328),(-.242,1.419),(-.104,1.541),(.034,1.521)]],BL,8,.941,.277,PHI+pi/8)
 canted(m,POET,PHI+pi/8,z,z+3.483,.716,8,BS,.335,.276)
 for i,a in enumerate(CARD):
  f=axis(m,a,.667)
  author(f,0,z+1.16,.018,.802,1.939,['queen','abbot','king','abbot'][i],i+26,1)
  b=a+pi/4;g=axis(m,b,.678)
  arch_trim(g,crown(0,z+2.864,.479,z+3.723,.413,6),.111,.071,.157,BL,.916,1)
  bloom(m,g.pos(0,.02,z+3.659),b,.187,BL,.938,.258,1)
 m.lathe(POET,[(z+3.057,.684),(z+3.229,.764),(z+3.348,.884),(z+3.497,.87)],BL,8,.918,.272,PHI+pi/8)
 rise=TOP-z-4.604
 k=13
 Y=seq(0.,1.,k)
 for i,(u,v)in enumerate(zip(Y,Y[1:])):
  lo=z+3.44+rise*u;hi=z+3.44+rise*v
  r=.859-.729*u;t=.859-.729*v
  m.lathe(POET,[(lo-.009,r),(hi,t)],BL if i%3 else BS,8,.91+.079*cos(1.77*i),.264,PHI+pi/8)
 for k in range(8):
  b=PHI+pi/8+k*pi/4
  m.rod((*point(b,.848),z+3.446),(*point(b,.121),z+3.442+rise),.073,BL,6,.926,.236,r2=.043)
  for i,u in enumerate(seq(.051,.972,11)):
   p=point(b,.86-.714*u)
   bloom(m,(*p,z+3.442+rise*u),b,.291-.179*u,BL,.929+.078*sin(i*2.11),.318,int(u<.481))
 y=z+3.44+rise
 m.lathe(POET,[(y-.047,.116),(y+.081,.153),(y+.153,.127),(y+.222,.171),(y+.306,.182),(y+.412,.124),(y+.434,.123)],BL,8,.919,.237,PHI+pi/8)
 crest_finial(m,POET,PHI,y+.296,1.023,BL,.899,1)
 # Thin copper down conductor and the metal terminal are continuous.
 m.lathe(POET,[(TOP-.228,.071),(TOP-.153,.084),(TOP-.089,.091),(TOP-.059,.052),(TOP,.011)],'lead',8,.827,.238)
 for j in range(4):
  a=PHI+j*pi*.5+pi/8
  m.ball((*point(a,.11),TOP-.437),.072,BL,7,4,.922,.268,rz=.076)
 a=SOUTH+.183
 q=[(*point(a,r),h)for r,h in [(.691,z+.07),(.706,z+2.722),(.847,z+3.391),(.867,z+3.552),(.161,y),(.084,TOP-.133)]]
 m.pipe(q,.011,'pewter',6,.821,.182)

def above(out,up):
 path=out.group(up+' / Museum','Stained glass and the rising arcade. The recesses, mullions and small projecting pinnacles are geometry.')
 quarter(out,path,'muse','Museum light  ·  quatrefoils and gable',museum)
 quarter(out,path,'abutment','Diagonal pier  ·  cluster of upper pinnacles',side_pier,True)
 path=out.group(up+' / Stair and lookouts','Open arcade at the second gallery and the winding stair in its shaft.')
 with out.begin(path,'Landings at the second and third galleries')as m:
  floor(m,MID,3.197,2.688)
  floor(m,UPPER,2.211,1.723)
 with out.begin(path,'Winding stair visible through the gallery arches',.002)as m:flying_stair(m)
 from kirk_drum import wing
 quarter(out,path,'drum','Cut stone walls and wirework around the stair',wing)
 quarter(out,path,'open','Openings over the gallery  ·  cusped arches',museum_piercing)
 quarter(out,path,'flank','Flanking cusped turret pair',mezzanine,True)
 path=out.group(up+' / The high spire','Upper stair drum and octagonal platform over eight small carved figures.')
 quarter(out,path,'lantern','High drum  ·  stair lights and moulded panels',lantern)
 quarter(out,path,'pierlet','Double pinnacles of the third stage',turret,True)
 quarter(out,path,'watch','Fourth gallery  ·  octagonal trellis and statuettes',watch)
 with out.begin(path,'Last four niches  ·  ribbed octagonal spire and finial')as m:tip(m)
