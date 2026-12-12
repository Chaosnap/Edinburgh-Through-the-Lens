"""Scrolled castings, raised stonework, and roof lanterns.

The old boundary iron is documented, including the survival of material from
the market. The small scroll pattern below is an interpretation, not a claim
that the original foundry drawing has survived.
"""
from terrace_lib import *
from shapely.ops import substring
def leaf(f,x,d,h,r,a,ma=I):
 form=[]
 for u,v in [(0.,-.023),(.231,-.17),(.451,-.255),(.632,-.231),(.597,-.148),(.836,-.138),(.827,-.069),(1.,.0),(.821,.082),(.683,.179),(.563,.114),(.447,.23),(.247,.143),(.0,.041)]:
  form.append((x+r*(u*cos(a)-v*sin(a)),h+r*(u*sin(a)+v*cos(a))))
 f.extrusion(form,d-.013,d+.013,ma,.878,.19)
 f.beam((x,h),(x+r*.768*cos(a),h+r*.768*sin(a)),d+.012,d+.018,.009,ma)
def coil(f,x,z,r,theta,sign=1,tail=None):
 p=[]
 if tail:p+=tail
 for t in seq(.0,1.,12):
  a=theta+sign*1.61*pi*t
  p.append((x+r*(1.-.855*t)*cos(a),z+r*(1.-.855*t)*sin(a)))
 f.tube(p,.0,.011,I,4,.911,.187)
 f.rod((p[-1][0],-.018,p[-1][1]),(p[-1][0],.021,p[-1][1]),.019,I,6)
def casting(m,f,z,detail):
 w=f.L
 # The top rail is swept as a rounded section with a drip beneath it.
 f.section(.003,w-.003,[(-.046,z+.958),(-.038,z+.948),(.038,z+.948),(.046,z+.958),
  (.047,z+.974),(.03,z+.987),(.0,z+.993),(-.03,z+.987),(-.047,z+.974)],I,.863,.131)
 for x,h,t in [(.083,.047,.032),(.734,.035,.026),(.913,.039,.031)]:
  f.block(.0,w,z+x,z+x+h,-t,t,I,.889,.162)
 n=12
 for j in range(1,n):
  x=w*j/n
  b=.026 if j%3==0 else .014
  f.block(x-b*.61,x+b*.61,z+.098,z+.764,-b*.683,b*.683,I,.911,.173)
  for y in ([.143,.681] if detail else [.136]):
   f.block(x-b,x+b,z+y,z+y+.034,-b,b,I,.86,.237)
  if detail or j%3==0:
   # A short ogee at one third height and arched scroll at the shoulder.
   f.rod((x,.0,z+.261),(x,.0,z+.317),.023,I,6,.911,.146,r2=.014)
   f.rod((x,.0,z+.626),(x,.0,z+.68),.013,I,6,.911,.146,r2=.024)
  if j%3==0:
   for s in [-1,1]:
    c=x+s*w*.036
    f.beam((x,z+.527),(c,z+.738),-.011,.011,.022,I,.867,.134)
    f.beam((x,z+.318),(c,z+.113),-.011,.011,.022,I,.867,.134)
    if detail:
     leaf(f,x,.0,z+.527,.123,pi*.5-s*.728)
     leaf(f,x,.0,z+.318,.117,-pi*.5+s*.758)
  if j==6 and detail:
   f.rod((x,-.033,z+.427),(x,.034,z+.427),.115,I,16,.889,.143)
   f.tube(ngon(x,z+.427,.103,13),.039,.011,'station_copper',4,.53,.318,closed=True)
   for l in range(8):leaf(f,x,.047,z+.427,.087,l*pi/4)
   f.rod((x,.051,z+.427),(x,.077,z+.427),.023,'station_gilt',8,.809,.223)
 for k in range(n):
  x=w*(k+.5)/n;r=w*.0317
  if detail or k%2==0:
   f.tube(ngon(x,z+.841,min(.073,r),10),.0,.012,I,4,.932,.191,closed=True)
  else:
   f.block(x-.014,x+.014,z+.764,z+.93,-.013,.013,I,.943,.137)
  if detail and k not in (5,6):
   s=1 if k%2>0 else -1
   coil(f,x,z+.591,r,pi*.5+s*.64,s,[(x+s*r,z+.719),(x-.14*s*r,z+.689)])
   f.beam((x+s*r,z+.238),(x+s*.017,z+.118),-.014,.014,.017,I,.921,.192)
