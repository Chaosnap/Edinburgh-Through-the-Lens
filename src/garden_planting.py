"""Winter planting from connected wooden stems and folded individual leaves.
No alpha material, leaf cards, crossed planes or projection. A fixed set of
small shrubs shares data, with the first individual of every form visible.
"""
from garden_ground import *
from garden_trees import lamina,polar,vertical,frame
from garden_metal import limits
from shapely.ops import nearest_points

def leaf(m,p,a,e,length,w,ma,R,t=None):
 d=vertical(a,e)
 h,n=frame(d,polar(a+pi*.5,1.,R.uniform(-.82,.83)))
 lamina(m,p,d,h,n,length,w,R.uniform(-.24,.763),t if t is not None else R.uniform(.067,.951),ma,R.uniform(.032,.36))

def inflorescence(m,p,a,r,ma,R):
 # The surviving corymbs have lost their colour. The little bent stalks
 # hold sepals around an open hand-sized dome.
 n=R.randint(11,19)
 base=shift(p,(0.,0.,1.),-r*.12)
 for k in range(n):
  t=(k+R.uniform(.18,.859))/n
  d=vertical(a+2.399*k,R.uniform(-.25,.28)+.9*t)
  q=shift(base,d,r*R.uniform(.566,1.082))
  m.rod(base,q,.0018,'garden_twig',3,R.uniform(.79,1.098),.241,r2=.001,cap=False)
  side,up=frame(d)
  radius=.193*r*R.uniform(.931,1.61)
  mid=shift(q,d,radius*.417)
  hue=R.uniform(.077,.871)
  v=len(m.v)
  m.v.append(q)
  for j in range(8):
   l=radius*(.71 if j%2 else 1.211);b=tau*j/8+.134*k
   m.v.append(shift(shift(mid,side,cos(b)*l),up,sin(b)*l))
  for j in range(4):
   m.indices((v,v+2*j+1,v+2*j+2,v+((2*j+2)%8)+1),ma,hue,.271)

def habit(m,c,r,h,kind,key):
 R=rng('Garden shrub',key)
 x,y,z=c
 dark=kind in ('ivy','holly')
 brush=kind in ('bramble','hazel')
 dried=kind=='hydrangea'
 def pt(a,k,t):
  return shift(c,polar(a,k*r,t*h))
 # Root stool and a thicket of angled coppice stems.
 stem='garden_twig'
 n={'holly':17,'ivy':13,'hydrangea':12,'bramble':13,'hazel':11,'fern':13}[kind]
 sign=R.choice((-1.,1.))
 phase=R.random()*tau
 for i in range(n):
  a=phase+i*2.399*sign+R.uniform(-.322,.231)
  spread=R.uniform(.276,.989)
  top=(1.-spread*spread*R.uniform(.251,.688))*R.uniform(.79,1.047)
  start=pt(a,R.uniform(.001,.112),-.53)
  shoulder=pt(a-.19,spread*.27,top*.314)
  elbow=pt(a+R.uniform(-.164,.175),spread*.597,top*R.uniform(.483,.871))
  end=pt(a,spread*.938,top)
  rootrad=min(.037,r*.025)
  m.rod(start,shoulder,rootrad,stem,5,.763,.369,r2=rootrad*.579,cap=False)
  m.rod(shoulder,elbow,rootrad*.671,stem,4,.842,.327,r2=rootrad*.414,cap=False)
  m.rod(elbow,end,rootrad*.417,stem,4,.908,.289,r2=rootrad*.184,cap=False)
  if dried and R.random()<.724:
   inflorescence(m,end,a,min(.097,h*R.uniform(.082,.13)),R.choice(('garden_heather','garden_heather','garden_hay')),R)
  for j in range(4 if dark else 3):
   p=lerp(shoulder,elbow,R.uniform(.29,.879))if not j else lerp(elbow,end,R.uniform(.041,.963))
   b=a+(-1 if j%2 else 1)*R.uniform(.569,1.561)
   d=vertical(b,R.uniform(-.19,.907)if not brush else R.uniform(-.491,1.15))
   length=R.uniform(.184,.364)*(.36*r+.64*h)
   q=shift(p,d,length*.508)
   tip=shift(q,vertical(b+R.uniform(-.373,.483),R.uniform(-.491,1.118)),length*.57)
   m.rod(p,q,.0058*r,stem,3,.839,.231,r2=.0042*r,cap=False)
   m.rod(q,tip,.0041*r,stem,3,.931,.194,r2=.0012*r,cap=False)
   if brush:
    # A tangle of wet, leafless twig ends above the old ground cover.
    for k in [1,-1]:
     u=lerp(q,tip,R.uniform(.161,.816))
     v=shift(u,vertical(b+.834*k,R.uniform(.267,1.36)),R.uniform(.089,.204)*min(h,1.226))
     m.rod(u,v,.0033,stem,3,R.uniform(.698,1.134),.219,r2=.0007,cap=False)
   count=R.randint(9,15)if dark else R.randint(1,6)if brush else R.randint(4,9)
   for k in range(count):
    t=(k+.63)/count
    u=lerp(p,q,2*t) if t<.5 else lerp(q,tip,(t-.5)*2)
    b1=b+(1 if k%2 else -1)*R.uniform(.552,1.533)
    size=R.uniform(.066,.157)*max(.63,min(1.224,h))
    angle=R.uniform(-.681,.621)
    w=size*R.uniform(.217,.396)
    if kind=='ivy':ma=R.choice(['garden_ivy','garden_ivy','garden_olive'])
    elif kind=='holly':ma=R.choice(['garden_holly','garden_holly','garden_ivy'])
    elif brush:ma=R.choice(['garden_russet','garden_bracken','garden_hay'])
    elif kind=='fern':ma=R.choice(['garden_straw','garden_bracken','garden_olive'])
    else:ma=R.choice(['garden_olive','garden_olive','garden_bracken','garden_hay','garden_ivy'])
    leaf(m,u,b1,angle,size,w,ma,R)

