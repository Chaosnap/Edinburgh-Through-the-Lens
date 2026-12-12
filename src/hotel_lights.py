"""Full-depth windows for the former hotels. Sash boxes in two planes, meeting
rails and fittings, tapered folds, irregular old cylinder glass and dark rooms."""
from craft import *
from joinery import *
import snecked
def cloth(f,x1,x2,z,h,d,ma,R,tint=1):
 n=max(5,round((x2-x1)/.036))
 q=R.uniform(4,8)
 edge=R.uniform(-.057,.036)
 k=len(f.m.v)
 for i in range(n+1):
  x=(x2-x1)*i/n+x1
  for v in [0,.183,.491,.834,1.]:
   a=i*1.341+q+v*.7
   b=z+(h-z)*v+max(0,.5-v)*.031*cos(a*1.32)
   f.m.v.append(f.pos(x+edge*(i/n-.5)*sin(pi*(v+.174)),d+(.047+.023*v)*cos(a)+.023*sin(2.31*a+v),b))
 for i in range(n):
  for j in range(4):
   a=k+i*5+j
   f.m.indices((a,a+5,a+6,a+1),ma,tint*R.uniform(.844,1.117))
def chamber(f,l,r,z,top,R,style,lit):
 mid=.5*(l+r);w=r-l;h=top-z;d=-R.uniform(1.317,2.189)
 dark=R.choice(['blackroom','shadowblue','blackroom','room','room'])
 f.block(l-.041,r+.04,z-.05,top+.04,d-.047,d,'room_oak' if lit else dark,R.uniform(.38,1.17))
 for x in (l,r):f.block(x-.03,x+.03,z-.034,top+.025,d,-.238,'blindroom'if lit else 'room',R.uniform(.51,1.072))
 for b in (z,top):f.block(l-.03,r+.03,b-.035,b+.018,d,-.242,'shade',.486)
 if style in ('roller','half','mulberry','cream','blinds','shade'):
  y=z+R.uniform(.129,.317)*h if style=='roller'else z+R.uniform(.462,.522)*h if style in ('cream','half','blinds') else z+R.uniform(.781,.941)*h
  if style=='blinds':
   for b in np.arange(y,top-.003,.0383):
    f.section(l+.03,r-.03,[(-.477,b),(-.463,b-.008),(-.433,b+.013),(-.451,b+.016)],'room_cane',R.uniform(.757,.999))
  else:
   colour={'roller':'room_cotton','half':'room_canvas','mulberry':'oxblood','cream':'room_cotton','shade':'room_cane'}[style]
   f.block(l+.027,r-.035,y,top-.013,-.464,-.446,colour,R.uniform(.718,1.218))
   f.rod((l+.031,-.435,y),(r-.038,-.435,y),.013,'umber',7,.891)
  for k in (l+.077,r-.064):
   f.rod((k,-.426,top),(k-.003,-.428,y-.152),.004,'canvas',4)
   f.m.ball(f.pos(k-.003,-.428,y-.167),.014,'woodcord',6,4)
 if style in ('nets','drawn','part','open','cream'):
  m1=R.choice(['room_canvas','shade','linen']) if not lit else 'room_cotton'
  if style=='nets':
   cloth(f,l+.019,r-.02,z+.092,top-.017,-.614,'room_mist',R,.839)
  for x,sg in [(l,1),(r,-1)]:
   span=R.uniform(.139,.257) if style not in ('open','drawn') else .042 if style=='open'else R.uniform(.328,.581)
   a=x+sg*.021;b=x+sg*w*span
   cloth(f,min(a,b),max(a,b),z+.041,top-.017,-.547,m1,R,.88 if style!='drawn'else .614)
 # A deep cill, heating grille, vertical mullions on the return and a few
 # partially lit shades. Rare occupied rooms among the empty dark sashes.
 if h>1.47:
  f.block(l+.037,r-.037,z+.079,z+.117,-.648,-.274,'umber',.685)
  if R.random()<.46:
   for i in range(R.randrange(2,5)):
    x=l+w*.11+i*.071
    f.block(x,x+R.uniform(.034,.079),z+.117,z+R.uniform(.262,.411),-.617,-.459,R.choice(['shade','bottle','oxblood','umber','navy','rail']),.674)
  if lit:
   point=f.at(mid+R.uniform(-.136,.125),max(-1.193,d+.114))
   lo=z+R.uniform(.56,1.032)*min(1,h*.483)
   f.m.lathe(point,[(lo,.144),(lo+.017,.149),(lo+.218,.119),(lo+.231,.121),(lo+.237,.109),(lo+.037,.135)],'room_lightshade',15)
   f.m.cyl(point,lo-.411,lo+.034,.012,'brass',8)
   f.m.cyl(point,lo-.438,lo-.408,.111,'brass',10)
   f.m.ball((*point,lo+.025),.038,'pearl',9,5)
  elif R.random()<.46:
   x=R.uniform(l+.176,r-.157)
   f.block(x-.063,x+.061,z+.051,top-.046,d+.018,d+.134,dark,.721)
   for hh in seq(z+.176,top-.263,4):f.block(l+.051,x,hh,hh+.071,d+.011,d+.168,'oak',.555)
