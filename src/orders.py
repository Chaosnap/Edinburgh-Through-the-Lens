"""Carved acanthus, bases, consoles and applied stone sculpture."""
from details import *
def urn(m,p,z,h=.961,ma='dressdark',n=12):
 profile=[(0,.163),(.064,.165),(.091,.122),(.114,.101),(.172,.078),(.226,.144),(.257,.137),(.274,.168),(.314,.198),(.35,.202),(.374,.19),(.468,.164),(.531,.111),(.553,.139),(.582,.146),(.601,.122),(.632,.156),(.652,.151),(.691,.116),(.733,.071),(.77,.042),(.806,.07),(.875,.058),(.918,.085),(.956,.044),(1,.007)]
 m.lathe(p,[(z+v*h,r*h)for v,r in profile],ma,n,.89,.162)
 for a in seq(0,tau,10)[:-1]:
  m.pipe([(*xyplus(p,a,r*h),z+y*h)for r,y in [(.132,.221),(.204,.322),(.16,.442),(.11,.53)]],.015*h,ma,5)
def ivy(f,x,d,z,w,h,ma,flip=1,tone=.9,detail=1):
 # Ridged blades, bent towards and over the abacus.
 rings=[]
 for y,u,r,k in [(0,0,.12,0),(.28,.09,.35,.02),(.57,-.04,.51,.107),(.728,.108,.431,.142),(.93,.024,.309,.26),(1,-.063,.018,.291)]:
  rings.append([f.pos(x+w*(u*flip+s*r),d+(k+b)*h,z+y*h)for s,b in [(-1,-.024),(0,.031),(1,-.024)]])
 f.m.shell(rings,ma,tone,.158,False,False)
 if detail:
  f.m.pipe([v[1]for v in rings],max(.009,w*.052),ma,5,tone*.877,.202)
def scroll(f,x,z,d,r,ma='dressdark',detail=1,sign=1,angle=0):
 # Reverse scroll with a raised rim and central boss.
 def path(a):
  R=r*(.122+(a+pi*.3)/(tau*1.24)*.872)
  return (x+sign*R*cos(angle+a),z+R*sin(angle+a))
 arc1=[path(a)for a in seq(-.3*pi,tau*1.076,27)]
 f.rod((x,d-.067,z),(x,d+.011,z),r*.963,ma,14,.816,.205)
 f.tube(arc1,d+.035,r*.128,ma,6,.834,.18)
 f.m.ball(f.pos(x,d+.046,z),r*.204,ma,7,4)
def order(f,x,z,h,width=.74,d=.206,ma='dress',style='corinthian',engaged=False,detail=1):
 m=f.m;p=f.at(x,d);r=width/2;s=width/.757
 base=z+.723*s
 head=z+h-.85*s
 if head<base+.15:head=base+.15
 if engaged:
  f.block(x-r,x+r,base-.14,head+.017,d-r-.077,d+r,ma,.988,.153)
  f.block(x-r*1.08,x+r*1.08,z,base+.09,d-r-.061,d+r*1.142,ma,.843,.245)
 else:
  f.block(x-r*1.371,x+r*1.371,z,z+.22*s,d-r*1.223,d+r*1.253,ma,.82,.239)
  m.lathe(p,[(z+y*s,r*q)for y,q in [(.19,1.26),(.247,1.287),(.309,1.19),(.323,1.207),(.412,1.226),(.472,1.145),(.508,1.016),(.577,.947),(.62,1.04),(.645,1.126),(.684,1.12),(.737,1.012)]],ma,20,.85,.193)
  m.lathe(p,[(base-.033,r*1.016),(base+.093,r*.989),(base+(head-base)*.39,r*.967),(head,r*.882)],ma,20,.982,.155)
  if detail and style=='corinthian':
   for a in seq(f.angle+pi*.92,f.angle+2.08*pi,12):
    m.rod((*xyplus(p,a,r*.961),base+.101*s),(*xyplus(p,a,r*.853),head-.022*s),.022*s,'stug',6,.858,.116,r2=.017*s)
 m.lathe(p,[(head+s*y,r*q)for y,q in [(-.076,.907),(-.026,1.071),(.055,1.087),(.11,.942),(.24,.967),(.441,1.085),(.642,1.295),(.673,1.34)]],ma,16,.912,.17)
 for y,q in [(.621,1.28),(.733,1.369),(.814,1.493)]:
  f.block(x-r*q,x+r*q,head+y*s,head+(y+.088)*s,d-r*q,d+r*q,ma,.958,.118)
 if detail and style in ('corinthian','composite'):
  for n in range(6):
   a=f.angle+pi*1.02+pi*n*.188
   b=xyplus(p,a,r*.973)
   g=Wall(m,b,xyplus(b,a+pi/2,.76))
   ivy(g,.0,.0,head+.069*s,.354*s,.416*s,ma,1,.872,0)
   if n!=5:ivy(g,.125*s,.032*s,head+.147*s,.265*s,.467*s,ma,-1,.986,1)
  for sign in [-1,1]:scroll(f,x+r*.964*sign,head+s*.489,d+r*1.126,.136*s,ma,1,sign)
  carved_roundel(f,x,d+1.294*r,head+.519*s,.097*s,ma,5)
