"""Terminal sliver behind The Hub, visible by turning west from the High Kirk.
The New College boundary and Outlook Tower are enough to recover the bend.
"""
from uppermile_fabric import *
from uppermile_grade import high

def distant(f,x,y,w,h,t='sash',q=2):
 f.block(x-w/2,x+w/2,y,y+h,-.038,.011,'glass')
 f.windowframe(x,y,w,h,.069,-.039,.087,t)
 if q>1:f.block(x-.033,x+.033,y,y+h,.003,.073,t)
 f.block(x-w/2,x+w/2,y+h*.5-.037,y+h*.5+.037,.011,.093,t)
 f.block(x-w/2-.043,x+w/2+.043,y-.102,y+.025,-.058,.124,'dressdark',.816,.19)
def hall(m):
 pts=[(283.884,326.977),(269.941,325.557),(259.68,322.779),(241.775,319.77)]
 poly=Polygon(pts+[(243.04,313.148),(284.53,318.218)])
 m.solid(poly,88.201,104.955,'ashlar',.897,.118)
 m.solid(poly.buffer(.141,join_style=2),104.777,105.241,'coping',.832,.247)
 for a,b in zip(pts,pts[1:]):
  f=m.wall(a,b);n=round(f.L/2.973)
  for i,x in enumerate(row(f.L,n)):
   z=high(*f.at(x,.465))
   distant(f,x,100.547,1.262,2.119,'sash')
   if i%3:
    distant(f,x,z+.813,1.117,1.968,'sash')
   else:
    f.block(x-.737,x+.738,z-.557,z+2.637,-.173,.158,'ink')
    f.tube(arc(x,z+2.583,.838,9),.053,.131,'aged',4)
    f.block(x-.695,x+.683,z+.08,z+2.416,.117,.177,'greenwood')
  mould(f,0,f.L,99.698,.742,'dressdark',.046,'string')
  mould(f,-.066,f.L+.059,103.824,.835,'dressdark',.062,'cornice')
  pipe(f,.291,high(*f.a),104.704)
def block(m,a,b,depth,height,ridge,bays,floors,ma):
 f=m.wall(a,b);L=f.L
 p=Polygon([a,b,f.at(L,-depth),f.at(0,-depth)])
 m.solid(p,89.263,height,ma,.851,.18)
 for i,x in enumerate(row(L,bays)):
  z=high(*f.at(x,.28))
  for y in seq(z+3.864,height-2.561,floors-1):
   distant(f,x,y,1.206,1.818,'sash')
  f.block(x-L/bays*.425,x+L/bays*.425,z-.59,z+2.998,-.171,.123,'blackwood')
  f.block(x-L/bays*.388,x+L/bays*.388,z+.312,z+2.432,.108,.149,'glass' if i%2 else 'warmglass')
 f.block(0,L,high(*a)+2.887,high(*a)+3.292,-.046,.207,'ink')
 if a[0]>328.:
  east=m.wall(f.at(0,-depth),f.a)
  for u in row(depth,3):
   for k in range(floors):distant(east,u,height-2.872-k*3.229,1.226,1.744,'sash')
 mould(f,-.097,L+.096,height-.313,.627,'aged',0,'cornice')
 pitched(m,p,height-.047,ridge-height,a,b,0,'oldtiles','rubble',.81,1)
 g=m.wall(f.at(L-.368,-depth*.5+1.),f.at(L-.368,-depth*.5-1.))
 stack(g,1.,0,height-.09,ridge+.922,1.311,.584,3,'smoke',0)
 return f
def turret(m,p,z):
 m.lathe(p,[(z-.692,.618),(z-.408,.759),(z-.277,.921),(z-.137,1.06),(z,1.139),(z+.092,1.07),(z+1.542,1.01)],'ashlar',10,.915,.155)
 for a in seq(0,tau,6)[:-1]:
  A=xyplus(p,a-.305,1.067);B=xyplus(p,a+.305,1.067)
  f=m.wall(A,B);f.block(0,f.L,z+1.456,z+2.036,-.313,.067,'ashlar')
