"""Small-scale modelling of the Edinburgh arms and allegorical groups.
PMSA EDIN0035 and related records. Forms simplified for stonework high above the pavement.
"""
from orders import *
def effigy(f,x,d,z,s,ma='grime',sign=1,sitting=False,crown=False):
 # Clothed allegorical figures. Each profile is laid out relative to a 1.8 m figure.
 m=f.m
 def p(a,b,c):return f.pos(x+a*s*sign,d+s*b,z+c*s)
 def orb(a,b,c,r,h=None,n=9):m.ball(p(a,b,c),s*r,ma,n,5,.84,.217,rz=h*s if h else None)
 def limb(u,v,r,t):m.rod(p(*u),p(*v),r*s,ma,9,.841,.207,r2=t*s)
 def rings(vs,n=18,k=.145):
  rs=[]
  for j,(u,v,h,rx,ry) in enumerate(vs):
   R=[]
   for a in seq(0,tau,n)[:-1]:
    rho=1+k*(cos(a*8+h)+.32*sin(a*5-h*.34))
    R.append(p(u+rx*rho*cos(a),v+ry*rho*sin(a),h))
   rs.append(R)
  start=len(m.f)
  m.shell(rs,ma,.869,.23,reverse=sign>0)
  m.round.append((start+1,len(m.f)-1))
 dz=-.293 if sitting else .0
 if sitting:
  f.block(x-.237*s,x+.235*s,z-.05*s,z+.558*s,d-.195*s,d+.091*s,ma,.843,.268)
  rings([(.498,.128,.029,.375,.165),(.481,.113,.113,.333,.156),(.409,.059,.31,.26,.142),(.276,.034,.442,.233,.142),(.148,.044,.513,.31,.21),(.097,.064,.615,.273,.193),(.024,.018,.71,.209,.138),(.013,.024,.804,.168,.125)],22)
  for a in [.051,.157,.238,.367]:
   m.pipe([p(a*.68,.154,.699),p(.31+a*.473,.167,.524),p(.343+a*.48,.196,.334),p(.407+a*.71,.258,.076)],.024*s,ma,7)
 else:
  rings([(-.035,.0,0,.325,.214),(-.027,-.017,.096,.302,.237),(-.032,.0,.217,.249,.19),(-.057,.0,.522,.184,.167),(-.026,.0,.76,.195,.167),(.023,.0,.929,.212,.151),(.019,.011,1.079,.157,.132)],24,.158)
  for a in [-.2,-.12,-.066,.001,.056,.109,.168]:
   m.pipe([p(a*.75,.139,.961-abs(a)*.38),p(a*.88-.043,.171,.648),p(a-.027,.201,.29),p(a*1.22-.032,.233,.053)],.014*s,ma,6)
  for a in [-.094,.118]:orb(a,.164,.064,.088,.066)
 rings([(.034,.018,.906+dz,.206,.162),(.028,.008,1.048+dz,.166,.126),(.011,.0,1.164+dz,.164,.137),(-.026,.039,1.272+dz,.193,.159),(-.023,.025,1.377+dz,.221,.143),(-.022,.008,1.476+dz,.219,.118),(-.042,.0,1.508+dz,.118,.095)],n=16,k=.058)
 for j in range(4):
  m.pipe([p(-.148,.075,1.484+dz),p(-.081,.186,1.362+dz-j*.057),p(.093,.166,1.249+dz-j*.056),p(.197,.063,1.211+dz-j*.041)],.026*s,ma,6)
 limb((-.023,0,1.465+dz),(-.028,.027,1.61+dz),.089,.068)
 # Head, bun, sides, brow and small broken nose.
 orb(-.017,.021,1.687+dz,.113,.153,12)
 orb(-.059,-.047,1.748+dz,.119,.113)
 orb(-.019,.041,1.627+dz,.091,.105)
 for side in [-1,1]:
  for h in [1.585,1.643,1.687,1.742]:
   orb(-.047+side*.096,.003,h+dz,.044,.06,6)
  limb((-.023+side*.078,.101,1.712+dz),(-.01,.132,1.697+dz),.019,.021)
 limb((-.004,.126,1.704+dz),(.011,.155,1.63+dz),.018,.024)
 if crown:
  m.lathe(p(-.022,.004,0)[:2],[(z+(h+dz)*s,r*s)for h,r in [(1.746,.125),(1.783,.154),(1.839,.118),(1.875,.096),(1.922,.052)]],ma,11)
  for j in range(8):
   a=j*tau/8;u=-.022+.123*cos(a);v=.111*sin(a)
   limb((u,v,1.78+dz),(u+.031*cos(a),v+.031*sin(a),1.905+dz),.043,.024)
 for side in [-1,1]:
  a=(-.01+side*.201,.008,1.419+dz)
  b=(side*.295,.082,1.118+dz)
  c=(side*.329,.245,1.231+dz if side<0 else .994+dz)
  if sitting and side>0:b=(.16,.156,1.131+dz);c=(.354,.138,.999+dz)
  if sitting and side<0:b=(-.335,.037,1.208+dz);c=(-.363,.171,1.421+dz)
  orb(*a,.096,.129);limb(a,b,.101,.066)
  orb(*b,.07);limb(b,c,.069,.044)
  orb(*c,.062,.081)
