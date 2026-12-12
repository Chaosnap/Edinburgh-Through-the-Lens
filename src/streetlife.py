"""Small scale ironwork on the route. Locations from OSM where identified,
otherwise interpreted from street photographs. Threaded lamp stems, hinges,
rail collars and brackets are independent of the masonry."""
from earthworks import *
from details import lamp,bracket,streetname
from bridge_furniture import bin_frame,bin_notices
from bridge_bikes import commuter
from bridge_litter import leaf,chip
from service import pitch
from math import atan
def sheffield(m,p,ang,z,ma='bridge_dingy'):
 f=m.wall(p,xyplus(p,ang,1))
 for a in [-.404,.404]:
  m.lathe(f.at(a),[(z+u,d)for u,d in [(-.04,.057),(.037,.061),(.047,.046),(.056,.032)]],ma,12)
  m.cyl(f.at(a),z+.332,z+.378,.0263,'bridge_signwhite',12)
  m.cyl(f.at(a),z+.446,z+.465,.0268,'bridge_cherry',12)
 top=[(-.404,z-.02)]+arc(-.311,z+.642,.093,8,pi,pi/2)+arc(.311,z+.642,.093,8,pi/2,0)+[(.404,z-.039)]
 f.tube(top,0,.0253,ma,10)
 f.rod((-.406,0,z+.186),(.406,0,z+.186),.0169,ma,8)
def lockup(out,path,p,angle,style,lean=.135,lock=True):
 z=walk(*p)+.004
 with out.begin(path,'Leaning on the rail · '+('city bicycle','fixed gear','tourer')[style],origin=(*p,z))as m:
  f=m.wall(p,xyplus(p,angle,1))
  commuter(m,f,z,style)
  # Solve for two tyre contacts, pitching the rigid frame on the hill.
  h0=walk(*f.at(-.531))+.002;h1=walk(*f.at(.532))+.002
  pitch=atan((h1-h0)/1.063)
  result=[]
  for v in m.v:
   x,d=f.local(v);h=v[2]-z
   y=d*cos(lean)-h*sin(lean)
   t=d*sin(lean)+h*cos(lean)
   result.append(f.pos(x*cos(pitch)-t*sin(pitch),y,.5*(h0+h1)+t*cos(pitch)+x*sin(pitch)))
  m.v=result
  if lock:
   m.pipe([f.pos(.15*cos(t)-.194,-.175-.213*sin(t),z+.61+.129*sin(t))for t in seq(0,2*pi,20)[:-1]],.0114,'bridge_tread',6,closed=True)
   f.rod((-.132,.033,z+.477),(-.264,.036,z+.477),.021,'bridge_ochre',9)
def racks(out,path):
 # Lean against the area rail at No. 1. The door axis stays clear.
 for i,x in enumerate([-13.858,-16.131,-20.825]):
  y=194.918+(x+13.21)*.0879-1.391
  lockup(out,path,(x,y),[.017,pi+.063,.091][i],(1,0,2)[i],.16 if i!=1 else -.189,i!=1)
 with out.begin(path,'Cycle stands · Cockburn and the lower court')as m:
  for i,(p,a)in enumerate([((-5.254,192.704),-.531),((-5.881,191.661),-.422),((-6.68,190.923),-.521)]):
   sheffield(m,p,a,walk(*p))
   if i==1:lockup(out,path,(p[0]-.117,p[1]-.206),a+.014,2,.146)
  # Under the passage to Roxburgh Court.
  for i in range(3):
   p=(18.046+i*1.153,212.628+i*.054)
   sheffield(m,p,1.642,walk(*p))
   if i==1:lockup(out,path,(p[0]+.201,p[1]),1.593,1,.166)
def cabinets(out,path):
 # The metal cabinets either side of the steep street have surveyed positions.
 for i,(x,y,a) in enumerate([(-39.528,226.784,2.947),(-37.319,237.188,-.199),(-85.961,234.023,2.916)]):
  p=(x,y);z=walk(*p)
  with out.begin(path,'Litter · lower street %02d'%(i+1),.001,origin=(*p,z))as m:
   f=m.wall(p,xyplus(p,a,1));bin_frame(m,f,z);bin_notices(f,z,rng('Warden',i),i)
   # A battered plinth absorbs the change in street level.
   f.block(-.529,.529,z-.137,z+.033,-.256,.257,'street_pitch')
