"""Station perimeter masonry, short platform canopies and the visible booking hall.

Only outward surfaces and glints at the foot of the carriage ramps are represented.
The hall is a closed architectural shell. The North Bridge piers pass through it.
"""
from station_access import *
from station_market import warehouse_arch,upstairs
from station_roof import R
def pier_cut():
 return Polygon([(x,y+.02085*(x+216.54))for x,y in [(-217.79,81.338),(-190.871,81.338),(-190.871,88.723),(-217.79,88.723)]])
def offices(out,path):
 g=buildings[225997712][0]
 front=Wall(None,(-161.131,58.751),(-161.974,108.697))
 with out.begin(path,'Booking hall and railway offices  ·  sandstone shell')as m:
  h=61.154
  fill=g.difference(pier_cut())
  m.solid(fill.buffer(-.762,join_style='mitre'),49.314,h-.15,'station_smoke',.697,.451)
  m.solid(fill,h-.291,h+.087,'station_apron',.912,.412)
  m.solid(fill.buffer(-.117).difference(fill.buffer(-.657)),h+.041,h+.57,'ashlar',.756,.323)
  # The principal elevation faces the two carriage ramps.
  f=front.swap(m);n=13
  holes=[]
  for j in range(n):
   x=f.L*(j+.5)/n
   width=2.771 if j in [1,6,11] else 2.448
   opening=warehouse_arch(f,x,width,FLOOR+.021,53.416,.761,j in [1,6,11],'dress',False,j in [2,5,7,9],'station_sash',False)
   holes.append(Polygon(opening))
   f.extrusion([(x-.154,54.156),(x+.154,54.156),(x+.216,54.623),(x-.216,54.623)],-.121,.11,'dress',.839,.28)
   for s in [-1,1]:
    u=x+s*.623
    holes.append(Polygon(upstairs(f,u,54.985,57.312,1.017,'dress','station_sash')))
    holes.append(Polygon(upstairs(f,u,59.088,60.518,1.061,'dress','station_sash')))
   if j in [1,6,11]:tablet(f,x,.151,54.54,2.724,.437,'station_navy','Tickets'if j==6 else 'Way out',WHITE,.011)
  f.poly(box(-.056,FLOOR-.221,f.L+.051,h+.047).difference(unary_union(holes)),-.68,.008,'ashlar',.874,.284)
  for x in seq(0,f.L,n):
   f.block(x-.211,x+.216,FLOOR-.104,57.806,-.038,.193,'dress',.891,.247)
   for z,y,w in [(50.729,51.119,.29),(51.013,51.183,.261),(57.173,57.486,.259),(57.399,57.604,.311),(57.614,57.711,.329)]:
    f.block(x-w,x+w,z,y,-.097,.246,'dressdark',.883,.338)
  for z,y,d in [(57.598,57.754,.272),(57.77,58.219,.192),(58.222,58.321,.274),(58.547,58.682,.394),(60.896,61.121,.318)]:
   f.block(-.334,f.L+.334,z,y,-.581,d,'dress',.801,.371)
  for x in seq(.071,f.L-.071,178):f.block(x-.061,x+.067,58.311,58.562,.111,.361,'dressdark')
  for a,b in [(front.b,(-232.957,107.574)),((-232.957,107.574),(-232.113,57.628)),((-232.113,57.628),front.a)]:
   f=m.wall(a,b)
   f.block(-.038,f.L+.031,FLOOR-.127,h-.181,-.806,.035,'ashlar',.843,.341)
   for v in [54.667,57.926,60.871]:f.block(-.039,f.L+.11,v-.143,v+.156,-.142,.227,'dressdark',.892,.432)
   for x in seq(1.912,f.L-1.914,round(f.L/3.664)-1):
    for v,rise in [(51.281,2.625),(55.19,2.01),(58.782,1.479)]:
     f.block(x-1.171,x+1.174,v-.097,v+rise+.103,.025,.109,'station_setts',.968,.344)
     f.panel(x-1.05,x+1.051,v,v+rise,.119,'window')
     f.block(x-.063,x+.067,v,v+rise,.095,.153,'station_sash')
     f.block(x-1.133,x+1.131,v+rise*.59,v+rise*.64,.094,.15,'station_sash')
  # Shallow monitor lights under the two visible edges of North Bridge.
  for x,a,b,w,top in [(-166.51,60.546,106.914,3.312,63.575),(-174.84,60.596,73.268,4.143,64.338),
     (-184.481,60.916,73.661,4.342,64.945),(-174.946,92.476,105.68,4.531,65.004),(-185.217,92.455,105.961,4.26,64.953),
     (-182.141,77.315,88.349,6.179,62.963),(-225.868,60.614,76.624,4.873,62.244),(-225.161,92.014,105.733,5.75,63.112)]:
   f=m.wall((x,a),(x-.017*(b-a),b))
   f.block(0,f.L,h,top-1.004,-w,w,'station_basalt',.852,.38)
   f.section(-.064,f.L+.062,[(-w-.18,top-1.06),(w+.164,top-1.06),(w+.162,top-1.),(.0,top),(-w-.184,top-1.)],'station_apron',.923,.408)
   for u in seq(.034,f.L-.043,round(f.L/1.267)):
    for s in [-1,1]:f.rod((u,0,top+.021),(u,s*w,top-.971),.031,ZINC,4,square=True)
