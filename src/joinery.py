"""Working-depth reveals, stone margins, double-hung sashes, shutters and rain gear."""
from craft import *
from stone import mould,tooth,voussoirs,carved_roundel
from dataclasses import dataclass
@dataclass
class Light:
 x:float
 z:float
 w:float
 h:float
 panes:int=1
 group:int=1
 paint:str='sash'
 style:str='tab'
 rise:float=0.
 trim:str='dress'
 shade:float=1.
 lit:float=.035
 def poly(self):
  a=self.x-self.w*.5;b=a+self.w
  if self.rise>0:return Polygon(arcwindow(self.x,self.z,self.w,self.z+self.h-self.rise,self.rise))
  return box(a,self.z,b,self.z+self.h)
def margins(f,v,detail=1):
 x,z,w,h=v.x,v.z,v.w,v.h
 a=x-w/2;b=x+w/2;top=z+h-v.rise
 style=v.style;ma=v.trim;T=v.shade
 R=rng('chisel',f.a,x,z);step=R.uniform(.315,.44)
 if style in ('bare','wood'):return
 thick=.17 if style in ('slim','slab') else .255
 front=.032 if style=='tab' else .068
 if style in ('classic','gibbs'):thick=.31;front=.115
 if detail<0:
  f.windowframe(x,z-.155,w+.34,h+.34,.18,-.12,.026,ma,T)
  return
 for side,l in [(-1,a),(1,b)]:
  count=max(2,round((top-z)/step)) if detail>0 and style not in ('slab','slim') else 1
  for j in range(count):
   wid=thick
   if style in ('tab','gibbs','baronial') and j%2==0:wid+=.184 if style!='gibbs' else .145
   lo=z+(top-z)*j/count;hi=z+(top-z)*(j+1)/count
   d=front+.064 if style=='gibbs' and j%2==0 else front
   q=l+side*wid
   f.block(min(q,l)-.003,max(q,l)+.003,lo+.002,hi-.002,-.21,d,ma,T*R.uniform(.76,1.13),R.uniform(.04,.225))
  if detail and style in ('baronial','classic','gibbs','roll'):
   f.block(min(l,l+.086*side),max(l,l+.086*side),z,top,-.18,front+.036,ma,T,.095)
   f.rod((l+.048*side,front+.036,z+.038),(l+.048*side,front+.036,top-.03),.034,ma,8,T,.09)
  elif detail:
   f.rod((l,front-.018,z),(l,front-.018,top),.023,ma,6,T,.135)
 if v.rise:
  n=13 if w<2.6 else 17
  inner=arc(x,top,w*.5,n,rz=v.rise)
  outer=arc(x,top,w*.5+thick,n,rz=v.rise+thick)
  voussoirs(f,inner,outer,ma,front,-.19,T,.09)
  if detail:f.tube(arc(x,top,w*.5+.028,26,rz=v.rise+.028),front+.01,.036,ma,8,T,.16)
 else:
  f.block(a-thick-.012,b+thick+.012,top,top+min(thick*1.07,.31),-.165,front+.004,ma,T*R.uniform(.85,1.14),.11)
  if detail and style in ('classic','roll','baronial','gibbs'):
   f.block(a-.086,b+.086,top,top+.086,-.17,front+.036,ma,T,.095)
   f.rod((a+.012,front+.033,top+.041),(b-.012,front+.033,top+.041),.033,ma,9,T,.116)
  if style in ('classic','gibbs'):
   mould(f,a-thick-.06,b+thick+.06,top+.275,.75,ma,front-.033,'string',T,.138)
   if style=='gibbs':
    f.extrusion([(x-.132,top-.04),(x+.132,top-.04),(x+.216,top+.417),(x-.216,top+.417)],front-.08,front+.121,ma,T*.92,.102)
 if detail:mould(f,a-thick-.015,b+thick+.015,z-.028,.79,ma,.012,'ledge',T,.18)
 else:f.block(a-.21,b+.21,z-.138,z,-.19,.167,ma,T,.16)
def shadowbox(f,l,r,z,top,R,lit,detail,d):
 # Real recess: casing, soffit, dark room, curtains that sit behind the glass.
 back=d-R.uniform(.42,.81) if detail else d-.134
 mat=R.choice(['warmroom','linenroom','lamplit']) if lit else R.choice(['blackroom','room','room','room','shadowblue','blindroom'])
 f.block(l-.044,r+.044,z-.022,top+.026,back-.035,back,mat,R.uniform(.6,1.23))
 if not detail:return
 for u in [l,r]:
  f.block(u-.02,u+.023,z,top,back,d,'blackroom',.55)
 for v in [z,top]:f.block(l,r,v-.021,v+.022,back,d,'room',.6)
 k=R.random()
 if k<.29:
  low=R.uniform(.02,.82)
  z2=top-(top-z)*low
  f.block(l,r,z2,top,d-.136,d-.109,R.choice(['shade','canvas','blindroom']),R.uniform(.52,1))
  f.block(l,r,z2,z2+.025,d-.12,d-.093,'rail')
 elif k<.82:
  for u,sgn in [(l,1),(r,-1)]:
   wid=R.uniform(.114,.44)*(r-l)
   pts=[(u+sgn*wid*i/9,d-.17-.047*cos(i*1.94))for i in range(10)]
   ma=R.choice(['shade','muslin','canvas']) if not lit else 'curtainlit'
   for j in range(9):
    a,b=pts[j:j+2]
    f.m.face([f.pos(*a,z),f.pos(*b,z),f.pos(*b,top),f.pos(*a,top)],ma,R.uniform(.68,1.12))