def post(m,p,z,h=.997,ma='rail',band=True):
 profile=[(-.076,.109),(.007,.11),(.033,.107),(.049,.091),(.135,.083),(.168,.074),(.191,.064),(.206,.066),(.217,.062),(.681,.057),(.695,.062),(.712,.068),(.728,.062),(.742,.059),(.817,.061),(.829,.074),(.851,.078),(.859,.069),(.884,.054),(.896,.047)]
 m.lathe(p,[(z+u*h,r)for u,r in profile],ma,14)
 m.ball((*p,z+.943*h),.069,ma,15,9)
 for u,d,r,b in [(.205,.217,.071,'bridge_dingy'),(.824,.834,.0753,'bridge_dingy'),(.886,.903,.051,'bridge_bolt')]:
  m.cyl(p,z+u*h,z+d*h,r,b,14)
 if band:
  m.cyl(p,z+.746*h,z+.812*h,.0611,'bridge_patchgrey',14)
  m.cyl(p,z+.767*h,z+.789*h,.0625,'bridge_cherry',14)
def ironwork(out,path):
 with out.begin(path,'Corner guards · posts, sheet and pedestrian guardrail')as m:
  for p in [(-10.713,190.962),(-9.649,190.867),(-3.473,195.232),(-3.75,196.498),(-4.341,198.363),(-32.006,189.725),(11.693,192.473)]:
   post(m,p,walk(*p),.968,band=p[0]<-6.)
  f=m.wall((-5.427,201.631),(-6.214,203.921))
  z0=walk(*f.at(0));s=(walk(*f.at(f.L))-z0)/f.L
  for x in (0.,f.L*.5,f.L):
   post(m,f.at(x),z0+s*x,1.096,'rail',False)
  for i in range(2):
   a=i*f.L/2;b=(i+1)*f.L/2
   for z,r in [(.161,.019),(.749,.015),(.909,.022)]:
    f.rod((a,0,z0+s*a+z),(b,0,z0+s*b+z),r,'rail',8)
   for x in seq(a+.123,b-.123,9):
    h=z0+s*x
    f.rod((x,0,h+.151),(x,0,h+.905),.0119,'iron',6)
   for x in seq(a+.176,b-.176,8):
    f.tube(ngon(x,z0+s*x+.827,.056,10),0,.008,'rail',5,closed=True)
def washed(out,path):
 R=rng('Dune and dust')
 for i,(g,lo,hi,width)in enumerate([(cock,14.,113.,3.85),(mile,mile.project(Point(-41,316)),mile.project(Point(58,316)),4.05)]):
  with out.begin(path,'Windfall · '+('the bend','kirk and cross')[i])as m:
   for j in range(96):
    s=R.uniform(lo,hi);sign=R.choice([-1,1])
    if i==1:sign=R.choice([-1,1,-1])
    for k in range(R.randint(1,9)):
     stone=R.random()<.347
     place=s+R.gauss(0,.401)
     p=track(g,place,sign*(width+(.057+min(1.16,R.expovariate(4.953)))*(1 if stone else -1)))
     if R.random()<(.42 if i else .315):
      n=len(m.v)
      leaf(m,p,R,stone,int(R.random()<.459))
      # Seat the fallen leaf against both components of the crossfall.
      z=walk(*p)+.002 if stone else grade(*p)
      dz=walk(p[0],p[1]+.5)-walk(p[0],p[1]-.5)
      for h in range(n,len(m.v)):
       x,y,v=m.v[h]
       m.v[h]=(x,y,v-(z+dz*(y-p[1]))+(walk(x,y)+.002 if stone else grade(x,y))+.00096)
     else:chip(m,p,R,stone)
def plate(m,f,x,z,letters):
 f.block(x-.069,x+.069,z-.089,z+.089,.027,.076,'iron')
 f.block(x-.062,x+.062,z-.078,z+.077,.076,.082,'ivory')
 f.sign(letters,x,.083,z+.017,.088,.041,'iron',font='narrow')
 f.sign('CED',x,.083,z-.039,.083,.032,'iron',font='sans')
 for dx in [-.049,.049]:
  m.ball(f.pos(x+dx,.084,z+.06),.006,'chrome',5,3)
