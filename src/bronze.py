"""Small courtyard bronze after John Steell, LB27855. A draped attendant and a rearing horse.
The volumes are swept through anatomical stations and then picked out with folds and strands.
"""
from craft import *
from stone import mould
from streets import grade
from scipy.interpolate import PchipInterpolator
def organic(m,frames,ma='patinated',n=12,ref=(1,0,0),detail=3,ridge=0,t=1):
 # Stations are xyz and two section radii. Rotation-minimising frame.
 R=[]
 for q in frames:R.append([*q[:4],q[4] if len(q)>4 else q[3]])
 v=PchipInterpolator(np.arange(len(R)),R)(np.linspace(0,len(R)-1,(len(R)-1)*detail+1))
 rings=[];side=ref
 for i,(x,y,z,r,w) in enumerate(v):
  p=(x,y,z)
  d=norm(vec(v[max(0,i-1),:3],v[min(i+1,len(v)-1),:3]))
  if abs(sum(a*b for a,b in zip(side,d)))>.993:side=(0,0,1)if abs(d[2])<.9 else (0,1,0)
  up=norm(cross(d,side));side=cross(up,d)
  ring=[]
  for a in seq(0,tau,n)[:-1]:
   mult=1+ridge*(sin(a*7+i*.126)+.541*sin(a*13-i*.211))
   ring.append(shift(shift(p,side,mult*r*cos(a)),up,mult*w*sin(a)))
  rings.append(ring)
 start=len(m.f);m.shell(rings,ma,t,.191)
 m.round.append((start+1,len(m.f)-1))
