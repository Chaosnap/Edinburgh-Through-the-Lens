"""Carved details shared by the cathedral, chapels and memorials."""
from kirk_burn import *
from bronze import organic
from details import lantern_post
from orders import shield
TR='kirk_old'
CR='kirk_soot'
def garment(f,x,d,z,u,kind,seed=0,ma=TR):
 # Robed stone figure, in nominal 1 m coordinates.
 m=f.m;R=rng('figure',kind,seed,x)
 q=R.uniform(-.024,.024)
 def at(a,b,h):return f.pos(x+u*a,d+u*b,z+h*u)
 def volume(frames,tone=.88,n=10,N=2,ridge=0):
  org=[(*at(*a[:3]),*[u*k for k in a[3:]])for a in frames]
  organic(m,org,ma,n,(f.ux,f.uy,0),N,ridge,tone)
 def line(P,S,T=.794):m.pipe([at(*p)for p in P],S*u,ma,5,T,.22)
 def bead(X,S,SY=None,T=.921):m.ball(at(*X),S*u,ma,7,4,T,.2,rz=u*(SY or S))
 volume([(0,.006,.041,.152,.081),(-.011,.014,.106,.161,.104),(.007,.009,.323,.132,.078),(q,.021,.518,.099,.069),(q,.021,.672,.137,.081),(q,.015,.749,.128,.077),(q,.014,.804,.057,.053),(q,.015,.824,.056,.041)],.953,13,2,.119)
 # Long, oblique folds in a gathered robe.
 for i in range(5):
  a=(i-2)*.046
  line([(a*1.209,.081-.009*abs(i-2),.048),(a*1.205+q,.092,.201),(a*.969,.109,.389),(a*.665+q,.102,.564)],.014,.91+.064*i)
 volume([(q,.032,.78,.048,.039),(q,.038,.822,.049,.059),(q,.028,.866,.067,.064),(q,.023,.923,.068,.056),(q,.017,.959,.033,.038)],1.,10)
 bead((q,.094,.858),.014,.024)
 for sign in [-1,1]:
  bead((q+sign*.036,.084,.877),.014,.007,.684)
  bead((q+sign*.063,.023,.869),.014,.019,.974)
  bead((q+sign*.057,.065,.029),.036,.023,.86)
  vol=[(q+sign*.084,.029,.747,.051),(q+sign*.128,.067,.724,.041),(q+sign*.154,.048,.558,.048),(q+sign*.109,.123,.569,.046)]
  if sign>0:vol[-1]=(q+.064,.133,.681,.041)
  elif seed%3:vol[-1]=(q-.021,.147,.629,.041)
  volume(vol,.956,8,2,.066)
  bead(vol[-1][:3],.032,.036)
  line([(q+sign*.042,.002,.783),(q+sign*.142,.006,.719),(q+sign*.143,-.043,.475),(q+sign*.163,-.037,.103)],.044,.842)
  line([(q,.119,.676),(q+sign*.079,.091,.739),(q+sign*.049,.071,.775)],.014,.887)
 if kind in ('king','queen','bishop'):
  p=at(q,.012,0)[:2]
  m.lathe(p,[(z+k*u,r*u)for k,r in [(.911,.071),(.928,.074),(.938,.072),(.962,.086),(.971,.081)]],ma,8,.941,.166)
  if kind!='bishop':
   for i in range(6):
    a=i*tau/6
    bead((q+.074*cos(a),.017+.074*sin(a),.976),.013,.027)
  else:
   volume([(q,.024,.931,.058,.071),(q,.024,1.043,.015,.027)],1.02,7,2)
 if kind in ('bishop','king','abbot'):
  volume([(q,.07,.813,.058,.03),(q,.079,.771,.061,.042),(q+.006,.088,.726,.013,.023)],.818,8,2,.099)
 elif kind=='queen':
  volume([(q,.013,.91,.067,.051),(q,-.032,.855,.085,.068),(q,-.042,.723,.104,.034)],.899,8,2,.077)
 if kind=='bishop'or seed%3==0:
  line([(q-.149,.126,.026),(q-.11,.142,.821)],.012,.938)
  line([(q-.065+.047*cos(a),.143,.827+.047*sin(a))for a in seq(-pi,.8,8)],.011,.951)
 elif seed%3==1:
  p=at(q-.051,.153,.576)
  g=m.wall(p[:2],xyplus(p[:2],f.angle-.14,1.))
  g.block(-.058*u,.057*u,p[2]-.029*u,p[2]+.102*u,-.017*u,.017*u,ma,.818,.191)
 else:
  line([(q+.069,.125,.151),(q+.084,.124,.783)],.015,.913)
def foliage(g,x,z,d,r,ma=TR,t=.932,k=5):
 # Dressed low-relief boss, fluted points and an inset central blossom.
 p=[]
 for i in range(2*k):
  a=tau*i/(k*2)
  p.append((x+r*cos(a)*(.456 if i%2 else 1.),z+r*sin(a)*(.456 if i%2 else 1.)))
 g.extrusion(p,d-.011,d+r*.387,ma,t,.236)
 g.rod((x,d+r*.317,z),(x,d+r*.659,z),r*.317,ma,6,t*.948,.176,r2=r*.206)
