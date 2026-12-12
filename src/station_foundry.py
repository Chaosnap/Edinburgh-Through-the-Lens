"""Ironwork below the Waverley Station glazing.

Columns are hollow rainwater downpipes in the precedent. Pedestal panels,
castings, flutes, cornices and practical lamps use shared mesh data. A
second set of short shafts stands on the stepped sandstone parapets.
"""
from station_roof import *
TIE=58.621
AUX=59.936
def base_column(out,path,p):
 z=FLOOR-.059
 m=make_instance(out,path,'drain_base','Octagonal iron plinth, beads and gilding',(*p,z))
 if m:
  with m:
   # Water-worn foot and raised recessed panels between octagonal mouldings.
   def band(ma,points):m.lathe(p,[(z+y,r)for y,r in points],ma,8,.863,.186,phase=pi/8)
   band(K,[(0,.451),(.121,.459),(.146,.448),(.168,.426),(.213,.422),(.244,.397),(.261,.396)])
   band(E,[(.235,.412),(.271,.418),(.296,.389),(.397,.366),(.407,.353),(.805,.353),(.811,.378),(.859,.378),(.883,.353),(1.285,.353),(1.313,.391),(1.347,.391),(1.379,.396),(1.407,.445),(1.452,.445)])
   band('station_gilt',[(1.446,.438),(1.479,.445),(1.498,.435),(1.509,.426)])
   for k in range(8):
    a=k*pi/4;q=align(p,a).swap(m)
    for h in [.408,.909]:
     q.windowframe(0,z+h,.218,.324,.018,.299,.344,E)
     q.windowframe(0,z+h+.032,.163,.26,.009,.314,.335,'station_pine')
    q.extrusion([(-.073,z+.584),(0,z+.49),(.073,z+.584),(0,z+.677)],.318,.352,G)
    q.extrusion([(-.048,z+.584),(0,z+.512),(.048,z+.584),(0,z+.654)],.345,.363,B)
    q.rod((0,.321,z+1.077),(0,.347,z+1.077),.073,G,12)
    q.rod((0,.337,z+1.077),(0,.356,z+1.077),.054,B,10)
    q.m.ball(q.pos(0,.355,z+1.077),.029,G,7,4)
    for x in [-.083,0,.083]:
     q.rod((x,.313,z+1.354),(x,.377,z+1.356),.014,E,6)
   m.lathe(p,[(z+1.49,.338),(z+1.537,.337),(z+1.55,.294),(z+1.583,.292),(z+1.611,.263),(z+1.633,.259),(z+1.655,.237)],B,20,.864,.128)
 return z+1.621
def cap(out,path,p,z):
 m=make_instance(out,path,'gilded_cap','Acanthus and scrolls, cast capital',(*p,z))
 if m:
  with m:
   m.lathe(p,[(z-.696,.197),(z-.666,.228),(z-.611,.228),(z-.577,.194),(z-.452,.21),(z-.296,.254),(z-.14,.357),(z-.068,.392),(z-.042,.441),(z+.046,.439)],'station_gold',16,.847,.213,phase=pi/8)
   for k in range(10):
    v=tau*k/10
    q=align(p,v).swap(m)
    ivy(q,0,.204,z-.617,.151,.322,G,flip=(-1)**k,detail=0)
    q=align(p,v+pi*.1).swap(m)
    ivy(q,0,.234,z-.432,.211,.317,B,flip=(-1)**(k+1),detail=1)
   for k in range(4):
    q=align(p,pi/2*k).swap(m)
    for s in (-1,1):
     u=s*.318
     q.rod((u,.19,z-.144),(u,.347,z-.144),.097,B,11)
     q.tube([(u+s*(.017+.011*a)*cos(a),z-.144+(.017+.011*a)*sin(a)) for a in seq(0,2.473*pi,16)],.349,.016,G,5)
    q.m.ball(q.pos(0,.354,z-.13),.055,G,9,5)
    for u in seq(-.333,.34,6):q.block(u-.025,u+.025,z-.046,z+.042,.342,.427,B)
   f=align(p).swap(m)
   f.block(-.424,.424,z-.03,z+.103,-.407,.407,'station_gilt')
   f.block(-.441,.441,z+.059,z+.173,-.428,.428,PEARL)
 return z-.657
