"""David Cousin's stone terrace and the two stair flights.
Each panel is pierced through the full thickness. The four-lobed aperture
is cut to a smaller throat, between raised fillets on both faces. On the
turned ends of the stairs every section follows both the curve in plan
and the fall of the handrail.
"""
from garden_sites import *
from garden_ground import lawn
ASH='garden_ashlar'
CAP='garden_cap'
SHADE='garden_hollow'
STEP='garden_step'
MORTAR='darkjoint'

def octagon(r,c=.027):
 return [(r,-r+c),(r,r-c),(r-c,r),(-r+c,r),(-r,r-c),(-r,-r+c),(-r+c,-r),(r-c,-r)]
def pier(m,p,z,R,large=False):
 a=1.173 if large else 1.
 tone=R.uniform(.777,1.134)
 def stone(profile,ma,t,w):
  m.shell([[(*plan(u,v,p),z+h)for u,v in octagon(d*a,.024*a)]for h,d in profile],ma,t,w)
 stone([(-.862,.214),(.096,.214),(.157,.207),(.171,.194),(.214,.19),(.225,.178)],ASH,tone,.519)
 stone([(.219,.219),(.261,.219),(.278,.207),(.289,.188),(.321,.179),(.333,.177)],CAP,tone*.944,.356)
 stone([(.328,.161),(.347,.161),(.375,.155),(.816,.155),(.847,.17),(.861,.17)],ASH,tone*1.06,.214)
 stone([(.854,.179),(.882,.179),(.89,.187),(.91,.201),(.949,.211),(.968,.23),(.996,.23)],CAP,tone,.388)
 stone([(.991,.216),(1.009,.216),(1.026,.229),(1.057,.228),(1.068,.214),(1.111,.155),(1.117,.13)],CAP,tone*.976,.127)
 for k in range(4):
  # A deep, stopped chamfer on each corner leaves a broader foot.
  t=A+k*pi*.5
  g=m.wall(xyplus(p,t,-.114*a),xyplus(p,t,.114*a))
  for i in (0,.228*a):
   g.beam((i,z+.431),(i,z+.766),.151*a,.162*a,.024*a,CAP,tone,.396)
  g.block(.003,.225*a,z+.397,z+.418,.154*a,.163*a,CAP,tone,.427)

# Profiles use the local transverse offset and height above the stone seat.
# The wider plinth buried below the curb holds up the path edge.
BASE=[(-.188,-.724),(.186,-.724),(.186,.206),(.181,.238),(.164,.259),(-.166,.259),(-.186,.235)]
SOCKET=[(-.176,.24),(.174,.24),(.19,.256),(.191,.288),(.182,.296),(.164,.298),(.161,.311),(.143,.327),(.135,.349),(.129,.366),(-.129,.366),(-.143,.326),(-.16,.303),(-.182,.294),(-.191,.288),(-.191,.254)]
BELT=[(-.121,.353),(.121,.353),(.121,.377),(.112,.392),(-.11,.392),(-.122,.376)]
TOP=[(-.114,.813),(.114,.813),(.122,.819),(.123,.838),(.126,.849),(.144,.872),(.151,.88),(.151,.889),(.169,.896),(.175,.904),(.175,.923),(.184,.935),(.186,.97),(.181,.981),(.162,.994),(.127,1.006),(-.128,1.006),(-.159,.994),(-.179,.982),(-.184,.969),(-.184,.941),(-.176,.922),(-.175,.898),(-.148,.889),(-.144,.874),(-.123,.851),(-.121,.824)]

def course(m,xyz,l,r,profile,ma,t,w,n=1):
 start=len(m.f)
 m.shell([[xyz(s,d,z)for d,z in profile]for s in seq(l,r,n)],ma,t,w,reverse=True)
 return start
