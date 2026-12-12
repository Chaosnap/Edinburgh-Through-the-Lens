"""Close furniture, architectural ironwork, pend vaults and contemporary infill."""
from craft import *
from stone import *
from joinery import *
from roofscape import finial
from streets import grade
def lamp(f,x,z,d=.84,ma='iron',scale=1,lit=True,power=0,address='gaslight'):
 # A four-sided Edinburgh street lantern, hung on a scroll and borne from below.
 s=scale
 def k(a,h):return x,d+a*s,z+h*s
 def fpt(a,h):return f.pos(*k(a,h))
 f.block(x-.058*s,x+.058*s,z-.61*s,z+.107*s,-.042,.11,ma)
 for i in [-.538,.035]:f.rod((x,.088,z+i*s),(x,.154,z+i*s),.032*s,'brass',9)
 f.rod((x,.076,z-.081*s),k(.004,-.081),.033*s,ma,10)
 f.rod((x,.088,z-.54*s),k(-.018,-.084),.021*s,ma,8)
 f.m.pipe([fpt(.151*cos(a)-.315,.137*sin(a)-.233) for a in seq(-pi*.512,pi*1.45,15)],.013*s,ma,8)
 pt=f.at(x,d);ph=f.angle+pi*.25
 def lat(pr,mat,n=4):
  f.m.lathe(pt,[(z+a*s,b*s)for a,b in pr],mat,n,phase=ph)
 lat([(-.168,.038),(-.133,.072),(-.087,.063),(.002,.048),(.055,.139),(.09,.247),(.119,.241)],ma,10)
 lat([(.105,.182),(.59,.281)],'lampglow' if lit else 'glazing')
 for j in range(4):
  a=ph+j*pi*.5
  f.m.rod((*xyplus(pt,a,.188*s),z+.082*s),(*xyplus(pt,a,.293*s),z+.607*s),s*.015,ma,8)
 lat([(.068,.173),(.078,.207),(.112,.204)],ma)
 lat([(.57,.290),(.58,.324),(.612,.32),(.633,.366),(.667,.372),(.699,.244),(.784,.112)],ma)
 lat([(.777,.093),(.806,.129),(.853,.135),(.868,.081),(.884,.098),(.921,.057),(.95,.042)],ma,12)
 f.m.ball((*pt,z+.965*s),.047*s,'brass' if ma=='rail' else ma,10,5)
 if power:f.m.out.light(f.m.path,address,fpt(.028,.302),[1,.49,.192],power,.303)
def cornice_light(f,x,z,d=.56,scale=1,ma='iron',lit=True):
 s=scale;pt=f.at(x,d)
 f.rod((x,.02,z-.06*s),(x,.132,z-.06*s),.086*s,ma,12)
 path=[f.pos(x,.074,z-.06*s),f.pos(x,d-.295*s,z+.04*s)]
 path.extend(f.pos(x,d-.145*s+.145*s*cos(t),z+.046*s+.11*s*sin(t))for t in seq(pi*.965,.02,9))
 path.append(f.pos(x,d,z-.072*s))
 f.m.pipe(path,.016*s,ma,7)
 f.m.lathe(pt,[(z+h*s,r*s)for h,r in [(-.15,.15),(-.143,.159),(-.129,.161),(-.077,.063),(-.013,.049),(-.003,.03)]],ma,13)
 f.m.cyl(pt,z-.161*s,z-.149*s,.131*s,'downlight' if lit else 'ivory',12)
def bracket(f,x,z,out=.988,h=.74,ma='iron',ornate=True):
 f.block(x-.048,x+.048,z-h,z+.13,-.06,.124,ma)
 f.block(x-.023,x+.023,z-.041,z+.036,.029,out+.045,ma)
 f.rod((x,.104,z-h+.11),(x,out-.088,z-.04),.022,ma,8)
 f.m.ball(f.pos(x,out+.061,z),.052,ma,9,5)
 if ornate:
  for a,b,r in [(.23,.21,.183),(.536,.119,.09),(.14,.467,.077)]:
   q=seq(-pi*.6,pi*2.62,22)
   f.m.pipe([f.pos(x,(a+r*(1-j/26)*cos(t))*out,z-(b+r*(1-j/26)*sin(t))*h/.74) for j,t in enumerate(q)],.013,ma,6)
