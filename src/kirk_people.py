"""Original exterior sculptures for the memorials.
Working axes are viewer's right, towards the viewer, and elevation. Stations
are in nominal life-size metres; the public monument scale is applied last.
"""
from kirk_kemp import *
import math
from scipy.interpolate import PchipInterpolator as Pchip

MARBLE='kirk_marble'
BRONZE='patinated'

class Figure:
 def __init__(self,f,z,s=1,ma=BRONZE,x=0,d=0):
  self.f=f;self.s=s;self.x=x;self.d=d;self.z=z;self.ma=ma;self.m=f.m
  self.R=(f.ux,f.uy,0);self.D=(f.uy,-f.ux,0)
  self.up=(0.,0.,1.)
 def at(self,x,d,z):return self.f.pos(self.x+x*self.s,self.d+d*self.s,self.z+z*self.s)
 def V(self,stations,n=12,div=3,fold=.0,t=1.,ma=None,side=None):
  organic(self.m,[(*self.at(*p[:3]),*[r*self.s for r in p[3:]])for p in stations],ma or self.ma,n,side or self.R,div,fold,t)
 def L(self,pts,r=.014,t=.958,ma=None,n=6,closed=False):
  self.m.pipe([self.at(*p)for p in pts],self.s*r,ma or self.ma,n,t,.187,closed)
 def B(self,p,r,h=None,t=.941,ma=None,n=9,N=5):
  self.m.ball(self.at(*p),self.s*r,ma or self.ma,n,N,t,.187,rz=self.s*(h or r))
 def T(self,p,q,r,t=.93,ma=None,v=None,n=7):
  self.m.rod(self.at(*p),self.at(*q),self.s*r,ma or self.ma,n,t,.174,r2=self.s*v if v else None)
 def back(self,grid,t=.94,ma=None,N=24,M=18,ripple=.017,folds=5,edge=.015):
  # Smooth cloth draped between a small set of tailor's curves. Edge piping
  # and diagonal raised folds are continuous strips, not disconnected tubes.
  grid=np.array(grid)
  k=Pchip(np.arange(len(grid)),grid)(np.linspace(0,len(grid)-1,N+1))
  Q=Pchip(np.arange(grid.shape[1]),k,axis=1)(np.linspace(0,grid.shape[1]-1,M+1))
  U,V=np.mgrid[0:1:complex(N+1),0:1:complex(M+1)]
  A=np.gradient(Q,axis=0);B=np.gradient(Q,axis=1)
  normal=np.cross(A,B)
  normal=normal/np.maximum(.000001,np.linalg.norm(normal,axis=2))[:,:,None]
  p=(V+.089*np.sin(U*4+V*1.31)+.12*U)*tau*folds
  wav=np.sin(p)+.43*np.sin(2.261*p+U*2.31)+.137*np.sin(3*p-U*4.72)
  Q+=normal*(ripple*wav*(.533+.455*U))[:,:,None]
  m=self.m
  k0=len(m.v);a0=len(m.f)
  for row in Q:
   m.v.extend([self.at(*v)for v in row])
  for u in range(N):
   for v in range(M):
    k=k0+u*(M+1)+v
    m.indices([k,k+M+1,k+M+2,k+1],ma or self.ma,t,.226)
  m.round.append((a0,len(m.f)))
  if edge:
   self.L(Q[:,0],edge,t+.039,ma)
   self.L(Q[:,-1],edge,t+.039,ma)
   self.L(Q[-1],edge,t,ma)
 def head(self,chin,angle=.0,pitch=.0,s=1.,style='scott',detail=1):
  # Jaw and brow in one continuous stone surface. A controlled displacement
  # describes the cheekbone, philtrum, eye sockets and folds at the lower lid.
  m=self.m
  X=[(.001,.011,.021,.042),(.013,.039,.034,.036),(.032,.058,.061,.022),(.046,.064,.073,.016),(.067,.067,.087,.003),(.088,.072,.095,-.004),(.111,.076,.096,-.006),(.132,.078,.097,-.007),(.151,.079,.1,-.007),(.173,.077,.096,-.009),(.191,.069,.085,-.009),(.212,.051,.067,-.011),(.226,.02,.022,-.012),(.229,.005,.008,-.013)]
  p0=np.array(chin)
  C=cos(angle);S=sin(angle);cp=cos(pitch);sp=sin(pitch)
  def move(x,d,z):
   y=cp*d-sp*z
   Z=cp*z+sp*d
   return tuple(p0+s*np.array([C*x+S*y,C*y-S*x,Z]))
  def at(p):return self.at(*move(*p))
  def V(Q,n=9,div=2,t=1.,fold=0,ma=None):self.V([(*move(*v[:3]),*[u*s for u in v[3:]])for v in Q],n,div,fold,t,ma)
  def B(q,r,h=None,t=.958):self.B(move(*q),r*s,(h or r)*s,t,n=8,N=4)
  def L(Q,r,t=.898,ma=None):self.L([move(*v)for v in Q],r*s,t,ma)
  # Relief on an elliptical ring, continuous across the nose, cranium,
  # brow and cheeks. The extra stations are concentrated on the eyelids.
  A=np.array(X);Z=Pchip(A[:,0],A[:,1:])
  def skin(x,z,c=None):
   a,b,d=Z(z)
   if c is None:c=math.sqrt(max(0.,1.-(x/a)**2))
   y=d+b*c
   if c<=0:return y
   x=abs(x)
   def gauss(p,q,h,k):return math.exp(-((x-p)/h)**2-((z-q)/k)**2)
   # Hollow cheeks, fuller jowl and a convex chin.
   y+=.007*gauss(.047,.092,.023,.016)-.0045*gauss(.052,.063,.014,.019)
   y+=.004*gauss(.044,.029,.03,.013)+.011*gauss(.012,.024,.023,.013)
   y+=.004*gauss(.002,.071,.043,.018)
   # Suborbital plane, eye sockets, eyelids, crow's feet and brow ridge.
   y-=.019*gauss(.032,.119,.022,.014)
   y+=.011*gauss(.034,.115,.014,.009)
   y+=.012*gauss(.027,.134+.003*math.sin(62*x),.025,.011)
   y+=.005*gauss(.058,.124,.009,.012)
   r=.117-.005*((x-.032)/.017)**2
   y+=.004*gauss(.032,r+.005,.017,.0028)-.002*gauss(.032,r+.009,.017,.0019)
   y+=.0026*gauss(.032,.112,.016,.0021)
   y-=.0019*gauss(.033,.104+.004*math.sin(x*61.),.018,.002)
   # Projected bridge and tip of nose with narrower wings.
   y+=.015*gauss(.001,.114,.009,.027)+.006*gauss(.005,.135,.01,.018)
   y+=.0177*gauss(.003,.095,.0108,.015)
   y+=.004*gauss(.016,.08,.006,.009)
   y+=.01*gauss(.004,.088,.009,.007)
   y+=.013*gauss(.013,.085,.007,.005)
   y-=.003*gauss(.009,.082,.004,.002)
   # Philtrum, nasolabial plane and mouth.
   y+=.003*gauss(.006,.07,.005,.008)
   mouth=.055+.002*math.sin(x*157)-.002*(x/.027)**2
   y+=.005*gauss(.011,mouth+.004,.012,.005)+.005*gauss(.004,mouth-.005,.015,.005)
   y-=.002*gauss(.007,mouth,.018,.0017)
   y-=.004*gauss(.03,.051,.006,.006)
   y-=.005*gauss(.024-(z-.073)*.559,.068,.0037,.021)
   if style in ('smith','scott','duke'):
    y+=.003*gauss(.05,.049,.017,.017)
    y-=.0019*gauss(.027,.16+.001*math.sin(88*x),.026,.0025)
    y-=.0013*gauss(.031,.17+.003*math.sin(81*x),.029,.0025)
    if style=='smith':
     y-=.004*gauss(.047,.061,.018,.02)
     y-=.0021*gauss(.028,.151+.002*math.cos(88*x),.027,.0018)
   return y
  rings=[]
  phi=np.concatenate([np.linspace(-1.19,1.19,55 if detail else 31)[:-1],np.linspace(1.19,tau-1.19,24 if detail else 16)[:-1]])
  heights=np.concatenate([np.arange(.001,.038,.004),np.arange(.038,.152,.0018 if detail else .0038),np.arange(.152,.229,.005),[.229]])
  for z in heights:
   a,b,d=Z(z);row=[]
   for u in phi:
    x=a*sin(u);y=skin(x,z,cos(u))
    row.append(at((x,y,z)))
   rings.append(row)
  j=len(m.f);m.shell(rings,self.ma,1.,.151)
  m.round.append((j+1,len(m.f)-1))
  def scratch(q,r,t,c=.00045):
   L([(x,skin(x,z)+c,z)for x,z in q],r,t)
  # Recessed contrast on thin edges and shallow pupils.
  for sign in (-1,1):
   V([(sign*.066,.004,.068,.005),(sign*.078,-.002,.079,.008,.011),(sign*.083,-.003,.1,.009,.016),(sign*.082,-.007,.121,.009,.013),(sign*.072,-.008,.129,.005)],8,t=.84)
   L([(sign*.081,.003,.082),(sign*.088,.006,.103),(sign*.085,-.006,.119),(sign*.081,-.018,.104)],.0034,.973)
   scratch([(sign*(.032+.017*u),.121-.006*u*u) for u in np.linspace(-1,1,11)],.0012,.899)
   scratch([(sign*(.032+.017*u),.115-.003*(1-u*u))for u in np.linspace(-1,1,11)],.001,.819)
   scratch([(sign*(.012+.004*u),.082-.001*u*u)for u in np.linspace(-1,1,6)],.0016,.542)
   B((sign*.031,skin(.031,.116)-.0018,.116),.0032,.0041,.731)
   if detail:
    scratch([(sign*(.031+.003*u),.116+.003*math.sqrt(max(0.,1.-u*u))) for u in np.linspace(-1,1,9)],.0011,.581)
    scratch([(sign*(.036+.021*u),.136+.002*math.cos(2.5*u))for u in np.linspace(-1.,1.,14)],.0014,.879)
  scratch([(x,.055+.002*math.sin(abs(x)*157)-.002*(x/.027)**2) for x in np.linspace(-.025,.025,19)],.0013,.651)
  if style=='helmet':
   V([(0,-.019,.127,.082,.108),(0,-.017,.147,.103,.133),(0,-.023,.207,.098,.111),(0,-.022,.234,.069,.084),(0,-.034,.246,.012,.042)],15,2,.972,.019)
   V([(0,-.134,.109,.018),(0,-.079,.136,.129,.021),(0,-.017,.142,.135,.013),(0,.096,.151,.126,.011),(0,.139,.14,.014,.009)],14,2,.94)
   return
  if style=='bare':return
  # Short stone waves around the temples are carved as one flowing cap.
  # Radii are set at the scalp, then offset by locks of unequal thickness.
  R=rng('hair',style)
  long=style in ('smith','charles','queen')
  wig=style=='smith'
  def hairline(a):
   c=math.cos(a);u=sin(a)
   y=.091+.09*max(0.,c)**1.42+.026*c
   y-=.022*math.exp(-((abs(u)-.93)/.032)**2)*max(0.,c)
   y+=.014*math.sin(9*a)*max(0.,c)+.004*math.cos(21*a)
   y-=.014 if style=='scott' else .0
   if wig:y+=.006+.011*c
   if long:y-=.023*max(0.,-c)
   return y
  def waves(a,t):
   z=hairline(a)+(.228-hairline(a))*t
   v,b,d=Z(z)
   def r(v):return math.sin(v)+.36*math.sin(2*v+1.63)+.112*math.sin(3*v-.52)
   phi=a+.109*math.sin(a*3.14+t*6.23)+.029*math.sin(a*9-t*12.14)+.176*t
   k=.007+.002*math.cos(a*3+t*3.64)+.0029*r(17*phi)+.0013*r(31*phi+.56)
   if long:k*=1.74
   k*=.361+.639*min(1.,max(.0,t*15))
   q=.006*math.sin(math.pi/2*t)
   return ((v+k)*math.sin(a),d+(b+k)*math.cos(a),z+q)
  rings=[]
  n=91 if detail else 44
  for t in np.linspace(.0,1.,31 if detail else 19):
   row=[at(waves(i*tau/n,t))for i in range(n)]
   rings.append(row)
  j=len(m.f);m.shell(rings,self.ma,.884,.179)
  m.round.append((j+1,len(m.f)-1))
  for i in range(23 if detail else 15):
   phi=tau*(i+R.uniform(.11,.79))/(23 if detail else 15)
   c=cos(phi);k=sin(phi)
   if not long and c<-.951:continue
   q=[]
   for t in [.88,.692,.506,.339,.19,.112,.041,.0]:
    a=phi-.067*math.sin(phi*3.14+t*6.23)-.143*t
    x,y,z=waves(a,t)
    q.append((x,y,z,.0024+.0036*math.sin(math.pi*t)))
   x,y,z=q[-1][:3]
   q=q[:-1]+[(x,y,z-.007,.001)]
   if long and c<.5:
    q[-1]=(.098*k,.11*c-.016,z,.017)
    if wig:r=.031;n=2
    elif style=='charles':r=.041;n=6
    else:r=.052;n=5
    for j in range(n):
     A=phi+.131*math.sin(j*1.815)
     q.append((math.sin(A)*(.099+.009*sin(j*2.31))+.008*cos(j*2.),.102*math.cos(A)-.023+.011*sin(j*2.61),z-(j+1)*r,.018 if j<n-1 else .006))
   V(q,7,2,.837+.127*R.random(),.061)
  if wig:
   for side in (-1,1):
    for i in (0,1):
     z=.113+.026*i;x=.083*side
     V([(x,-.076,z,.012),(x,-.032,z,.018),(x,.009,z,.017),(x,.026,z+.008,.012)],11,3,.063,.876)
     L([(x+.013*side*cos(a),.021,z+.005+.012*sin(a))for a in np.linspace(0,tau,14)],.004,.881)
   V([(.0,-.104,.091,.022),(.0,-.112,.026,.017),(.007,-.109,-.012,.023),(.0,-.134,-.049,.011)],10,3,.143,.825)
   for side in (-1,1):
    V([(.0,-.123,.054,.012),(.031*side,-.119,.06,.017),(.044*side,-.11,.041,.012),(.017*side,-.117,.04,.009)],7,3,.14,.721)
  if style=='duke':
   for a in seq(-1.,1.,11):
    V([(.055*a,.077-.012*a*a,.077,.008),(.043*a,.097,.046,.012),(.036*a,.089,.013,.01),(.029*a,.081,-.013+.021*a*a,.002)],6,2,.793,.08)
 def hand(self,wrist,palm,ends,t=.964,scale=1.,thumb=1):
  # Four curled fingers with a separate opposing thumb. 'ends' gives
  # centre of fingertips and direction of the knuckle line in local axes.
  p=np.array(palm);q=np.array(ends[0]);v=np.array(norm(ends[1]))
  w=np.array(wrist);d=np.array(norm(q-p));normal=np.cross(v,d)
  a=norm(v)
  side=(self.R[0]*a[0]+self.D[0]*a[1],self.R[1]*a[0]+self.D[1]*a[1],a[2])
  self.V([(*w,.032*scale,.029*scale),(*(p*.68+w*.32),.044*scale,.03*scale),(*p,.043*scale,.026*scale),(*(p*.624+q*.376),.039*scale,.021*scale)],11,3,.037,t,side=side)
  for j in range(4):
   u=(j-1.5)*.019*scale;A=p+v*u;B=q+v*u
   B+=d*(.014*(1-abs(j-1)))*scale
   self.V([(*A,.013*scale),(*(A*.51+B*.49+normal*.012*scale),.011*scale),(*B,.009*scale),(*(B-.019*scale*normal),.006*scale)],7,2,.031,t*(1-.03*j))
  A=w*.371+p*.629+v*.027*scale*thumb
  B=p+v*.053*scale*thumb+normal*.027*scale
  C=p*.299+q*.701+v*.042*scale*thumb
  self.V([(*A,.021*scale),(*B,.016*scale),(*C,.011*scale)],8,2,.031,t)
 def shoe(self,ankle,angle=0,scale=1.,lift=.0,n=10):
  def p(x,d,z):
   k=cos(angle);u=sin(angle)
   return tuple(np.array(ankle)+scale*np.array([x*k+u*d,d*k-u*x,z+lift*d]))
  Q=[(-.071,-.047,.019,.038),(-.039,-.03,.052,.061),(.043,-.042,.061,.048),(.128,-.061,.063,.036),(.183,-.069,.051,.026),(.212,-.066,.024,.012)]
  self.V([(*p(0,d,v),r*scale,w*scale)for d,v,r,w in Q],n,3,.013,.912)
  pts=[(-.041,-.071),(-.057,-.023),(-.066,.122),(-.058,.179),(-.028,.212),(.021,.216),(.061,.174),(.064,.121),(.05,-.031),(.039,-.071)]
  rings=[[self.at(*p(u,v,z))for u,v in pts]for z in [-.103,-.082]]
  self.m.shell(rings,self.ma,.811,.184)
  for d in (.035,.056,.077):
   self.L([p(-.05,d,-.029),p(-.027,d,.012-d*.207),p(.026,d,.01-d*.207),p(.053,d,-.027)],.006,.94)