def shops(out,path):
 with out.begin(path,'Rounded service blocks beside the ramp landings')as m:
  for i in [70084894,70084903]:
   g=Polygon(ways[i][0])
   g=g.buffer(.359,quad_segs=4).buffer(-.365,quad_segs=4)
   m.solid(g,FLOOR-.063,54.665,'station_trainglass',.928,.129)
   m.solid(g.buffer(.266),54.657,54.908,'station_rail')
   m.solid(g.buffer(.193),54.895,55.11,'station_apron')
   m.solid(g.buffer(.068),53.729,54.749,'station_fir')
   for f in facades(m,g,.318):
    for x in seq(0.,f.L,max(1,round(f.L/1.779)))[:-1]:
     f.block(x-.047,x+.046,FLOOR,53.869,-.169,.079,'station_pearl')
    f.block(-.018,f.L+.019,FLOOR-.05,FLOOR+.266,-.163,.093,'station_sand',.87,.291)
    f.block(-.031,f.L+.021,53.591,53.666,-.073,.098,'station_milky')
   m.solid(g.buffer(-.771),FLOOR,54.128,'station_panels',.863,.264)
def arcade(f,closed=True):
 n=max(1,round(f.L/5.871))
 r=.397*f.L/n
 h=54.728
 holes=[]
 for j in range(n):
  x=(j+.5)*f.L/n
  pts=arcwindow(x,49.781,r*2,h,r,18)
  holes.append(Polygon(pts))
  sweep(f,[(r-.046,-.251),(r-.041,.068),(r+.126,.091),(r+.174,.133),(r+.267,.132),(r+.303,-.023)],x,h,r-.045,0,pi,17,'dressdark',.917,.341)
  if closed:
   f.extrusion(pts,-.739,-.432,'courses',.682,.491)
   f.block(x-r+.379,x+r-.361,51.021,53.649,-.477,-.411,'station_graphite')
   for u in seq(x-r+.38,x+r-.358,4):f.block(u-.037,u+.038,51.017,53.663,-.438,-.359,'station_sash')
   f.block(x-r+.367,x+r-.351,52.171,52.239,-.434,-.352,'station_sash')
  f.extrusion([(x-.219,h+r-.057),(x+.223,h+r-.057),(x+.277,h+r+.372),(x-.279,h+r+.372)],-.071,.184,'dress',.81,.294)
 f.poly(box(-.076,49.337,f.L+.049,59.874).difference(unary_union(holes)),-.661,.011,'ashlar',.817,.424)
 for z,H,d in [(57.747,57.91,.179),(58.311,58.493,.233),(58.474,58.647,.315),(59.823,60.069,.211)]:
  f.block(-.051,f.L+.059,z,H,-.617,d,'dressdark',.839,.433)
 for x in seq(0,f.L,n):
  f.block(x-.281,x+.29,49.84,57.806,-.176,.143,'dress',.753,.492)
  f.block(x-.391,x+.393,h-.171,h+.013,-.193,.302,'dressdark',.811,.418)
  f.block(x-.361,x+.355,FLOOR-.021,FLOOR+.524,-.069,.224,'station_basalt',.915,.497)