def casement(f,l,r,z,top,paint,panes,R,lit=False,detail=1,glass='window',d=-.164):
 th=.055 if detail else .058;w=r-l;mid=(z+top)*.5
 if detail>0:
  shadowbox(f,l,r,z,top,R,lit,detail,d-.094)
  f.windowframe((l+r)*.5,z,w,top-z,.057,d-.088,d+.042,'casing',.78)
  a=l+.046;b=r-.046
  for low,high,depth in [(z+.039,mid+.016,d),(mid-.026,top-.039,d+.049)]:
   f.windowframe((l+r)*.5,low,b-a,high-low,th,depth-.053,depth,paint,R.uniform(.76,1.04),.1)
   # Minute departures from plumb scatter highlights on old glass
   slope=R.uniform(-.005,.005)
   pts=[f.pos(i,depth-.034+slope*(i-a),j) for i,j in rect(a+.016,low+.019,b-.019,high-.022)]
   f.m.face(pts,glass,R.uniform(.68,1.15))
   if panes>=2:
    for u in seq(a,b,panes)[1:-1]:f.block(u-.012,u+.012,low,high,depth-.04,depth-.008,paint,.85)
   if panes>=3:
    for v in seq(low,high,2 if panes<4 else 3)[1:-1]:f.block(a,b,v-.011,v+.011,depth-.04,depth-.005,paint,.88)
  f.block(l,r,mid-.027,mid+.036,d-.017,d+.067,paint)
  f.block(l-.025,r+.025,z-.01,z+.056,d-.04,d+.081,paint)
  if detail>1:f.block((a+b)/2-.04,(a+b)/2+.04,mid+.015,mid+.036,d+.046,d+.088,'brass')
 elif detail==0:
  f.panel(l,r,z,top,d,'warmglass' if lit else 'glass',R.uniform(.55,1.24))
  f.windowframe((l+r)*.5,z,w,top-z,th,d-.042,d+.059,paint)
  f.block(l,r,mid-.037,mid+.037,d-.024,d+.048,paint)
  for u in seq(l,r,panes)[1:-1]:f.block(u-.013,u+.013,z,top,d-.02,d+.034,paint)
  if panes>=3:
   for y in [(mid+top)/2,(mid+z)/2]:f.block(l,r,y-.012,y+.012,d-.028,d+.026,paint)
 else:
  # Secondary wings retain a deep bay and lower-detail inward glazing.
  f.panel(l,r,z,top,d,'warmglass' if lit else 'glass',R.uniform(.62,1.27))
  for a,b,u,v in [(l,l+.052,z,top),(r-.052,r,z,top),(l,r,mid-.028,mid+.028),(l,r,z,z+.053),(l,r,top-.053,top)]:f.panel(a,b,u,v,d+.02,paint)
def sash(f,v,detail=1,trim=True):
 x,z,w,top=v.x,v.z,v.w,v.z+v.h-v.rise
 if trim:margins(f,v,detail)
 R=rng('sashes',f.a,x,z);lit=R.random()<v.lit
 a=x-w/2;b=x+w/2
 if v.rise:
  f.face(arcwindow(x,top-.048,w,top,v.rise),-.162,'warmglass' if lit else 'glass')
  f.tube(arc(x,top,w/2-.025,16,rz=max(.02,v.rise-.021)),-.119,.036,v.paint,6)
  if detail>=1:
   for j in range(1,6):
    u=x+cos(j*pi/6)*w/2;h=top+sin(j*pi/6)*v.rise
    f.rod((x,-.138,top),(u,-.138,h),.014,v.paint,6)
 mull=.172 if v.w>1.5 else .117
 for j in range(v.group):
  l=a+j*(w+mull)/v.group;r=a+(j+1)*(w+mull)/v.group-mull
  if j:
   f.block(l-mull,l,z,top,-.23,.056,v.trim,.92,.166)
   if detail>=1:f.rod((l-mull/2,.047,z),(l-mull/2,.047,top),.047,v.trim,9,.93,.127)
  casement(f,l,r,z,top,v.paint,v.panes,R,lit,detail)