def camera(m):
 p=(313.321,323.476);a=-.116
 f=m.wall((317.491,326.291),(302.892,328.102));L=f.L
 ring=[f.a,f.b,f.at(L,-10.889),f.at(0,-10.889)]
 shape=Polygon(ring)
 m.solid(shape,89.146,116.406,'courses',.909,.172)
 m.solid(shape.buffer(.241,join_style=2),116.372,117.284,'ashlar',.856,.183)
 for k,(lo,hi)in enumerate(zip(ring,ring[1:]+ring[:1])):
  g=m.wall(lo,hi)
  for i,u in enumerate(row(g.L,4 if k%2==0 else 3)):
   for z in [101.894,105.654,109.391,113.068]:
    if k>1 and i%2:continue
    distant(g,u,z,1.284,2.155,'sash')
  mould(g,-.097,g.L+.099,116.298,1.041,'aged',.036,'cornice')
  tooth(g,.013,g.L-.058,115.891,round(g.L/.611),'aged',.245,.426)
  turret(m,lo,116.901)
 f.block(.114,L-.135,96.281,101.368,-.123,.207,'graphite')
 for u in row(L,5):distant(f.sub(0,L,.234),u,98.349,2.084,2.441,'gold',1)
 f.sign('CAMERA   OBSCURA',L*.5,.225,101.089,8.443,.297,'ivory')
 # Alternating black ribs and pale cheeks of the small octagonal belvedere.
 ring=ngon(*p,2.517,8,a+pi/8)
 m.lathe(p,[(117.131,2.354),(120.817,2.467),(121.124,2.836),(122.568,2.736)],'whitewood',8,.906,.148,a+pi/8)
 for x,y in zip(ring,ring[1:]+ring[:1]):
  g=m.wall(x,y)
  g.block(-.06,.096,117.179,121.474,-.222,.114,'blackwood')
  g.block(-.146,g.L+.146,120.834,121.127,-.244,.374,'blackwood')
  g.block(-.071,.134,121.074,122.661,-.212,.273,'blackwood')
  g.block(.252,g.L-.245,121.393,122.275,.18,.283,'glazing')
 m.lathe(p,[(122.431,2.876),(122.793,2.715),(123.044,2.236),(123.739,2.063),(124.398,1.737),(124.908,1.172),(125.109,.342),(125.662,.19)],'graphite',14,.937)
 m.cyl(p,125.138,126.019,.047,'iron',6)
def main(out,root):
 path=out.group(root+' / 08   The turn','The visible edges only. New College frontage, the Witchery, Castlehill and the lantern on the Outlook Tower.',OSM='43365583, 288667738, 288667737, 288667736, 42997991, 303970698, 279449796, 279451603')
 with out.begin(path,'Castlehill   ·   wall and roof lines below the spire')as m:
  hall(m)
  block(m,(291.532,327.577),(283.884,326.977),8.214,105.789,108.544,3,2,'rubble')
  block(m,(302.892,328.102),(291.532,327.577),8.163,108.348,111.446,4,3,'ashlar')
  block(m,(312.649,336.436),(326.457,335.617),11.581,111.842,116.961,5,3,'rubble')
  # Two low south-facing returns complete the last dozen pixels through
  # the bend. The tower itself stays on its surveyed footprint.
  block(m,(329.482,337.478),(344.498,336.312),9.805,113.512,117.325,5,3,'redstone')
  block(m,(348.049,332.746),(363.86,330.384),10.934,109.816,114.342,5,2,'whinstone')
  # The one-storey elevation of the weaving mill points back at the bend.
  f=m.wall((365.019,319.364),(328.597,324.626))
  f.block(0,f.L,93.638,105.817,-8.54,0,'courses',.894,.217)
  mould(f,-.154,f.L+.144,105.479,.936,'aged',.094,'cornice')
  for x in row(f.L,12):distant(f,x,101.871,1.413,1.911,'umber')
 with out.begin(path,'Outlook Tower   ·   octagonal lantern')as m:camera(m)
