"""Waverley street furnishings. Old dark bins with through openings, stickers,
service shafts, payphone and taxi-rank marker. All labels are editable text.
"""
from craft import *
from earthworks import walk
from bridge_lamps import lamp_positions
from bridge_rail import rounded
from bridge_junction import disc,tube,fix

BIN='bridge_bin';INK='bridge_signblack';WHITE='bridge_signwhite'
IRON='bridge_pitch';STEEL='bridge_dingy';AL='bridge_chrome';LEAD='bridge_lead'
def bins():
 # Centre, along long edge. Both walking space and the coach doors remain clear.
 return [(-3.861,89.71,pi/2-.014),(-4.362,143.972,pi/2+.028),
         (7.747,165.835,-pi/2-.095),(9.236,43.328,-pi/2+.022),
         (-4.836,31.883,pi/2+.004),(11.446,-3.247,-pi/2-.004),
         (10.986,119.515,-pi/2+.004)]
def bin_frame(m,f,z):
 # Tapered four-sided lid over folded sheet metal, with a separate rolled lip.
 def loop(w,b,k):
  return [f.pos(u,d,z+k)for u,d in [(-w+.021,b),(w-.021,b),(w,b-.021),(w,-b+.021),(w-.021,-b),(-w+.021,-b),(-w,-b+.021),(-w,b-.021)]]
 m.shell([loop(.558,.293,-.069),loop(.558,.293,.046),loop(.549,.283,.071)],'bridge_iron')
 m.shell([loop(.54,.277,.048),loop(.54,.277,.817),loop(.529,.272,.893)],INK)
 m.shell([loop(.555,.293,1.072),loop(.579,.31,1.083),loop(.582,.313,1.104),loop(.561,.297,1.11),loop(.238,.025,1.206)],'bridge_charcoal')
 # Three upright returns, a pair of recessed inlets opening both ways.
 for u in [-.517,0,.517]:
  for sg in (-1,1):
   d=sg*.245
   f.block(u-.021,u+.021,z+.055,z+1.098,d-.047,d+.047,BIN)
 for sg in (-1,1):
  u=sg*.548
  f.block(u-.011,u+.011,z+.052,z+1.082,-.288,.288,BIN)
 f.block(-.538,.538,z+.686,z+1.08,-.054,.054,'black')
 for side in (-1,1):
  t=f.sub(0,side)
  g=box(-.529,z+.057,.529,z+1.092)
  for u in [-.272,.272]:
   h=rounded(u,z+.972,.347,.141,.024)
   g=g.difference(h)
   t.poly(h.buffer(.008,resolution=2).difference(h),.27,.303,IRON)
   t.section(u-.167,u+.167,[(.274,z+.904),(.123,z+.839),(.123,z+.831),(.273,z+.889)],LEAD)
   t.rod((u-.072,.284,z+.895),(u+.073,.284,z+.895),.0047,STEEL,6)
  t.poly(g,.28,.297,BIN,reveal='bridge_edge')
  for u in [-.542,.542]:
   t.rod((u,.287,z+.066),(u,.287,z+1.078),.012,IRON,7)
  for k in [.067,.121,1.067]:
   t.block(-.538,.538,z+k-.007,z+k+.006,.29,.302,'bridge_iron')
  for x in [-.509,.509]:
   for a in [.215,.793]:
    t.rod((x,.299,z+a-.049),(x,.299,z+a+.049),.012,IRON,8)
    for b in [-.036,.03]:disc(t,x,z+a+b,.313,.0048,AL,.008,6)
  disc(t,0,z+.952,.306,.036,STEEL,.012,12)
  disc(t,0,z+.952,.309,.022,AL,.006,12)
  t.block(-.004,.004,z+.942,z+.962,.307,.312,INK)
  t.rod((.021,.298,z+.219),(.021,.298,z+.584),.007,IRON,7)
  for x in [-.496,.496]:
   for h in [.098,.654,1.052]:disc(t,x,z+h,.304,.004,LEAD,.007,6)
