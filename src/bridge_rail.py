"""Two station pylons, double arrows and enamelled side panels, Modelled on four sides."""
from craft import *
from earthworks import walk
from shapely.ops import unary_union
def rounded(x,z,w,h,r=.028):
 k=min(w,h,r*2)*.5-.0001
 return box(x-w*.5+k,z-h*.5+k,x+w*.5-k,z+h*.5-k).buffer(k,resolution=4)
def arrow(f,x,z,width,d,ma="bridge_railwhite"):
 # Continuous six-stroke double arrow. Model the pressed enamel, not an image.
 def p(a,b):return x+a*width,z+b*width
 polys=[
   [p(-.5,.064),p(.5,.064),p(.5,.137),p(-.5,.137)],
   [p(-.5,-.064),p(.5,-.064),p(.5,-.137),p(-.5,-.137)],
   [p(-.291,.244),p(-.084,.244),p(.295,.1),p(.112,.1)],
   [p(.291,-.244),p(.084,-.244),p(-.295,-.1),p(-.112,-.1)],
   [p(-.312,-.1),p(-.104,-.1),p(.312,.1),p(.104,.1)]]
 icon=unary_union([Polygon(s).buffer(0)for s in polys])
 f.poly(icon,d-.001,d+.002,ma)
def logo(f,x,z,w,d):
 f.block(x-w*.5,x+w*.5,z-w*.257,z+w*.257,d-.003,d+.001,'bridge_railred')
 arrow(f,x,z,w*.868,d+.002)
def height_sign(f,x,z,w,d):
 f.block(x-w*.5,x+w*.5,z-.275,z+.275,d-.036,d,'bridge_white')
 for k in [-1,1]:f.rod((x+k*(w*.5-.023),d,z+.243),(x+k*(w*.5-.023),d+.006,z+.243),.007,'bridge_bolt',6)
 f.rod((x,d,z),(x,d+.007,z),.203,'bridge_railred',28)
 f.rod((x,d+.005,z),(x,d+.011,z),.174,'bridge_white',28)
 for k in [-1,1]:
  f.extrusion([(x-.03,z+k*.153),(x+.03,z+k*.153),(x,z+k*.114)],d+.011,d+.014,'bridge_signblack')
 for h,s in [(.048,'3.12 m'),(-.048,'10′–3″')]:
  f.sign(s,x,d+.017,z+h,.231,.069,'bridge_railink',font='sans',extrude=.001)
def pylon(out,path,pt,which):
 x,y=pt;z=walk(x,y)
 def sq(m,w,h1,h2,ma):
  m.xyzbox((x-w,y-w,z+h1),(x+w,y+w,z+h2),ma)
 with out.begin(path,which+'  ·  station standard',.003)as m,out.begin(path,which+'  ·  railway double arrows')as j:
  # Short stone plinth, rectangular iron lower shell, tapered upper casting.
  sq(m,.283,-.281,.117,'granite')
  sq(m,.249,.109,.17,'bridge_charcoal')
  sq(m,.223,.169,1.206,'bridge_darkgreen')
  for w,a,b in [(.241,1.174,1.243),(.25,1.216,1.229),(.243,1.249,1.301),(.239,.185,.217)]:sq(m,w,a,b,'bridge_darkgreen')
  m.shell([[(*p,z+h)for p in rect(x-w,y-w,x+w,y+w)]for h,w in [(1.265,.263),(1.382,.231),(1.465,.192),(2.968,.178),(3.019,.304)]],'bridge_darkgreen')
  sq(m,.307,2.971,3.039,'bridge_pitch')
  sq(m,.498,3.025,3.488,'bridge_railblue')
  sq(m,.503,3.017,3.073,'bridge_railaqua')
  sq(m,.448,3.488,3.536,'bridge_pitch')
  sq(m,.492,3.527,4.514,'bridge_railwhite')
  sq(m,.478,4.51,4.54,'bridge_white')
  for k in range(4):
   f=j.wall(pt,xyplus(pt,pi*.5*k,1))
   f.windowframe(0,z+.278,.318,.788,.041,.216,.233,'bridge_darkgreen')
   f.windowframe(0,z+1.447,.231,1.311,.022,.17,.193,'bridge_darkgreen')
   f.block(-.122,.122,z+.316,z+1.021,.223,.227,'bridge_gardens')
   for h in [.261,1.366,2.704]:f.rod((0,.18,z+h),(0,.211,z+h),.021,'bridge_dingy',7)
   logo(f,0,z+4.017,.866,.495)
   for u in [-.453,.453]:
    for v in [3.558,4.479]:
     f.rod((u,.491,z+v),(u,.499,z+v),.0085,'bridge_dingy',6)
   for a,s,w,h in [(3.334,'Edinburgh',.697,.137),(3.169,'Waverley',.639,.134)]:
    f.sign(s,0,.501,z+a,w,h,'bridge_railwhite',font='sans',extrude=.0016)
   if k==(0 if which=='North'else 2):
    height_sign(f,0,z+2.681,.527,.212)
   elif k==1:
    f.block(-.123,.123,z+1.498,z+1.746,.214,.226,'bridge_railblue')
    arrow(f,0,z+1.639,.198,.229)
  for sx in (-1,1):
   for sy in (-1,1):m.cyl((x+.214*sx,y+.214*sy),z+.118,z+.19,.022,'bridge_bolt',6)
