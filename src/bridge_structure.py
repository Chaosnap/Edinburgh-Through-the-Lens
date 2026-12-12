"""Seven skew spans above Waverley, with a real running surface, plate girders and
tapered cast supports. Rows follow the islands between tracks rather than a square grid.
"""
from craft import *
from earthworks import grade,walk
from stone import coursing,mould
from joinery import streetname
from shapely.ops import unary_union
# Pier lines from the station platforms and the western retaining walls.
ABSCISSA=[(45.86,50.11),(60.422,65.393),(72.97,77.21),(92.9,96.19),
          (110.87,111.134),(125.63,125.06),(138.31,137.68),(155.583,153.58)]
def east(y):
 return float(np.interp(y,(30.,59.25,70.,77.5,99.,118.55,157.08),(-9.41,-9.58,-9.61,-9.617,-9.983,-10.053,-10.398)))
def west(y):
 return float(np.interp(y,(30.,51.2,153.7,157.08),(12.72,12.397,11.797,11.955)))
sections=[((east(a),a),(west(b),b))for a,b in ABSCISSA]
# A regular row of supports stays on the platform centreline, with a cantilever under the edge.
def posts(line):
 l,r=line;n=dist(l,r)
 return [lerp(l,r,q/n)for q in seq(.758,n-.752,6)]
def girder_foot(x,y):return grade(x,y)-1.578
def design(m,p,z,h):
 # Octagonal stone shoe under the cast-iron pedestal, with paint losses at the joints.
 x,y=p
 def turn(arr,ma='bridge_underpost',n=8):
  m.lathe(p,[(z+a,r)for a,r in arr],ma,n,phase=pi/8)
 turn([(-3.94,.452),(-.839,.452),(-.703,.53),(-.176,.531),(-.133,.453),(.045,.448),(.137,.44),(.158,.422),(.27,.422),(.35,.432),(.387,.396),(.416,.374)],'bridge_underlite')
 turn([(.376,.389),(.406,.415),(.438,.411),(.468,.373),(.49,.378),(.541,.379),(.57,.347),
       (1.021,.342),(1.074,.367),(1.121,.377),(1.16,.385),(1.224,.374),(1.252,.342),
       (1.805,.342),(1.847,.382),(1.888,.402),(1.923,.411),(1.956,.408),(1.986,.37)])
 turn([(1.975,.322),(1.989,.365),(2.023,.356),(2.054,.287),(2.131,.268)],'bridge_undertrim')
 turn([(2.099,.271),(h-.465,.222),(h-.374,.271),(h-.355,.294),(h-.312,.302)],'bridge_undertrim')
 turn([(h-.348,.284),(h-.323,.312),(h-.291,.36),(h-.239,.356),(h-.184,.399),(h-.131,.406),(h-.105,.387)])
 for a in [i*pi/4 for i in range(8)]:
  f=m.wall(p,xyplus(p,a,1))
  x=.308
  # Recessed lancet and lozenge panels on the lower Gothic casting.
  for lo,hi in [(.518,1.063),(1.231,1.807)]:
   f.block(-.103,.103,z+lo,z+hi,x-.009,x+.017,'bridge_charcoal',.68,.223)
   f.windowframe(0,z+lo,.242,hi-lo,.022,x,x+.036,'bridge_underpost')
   f.block(-.096,.096,z+lo+.026,z+hi-.028,x+.013,x+.021,'bridge_underpost',.702,.128)
  f.extrusion([(0,z+.593),(.138,z+.804),(0,z+1.01),(-.138,z+.804)],x+.004,x+.061,'bridge_underpost')
  f.extrusion([(0,z+.63),(.104,z+.804),(0,z+.974),(-.104,z+.804)],x+.058,x+.069,'bridge_gardens')
  f.extrusion([(0,z+.725),(.062,z+.803),(0,z+.884),(-.062,z+.804)],x+.068,x+.082,'bridge_bolt')
  f.rod((0,x+.023,z+1.512),(0,x+.064,z+1.512),.117,'bridge_underpost',12)
  f.rod((0,x+.061,z+1.512),(0,x+.078,z+1.512),.074,'bridge_bolt',12)
  for u in range(7):
   v=u*tau/7
   m.ball(f.pos(.051*cos(v),x+.081,z+1.512+.051*sin(v)),.021,'bridge_bolt',6,4)
  for lo in [.812,1.152,1.511]:
   f.rod((0,x+.033,z+lo),(0,x+.099,z+lo),.024,'bridge_bolt',7)
  f.block(-.017,.017,z+2.082,z+h-.312,.185,.239,'bridge_undertrim')
 m.xyzbox((p[0]-.404,p[1]-.405,z+h-.119),(p[0]+.406,p[1]+.405,z+h+.047),'bridge_underlite')
 for a in [0,pi/2,pi,pi*1.5]:
  f=m.wall(p,xyplus(p,a,1))
  f.extrusion([(.176,z+h-1.097),(.362,z+h-.716),(.637,z+h-.427),(1.193,z+h-.14),(1.262,z+h-.097),(1.207,z+h+.022),(.212,z+h+.009)],-.083,.083,'bridge_underpost')
  f.beam((.221,z+h-1.033),(.612,z+h-.451),-.114,.114,.081,'bridge_iron')
  f.beam((.612,z+h-.451),(1.244,z+h-.048),-.114,.114,.082,'bridge_iron')
  f.block(.232,1.266,z+h-.091,z+h+.023,-.151,.151,'bridge_iron')
  f.rod((.681,-.116,z+h-.263),(.681,.116,z+h-.263),.04,'bridge_underlite',8)
  f.rod((.408,-.119,z+h-.485),(.408,.119,z+h-.485),.038,'bridge_underlite',8)