def pane(f,l,r,z,h,R,ma,panes=1,opened=.0):
 d=-.142;mid=z+.499*h
 thick=.049;w=r-l
 f.windowframe((l+r)*.5,z,w,h,.065,-.289,-.095,'casing',.749)
 f.windowframe((l+r)*.5,z+.018,w-.018,h-.028,.038,-.129,-.059,ma,.816)
 a=l+.054;b=r-.054
 for i,(lo,top,front) in enumerate([(z+.057+opened,mid+.021+opened,d-.047),(mid-.017,z+h-.043,d+.017)]):
  f.windowframe((l+r)/2,lo,w-.097,top-lo,thick,front-.047,front+.013,ma,R.uniform(.799,1.086),.09)
  # Glazing bars cut into smaller panes, each slightly out of plumb.
  splits=[lo+.026,top-.025]if panes<3 else[lo+.026,(lo+top)*.5,top-.025]
  for j in range(panes):
   x0=a+(b-a)*j/panes;x1=a+(b-a)*(j+1)/panes
   if j>0:f.block(x0-.014,x0+.014,lo+.018,top-.021,front-.031,front+.012,ma,.844)
   for p,q in zip(splits,splits[1:]):
    skew=R.uniform(-.012,.012);sag=R.uniform(-.009,.011)
    corners=[f.pos(x,front-.021+skew*(x-x0)+sag*(y-p),y)for x,y in rect(x0+.009,p,x1-.009,q)]
    f.m.face(corners,'room_pane',R.uniform(.715,1.141),R.uniform(.012,.171))
  for y in splits[1:-1]:f.block(a,b,y-.012,y+.012,front-.034,front+.012,ma,.969)
  f.block(a+.021,b-.026,lo+.012,lo+.031,front-.001,front+.023,'putty',.922)
 f.block(l+.028,r-.031,mid-.035,mid+.025,d-.047,d+.057,ma,.928)
 f.block(l+.035,r-.032,z+.025+opened,z+.087+opened,d-.084,d+.011,ma,.956)
 u=(l+r)*.5
 f.block(u-.045,u+.045,mid+.012,mid+.033,-.129,-.087,'brass',.531)
 f.rod((u-.032,-.092,mid+.037),(u+.044,-.096,mid+.042),.007,'brass',6,.741)
 for x in (a+.102,b-.101):
  f.block(x-.021,x+.021,z+.074+opened,z+.096+opened,d-.017,d+.022,'brass',.438)
  f.rod((x-.019,d+.022,z+.089+opened),(x+.019,d+.023,z+.089+opened),.006,'brass',7,.666)
def window(f,v,styles=None,lit=(),opened=None):
 w=v.w;z=v.z;x=v.x
 h=v.h;g=v.group
 R=rng('unoccupied',f.a,x,z)
 a=x-w/2;b=x+w/2
 bar=.153 if w>=1.652 else .117
 for j in range(g):
  l=a+j*(w+bar)/g;r=a+(j+1)*(w+bar)/g-bar
  if j:
   f.block(l-bar,l,z-.065,z+h+.041,-.333,.076,'set_edge',.919,.131)
   f.block(l-bar+.018,l-.018,z+.038,z+h-.066,.031,.121,'set_edge',.926,.226)
  style=R.choice(['open','part','plain','half','shade','plain','blinds','part'])if styles is None else styles[j%len(styles)]
  chamber(f,l,r,z,z+h,R,style,j in lit)
  pane(f,l,r,z,h,R,v.paint,v.panes,(opened or {}).get(j,.0))