def post_badge(out,path,p,label):
 with out.begin(path,label+'  ·  Gilt and enamel gate badge')as m:
  t=m.wall(p,xyplus(p,pi/2,1))
  z=walk(*p)+1.36
  t.extrusion(list(rounded(0,z,.279,.374,.017).exterior.coords)[::-1][1:],.18,.206,'bridge_bolt')
  t.block(-.13,.13,z-.174,z+.175,.203,.209,'bridge_railblue')
  logo(t,0,z+.075,.217,.212)
  t.sign('Edinburgh',0,.214,z-.015,.218,.039,'bridge_railwhite',font='sans',extrude=.0014)
  t.sign('Waverley',0,.214,z-.069,.183,.038,'bridge_railwhite',font='sans',extrude=.0014)
  t.sign(label.upper(),0,.214,z-.134,.193,.027,'bridge_gold',font='narrow',extrude=.0014)
  for x in [-.113,.113]:
   for z1 in [-.158,.158]:t.rod((x,.204,z+z1),(x,.213,z+z1),.004,'bridge_dingy',5)
def head(out,path,p,which):
 # Small, tapered illuminated wayfinding tablet above the cast gatepost.
 x,y=p;z=walk(*p)
 with out.begin(path,which+'  ·  illuminated gate tablet',.003)as m:
  for lo,hi,w1,w2,ma in [(2.261,2.373,.322,.344,'bridge_darkgreen'),(2.371,2.469,.331,.319,'bridge_pitch'),(2.443,2.488,.312,.307,'bridge_railaqua'),(2.478,2.991,.307,.247,'bridge_railblue'),(2.989,3.013,.25,.245,'bridge_white')]:
   m.shell([[(*q,z+u)for q in rect(x-w,y-w,x+w,y+w)]for u,w in [(lo,w1),(hi,w2)]],ma)
  for k in range(4):
   f=m.wall(p,xyplus(p,pi*.5*k,1))
   if k in [0,2]:
    f.block(-.245,.245,z+2.563,z+2.827,.246,.303,'bridge_railblue')
    f.sign('Edinburgh',0,.308,z+2.739,.441,.081,'bridge_railwhite',font='sans',extrude=.0012)
    f.sign('Waverley',0,.308,z+2.626,.404,.071,'bridge_railwhite',font='sans',extrude=.0012)
   else:
    f.block(-.23,.23,z+2.596,z+2.822,.251,.297,'bridge_railwhite')
    arrow(f,0,z+2.708,.329,.301,'bridge_railred')
def main(out,root):
 path=out.group(root+' / National Rail','Contemporary railway pylons at the north and south ramps. All signs made of coloured enamel and editable lettering.')
 pylon(out,path,(-9.804,70.52),'North')
 pylon(out,path,(-9.74,106.05),'South')
 post_badge(out,path,(-9.55,59.38),'North ramp')
 post_badge(out,path,(-10.04,118.40),'South ramp')
 head(out,path,(-9.55,59.38),'North ramp');head(out,path,(-10.04,118.40),'South ramp')