def sculpture(f,z,s=.994):
 m=f.m;ma='patinated'
 def p(x,y,h):return f.pos(x*s,y*s,z+h*s)
 def volume(data,n=13,detail=3,rib=0,t=1,side=None):
  organic(m,[(*p(*a[:3]),*[s*v for v in a[3:]])for a in data],ma,n,side or (f.uy,-f.ux,0),detail,rib,t)
 def line(pts,r,t=1,mat=ma):
  m.pipe([p(*a)for a in pts],r*s,mat,7,t)
 def ball(a,r,h=None,t=1,n=10):
  m.ball(p(*a),r*s,ma,n,6,t,.15,rz=h*s if h else None)
 # Main body rises steeply from the near hindquarters to the shoulder.
 volume([(-.991,.202,1.107,.132,.141),(-.856,.23,1.226,.287,.289),(-.645,.231,1.341,.337,.383),(-.425,.209,1.426,.302,.342),(-.228,.207,1.543,.323,.358),(.041,.217,1.706,.345,.383),(.246,.219,1.842,.336,.374),(.401,.213,1.941,.253,.313),(.452,.202,1.984,.176,.214)],23,4,.012)
 for j,side in enumerate([-1,1]):
  # Hind limb from croup through hock and fetlock, oblique cannon and hoof.
  y=.222+.209*side;off=.083*side
  volume([(-.731,y,1.466,.105,.119),(-.758,y,1.252,.191,.239),(-.711,y,1.037,.168,.183),(-.593+off,y,.869,.096,.128),(-.731+off,y,.708,.094,.088),(-.897+off,y,.555,.06,.072),(-.884+off,y,.476,.061,.068),(-.768+off*1.3,y,.224,.043,.052),(-.77+off*1.3,y,.175,.055,.071),(-.697+off*1.3,y,.101,.041,.052)])
  a=-.697+off*1.3
  volume([(a,y,.147,.053,.053),(a+.02,y,.124,.064,.066),(a+.048,y,.04,.076,.097),(a+.066,y,.017,.078,.096)],n=10,t=.6)
  line([(-.91+off,y,.555),(-.865+off,y,.433),(-.788+off*1.3,y,.192)],.016,.794)
  # The front knees are gathered at different heights.
  y=.209+.219*side
  top=2.032-side*.094
  volume([(.12,y,1.999,.119,.146),(.306,y,1.86,.138,.169),(.441,y,1.762,.093,.119),(.693,y+.059*side,top-.099,.07,.081),(.841+off,y+.082*side,top,.059,.071),(.997+off,y+.093*side,top-.102,.043,.052),(1.122+off,y+.116*side,top-.234,.038,.045),(1.138+off,y+.112*side,top-.291,.051,.072)])
  volume([(1.132+off,y+.112*side,top-.254,.047),(1.193+off,y+.116*side,top-.346,.061,.069),(1.261+off,y+.117*side,top-.387,.072,.099)],n=10,t=.71)
  line([(.181,y+.078*side,2.014),(.296,y+.105*side,1.92),(.393,y+.091*side,1.839),(.49,y+.056*side,1.824)],.023,.814)
 # Neck, jaw, muzzle and ears
 volume([(.129,.211,1.821,.236,.28),(.251,.172,2.043,.249,.284),(.305,.156,2.229,.192,.221),(.381,.128,2.418,.142,.205),(.539,.09,2.558,.113,.159),(.628,.065,2.565,.113,.124)],18,4,.017)
 volume([(.515,.08,2.558,.073,.106),(.595,.05,2.565,.145,.154),(.703,.006,2.472,.136,.172),(.782,-.006,2.371,.091,.103),(.851,-.041,2.233,.078,.082),(.884,-.049,2.177,.094,.082),(.888,-.062,2.133,.071,.057)],15)
 for sign in [-1,1]:
  volume([(.537,.071+sign*.071,2.596,.046,.063),(.51,.068+sign*.111,2.716,.036,.052),(.505,.076+sign*.129,2.784,.006,.007)],9)
  ball((.719,.02+.112*sign,2.513),.031,.029,.49)
  ball((.63,.064+.069*sign,2.462),.075,.11,.789)
  line([(.682,.01+.119*sign,2.551),(.72,.018+.134*sign,2.543),(.761,.021+.107*sign,2.512)],.012,1.19)
  ball((.901,-.055+sign*.069,2.203),.022,.021,.436)
  line([(.829,-.027+sign*.071,2.195),(.892,-.055+sign*.082,2.155),(.934,-.057+sign*.033,2.134)],.011,.48)
 # Tail and lifted mane, blown back into the courtyard.
 volume([(-.891,.218,1.299,.047),(-1.034,.234,1.257,.089),(-1.124,.261,1.085,.101),(-1.147,.278,.722,.092),(-1.221,.256,.524,.069),(-1.187,.19,.312,.021)],14,4,.127)
 R=rng('Bucephalus')
 for i in range(13):
  u=R.uniform(-.082,.082);v=R.uniform(.023,.203)
  line([(-.984,.218+u,1.274),(-1.096-v*.25,.241+u,1.096),(-1.173-v*.25,.263+u,.738),(-1.234-v*.35,.286+u,.519),(-1.234+v*.427,.24+u,.159+v)],.014,R.uniform(.54,1.023))
 for i in range(17):
  k=i/16;h=2.071+.547*k;x=.032+.466*k*k
  volume([(x+.057,.171,h,.028),(x-.083,.133+R.uniform(.05,.114),h+.077,.054),(x-.195,.21+R.uniform(-.083,.057),h-.006,.039),(x-.263,.214,h-.124,.004)],7,2,.084)

 # Lift the poll and muzzle away from the bent foreleg. Seat the near hind
 # fetlock on the casting instead of the toe of a sloping station.
 for i,a in enumerate(m.v):
  u,v=f.local(a);h=(a[2]-z)/s
  q=max(0.,min(1.,(h-1.991)/.217))*max(0.,min(1.,(u-.24)/.364))
  if h<.144:q=0
  m.v[i]=f.pos(u+q*.064,v,a[2]+q*.139-(max(0,.153-h)*.462 if u<-.32 else 0))
 # The draped handler braces backwards with a wide stance, arms reaching the horse.
 volume([(-.214,-.426,.926,.172,.229),(-.258,-.435,1.136,.166,.203),(-.354,-.411,1.375,.211,.194),(-.418,-.398,1.511,.256,.159),(-.498,-.381,1.595,.107,.142),(-.526,-.36,1.726,.079,.101)],16,3,.054)
 for sign in [-1,1]:
  x=-.199+sign*.25;y=-.473+sign*.106
  volume([(-.212,-.403+sign*.101,1.039,.126,.147),(x*.75,y,.824,.113,.119),(x*1.282+.07,y,.512,.076,.089),(x*1.561-.021,y,.365,.094,.103),(x*1.694-.081,y,.106,.055,.061),(x*1.68-.044,y,.058,.063,.124),(x*1.64-.016,y,.022,.079,.128)],10)
  u=-.403;v=-.396+sign*.158
  volume([(u,v,1.511,.102),(-.263,v,1.531,.085),(-.006,v+.015,1.677+sign*.077,.066),(.139,v+.096,1.746+sign*.076,.068),(.342,v+.253,1.865+sign*.109,.043),(.39,v+.278,1.947+sign*.094,.051)])
  ball((.384,v+.271,1.915+sign*.096),.064,.076)
 volume([(-.512,-.37,1.661,.073),(-.518,-.368,1.771,.103,.122),(-.508,-.352,1.84,.102,.122),(-.499,-.381,1.9,.057,.072)])
 ball((-.435,-.328,1.754),.074,.081)
 line([(-.401,-.307,1.835),(-.382,-.302,1.801),(-.366,-.287,1.774)],.018)
 for j in range(13):
  a=tau*j/13
  ball((-.512+.113*cos(a),-.371+.098*sin(a),1.852+.063*cos(a+.4)),.043,.059,.763,n=8)
 ball((-.531,-.355,1.902),.094,.072,.891)
 # Large counter-folds are a major part of the silhouette.
 for j in range(16):
  a=j/15
  volume([(-.503+.116*a,-.617+.226*a,1.539-.212*a,.021),(-.421+.226*a,-.621+.056*a,1.271-.093*a,.053),(-.213+.312*a,-.661+.131*a,1.037-.131*a,.064),(-.112+.479*a,-.615+.132*a,.823-.157*a,.074),(-.095+.62*a,-.608+.276*a,.614-.077*a,.053),(-.081+.685*a,-.518+.285*a,.308-.084*a,.061),(.02+.667*a,-.496+.338*a,.064,.072)],8,2,.038,.69+.183*cos(28.41*a))
