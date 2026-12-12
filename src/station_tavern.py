"""17 Waverley Bridge. The older 3 x 7 bay block, the smaller working wings and two licensed gardens.
Dimensions from the survey, phase-five DSM and observed photographs. Synthetic fittings beyond the glass.
"""
from station_lib import *
from station_bloom import basket,planter
Z=60.173
D=10.145
B=BREADTH
NORTH=-7.386
SOUTH=28.784
NB=8.566
SB=10.287
OVER=17.392
BACK=side((B,-D),(0,-D))
N=side((0,-NB),(0,0))
SU=side((B,0),(B,-SB))
F='station_limecoat'
grey='station_pearlgrey'
dado='station_plinth'
wood='station_oak'
def cornice(f):
 # Continuous planted cornice, cyma and drip caps. Horizontal wash and water table.
 L=f.L
 f.section(-.112,L+.112,[(0,Z+3.536),(.073,Z+3.536),(.116,Z+3.574),(.144,Z+3.589),(.152,Z+3.613),(.173,Z+3.623),(.173,Z+3.692),(.202,Z+3.697),(.215,Z+3.718),(.213,Z+3.742),(.174,Z+3.765),(.095,Z+3.784),(-.401,Z+3.784),(-.401,Z+3.579)],F,.995,.091)
 f.block(-.076,L+.071,Z+3.757,Z+4.224,-.377,.092,grey,.96,.061)
 f.section(-.239,L+.239,[(-.479,Z+4.151),(.086,Z+4.151),(.108,Z+4.177),(.138,Z+4.202),(.156,Z+4.244),(.185,Z+4.281),(.214,Z+4.289),(.213,Z+4.309),(.238,Z+4.321),(.246,Z+4.369),(.275,Z+4.374),(.289,Z+4.437),(.293,Z+4.465),(-.479,Z+4.465)],F,.981,.041)
 # Rolled asphalt with standing-seam gutters.
 f.block(-.273,L+.277,Z+4.457,Z+4.492,-.502,.319,'station_rail',.898,.176)
 for i in range(ceil(L/1.265)):
  u=i*1.264
  f.block(u-.013,u+.013,Z+4.425,Z+4.511,-.44,.332,ZINC,.827,.26)
def pilaster(f,x):
 # Paired, stepped Tuscan pilasters. Buttress absorbs the change of level.
 mass=.193
 f.block(x-mass-.042,x+mass+.042,Z+.834,Z+1.017,-.119,.168,F,.932,.124)
 f.section(x-.214,x+.214,[(.026,Z+.953),(.17,Z+.953),(.183,Z+.978),(.18,Z+.996),(.146,Z+1.026),(.123,Z+1.068),(.129,Z+1.086),(.114,Z+1.097),(.026,Z+1.103)],F)
 f.block(x-mass,x+mass,Z+1.035,Z+3.203,-.135,.109,F,1.013,.06)
 f.block(x-.218,x+.218,Z+3.098,Z+3.125,-.096,.142,F)
 f.section(x-.243,x+.243,[(.022,Z+3.121),(.153,Z+3.121),(.152,Z+3.153),(.13,Z+3.17),(.127,Z+3.321),(.151,Z+3.363),(.169,Z+3.397),(.221,Z+3.461),(.244,Z+3.474),(.251,Z+3.527),(.247,Z+3.554),(.267,Z+3.575),(.264,Z+3.61),(-.064,Z+3.621),(-.043,Z+3.137)],F,1,.091)
def plinth(f,a,b,d=.133):
 f.block(a,b,Z-.566,Z+.236,-.226,d+.023,'station_cement',.571,.336)
 f.block(a,b,Z+.216,Z+.275,-.183,d+.041,'station_cement',.713,.219)
 f.block(a,b,Z+.274,Z+.771,-.115,d,dado,.947,.123)
 f.section(a-.011,b+.012,[(-.031,Z+.715),(d,Z+.715),(d+.024,Z+.761),(d+.042,Z+.773),(d+.081,Z+.816),(d+.091,Z+.88),(d+.039,Z+.912),(-.043,Z+.914)],dado,.94,.153)
def bay(f,x,door=False,blind=False,c=F):
 # Full return on reveals so that the repeated arch reads correctly at grazing angles.
 h=Z+2.557;r=.816
 l=x-r;b=x+r
 if not blind:
  for s in [-1,1]:
   u=x+r*s
   f.block(min(u,u+s*.063),max(u,u+s*.063),Z+(.02 if door else .893),h,-.34,.025,dado,.944,.147)
   f.block(min(u,u+s*.113),max(u,u+s*.113),h-.126,h,-.245,.09,c,.926,.144)
   f.block(min(u,u+s*.132),max(u,u+s*.132),h-.053,h+.012,-.243,.121,c,.994,.081)
  profile=[(r-.007,-.236),(r-.007,.018),(r+.03,.044),(r+.051,.035),(r+.056,.063),(r+.086,.071),(r+.108,.052),(r+.125,.067),(r+.146,.084),(r+.165,.086),(r+.177,.106),(r+.199,.101),(r+.213,.085),(r+.21,.041),(r+.208,-.036)]
  sweep(f,profile,x,h,n=32,ma=c,w=.128)
  f.block(l-.096,b+.096,h-.029,h+.049,-.316,.053,c)
  f.block(l-.126,b+.128,h+.013,h+.047,-.166,.126,c)
  # Key-block above the springing, casting a real shadow on the arch.
  f.extrusion([(x-.108,h+r-.031),(x+.108,h+r-.031),(x+.176,Z+3.513),(x+.224,Z+3.569),(x-.222,Z+3.569),(x-.176,Z+3.513)],-.132,.163,c,1.088,.041)
  f.block(x-.205,x+.206,Z+3.53,Z+3.566,.119,.183,c)
