"""Low-resolution drape built around each posed skeleton.

Horizontal seams, shoulder panels, cuffs and welted outsoles are geometry.
Fold phase changes at each ring to avoid the look of turned wooden clothing.
"""
from walkers_model import *
from math import atan2

def footwear(a,side,s):
 leg='calf.'+side;b='boot.'+side
 ankle,toe=a.bone(b)
 direct=unit(V(D(toe,ankle),(0,0,.048)))
 right=unit(perp((1,0,0),direct));up=cross(right,direct)
 origin=coord(ankle,right,direct,up)
 # A contact foot follows the tangent of the block it stands on.
 sx=a.cfg['sx'];sy=a.cfg['sy']
 def shoe(x,y,z):
  return origin(s*x,y,z+(s*x*right[0]+y*direct[0])*sx+(s*x*right[1]+y*direct[1])*sy)
 # Medial arch carved away on the inside, asymmetrically rounded toe.
 outsole=[(-.048,-.068),(-.023,-.083),(.023,-.083),(.049,-.061),(.054,0),
          (.061,.099),(.05,.162),(.033,.187),(-.013,.202),(-.049,.193),
          (-.061,.164),(-.061,.082),(-.048,.02)]
 for levels,ma,t in [
  ([(-.089,.921),(-.085,.991),(-.061,1.0),(-.057,.963)],'walker_hide_black',.655),
  ([(-.061,.954),(-.05,.951),(-.019,.892),(.017,.674),(.046,.471),(.057,.394)],
   a.boot,a.tint)]:
  rings=[]
  for k,(z,f) in enumerate(levels):
   ring=[]
   for x,y in outsole:
    # The heel and front of the sole are lifted just clear of the stone.
    rock=.009*max(0,(y-.132)/.07)**1.45+.005*max(0,(-y-.052)/.032)**1.5
    q=max(0,min(1,(z+.019)/.069))
    v=(1-q)*((y-.054)*f+.054)+q*(y-.054)*.341
    ring.append(shoe(x*f*(1+.55*q),v,z+rock-.025*max(0,y/.2)*max(0,1-abs(z+.002)/.036)))
   rings.append(ring)
  a.loft(rings,ma,b,t,.144,reverse=s<0)
 # The sole welt catches a short strip of sky above the dark rubber.
 a.pipe([shoe(.982*x,.982*y,-.054) for x,y in outsole],.0032,
        'walker_hide_tobacco' if a.cfg['boot']=='tobacco'else 'walker_hide_black',
        b,5,1.339,.18,True)
 # A short run of lace glints in the rain.
 for i in range(3):
  y=.069+i*.012;z=.023-i*.009
  a.rod(shoe(-.027,y,z),shoe(.027,y+.004,z-.002),.0032,a.boot,b,4,1.353)

def trousers(a,side,s):
 top='thigh.'+side;bot='calf.'+side
 hip,knee=a.bone(top);ankle=a.bone(bot)[1]
 # A single sweep avoids an exposed joint even on the seated poses.
 w=a.w**.75
 p=lambda t:blend(hip,knee,t)
 q=lambda t:blend(knee,ankle,t)
 sections=[(p(-.126),.079*w,.084,.42),(p(.041),.098*w,.109,.44),
      (p(.284),.096*w,.105,.634),(p(.441),.091*w,.096,1.28),
      (p(.698),.076*w,.088,1.03),(p(.814),.071*w,.079,1.1),
      (p(.917),.071*w,.077,.72),(knee,.068*w,.078,.979),
      (q(.095),.067*w,.067,1.09),(q(.198),.063*w,.074,.906),
      (q(.382),.062*w,.077,.75),(q(.625),.054*w,.064,.821),
      (q(.764),.057*w,.069,1.46),(q(.82),.05*w,.056,1.012),
      (q(.911),.063*w,.068,1.26),(q(.952),.062*w,.069,.407)]
 bones=[(top,'hips',.62),(top,'hips',.392),top,top,top,(top,bot,.09),(top,bot,.219),(top,bot,.521),
        (top,bot,.773),(top,bot,.934),bot,bot,bot,bot,bot,(bot,'boot.'+side,.143)]
 rings=a.tube(sections,a.pants,bones,12,a.tint,.088,.089)
 a.pipe(rings[-1],.0035,a.pants,bot,4,a.tint*.71,closed=True)
 for k in [4,6,10,14]:
  # Broken diagonal rolls at the knee and ankle.
  v,w0=rings[k-1],rings[k]
  t2=[blend(v[(i+2)%12],w0[(i+2)%12],.659+.316*sin(i*.952)) for i in range(5)]
  a.pipe(t2,.0029,a.pants,top if k<7 else bot,4,.721*a.tint)
 footwear(a,side,s)