def stanchion(m,p,z,detail=True):
 rings=[(-.116,.083),(.036,.086),(.061,.073),(.119,.068),(.144,.046),(.761,.039),(.786,.051),(.924,.054),(.954,.068),(1.011,.069),(1.038,.052),(1.071,.037)]
 m.lathe(p,[(z+y,r)for y,r in rings],I,8,.917,.261,phase=pi/8.)
 if detail:
  for a in seq(0,tau,8)[:-1]:
   q=xyplus(p,a,.039)
   m.cyl(q,z+.157,z+.746,.007,I,5,.991,.169,r2=.006)
  for h,r in [(.094,.073),(.117,.073),(.212,.056),(.722,.052),(.908,.062),(1.021,.063)]:
   m.lathe(p,[(z+h-.014,r-.008),(z+h,r),(z+h+.014,r-.008)],I,8,.952,.171)
 m.ball((*p,z+1.109),.059,I,10,6,.927,.143,rz=.072)
 m.lathe(p,[(z+1.155,.043),(z+1.181,.035),(z+1.237,.005)],I,8,.903,.207)
def lantern(m,p,z):
 # A fluted post with a six-sided lantern, ogee roof and crown finial.
 def ring(off,r,h,ma=I,n=14):
  m.lathe(p,[(z+off,r*.9),(z+off+.24*h,r),(z+off+.72*h,r),(z+off+h,r*.896)],ma,n,.963,.206)
 rings=[(-.116,.137),(.026,.143),(.048,.131),(.076,.131),(.095,.113),(.207,.112),(.24,.101),(.31,.096),
        (.964,.092),(.997,.101),(1.029,.106),(1.051,.116),(1.082,.116),(1.12,.086),(1.161,.072),
        (1.312,.067),(1.355,.072),(1.38,.075),(1.424,.056),(2.493,.044),(2.541,.059),(2.573,.056),
        (2.657,.057),(2.698,.092),(2.757,.089),(2.771,.067),(2.867,.071),(2.927,.092),(2.973,.121)]
 m.lathe(p,[(z+y,r)for y,r in rings],I,16,.955,.139,phase=pi/8.)
 for a in seq(0,tau,12)[:-1]:
  q=xyplus(p,a,.095)
  m.cyl(q,z+.256,z+.981,.009,I,5,.98,.144,r2=.007)
  u=xyplus(p,a,.056);v=xyplus(p,a,.043)
  m.rod((*u,z+1.401),(*v,z+2.534),.006,I,5,.899,.147,r2=.005)
 for h,r in [(.122,.127),(.204,.127),(.288,.114),(.944,.111),(.988,.112),(1.078,.129),(1.359,.079),(2.588,.067),(2.765,.108),(2.796,.086)]:ring(h,r,.038)
 for a in seq(0.,tau,6)[:-1]:
  w=m.wall(p,xyplus(p,a,1.))
  coil(w,.101,z+2.89,.071,.1,1,[(.176,z+2.986)])
  leaf(w,.066,.0,z+2.719,.159,pi*.286)
  w.rod((.138,0.,z+2.895),(.209,.0,z+3.049),.012,I,6)
 lower=[(2.959,.125),(3.002,.198),(3.021,.211),(3.061,.216),(3.078,.193)]
 m.lathe(p,[(z+y,r)for y,r in lower],I,6,.944,.14,phase=pi/6)
 m.lathe(p,[(z+3.055,.181),(z+3.538,.273)],'station_milky',6,.711,.123,phase=pi/6)
 for a in seq(pi/6,tau+pi/6,6)[:-1]:
  l=xyplus(p,a,.192);h=xyplus(p,a,.281)
  m.rod((*l,z+3.043),(*h,z+3.539),.016,I,6,.894,.13)
  m.rod((*l,z+3.057),(*xyplus(p,a-pi/3,.279),z+3.528),.004,Z,4,.782,.168)
 caps=[(3.498,.269),(3.519,.303),(3.538,.315),(3.562,.303),(3.588,.215),(3.616,.17),
       (3.661,.138),(3.697,.112),(3.719,.088),(3.742,.079),(3.752,.052),(3.765,.04)]
 m.lathe(p,[(z+y,r)for y,r in caps],I,6,.93,.134,phase=pi/6)
 ring(3.721,.095,.018,'station_copper',10)
 m.ball((*p,z+3.787),.036,I,9,5,.917,.123)
 m.lathe(p,[(z+3.81,.021),(z+3.884,.002)],I,8,.94,.14)
