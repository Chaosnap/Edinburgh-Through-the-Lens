"""William Burn's grey ashlar casing, clustered buttresses, lead roofwork,
flowered crestings, gables and the tall stair-turret west of the north transept.
The surveyed asymmetries of the crossing and re-entrant chapels are retained.
"""
from kirk_windows import *
from kirk_crown import DEPTH,RADIUS
from joinery import castpipe
from roofscape import slate
RC='kirk_roof'
AS='grey'

from stone import stoneface
DAMP='kirk_damp'
PIER='kirk_stope'
PALE='kirk_pale'
EDGE='kirk_wash'

def skin_courses(f,z0,z1,holes,ma,style,tone,high_eaves=None,**kwargs):
 # Keep the atlas and stone bonds linked to the rest of the city. On the
 # church casing, vary the depth of the surviving crust on a block basis.
 m=f.m
 n=len(m.mi)
 coursing(f,z0,z1,holes,ma,style,tone,**kwargs)
 if ma!=AS:return
 if 'dress'in m.slots:
  rev=m.slots['dress'];som=m.slots.setdefault('kirk_stope',len(m.slots))
  for i in range(n,len(m.mi)):
   if m.mi[i]==rev:m.mi[i]=som;m.age[i]=.176;m.tint[i]=.947
 opts={m.slots[a]:a for a in [AS,'repair','ochre']if a in m.slots}
 if not opts:return
 raw=m.slots.setdefault('kirk_ashlar',len(m.slots))
 R=rng('geology',m.name,f.a)
 banks=[v.bounds for v in holes if v.bounds[1]>89.99]
 # Apply the same exposure to the weathered edges. Otherwise the bevel
 # becomes a line of pale limestone around every soot-blackened stone.
 atlas=getattr(m.out,'exposure',None)
 density=atlas.res/8192 if atlas else 0
 anchor=None
 west=f.uy>.913 and f.a[0]>31.
 east=f.uy<-.915 and f.a[0]<-.314
 current=.0;scale1=1.
 for k in reversed(range(n,len(m.mi))):
  if m.mi[k]not in opts:continue
  pts=[m.v[i]for i in m.f[k]]
  if k in m.uv:
   a0=pts[0]
   anchor=(f.local(a0)[0],a0[2],m.uv[k][0])
   p=centroid(pts);u=f.local(p)[0];z=p[2]
   flavour=opts[m.mi[k]]
   fresh=flavour=='repair'
   # Re-dressed patches and the thermal shadow of the mouldings. The high
   # east face is darker, opposite the buff stones of the exposed returns.
   fade=.021 if fresh else min(.217,m.age[k]+R.uniform(.0,.097))
   patina=.205 if flavour=='ochre' else fade
   if east:patina+=.122 if z>94.13 else .087
   if west:patina*=.538
   if high_eaves:
    low,high=high_eaves
    below=high-(high-low)*abs(2*u/f.L-1)-z
    patina+=max(.0,min(1.,1.512-below))*R.uniform(.081,.189)
   for a,b,c,d in banks:
    if b-3.153<z<b+.148 and a-.111<u<c+.111:
     r=min(1.,(z-(b-3.153))*.411+.328)
     patina+=R.uniform(.145,.285)*r*(.73 if west else 1.)
     if min(abs(u-a),abs(u-c))<.468 and z>b-.486:fresh=True
    if b-.307<=z<d-.217 and min(abs(u-a),abs(u-c))<.287:
     patina+=R.uniform(.043,.128)
   if fresh:
    scale1=R.uniform(1.143,1.26)
    current=.016
   else:
    current=min(.718,patina)
    scale1=R.uniform(.819,1.162)
  elif anchor and density:
   a,b,(u,v)=anchor
   m.uv[k]=[(u+(f.local(p)[0]-a)*density,v+(p[2]-b)*density) for p in pts]
  else:continue
  m.mi[k]=raw
  m.age[k]=current
  m.tint[k]*=scale1