def bands(m,xyz,l,r,R,bent=False):
 n=max(2,round((r-l)/1.358))
 for j in range(n):
  a=l+(r-l)*j/n;b=l+(r-l)*(j+1)/n
  nn=max(1,ceil((b-a)/(.255 if bent else 1.483)))
  tone=R.uniform(.756,1.132)
  weather=R.uniform(.273,.694)
  course(m,xyz,a,b,BASE,ASH,tone,weather,nn)
  course(m,xyz,a-.002,b+.002,SOCKET,ASH,tone*.931,weather*.734,nn)
  course(m,xyz,a,b,BELT,CAP,R.uniform(.788,1.127),.478,nn)
  # A joint extends around the full rolled handrail as a thin, recessed
  # strip. It is modelled in the sweep rather than printed on the cap.
  course(m,xyz,a+.003,b-.003,TOP,CAP,R.uniform(.834,1.126),R.uniform(.171,.403),nn)
  if j:
   course(m,xyz,a-.004,a+.004,[(-.147,.823),(.147,.823),(.164,.912),(.173,.963),(.116,1.001),(-.117,1.001),(-.172,.959),(-.153,.919)],MORTAR,.664,.663)

def tracery(m,xyz,l,r,n,R):
 # Geometric sequence of the exposed back, recessed fillet, reveal,
 # forward fillet, and the outer parallel face of the carved rail.
 count=36
 directions=[]
 for t in seq(pi*.25,pi*.25+tau,count)[:-1]:
  x,y=cos(t),sin(t);a=max(abs(x),abs(y))
  q=.464*a+sqrt(.343**2-.464**2*(1.-a*a))
  c=.933-.031*cos(4*t)
  directions.append((x,y,(.991/a,c,q*1.124,q,q,q*1.124,c,.991/a,.991/a)))
 depths=(-.066,-.084,-.101,-.047,.047,.101,.084,.066,-.066)
 for j in range(n):
  w=(r-l)/n
  u=l+w*(.5+j)
  width=.502*w
  z0=.602
  h=.246
  rings=[]
  for i,d in enumerate(depths):
   rings.append([xyz(u+width*rad[i]*x,d,z0+h*rad[i]*y)for x,y,rad in directions])
  start=len(m.f)
  t=R.uniform(.767,1.147);age=R.uniform(.297,.652)
  m.shell(rings,ASH,t,age,False,True,True)
  # Dark reveal, washed arris. The edge inside each opening remains
  # distinct from the face even at an oblique grazing angle.
  for p in range(start+count*3,start+count*4):
   m.mi[p]=m.slots.setdefault(SHADE,len(m.slots))
   m.age[p]=min(1.,age+.266)
  for k in (1,5):
   for p in range(start+k*count,start+(k+1)*count):m.tint[p]*=1.111
  for k in (0,6):
   for p in range(start+k*count,start+(k+1)*count):m.tint[p]*=.871

def run(out,path,name,start,end,count,join=False,stop=False):
 R=rng('Cousin upper edge',name)
 def xyz(s,d,z):
  a,b=plan(s,-d)
  return a,b,brow(a)+z
 pts=seq(start,end,count)
 with out.begin(path,name+'  ·  corniced piers')as m:
  for i,s in enumerate(pts):
   if i==0 and join or i==count and stop:continue
   p=plan(s,0.)
   pier(m,p,brow(p[0]),R,i in (0,count))
 with out.begin(path,name+'  ·  channels, beds and handrail')as m:
  bands(m,xyz,start+.09,end-.09,R)
 lib=[]
 for j,(a,b)in enumerate(zip(pts,pts[1:])):
  l=a+.153;r=b-.153
  x0,y0,z0=xyz((l+r)*.5,0.,0.)
  slope=tuple(xyz(s,0.,0.)[2]-z0 for s in seq(l,r,6))
  title=name+'  ·  pierced bay '+str(j+1).zfill(2)
  # Flat and very shallow sections are reused. Preserve the actual change
  # in level on the steep approach curves. Straight joints sit under bands.
  for token,dz in lib:
   if max(abs(x-y)for x,y in zip(dz,slope))<.0141:
    out.repeat(path,title,token,(x0,y0,z0));break
  else:
   token='Park · stone rails / '+title
   with out.begin(path,title,origin=(x0,y0,z0),prototype=token)as m:
    tracery(m,xyz,l,r,max(4,round((r-l)/.498)),R)
   lib.append((token,slope))

