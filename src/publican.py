"""Public house details reusable along the walk."""
from fittings import *
from details import *
from stone import *
def cask(m,p,z,r=.273,h=.822,ma='pub_tavern',detail=1):
 m.lathe(p,[(z+Y*h,R*r)for Y,R in [(0,.881),(.06,.886),(.21,.941),(.471,1),(.584,.994),(.821,.939),(.93,.878),(1,.859)]],ma,18,.821)
 m.cyl(p,z+h-.008,z+h+.006,r*.819,'pub_stain',18)
 for y,d in [(.063,.903),(.267,.978),(.74,.977),(.93,.904)]:
  m.cyl(p,z+(y-.027)*h,z+(y+.028)*h,r*d,'iron',18)
 if detail:
  for a in seq(0,tau,18)[:-1]:
   m.pipe([(*xyplus(p,a,b*r+.001),z+c*h)for c,b in [(.022,.89),(.224,.949),(.476,1.005),(.588,1.001),(.804,.934),(.975,.868)]],.003,'blackroom',3)
def drinks(f,l,r,z,h=2.08,rows=5,depth=.493,style='bar',budget=8,detail=1,continuous=False):
 # Shelves are unsupported only in plan view. Bottles have necks, labels and foil.
 R=rng('gantry',f.a,l,z,rows,style)
 ma='pub_stain';H=z+h
 r0=(r-l)/max(1,round((r-l)/1.1))
 n=round((r-l)/r0)
 f.block(l-.064,r+.069,z-.041,H+.069,-.073,.004,'pub_mirror'if style=='bar'else 'pub_tavern')
 for u in seq(l,r,n):f.block(u-.032,u+.032,z-.071,H+.049,-.052,depth,ma)
 for j in range(rows+1):
  y=z+j*h/rows
  f.block(l-.086,r+.086,y-.038,y,-.018,depth,ma)
  f.block(l-.078,r+.078,y-.039,y-.012,depth,depth+.016,'pub_brass')
  if j==rows:break
  if style=='bar':
   low='Malt Shovel' in f.m.path or 'weavers' in f.m.path or 'Enoteca' in f.m.path
   f.block(l+.034,r-.035,y+.021,y+.064,.008,.024,'pub_elm'if low else 'lampglow')
   # The pump house was photographed with one uninterrupted strip per shelf.
   if continuous:
    f.block(l+.032,r-.034,y+h/rows-.078,y+h/rows-.043,.057,depth-.11,'neon')
   for i in range(0 if continuous else n):
    if low and i%3==0 and j%2:continue
    f.block(l+.032+i*r0,l+(i+1)*r0-.034,y+h/rows-.078,y+h/rows-.043,.057,depth-.11,'lampglow'if low else'neon')
  for k in range(n):
   count=max(3,round(budget*r0));x=l+r0*k
   for u in range(count):
    if R.random()<.097:continue
    b=x+.085+(r0-.166)*(u+.5)/count+R.uniform(-.009,.009);d=R.uniform(.123,depth-.071)
    m=f.m;p=f.at(b,d)
    if style=='books':
     col=R.choice(['claret','blue','ochrewood','olive','paper','pub_port','pub_toffee','navy','pub_sage'])
     w=(r0-.166)/count;size=h/rows*R.uniform(.47,.911)
     f.block(b-w*.451,b+w*.45,y,y+size,.112,depth-.044,col,R.uniform(.7,1.09))
     if detail>0:
      for v in [size*.173,size*.662,size*.841]:f.block(b-w*.416,b+w*.408,y+v-.006,y+v+.008,depth-.055,depth-.04,'pub_gilt')
     continue
    ma1=R.choice(['pub_porter','pub_lager','pub_gin','pub_merlot','pub_porter','bottle','pub_lager'])
    lab=R.choice(['card','pub_ticket','linen','navy','paper','pub_cream','claret','blackroom','linen'])
    size=min(.389,h/rows*.874)*R.uniform(.674,1.049)
    bottle(m,p,y+.004,size,ma1,lab,detail)
    if detail:
     m.cyl(p,y+size*.581,y+size*.625,size*.124,R.choice(['ivory','pub_ticket','navy']),8)
     if u%3==0:m.cyl(p,y+size*.914,y+size*1.046,size*.067,'claret',7)
def lantern(m,p,z,s=.243,ma='graphite',burn='lampglow',lit=0):
 m.cyl(p,z,z+.085*s,.245*s,ma,4,phase=.7854)
 m.cyl(p,z+.065*s,z+.624*s,.116*s,burn,10)
 for a in [.7854,2.356,3.927,5.498]:m.cyl(xyplus(p,a,.224*s),z+.055*s,z+.721*s,.015*s,ma,5)
 m.lathe(p,[(z+y*s,k*s)for y,k in [(.667,.276),(.71,.261),(.816,.102),(.877,.102),(.888,.067)]],ma,4,phase=.7854)
 m.pipe([(p[0]+.106*s*cos(a),p[1],z+s*(.91+.116*sin(a)))for a in seq(0,pi,11)],.012*s,ma,5)
 if lit:m.out.light(m.path,'Votive',(*p,z+s*.391),[1,.393,.116],lit,.059)