def lead_slope(m,p,q,r,s,t=.847,roll=.572,ridges=True,ma=RC):
 # Planar or gently warped fall between a–b and d–c.
 n=max(1,round(max(dist(p,q),dist(r,s))/roll))
 A=[lerp(p,q,u/n)for u in range(n+1)]
 B=[lerp(s,r,u/n)for u in range(n+1)]
 for i in range(n):
  arr=[A[i],A[i+1],B[i+1],B[i]]
  if triangle_normal(*arr[:3])[2]<0:arr.reverse()
  m.face(arr,ma,t+.069*sin(i*1.473),.189)
  if ridges:m.rod(A[i],B[i],.037,'lead',7,.9,.22)
 if ridges:
  m.rod(A[-1],B[-1],.037,'lead',7,.889,.228)
  for u in seq(0,1,round(dist(p,s)/2)+1)[1:-1]:m.rod(lerp(p,s,u),lerp(q,r,u),.017,'lead',5,.871,.227)
def slope_roof(m,corners,top=101.34,rise=.284,step=.613):
 # Shallow lead roof, set slightly behind the parapets.
 p,q,r,s=[(*xy(*v),top)for v in corners]
 lead_slope(m,p,q,shift(r,(0,0,1),rise),shift(s,(0,0,1),rise),.944,step)
 for a,b,h in [(q,r,1),(r,s,0),(p,s,1)]:
  m.face([a,b,shift(b,(0,0,1),rise),shift(a,(0,0,1),0 if h else rise)],DK,.915,.241)
 m.surface(site(corners),top-.031,'blackroom',flip=True)
def split_z(f,x,z,h,width,back,front,ma='grey',age=.191,seed=0,bond=.406,project=.006):
 # Genuine chamfered return blocks on all free sides.
 R=rng('pier',seed,x,z,f.a)
 cham=min(width*.095,.089,(front-back)*.12)
 N=max(1,round((h-z)/bond))
 f.block(x-width/2+.029,x+width/2-.029,z,h,back+.016,front-.036,'darkjoint',.878,.22)
 for i in range(N):
  d=R.uniform(-project,project)
  z0=z+i*(h-z)/N+.0028;z1=z+(i+1)*(h-z)/N-.0028
  a=width*.5+d
  def row(k):return [f.pos(x+u,v,k)for u,v in [(-a+cham,front+d),(a-cham,front+d),(a,front+d-cham),(a,back+cham),(a-cham,back),(-a+cham,back),(-a,back+cham),(-a,front+d-cham)]]
  f.m.shell([row(z0),row(z1)],ma,.817+.341*R.random(),age*(.716+.673*R.random()))
def pipe_mould(f,x,u,z,h,ma,w=.046,tone=.94):
 f.rod((x,u,z),(x,u,h),w,ma,6,tone,.247)
def panelled(f,x,w,z,h,d,ma=DR,n=2):
 # Blind lancets marking the outer faces of the pinnacles and buttresses.
 if h-z<.7:return
 L=w/n
 for i in range(n):
  u=x-w/2+L*(i+.5)
  a=min(.493*L,.336)
  R=rng('blind',x,u,z,h)
  H=max(1,round((h-z)/.411))
  steps=seq(z+.033,h-.018,H)
  for a0,a1 in zip(steps,steps[1:]):
   f.block(u-L*.426,u+L*.426,a0+.004,a1-.004,d-.095,d-.015+R.uniform(-.002,.004),ma,R.uniform(.763,1.069),R.uniform(.074,.282))
  q=ogive(u,h-a*2.078,L*.873,a*1.754,7)
  roc(f,q,min(.061,L*.103),d+.012,ma,.854,.212)
  f.tube(inflate_path(q,-.038),d+.019,min(.018,L*.029),ma,5,.981,.169)
  for side in (-1,1):
   v=u+L*.427*side
   pipe_mould(f,v,d-.023,z+.027,h-a*2.061,DK,min(L*.073,.034),.853)
   p=bez([q[3 if side>0 else -4],(u+.119*L*side,h-1.284*a),(u+.217*L*side,h-1.577*a),(u+.108*L*side,h-1.636*a)],5)
   roc(f,p,min(.036,L*.055),d+.026,DK,.954,.218)
   f.m.ball(f.pos(p[-1][0],d+.009,p[-1][1]),min(.03,L*.053),ma,6,3,.912,.216)
 for s in (-1,1):
  for a0,a1 in zip(steps,steps[1:]):
   f.block(x+s*w*.492-w*.027,x+s*w*.492+w*.027,a0+.003,a1-.003,d-.136,d+.04,DK,R.uniform(.794,.967),.216)
