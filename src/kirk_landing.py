"""Approaches to the west door. Ramped flagstones return behind the two
low walls. The lamps stand clear of the coping and the central handrail.
"""
from kirk_hay import *
FERRO='iron'
POLE='rail'
TREAD='step'
MILK='kirk_opal'
BRIGHT='chrome'
START=3.989
TREAD_RUN=.379
RISE=.1718
HALF=1.801
CHEEK=2.696
LOW_END=START+TREAD_RUN*5
PLACARD=4.889

def lamp(m,p,z,ang):
 # Paired black iron standards beside the west door. The cast iron shaft
 # gathers a braided stem below the divided lantern, and the foot is bolted
 # to the stone through ring washers. All scrolls are open.
 def turn(profile,n=12,ma=FERRO,t=1.03):
  m.lathe(p,[(z+h,r)for h,r in profile],ma,n,t,.198,ang+pi/n)
 turn([(-.029,.181),(.0,.219),(.042,.219),(.044,.204),(.054,.196),(.071,.191),(.121,.163),(.237,.111),(.303,.083),(.345,.081),(.36,.094),(.376,.096),(.407,.079),(.423,.086),(.437,.084),(.466,.057),(.543,.053),(.574,.041),(1.427,.041),(1.699,.031),(1.846,.031),(1.923,.043),(1.941,.057),(1.962,.053),(1.986,.031),(2.114,.043),(2.174,.087),(2.202,.132)],16,POLE,.943)
 for a in seq(ang,ang+tau,8)[:-1]:
  q=xyplus(p,a,.178)
  m.cyl(q,z+.031,z+.061,.016,'iron',6,.989,.338)
  m.cyl(q,z+.037,z+.047,.022,'rust',9,.787,.238)
  f=face(m,p,a)
  f.rod((.5,.171,z+.082),(.5,.081,z+.292),.014,POLE,5,.888,.241,r2=.009)
 for h in [.346,.407,.906,.96,1.567,1.642,1.891]:
  t=.049 if h>.449 else .079
  turn([(h-.023,t),(h-.017,t+.016),(h-.006,t+.023),(h+.009,t+.023),(h+.023,t+.007),(h+.026,t-.004)],12,POLE,.877)
 for a in seq(ang,ang+tau,4)[:-1]:
  path=[(*xyplus(p,a+7.728*k,.044),z+.977+.577*k)for k in seq(.0,1.,28)]
  m.pipe(path,.015,POLE,7,.916,.238)
  f=face(m,p,a);x=.5
  for j in range(2):
   # A pair of nearly flat S scrolls under each corner.
   t=[(x,.047,z+1.926),(x,.059,z+2.12),(x,.241,z+2.175),(x,.252,z+2.159),(x,.273,z+2.094)]
   if j:t=[(x,.062,z+2.046),(x,.098,z+2.128),(x,.16,z+2.041),(x,.11,z+2.021)]
   line=bez(t,11)
   m.pipe([f.pos(*q)for q in line],.013 if j else .016,FERRO,6,1.112,.19)
   m.ball(f.pos(*line[-1]),.021,FERRO,6,3,.964,.198)
  f.rod((x,.029,z+1.676),(x,.04,z+1.913),.009,POLE,6,.793,.231)
 turn([(2.173,.076),(2.178,.128),(2.206,.146),(2.223,.269),(2.267,.268),(2.29,.244)],4)
 turn([(2.258,.246),(2.826,.247)],4,MILK,1.071)
 turn([(2.786,.252),(2.811,.256),(2.838,.297),(2.861,.294),(2.874,.305),(2.896,.301)],4)
 turn([(2.888,.296),(2.923,.257),(2.962,.214),(3.047,.131),(3.141,.081),(3.161,.063)],4)
 turn([(3.088,.076),(3.166,.078),(3.183,.091),(3.207,.071),(3.232,.053),(3.281,.054),(3.303,.036),(3.38,.01)],8)
 m.ball((*p,z+3.331),.039,POLE,9,5,.84,.226)
 for i in range(4):
  f=face(m,p,ang+i*pi/2)
  for j in [-1,-.337,.337]:
   f.rod((.5+j*.177,.177,z+2.256),(.5+j*.177,.177,z+2.824),.014 if j==-1 else .008,FERRO,6,.974,.208)
  for y in (2.435,2.642):
   f.rod((.324,.177,z+y),(.676,.177,z+y),.009,FERRO,5,.893,.229)
  # Punched cresting on the brim and a lower scalloped band.
  for j in range(7):
   x=.318+j*.061
   ar=arc(x,z+2.213,.029,6,pi,tau,.044)
   f.tube(ar,.182,.006,FERRO,5,.871,.199)
   ar=arc(x,z+2.839,.031,6,.0,pi,.052)
   f.tube(ar,.211,.008,POLE,5,.958,.207)
   f.rod((x,.206,z+2.831),(x,.209,z+2.919),.007,FERRO,5,.892,.267)
   m.ball(f.pos(x,.211,z+2.919),.013,FERRO,6,3,.939,.179)
  f.rod((.282,.216,z+2.872),(.443,.058,z+3.14),.012,POLE,5,.913,.242)
  f.rod((.293,.209,z+2.859),(.293,.209,z+3.013),.012,FERRO,6,.836,.261,r2=.005)
  m.ball(f.pos(.293,.209,z+2.998),.019,POLE,6,4,.939,.246)