def gablet(g,x,z,w,h,ma=TR,hood=CR,level=1):
 shape=Polygon([(x-w/2,z),(x+w/2,z),(x,z+h)])
 g.poly(shape,-.129,.271,ma,.887,.153)
 for s in [-1,1]:
  a=(x+s*w*.5,z);b=(x,z+h)
  g.beam(a,b,.089,.349,.126,hood,.911,.223)
  g.beam((a[0]-s*.09,z),(x,z+h-.114),.226,.326,.045,ma,.972,.217)
  for u in seq(.07,.873,6 if w>2 else 4):
   j,k=lerp(a,b,u)
   bloom(g.m,g.pos(j,.254,k+.06),g.angle+pi*.5*(s-1),.161,hood,.911,.262,1)
  for j in range(15 if w>2 else 9):
   t=(j+.537)/(15 if w>2 else 9)
   u,v=lerp(a,b,t)
   foliage(g,u,v,.356,.047,ma,1.102+.14*cos(j*3.03))
 # Stone ridge and quatrefoil or heraldic device.
 crest_finial(g.m,g.at(x,.213),g.angle,z+h-.085,.846 if w>2. else .64,hood,.942,1)
 if level==2:
  a=arc(x,z+.039,w*.29,20,0,pi,h*.586)
  arch_trim(g,a,.058,.353,.127,hood,.886,1)
  rosette(g,x,z+h*.247,.303,h*.198,ma,.968)
  for i in [-1,1]:
   q=ogive(x+i*w*.158,z+.033,w*.219,h*.319,5)
   roc(g,q,.047,.369,ma,.926,.193)
 else:shield(g,x,z+h*.363,.299,w*.228,.379*h,ma)
def oak(g,x,z,u,h,d=-.516,boards=6,detail=1,ma='oak',side=1):
 # Timber leaf. Alternating panel heights, nailed iron straps and hanging ring.
 l=x-u/2;r=x+u/2
 g.block(l,r,z,z+h,d-.164,d-.027,'umber')
 R=rng('oak',x,z)
 for i in range(boards):
  a=l+i*u/boards;b=l+(i+1)*u/boards
  shade='kirk_fumed'if ma=='umber'else'kirk_oak'
  g.block(a+.003,b-.003,z+.032,z+h-.021,d-.051,d+R.uniform(-.004,.001),shade,R.uniform(.716,1.146),R.uniform(.013,.224))
  g.block(a+.003,a+.018,z+.037,z+h-.042,d-.014,d+.004,shade,.763,.184)
 for k,v in enumerate([.123,.342,.566,.791,.941]):
  b=z+h*v
  g.block(l+.021,r-.026,b-.043,b+.041,d-.009,d+.023,'iron',.717,.215)
  for j in range(boards):
   t=l+(j+.5)*u/boards
   g.rod((t,d+.017,b),(t,d+.047,b),.023,'iron'if (j+k*3)%4 else'brass',6,.718,.281,r2=.019)
   if j in (0,boards-1):
    g.block(t-.038,t+.038,b-.076,b+.078,d+.016,d+.026,'iron',.891,.225)
    g.rod((t,d+.041,b-.056),(t,d+.042,b+.056),.019,'railblack',6,.957,.187)
   if detail:
    for s in [-1,1]:
     p=bez([(t-.048,d+.027,b+s*.012),(t+.027,d+.026,b+s*.079),(t-.017,d+.027,b+s*.118)],5)
     g.m.pipe([g.pos(*a)for a in p],.013,'iron',5,.884,.306)
    g.rod((t,d+.011,b-.109),(t,d+.038,b-.109),.019,'iron',6,.917,.282)
 for u0 in [l+.022,r-.024]:
  g.block(u0-.02,u0+.021,z+.018,z+h-.009,d-.03,d+.017,'casing')
 g.block(l,r,z+.027,z+.115,d-.016,d+.025,'rail')
 u0=x-side*.274*u;z1=z+h*.469
 g.rod((u0,d+.009,z1),(u0,d+.041,z1),.073,'iron',12,.846,.294)
 g.rod((u0,d+.031,z1),(u0,d+.093,z1),.036,'brass',8,.839,.26)
 g.tube(ngon(u0,z1-.049,.068,15),d+.102,.015,'brass',7,.865,.169,True)
 k=u0+side*.029
 g.rod((k,d+.002,z1-.178),(k,d+.033,z1-.178),.039,'rail',8,.813,.296)
 g.rod((k,d+.019,z1-.185),(k,d+.046,z1-.185),.018,'brass',8,.883,.248)
 g.rod((k,d+.045,z1-.191),(k,d+.048,z1-.173),.006,'railblack',6)