def pub_window(f,x,door=False,off=False):
 top=Z+2.512
 h=Z+2.598;r=.812
 l=x-r;b=x+r
 f.block(l-.019,b+.018,top-.088,h,-.253,-.051,WHITE)
 f.block(l-.023,b+.022,top-.093,top-.07,-.189,-.038,'station_pearl')
 f.block(l-.011,b+.01,h-.078,h-.043,-.167,.008,WHITE)
 # Deep transom and separate curved toplight.
 sweep(f,[(.768,-.226),(.768,-.122),(.838,-.123),(.838,-.212)],x,h,n=27,ma=WHITE)
 f.face(arc(x,h,.778,27),-.162,'shopglass')
 if door:
  f.block(x-.323,x+.322,h-.103,h+.002,-.132,-.011,K)
  f.sign('17     WAVERLEY   BRIDGE',x,-.001,h-.057,.537,.042,'signwhite',font='sans',tracking=1.06,extrude=.002)
  for sign in (-1,1):
   u=x+sign*.773
   f.block(u-.069,u+.071,Z-.032,top,-.273,-.045,'station_panels')
   f.block(u-.085,u+.089,Z+.05,top-.078,-.229,-.039,'station_panels')
   # Pairs of timber leaves swing inward, keeping the principal view to the saloon.
   a=f.at(u,-.126)
   g=Wall(f.m,a,f.at(u-sign*.227,-.817))
   for t in [g,g.sub(g.L,0)]:
    t.block(0,t.L,Z+.026,top-.09,-.021,.021,wood,.879)
    for low,ht in ((.178,.437),(.712,1.101),(1.924,.341)):
     t.windowframe(t.L*.5,Z+low,t.L-.176,ht,.038,.018,.051,'station_panels')
     t.windowframe(t.L*.5,Z+low+.044,t.L-.262,ht-.087,.014,.011,.038,'station_oak')
    t.block(.018,t.L-.016,Z+.031,Z+.143,.01,.03,'brass')
    t.rod((t.L-.079,.047,Z+.894),(t.L-.079,.064,Z+1.336),.018,G)
  f.block(l-.094,b+.091,Z-.128,Z+.026,-.627,.216,'step')
  f.block(l-.061,b+.062,Z+.021,Z+.034,-.158,.128,'station_gold')
 else:
  f.windowframe(x,Z+.941,r*2+.026,top-(Z+.912),.063,-.216,-.077,WHITE)
  f.block(l-.024,b+.022,Z+.886,Z+.963,-.293,.008,WHITE,.96,.123)
  f.block(l-.02,b+.02,Z+.916,Z+.959,-.09,.028,G)
  f.panel(l+.032,b-.031,Z+.969,top-.079,-.18,'rainpane' if off else 'shopglass')
  f.block(l-.046,b+.045,Z+.812,Z+.896,-.271,.072,dado,.971,.191)
def handlesign(f,x,d,z,s,w,h=.232):
 # Two-layer cut letters: dark return and gilded face.
 f.sign(s,x,d,z,w,h,K,font='light',tracking=1.091,extrude=.032)
 f.sign(s,x,d+.038,z,w,h,'station_gilt',font='light',tracking=1.091,extrude=.006)