def finial_above(f,x,d,z,w=1.,h=2.37,ma=DK,type=0):
 size=w*.573
 plinth(f,x,d,z-.128,w*1.183,w*1.167,.294,ma,.781,.284)
 h0=h*.842
 if type==1:
  # Short neck below each aisle pinnacle.
  plinth(f,x,d,z+.102,w*.921,w*.921,h*.294,ma,.823,.213,[(0,1),(.81,1),(.833,1.084),(.925,1.094),(1,.966)])
  z+=h*.226;h0-=.146*h
 crocketed(f.m,f.at(x,d),f.angle,z+.114,h0,w*.913,ma,6,4,.818,.233,1)
def major(f,x,w,d,arrival=87.959,first=95.964,second=102.364,last=107.422,end=110.184):
 # The major clustered piers have two cusped faces, not straight tall boxes.
 q=f.m.out
 def body(m):
  g=f.swap(m)
  z=arrival-2.71
  # Roll-moulded plinth with a broad battered lower course.
  back=-.876
  P=d+.092
  split_z(g,x,z,89.731,w+.082,back,P,DAMP,.326,1,.426)
  plinth(g,x,(P+back)/2,89.262,w+.168,P-back+.112,.612,DAMP,.972,.223,[(0,1.),(.288,1.068),(.373,1.068),(.639,1.021),(.776,1.),(.841,1.),(1,.88)])
  for k,(lo,hi,broad,front)in enumerate([(89.863,first,w,d),(first+.43,second,w*.81,d-.177),(second+.716,last,w*.553,d-.332)]):
   bw=broad
   b=-.562 if k==1 else -.398 if k==2 else -.834
   if k==2:b=front-broad
   split_z(g,x,lo,hi,bw,b,front,PIER,.191+.034*k,19*k)
   g.block(x-.039,x+.039,lo+.053,hi,front-.111,front+.071,DK,.905,.223)
   g.block(x-.061,x+.061,lo+.051,hi,front-.107,front+.016,AS,.963,.23)
   panelled(g,x,bw-.142,lo,hi,front+.037,PALE,2)
   h=.43 if k==0 else .725 if k==1 else .233
   profile=[(0,.952),(.109,1.052),(.173,1.07),(.253,1.122),(.333,1.122),(.343,1.066),(.884,.819 if k!=1 else .66),(1,.808 if k!=1 else .64)]
   plinth(g,x,(front+b)*.5,hi-.044,bw,front-b,h+.048,DK,.83,.304,profile)
   # Narrow drips and side returns.
   for side in (-1,1):
    u=x+side*(bw/2-.064)
    v=x+side*(bw/2+.002)
    g.block(u-.045,u+.045,lo+.026,hi,front-.321,front+.029,AS,.937,.183)
    pipe_mould(g,u,front+.012,lo,hi,DK,.035,.938)
    q1=m.wall(g.at(v,front if side>0 else b),g.at(v,b if side>0 else front))
    panelled(q1,q1.L*.5,q1.L-.11,lo+.04,hi,.027,PALE,2)
  finial_above(g,x,d-.332-w*.275,last+.021,w*.587,end-last,SM)
 # Normalise the appearance of the four sides of the end piers. The buttress
 # uses an independent anchor, so details survive practical edits.
 key=('Major',w,d,arrival,first,second,last,end)
 joint(q,f.m.path,key,'End buttress  ·  twin blind panels and crocket',f.pos(x,0,arrival),f.angle,body)