def litter_icon(f,x,z,d,r=1,ma='bridge_patchgrey'):
 def line(u,v,w):
  f.beam((x+u[0]*r,z+u[1]*r),(x+v[0]*r,z+v[1]*r),d,d+.0016,w*r,ma)
 def flat(P):
  pts=[(x+i*r,z+j*r)for i,j in P]
  if not Polygon(pts).exterior.is_ccw:pts.reverse()
  f.extrusion(pts,d,d+.0013,ma)
 disc(f,x+.042*r,z+.092*r,d+.002,.016*r,ma,.0035,12)
 for u,v,w in [((.027,.066),(.046,.068),.017),((.068,.064),(.061,-.019),.03),((.066,.061),(.051,.066),.017),((.034,.068),(-.032,.047),.012),((.059,-.012),(.072,-.091),.018),((.061,.011),(.031,-.042),.02),((.031,-.042),(.019,-.094),.019)]:
  line(u,v,w)
 flat([(-.089,-.019),(-.08,-.094),(-.023,-.094),(-.011,-.019)])
 flat([(-.066,.018),(-.045,.036),(-.033,.019),(-.054,.004)])
def decal(f,u,z,d,w,h,angle,ma,R,damage=False):
 # Split the corners of a few posted labels. The losses are physical not alpha.
 def p(x,y):return u+w*x*cos(angle)-h*y*sin(angle),z+h*y*cos(angle)+w*x*sin(angle)
 path=[]
 for x,y in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]:
  if damage and R.random()<.61:
   path.extend([p(x*.65,y),p(x*.72,y*.79),p(x,y*.65)] if x*y<0 else [p(x,y*.65),p(x*.72,y*.79),p(x*.65,y)])
  else:path.append(p(x,y))
 if not Polygon(path).is_valid:return
 f.extrusion(path,d-.0004,d+.0014,ma)
 colour=R.choice(['bridge_patchwhite','bridge_gold','bridge_patchgrey'])if ma not in [WHITE,'bridge_patchwhite','bridge_patchgrey'] else R.choice([INK,'bridge_red','bridge_airblue'])
 for v in [.061,-.087,-.192]:
  f.beam(p(-.393,v),p(R.uniform(.179,.418),v),d+.0015,d+.0021,h*(.144 if v>0 else .051),colour)
def bin_notices(f,z,R,idx):
 for sd in (-1,1):
  t=f.sub(0,sd)
  for u in [-.274,.274]:
   t.sign("Litter",u,.301,z+.848,.132,.041,WHITE,font='sans',extrude=.001)
  for top in [.74,.254]:
   if R.random()<.44:
    decal(t,R.choice([-.368,.322]),z+top,.297,R.uniform(.042,.1),R.uniform(.056,.104),R.uniform(-.57,.39),R.choice([WHITE,'bridge_gold','bridge_blue','bridge_maroon']),R,True)
  if sd==1:litter_icon(t,0,z+.532,.298,1.3,'bridge_patchgrey')
  else:
   # Two-colour municipal dog waste emblem, no image map.
   disc(t,0,z+.504,.299,.105,'bridge_railaqua',.002,18)
   disc(t,0,z+.504,.301,.097,INK,.002,18)
   for u,v in [(-.057,.035),(-.02,.058),(.02,.057),(.058,.036)]:
    disc(t,u,z+.504+v,.302,.019,WHITE,.002,9)
   t.extrusion([(-.062,z+.456),(-.018,z+.519),(.021,z+.519),(.065,z+.46),(.045,z+.439),(-.037,z+.439)],.301,.303,WHITE)
   t.sign("DOG WASTE",0,.301,z+.641,.231,.025,WHITE,font='sans',extrude=.001)
   t.sign("ACCEPTED",0,.301,z+.365,.184,.025,WHITE,font='sans',extrude=.001)
  side=f.m.wall(f.at(sd*.56),f.at(sd*.56,-sd))
  if idx in [0,3,5]:
   # Dark service side facing the length of the street.
   if sd>0 or idx!=0:litter_icon(side,.036,z+.546,.0001,.862)
  else:litter_icon(side,.007,z+.529,.0001,1.12)
  for i in range(R.randint(1,5)):
   u=R.uniform(-.207,.202);a=R.choice([.224,.862,.949])
   decal(side,u,z+a+R.uniform(-.08,.058),.0003+i*.001,R.uniform(.038,.094),R.uniform(.042,.099),R.uniform(-.42,.71),R.choice([WHITE,'bridge_patchgrey','bridge_maroon','bridge_blue','bridge_red','bridge_airblue']),R,True)