def parlour(out,path):
 with out.begin(path,'Seven round heads  ·  mineral paint and shadow lines',.005)as m,out.begin(path,'Opening lights  ·  timber and glass',.003)as j,out.begin(path,'Limestone Tuscan capitals and arch profiles',.003)as a,out.begin(path,'Rainwater goods, conduit and frieze')as roof:
  c=BASE.swap(m);f=c.swap(a);b=c.swap(j);q=c.swap(roof)
  m.solid(Polygon([c.at(0,0),c.at(B,0),c.at(B,-D),c.at(0,-D)]),59.543,Z+.004,'station_stain',1.031,.192)
  # Main elevation. The seven bays are centred on the actual doorway.
  px=2.862
  xs=[B*.5+px*(i-3)for i in range(7)]
  holes=[Polygon(arcwindow(u,Z-.018 if i==3 else Z+.951,1.632,Z+2.557,.816,32))for i,u in enumerate(xs)]
  c.poly(box(0,Z-.532,B,Z+3.645).difference(unary_union(holes)),-.315,0,grey,1.014,.121,dado)
  for i,u in enumerate(xs):
   bay(f,u,i==3)
   pub_window(b,u,i==3,i in (0,1,6))
   if i!=3:
    plinth(f,u-1.358,u+1.356,.001)
    f.block(u-.814,u+.811,Z+.883,Z+.915,-.176,.061,grey)
  for i,u in enumerate(seq(B*.5-3.5*px,B*.5+3.5*px,7)):
   xx=[u-.256,u+.256]
   for x in xx:pilaster(f,x)
   plinth(f,u-.489,u+.491)
   f.block(u-.479,u+.475,Z+.271,Z+.673,.086,.148,grey,.862,.188)
  cornice(f)
  # Seat-height spandrel and warm white sill under the centre light.
  handlesign(q,B*.5,.166,Z+3.957,'THE BOOKING OFFICE',5.391,.283)
  for x,s,w in [(4.256,'WETHERSPOON',3.788),(B-4.214,'FREE HOUSE',3.375)]:
   q.sign(s,x,.137,Z+3.955,w,.207,K,font='sans',tracking=1.192,extrude=.033)
  for i,u in enumerate([B*.5+px*(i-3.5) for i in range(8)]):
   p=q.at(u,.108)
   globe(roof,p,Z+4.486,K,'station_opal',1.044)
   if i:
    q.m.pipe([q.pos(u-px,.094,Z+5.186),q.pos(u-px*.74,.052,Z+5.115),q.pos(u-px*.51,.047,Z+5.092),q.pos(u-px*.263,.057,Z+5.149),q.pos(u,.094,Z+5.186)],.007,'station_black',4)
  # Continuous box wall under the secondary wing at the rear.
  for wing in [N,SU]:
   c=wing.swap(m);f=wing.swap(a);q=wing.swap(roof);b=wing.swap(j)
   x=f.L*.521 if wing is SU else f.L*.471
   hole=Polygon(arcwindow(x,Z-.013,1.632,Z+2.557,.816,28))
   c.poly(box(0,Z-.327,c.L,Z+3.619).difference(hole),-.381,0,grey,1.002,.121,dado)
   bay(f,x,True)
   for left,right in [(0,x-.792),(x+.792,c.L)]:
    plinth(f,left,right,.061)
    f.block(left,right,Z+2.05,Z+2.116,-.131,.042,dado)
    f.block(left,right,Z+2.122,Z+2.171,-.171,.079,F)
   for i,u in enumerate([.476,x-1.337,x+1.338,c.L-.476]):
    for y in [u-.253,u+.253]:pilaster(f,y)
    plinth(f,u-.469,u+.468,.16)
   cornice(f)
   handlesign(q,x,.164,Z+3.958,'THE BOOKING OFFICE',min(f.L-1.,5.02),.263)
   # A dark-framed side door facing each beer garden.
   b.face(arc(x,Z+2.563,.826,25),-.218,grey,.831,.236)
   b.block(x-.787,x+.787,Z-.017,Z+2.561,-.329,-.159,'station_black')
   b.windowframe(x,Z-.011,1.593,2.623,.113,-.267,-.064,'station_panels')
   b.block(x-.727,x+.727,Z+.126,Z+2.474,-.187,-.153,'station_darkoak')
   b.block(x-.689,x+.689,Z+.066,Z+.201,-.176,-.141,G)
   for k in (-1,1):
    b.windowframe(x+k*.339,Z+.318,.614,.814,.054,-.184,-.083,'station_stain')
    b.windowframe(x+k*.339,Z+1.242,.614,.964,.052,-.186,-.086,'station_stain')
    b.panel(x+k*.339-.256,x+k*.339+.256,Z+1.291,Z+2.159,-.105,'station_coach' if wing is N else 'stationglass')
    b.rod((x+k*.126,-.032,Z+.879),(x+k*.126,-.032,Z+1.426),.019,G)
   tablet(b,x,-.024,Z+1.843,.441,.136,K,'GARDEN','ivory',.011)
   b.block(x-.94,x+.94,Z-.165,Z+.034,-.394,.363,'step')
   b.block(x-.976,x+.977,Z-.286,Z-.136,.178,.669,'step')
   for k in (-1,1):
    u=x+1.037*k
    q.block(u-.072,u+.072,Z+2.583,Z+2.847,-.061,.047,K)
    q.rod((u,.024,Z+2.692),(u,.188,Z+2.692),.041,K)
    roof.cyl(q.at(u,.19),Z+2.619,Z+2.853,.062,K)
    roof.ball(q.pos(u,.19,Z+2.949),.129,'station_opal',12,7)
   for u in [.47,c.L-.47]:
    # Small shoe, swan neck and pipe under the end of the gutter.
    d=.178
    roof.pipe([q.pos(u,y,Z+h)for h,y in [(.10,.36),(.217,.277),(.883,.277),(1.18,d),(2.928,d),(3.27,.308),(3.463,.308)]],.041,K,9,.927,.267)
    for h,y in [(.33,.277),(1.25,d),(2.522,d)]:
     roof.cyl(q.at(u,y),Z+h-.036,Z+h+.037,.056,'station_rail',9,.751,.381)
     q.block(u-.078,u+.078,Z+h-.023,Z+h+.027,.068,y-.016,K)
    roof.lathe(q.at(u,.311),[(Z+3.341,.054),(Z+3.434,.097),(Z+3.449,.117),(Z+3.493,.122),(Z+3.524,.103)],K,9,.961,.201)
   if wing is N:
    f.block(-1.625,0,Z-.279,Z+4.208,-.257,0,grey)
    f.block(-1.626,0,Z+4.135,Z+4.283,-.347,.061,'station_rail')
  # Rear wall retains one opening through to the service wing.
  c=BACK.swap(m)
  c.poly(box(0,Z-.163,c.L,Z+3.687).difference(box(3.478,Z,4.942,Z+2.39)),-.286,.018,'station_panels')