def shaft(out,path,p,a):
 h=cap(out,path,p,TIE)
 m=make_instance(out,path,'rain_column','Fluted cast iron downpipe',(*p,a),scale=(1,1,h-a))
 if m:
  with m:
   m.lathe(p,[(a,.223),(a+.034,.262),(a+.089,.257),(a+.115,.237),(a+.243,.221),(h-.051,.187),(h,.186)],PEARL,22,.937,.133)
   for k in range(19):
    t=tau*k/19
    m.rod((*xyplus(p,t,.213),a+.166),(*xyplus(p,t,.181),h-.039),.0196,'station_cream',6,.961,.127,r2=.0157)
   for q in [a+.16,(a+h)/2,h-.073]:
    r=.221+(q-a)/(h-a)*(-.031)
    m.lathe(p,[(q-.035,r),(q-.019,r+.035),(q+.019,r+.035),(q+.027,r)],'station_aluminium',16,.841,.214)
def lamp(out,path,p,z=TIE,a=.824):
 # High bay shades above the centre lines; only the opal centre glows.
 m=make_instance(out,path,'bay_lamp','High bay lighting, enamel reflector',(*p,z),scale=(1,1,a))
 if m:
  with m:
   b=z-a
   m.cyl(p,b+.147,z+.018,.019,IRON,6)
   m.lathe(p,[(b-.032,.244),(b+.047,.219),(b+.129,.146),(b+.164,.084),(b+.222,.072),(b+.239,.089),(b+.274,.053)],PEARL,14,.936,.167)
   m.lathe(p,[(b-.23,.052),(b-.214,.114),(b-.164,.167),(b-.122,.196),(b-.073,.22),(b-.049,.219),(b-.022,.233)],'station_fluor',14)
   m.cyl(p,b-.061,b-.028,.248,ZINC,14)
def girder(f,complexity=1,solid=False):
 l=f.L;z=TIE;h=AUX
 if l<.16:return
 f.block(-.09,l+.09,z,z+.141,-.114,.114,CLIP,.961,.167)
 f.block(-.09,l+.09,z+.127,z+.189,-.143,.143,AL,.944,.148)
 f.block(-.09,l+.09,h-.081,h+.188,-.139,.139,CLIP,.946,.176)
 f.block(-.09,l+.09,h-.114,h-.059,-.174,.174,PEARL,.904,.192)
 if solid:
  f.block(-.072,l+.064,z+.131,h+.037,-.034,.034,PEARL,.871,.263)
 n=max(1,round(l/2.64))
 for i,(a,b)in enumerate(zip(seq(0,l,n),seq(0,l,n)[1:])):
  c=(a+b)*.5
  if not solid:
   for d in (a,b):f.beam((d,h-.076),(c,z+.144),-.052,.052,.105,CLIP,.943,.234)
   f.extrusion([(c-.222,z+.12),(c+.224,z+.12),(c+.081,z+.331),(c-.079,z+.331)],-.078,.078,PEARL,.928,.169)
  f.block(a-.074,a+.074,h-.291 if not solid else z+.089,h+.037,-.076,.076,PEARL,.917,.144)
  if complexity:
   for x,y in [(a,h-.19),(a,h-.119),(c,z+.219)]:
    f.rod((x,-.093,y),(x,.093,y),.029,ZINC,5)
  if complexity>1:
   for x in seq(a+.19,b-.196,7):
    for y in [z+.076,h-.027,h+.081]:
     f.rod((x,-.158,y),(x,.158,y),.021,PEARL,5)
    if not solid:f.block(x-.034,x+.034,z+.14,z+.222,-.088,.088,AL,.896,.197)