def secondary(f,x,w=1.218,d=1.051,top=102.564,fin=106.223,first=95.538,elab=True,root=86.511):
 def body(m):
  g=f.swap(m);b=-.453
  split_z(g,x,root,89.791,w+.091,b,d+.105,DAMP,.353,3,.438)
  plinth(g,x,(b+d)/2,89.371,w+.103,d-b+.092,.573,DAMP,.898,.287)
  split_z(g,x,89.845,first,w,b,d,PIER,.212,5,.419)
  plinth(g,x,(b+d)/2,first-.081,w*1.048,d-b+.066,.409,DK,.846,.263,[(0,.971),(.147,1.054),(.301,1.092),(.465,1.092),(.54,1.026),(1,.836)])
  split_z(g,x,first+.278,top-.996,w-.194,b+.16,d-.186,PIER,.231,71,.441)
  plinth(g,x,(b+d)/2,top-1.071,w-.111,d-b-.193,.778,DK,.713,.327,[(0,1),(.12,1.076),(.193,1.077),(.223,1),(.906,.581),(1,.582)])
  # Narrow pierlet in the centre of the shoulders.
  a=(b+d)*.5
  H=fin-top
  k=.76 if H<3. else .866
  r=(w-.264)*k
  split_z(g,x,top-.411,top+H*.417,r,a-r*.5,a+r*.5,PIER,.214,81)
  if elab:
   for s in range(4):
    h=face(m,g.at(x,a),g.angle+pi*s/2,r*.5,r)
    panelled(h,r*.5,r-.053,top-.314,top+H*.414,.054,DR,2 if r>.751 else 1)
  finial_above(g,x,a,top+H*.416,r,fin-(top+H*.416),SM)
  # A small projecting crocket at the point of each weathering.
  if elab:
   u=g.at(x,d-.136)
   crocketed(m,u,g.angle,top-1.006,1.034,.343,DK,4,4,.793,.339,0)
 key=('Buttress',w,d,top,fin,first,elab,root)
 joint(f.m.out,f.m.path,key,'Aisle buttress  ·  weatherings and pinnacle',f.pos(x,0,root),f.angle,body)
def tier(f,l,r,z,h,depth=.142,ma=DAMP,tone=1.,wet=.197,seed=.0):
 if r<=l+.001 or h-z<=.021:return
 R=rng('dado',l,r,z,f.a,seed)
 # Detached lime pointing is set back from each finely tooled face. The long
 # faces are staggered between courses. A few ends are clipped by old chips.
 f.block(l,r,z-.006,h+.006,-.071,depth-.023,'mossstone',.603,.294)
 boundaries=[l]
 x=l+R.uniform(.274,1.063)
 while x<r-.318:
  boundaries.append(x);x+=R.uniform(.623,1.308)
 boundaries.append(r)
 for a,b in zip(boundaries,boundaries[1:]):
  bump=R.uniform(.0027,.0044)
  Q=box(a+bump,z+bump,b-bump,h-bump)
  if R.random()>.724 and h-z>.264 and b-a>.31:
   side=R.choice([-1,1]);low=R.choice([-1,1])
   x=b-bump if side>0 else a+bump
   y=h-bump if low>0 else z+bump
   u=R.uniform(.024,.092);v=R.uniform(.016,.059)
   chip=Polygon([(x+side*.016,y+low*.038),(x-side*u,y+low*.017),(x-side*u*.795,y-low*v*.383),(x-side*u*.379,y-low*v*.431),(x-side*u*.146,y-low*v),(x+side*.018,y-low*v*1.527)])
   Q=Q.difference(chip)
  shade=tone*R.uniform(.793,1.173)
  age=wet+R.uniform(-.038,.122)
  if R.random()<.018:shade=1.221;age=.109
  stoneface(f,Q,ma,R,shade,age,None,1,depth,False)
