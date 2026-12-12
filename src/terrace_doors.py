"""Shallow shop reveals and automatic entrance sets. No modelled retail floors."""
from terrace_lib import *
def tray(f,a,b,d,z,h,ma,edge=CHAR,t=1.):
 f.block(a,b,z,h,d-.129,d-.027,edge,.94,.113)
 f.block(a+.022,b-.022,z+.019,h-.017,d-.048,d,ma,t,.083)
 f.windowframe(.5*(a+b),z+.023,b-a-.045,h-z-.041,.017,d-.021,d+.011,edge)
def slat(f,a,b,z,h,d,ma=CHAR):
 f.block(a,b,z,h,d-.152,d-.04,D,.881,.271)
 n=max(1,round((h-z)/.087))
 for u,v in chain(seq(z,h,n)):
  f.section(a,b,[(d-.034,u+.024),(d+.009,u+.008),(d+.014,u+.021),(d-.023,v-.009)],ma,.937,.192)
 for x in seq(a+.021,b-.021,max(1,ceil((b-a)/1.121))):f.block(x-.012,x+.012,z-.011,h+.008,d-.062,d+.018,ma,.831,.158)
def doors(f,a,b,z,h,d,ma=AL,pair=True,glow=False):
 # Paired sliding leaves with overlaps, anti-collision stripe and a transom.
 r=rng('entry',f.a,a)
 n=2 if pair else 1
 t=z+.029
 f.block(a,b,z-.038,z+.042,d-.351,d+.137,AL,.833,.171)
 f.block(a,b,h-.109,h+.034,d-.171,d+.073,ma,.938,.137)
 for i,(u,v)in enumerate(chain(seq(a,b,n))):
  s=d-.053*i;x=(u+v)*.5
  pane='shopglass' if not glow else 'station_skylight'
  f.block(u+.026,v-.026,t+.013,h-.098,s-.016,s+.0,pane,.916+.104*r.random(),.161)
  f.windowframe(x,t,v-u-.008,h-t-.087,.057,s-.062,s+.038,ma)
  f.windowframe(x,t+.058,v-u-.131,h-t-.194,.019,s-.029,s+.026,K)
  f.block(u+.036,v-.038,t+.008,t+.128,s-.049,s+.051,ma,.908,.179)
  f.block(u+.07,v-.07,t+.994,t+1.019,s+.002,s+.009,'station_pearl',.82,.11)
  for j in range(9):
   q=u+(v-u)*(.12+j*.095)
   f.rod((q,s+.003,t+1.074),(q,s+.011,t+1.074),.017,HI,6)
  f.block(u+.065,u+.079,t+.072,h-.174,s+.019,s+.024,HI,.771,.071)
  if not pair and i==0:
   p=u+.146
   f.tube([(p,t+.634),(p,t+1.245)],s+.101,.017,AL,7)
   for k in [.711,1.149]:
    f.rod((p,s+.006,t+k),(p,s+.115,t+k),.022,AL,7)
 if pair:
  x=.5*(a+b)
  f.block(x-.086,x+.086,h-.098,h-.047,d+.071,d+.117,CHAR)
  f.rod((x,d+.083,h-.073),(x,d+.127,h-.073),.013,'station_teal',8)
def recess(f,z,h,back,d,n,ma=CHAR,glow=True):
 """Frames and the directly visible vestibule sill only."""
 a=.242;b=f.L-.242
 f.block(.0,f.L,z-.067,h+.061,back-.052,back,'ink',.773,.191)
 f.block(a,b,z-.153,z+.008,back-.061,d+.194,G,.81,.137)
 f.block(a,b,h-.012,h+.131,back-.068,d+.221,GR,.952,.097)
 for x in [.18,f.L-.18]:
  f.block(x-.171,x+.171,z-.061,h+.123,back-.036,d+.206,S,.981,.158)
  f.block(x-.187,x+.187,z-.061,z+.158,back-.057,d+.231,G,.821,.149)
  f.block(x-.18,x+.18,h-.134,h+.13,back-.085,d+.238,C,.865,.139)
 pts=seq(a+.072,b-.072,n)
 for j,(l,r)in enumerate(chain(pts)):
  if glow:
   f.block(l+.061,r-.051,h-.346,h-.315,back+.034,back+.09,'station_fluor',.941,.108)
   f.block(l+.217,r-.184,z+.384,z+.423,back+.004,back+.073,'station_warm',.764,.225)
   for i in [0.,1.,2.,3.]:
    p=l+(r-l)*(.108+i*.257)
    f.block(p-.036,p+.036,z+.16,h-.169,back+.02,back+.071,'station_umber',1,.144)
  f.block(l+.032,r-.032,h-.044,h+.013,(back+d)*.5-.059,(back+d)*.5+.06,LIGHT,.928,.033)
  doors(f,l+.053,r-.053,z,h,d,ma,True,glow)
 for x in pts:
  f.block(x-.062,x+.062,z-.02,h+.067,d-.13,d+.104,ma,.961,.13)
  f.block(x-.045,x+.045,z+.051,h-.063,d+.082,d+.122,Z,.877,.119)