def glasshouse(out,path):
 with out.begin(path,'Lead roof, skylight and fan caps',.004)as m:
  f=BASE.swap(m)
  # Flat main deck falls gently towards the rear gutters.
  f.section(-.023,B+.023,[(-D-.26,Z+3.611),(-.144,Z+3.611),(-.117,Z+4.354),(-D-.263,Z+4.115)],'station_rail',.752,.244)
  f.block(-.016,B+.016,Z+3.576,Z+3.656,-D+.026,-.173,'station_cream')
  for x in seq(.16,B-.155,12):
   f.rod((x,-.261,Z+4.341),(x,-D-.239,Z+4.132),.024,ZINC,7)
  for x in seq(1.948,B-1.966,5):
   p=f.at(x,-3.746)
   m.lathe(p,[(Z+4.176,.357),(Z+4.298,.357),(Z+4.347,.254),(Z+4.427,.217),(Z+4.44,.317),(Z+4.56,.361),(Z+4.643,.337),(Z+4.704,.287),(Z+4.733,.159)],ZINC,16,.922,.214)
   for a in seq(0,tau,12)[:-1]:
    u=xyplus(p,a,.259);v=xyplus(p,a+.156,.314)
    m.rod((*u,Z+4.341),(*v,Z+4.426),.014,'station_black',5)
  f.block(1.347,B-1.335,Z+4.057,Z+4.408,-D+.436,-D+2.125,'station_rail')
  for sign in [-1,1]:
   d=-D+1.282
   for l,r in zip(seq(1.348,B-1.361,15),seq(1.348,B-1.361,15)[1:]):
    p=f.pos(l,d+sign*.814,Z+4.398);q=f.pos(r,d+sign*.814,Z+4.398)
    a=f.pos(l,d,Z+4.785);b=f.pos(r,d,Z+4.785)
    m.face([q,p,a,b]if sign<0 else[p,q,b,a],'glazing',.884)
    m.rod(p,a,.047,'station_stainless',6)
    m.rod(p,q,.043,'station_stainless',6)
   m.rod(q,b,.049,'station_stainless',6)
   m.rod(f.pos(1.341,d,Z+4.782),f.pos(B-1.332,d,Z+4.782),.066,'station_stainless',6)
  for l in (1.349,B-1.354):
   f.section(l-.025,l+.025,[(-D+.453,Z+4.39),(-D+2.112,Z+4.39),(-D+1.284,Z+4.769)],'station_rail')
  # East back-of-house blocks, shallow pitched roofs and slatted ventilation plant.
  f.block(-.017,B+.017,Z-.381,Z+3.819,-OVER,-D+.088,'station_dado',.78,.344)
  f.block(-.077,B+.077,Z+3.72,Z+4.024,-OVER-.095,-D+.065,'station_rail',.746,.428)
  for u in seq(2.217,B-3.125,5):
   f.block(u-.825,u+.826,Z+4.017,Z+4.987,-15.961,-15.036,'station_zinc')
   f.block(u-.856,u+.857,Z+4.952,Z+5.033,-15.993,-14.995,'station_rail')
   for x in [u-.401,u+.401]:
    f.rod((x,-15.101,Z+4.51),(x,-14.962,Z+4.51),.339,K,18)
    for h in seq(.086,.315,4):f.tube(ngon(x,Z+4.51,h,16),-14.938,.014,'station_rail',5,closed=True)
   f.block(u-.867,u+.865,Z+4.15,Z+4.287,-16.641,-15.487,'station_zinc')
  for l,r,depth in [(NORTH,.18,NB),(B-.134,SOUTH,SB)]:
   roof=(depth+OVER)*.5
   start=l if l>0 else l+2.417
   f.block(start,r,Z-.389,Z+2.813,-OVER,-depth,'station_dado',.822,.243)
   f.section(start-.065,r+.099,[(-OVER-.101,Z+2.792),(-depth+.112,Z+2.791),(-depth+.114,Z+2.942),(-roof,Z+4.284),(-OVER-.112,Z+2.941)],'station_rail',.782,.218)
   if l<0:north_glass(f,l,depth,start,roof)
   else:south_louvre(f,r,depth,roof)
   for i in seq(l+.024,r-.023,10):
    f.rod((i,-OVER-.116,Z+2.938),(i,-roof,Z+4.309),.017,IRON,5)
    f.rod((i,-depth+.107,Z+2.939),(i,-roof,Z+4.31),.017,IRON,5)
   f.rod((l-.099,-roof,Z+4.316),(r+.09,-roof,Z+4.317),.056,ZINC,8)
   u=f.sub(start,r,-depth)
   for x in [1.354,u.L-1.672]:
    u.windowframe(x,Z+.071,1.21,2.333,.081,-.06,.079,K)
    u.block(x-.554,x+.554,Z+.102,Z+2.36,-.071,.022,'station_fir',.624)
    u.rod((x+.476,.036,Z+1.025),(x+.476,.086,Z+1.026),.044,'station_stainless')
    tablet(u,x,.071,Z+1.746,.477,.117,'signwhite','STAFF ONLY',K,.009)
   for x in (u.L/2,):
    u.windowframe(x,Z+1.024,1.638,1.204,.084,-.04,.082,grey)
    u.panel(x-.749,x+.749,Z+1.065,Z+2.177,.022,'glass')
    for y in seq(Z+1.142,Z+2.167,9):u.block(x-.747,x+.748,y,y+.079,.056,.11,'station_rail')
def main(out):
 path=out.group(PATH+' / 17 · The Booking Office','The former parcels office on Waverley Bridge, 1898–1900. Seven bays to Waverley Bridge and two courtyards. The pub is distinct from the main Booking Hall inside the station.',OSM='377738789',HES='LB30270')
 parlour(out,path)
 glasshouse(out,path)
 exterior(out,path)
 saloon(out,path)
 terraces(out,path)
def blackboard(f,x,d,z,texts,w=.621,h=.848,paper='station_black',ink='paper',border='station_stain',top='station_gold'):
 # Fully raised menu insert with separate retaining frame and hinges.
 f.block(x-w/2,x+w/2,z-h/2,z+h/2,d-.041,d,paper)
 f.windowframe(x,z-h/2,w,h,.035,d-.057,d+.021,border)
 f.windowframe(x,z-h/2+.049,w-.098,h-.098,.005,d+.001,d+.008,ink)
 f.block(x-w*.549,x+w*.549,z+h/2,z+h/2+.031,d-.057,d+.043,border)
 f.block(x-w*.544,x+w*.544,z-h/2-.027,z-h/2,d-.062,d+.036,border)
 f.sign(texts[0],x,d+.011,z+h*.337,w*.718,h*.096,top,font='carved',tracking=1.071,extrude=.002)
 hline=h*.224+z
 for v in (hline,z-h*.26):f.block(x-w*.306,x+w*.306,v-.003,v+.003,d+.001,d+.006,top)
 for i,s in enumerate(texts[1:]):
  u=hline-h*.071-i*h*.351/max(1,len(texts)-2)
  f.sign(s,x,d+.009,u,w*.742,h*.056,ink,font='italic'if i==0 else'light',tracking=1.067,extrude=.0019)
 f.sign('17  ·  WAVERLEY BRIDGE',x,d+.011,z-h*.338,w*.591,h*.034,top,font='sans',tracking=1.14,extrude=.002)
 for k in (-1,1):
  f.rod((x+.44*w*k,d-.031,z-.43*h),(x+.44*w*k,d-.055,z-.629*h),.017,border,6)
def hangingboard(f,x,z):
 # A two-sided swinging pub sign exactly in the line of the original long view.
 f.block(x-.068,x+.068,z-.369,z+.142,.107,.224,K)
 f.rod((x,.13,z+.068),(x,1.412,z+.068),.026,K,8)
 f.rod((x,.121,z-.291),(x,.753,z+.066),.018,K,7)
 f.m.ball(f.pos(x,1.429,z+.068),.039,'brass',9,5)
 h=f.m.wall(f.at(x,.397),f.at(x,1.301))
 for g in (h,h.sub(h.L,0)):
  for p in (.154,g.L-.148):
   g.rod((p,.011,z-.082),(p,.011,z+.077),.011,'iron',6)
  tablet(g,g.L*.5,.048,z-.312,g.L,.497,'station_cream','',K,.024)
  g.sign('T H E',g.L*.5,.061,z-.176,.187,.038,K,font='carved',extrude=.004)
  g.sign('BOOKING OFFICE',g.L*.5,.064,z-.291,.812,.083,K,font='sans',tracking=1.061,extrude=.004)
  g.sign('W E T H E R S P O O N',g.L*.5,.06,z-.445,.611,.033,K,font='sans',extrude=.003)
  g.block(.125,g.L-.122,z-.373,z-.365,.044,.061,'station_gold')