def pendant_lantern(f,x,z,d=1.027,size=1.,power=24):
 # The compact gas-lamp form survives on a rectangular bracket anchored
 # at a stone joint. Rolled shade over a four-sided glass case, in profile.
 bracket(f,x,z,d,.587,'rail',True)
 f.block(x-.062,x+.062,z-.727,z+.143,-.095,.119,'rail')
 for k in range(3):
  y=z-.656+k*.357
  f.rod((x,.115,y),(x,.146,y),.025,'bridge_bolt',8)
  f.rod((x-.038,.109,y),(x+.038,.109,y),.011,'bridge_columnhead',6)
 f.m.pipe([f.pos(x,d-.111+.107*cos(t),z-.158-.153*sin(t))for t in seq(-pi*.6,pi*.57,19)],.013,'rail',6)
 p=f.at(x,d)
 def stem(desc,ma='rail',n=14):
  f.m.lathe(p,[(z-v*size,u*size) for v,u in reversed(desc)],ma,n,phase=f.angle+pi*.25)
 stem([(-.107,.018),(-.043,.05),(.054,.051),(.082,.031),(.119,.042),(.143,.037),(.182,.067)])
 stem([(.152,.071),(.181,.091),(.193,.137),(.277,.329),(.312,.326),(.328,.296)],'bridge_columnhead',4)
 stem([(.299,.352),(.337,.352),(.356,.306)],'rail',4)
 stem([(.34,.267),(.831,.183)],'lampglow' if power else 'glazing',4)
 stem([(.811,.219),(.836,.221),(.864,.172),(.908,.066)],'rail',4)
 stem([(.893,.072),(.922,.079),(.943,.056),(.984,.022),(.997,.039),(1.039,.006)])
 for j in range(4):
  a=f.angle+(j+.5)*pi*.5
  f.m.rod((*xyplus(p,a,.283*size),z-.327*size),(*xyplus(p,a,.197*size),z-.833*size),.015*size,'rail',7)
 if power:f.m.out.light(f.m.path,'Amber in the bracket',(*p,z-.547*size),[1.,.477,.18],power,.228)
def lights(out,path):
 from bridge_lamps import standard,bowl,pierced
 with out.begin(path,'Market Street · WRM01')as m:
  p=(21.515,177.423);z=walk(*p);angle=2.453
  for fn in (standard,bowl,pierced):fn(m,p,z)
  m.v=[(*xyplus(p,atan2(y-p[1],x-p[0])+angle,hypot(x-p[0],y-p[1])),h)for x,y,h in m.v]
  plate(m,m.wall(p,xyplus(p,1.115,1)),0,z+1.584,'01')
 with out.begin(path,'Market Street · steel standard MDK12')as m:
  p=(53.153,182.81);z=walk(*p);f=m.wall(p,xyplus(p,1.612,1))
  m.lathe(p,[(z+y,r)for y,r in [(-.167,.204),(.109,.202),(.123,.155),(1.018,.139),(1.191,.101),(8.941,.058),(9.376,.061),(9.432,.081),(9.487,.064)]],'bridge_column',14)
  f.tube([(.0,z+9.083),(.023,z+9.264),(.223,z+9.584),(.419,z+9.671),(1.143,z+9.87),(1.439,z+9.889)],0,.054,'bridge_column',9)
  f.block(1.38,2.18,z+9.836,z+9.935,-.201,.201,'bridge_shade')
  f.block(1.56,2.14,z+9.803,z+9.843,-.161,.161,'ivory')
  for i in range(6):f.rod((1.623+i*.082,-.145,z+9.806),(1.623+i*.082,.145,z+9.806),.007,'rail',5)
  plate(m,f,0,z+1.46,'MDK12')
 with out.begin(path,'Cockburn · iron wall arms and pendants')as m:
  for a,b,x,z,span,scale,power in [
   ((-6.065,223.31),(-2.03,219.2),2.96,67.455,.825,.882,22),
   ((3.365,210.813),(9.187,200.801),3.882,66.424,1.067,.817,17),
   ((-43.712,239.765),(-30.614,237.188),7.425,70.631,1.296,1.09,41),
   ((-64.009,241.819),(-47.219,240.117),10.042,70.753,1.227,1.042,35)]:
   f=m.wall(a,b);pendant_lantern(f,x,z,span,scale,power)
   # Weathered metal conduit runs along the edge of the first sill.
   f.rod((x,.061,z+.11),(x,.061,z+.416),.012,'bridge_lead',6)
   f.rod((x-.634,.061,z+.416),(x+.483,.061,z+.416),.012,'bridge_lead',6)
   f.block(x-.083,x+.083,z+.184,z+.334,-.016,.106,'bridge_columnhead')
   f.block(x-.092,x+.092,z+.316,z+.348,.031,.114,'rail')
def main(out):
 path=out.group('01 / Ways and drainage / Lower street','Fixed furniture and rainblown leaves. Metal cabinets and the courtyard rack use the mapped sites.')
 racks(out,path);cabinets(out,path);ironwork(out,path);washed(out,path);lights(out,path)
if __name__=='__main__':
 with File('streetlife')as out:main(out)