def sleeve(a,side,s):
 cfg=a.cfg;ma=a.coat;w=a.w**.66
 upper='arm.'+side;lower='forearm.'+side
 shoulder,elbow=a.bone(upper);wrist=a.bone(lower)[1]
 p=lambda t:blend(shoulder,elbow,t)
 q=lambda t:blend(elbow,wrist,t)
 bulk=1.128 if cfg['shell']=='padded'else 1.
 def size(m):return w*m*bulk
 sections=[(V(p(-.154),(-s*.019,0,0)),size(.037),.044,.316),(p(-.087),size(.063),.071,.483),
        (p(.047),size(.081),.088,.553),(p(.243),size(.078),.081,.78),
        (p(.464),size(.068),.073,1.081),(p(.517),size(.072),.076,1.231),
        (p(.755),size(.063),.065,.83),(p(.801),size(.069),.074,1.147),
        (p(.937),size(.067),.072,.79),(elbow,size(.065),.067,.656),
        (q(.108),size(.068),.072,1.09),(q(.194),size(.061),.065,.77),
        (q(.382),size(.069),.073,1.27),(q(.526),size(.066),.067,1.02),
        (q(.651),size(.061),.064,.91),(q(.769),size(.063),.066,1.33),
        (q(.807),size(.055),.059,.748),(q(.891),size(.059),.061,.61),
        (q(.931),size(.051),.056,.274)]
 bones=[(upper,'chest',.81),(upper,'chest',.687),(upper,'chest',.336),
        (upper,'chest',.092),upper,upper,upper,(upper,lower,.064),(upper,lower,.238),
        (upper,lower,.473),(upper,lower,.786),(upper,lower,.944),lower,lower,lower,lower,lower,lower,lower]
 rings=a.tube(sections,ma,bones,12,a.tint,.198,.088)
 # Pressed yoke and cuff stitching use the actual deformed cross sections.
 a.pipe([rings[i][0 if s>0 else 6]for i in range(1,8)],.0028,ma,upper,4,a.tint*.673)
 a.sweep(elbow,wrist,[(.895,.051,.054,.61),(.919,.057,.056,.43),(.99,.046,.046,.23),
                      (1.01,.044,.045,.27)],
       a.knit if cfg['shell']=='padded' else ma,lower,10,a.tint*.788,.109,.03)
 if cfg['shell']=='padded':
  for i in (4,7,11,14):
   a.pipe(rings[i],.0025,ma,upper if i<9 else lower,5,a.tint*.711,closed=True)
 if cfg['shell']=='mac':
  a.sweep(elbow,wrist,[(.817,.059,.064,.69),(.869,.062,.066,.8)],ma,lower,10,a.tint*.834,.131)
 if cfg['shell']=='shell'and s<0 and cfg['style']=='hood':
  a.pipe(rings[4],.007,'walker_cloth_marl',upper,5,1.121,closed=True)
 hand(a,side,s)
def hand(a,side,s):
 mode=a.cfg[side];b='hand.'+side
 start,end=a.bone(b);at=frame(start,end)
 L=dot(D(end,start),unit(D(end,start)))
 m=a.skin
 clenched=mode in ('cup','umbrella','luggage','tote','collar')
 # Smooth fist closed around the handle, or extended fingers held together.
 if clenched:
  a.profile(at,[(0,0,-.021,.026,.032),(0,0,.034,.031,.039),
            (0,0,.065,.037,.042),(0,0,.088,.032,.031),(0,0,.096,.021,.021)],m,b,9,.848)
  a.ell(at,(-s*.022,.019,.053),.018,.021,.031,m,b,7,4,.987)
  for i in range(4):
   yy=(i-1.5)*.016
   a.rod(at(.018*s,yy,.066),at(-s*.018,yy-.003,.091-.004*(i-1)**2),.0087,m,b,6,.89)
 else:
  a.profile(at,[(0,0,-.023,.026,.032),(0,0,.018,.025,.032),(0,0,L*.53,.026,.041),
            (-s*.004,0,L*.744,.021,.038),(-s*.012,.004,L,.013,.031),
            (-s*.016,.009,L+.012,.008,.019)],m,b,9,.894)
  a.ell(at,(-s*.021,-.015,L*.516),.015,.016,.031,m,b,7,4,.923)
  if mode!='pocket':
   for i in range(4):
    yy=(i-1.5)*.0146
    a.rod(at(-.004*s,yy,.81*L),at(-.017*s,yy+.004,L+.022-.006*(i-1)**2),.0087,m,b,6,.91,r2=.0068)