class Nursery:
 def __init__(self,out,root,turf):
  self.out=out;self.root=root;self.turf=turf
  self.R=rng('East Princes beds')
  self.lib={}
  self.path=None
  self.number=0
  self.stations=[]
  self.margin=WALKS.union(STEPS).buffer(.21)
  prepare(self.margin)
 def cluster(self,p,r,h,kinds,avoid=True):
  x,y=p
  if avoid and self.margin.contains(Point(x,y)):return False
  if min(dist(p,q)for q in ((21.515,177.423),(53.153,182.81)))<.69*r:return False
  z,up=self.turf.sample(x,y)
  if z is None:return False
  kind=self.R.choice(kinds)
  self.number+=1
  pivot=(*p,z-.044)
  variant=self.R.randrange(3 if kind in ('hydrangea','holly','ivy','bramble')else 2)
  key=(kind,variant)
  name=kind.title()+'  ·  '+str(self.number).zfill(3)
  token='Park / shrub / '+kind+str(variant)
  if key not in self.lib:
   with self.out.begin(self.path,name,origin=pivot,prototype=token)as m:
    habit(m,pivot,r,h,kind,key)
   self.lib[key]=(r,h)
  else:
   s,b=self.lib[key]
   self.out.repeat(self.path,name,token,pivot,self.R.random()*tau,(r/s,r/s,h/b))
  self.stations.append((*p,r,kind))
  return True
 def parterre(self):
  self.path=self.out.group(self.root+' / Parterres','Faded flower heads around the bow ends and an uneven line of winter shrubs below the stone parapet.')
  R=self.R
  for lo,hi in [(-20.181,-3.41),(3.307,63.862),(70.651,99.791)]:
   u=lo
   while u<hi:
    a=plan(u,R.uniform(.794,1.498))
    if R.random()>.168:
     self.cluster(a,R.uniform(.441,.812),R.uniform(.419,.892),['hydrangea','hydrangea','bramble','fern','ivy'])
    u+=R.uniform(.858,1.371)
  for flight in FLIGHTS:
   for sign in (-1.,1.):
    for s in np.arange(1.46,flight.length-.117,.923):
     p=flight.xy(s,sign,R.uniform(.767,1.181))
     self.cluster(p,R.uniform(.423,.619),R.uniform(.447,.819),['hydrangea','hydrangea','ivy','fern'])
 def shrubs(self):
  R=self.R
  self.path=self.out.group(self.root+' / Shrubbery','Red stems and seed heads, dense winter ivy and holly, and the open ground alongside the railway.')
  def run(a,b,space,r,h,kinds,prob=.89):
   n=max(1,round(dist(a,b)/space))
   for j in range(n):
    p=lerp(a,b,(j+R.uniform(.216,.928))/n)
    p=shift(p,polar(R.random()*tau,R.uniform(.04,.343),.0)[:2])
    if R.random()<prob:self.cluster(p,r*R.uniform(.718,1.37),h*R.uniform(.673,1.312),kinds)
  ever=['holly','holly','ivy','bramble']
  brown=['hazel','bramble','bramble','ivy','fern']
  # Just inside the crescent rail, leaving both gates and hinge chains open.
  for a,b in [((16.77,-4.157),(21.495,-12.336)),((21.495,-12.336),(30.411,-18.022)),((30.411,-18.022),(37.896,-18.955)),((47.55,-18.449),(56.37,-18.004))]:
   run(a,b,1.295,.788,.892,ever,.91)
  run((86.533,-15.938),(104.17,-14.899),1.348,.785,.721,ever,.768)
  run((114.631,-14.057),(142.967,-12.82),1.612,.947,.796,ever,.618)
  run((14.04,10.63),(13.846,22.884),1.146,.595,.752,brown,.681)
  run((14.159,24.449),(13.546,48.564),1.086,.811,1.117,ever)
  run((14.334,40.7),(20.113,48.751),1.161,.926,1.096,brown,.842)
  run((13.901,157.849),(15.132,167.335),.894,.697,.921,ever,.866)
  run((15.39,157.783),(24.467,160.743),1.29,.878,.911,brown,.91)
  run((18.733,174.537),(22.798,177.534),.948,.608,.768,ever,.91)
  run((26.276,179.293),(41.53,181.621),1.082,.835,1.023,ever,.985)
  run((42.492,181.626),(69.384,184.026),1.372,1.09,1.179,brown,.75)
  run((67.454,183.397),(97.331,186.456),1.847,1.177,1.4,ever,.849)
  # Soft, discontinuous scrub parallel to the cutting on the two slopes.
  for north,lo,hi in [(True,14.,107.),(False,15.,101.)]:
   p=ways[529035076][0]
   if north:axis=np.array(list(reversed(p[53:59])))
   else:axis=np.array(p[31:45])
   axis=axis[axis[:,0].argsort()]
   x=lo
   while x<hi:
    y=float(np.interp(x,*axis.T))
    y+=(-1 if north else 1)*R.uniform(1.61,3.552)
    if R.random()<.773:self.cluster((x,y),R.uniform(.793,1.353),R.uniform(.757,1.368),brown)
    x+=R.uniform(1.153,2.26)
  # A few late shoots inside the line of old crossing shade.
  for x,y in [(16.42,32.673),(30.62,19.71),(64.672,19.31),(79.75,20.675),(24.31,165.756),(30.713,158.231),(43.77,177.086),(67.66,172.84)]:
   for j in range(3):
    a=R.random()*tau
    self.cluster((x+cos(a)*1.104,y+sin(a)*.933),R.uniform(.431,.96),R.uniform(.584,1.267),brown)