def etching(f,x,index):
 # The real outer windows carry railway images. Replace them by little line drawings
 # in cut vinyl, never pictures on cards. Lines sit behind the original translucent panes.
 bottom=Z+1.087;d=-.209
 u=x-.71;r=x+.711
 grey='station_dado';milk='station_cream';ink='station_black'
 f.panel(u,r,bottom-.077,bottom+1.312,-.217,'station_sign')
 f.windowframe(x,bottom-.033,1.321,1.287,.019,-.216,d,grey)
 # Horizon, station ribs and telegraph mast.
 for i in range(3):
  f.block(u+.086,r-.091,bottom+.865+i*.086,bottom+.873+i*.086,d,d+.0017,grey)
 for i in range(7):
  y=x-.571+i*.191
  f.block(y-.006,y+.006,bottom+.62,bottom+1.046,d+.002,d+.003,grey)
 # Rail bridge and converging sleepers.
 for i in (-1,1):
  f.beam((x+.533*i,bottom+.282),(x+.107*i,bottom+.579),d+.004,d+.005,.017,milk)
 for i in range(4):
  h=bottom+.28+.053*i
  f.block(x-.521+i*.069,x+.518-i*.069,h,h+.012,d+.002,d+.004,grey)
 # Short saloon coach on the viaduct.
 f.block(u+.131,r-.131,bottom+.504,bottom+.746,d+.006,d+.008,grey)
 for u0 in seq(u+.181,r-.181,8):
  f.block(u0-.046,u0+.046,bottom+.546,bottom+.723,d+.009,d+.011,ink)
 for u0 in seq(u+.226,r-.225,5):
  f.rod((u0,d+.008,bottom+.473),(u0,d+.014,bottom+.473),.059,ink,12)
  f.tube(ngon(u0,bottom+.473,.042,11),d+.017,.005,grey,4,closed=True)
 f.block(u+.083,r-.083,bottom+.728,bottom+.763,d+.012,d+.014,milk)
 f.sign(['NORTH  BRITISH','WAVERLEY','EDINBURGH'][index],x,d+.027,bottom+.171,1.019,.096,milk,font='carved',tracking=1.16,extrude=.001)
 f.sign(['RAILWAY','1898 – 1900','SCOTLAND'][index],x,d+.027,bottom+.076,.488,.041,grey,font='carved',tracking=1.138,extrude=.001)
def exterior(out,path):
 with out.begin(path,'Wrought brackets, menu cases and ironwork',.002)as m,out.begin(path,'Street tables, signs and raised lettering')as j:
  f=BASE.swap(m);q=BASE.swap(j)
  X=[B*.5+2.862*(i-3.5) for i in range(8)]
  for i,u in enumerate(X):
   basket(out,path,q,u,Z+3.061-.04*cos(i),i)
  for i,u in enumerate([B*.5+2.862*(i-3)for i in (0,1,6)]):etching(q,u,i)
  blackboard(f,X[3],.209,Z+1.564,['FREE HOUSE','Cask ales','Draught lager','Craft beer','Single malt','House wines'],.629,.923,border='station_black')
  blackboard(f,X[4],.207,Z+1.601,['THE MENU','Breakfast','Soup of the day','Steak and ale pie','Fish and chips','Coffee and cake'],.594,.769,'linen','station_sign',G,'station_stain')
  for u in [X[3],X[4]]:
   f.block(u-.118,u+.122,Z+.86,Z+1.29,.129,.171,'station_rail')
  # Dome security light and older wall fittings.
  for u in [X[2],X[5]]:
   f.block(u-.109,u+.108,Z+3.056,Z+3.241,-.014,.112,'station_pearl')
   f.rod((u,.038,Z+3.185),(u,.273,Z+3.168),.049,WHITE)
   m.lathe(f.at(u,.274),[(Z+3.023,.088),(Z+3.091,.106),(Z+3.126,.109),(Z+3.145,.073),(Z+3.182,.073)],WHITE,14)
   m.ball(f.pos(u,.275,Z+3.029),.081,'stationglass',12,7)
  hangingboard(f,X[0]+.035,Z+3.827)
  # Two-menu easel projects into the street just north of the lobby.
  u=B*.5-2.484
  z=grade(*f.at(u,1.051))+.148
  for i,delta in enumerate([.815,1.173]):
   g=Wall(m,f.at(u-.29,delta-.135),f.at(u+.29,delta+.135))
   if not i:g=g.sub(g.L,0)
   for k in (.035,g.L-.033):
    g.rod((k,.093,z),(k,-.159,z+1.112),.025,'station_oak',7,square=True)
   blackboard(g,g.L*.5,-.016,z+.681,['TAKEAWAY','Coffee to go','Tea · Espresso','Latte','Cappuccino'],.572,.818,border='station_oak')
  # Old newspaper rack, elm table tops and rain-damp chairs. Leave the doorway clear.
  for i,u in enumerate([1.699,4.808,6.731,14.306,16.835,19.474]):
   z=grade(*q.at(u,.681))+.137
   outdoor_table(out,path,q,u,.681,z,i)