def oculus(f,x,z,r,ma='dress',paint='sash',glass='glass',detail=True,bars=(-.45,0.,.45)):
 f.rod((x,-.267,z),(x,-.159,z),r,glass,32)
 voussoirs(f,ngon(x,z,r,16)+[(x+r,z)],ngon(x,z,r+.24,16)+[(x+r+.24,z)],ma,.093,-.21,1.02,.02)
 for v,d,th,mat in [(r+.235,.096,.047,ma),(r+.056,.105,.056,ma),(r-.024,-.132,.037,paint)]:f.tube(ngon(x,z,v,32),d,th,mat,8,closed=True)
 for i in bars:
  h=r*sqrt(1-i*i)
  f.rod((x-h,-.133,z+i*r),(x+h,-.133,z+i*r),.016,paint,6)
  f.rod((x+i*r,-.133,z-h),(x+i*r,-.133,z+h),.016,paint,6)
 if detail:
  for a in [0,pi/2,pi,pi*1.5]:
   u=x+(r+.177)*cos(a);v=z+(r+.177)*sin(a)
   f.block(u-.139,u+.139,v-.14,v+.14,-.02,.163,ma)
   carved_roundel(f,u,.173,v,.119)
def castpipe(f,x,z,h,d=.125,r=.061,ma='iron',bend=0,detail=1):
 low=z+.22
 if h-low<.3:return
 if bend and h-low>.8:
  pts=[f.pos(x,d,low),f.pos(x,d,h-.58),f.pos(x+bend*.07,d,h-.51),f.pos(x+bend*.93,d,h-.25),f.pos(x+bend,d,h-.18),f.pos(x+bend,d,h)]
 else:pts=[f.pos(x,d,low),f.pos(x,d,h)]
 f.m.pipe(pts,r,ma,10 if detail else 6)
 for j in seq(low+.07,h-.64,max(1,round((h-z)*.42))) if detail else [low]:
  f.m.lathe(f.at(x,d),[(j-.048,r*1.07),(j-.024,r*1.22),(j+.034,r*1.22),(j+.051,r*1.095)],ma,9)
  f.block(x-.133,x+.133,j-.03,j+.022,.01,d+.016,ma)
  if detail>1:
   for sign in [-1,1]:f.m.ball(f.pos(x+sign*.11,d+.019,j),.012,'rust',6,4)
 if detail:
  f.m.pipe([f.pos(x,d,low+.04),f.pos(x,d,z+.163),f.pos(x,d+.103,z+.067),f.pos(x,d+.144,z+.056)],r,ma,10)
  f.rod((x,d+.142,z+.056),(x,d+.15,z+.056),r*.8,'void',10)
def gutter(f,z,l=0,r=None,d=.18):
 if r is None:r=f.L
 f.rod((l,d,z),(r,d,z),.094,'iron',12)
 for i in seq(l+.16,r-.16,max(1,int((r-l)/1.3))):
  f.rod((i-.018,d,z),(i+.018,d,z),.108,'rail',9)
def door(f,x,z,w,h,ma='door',leaves=1,head=.48,trim='dress',step=.145,detail=1):
 a=x-w*.5;b=x+w*.5;v=z+h-head;back=-.136
 f.block(a-.044,b+.044,z-.035,z+h,-.36,-.226,'void')
 if trim:
  f.windowframe(x,z-.18,w+.42,h+.55,.217,-.22,.062,trim,1,.125)
  mould(f,a-.33,b+.33,z+h+.25,.82,trim,.031,'string')
 f.windowframe(x,z,w,h,.074,-.246,-.106,ma)
 if head:
  f.panel(a+.052,b-.052,v,z+h-.05,-.172,'glass')
  f.block(a,b,v-.065,v+.061,-.22,-.082,ma)
  for t in seq(a+.066,b-.066,max(2,int(w/.25)))[1:-1]:f.block(t-.012,t+.012,v,z+h-.062,-.18,-.14,ma)
 for j in range(leaves):
  l=a+.065+(w-.13)*j/leaves;r=l+(w-.13)/leaves-.007
  f.block(l,r,z,v,-.246,back,ma)
  for i in range(2 if r-l>.89 else 1):
   s=2 if r-l>.89 else 1
   c=(l+(r-l)*(i+.5)/s)
   for u,k in [(.075,.38),(.472,.934)]:
    f.windowframe(c,z+(v-z)*u,(r-l)/s-.125,(v-z)*(k-u),.037,back-.003,back+.031,ma,.86)
    if detail:f.windowframe(c,z+(v-z)*u+.05,(r-l)/s-.228,(v-z)*(k-u)-.1,.016,back,back+.014,ma,.7)
  if not j:f.block(l+.14,min(r-.068,l+.43),z+.785,z+.842,back,back+.048,'brass')
  f.m.ball(f.pos(r-.068 if j==0 else l+.068,back+.077,z+1.051),.049,'brass',10,6)
 if step:
  f.block(a-.14,b+.14,z-step-.11,z,-.25,.26,'kerb',.86,.16)
  f.block(a-.20,b+.20,z-step-.28,z-step,-.24,.54,'kerb',.94,.18)
def streetname(f,x,z,s,width=1.68,d=.12):
 f.block(x-width*.5,x+width*.5,z-.108,z+.108,d-.11,d,'iron')
 f.block(x-width*.5+.017,x+width*.5-.017,z-.092,z+.092,d,d+.017,'ivory')
 f.sign(s,x,d+.023,z,width-.092,.119,'ink',font='sans',extrude=.003,tracking=1.13)
 for u in (-width*.5+.034,width*.5-.034):f.rod((x+u,d,z),(x+u,d+.022,z),.012,'rail',7)