def colonnade(out,path):
 cols=out.group(path+' / Platform colonnade','Island piers. Each cast support has its own placement. Repeated castings share mesh data across 6 rows.')
 token='Bridge foundation · seven per row';k0=None
 for j,s in enumerate(sections[1:-1],1):
  for i,p in enumerate(posts(s)):
   lo=50.68;H=girder_foot(*p)-lo
   title='Pier %d.%d  ·  Gothic casting'%(j,i+1)
   if k0 is None:
    with out.begin(cols,title,origin=(*p,lo),prototype=token)as m:design(m,p,lo,H)
    k0=H
   else:
    out.repeat(cols,title,token,(*p,lo),0,(1,1,H/k0))
def segment(f,x1,x2,z1,z2,height,back,front,ma,t=1,w=.122):
 # Sloping bridge plate or flange, true vertical end cuts.
 f.extrusion([(x1,z1),(x2,z2),(x2,z2+height),(x1,z1+height)],back,front,ma,t,w)
def beam(m,p,q,h,d,flange,ma='bridge_under',tone=.883,plate=.029,web=.042,start=.037,end=.037):
 (x,y,z),(X,Y,Z)=p,q;f=m.wall((x,y),(X,Y))
 segment(f,-start,f.L+end,z,Z,h,-web,web,ma,tone,.169)
 for k in [0,h-plate]:
  segment(f,-start,f.L+end,z+k,Z+k,plate,-d,d,ma,tone,.123)
 for side in [-1,1]:
  for k in [plate-.005,h-plate-flange+.005]:
   segment(f,-start,f.L+end,z+k,Z+k,flange,min(0.,side*web*1.77),max(0.,side*web*1.77),ma,tone,.154)
 return f