def outdoor_table(out,path,f,u,d,z,k):
 p=f.pos(u,d,z)
 m=make_instance(out,path,'outtable','Rain-stained timber and iron table',p,f.angle,bevel=.004)
 if m:
  with m:
   q=align(p[:2],f.angle).swap(m)
   table(q,0,0,z,.333,.755,'station_oak',K,True)
   for j in (1,3,5,7):coachbolt(q,-.319+.079*j,.298,z+.723,'station_stainless',.009)
 for sign in (-1,1):
  a=u+.519*sign;dd=d+.059*sin(k+sign)
  ang=-sign*pi*.484+.138*sin(3*k+sign)
  p=f.pos(a,dd,z)
  key=k%3 if sign==1 else (k+1)%3
  m=make_instance(out,path,'steelchair'+str(key),'Bent-steel café chair',p,f.angle+ang)
  if not m:continue
  with m:
   q=align(p[:2],f.angle+ang).swap(m)
   color=['station_red','station_black','station_fir'][key]
   for j in [-1,1]:
    for h in [-1,1]:
     q.rod((.191*j,.187*h,z),(.151*j,.158*h,z+.441),.016,color,6,r2=.023)
     q.rod((.184*j,.181*h,z),(.184*j,.181*h,z+.021),.021,K,6)
    q.m.pipe([q.pos(.148*j,-.155,z+.428),q.pos(.165*j,-.218,z+.75),q.pos(.156*j,-.222,z+.819),q.pos(.091*j,-.221,z+.844),q.pos(0,-.224,z+.848)],.017,color,6)
    q.rod((.171*j,-.17,z+.254),(.171*j,.167,z+.254),.014,color,6)
   for j in range(4):
    q.block(-.186,.186,z+.412,z+.446,-.194+.096*j,-.103+.096*j,color)
   q.block(-.157,.156,z+.649,z+.814,-.226,-.21,color)
   q.block(-.14,.14,z+.691,z+.793,-.238,-.198,color,.871)

def saloon(out,path):
 with out.begin(path,'Saloon  ·  brass rail, long bar and booth partitions',.003)as m,out.begin(path,'Saloon  ·  etched mirrors, taps and fluted lights')as j:
  f=BASE.swap(m);q=BASE.swap(j)
  # Internal timber screen and vestibule deep enough to clear the swing of the outer doors.
  x=B*.5
  for s in [-1,1]:
   u=x+s*1.141
   f.block(u-.071,u+.071,Z,Z+2.701,-2.021,-.218,'station_panels')
   f.windowframe(u,Z+.27,.211,2.23,.026,-2.072,-2.028,'station_backbar')
   f.block(u-.092,u+.09,Z+2.261,Z+2.413,-2.062,-.221,'station_oak')
   f.block(u-.098,u+.096,Z+.139,Z+.239,-2.051,-.236,G)
  f.block(x-1.231,x+1.232,Z+2.607,Z+2.747,-2.071,-.176,'station_stain')
  f.block(x-1.051,x+1.051,Z+.011,Z+.026,-2.054,-.178,'station_umber')
  # Entrance mat and brass threshold surround kept level on the sloping pavement.
  q.windowframe(x,Z+.037,2.232,2.646,.082,-2.154,-2.0,'station_stain')
  for s in [-1,1]:
   q.block(x+s*.961-.13,x+s*.961+.131,Z+.128,Z+2.351,-2.121,-2.076,'station_panels')
   q.windowframe(x+s*.961,Z+.467,.233,1.764,.035,-2.116,-2.056,G)
   q.panel(x+s*.961-.091,x+s*.961+.091,Z+.518,Z+2.179,-2.049,'stationglass')
  f.block(x-1.113,x+1.115,Z+2.302,Z+2.619,-2.144,-1.913,'station_stain')
  tablet(f,x,-1.886,Z+2.448,1.071,.181,'station_black','THE  SALOON',G,.013,'carved')
  # Full-height tiled backbar with a bent return and individual bottle banks.
  left=4.307;right=16.409
  f.block(left,right,Z,Z+1.051,-9.053,-8.132,'station_darkoak')
  f.block(left-.068,right+.063,Z+1.034,Z+1.147,-9.134,-8.04,'station_oak')
  f.block(left,right,Z+.916,Z+.976,-8.181,-8.064,G)
  f.block(left,right,Z+.014,Z+.164,-8.382,-8.052,'station_rail')
  f.rod((left,-7.991,Z+.196),(right,-7.991,Z+.196),.028,G)
  for u in seq(left+.206,right-.197,7):
   f.rod((u,-8.168,Z+.128),(u,-7.999,Z+.194),.021,G)
  for a,b in zip(seq(left,right,12),seq(left,right,12)[1:]):
   f.windowframe((a+b)/2,Z+.218,b-a-.067,.634,.054,-8.153,-8.087,'station_stain')
   f.block(a+.106,b-.106,Z+.276,Z+.798,-8.146,-8.119,'station_panels',.824)
   f.block(a+.021,a+.039,Z+.149,Z+.902,-8.149,-8.082,'station_maple')
  R=rng('the long bar')
  for i in range(5):
   u=4.784+2.587*i
   j.cyl(q.at(u,-8.439),Z+1.144,Z+1.527,.037,'station_stainless',8)
   q.rod((u-.411,-8.441,Z+1.492),(u+.433,-8.441,Z+1.492),.037,G,8)
   for k in range(4):
    x=u+(k-1.5)*.246
    col=R.choice(['station_red','station_claret',E,'station_coach','station_fir'])
    q.rod((x,-8.451,Z+1.521),(x,-8.248,Z+1.521),.026,G,7)
    q.rod((x,-8.236,Z+1.363),(x,-8.236,Z+1.529),.018,'station_stainless')
    q.rod((x,-8.284,Z+1.517),(x,-8.321,Z+1.726),.026,'station_black')
    q.rod((x,-8.286,Z+1.602),(x,-8.211,Z+1.602),.077,col,11)
    q.tube(ngon(x,Z+1.602,.062,12),-8.203,.008,G,5,closed=True)
  for i in range(8):
   u=3.217+1.969*i
   f.block(u-.074,u+.079,Z,Z+3.607,-9.973,-9.486,'station_panels')
   f.block(u-.11,u+.109,Z+2.659,Z+2.817,-9.923,-9.383,'station_maple')
   if i==7:continue
   f.panel(u+.064,u+1.912,Z+1.163,Z+2.868,-9.769,'glazing')
   for k in range(3):
    h=Z+1.191+.482*k
    f.block(u+.023,u+1.941,h,h+.047,-9.723,-9.378,'station_oak')
    f.block(u+.089,u+1.881,h+.069,h+.10,-9.741,-9.691,'station_warm')
    a=q.pos(u+.112,-9.528,h+.046)
    batch=make_instance(out,path,'backbar'+str(i%3),'A shelf of single malts',a,q.angle)
    if batch:
     with batch:
      g=q.swap(batch)
      for ix in range(12):
       x0=u+.153+ix*.141+R.uniform(-.023,.023)
       bottle(batch,g.at(x0,-9.538+R.uniform(-.066,.078)),h+.047,R.uniform(.244,.36),R.choice(['bottleglass','station_claret','station_oak','station_backbar']),R.choice(['paper','linen','red','sand']),True)
  tablet(f,10.132,-9.413,Z+3.111,13.85,.505,'station_black','T H E    N O R T H    B R I T I S H    R A I L W A Y',G,.039,'carved')
  # Timber beams and aged-cream ceiling coves follow the old roof lights.
  for i,u in enumerate(seq(.585,B-.657,7)):
   f.block(u-.067,u+.068,Z+3.331,Z+3.656,-9.975,-.209,'station_maple')
   f.block(u-.131,u+.133,Z+3.309,Z+3.359,-9.986,-.184,'station_oak')
   f.block(u-.058,u+.059,Z+.056,Z+3.376,-6.528,-6.335,'station_darkoak')
   f.block(u-.104,u+.103,Z+2.963,Z+3.391,-6.593,-6.278,'station_panels')
   for s in (-1,1):
    g=f.sub(u,u+1,-6.459);t=g.swap(j)
    g.beam((.014,Z+2.827),(.435*s,Z+3.345),-.079,.081,.051,'station_oak')
    g.beam((.014,Z+3.049),(.32*s,Z+3.349),-.081,.087,.039,'station_oak')
   # A few wide-pool lamps light the bar, the rest use continuous filaments.
   for k,d in enumerate([-2.05,-4.542,-7.39]):
    if i in [3,4]and k==0:continue
    p=q.at(u+.15,d)
    pendant(j,p,Z+2.422+.039*cos(i+k),Z+3.613,.236,'station_gold','station_warm',30 if (i+k)%3==0 else 0)
    j.lathe(p,[(Z+2.346,.063),(Z+2.387,.089),(Z+2.427,.107)],'station_table',10)
  for u in [4.071,10.578,16.671]:
   out.light(path,'Bounced incandescent light',q.pos(u,-6.82,Z+3.145),[1,.449,.208],176,.32,q.pos(u,-8.39,Z+1.041),[3.924,1.094])
   out.light(path,'Light from the ceiling coffers',q.pos(u,-2.309,Z+3.11 if u!=10.578 else Z+2.474),[1,.476,.216],119,.266,q.pos(u,-.671,Z+1.386),[2.091,1.25])
  # Banquettes face the road. Copper candle holders give small highlights behind the glazing.
  for i in range(7):
   u=B*.5+2.862*(i-3)
   if i==3:continue
   f.block(u-.862,u+.865,Z+.063,Z+.417,-1.972,-1.327,'station_oak')
   f.block(u-.863,u+.866,Z+.412,Z+.486,-1.974,-1.299,'station_claret')
   f.block(u-.865,u+.868,Z+.456,Z+1.139,-2.017,-1.858,'station_claret')
   f.block(u-.899,u+.905,Z+1.135,Z+1.177,-2.041,-1.816,'station_maple')
   for x0 in seq(u-.718,u+.681,5):f.rod((x0,-1.881,Z+.818),(x0,-1.819,Z+.813),.014,G)
   table(q,u,-.967,Z+.003,.391,.786,'station_oak',IRON)
   j.cyl(q.at(u,-.91),Z+.793,Z+.948,.064,'station_table',10)
   j.cyl(q.at(u,-.91),Z+.786,Z+.821,.068,G,9)
   for k in (-1,1):
    p=q.at(u+k*.208,-.817)
    j.cyl(p,Z+.79,Z+.903,.041,'rainpane',8,r2=.057)
  for i in range(7):
   u=1.787+i*2.933
   if i==3:continue
   p=q.pos(u,-4.991,Z+.016)
   ang=.133*sin(2*i+.1)
   a=make_instance(out,path,'bistro','Bentwood chair group',p,ang)
   if a:
    with a:
     g=align(p[:2],ang).swap(a)
     table(g,0,0,p[2],.493,.768,'station_oak',K)
     for v in range(4):
      angle=pi*v/2
      pg=g.at(.734*cos(angle),-.734*sin(angle))
      t=align(pg,ang+angle+pi*.5).swap(a)
      seat(t,0,0,p[2],0,'station_stain','station_claret',None,True)
     a.cyl(g.at(0,0),p[2]+.765,p[2]+.886,.061,'station_table',10)