def pedestal(out):
 path=out.group('07 / City Chambers / Alexander & Bucephalus','Model of the courtyard bronze, adapted at street scale. John Steell. Modelled 1832, cast 1883.',HES='LB27855',OSM='304542355')
 c=(-41.672,285.48)
 z=grade(*c)+.137
 angle=pi/2-.063
 with out.begin(path,'Bowed ends  ·  pedestal',.006)as m:
  f=m.wall(c,xyplus(c,angle,1))
  def stone(z0,z1,o,ma):
   ends=[Point(f.at(i,0))for i in [-.884,.884]]
   a=Polygon([f.at(x,y)for x,y in [(-1.052,-.871),(-1.052,.871),(1.052,.871),(1.052,-.871)]]).union(ends[0].buffer(.682,quad_segs=8)).union(ends[1].buffer(.682,quad_segs=8)).buffer(o,join_style=2)
   m.solid(a,z+z0,z+z1,ma,.928,.209)
  for a,b,o,ma in [(-.735,.091,.409,'step'),(.091,.169,.254,'coping'),(.169,.26,.181,'dressdark'),(.26,.391,.107,'stone'),(.391,1.598,0,'buff'),(1.588,1.667,.095,'dressdark'),(1.667,1.742,.155,'dressdark'),(1.742,1.86,.196,'coping'),(1.861,1.926,.048,'bronzebase')]:stone(a,b,o,ma)
  for side in [1,-1]:
   w=Wall(m,f.at(-.935*side,.875*side),f.at(.935*side,.875*side))
   w.windowframe(w.L/2,z+.462,1.751,1.038,.071,-.038,.064,'dress')
   w.block(.156,w.L-.156,z+.578,z+1.39,.005,.025,'tan')
   for j,(line,length,size)in enumerate([('ALEXANDER',1.074,.124),('AND',.267,.062),('BUCEPHALUS',1.133,.125),('J. STEELL    ·    MDCCCLXXXIII',.927,.062)]):
    w.sign(line,w.L/2,.031,z+1.236-j*.176,length,size,'grime',font='carved',extrude=.006)
  label='ALEXANDER & BUCEPHALUS'
  for j,a in enumerate(label):
   u=1.207-j*2.414/(len(label)-1)
   p=f.at(.884+.885*cos(u),.885*sin(u))
   # Tangent to the bowed plinth
   w=m.wall(p,xyplus(p,angle+pi/2-u,1))
   if a!=' ':w.sign(a,0,0,z+1.799,.062,.088,'bronzeletter',font='carved',extrude=.013)
 with out.begin(path,'Verdigris  ·  horse and flowing mantle')as m:sculpture(m.wall(c,xyplus(c,angle,1.)),z+1.916,1.047)
if __name__=='__main__':
 with File('bronze')as out:pedestal(out)