def hind(f,x,d,z,s,ma):
 def p(a,b,c):return f.pos(x+a*s,d+b*s,z+c*s)
 def rod(a,b,r,t):f.m.rod(p(*a),p(*b),r*s,ma,8,.879,.172,r2=t*s)
 def ball(a,r,h=None):f.m.ball(p(*a),r*s,ma,9,5,.851,.211,rz=(h or r)*s)
 rod((.11,.0,.416),(-.105,.02,.776),.181,.145)
 ball((.143,.0,.439),.182,.201)
 ball((-.12,.03,.79),.135,.163)
 rod((-.104,.007,.741),(-.146,.07,1.174),.131,.073)
 ball((-.166,.076,1.18),.092,.127)
 rod((-.175,.112,1.201),(-.307,.124,1.116),.071,.046)
 for t in [-1,1]:
  rod((-.136,.071+t*.03,1.246),(-.059,.044+t*.093,1.413),.042,.021)
  a=(-.125,t*.094,.791);b=(-.245,t*.097,.625);c=(-.427,t*.059,.761+t*.071)
  rod(a,b,.061,.037);rod(b,c,.038,.022);ball(c,.035)
  a=(.126,t*.073,.411);b=(.235+t*.074,t*.058,.202);c=(.161+t*.128,t*.081,.016)
  rod(a,b,.104,.037);rod(b,c,.044,.024);ball(c,.033)
def arms(f,x,z,d,s=1,ma='dressdark',crown=True,words=True):
 f.block(x-1.239*s,x+1.24*s,z-.073*s,z+.111*s,d-.191*s,d+.141*s,ma,.861,.196)
 f.block(x-.573*s,x+.573*s,z+.051*s,z+.326*s,d-.203*s,d+.119*s,ma,.914,.158)
 shield(f,x,z+.676*s,d+.176*s,.838*s,.966*s,ma)
 effigy(f,x-.744*s,d,z+.062*s,.794*s,ma,-1,True)
 hind(f,x+.737*s,d,z+.087*s,s,ma)
 for sign in [-1,1]:
  scroll(f,x+.478*s*sign,z+.193*s,d+.096*s,.173*s,ma,sign=sign)
  ivy(f,x+1.066*s*sign,d-.013*s,z+.041*s,.405*s,.412*s,ma,sign)
 if crown:
  f.m.cyl(f.at(x,d+.124*s),z+1.094*s,z+1.307*s,.227*s,ma,12)
  for i in range(8):
   a=tau*i/8
   f.m.cyl(f.at(x+.204*s*sin(a),d+(.124+.199*cos(a))*s),z+1.247*s,z+1.422*s,.054*s,ma,5)
  f.rod((x,d+.153*s,z+1.382*s),(x,d+.153*s,z+1.819*s),.023*s,'copper',7)
  f.rod((x-.134*s,d+.153*s,z+1.738*s),(x+.134*s,d+.153*s,z+1.738*s),.021*s,'copper',7)
  f.tube(arc(x,z+1.635*s,.21*s,12,pi*1.099,pi*1.905),d+.166*s,.03*s,'copper',7)
  f.tube(ngon(x,z+1.871*s,.057*s,12),d+.152*s,.014*s,'copper',7,closed=True)
 if words:
  f.sign('NISI  DOMINUS  FRUSTRA',x,d+.151*s,z+.031*s,1.544*s,.107*s,'dress',font='carved',extrude=.013)