def fall(m,p,n,R,kind=None):
 # A leaf folds up around its ridge. At least one point touches the ground.
 az=R.random()*tau
 u,v=frame(n,polar(az,1.,0.))
 size=R.uniform(.047,.153)
 mat=kind or R.choice(['garden_hay','garden_russet','garden_russet','garden_olive','garden_bracken'])
 lamina(m,shift(p,n,.0024),norm(shift(u,n,.094)),v,n,size,size*R.uniform(.243,.46),R.uniform(-.074,.468),R.uniform(.048,.868),mat,R.uniform(.294,.741))

def tuft(m,p,n,R,scale):
 # Individually bent narrow shoots, with real tips. The buried bases
 # meet even on a steep bank. A shared lean suggests the same squall.
 a=R.uniform(.05,1.587)
 spreading=R.uniform(.17,.95)
 for j in range(R.randint(4,8)):
  b=j*2.399+a+R.uniform(-.461,.322)
  length=R.uniform(.037,.174)*scale
  w=R.uniform(.0026,.0087)*scale
  h=polar(b+pi*.5,w,0.)
  c=shift(shift(p,n,-.009),polar(b,.03*R.random()*scale,0.))
  forward=norm(shift(n,polar(b,spreading,.0)))
  mid=shift(c,forward,length*.55)
  tip=shift(mid,norm(shift(forward,polar(a,.691,-.421))),length*.48)
  hue=R.uniform(.093,.987)
  k=len(m.v)
  m.v.extend((shift(c,h,-1.),shift(c,h),shift(mid,h,.57),shift(mid,h,-.61),tip))
  ma='garden_hay'if R.random()<.31 else'garden_grass'
  m.indices((k,k+1,k+2,k+3),ma,hue,.274)
  m.indices((k+3,k+2,k+4),ma,hue,.113)