def deck(out,path):
 girders=out.group(path+' / 7 steel spans','Plate girders with longitudinal and transverse flanges, rivets, cable trays and maintenance walks.')
 # The roadway provided by Street Levels remains the actual upper surface.
 # A ribbed deck, diaphragms and lattice bracing are all visible from below.
 for bay,((a,b),(c,d))in enumerate(zip(sections,sections[1:]),1):
  R=rng('waverley girders',bay)
  with out.begin(girders,f'Span {bay}  ·  deck and secondary members')as m,out.begin(girders,f'Span {bay}  ·  edge beams and field rivets')as u:
   n=max(6,round((dist(a,c)+dist(b,d))*.5/1.258))
   for i in range(n):
    M=lerp(a,c,i/n);N=lerp(b,d,i/n);A=lerp(a,c,(i+1)/n);B=lerp(b,d,(i+1)/n)
    cell=Polygon([M,N,B,A])
    m.solid(cell,lambda x,y:grade(x,y)-.452,lambda x,y:grade(x,y)-.039,'bridge_under',R.uniform(.637,.785),.137)
    if i:
     beam(m,(*M,girder_foot(*M)+.477),(*N,girder_foot(*N)+.477),.707,.128,.048,'bridge_under',.749,.029,.027)
    else:
     beam(m,(*M,girder_foot(*M)),(*N,girder_foot(*N)),1.149,.266,.088,'bridge_under',.864,.065,.043)
    for k in [.134,.237,.373,.453,.558,.641,.721,.827]:
     l=lerp(M,A,k);r=lerp(N,B,k)
     m.rod((*l,grade(*l)-.467),(*r,grade(*r)-.467),.043,'bridge_underlite',4,.664,.2,square=True)
   for k,(p,q)in enumerate(zip(posts((a,b)),posts((c,d)))):
    z1=girder_foot(*p);z2=girder_foot(*q)
    f=beam(m,(*p,z1),(*q,z2),1.186,.225,.063,'bridge_under',.816,.048)
    for x in seq(.113,f.L-.112,n):
     v=z1+(z2-z1)*x/f.L
     f.block(x-.025,x+.025,v+.006,v+1.167,-.194,.194,'bridge_underlite',.742,.211)
    # Pairs of surviving lattice webs under the cast-in deck.
    if k in (1,5):
     for i in range(n):
      x1=f.L*i/n;x2=f.L*(i+1)/n
      u1=z1+(z2-z1)*x1/f.L;u2=z1+(z2-z1)*x2/f.L
      f.beam((x1,u1+.061),(x2,u2+1.065),.051,.111,.084,'bridge_iron')
      f.beam((x1,u1+1.065),(x2,u2+.061),.11,.156,.09,'bridge_iron')
   for p,q,side in [(b,d,1),(c,a,-1)]:
    # Counterclockwise circulation. Local positive offset looks out of the bridge.
    z1=girder_foot(*p);z2=girder_foot(*q);l=dist(p,q)
    f=beam(u,(*p,z1),(*q,z2),1.196,.164,.072,'bridge_underlite' if side==1 else 'bridge_under',.803,.047,.038)
    ma='bridge_panel' if side==1 else 'bridge_underlite'
    cover=.581 if side==1 else .347
    segment(f,-.039,l+.038,z1+1.159,z2+1.159,cover,-.072,.139,ma,.72,.261)
    for z,w,d1 in [(.018,.074,.121),(1.113,.064,.13),(1.163,.035,.192),(1.078+cover,.07,.201)]:
     segment(f,-.061,l+.061,z1+z,z2+z,w,-.125,d1,ma,.879,.229)
    for i in range(n):
     x1=l*i/n;x2=l*(i+1)/n
     h=z1+(z2-z1)*x1/l
     f.block(x1-.019,x1+.019,h+.016,h+1.163,.015,.162,'bridge_iron',.817,.237)
     f.block(x1-.069,x1+.069,h+.035,h+1.13,.039,.064,'bridge_iron',.908,.199)
     for k in [0.,1.]:
      if k:points=[(x1,h+.892),(x1+.167,h+1.155),(x1,h+1.155)]
      else:points=[(x1,h+.036),(x1+.162,h+.036),(x1,h+.259)]
      f.extrusion(points,.053,.112,'bridge_iron')
     for v in seq(.128,1.087,6):
      xx=x1+.047
      f.rod((xx,.063,h+v),(xx,.082,h+v),.021,'bridge_iron',6,r2=.016)
     for k in [.110,.644,1.084]:
      for x in seq(x1+.116,x2-.107,5):
       h=z1+(z2-z1)*x/l+k
       f.rod((x,.034,h),(x,.058,h),.017,'bridge_iron',6,r2=.011)
    for k in [1.147,1.202,1.254]:
     f.rod((0,.181,z1+k),(l,.181,z2+k),.017,'bridge_iron',7)
    if side<0:
     # Cladding under the station truss set in from the kerb.
     segment(f,0,l,z1+1.307,z2+1.307,.172,.072,.194,'bridge_under',.724,.336)