class Rail:
 """A panel repeats about its first planted foot. The first bays are level
 and aligned to local X to allow straightforward width adjustment."""
 def __init__(self,out):self.out=out;self.seq=0
 def field(self,path,pts,z,detail=False,poles=(),omit=(),stop=True):
  for j,p in enumerate(pts):
   self.seq+=1
   item='Lantern' if j in poles else 'Standard' if detail else 'Socket'
   if j not in omit and (j<len(pts)-1 or stop):
    m=instance(self.out,path,item,item+' %03d'%self.seq,(*p,z))
    if m:
     with m:
      if j in poles:lantern(m,p,z)
      else:stanchion(m,p,z,detail)
   if j+1<len(pts):
    q=pts[j+1];f=Wall(None,p,q)
    item='Market scrolls'if detail else'Plain bow'
    m=instance(self.out,path,item,item+' %03d'%self.seq,(*p,z),f.angle,(f.L,1.,1.))
    if m:
     with m:casting(m,f.swap(m),z,detail)
def old_corner(out,path,rail):
 # The edge above the bridge is backed in several stages. The setback changes
 # continuously, but both the lamps and the castings sit on a level plinth.
 line=LineString(ANGLE)
 with out.begin(path,'Swept sandstone  ·  returning quadrant',.004)as m:
  g=line.buffer(.152,quad_segs=2,cap_style=2)
  m.solid(g,65.884,67.172,G,.848,.197)
  back=g.buffer(.053,quad_segs=2)
  m.solid(back,66.947,67.152,S,.929,.179)
  m.solid(g.buffer(.088,quad_segs=2),67.136,67.251,C,.866,.149)
  R=rng('old quadrant')
  for j,(p,q)in enumerate(chain(ANGLE)):
   f=m.wall(p,q);n=max(1,round(f.L/1.047))
   for i,(a,b)in enumerate(chain(seq(.0,f.L,n))):
    t=R.uniform(.869,1.031)
    for k,(z,h)in enumerate(chain(seq(64.112,66.923,5))):
     if h<min(shoulder(*f.at(u,.176))for u in [a,b])-.101:continue
     # Broad quarter-sawn panels with small rebates at each course.
     f.block(a+.006,b-.006,z+.006,h-.006,-.037,.179,G,t*R.uniform(.867,1.112),.283-.026*k)
     if (i+j+k)%4==0:
      f.block(a+.048,a+.074,z+.042,h-.043,.174,.184,GR,.692,.273)
    f.block(a+.004,b-.004,66.826,66.932,.121,.216,GR,.783,.136)
    f.block(a+.004,b-.004,66.919,67.143,.156,.222,S,t,.138)
    f.section(a+.003,b-.003,[(.165,67.111),(.229,67.129),(.262,67.171),(.263,67.224),(.229,67.254),(.17,67.25)],C,t,.106)
   # Granite jamb at each change in angle, topped by a short copper drip.
   m.cyl(p,shoulder(*p)-.128,67.139,.195,G,10,.824,.181)
   m.cyl(p,66.845,66.976,.216,GR,10,.91,.157)
   m.cyl(p,67.126,67.257,.246,C,10,.879,.148)
  q=ANGLE[-1]
  m.cyl(q,64.228,67.183,.244,G,10,.875,.156)
  m.cyl(q,67.141,67.269,.271,C,10,.849,.169)
 # Positions of five unusually similar DSM peaks on the curved edge.
 delta=[line.project(Point(p))for p in LAMPS]
 pts=[ANGLE[0]]
 lights=[]
 for l,u in chain([0.,*delta]):
  n=max(1,round((u-l)/2.114))
  for k in seq(l,u,n)[1:]:pts.append(line.interpolate(k).coords[0])
  lights.append(len(pts)-1)
 rail.field(path,pts,67.251,True,lights)
 # Return along the high edge next to the bridge stair.
 p=pts[-1];q=(-20.963,2.07)
 edge=[lerp(p,q,t)for t in seq(0.,1.,6)]
 with out.begin(path,'Retaining string along lawn stair',.003)as m:
  parapet(m,edge,66.096,67.251,G,C,.296,1.433)
 rail.field(path,edge,67.251,True,omit=[0])
 q=(-38.571,-16.512);p=(-31.632,-22.961)
 edge=[lerp(p,q,t)for t in seq(0.,1.,5)]
 with out.begin(path,'Return at Princes Street',.003)as m:
  parapet(m,[ANGLE[0],p,q],66.093,67.251,G,C,.315,1.382)
 rail.field(path,[ANGLE[0],p,*edge[1:]],67.251,True,omit=[0])