def margins(out,root,turf,tar):
 path=out.group(root+' / Winter ground cover','Individual bent blades and wet leaves resting on the actual triangulated paths and beds.')
 R=rng('Blown litter')
 def choose_point(m,p,scale=1.,green=False):
  x,y=p
  z,n=turf.sample(x,y)
  zz,nn=tar.sample(x,y)
  if z is None or zz is not None and zz>z:
   if zz is None or green:return
   z,n=zz,nn
  if green:tuft(m,(x,y,z),n,R,scale)
  else:fall(m,(x,y,z),n,R)
 with out.begin(path,'Root aprons and clumps of long grass')as m:
  for i,p,f,h,w,a in locations():
   if p[0]>121. or 87.<p[0]and p[1]>100.:continue
   n=31 if p[0]<42. else 11
   for j in range(n):
    q=xyplus(p,R.random()*tau,R.uniform(.146,1.073))
    choose_point(m,q,R.uniform(.824,1.373),True)
  for i in range(620):
   x=R.uniform(12.894,38.96 if R.random()<.67 else 113.)
   y=R.uniform(155.7,180.112)if i%2 else R.uniform(4.72,51.32)
   choose_point(m,(x,y),R.uniform(.627,1.247),True)
  for i in range(418):
   p=plan(R.uniform(-20.,92.),R.uniform(.471,2.931))
   choose_point(m,p,R.uniform(.78,1.228),True)
 with out.begin(path,'Late leaf fall  ·  copper on the wet walks')as m:
  for i,p,f,h,w,a in locations():
   n=71 if p[0]<39. else 26
   if p[0]>123.:n=8
   for j in range(n):
    q=xyplus(p,R.uniform(-pi,pi),R.uniform(.381,.9+w*.369))
    choose_point(m,q)
  for ring in get_parts(WALKS.boundary):
   for i in range(round(ring.length*.737)):
    q=ring.interpolate(R.random()*ring.length)
    if q.x>107. or q.y>35. and q.y<126.:continue
    p=xyplus(q.coords[0],R.random()*tau,R.uniform(.07,.596))
    choose_point(m,p)
  for f in FLIGHTS:
   for j in range(131):
    i=R.randint(0,f.count)
    v=f.start+f.run*(i-R.uniform(.064,.771))
    w=f.foot(v)
    x=R.choice([-1,1])*max(.137,w-.213-R.random()**2*(.307 if R.random()<.754 else w*.784))
    z=f.top-f.rise*i-.0016
    p=f.at(x,v)
    fall(m,(*p,z),(0.,0.,1.),R)

def planting(out,root,turf,tar):
 bed=Nursery(out,root,turf)
 bed.parterre();bed.shrubs()
 margins(out,root,turf,tar)