def arrow(f,x,d,z,scale=1.,ma=HI,sign=1):
 p=lambda w,h:(x+w*sign*scale,z+h*scale)
 for a,b in [((-1.,0.),(1.,0.)),((.325,.653),(1.,0.)),((.325,-.653),(1.,0.))]:
  f.beam(p(*a),p(*b),d,d+.011,.232*scale,ma)
def railmark(f,x,d,z,s=1.):
 for a,b in [((-1,.327),(1,.327)),((1,-.327),(-1,-.327)),((-.446,.931),(.697,.327)),
             ((.697,.327),(-.697,-.327)),((-.697,-.327),(.446,-.931))]:
  f.beam((x+a[0]*s,z+a[1]*s),(x+b[0]*s,z+b[1]*s),d,d+.012,.184*s,HI)
def cafe(f,z,brand,casing,n,sub=False):
 a=.119;b=f.L-.119
 f.block(a,b,z-.031,z+2.498,-.437,-.385,K,.946,.161)
 for i,(u,v)in enumerate(chain(seq(a,b,n))):
  m=(u+v)*.5
  for p,q in chain(seq(u+.023,v-.023,4)):
   f.block(p+.037,q-.037,z+.259,z+1.966,-.384,-.337,'station_panels',.811+.116*cos(i+p),.188)
  for h in [.39,.788,1.233,1.695]:
   f.block(u+.016,v-.018,z+h,z+h+.066,-.343,-.292,'station_darkoak',.94,.104)
  if i%2==0:
   f.block(u+.049,v-.051,z+1.921,z+1.965,-.321,-.24,'station_warm',.845,.074)
  f.block(u+.137,v-.131,z+1.982,z+2.041,-.301,-.103,WARM,.935,.031)
  if i==n//2:doors(f,u+.076,v-.076,z,z+2.205,.067,CHAR,True)
  else:
   f.windowframe(m,z+.048,v-u-.115,2.122,.074,-.029,.084,CHAR)
   f.block(u+.076,v-.076,z+.082,z+2.151,-.017,.042,'shopglass',.952,.106)
   f.block(u+.057,v-.057,z+.041,z+.207,-.107,.117,'station_zinc',.947,.182)
   f.block(u+.081,v-.081,z+.953,z+.976,.049,.051,HI,.788,.093)
   f.block(m-.019,m+.019,z+.015,z+2.178,.036,.079,CHAR)
 for x in seq(a,b,n):f.block(x-.067,x+.067,z-.027,z+2.283,-.153,.136,CHAR,.973,.099)
 tray(f,.022,f.L-.022,.221,z+2.158,z+2.711,casing,CHAR)
 f.sign(brand,f.L*.5,.247,z+2.439,min(5.93,f.L-1.17),.306,HI,font='sans',tracking=1.072,extrude=.021)
 if sub:
  f.sign('WAVERLEY  MALL',1.607,.254,z+2.426,2.031,.147,HI,font='sans',tracking=1.,extrude=.011)
  f.sign('EDINBURGH',f.L-1.685,.254,z+2.426,1.827,.147,HI,font='sans',tracking=1.,extrude=.011)
def main(out):
 path=out.group(PATH+' / Princes Street','North shop reveals in the two recessed stair courts. No shopping interior.',OSM='3290001761 · 2441578942 · 5536193951')
 with out.begin(path,'Coffee  ·  glazed return and fascia',.004)as m:
  cafe(WEST_SHOP.swap(m),C_BACK,'COSTA   COFFEE','station_claret',7,True)
 with out.begin(path,'East entry  ·  glazed return and fascia',.004)as m:
  f=EAST_SHOP.swap(m)
  recess(f,V_BACK,V_BACK+2.208,-.431,.092,4,CHAR)
  tray(f,.088,f.L-.088,.263,V_BACK+2.172,V_BACK+2.692,D,CHAR)
  f.sign('WAVERLEY   MALL',f.L*.5,.289,V_BACK+2.449,5.189,.238,HI,font='sans',tracking=1.13,extrude=.019)
  for x in [1.183,f.L-1.183]:arrow(f,x,.28,V_BACK+2.432,.124,HI,1 if x<2 else -1)