def balcony(f,l,r,z,depth=.77,height=1.04,ma='iron',detail=1,stone='dressdark',braced=True):
 f.block(l-.077,r+.077,z-.19,z,-.232,depth+.084,stone,.9,.231)
 f.block(l-.032,r+.032,z,z+.028,-.061,depth+.043,'zinc')
 if braced:
  for p in seq(l+.142,r-.142,max(1,int((r-l)/1.24))):
   f.section(p-.08,p+.08,[(-.076,z-.705),(.075,z-.668),(depth*.35,z-.431),(depth-.056,z-.24),(depth-.006,z-.169),(-.076,z-.154)],stone,.73,.251)
 for g in [Wall(f.m,f.at(l,.023),f.at(l,depth)),f.sub(l,r,depth),Wall(f.m,f.at(r,depth),f.at(r,.023))]:
  railing(g,z,height,ma,detail)
def railing(f,z,h=1.02,ma='iron',detail=1,pitch=.128):
 for y,b in [(.121,.022),(h-.141,.021),(h,.029)]:
  f.block(-.026,f.L+.022,z+y-b,z+y+b,-b,b,ma)
 n=max(2,round(f.L/pitch))
 for j,u in enumerate(seq(0,f.L,n)):
  special=j in (0,n) or j%8==0
  r=.024 if special else .0113
  f.rod((u,0,z if special else z+.103),(u,0,z+h),r,ma,6 if detail else 4,square=not special)
  if special:
   f.m.ball(f.pos(u,0,z+h+.055),r*2.16,ma,8,4)
   f.m.cyl(f.at(u),z-.01,z+.061,.052,ma,8)
  if j<n and detail:
   c=u+f.L/(2*n);R=f.L/(2*n)*.973
   f.tube(ngon(c,z+h-.068,R,10),0,.0088,ma,5,closed=True)
   if detail>1:
    a=c-R*.82;b=c+R*.82
    f.tube([(a,z+.21),(b,z+.42),(a,z+.70)],0,.0081,ma,5)
    f.tube([(b,z+.21),(a,z+.42),(b,z+.70)],0,.0081,ma,5)
def pend(out,path,a,b,w,low,high,clear=2.73,arch=.56,ma='whinstone',lights=True):
 # a and b are the two door centres. Rooms above the bore are modelled by caller.
 with out.begin(path,'Pend  ·  stone soffit and passage lamps') as m:
  f=m.wall(a,b)
  for sign in [-1,1]:
   d=sign*w*.5
   m.face([f.pos(0,d,low-.28),f.pos(f.L,d,high-.28),f.pos(f.L,d,high+clear+.033),f.pos(0,d,low+clear+.033)],ma,.83,.32)
  curve=arc(0,clear,w*.5,24,rz=arch)
  for (x,z),(u,h) in zip(curve,curve[1:]):
   m.face([f.pos(0,x,z+low),f.pos(f.L,x,z+high),f.pos(f.L,u,h+high),f.pos(0,u,h+low)],ma,.63,.18)
  for s in [.14,.5,.86]:
   d=f.L*s;k=low+(high-low)*s
   for x in [-w/2,w/2]:f.block(d-.104,d+.105,k-.142,k+clear,min(x,x*.92),max(x,x*.92),'grime',.86,.23)
   for (x,z),(u,h) in zip(curve,curve[1:]):
    m.face([f.pos(d-.122,x*.92,k+z-.071),f.pos(d+.122,x*.92,k+z-.071),f.pos(d+.122,u*.92,k+h-.071),f.pos(d-.122,u*.92,k+h-.071)],'grime',.91,.22)
  if lights:
   for s in [.26,.74]:
    k=f.L*s;z=low+(high-low)*s+clear+arch
    m.cyl(f.at(k),z-.074,z,.19,'iron',14)
    m.cyl(f.at(k),z-.112,z-.074,.141,'downlight',14)
    out.light(path,'Light under the pend',f.pos(k,0,z-.274),[1,.596,.307],42,.237)