def foundation(f,l,r,upper=89.914,z=85.157):
 if r<=l+.016:return
 # On the east end the lowest string appears a full metre below the main
 # sill, with six to nine visible courses as the pavement falls downhill.
 y=upper-1.032
 k=max(2,round((y-z)/.431))
 arr=seq(z,y,k)
 for i,(a,b)in enumerate(zip(arr,arr[1:])):
  wet=.217+.061*cos(1.756*i)+.048*min(1.,max(0.,(b-upper)*.626+2.))
  tier(f,l,r,a,b,.171,DAMP,.939,wet,i)
 tier(f,l,r,upper-1.03,upper-.694,.137,DAMP,.891,.363)
 tier(f,l,r,upper-.692,upper-.295,.135,DAMP,.951,.293)
 f.section(l-.028,r+.029,[(-.094,upper-1.056),(.139,upper-1.056),(.197,upper-1.019),(.205,upper-.954),(.191,upper-.936),(.124,upper-.878),(-.024,upper-.878)],DAMP,.931,.283)
 f.section(l-.021,r+.023,[(-.38,upper-.304),(.127,upper-.304),(.151,upper-.237),(.214,upper-.211),(.236,upper-.132),(.182,upper-.125),(.001,upper+.032),(-.36,upper+.023)],DAMP,.952,.315)
 # Continuous projecting throat interrupted at the individual ashlar joints.
 for a,b in zip(seq(l,r,max(2,round((r-l)/1.023))),seq(l,r,max(2,round((r-l)/1.023)))[1:]):
  f.block(a+.003,b-.003,upper-.223,upper-.154,.202,.241,EDGE,.897,.337)
def trestle(f,x,z,w,h,s,ma=DK,precise=False):
 # Cusped parapet in the form of a succession of joined fleurons.
 def point(u,v):return (x+u*w,z+h*v+s*u*w)
 p=[point(-.51,0),point(.51,0),point(.51,.225),point(.442,.267),point(.396,.201),point(.28,.193),point(.22,.208),point(.154,.289),point(.109,.512),point(.14,.64),point(.174,.679),point(.141,.783),point(.03,.856),point(.016,.953),point(-.018,.953),point(-.039,.856),point(-.141,.783),point(-.174,.678),point(-.123,.638),point(-.101,.511),point(-.154,.29),point(-.219,.207),point(-.274,.191),point(-.392,.203),point(-.446,.259),point(-.51,.222)]
 f.poly(Polygon(p),-.289,-.031,ma,.894,.274)
 if precise:
  f.rod((x,-.296,z+.726*h),(x,.023,z+.726*h),.064,ma,6,.939,.225)
def crests(f,l,r,z,h=None,step=.738,ma=DK,detail=0):
 if h is None:h=z
 if r-l<.15:return
 s=(h-z)/(r-l)
 k=max(1,round((r-l)/step));w=(r-l)/k
 f.beam((l,z-.038),(r,h-.038),-.44,.054,.181,ma,.862,.201)
 for i in range(k):
  x=l+w*(i+.5)
  trestle(f,x,z+(x-l)*s,w,w*.894,s,ma,detail)
def string(f,l,r,z,h=None,decor=0,crest=False,ma=DK):
 if h is None:h=z
 if r<=l+.08:return
 slope=(h-z)/(r-l)
 f.beam((l,z-.533),(r,h-.533),-.39,.115,.186,ma,.916,.21)
 f.beam((l,z-.454),(r,h-.454),-.31,.17,.061,ma,.81,.251)
 f.beam((l,z-.237),(r,h-.237),-.328,.052,.424,ma,.934,.274)
 f.beam((l,z-.083),(r,h-.083),-.395,.148,.142,ma,.897,.238)
 f.beam((l,z+.021),(r,h+.021),-.421,.19,.114,ma,.887,.284)
 if decor:
  n=max(1,round((r-l)/.343))
  for i in range(n):
   u=(i+.5)/n
   x=l+(r-l)*u;v=z+(h-z)*u-.285
   f.rod((x,.021,v),(x,.114,v),.094,ma,7,.858,.183)
   f.rod((x,.111,v),(x,.137,v),.044,SM,7,.881,.269)
 if crest:crests(f,l,r,z+.058,h+.058,.749,ma)