def screens(out,path):
 # The north arcade is backed by the mall and the hotel, except for their
 # connection with the two bridges. The south arcade is open to the suburban roads.
 with out.begin(path,'North arcade  ·  backing wall beneath Princes Street')as m:
  for a,b in [((-10.228,31.846),(-117.426,30.564)),((-122.809,30.524),(-129.554,30.47)),((-136.008,30.359),(-190.598,29.921)),((-217.94,29.762),(-254.232,27.666))]:
   f=m.wall(a,b)
   if f.L<8:f.block(-.091,f.L+.079,49.006,60.143,-.737,.047,'courses',.767,.468)
   else:arcade(f,True)
   f.block(-.099,f.L+.106,48.663,59.973,-1.257,-.728,'courses',.737,.513)
  for a,b in [((-117.501,30.689),(-122.719,30.416)),((-129.521,30.543),(-136.194,30.402))]:
   f=m.wall(a,b);f.block(-.114,f.L+.109,48.604,DECK-.31,-1.23,.041,'ashlar',.737,.52)
 with out.begin(path,'South screen  ·  open arcade to the suburban platforms')as m:
  for a,b in [((-10.381,141.117),(-153.633,140.326)),((-163.074,141.028),(-190.653,141.942))]:
   arcade(m.wall(a,b),False)
 with out.begin(path,'Return behind Market Street, including the station court wall')as m:
  for a,b,h in [((-191.661,174.625),(-163.643,175.034),58.791),((-249.749,175.181),(-217.554,174.513),59.027),((-334.791,155.163),(-249.494,158.946),55.82),((-249.494,158.946),(-249.749,175.181),56.188)]:
   f=m.wall(a,b)
   f.block(-.126,f.L+.143,48.642,h+.146,-1.039,.021,'courses',.757,.422)
   f.block(-.14,f.L+.163,h+.077,h+.307,-1.131,.171,'coping',.848,.413)
   guard(f,h+.254,K)
  # Close the far cut beyond the visible platforms. The dark spandrels and
  # service doors stop daylight leaking down the two carriage approaches.
  f=m.wall((-334.359,26.563),(-334.577,156.691))
  f.block(-.341,f.L+.367,48.361,58.728,-.576,.017,'courses',.451,.647)
  for x in seq(.319,f.L-.373,19):
   f.block(x-.198,x+.202,BED-.174,58.623,-.138,.247,'station_basalt',.764,.628)
   if x>f.L-6.:continue
   f.block(x+.231,x+6.282,BED-.048,55.613,-.011,.051,'station_graphite',.493,.514)
 with out.begin(path,'Strip lights beneath footbridge')as m:
  for y in [62.079,82.517,100.637]:
   x=-156.221-.021*(y-34.217)
   f=m.wall((x,y-4.113),(x-.171,y+4.113))
   for d in [-1.738,1.738]:
    f.block(.0,f.L,DECK-.513,DECK-.412,d-.108,d+.111,'station_purlin')
    f.block(.069,f.L-.069,DECK-.526,DECK-.489,d-.086,d+.093,'station_fluor')
   out.light(path,'Concourse uplight',(x,y,DECK-.579),(1.,.914,.827),279,target=(x-2.431,y,51.417),size=(7.63,3.981))
def suburbs(out,path):
 # Later glazed inverted-pitch roofs on the platforms south of the main shed.
 for k,(p,q,w)in enumerate([((-91.091,149.696),(-151.537,150.141),8.791),((-163.106,151.481),(-190.814,152.086),8.276),((-218.782,151.044),(-291.41,147.861),8.05)]):
  with out.begin(path,'Glazed side awnings  ·  '+str(k+1))as m:
   f=m.wall(p,q);xs=seq(0,f.L,max(1,round(f.L/1.411)))
   z=55.031
   for j,(a,b)in enumerate(zip(xs,xs[1:])):
    for s in [-1,1]:
     d=s*w*.5
     m.face([f.pos(a,0,z),f.pos(a,d,z+.718),f.pos(b,d,z+.718),f.pos(b,0,z)],CLEAR)
     f.rod((a,.0,z-.143),(a,d,z+.628),.074,AL,4,square=True)
     f.block(a,b,z+.438,z+.607,d-.078,d+.079,'station_purlin')
    f.block(a,b,z-.312,z-.119,-.204,.214,'station_purlin')
    if j%5==1 and Point(f.at(a)).distance(CENTRES)>2.168:
     m.cyl(f.at(a),FLOOR-.037,z-.167,.123,AL,8)
     for s in [-1,1]:f.rod((a,0,z-1.219),(a,s*1.819,z+.037),.061,AL,6)
def main(out):
 path=out.group(PATH+' / Concourse beyond the ramp','Exterior of the 1896–1900 booking hall and its central group, without interiors. The platform screen walls, kiosks and southern roofs complete the view down the ramps.',OSM='225997712 · 70084894 · 70084903')
 offices(out,path)
 shops(out,path)
 screens(out,path)
 suburbs(out,path)