def trusses(out,path,g):
 # Long ties follow the furnace bridges between platform rows. Shorter ties between the
 # supports of adjoining sheets are linked. Many slight differences remain at the skew.
 with out.begin(path,'End bays, edge beams and apron girders')as ends:
  for u in [32.16,51.83,56.87,71.11,90.378,104.11,119.71,125.31,139.38,144.18]:
   for d,e in lines(g,u):
    pts=[d]+[valley(j)for j in range(28,-1,-1)if d+.021<valley(j)<e-.021]+[e]
    for a,b in zip(pts,pts[1:]):
     f=Wall(None,R.at(u,a),R.at(u,b))
     if abs(f.L-PITCH)<.001:
      solid=bool(u in (32.16,56.87,119.71,144.18))
      detailed=a>-166. and 50<u<141
      name='Plate girder'if solid else 'Lattice girder'
      m=make_instance(out,path,'beam'+str((solid,detailed)),name+'  ·  37 ft 5 in',(*f.a,TIE),f.angle)
      if m:
       with m:girder(f.swap(m),2 if detailed else 0,solid)
     else:girder(f.swap(ends),0,u in (32.16,144.18))
  for i in range(28):
   d=valley(i)
   for a,b in chunks(g,18,151,d-.008):
    f=R.sub(a,b,d,m=ends)
    h1=eaves(a,d);h2=eaves(b,d)
    strip(ends,f.a,f.b,h1,h2,.271,.171,CLIP,.878,-.226)
    # Pratt braces alternate around the riveted splice plate.
    pts=[a]+[x for x in [32.16,51.83,56.87,71.11,90.378,104.11,119.71,125.31,139.38,144.18] if a+.321<x<b-.321]+[b]
    for x,y in zip(pts,pts[1:]):
     q=f.sub(x-a,y-a)
     if x not in (a,b) and y not in (a,b):
      m=make_instance(out,path,'web'+str(round(y-x,2)),'Longitudinal strut and tie',(*q.a,TIE),q.angle)
      if m:
       with m:girder(q.swap(m),1)
     else:girder(q,0)
    if i<18:
     for u in [44.7,64.573,83.477,112.197,137.418]:
      p=R.at(u,d)
      if -162.21<p[0]<-151.527 or (-136.642<p[0]<-129.384 and p[1]<55.314):continue
      if a+.622<=u<=b-.411:lamp(out,path,p)
 # Long galleries of cable trays and their suspended brackets.
 with out.begin(path,'Brackets, service trays and cantilever brackets')as m:
  for u in [51.83,71.11,104.11,125.31]:
   for d,e in lines(g,u):
    f=m.wall(R.at(u+.32,d),R.at(u+.32,e))
    for i in range(3):
     f.block(0,f.L,58.104,58.161,i*.127-.047,i*.127+.043,IRON,.691,.252)
    for x in np.arange(.17,f.L,3.08):
     for y in [-.108,.364]:
      f.rod((x,y,58.08),(x,y+.091,59.118),.014,IRON,5)
     f.block(x-.031,x+.032,58.073,58.117,-.138,.409,STEEL)
def columns(out,path,g):
 with out.begin(path,'Supporting girders on the stepped parapets')as m:
  for r in SLOPES:
   span=(r.L-2.133-r.opening-.174)/11
   for s in [-1,1]:
    u=(r.half-.175)*s
    f=r.f.sub(r.opening+.174,r.L-2.133,u,m=m)
    girder(f,1)
    for i in [2,5,8,10]:
     p=f.at(i*span)
     z=r.z(r.opening+.174+i*span)+1.946
     shaft(out,path,p,z)
     if i==5:
      # A gold-edged direction plaque affixed to the traffic side of the approach.
      q=f.sub(i*span-.674,i*span+.674,.248)if s<0 else f.sub(i*span+.674,i*span-.674,-.248)
      tablet(q,q.L*.5,.019,z+.891,1.497,.374,'station_navy','↑ Way out',WHITE,.008)
   f=r.f.swap(m)
   x=r.opening
   f.block(x+.312,x+.926,59.272,59.521,-r.half-1.297,r.half+1.297,STEEL)
   f.block(x+.736,x+.883,59.202,60.388,-r.half-1.305,r.half+1.304,'station_pearl',.872,.146)
 # Rows on the concourse and platforms. Adjusted to clear the track loading gauge.
 tracks=unary_union([LineString(p) for p,t in ways.values() if len(p)>1 and t.get('railway')=='rail'])
 for i in range(0,28):
  d=valley(i)
  us=[]
  if i in (1,3,5,7,9,11,13,15,17,19,21,23):us.append(51.83)
  if i in (0,2,4,6,8,10,11,13,15,17,19,21,23,25,27):us.append(125.31)
  if i in (1,3,5,7,9,11,14,18,20):us.append(139.38)
  if i in (0,2,4,6,20,22,24,26):us.append(56.87)
  if i in (1,3,5,7,19,21,23,25,27):us.extend([71.11,90.378,104.11])
  if i==11:us.extend([71.11,104.11])
  for u in us:
   p=R.at(u,d)
   if g.contains(Point(u,d)) and Point(p).distance(tracks)>2.36:
    shaft(out,path,p,base_column(out,path,p))
def main(out):
 p=PATH+' / Station roof'
 g=skylight()
 columns(out,p+' / Cast iron',g)
 trusses(out,p+' / Lattices',g)