def bin_row(out,path):
 token='Bridge · twin Bin'
 for i,(x,y,ang) in enumerate(bins()):
  p=(x,y);z=walk(x,y);a=xyplus(p,ang,1)
  if i==0:
   with out.begin(path,'Litter  ·  twin cabinet',.001,origin=(*p,z),prototype=token)as m:bin_frame(m,m.wall(p,a),z)
  else:out.repeat(path,'Litter  ·  twin cabinet %02d'%(i+1),token,(*p,z),ang-bins()[0][2])
  with out.begin(path,'Litter  ·  service panels %02d'%(i+1))as m:
   bin_notices(m.wall(p,a),z,rng('Bridge litter',i),i)
def decals(out,path):
 # A few torn labels, asset numbers and a distinct paint anomaly on each pole.
 with out.begin(path,'WRM plate numbers and pavement stickers')as m:
  for no,x,y,angle in lamp_positions():
   p=(x,y);z=walk(*p);R=rng('Bridge flyers',no)
   f=m.wall(p,xyplus(p,angle,1))
   f.block(-.043,.043,z+1.471,z+1.539,.108,.116,'bridge_blue')
   f.block(-.04,.04,z+1.474,z+1.534,.114,.119,'bridge_patchgrey')
   f.sign('WRM',0,.121,z+1.518,.068,.016,INK,font='narrow',extrude=.0006)
   f.sign(f'{no:02d}',0,.121,z+1.493,.047,.021,INK,font='sans',extrude=.0006)
   for i in range(R.randint(2,6)):
    a=angle+R.choice([0,.25,-.25,.5,-.5,1.])*pi
    t=m.wall(p,xyplus(p,a,1))
    if no==10 and a==angle:continue
    ma=R.choice(['bridge_patchwhite','bridge_patchgrey','bridge_railaqua','bridge_gold','bridge_maroon'])
    decal(t,R.uniform(-.012,.011),z+R.choice([1.26,1.17,.983,.474,.633])+.037*i,.110,R.uniform(.037,.061),R.uniform(.044,.088),R.uniform(-.478,.781),ma,R,i%2)
def taxi(out,path):
 p=(-4.664,37.119);z=walk(*p)
 with out.begin(path,'Taxi stance  ·  eastern rank',.002)as m:
  f=m.wall(p,xyplus(p,pi/2+.043,1))
  tube(m,p,z,2.813,.039,STEEL)
  for h in [2.432,2.719]:fix(f,0,z+h,.417,.039)
  f.poly(rounded(0,z+2.594,.539,.491,.037),.082,.111,LEAD)
  f.poly(rounded(0,z+2.594,.524,.47,.036),.109,.114,'bridge_signwhite')
  f.poly(rounded(0,z+2.594,.508,.454,.027),.113,.116,'bridge_signblack')
  f.poly(rounded(0,z+2.594,.482,.432,.021),.115,.117,'bridge_signyellow')
  disc(f,-.144,z+2.702,.12,.073,'bridge_airblue',.005,20)
  disc(f,-.144,z+2.702,.122,.071,'bridge_red',.005,20)
  disc(f,-.144,z+2.702,.125,.061,'bridge_signblue',.006,18)
  f.beam((-.186,z+2.747),(-.099,z+2.658),.124,.128,.014,'bridge_red')
  for u,h,msg,w,a in [(.076,2.721,'No waiting',.261,.044),(.069,2.66,'at any time',.221,.038),(0,2.529,'except taxis',.431,.067),(0,2.437,'5 spaces',.227,.039)]:f.sign(msg,u,.121,z+h,w,a,INK,font='sans',extrude=.0011)