def console(f,x,d,z,width=.48,h=.712,ma='dressdark',detail=1):
 r=width/2
 f.section(x-r,x+r,[(d-.088,z),(d+.064,z),(d+.13,z+h*.142),(d+.114,z+h*.336),(d+.262,z+h*.687),(d+.326,z+h*.78),(d+.281,z+h*.93),(d+.302,z+h),(d-.121,z+h)],ma,.897,.227)
 f.block(x-r-.051,x+r+.051,z+h-.08,z+h+.023,d-.061,d+.367,ma,.972,.131)
 if detail:
  ivy(f,x,d+.139,z+.041,width*.949,h*.742,ma)
  for side in [-1,1]:
   g=f.sub(x+side*r,x+side*r,d+.141,d+.141-side)
   scroll(g,0,z+.727*h,.021,r*.526,ma,sign=side)
def shield(f,x,z,d,w,h,ma='dressdark'):
 pts=[(-.455,.47),(-.315,.442),(0,.526),(.346,.442),(.455,.47),(.428,.017),(.342,-.242),(0,-.529),(-.342,-.242),(-.428,.017)]
 border=[(x+a*w,z+b*h) for a,b in pts[::-1]]
 f.extrusion(border,d-.203,d+.084,ma,.835,.249)
 f.tube(border,d+.072,w*.044,'dress',7,closed=True)
 # The three-towered castle on the city's escutcheon.
 for i in [-1,0,1]:
  a=x+i*w*.178;b=z+(.241 if i==0 else .127)*h
  f.block(a-w*.07,a+w*.07,z-.103*h,b,d+.078,d+.151,ma,1.066,.125)
  f.block(a-.081*w,a+.081*w,b-h*.036,b,d+.152,d+.193,'dress',.982,.185)
  f.block(a-.02*w,a+.02*w,b-.146*h,b-.065*h,d+.151,d+.162,'gothic')
  for j in [-1,0,1]:
   u=a+j*w*.063
   f.block(u-.022*w,u+.022*w,b,b+.054*h,d+.096,d+.165,ma)
 f.block(x-.301*w,x+.301*w,z-.163*h,z-.108*h,d+.083,d+.164,'dress')
 f.rod((x,d+.163,z-.077*h),(x,d+.182,z-.077*h),w*.065,'soot',10)
 for side in [-1,1]:
  scroll(f,x+.426*w*side,z+.301*h,d+.114,.123*w,ma,sign=side)
  ivy(f,x+side*.32*w,d+.153,z-.286*h,.132*w,.497*h,ma,side)