def cheeks(out,path):
 walls=out.group(path+' / Retaining walls','Northern and southern abutments under the road, sloping slab and coping.')
 with out.begin(walls,'Rebuilt whinstone and bands')as m,out.begin(walls,'Platform shadows and service apertures')as j:
  for key,(a,b) in enumerate([sections[0],sections[-1][::-1]]):
   # At start (northern abutment) the exposed face points to increasing Y.
   f=m.wall(b,a)
   L=f.L;z=48.867;za=grade(*b);zb=grade(*a);A=za;B=zb
   f.extrusion([(0,z),(L,z),(L,B-.056),(0,A-.056)],-3.568,.018,'whinstone',.755,.279)
   for k,h in [(-1.998,.116),(-1.782,.209),(-.548,.072)]:
    segment(f,0,L,za+k,zb+k,h,-.278,.154,'coping',.823,.234)
   for k in [0.,.19,.39,.592,.793,.987]:
    x=lerp((0,),(L,),k)[0];h=za+(zb-za)*k
    f.block(x-.263,x+.259,z,h-1.628,-.209,.172,'ashlar',.78,.218)
    for z1 in seq(52.,h-1.67,8):
     f.block(x-.296,x+.297,z1-.101,z1+.118,.113,.227,'dressdark',.753,.229)
   for x in [L*.311,L*.668]:
    k=f.swap(j)
    k.windowframe(x,50.612,1.598,2.431,.154,-.096,.086,'grime')
    k.block(x-.666,x+.666,50.733,52.902,-.041,.037,'bridge_gardens')
    for h in seq(50.989,52.809,11):k.block(x-.673,x+.673,h,h+.034,.034,.063,'bridge_iron')
   # Sealed returns keep the railway cutting watertight from either side.
   if key==0:
    g=Polygon([(east(30),30),(west(30),30),b,a])
    m.solid(g,48.15,lambda x,y:grade(x,y)-.071,'whinstone',.811,.233)
   else:
    g=Polygon([b,a,(west(157),161.4),(east(157),161.4)])
    m.solid(g,48.15,lambda x,y:grade(x,y)-.072,'ashlar',.791,.247)
def substructure(out,path):
 colonnade(out,path);deck(out,path);cheeks(out,path)

def panel_section(f,l,r,h1,h2,profile,ma='bridge_panel',tone=1.,age=.16):
 # Profiles are defined normal to the fall. Each side follows the as-built deck.
 sign=sum(a[0]*b[1]-a[1]*b[0]for a,b in zip(profile,profile[1:]+profile[:1]))
 f.m.shell([[f.pos(x,d,h+z) for d,z in profile]for x,h in [(l,h1),(r,h2)]],ma,tone,age,reverse=sign>0)