def rail(f,points,fixings,main=False):
 # Three independent brushed rails in a shallow triangular arrangement.
 # Rounded returns close at the end of each handrail.
 n=(1.,0.,0.)if main else (.0,1.,.0)
 m=f.m
 for k,(dx,dz,r)in enumerate(((.0,.0,.024),(-.027,-.027,.011),(.027,-.027,.011))):
  line=[f.pos(*shift(shift(p,n,dx),(0,0,1),dz)) for p in points]
  m.pipe(line,r,BRIGHT if k==0 else 'pewter',9,.949 if not k else .866,.23)
  for q in (line[0],line[-1]):m.ball(q,r*.991,BRIGHT,8,4,.973,.08)
 for x,d,h,v in fixings:
  q=f.at(x,d)
  k=.091 if not main else .071
  m.lathe(q,[(v-.069,k),(v+.006,k+.019),(v+.021,k+.019),(v+.027,k),(v+.071,k*.788),(h-.147,.019),(h-.095,.022)],'pewter',8,.876,.171,f.angle+pi/8)
  m.lathe(q,[(v+.02,k+.006),(v+.028,k+.004),(v+.036,k*.826)],BRIGHT,9,.948,.114)
  for sign in [-1,1]:
   a=shift((x,d,h-.143),n,sign*.011)
   b=shift((x,d,h-.015),n,sign*.027)
   f.rod(a,b,.013,'chrome',7,.889,.104,r2=.014)
   if main:
    f.rod((x,d+sign*.003,h-.087),(x,d+sign*.051,h-.017),.014,BRIGHT,7,.937,.123)
   else:
    f.rod((x+sign*.003,d,h-.087),(x+sign*.051,d,h-.017),.014,BRIGHT,7,.937,.123)
  for ang in range(4):
   t=xyplus(q,ang*pi/2,k*.927)
   m.cyl(t,v+.026,v+.041,.011,'anodised',6,.876,.194)
def stairs(f,j,x,z):
 l=x-HALF;r=x+HALF
 k=START
 for i in range(5):
  d=k+i*TREAD_RUN;h=z-(i+1)*RISE
  f.block(l-.007,r+.006,87.431,h-.056,d-.004,d+TREAD_RUN,'step',.859,.18)
  # Broad rectangular treads, bronze seam at centre, a fine anti-slip groove.
  for sign in [-1,1]:
   a,b=sorted((x+.003*sign,x+(HALF-.002)*sign))
   u=d+TREAD_RUN
   f.section(a,b,[(d-.033,h-.137),(u-.012,h-.137),(u+.017,h-.046),(u+.017,h-.017),(u+.009,h),(d-.037,h)],TREAD,.908+.063*cos(i*1.31+sign),.262)
   for v in [u-.039,u-.057,u-.074]:
    f.block(a+.006,b-.006,h-.019,h+.0008,v-.004,v+.004,'wornedge',.897,.229)
 f.block(x-.012,x+.011,87.432,z-.019,k-.068,k+.011,'step',.947,.23)
 # Stone cheeks, inset step lights and raked coping at the ends.
 for s in (-1,1):
  a,b=sorted((x+HALF*s,x+CHEEK*s));u=(a+b)*.5
  f.block(a+.016,b-.016,86.951,z-.091,k-.171,LOW_END+.062,'ashlar',.857,.211)
  for i,(h1,h2)in enumerate([(-1.391,-.812),(-.812,-.436),(-.436,-.058),(-.058,.084)]):
   h=z+h2
   cuts=seq(k-.179,LOW_END+.104,2)
   for j1,(d,e)in enumerate(zip(cuts,cuts[1:])):
    prof=[(d+.002,z+h1+.003),(e-.002,z+h1+.003)]
    if j1 and i==3:prof+=[(e-.003,h-.087),(e-.077,h)]
    else:prof.append((e-.002,h))
    prof.append((d+.002,h))
    f.section(a,b,prof,WARM,.972+.072*sin(i*1.72+j1*3.27+s),.119+.052*(3-i))
  for i in [1,4]:
   d=START+i*TREAD_RUN
   h=z-(i-.719)*RISE+.079
   v=x+HALF*s
   f.rod((v+s*.009,d,h),(v-s*.006,d,h),.036,'pewter',12,.942,.211)
   f.rod((v,d,h),(v-s*.01,d,h),.023,MILK,10,.953,.206)
   f.rod((v-s*.006,d,h),(v-s*.019,d,h),.012,BRIGHT,9,.798,.143)
 # The central guard is mounted one tread back at the foot.
 a=START-.126
 H=z+.909
 b=LOW_END-.081
 V=H-(b-a)*RISE/TREAD_RUN
 points=[(x,a-.241,H),(x,a-.082,H),(x,a,H-.011),(x,b,V),(x,b+.079,V-.023),(x,b+.157,V-.023),(x,b+.186,V+.004)]
 rail(j,points,[(x,a,H-.017,z),(x,b,V,z-5*RISE)],True)