def stone_cross(f,x,z,s=1.):
 # Pierced fleury crosses above the great windows. The hooked leaves stand
 # free of the limbs and meet at a central rosette.
 def sculpt(m):
  g=f.swap(m)
  def pt(u,v):return (x+s*u,z+s*v)
  plinth(g,x,-.166,z-.163,.529,.608,.352,DK,.937,.262)
  spine=[pt(-.132,.07),pt(.132,.07),pt(.051,.459),pt(.071,.792),pt(-.068,.795),pt(-.051,.459)]
  g.poly(Polygon(spine),-.309,.023,DK,.91,.208)
  for q in (0,pi/2,pi):
   def local(a,b):
    return pt(a*cos(q)-b*sin(q),.793+a*sin(q)+b*cos(q))
   clover=[(.062,.064),(.227,.073),(.297,.113),(.322,.174),(.388,.167),(.452,.103),(.496,.108),(.573,.049),(.575,-.044),(.499,-.108),(.426,-.089),(.396,-.167),(.312,-.179),(.29,-.126),(.227,-.071),(.062,-.064)]
   g.poly(Polygon([local(*p)for p in clover]),-.266,.011,DK,.912,.262)
   g.tube([local(.013,.0),local(.433,.0),local(.531,.0)],.035,.034,DR,6,.925,.209)
   for sign in (-1,1):
    a,b=local(.373,sign*.127)
    g.rod((a,-.297,b),(a,.061,b),.066,DK,8,.996,.21)
    p=bez([local(.162,.073*sign),local(.224,.03*sign),local(.312,.173*sign),local(.25,.209*sign)],6)
    roc(g,p,.059,.009,DK,.928,.189)
  rosette(g,x,z+s*.8,.031,.133,DK,1.06)
  for side in (-1,1):
   p=bez([pt(.062*side,.307),pt(.293*side,.314),pt(.469*side,.208),pt(.514*side,.124)],7)
   roc(g,p,.135,-.083,DK,.942,.193)
   k=bez([pt(.117*side,.238),pt(.394*side,.186),pt(.431*side,.396),pt(.359*side,.444),pt(.287*side,.349)],9)
   roc(g,k,.091,-.046,DK,.929,.233)
   g.rod((x+s*.333*side,-.261,z+.382),(x+s*.333*side,.016,z+.382),.063,DK,7,1.038,.21)
  g.rod((x,-.274,z+.75),(x,.015,z+.75),.117,DK,8,.912,.173)
 joint(f.m.out,f.m.path,('fleury',s),'Gable  ·  cross fleury',f.pos(x,-.16,z),f.angle,sculpt)
# Facades of crossing arms. The centreline is slightly crooked east to west.
ENDS={
 'east':((-32.718,6.126),(-32.625,-4.776),2.028,1.187,109.026,106.33,5.986,92.199,105.255,95.021),
 'west':((30.011,-5.816),(30.003,4.864),2.064,1.269,108.872,106.484,5.417,94.523,105.625,97.592),
 'north':((-4.938,-15.983),(5.167,-15.983),1.795,1.493,109.026,106.194,5.372,93.758,105.57,97.23),
 'south':((4.651,24.333),(-4.96,24.409),1.744,1.712,109.116,106.462,5.113,94.011,105.73,97.214)}
def doorway_shape(which,c):
 if which=='east':return None
 if which=='west':return head(c,88.52,4.563,94.78,2.871)
 if which=='north':return head(c+.09,86.915,3.971,92.964,2.187)
 return head(c,86.543,3.727,92.964,2.121)
