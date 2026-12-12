"""Built accessories with individual local pivots in each armature."""
from walkers_model import *
rod='walker_buckle'
rubber='walker_hide_black'
def umbrella(a):
 b='umbrella';cfg=a.cfg;grip,crown=a.bone(b)
 ma='walker_silk_'+cfg['canopy']
 L=dot(D(crown,grip),unit(D(crown,grip)))
 f=frame(grip,crown);R=cfg['radius']/a.size;g=8 if R<.63 else 10
 # The cloth cuts back between each pair of spoke tips. Each sector rests
 # on the radial steel rib, with a small amount of slack down the middle.
 def rip(u,j):
  t=tau*j/(4*g)
  d=sin(pi*j/4)**2
  r=R*u*(1-d*u**3*(.087 if g==8 else .063))
  y=L-R*(.118*u+.245*u*u+.177*u**4)-.005*d*u+.019*d*u**4
  return f(r*cos(t),r*sin(t),y)
 rings=[[rip(u,j)for j in range(4*g)]for u in [.017,.205,.411,.595,.764,.902,1]]
 a.loft(rings,ma,b,1,.31,cap=False,reverse=True)
 a.pipe(rings[-1],.0036,ma,b,4,.587,.34,True)
 a.rod(f(0,0,-.087),f(0,0,L+.049),.0051,rod,b,7,.963)
 a.rod(f(0,0,L-.068),f(0,0,L+.027),.011,rubber,b,8)
 a.ball(f(0,0,L+.009),.019,rubber,b,9,4,.661,.011)
 a.rod(f(0,0,.368),f(0,0,.429),.014,rubber,b,8)
 for j in range(0,4*g,4):
  a.pipe([v[j]for v in rings],.00292,rubber,b,4,.731,.251)
  a.rod(f(0,0,.417),rings[2][j],.0022,rod,b,4,.802)
  a.ball(rings[-1][j],.0065,rubber,b,5,3,.814)
 a.rod(f(),f(0,0,-.109),.0133,rubber,b,8)
 a.pipe([f(0,.04+.04*cos(t),-.109+.04*sin(t)) for t in seq(pi,2*pi,7)],.011,rubber,b,7)
def case(a):
 b='case';p,wheel=a.bone(b)
 h=dot(D(p,wheel),unit(D(p,wheel)))
 at=frame(wheel,p)
 ma='walker_cloth_'+a.cfg['case']
 a.casket(at,0,0,.323,.17,.122,.31,.042,ma,b,.79,.151)
 a.casket(at,0,-.116,.246,.143,.034,.184,.021,ma,b,1,.164)
 for s in [-1,1]:
  a.rod(at(.061*s,.02,.398),at(.061*s,.02,h),.0092,rod,b,7)
  a.rod(at(.061*s,.02,.54),at(.061*s,.02,.64),.0123,rubber,b,6)
  # Wheel axles lie across the direction of travel.
  a.rod(at(.133*s,.069,.01),at(.158*s,.069,.01),.046,rubber,b,11)
  a.rod(at(.132*s,.069,.01),at(.161*s,.069,.01),.021,rod,b,8)
 a.rod(at(-.067,.02,h),at(.067,.02,h),.0131,rubber,b,8)
 for d in (.017,.035):
  a.pipe([at(x,d,z+.32)for x,z in rounded(.173,.309,.042,3)],.0043,rubber,b,4,.773,.188,True)
def tote(a):
 b='tote';p,base=a.bone(b)
 y=unit(D(p,base));r=unit(perp((1,0,0),y));f=cross(y,r);at=coord(base,r,f,y)
 ma='walker_cloth_'+a.cfg['bag']
 rings=[]
 for z,x,d in [(0,.051,.148),(.023,.064,.162),(.259,.061,.181),(.317,.058,.174),
               (.316,.055,.171),(.026,.049,.159)]:
  rings.append([at(wx,wy,z)for wx,wy in rounded(x,d,.013,1)])
 a.loft(rings,ma,b,.887,.083,smooth=False)
 a.pipe(rings[3],.0024,ma,b,4,.582,.078,True)
 for sign in [-1,1]:
  a.pipe([at(.049*sign*abs(t),.086*t,.299+.211*(1-t*t)) for t in seq(-1,1,8)],.0048,
         'walker_cloth_taupe',b,5,.985)
 a.rod(at(-.049,0,.306),at(-.048,0,.302),.003,rubber,b,5)