def approach(f,j,x,z,side):
 # The sign is on the left wall. Deep chamfered limestone coping continues
 # round the end of the risers. The gradient falls away below the right wall.
 s=side;D=PLACARD
 a,b=sorted((x+(CHEEK-.003)*s,x+10.103*s))
 lo=x+CHEEK*s
 f.block(a+.028,b-.028,86.289,z-.041,START-.332,D-.047,'darkjoint',.953,.22)
 R=rng('wing',s)
 for i,(h1,h2)in enumerate([(-1.833,-1.236),(-1.236,-.778),(-.778,-.436),(-.436,-.058),(-.058,.084)]):
  end=seq(a,b,7)
  for d,e in zip(end,end[1:]):
   L=START-.426
   if i!=4:
    profile=[(L,z+h1+.003),(D,z+h1+.003),(D,z+h2-.003),(L,z+h2-.003)]
   else:
    profile=[(L,z+h1+.003),(D,z+h1+.003),(D,z+h2-.084),(D-.077,z+h2),(L+.077,z+h2),(L,z+h2-.071)]
   f.section(d+.003,e-.003,profile,WARM,R.uniform(.927,1.085),.139+.043*(4-i))
 if s<0:
  f.sign('ST GILES’ CATHEDRAL',(a+b)*.5,D+.008,z-.246,(b-a)*.871,.248,'kirk_shadow',font='carved',tracking=1.44,extrude=.009)
 # The slope is formed by two rows of flags with separate stone joints. It
 # runs the full length of the end wall and comes flush with the pavement.
 far=x+(11.963 if s<0 else 11.362)*s
 gate=x+CHEEK*s
 z0=foot(f.at(far,2.328))
 def h(t):return z+(z0-z-.037)*((t-gate)/(far-gate))
 first=1.662;last=START-.389
 l,r=sorted((gate,far))
 f.extrusion([(l,86.281),(r,86.281),(r,h(r)-.087),(l,h(l)-.087)],first+.017,last-.046,'ashlar',.922,.213)
 cuts=seq(l,r,14)
 for i,(u,v)in enumerate(zip(cuts,cuts[1:])):
  q=[(u+.002,h(u)-.133),(v-.002,h(v)-.133),(v-.002,h(v)),(u+.002,h(u))]
  for d,e in [(first,(first+last)/2),((first+last)/2,last)]:f.extrusion(q,d+.002,e-.002,WARM,R.uniform(.931,1.068),.171)
  # Under the inner rail, a narrow heel returns along the façade.
  f.extrusion([(t,w+.071)for t,w in q],first-.081,first+.086,WARM,R.uniform(.943,1.109),.253)
 # Two independent tapered handrails, with returned ends and anchored feet.
 for d in (first+.114,last-.127):
  end=gate-.132*s
  beg=far-.116*s
  A=z+.857;B=h(beg)+.88
  loc=seq(beg,end,6)
  line=[(beg+.126*s,d,B-.066),(beg+.117*s,d,B-.021),(beg+.064*s,d,B-.006),(beg,d,B),(end,d,A),(end-.306*s,d,A),(end-.361*s,d,A-.018),(end-.37*s,d,A-.053)]
  fix=[(t,d,B+(A-B)*(t-beg)/(end-beg),h(t) if s*(t-gate)>0 else z)for t in loc]
  rail(j,line,fix)
def landing(out,parent):
 path=parent+' / West doorway'
 p,q,*_=ENDS['west']
 with out.begin(path,'Western approach  ·  steps and ramps',.004)as m,out.begin(path,'Handrails  ·  lamps',.002)as t:
  f=wall(m,p,q);x=f.L/2;j=f.swap(t);z=Y0
  # Central level landing. The main treads project from this dressed edge.
  f.block(x-CHEEK+.027,x+CHEEK-.027,86.143,z-.096,-.168,START-.017,'ashlar',.897,.23)
  R=rng('landing')
  rows=seq(-.458,START,5)
  for i,(d,e)in enumerate(zip(rows,rows[1:])):
   cuts=seq(x-CHEEK,x+CHEEK,6)
   for u,v in zip(cuts,cuts[1:]):
    f.section(u+.002,v-.002,[(d+.002,z-.142),(e-.001,z-.142),(e-.001,z-.004),(e-.006,z),(d+.002,z)],WARM,R.uniform(.947,1.186),.189)
  stairs(f,j,x,z)
  for s in [-1,1]:
   approach(f,j,x,z,s)
   o=f.at(x+2.248*s,START+.164)
   joint(out,path,'lamp-west-door','Lantern  ·  '+('north'if s<0 else'south'),(*o,z+.084),f.angle,lambda a:lamp(a,o,z+.084,f.angle-pi/2),bevel=.001)