def gable(out,path,key):
 p,q,w,d,high,lo,clear,z,top,trans=ENDS[key]
 with out.begin(path,key.title()+'  ·  principal gable')as m,out.begin(path,key.title()+'  ·  sills, strings and finials')as t:
  f=wall(m,p,q);a=f.swap(t);L=f.L;c=L/2
  y=foot(f.at(c,.12))
  X=Window(c,z,clear,top,5,key,5.107 if key=='east'else 4.613 if key=='west'else 3.981,trans)
  holes=[X.poly()];door=doorway_shape(key,c)
  if door:holes.append(door)
  skin=Polygon([(0,86.176),(L,86.176),(L,lo),(c,high),(0,lo)])
  skin_courses(f,86.18,high,holes,AS,'ashlar',1.151,baseZ=y,sills=[89.812,z-.219],high_eaves=(lo,high),pipes=[w+.184,L-w-.158],exposure=.944,rich=1,skin=skin,bond=.378)
  for u in [w*.5,L-w*.5]:
   major(a,u,w,d,87.009,96.209,102.301,106.524,110.792)
  X.model(a)
  for u,v in [(0,c),(c,L)]:
   y1=lo if u==0 else high;y2=lo if v==L else high
   string(a,u,v,y1,y2,1,True,DK)
  stone_cross(a,c,high+.063,1.012)
  if key=='east':foundation(a,0,L)
  else:
   e=2.239 if key=='west'else 1.874
   if key=='north':e=2.031
   foundation(a,0,c-e);foundation(a,c+e,L)
  # The stone skews return deep enough to abut the lower-pitched lead roof.
  r=-.781
  a.extrusion([(0,105.549),(L,105.549),(L,lo-.06),(c,high-.051),(0,lo-.06)],r,-.191,AS,.948,.256)
  a.beam((0,lo-.159),(c,high-.145),r,.003,.241,DK,.935,.198)
  a.beam((L,lo-.159),(c,high-.145),r,.003,.241,DK,.871,.221)
def clerestory(out,path,key):
 p,q,w,d,high,lo,*_=ENDS[key]
 with out.begin(path,key.title()+'  ·  clerestory and lead rolls')as m,out.begin(path,key.title()+'  ·  clerestory lights and parapet')as t:
  f=wall(m,p,q);a=f.swap(t);L=f.L;c=L/2
  # Coordinates of the crossing walls projected in the arm system.
  ox,od=f.local(CENTRE)
  B=-od-(DEPTH if key in ['north','south']else RADIUS)+.142
  rear=ox
  # Continue the roofing into the square lantern base by a few centimetres.
  z1=105.897;z2=107.71 if key in ('east','west')else 107.971
  U=DEPTH if key in ('east','west')else RADIUS
  for s in (-1,1):
   x=c+s*(L*.5-.183)
   xb=rear+s*U
   lead_slope(m,f.pos(x,-.192,z1),f.pos(xb,-B,z1),f.pos(rear,-B,z2),f.pos(c,-.192,z2),.971,.641)
   # Upper aisle wall carrying a rich open crest. Blocked sections by the tower.
   P=f.at(x,-.345);Q=f.at(xb,-B)
   g=m.wall(P,Q) if s>0 else m.wall(Q,P)
   H=106.594
   # On the north side the blind clerestory is solid. Nave return lights are low.
   holes=[]
   if key=='west'and s>0:
    for u in np.linspace(2.54,g.L-2.56,5):
     v=Window(float(u),102.431,1.579,105.235,2,'clear',1.122,0,0)
     v.model(g.swap(t));holes.append(v.poly())
   skin_courses(g,99.981,H,holes,AS,'ashlar',.952,baseZ=93,sills=[105.923],exposure=1.244,rich=0,bond=.367)
   string(g.swap(t),-.033,g.L+.056,H,None,0,True,DK)
   # The underside of each shallow roof fall is occluded by a ceiling below.
   # Close the junction of the nave and lantern without a visible raised ridge.
   g.block(0,g.L,105.716,106.254,-.355,-.041,'ashlar',.752,.159)
  t.rod(f.pos(c,-.087,z2+.024),f.pos(ox,-B,z2+.024),.097,'lead',9,.875,.225)
  m.solid(Polygon([f.at(.284,-.481),f.at(L-.287,-.481),f.at(ox+U-.184,-B),f.at(ox-U+.184,-B)]),105.717,105.802,'room')
def arms(out,parent):
 path=out.group(parent+' / Burn · four crossing arms','Grey sandstone ashlar, paired weatherings, continuous crestwork, lead rolls. The asymmetric positions follow the church walls and tower.')
 for key in ENDS:
  gable(out,path,key);clerestory(out,path,key)