def terrace_rail(q,h=1.332):
 # Wrought-iron rail around the two licensed gardens.
 count=round(q.L/.127)
 for z,r in ((.093,.023),(h-.173,.019),(h,.021)):
  q.rod((0.,0,z),(q.L,0,z),r,K,6,square=True)
 for i,u in enumerate(seq(.017,q.L-.017,count)):
  thick=i%9==0 or i==count
  q.rod((u,0,.053),(u,0,h+.046),.021 if thick else .012,K,5,square=True)
  if thick:
   q.block(u-.045,u+.045,0,.086,-.044,.045,K)
   q.m.ball(q.pos(u,0,h+.071),.05,K,8,5)
  else:q.rod((u,0,h+.047),(u,0,h+.111),.022,K,6,r2=.002)
def terraces(out,path):
 with out.begin(path,'North & south beer gardens  ·  iron and Yorkstone')as m:
  f=BASE.swap(m)
  for index,(l,r,d,z)in enumerate([(NORTH,0,NB,60.225),(B,SOUTH,SB,59.943)]):
   # Walkable terrace slabs project over Platform 17. The level change is small but visible.
   f.block(l,r,z-.706,z-.018,-d-.068,.051,'station_wash')
   count=10
   for i in range(count):
    a=l+(r-l)*i/count;b=l+(r-l)*(i+1)/count
    for j in range(11):
     base=-d*j/11;back=-d*(j+1)/11
     f.block(a+.004,b-.004,z-.031,z,back+.004,base-.004,'flags',.924+.166*cos(2*i+j),.103)
   front=f.sub(l+.01,r-.094,-.251)
   # Construct around a local datum; translate once to preserve the rail profile.
   with out.begin(path,'Garden fence  ·  '+('south'if index else'north'))as iron:
    a=front.swap(iron)
    terrace_rail(a,1.501)
    b=f.sub(l+.314,r-.343,-d+.309,m=iron)
    for x in (b.L*.286,b.L*.721):
     b.rod((x,0,.011),(x,0,2.232),.045,K,9)
     iron.ball(b.pos(x,0,2.303),.111,'station_milky',10,6)
    iron.v=[(v[0],v[1],v[2]+z)for v in iron.v]
   # Two compact rows leave space for the service door and gate.
   rr=r-l
   for i in [0,1,2]:
    x0=l+1.14+(r-l-2.791)*i/2
    for j in [0,1]:
     u=-1.917-j*(d-4.247)
     if i==1 and j==1 and not index:continue
     outdoor_table(out,path,f,x0,u,z,i+j+index)
   for x in [l+1.174,r-1.618]:
    planter(out,path,f,x,-.527,z,index)
   # Gate-side footings to the patio doors and a continuous return along the ramp edge.
   x=l+.248 if not index else r-.266
   a=Wall(m,f.at(x,-d+.314),f.at(x,-.296))
   for u in seq(.05,a.L-.062,11):
    a.block(u-.038,u+.038,z,z+1.142,-.037,.037,K)
    a.m.ball(a.pos(u,0,z+1.177),.054,K,9,5)
   a.rod((0,0,z+1.098),(a.L,0,z+1.098),.039,K,8)
   for k in range(3):
    planter(out,path,a,1.239+k*1.978,.353 if not index else -.347,z,index+k)
   for u in [l+1.184,r-1.655]:
    p=f.at(u,-d*.491)
    m.cyl(p,z,z+.137,.314,'station_cement',11)
    m.cyl(p,z+.063,z+2.72,.031,'station_oak',8)
    m.lathe(p,[(z+.979,.146),(z+1.474,.176),(z+1.681,.086),(z+1.752,.099),(z+1.998,.147),(z+2.387,.091),(z+2.583,.072),(z+2.673,.033)],'station_umber',12)
    for j in range(15):
     phi=j*tau/15
     points=[(*xyplus(p,phi+r*.136,r),z+h)for h,r in [(1.044+.093*cos(j*9),.201),(1.471,.183),(1.675,.092),(1.765,.096),(2.011,.145),(2.381,.091),(2.611,.062)]]
     m.pipe(points,.024,'station_stain',5)
    m.cyl(p,z+1.624,z+1.711,.127,'station_black',11)
    m.ball((*p,z+2.72),.051,'station_gold',10,5)