def steps(out,path,f):
 R=rng('Cousin stair steps',f.osm)
 with out.begin(path,f.label+'  ·  worn granite treads',OSM=str(f.osm),Risers=f.count)as m:
  for i in range(f.count+1):
   z=f.top-f.rise*i
   v0=f.start+(i-1)*f.run if i else -.536
   v1=f.start+i*f.run if i<f.count else f.arc_end+.546
   # Joint spacing changes in each row while following the pair of
   # curved strings. The last step has a full-depth flared apron.
   span=f.foot((v0+v1)*.5)
   units=max(2,round(2*span/1.548)+R.choice([0,0,1]))
   if i==f.count:units=6
   knots=[-1.]+[u+R.uniform(-.336,.336)/units for u in seq(-1.,1.,units)[1:-1]]+[1.]
   def point(u,v,dz):
    width=f.foot(v)+.067
    x,y=f.at(u*width,v)
    wear=max(.0,1.-abs(u)*1.534)**1.94*.0073
    return x,y,z+dz-wear
   # There is dark mortar behind the block fronts, including in joints.
   profile=[(v0,-.313),(v1-.018,-.308),(v1-.018,-.017),(v0,-.012)]
   m.shell([[point(t,v,h)for v,h in profile]for t in (-1.,1.)],MORTAR,.576,.721)
   for j,(l,r)in enumerate(zip(knots,knots[1:])):
    a=l+.00217/span;b=r-.00217/span
    wet=R.uniform(.128,.467)
    tone=R.uniform(.755,1.096)
    lip=R.uniform(.008,.0148)
    profile=[(v0-.016,-.238),(v1-.004,-.235),(v1+.003,-.064),(v1+.009,-.05),(v1+lip,-.017),(v1+.004,-.006),(v1-.011,-.003),(v0-.016,0.)]
    start=len(m.f)
    m.shell([[point(t,v,h)for v,h in profile]for t in (a,(a+b)*.5,b)],STEP,tone,wet)
    for j in (0,8):
     m.age[start+2+j]=min(1.,wet+.293)
     m.tint[start+2+j]*=.84
     m.tint[start+5+j]*=1.156
     m.tint[start+6+j]*=1.067

def cheeks(out,path,f):
 R=rng('Cousin curved cheeks',f.osm)
 with out.begin(path,f.label+'  ·  paired terminal piers')as m:
  for sign in [-1.,1.]:
   p=f.xy(0.,sign);q=f.xy(f.length,sign)
   pier(m,p,f.top,R,True)
   pier(m,q,f.base,R,True)
 for sign,name in [(-1.,'east'),(1.,'west')]:
  def xyz(s,d,z):
   p=f.xy(s,sign,d*sign)
   return (*p,f.ground(s)+z)
  with out.begin(path,f.label+'  ·  '+name+' cheek and curved handrail')as m:
   bands(m,xyz,.081,f.length-.078,R,True)
   # A continuous raking course under the pierced rail carries the
   # change in level between each stone riser and the parterre.
   for i,(a,b)in enumerate(zip(seq(.087,f.length-.084,15),seq(.087,f.length-.084,15)[1:])):
    course(m,xyz,a+.002,b-.002,[(-.194,-.674),(.195,-.674),(.195,.204),(.187,.219),(-.185,.219),(-.194,.204)],ASH,R.uniform(.709,1.171),R.uniform(.171,.64),3)
  with out.begin(path,f.label+'  ·  '+name+' quatrefoils')as m:
   tracery(m,xyz,.177,f.length-.177,18,R)

def terrace(out,root):
 path=out.group(root+' / Cousin terrace','Paired stone stairs, pierced balustrades and coping courses above the sloped parterres.')
 for f in FLIGHTS:
  steps(out,path,f);cheeks(out,path,f)
 run(out,path,'Sloping east return',-20.819,-EAST.width,4,stop=True)
 run(out,path,'Monument terrace',EAST.width,WEST.u-WEST.width,12,True,True)
 run(out,path,'West terrace',WEST.u+WEST.width,107.633,8,True)