def railings(out,path,rail):
 # Long southern line. The short level span at the start of each set also
 # stores its casting, so no hidden object or object-library layer is needed.
 start=(-117.292,29.662);end=(-10.872,30.451)
 data=[lerp(start,end,t)for t in seq(0.,1.,50)]
 data[1]=(data[1][0],data[0][1])
 data[-5]=(data[-5][0],data[-6][1])
 rail.field(path,data[:-5],66.532,False,stop=False)
 rail.field(path,data[-6:],66.532,True)
 spring=RAMP.at(.239,-.125)
 pts=[lerp(end,spring,t)for t in seq(.0,1.,6)]
 q=RETURN.at(6.178,-.186)
 with out.begin(path,'Stone edge over loading bay',.004)as m:
  parapet(m,[*pts,q],66.113,66.537,G,C,.352,1.287)
 rail.field(path,pts+[lerp(spring,q,.5),q],66.531,True,omit=[0])
 # Short return between the glazed lift and Waverley Steps.
 p=STATION[4];q=STATION[5]
 rail.field(path,[lerp(p,q,t)for t in seq(.018,.978,3)],67.144)
def screens(out,path):
 with out.begin(path,'Glass return above the cowl and steps')as m:
  for a,b,z in [((-16.976,1.736),(-17.374,10.316),66.279),((-17.391,10.329),(-13.187,14.378),66.278),
                ((-128.593,-14.071),(-128.967,4.611),67.216),((-128.967,4.611),(-129.477,29.36),67.216)]:
   f=m.wall(a,b)
   n=ceil(f.L/1.796)
   for u in seq(0.,f.L,n):
    f.block(u-.031,u+.033,z-.286,z+1.064,-.042,.043,Z,.873,.173)
    f.block(u-.097,u+.094,z-.042,z+.017,-.069,.079,AL,.928,.146)
    for h in [.17,.871]:f.rod((u,.019,z+h),(u,.083,z+h),.026,AL,6)
   for u,v in chain(seq(.0,f.L,n)):
    f.block(u+.023,v-.023,z+.103,z+.999,.046,.057,A,.921,.091)
   f.rod((0.,0.,z+1.027),(f.L,.0,z+1.027),.027,AL,7)
  # Set back the capping on the high path, clear of the escalator cover.
  parapet(m,[(-128.593,-14.071),(-128.967,4.611),(-129.477,29.36)],66.714,67.229,G,C,.238,1.611)
def main(out):
 path=out.group(PATH+' / Historic boundary','Reinterpreted cast ironwork around the raised public garden with five standards set to the 71.1 metre survey return.')
 rail=Rail(out)
 railings(out,path+' / South edge',rail)
 old_corner(out,path+' / Quadrant',rail)
 screens(out,path+' / New screens')