def board(f,x,d,z,w,h,lines,wood='pub_tavern',bg='pub_blackboard',ink='ivory',size=.062):
 f.block(x-w*.5,x+w*.5,z,z+h,d-.048,d,bg)
 t=.044*w/.701
 f.windowframe(x,z-.013,w+.022,h+.024,t,d-.061,d+.014,wood,.893)
 for k,line in enumerate(lines):
  if not line:continue
  s,z1,m,font=(line,1,ink,'roman')if type(line) is str else line
  y=z+h-(k+1.097)*h/(len(lines)+1.11)
  width=min(w*.835,z1*size*len(s)*.797)
  if s=='-':f.block(x-w*.29,x+w*.29,y-.003,y+.003,d,d+.004,m);continue
  f.sign(s,x,d+.006,y,width,z1*size,m,font=font,extrude=.0012,tracking=1.049)
def easel(f,x,d,z,lines,w=.619,h=1.015,wood='pub_tavern',size=.062):
 b=f.sub(x-w*.5,x+w*.5,d)
 for a in [.018,b.L-.019]:
  b.rod((a,0,z),(a,.002,z+h+.024),.032,wood,4,square=True)
  b.rod((a,-.526,z),(a,-.049,z+h+.024),.033,wood,4,square=True)
  b.rod((a,-.284,z+.471),(a,0,z+.488),.009,'brass',5)
 b.block(0,b.L,z+.933*h,z+1.02*h,-.134,.027,wood)
 board(b,b.L*.5,.035,z+.126,w,h-.133,lines,wood,size=size)
def shutter(f,l,r,z,h,wood='pub_ink',sgn=1,handle=True):
 width=r-l;g=f.m;v=.103;back=.044
 f.block(l,r,z,h,back,v,wood)
 for i in range(max(5,round(width/.127))):
  n=max(5,round(width/.127));a=l+i/n*width;b=a+width/n
  f.block(a+.002,b-.002,z,h,v-.028,v+.006,wood,1+.135*sin(22*i),.08)
 f.windowframe((l+r)*.5,z,width,h-z,.078,v-.006,v+.054,wood)
 mid=.563*h+.437*z
 for a,b in [(z+.119,mid-.166),(mid+.089,h-.094)]:
  A=l+.066 if sgn>0 else r-.066;B=l+r-A
  f.beam((A,a),(B,b),v+.003,v+.044,.089,wood)
  for k in [a-.026,b+.002]:
   f.block(l+.067,r-.067,k-.048,k+.026,v+.003,v+.053,wood)
   for u in [A,B]:f.rod((u,.118,k),(u,.178,k),.012,'rail',6)
 for y in (z+.218,mid,h-.202):
  end=r if sgn>0 else l
  f.block(end-.046,end+.042,y-.079,y+.062,.096,.153,'iron')
  g.cyl(f.at(end,.123),y-.091,y+.107,.026,'graphite',8)
 if handle:
  u=l+.077 if sgn>0 else r-.077;y=z+1.056
  f.rod((u,v,y),(u,.221,y),.021,'iron')
  g.ball(f.pos(u,.214,y),.048,'pewter',9,5)
def awning(f,l,r,z,d=.818,drop=.27,ma='pub_awning',valance=.191):
 f.block(l-.084,r+.087,z-.044,z+.087,-.013,.212,'iron')
 for u in [l+.069,r-.073]:
  f.rod((u,.043,z-.643),(u,d-.046,z-drop-.033),.022,'graphite',6)
  f.rod((u,.042,z-.036),(u,d,z-drop),.018,'graphite',6)
  f.m.face([f.pos(u,.097,z),f.pos(u,d,z-drop),f.pos(u,d,z-drop-valance),f.pos(u,.106,z-drop-valance-.021)],ma)
 for i,pt in enumerate([0,.249,.49,.727,1]):
  if not i:prev=0;continue
  def c(u,k):return f.pos(u,.064+k*(d-.064),z-drop*k-.027*sin(k*pi))
  f.m.face([c(l,prev),c(l,pt),c(r,pt),c(r,prev)],ma)
  prev=pt
 f.block(l,r,z-drop-valance,z-drop,d-.019,d,ma)
 f.rod((l,d,z-drop-valance),(r,d,z-drop-valance),.014,ma,6)
def floral(m,p,z,s=1.,ma='pub_holly',pot='pub_ink',branches=11,bloom=None):
 R=rng('topiary',p,z)
 h=.447*s
 if pot:
  m.lathe(p,[(z+a*s,b*s)for a,b in [(0,.144),(.025,.159),(.377,.235),(.381,.256),(.442,.252),(.447,.223),(.396,.218)]],pot,12)
  m.cyl(p,z+h-.049,z+h-.041,.219*s,'soot',12)
 else:h=0
 for i in range(branches):
  a=i*5.818+.227;rad=s*R.uniform(.087,.355);t=R.uniform(.347,.996)*s
  base=(*xyplus(p,a,.063*s),z+h-.071*s)
  peak=(*xyplus(p,a,rad),z+h+t)
  m.rod(base,peak,.009*s,'pub_tavern',4,r2=.003*s)
  for k in range(R.randint(6,11)):
   u=R.uniform(.12,1.);v=R.uniform(0,tau);w=R.uniform(.077,.201)*s
   q=lerp(base,peak,u)
   end=(*xyplus(q,v,w),q[2]+w*R.uniform(-.62,1.171))
   root=lerp(q,end,.46);r=w*.237
   b=(*xyplus(root,v-pi/2,r),root[2]+.018*s);c=(*xyplus(root,v+pi/2,r),root[2]+.013*s)
   tint=R.uniform(.58,1.628)
   m.face([q,b,end],ma,tint);m.face([end,c,q],ma,tint*.937)
   if bloom and k<2:m.ball(end,w*.126,bloom if isinstance(bloom,str) else R.choice(bloom),5,3,rz=w*.107)