def arch_trim(f,x,base,w,low,rise,ma='dressdark',size=.39,detail=1):
 h=base+low
 A=arc(x,h,w*.5,17,rz=rise)
 B=arc(x,h,w*.5+size,17,rz=rise+size)
 voussoirs(f,A,B,ma,.078,-.33,.92,.082)
 f.tube(arc(x,h,w*.5+.043,20,rz=rise+.046),.075,.043,ma,7)
 for sign in [-1,1]:
  a=x+sign*w*.5
  b=a+sign*size
  r=max(2,round(low/.42))
  for i in range(r):
   f.block(min(a,b),max(a,b),base+low*i/r-.002,base+low*(i+1)/r-.005,-.335,.068,ma,.812+.071*cos(i*4.78),.111)
  mould(f,min(a,b)-.056,max(a,b)+.056,h-.144,.75,ma,.052,'string')
  if detail:f.rod((a+sign*.041,.064,base),(a+sign*.041,.064,h),.046,ma,8)
def framed_glass(f,a,b,z,h,div=3,ma='black',material='glazing',setback=-.156,depthbox=False,split=None):
 # Actual recessed metal section, intermediate transoms and a separate pane.
 t=.048 if h-z<3.2 else .072;d=setback
 R=rng(f.a,a,b,z,div)
 f.windowframe((a+b)/2,z,b-a,h-z,t,d-.083,d+.041,ma)
 for i in range(div):
  l=a+i*(b-a)/div;r=l+(b-a)/div
  if i:f.block(l-.023,l+.023,z,h,d-.04,d+.052,ma)
  if depthbox:shadowbox(f,l,r,z,h,R,R.random()<.06,1,d-.08)
  f.panel(l+.01,r-.01,z+.014,h-.014,d-.026+R.uniform(-.007,.006),'window' if depthbox else material,R.uniform(.71,1.31))
 if split:
  for p in split:f.block(a,b,p-.025,p+.025,d-.04,d+.043,ma)
def seam(f,z,h,openings=(),ma='patent',material='glazing',width=.498,tone=.94,flush=0,rails=False):
 # Standing seam zinc, physical joints and deep window returns, optional terrace.
 skin=box(0,z,f.L,h)
 holes=unary_union([box(l,a,r,b) for l,r,a,b,n in openings])
 if openings:skin=skin.difference(holes)
 f.poly(skin,-.271+flush,flush,ma,tone,.128)
 num=max(1,round(f.L/width))
 for x in seq(.022,f.L-.021,num):
  for p in get_parts(LineString([(x,z),(x,h)]).difference(holes)):
   if p.geom_type=='LineString' and p.length>.05:
    a,b=p.bounds[1],p.bounds[3]
    f.block(x-.0075,x+.0075,a,b,flush-.008,flush+.024,ma,.94,.137)
 for l,r,a,b,n in openings:
  framed_glass(f.sub(0,f.L,flush),l,r,a,b,n,'graphite',material,-.112,False)
  f.block(l-.054,r+.054,a-.039,a+.013,flush-.177,flush+.057,'graphite')
  if rails and r-l>1.6:
   f.block(l,r,a-.07,a+.047,flush-.046,flush+.258,'iron')
   f.block(l+.012,r-.012,a+.025,a+1.061,flush+.211,flush+.238,'canopy')
   f.block(l-.01,r+.01,a+1.047,a+1.08,flush+.204,flush+.25,'chrome')
 f.band(h-.083,.098,.041+flush,'zinc',back=flush-.27)

def tympanum(f,l,r,z,peak,ma='dress',d=0,project=.326,style='triangle',detail=1,blank=False):
 span=r-l;x=.5*(l+r);rise=peak-z
 scale=min(1.28,span/4.42+.297)
 if style=='triangle':p=[(r,z),(x,peak),(l,z)]
 else:p=arc(x,z,span/2,17,pi*.157,pi*.843,rz=rise/(1-sin(pi*.157)))
 if style!='triangle':
  p=[(x+(u-x)/cos(pi*.157),z+(v-z)-rise*sin(pi*.157)/(1-sin(pi*.157)))for u,v in p]
 f.extrusion(p,d-.059,d+project*.532,ma,.923,.21)
 for a,b in zip(p,p[1:]):
  f.beam(a,b,d+project*.471,d+project,.163*scale,ma,.96,.18)
  f.beam((a[0],a[1]+.084*scale),(b[0],b[1]+.084*scale),d+project*.708,d+project+.061,.104*scale,'coping',.89,.215)
  if detail:
   f.beam((a[0],a[1]-.121*scale),(b[0],b[1]-.121*scale),d+project*.45,d+project*.77,.055*scale,ma,.84,.185)
 if not blank:
  mould(f,l-.063,r+.063,z-.243*scale,scale,ma,d+project*.489,'string')
 if detail and span>2.8 and rise>.6:tooth(f,l+.067,r-.067,z-.278*scale,max(5,int(span/.171)),ma,.112,.148,d+project*.332)