def payphone(out,path):
 # New World Payphones three sides with pyramid roof. Open side on footway.
 p=(-4.993,45.745);z=walk(*p);axis=-pi/2-.009
 def wall(m):return m.wall(p,xyplus(p,axis,1))
 with out.begin(path,'NWPyramid  ·  glazed kiosk',.0025)as m:
  f=wall(m)
  def ring(w,h):
   return [f.pos(i,d,z+h)for i,d in [(-w,w),(w,w),(w,-w),(-w,-w)]]
  m.shell([ring(.507,2.23),ring(.511,2.261),ring(.487,2.283),ring(.041,2.496)],IRON)
  for sg in [-1,1]:
   for s in [-1,1]:
    m.rod(f.pos(sg*.483,s*.483,z+2.271),f.pos(sg*.036,s*.036,z+2.49),.011,LEAD,7)
    u=.438*sg;d=.438*s
    f.block(u-.036,u+.036,z-.073,z+2.153,d-.037,d+.037,IRON)
    f.block(u-.04,u+.04,z-.024,z+.18,d-.04,d+.04,'bridge_charcoal')
    f.block(u-.039,u+.039,z+2.021,z+2.103,d-.04,d+.04,'bridge_charcoal')
    for h in [.213,1.911]:
     m.cyl(f.at(u+.032*sg,d+.032*s),z+h-.011,z+h+.013,.01,AL,7)
  for j in range(4):
   g=m.wall(p,xyplus(p,axis+j*pi/2,1))
   g.block(-.494,.494,z+2.051,z+2.268,.41,.494,IRON)
   g.block(-.464,.464,z+2.069,z+2.249,.491,.497,'bridge_edge')
   g.block(-.451,.451,z+2.082,z+2.235,.496,.499,'bridge_railwhite')
   g.sign('TELEPHONE',.041,.504,z+2.151,.676,.089,INK,font='light',extrude=.0012,tracking=1.1)
   disc(g,-.367,z+2.154,.503,.054,'bridge_darkgreen',.006,20)
   g.tube([(-.399,z+2.168),(-.39,z+2.149),(-.371,z+2.133),(-.351,z+2.126),(-.336,z+2.137)],.508,.007,WHITE,6)
   for u,v in [(-.401,2.176),(-.343,2.133)]:disc(g,u,z+v,.514,.01,WHITE,.008,9)
   if j%2:
    for h,w in [(.164,.075),(.873,.051),(.983,.022),(1.989,.069)]:
     g.block(-.414,.414,z+h,z+h+w,.418,.459,IRON)
    for u in [-.391,.391]:g.block(u-.016,u+.016,z+.189,z+2.043,.427,.457,IRON)
    for a,b in [(.233,.885),(.922,1.999)]:g.block(-.389,.389,z+a,z+b,.435,.441,'window')
    for u in seq(-.342,.342,8):
     disc(g,u,z+1.104,.446,.014,WHITE,.003,8)
  f.block(-.42,.42,z+.148,z+2.064,-.467,-.391,'bridge_charcoal')
  f.block(-.41,.41,z+2.072,z+2.25,-.409,.415,STEEL)
  f.block(-.289,.289,z+2.061,z+2.102,-.261,.06,'bridge_opal')
 with out.begin(path,'New World  ·  metal keypad and cord',.0017)as m:
  f=wall(m)
  f.windowframe(0,z+.641,.608,1.201,.026,-.412,-.334,STEEL)
  f.block(-.288,.288,z+.662,z+1.82,-.39,-.339,'bridge_blue')
  f.block(-.219,.223,z+.953,z+1.613,-.342,-.215,STEEL)
  f.block(-.205,.209,z+1.384,z+1.59,-.217,-.209,'bridge_edge')
  f.block(-.112,.123,z+1.458,z+1.56,-.213,-.204,'bridge_railink')
  f.block(-.107,.118,z+1.471,z+1.55,-.212,-.201,'bridge_copper')
  f.sign('Insert coins',0,-.197,z+1.51,.155,.021,INK,font='sans',extrude=.0009)
  f.block(.147,.181,z+1.432,z+1.552,-.215,-.183,AL)
  f.block(.158,.169,z+1.448,z+1.527,-.185,-.179,INK)
  f.block(-.094,.127,z+1.097,z+1.39,-.216,-.191,LEAD)
  for j in range(4):
   for i in range(3):
    u=i*.065-.052;w=1.341-j*.064
    f.block(u-.023,u+.023,z+w-.019,z+w+.019,-.194,-.178,AL)
    f.sign('123456789*0#'[j*3+i],u,-.173,z+w,.016,.022,INK,font='sans',extrude=.0007)
  # Curved handset and knurled cord looping back to the coin housing.
  f.block(-.214,-.122,z+1.136,z+1.437,-.217,-.187,IRON)
  for h in [1.118,1.433]:
   f.rod((-.169,-.215,z+h),(-.169,-.099,z+h),.047,IRON,11,r2=.036)
   disc(f,-.169,z+h,-.083,.033,INK,.024,13)
  f.m.pipe([f.pos(-.169,d,z+h)for d,h in [(-.125,1.119),(-.099,1.176),(-.097,1.231),(-.11,1.339),(-.119,1.434)]],.025,IRON,9)
  cord=[]
  for t in seq(0,pi,28):
   cord.append(f.pos(-.103*cos(t)-.063-.053*sin(t),-.122+.163*sin(t)+.008*sin(6*t),z+1.051+.043*cos(t)-.59*sin(t)))
  m.pipe(cord,.007,AL,7)
  f.block(-.141,.151,z+.974,z+1.059,-.222,-.162,LEAD)
  f.block(-.112,.113,z+.992,z+1.043,-.171,-.158,INK)
  f.block(-.282,.282,z+1.632,z+1.788,-.348,-.332,WHITE)
  f.sign('PAYPHONE',0,-.329,z+1.75,.456,.056,'bridge_blue',font='sans',extrude=.001)
  f.sign('CASH  •  CARD',0,-.329,z+1.689,.382,.029,'bridge_blue',font='light',extrude=.001)
  f.block(-.286,.286,z+.814,z+.846,-.34,-.106,STEEL)
  # Back towards the carriageway. A made-to-measure, enamelled display.
  rear=f.sub(0,-1)
  rear.windowframe(0,z+.208,.789,1.81,.052,.447,.491,IRON)
  rear.block(-.356,.356,z+.247,z+1.983,.466,.481,'bridge_darkgreen')
  rear.block(-.311,.311,z+.39,z+1.866,.481,.484,'bridge_bus')
  rear.block(-.308,.308,z+.395,z+.887,.483,.486,'bridge_airblue')
  for i,(u,h,r)in enumerate([(0,1.47,.235),(-.118,1.439,.043),(.114,1.438,.043)]):
   disc(rear,u,z+h,.488+i*.002,r,'bridge_railwhite' if not i else 'bridge_darkgreen',.005,44)
  rear.tube([(-.119,z+1.448),(-.083,z+1.509),(0,z+1.523),(.077,z+1.513),(.117,z+1.447)],.491,.028,'bridge_darkgreen',8)
  for msg,h,w,r in [('CALL',1.149,.539,.146),('HOME',.988,.544,.143),('New World',.691,.516,.075),('PAYPHONES',.57,.498,.051)]:
   rear.sign(msg,0,.492,z+h,w,r,'bridge_railwhite',font='sans',extrude=.0012)
def main(out,root):
 path=out.group(root+' / Street furniture','Twin bins with folded sheet sides and servicing panels. New World kiosk and taxi rank sign.')
 bin_row(out,path)
 decals(out,path)
 taxi(out,path)
 payphone(out,path)