def pack(a):
 b='chest';waist,neck=a.bone(b)
 frame0=frame(neck,V(neck,V((0,0,1),D(neck,waist))))
 ma='walker_cloth_'+a.cfg['pack']
 def at(x=0,y=0,z=0):return frame0(x,y-.229,z-.295)
 rings=[]
 for z,x,y in [(-.226,.107,.061),(-.207,.154,.102),(-.178,.164,.107),
               (-.04,.165,.109),(.082,.161,.105),(.154,.147,.094),
               (.203,.123,.083),(.224,.081,.058)]:
  rings.append([at(u,v,z) for u,v in rounded(x,y,.053,3)])
 a.loft(rings,ma,b,.765,.195)
 a.casket(at,0,-.077,-.076,.141,.059,.115,.041,ma,b,.841,.188)
 a.pipe([at(.133*cos(t),-.134,-.031+.018*sin(t))for t in seq(0,pi,9)],.004,
        rubber,b,5,.924,.184)
 a.rod(at(.051,-.135,-.012),at(.042,-.139,-.064),.0057,rod,b,5,.752)
 a.casket(at,0,-.104,.123,.024,.0048,.017,.004,'walker_hide_tobacco',b,.78,.194)
 a.pipe([at(x,-.062,z)for x,z in rounded(.143,.205,.072,3)],.004,rubber,b,4,.824,.226,True)
 a.pipe([at(.051*cos(t),-.01,.211+.063*sin(t))for t in seq(0,pi,6)],.009,rubber,b,6)
 for side in [-1,1]:
  # A flattened strap arcing over the shoulder.
  path=[(.071,.069,.164),(.129,.177,.236),(.152,.23,.249),
        (.15,.301,.219),(.136,.342,.126),(.128,.373,.037),
        (.151,.348,-.061),(.191,.281,-.125),(.189,.119,-.142),(.151,.051,-.141)]
  pts=[at(x*side*a.w,y,z)for x,y,z in path]
  a.tube([(p,.022,.01)for p in pts],ma,b,7,.872,.192,.073)
  a.rod(pts[4],pts[5],.0152,rubber,b,6,.77)
  a.pipe([at(.125*side,.111,.159),at(.147*side,.018,.127),at(.138*side,-.084,.097)],.011,
         ma,b,5,.893)
def mobile(a):
 b='hand.R';p=a.bone(b)[1]
 l=a.bone('hand.L')[1];mid=blend(p,l,.5)
 at=coord(mid,(1,0,0),(0,.784,.621),(0,-.621,.784))
 a.casket(at,0,.014,.005,.041,.008,.076,.0075,rubber,b,.765,.209)
 a.casket(at,0,.006,.008,.035,.001,.066,.002,'walker_screen',b,.716,.282)
def cup(a,b):
 wrist,end=a.bone(b)
 p=blend(wrist,end,.684)
 s=1 if b.endswith('R')else -1
 at=coord(V(p,(-s*.047,.004,.023)),(1,0,0),(0,1,0),(0,0,1))
 a.profile(at,[(0,0,-.072,.03,.03),(0,0,.057,.044,.044),(0,0,.061,.045,.045)],
           'walker_cloth_linen',b,11,.996)
 a.profile(at,[(0,0,.061,.046,.046),(0,0,.068,.046,.046),(0,0,.074,.043,.043)],
           rubber,b,11,.918)
 a.profile(at,[(0,0,-.037,.035,.035),(0,0,.009,.041,.041)],
           'walker_cloth_camel',b,11,.945)
def outfit(a):
 if 'umbrella'in a.b:umbrella(a)
 if 'case'in a.b:case(a)
 if 'tote'in a.b:tote(a)
 if 'pack'in a.cfg:pack(a)
 if a.cfg['R']=='reader':mobile(a)
 for side in ['R','L']:
  if a.cfg[side]=='cup':cup(a,'hand.'+side)
