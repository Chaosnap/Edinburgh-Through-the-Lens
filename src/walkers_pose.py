"""Small, dependency-free local gait model, shared by the mesh builder and the
optional Blender pose helper. One unit is a metre at nominal adult scale 1.74.
A cycle is two steps. No drivers, timers or playback handlers are installed.
"""
from math import sqrt,sin,cos,pi,tau
def V(a,b):return tuple(x+y for x,y in zip(a,b))
def D(a,b):return tuple(x-y for x,y in zip(a,b))
def F(a,q):return tuple(x*q for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def unit(a):return F(a,1/max(.0000001,sqrt(dot(a,a))))
def blend(a,b,t):return V(F(a,1-t),F(b,t))
def perp(a,b):return D(a,F(b,dot(a,b)))
def joint(p,q,a,b,pole):
 delta=D(q,p)
 length=max(.001,sqrt(dot(delta,delta)))
 axis=unit(delta)
 reach=(a*a-b*b+length*length)/(2*length)
 height=sqrt(max(.0,a*a-reach*reach))
 return V(V(p,F(axis,reach)),F(unit(perp(pole,axis)),height))
def plant(phase,stride):
 # Counter-translate the foot through the contact portion of the gait so it
 # stays planted while the root advances. Recover in a flexed forward arc.
 contact=.594
 t=phase%1.
 if t<contact:
  return stride*(contact*.5-t),.0,.0
 x=(t-contact)/(1.-contact)
 y=(3.-2.*x)*x*x+(1.-contact)/contact*(-x+3*x*x-2*x*x*x)
 dy=stride*(y*contact-.5*contact)
 lift=.106*sin(pi*x)**1.4
 turn=-.33*sin(pi*x)+.216*sin(pi*x*2-pi)
 return dy,max(lift,-.205*sin(turn)),turn
def skeleton(cfg,phase=None):
 # Coordinates are in the actor's frame. +Y is forward, +X is the actor's right.
 pose=cfg['pose'];walk=pose=='walking';seat=pose=='seated';lean=pose=='rail'
 turn=cfg['bias'];w=cfg['width']
 time=cfg['phase'] if phase is None else phase
 p=time%1.;stride=cfg['stride']
 first=cos(tau*p);second=cos(2*tau*p)
 swing=sin(tau*p)
 motion=sin(tau*time)-sin(tau*cfg['phase'])
 if seat:
  pelvis=(.0,-.023,cfg['seat']+.092)
 elif walk:
  pelvis=(.021*swing,.0,.909-.021*second)
 elif lean:
  pelvis=(.018*turn,.063,.904)
 else:
  pelvis=(.037*turn,.017,.931)
 pitch=cfg.get('pitch',.0)
 dy=.169 if lean else (.078 if seat else .016)
 forward=dy+pitch + ((.021+.008*second) if walk else .0)
 shift=.021*turn if not walk else -.014*swing
 waist=V(pelvis,(shift*.38,.271*forward,.189))
 neck=V(pelvis,(shift,forward,.554-forward*forward*.92+.004*motion))
 tilt=cfg.get('nod',.11)+(.034*motion if walk else .016*motion)
 yaw=cfg.get('turn',0)+(.054*motion if not walk else -.05*first)
 head=V(neck,(-sin(yaw)*sin(tilt)*.252,cos(yaw)*sin(tilt)*.252,.252*cos(tilt)))
 bones={'hips':('',pelvis,waist),'chest':('hips',waist,neck),'head':('chest',neck,head)}
 for s,side in [(1,'R'),(-1,'L')]:
  name=lambda k:k+'.'+side
  # Small counter-rotation of the pelvic and shoulder lines.
  hip=V(pelvis,(s*.091*w,s*(.028*first if walk else .008*turn),.0))
  foot_angle=0.
  if walk:
   y,raise_foot,foot_angle=plant(p if s==1 else p+.5,stride)
   x=s*(.085+.012*cos(tau*p))+.011*turn
  elif seat:
   x=s*(.131+.008*turn)
   y=.285+s*turn*.027
   raise_foot=.047/cfg['scale']
  elif lean:
   x=s*.137;y=.041+s*.073*turn;raise_foot=0
  else:
   x=s*(.122+.021*turn);y=s*.13*turn-.014;raise_foot=0.
  floor=x*cfg['sx']+y*cfg['sy']
  ankle=(x,y,.088+floor+raise_foot)
  toe=V(ankle,(s*.023,.199*cos(foot_angle),-.048+.199*sin(foot_angle)))
  if seat:knee=(s*.132*w,.369,pelvis[2]-.031+turn*s*.013)
  else:knee=joint(hip,ankle,.439,.416,(s*.138,1.,.0))
  bones[name('thigh')]=('hips',hip,knee)
  bones[name('calf')]=(name('thigh'),knee,ankle)
  bones[name('boot')]=(name('calf'),ankle,toe)
  shoulder=V(neck,(s*.171*w,s*(-.038*first if walk else .021*turn)-.014,-.102+s*.014*turn))
  mode=cfg['R' if s==1 else 'L']
  fold=(s*.429,-.92,-.362)
  if mode=='umbrella':
   wrist=V(pelvis,(s*.201*w,.221+.036*forward,.256+.017*motion))
   hand=(s*-.032,.071,.066)
   fold=(s*.358,-.704,-.693)
  elif mode=='rail':
   wrist=(s*.171*w,.661+.011*s,1.46/cfg['scale']+.056)
   hand=(-s*.028,.125,-.031)
   fold=(s*.681,-.137,-.87)
  elif mode=='pocket':
   wrist=V(pelvis,(s*.157*w,.114+forward*.267,.086))
   hand=(-s*.042,-.045,-.097)
  elif mode=='reader':
   wrist=V(pelvis,(s*.071,.27+forward,.257+.037*s))
   hand=(-s*.044,.059,.085)
  elif mode=='elbow':
   wrist=V(pelvis,(s*.176,.27+forward,.187+.019*turn))
   hand=(-s*.063,.127,.012)
  elif mode=='cup':
   wrist=V(pelvis,(s*.106,.278+forward*.68,.372))
   hand=(-s*.031,.084,.058)
  elif mode=='lap':
   wrist=V(pelvis,(s*.142,.155,.083))
   hand=(-s*.019,.123,-.032)
  elif mode=='tote':
   wrist=V(shoulder,(s*.114,.047-(.071*s*first if walk else .066*s*turn),-.537))
   hand=(-s*.014,.036,-.101)
  elif mode=='luggage':
   wrist=V(shoulder,(s*.151,-.224,-.462))
   hand=(-s*.011,.041,-.092)
  elif mode=='collar':
   wrist=V(neck,(s*.136,.143,-.213))
   hand=(-s*.062,.033,.103)
   fold=(s*.634,.147,-.789)
  else:
   reach=(-.207*first*s+.048) if walk else -.037*turn*s+.025
   drop=-sqrt(.537*.537-reach*reach)
   wrist=V(shoulder,(s*.069*w,reach,drop))
   hand=(-s*.016,.034+.624*reach,-.124+.122*abs(reach))
  elbow=joint(shoulder,wrist,.296,.261,fold)
  if mode=='rail':elbow=(s*.284,.459,1.466/cfg['scale']+.05)
  end=V(wrist,hand)
  bones[name('arm')]=('chest',shoulder,elbow)
  bones[name('forearm')]=(name('arm'),elbow,wrist)
  bones[name('hand')]=(name('forearm'),wrist,end)
  palm=blend(wrist,end,.579)
  if mode=='umbrella':
   axis=unit((-s*.112+.047*turn+.031*motion,-.163+.046*turn+.03*motion,.967))
   bones['umbrella']=(name('hand'),palm,V(palm,F(axis,.862)))
  elif mode=='tote':
   bones['tote']=(name('hand'),palm,V(palm,(s*.048,-.091*s*first if walk else .014,-.508)))
  elif mode=='luggage':
   bones['case']=(name('hand'),palm,(s*.413,-.677,.0856+.413*s*cfg['sx']-.677*cfg['sy']))
 return bones