def jacket(a):
 cfg=a.cfg;w=a.w;neck,top=a.bone('head');hip,waist=a.bone('hips');coat=a.coat
 shell=cfg['shell'];mac=shell=='mac';puff=shell=='padded';seat=cfg['pose']=='seated'
 lower=-.023 if seat else (-a.r.uniform(.207,.307) if mac else a.r.uniform(-.113,-.055))
 dz=neck[2]-hip[2]
 def off(y):
  return (*blend(hip,neck,max(0,min(1,y/dz)))[:2],hip[2])
 def key(y):
  if y<-.019 and cfg['pose']=='walking':return 'thigh.R','thigh.L',.5
  if y<.05:return 'hips'
  if y>.315:return 'chest'
  return 'hips','chest',(y-.05)/.265
 shoulderR,elbow=a.bone('arm.R')
 shoulderL,elbow=a.bone('arm.L')
 halfpitch=(shoulderR[1]-shoulderL[1])*.5
 drop=(shoulderR[2]-shoulderL[2])*.5
 # The hem tracks the two leading thigh surfaces, allowing a turn or an
 # asymmetric stride without inflating the whole coat into a cone.
 def drape(y,x,t,rx):
  u=max(0.,min(1.,(y+.061)/.51));turn=halfpitch*x*u
  z=drop*x*u-.026*abs(x)**2*u**3;shift=0
  if not seat and y<0:
   r=a.bone('thigh.R')[1][1]
   l=a.bone('thigh.L')[1][1]
   shift=min(.81,-y/.412)*((r+l)*.5+(r-l)*max(-1,min(1,2*x))*.5)
   shift+=.021*(-y/.254)*sin(t)
  return V(off(y),(0,shift+turn,z))
 rings=[];level=[];bones=[]
 layers=[(lower,.229,.159),(lower+.012,.232,.162),(.019,.226,.153),(.129,.198,.134),
         (.215,.194,.138),(.349,.214,.154),(.401,.226,.149),
         (.457,.218,.135),(.491,.207,.121),(.518,.154,.112),(.526,.122,.097)]
 if mac:
  layers=[(lower,.246,.168),(lower+.019,.246,.168),(.5*lower,.237,.168),(-.014,.226,.153),
        (.097,.196,.138),(.154,.181,.131),(.227,.178,.132),(.312,.194,.141),
        (.362,.209,.152),(.445,.208,.138),(.488,.201,.118),(.523,.127,.093)]
 if puff:
  layers=[(lower,.211,.144)]
  for i in range(7):
   z=lower+(.46-lower)*i/7
   u=sin(pi*(i+.5)/7)
   f=.019*(1-u)+(.013 if i>3 else 0)
   layers.extend([(z+.009,.218+f,.153+f),(z+.039,.225+f,.159+f),
                  (z+.068,.209+f,.141+f)])
  layers.extend([(.481,.207,.138),(.514,.168,.119),(.529,.101,.087)])
 n=24
 for i,(y,rx,ry) in enumerate(layers):
  ring=[];level.append(y);bones.append(key(y))
  for j in range(n):
   t=tau*j/n;ct=cos(t);st=sin(t)
   var=1+(.019 if puff else .036)*(sin(t*7-.675*i)+.56*cos(t*3+.73*i))
   base=drape(y,ct,t,rx)
   x=w*rx*ct*var
   dy=(ry*st+.009 if st>0 else ry*st)*var
   dy+=.006*(1-abs(ct)) if st>0 else -.012*(1-abs(ct))
   z=y+.004*sin(t*3-.361*i)
   if mac and i<3:z+=.017*cos(t*4+.46*i)*(.59 if i<2 else .241)
   vertex=V(base,(x,dy,z))
   if y<.068 and not seat and abs(st)>.4:
    for side in ['R','L']:
     p,q=a.bone('thigh.'+side)
     f=max(0.,min(.89,(vertex[2]-p[2])/(q[2]-p[2])))
     mid=blend(p,q,f);r=(.117-.02*f)*w
     delta=max(0.,1-((vertex[0]-mid[0])/r)**2)**.5
     if not delta:continue
     depth=delta*(.136-.026*f)*(1+max(0,abs(q[1]-p[1])-.13)*1.59)
     front=mid[1]+(depth if st>0 else -depth)
     if (front-vertex[1])*st>0:vertex=(vertex[0],front,vertex[2])
   ring.append(vertex)
  rings.append(ring)
 # Bind the moving skirt to the nearer thigh. The centre of the vent has a
 # two-leg average while the sides are eased into the seat and waist.
 draped=list(bones)
 if cfg['pose']=='walking':
  for h,z in enumerate(level):
   if z>.023:continue
   weights=[]
   for j in range(n):
    dx=cos(tau*j/n)
    if abs(dx)<.19:weights.append(bones[h]);continue
    leg='thigh.R'if dx>0 else 'thigh.L'
    wr=min(.783,max(.14,(.026-z)/.146))
    if abs(dx)<.6 and z<-.051:
     weights.append(('thigh.R','thigh.L',.5-.531*dx))
    else:weights.append(('hips',leg,wr))
   draped[h]=weights
 a.loft(rings,coat,draped,a.tint,.187)
 a.pipe(rings[0],.003,coat,draped[0],4,a.tint*.693,.192,closed=True)
 # Concealed fastener, storm flap and contrast tape.
 pts=[V(ring[n//4],(0,.0015,0))for ring in rings]
 for v0,v1,b in zip(pts,pts[1:],bones):
  a.rod(v0,v1,.0064 if mac else .0044,coat if mac else a.lining,b,5,a.tint*.716,.22)
 if mac:
  flap=[[V(v,(-.019,0,0)),V(v,(.017,0,0)),V(v,(.016,.009,0)),V(v,(-.02,.009,0))]for v in pts]
  a.loft(flap,coat,bones,a.tint*.953,.165,smooth=False)
  for i in (3,5,7,9):
   a.ball(V(pts[i],(.006,.011,0)),.009,'walker_buckle',bones[i],7,4,.628)
  h=5
  shape=[]
  for y in (.137,.174):
   shape.append([V(off(y),(.194*w*cos(t),.156*sin(t)+.007,y))for t in seq(0,tau,16)[:-1]])
  a.loft(shape,coat,key(.152),a.tint*.827,.108,cap=False)
 else:
  a.rod(V(pts[-1],(0,.006,.004)),V(pts[-1],(.007,.012,-.032)),.0048,'walker_buckle',
        'chest',5,.718)
 if puff:
  for i in (3,6,9,12,15,18):
   a.pipe(rings[i],.0028,coat,bones[i],4,a.tint*.703,closed=True)
 # Welt pockets are angled around the side seams, just above the wrists.
 for s in [-1,1]:
  pts=[V(off(y),(s*x*w,b,y))for x,b,y in [(.117,.147,.13),(.147,.139,.081),(.188,.107,.025)]]
  if cfg['R' if s==1 else 'L']=='pocket':
   pts=[V(off(y),(s*x*w,b,y))for x,b,y in [(.117,.151,.129),(.162,.139,.077),(.194,.109,.043)]]
   a.pipe(pts,.012,coat,'hips',6,a.tint*.854)
  else:a.pipe(pts,.0076,coat,'hips',5,a.tint*.65)
  if cfg['key']%2:
   a.rod(pts[0],V(pts[0],(-.003,.001,-.023)),.0032,'walker_buckle','hips',5,.667)
 # Raised weather collar seat, gathered down hood, scarf or storm zip.
 orient=coord(neck,(1,0,0),(0,1,0),(0,0,1))
 a.profile(orient,[(0,-.016,-.075,.151*w,.13),(0,-.013,-.039,.119*w,.117),
           (0,-.008,-.017,.103,.095),(0,-.018,.016,.093,.091)],
           coat,'chest',14,a.tint*.878,.22)
 if cfg['style']!='hood' and shell in ('shell','roll'):
  a.profile(orient,[(0,-.157,-.178,.057*w,.042),(0,-.151,-.126,.119*w,.067),
     (0,-.137,-.074,.148*w,.072),(0,-.129,-.051,.154*w,.078),
     (0,-.126,-.038,.143*w,.064),(0,-.091,-.002,.101,.085)],coat,'chest',12,a.tint*.931,.22)
 if 'scarf'in cfg:
  knit='walker_knit_'+cfg['scarf']
  a.profile(orient,[(0,.013,-.066,.115,.121),(-.006,.011,-.029,.129,.123),
      (.002,.012,-.013,.131,.131),(0,.011,.006,.124,.122),(.004,.009,.026,.107,.1)],knit,
      'chest',13,1,.087)
  tail=[orient(x,y,z) for x,y,z in [(-.03,.121,-.038),(-.064,.136,-.069),
      (-.073,.127,-.156),(-.087,.125,-.217),(-.105,.093,-.344)]]
  a.tube([(v,.047,.014)for v in tail],knit,'chest',8,.815,.09,.115)
def dress(a):
 # Seat visible from below draped hems.
 hip,waist=a.bone('hips')
 at=coord(hip,(1,0,0),(0,1,0),(0,0,1))
 a.profile(at,[(0,-.012,-.083,.127*a.w,.089),(0,-.01,-.042,.178*a.w,.12),
               (0,0,.021,.183*a.w,.133),(0,0,.084,.165*a.w,.111)],a.pants,'hips',12,a.tint)
 for side,s in [('R',1),('L',-1)]:trousers(a,side,s)
 jacket(a)
 for side,s in [('R',1),('L',-1)]:sleeve(a,side,s)