def dressed_band(f,z0,z1,holes,ma='dress',step=.452,front=0,tone=1,rich=1):
 # Square-edged ashlar, deeply channelled horizontal joints, cut at openings.
 R=rng('courses',f.a,z0)
 skin=box(0,z0,f.L,z1).difference(unary_union(holes))
 f.poly(skin,-.493+front,front-.058,ma,tone*.63,.183)
 n=max(1,round((z1-z0)/step))
 for j in range(n):
  z=z0+(z1-z0)*j/n;h=z0+(z1-z0)*(j+1)/n
  v=box(0,z+.015,f.L,h-.012).intersection(skin)
  if v.is_empty:continue
  if rich:
   l=0
   while l<f.L-.01:
    r=l+R.uniform(.966,1.505)
    if r>f.L-.46:r=f.L
    p=v.intersection(box(l+.002,z,r-.002,h))
    if not p.is_empty:stoneface(f,p,ma,R,tone*R.uniform(.866,1.053),R.uniform(.045,.213),None,True,front,False)
    l=r
  else:f.poly(v,front-.121,front,ma,tone*R.uniform(.85,1.043),R.uniform(.115,.214))
def lantern_post(m,p,z,h=2.45,s=.88,ma='iron',lit=True,power=0):
 m.lathe(p,[(z+a,r*s)for a,r in [(0,.182),(.094,.191),(.134,.167),(.17,.127),(.573,.121),(.647,.098),(.713,.118),(.797,.057),(h-.191,.048),(h-.152,.067),(h-.115,.062),(h-.083,.041),(h,.057),(h+.102,.136)]],ma,12)
 if power:m.out.light(m.path,'Court lantern',(*p,z+h+.324*s),[1,.536,.251],power,.233)
 def body(profile,mat,n=4):
  m.lathe(p,[(z+h+y*s,r*s) for y,r in profile],mat,n,phase=pi/4)
 body([(.052,.156),(.079,.225),(.11,.219)],ma)
 body([(.096,.179),(.601,.293)],'lampglow' if lit else 'glazing')
 for j in range(4):
  a=pi/4+j*pi*.5
  m.rod((*xyplus(p,a,.19*s),z+h+.092*s),(*xyplus(p,a,.304*s),z+h+.605*s),.017*s,ma,8)
 body([(.58,.309),(.626,.313),(.642,.376),(.671,.371),(.746,.171),(.809,.084)],ma)
 body([(.773,.086),(.811,.142),(.867,.125),(.899,.088),(.962,.036)],ma,12)
 m.ball((*p,z+h+.968*s),.049*s,ma,9,5)
def banner(f,x,z,d,length,width=.73,style='saltire'):
 # Closed flagpole and fine double-sided cloth with corresponding stitched colour panels.
 bottom=f.pos(x,d,z);top=f.pos(x-.44,d+length*.78,z+length)
 f.rod((x-.09,d-.032,z-.211),(x+.08,d-.032,z+.154),.067,'brass',9)
 f.m.rod(bottom,top,.026,'pewter',9,r2=.017)
 f.m.ball(top,.062,'gold',10,5)
 def p(u,v):
  X=x-.44*(1-u*.63)+v*width*(.389+u*.036)+.102*sin(v*4.721-u*2.925)*v
  D=d+length*.78*(1-.63*u)+width*v*.723+.152*sin(v*5.71+u*2.6)*v
  Z=z+length*(1-u*.63)-width*v*(1.057+.079*sin(u*5.24-v*3.54))-.115
  return f.pos(X,D,Z)
 n=19;m=13
 for j in range(n):
  for k in range(m):
   u=(j+.5)/n;v=(k+.5)/m
   ma='naval'
   diagonal=min(abs(u-v),abs(1-u-v))
   if diagonal<.101:ma='signwhite'
   if style=='union':
    if diagonal<.037:ma='red'
    if abs(u-.5)<.181 or abs(v-.5)<.116:ma='signwhite'
    if abs(u-.5)<.105 or abs(v-.5)<.069:ma='red'
   f.m.face([p(a/n,b/m)for a,b in [(j,k),(j+1,k),(j+1,k+1),(j,k+1)]],ma)