def north_glass(f,x,depth,start,roof):
 # Evening photographs from above Princes Street reveal a glazed gable to the north.
 g=side((x,-OVER),(x,-depth)).swap(f.m);L=g.L;w=L*.5
 g.block(0,L,Z-.16,Z+1.051,-(start-x),0,'station_dado')
 for i in [0,L]:
  g.block(i-.081,i+.084,Z+.877,Z+2.941,-(start-x),.037,'station_dado')
 for i,s in enumerate(seq(.132,L-.132,8)):
  top=Z+4.177-abs(s-w)*1.352/w
  g.block(s-.033,s+.033,Z+1.031,top,-.123,.023,K)
  if i:
   g.face([(last,Z+1.051),(s,Z+1.051),(s,top),(last,h)],-.081,'shopglass')
  last=s;h=top
 g.block(0,L,Z+2.652,Z+2.742,-.149,.026,K)
 for u in [0,L]:
  g.beam((u,Z+2.787),(w,Z+4.176),-.123,.068,.161,K)
  edge=g.pos(u,-.02,Z+2.875);apex=g.pos(w,-.02,Z+4.196)
  g.m.face([edge,apex,f.pos(start,-roof,Z+4.252),f.pos(start,-(OVER if u==0 else depth),Z+2.896)],IRON,.78)
  g.beam((u,Z+2.896),(w,Z+4.275),-.149,.12,.141,ZINC)
 for y,txt,wide,high in [(2.253,'THE BOOKING OFFICE',4.946,.283),(1.874,'W E T H E R S P O O N',3.489,.16)]:
  g.sign(txt,w,.037,Z+y,wide,high,'station_signlit',font='carved',tracking=1.084)
 for u in seq(.691,L-.683,4):
  pendant(g.m,g.at(u,-1.389),Z+2.28,Z+3.097,.168,'station_gold','station_warm',12)
  table(g,u,-.736,Z+.287,.391,.923,'station_maple',K)
def south_louvre(f,x,depth,roof):
 g=side((x,-depth),(x,-OVER)).swap(f.m);w=g.L*.5
 g.block(-.017,g.L+.016,Z-.263,Z+2.915,-.181,.041,'station_dado')
 g.extrusion([(0,Z+2.891),(g.L,Z+2.891),(w,Z+4.251)],-.169,.021,'station_dado')
 for u in (0,g.L):
  g.beam((u,Z+2.929),(w,Z+4.296),-.12,.08,.126,K)
 g.extrusion(arcwindow(w,Z+1.961,2.149,Z+2.952,.862),.026,.051,K)
 sweep(g,[(1.064,.012),(1.064,.097),(1.188,.119),(1.211,.047)],w,Z+2.941,rise=.876,n=19,ma='station_cement')
 for h in seq(2.039,3.761,18):
  r=2.319 if h<2.961 else 1.062*sqrt(max(.046,1-((h-2.952)/.849)**2))
  g.block(w-r,w+r,Z+h,Z+h+.071,.038,.129,'station_zinc',.531,.362)
 for u in [w-2.44,w-1.084,w+1.082,w+2.44]:g.block(u-.05,u+.053,Z+1.94,Z+3.021,.04,.18,'station_cement')
 g.block(w-2.418,w+2.415,Z+1.852,Z+2.042,.01,.166,'station_cement')