def parapet(out,path):
 group=out.group(path+' / Parapets','Fibreglass sheathing to the 19th-century steel parapets. Raised panels, stanchion pockets and discoloured drips on both returns.')
 # Local +d always faces the footway.
 for name,a,b,width,end in [
   ('Station  ·  north',(-9.407,30.996),(-9.586,59.11),1.604,True),
   ('Station  ·  south',(-10.056,118.55),(-10.391,157.106),1.624,True),
   ('Gardens',(11.794,153.728),(12.394,51.206),1.716,False)]:
  with out.begin(group,name+' ·  parapet panels')as m,out.begin(group,name+'  · sockets and return walls')as j:
   f=m.wall(a,b);u=f.swap(j)
   L=f.L
   n=round(L/width)
   R=rng('pressed panels',name)
   # Sample well inside the paved edge, avoiding the immediate railway cut.
   def H(x):return walk(*f.at(x,.636))
   def band(l,r,lo,hi,back,front,ma,t,age):
    segment(f,l,r,H(l)+lo,H(r)+lo,hi-lo,back,front,ma,t,age)
   for i in range(n):
    l=L*i/n;r=L*(i+1)/n
    v=R.uniform(.839,1.083)
    # Shallow undercut stone heel and bridge edge irons carry the removable casings.
    band(l-.009,r+.009,-.724,-.113,-.137,.255,'bridge_underlite',v*.854,.226)
    band(l-.002,r+.002,-.167,-.012,-.092,.519,'kerb',v*.862,.252)
    band(l,r,-.019,.004,.097,.434,'bridge_panel',v*.736,.33)
    band(l-.003,r+.003,-.011,.17,-.116,.109,'bridge_panel',v*.931,.27)
    band(l,r,.141,1.401,-.106,.068,'bridge_panel',v,.188)
    # Recessed main field with a raised inner rectangle over a shallower bead.
    band(l+.178,r-.178,.436,1.049,.049,.079,'bridge_panel',v*.996,.176)
    band(l+.188,r-.188,.445,1.041,.072,.092,'bridge_panel',v*.986,.148)
    band(l+.211,r-.211,.462,1.021,.089,.103,'bridge_panel',v,.154)
    for z in [.307,1.102]:
     band(l+.105,r-.105,z,z+.069,.04,.096,'bridge_panel',v,.217)
    band(l+.119,r-.119,.164,.312,.042,.123,'bridge_panel',v,.27)
    band(l+.137,r-.137,1.146,1.397,.042,.106,'bridge_panel',v,.175)
    panel_section(f,l+.006,r-.006,H(l),H(r),[(-.132,1.298),(.122,1.298),(.135,1.374),(.114,1.423),(.086,1.443),(-.037,1.461),(-.133,1.424)],'bridge_panel',v*.957,.238)
    # The outer face is straighter, with a doubled plate at each expansion joint.
    band(l+.119,r-.119,.316,1.149,-.123,-.096,'bridge_panel',v*.884,.203)
    for z in [.123,1.186]:band(l,r,z,z+.055,-.14,-.074,'bridge_panel',v,.261)
    if i%6==1:
     for x in [l+.186,r-.186]:
      for h in [.206,.31]:
       f.rod((x,.094,H(x)+h),(x,.128,H(x)+h),.012,'bridge_dingy',6)
   for i in range(n+1):
    x=i*L/n;z=H(x)
    v=R.uniform(.839,1.016)
    t=.099 if i not in (0,n) else .119
    f.block(x-t,x+t,z-.037,z+1.391,-.121,.15,'bridge_panel',v,.189)
    panel_section(f,x-t+.011,x+t-.011,z,z,[(.138,-.017),(.177,-.017),(.177,.101),(.161,.222),(.159,1.352),(.144,1.425),(.118,1.467),(-.063,1.48),(-.133,1.464),(-.158,1.407),(-.158,.061),(-.119,.031),(.124,.139)],'bridge_panel',v*.988,.296)
    f.block(x-t-.012,x+t+.012,z-.047,z+.098,-.169,.185,'bridge_underlite',.861,.231)
    f.block(x-t+.012,x+t-.012,z+.101,z+.127,-.145,.175,'bridge_panel',v,.29)
    if i in (0,n) and end:
     u.block(x-.125,x+.127,z-.064,z+1.473,-.148,.176,'bridge_darkgreen')
     u.block(x-.157,x+.161,z+1.421,z+1.499,-.17,.192,'bridge_darkgreen')
   # Coordinates for streaking and moisture. The first component counts
   # stanchion intervals. The second measures height above the local deck
   # (offset by 1 m so that the older fascia without UVs is left alone).
   bedding={}
   def uv(v):
    x,d=f.local(v)
    key=round(x,6)
    if key not in bedding:bedding[key]=H(x)
    return x*n/L,1.+v[2]-bedding[key]
   coords=list(map(uv,m.v))
   for k,face in enumerate(m.f):
    if m.mi[k]==m.slots['bridge_panel']:m.uv[k]=[coords[i]for i in face]
   # Rainwater conduit and post sockets on the outer face.
   for i in range(n):
    l=L*i/n;r=L*(i+1)/n
    u.rod((l,-.171,H(l)-.136),(r,-.171,H(r)-.136),.049,'bridge_lead',8)
    u.block(l-.051,l+.054,H(l)-.49,H(l)+.126,-.203,-.075,'bridge_underlite')
   if end:
    x=L-2.138 if b[1]>100 else 2.166
    streetname(u,x,H(x)+1.032,'WAVERLEY BRIDGE',1.594,.192)
def main(out,path):
 substructure(out,path);parapet(out,path)
