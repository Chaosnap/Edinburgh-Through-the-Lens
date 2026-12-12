"""Temporary works at the head of the crossing. The green and orange object
in the reference is interpreted as a builder's roll-off container."""
from service import *
def binbag(f,x,d,z,r,h,R):
 n=12;p=f.at(x,d)
 phase=R.random()*tau
 rings=[]
 def profile(u,rad,s):
  vs=[]
  for i in range(n):
   a=phase+(i+.298*u)*tau/n
   t=rad*r*R.uniform(.858,1.133)*(1+.073*cos(a*4.01+phase))
   vs.append(f.pos(x+cos(a)*t+s*r,d+sin(a)*t,z+h*u+h*R.uniform(-.039,.046)))
  return vs
 ma=R.choice(['street_sheet','street_sheet','street_sheet','street_sack','street_lime'])
 for a,b,c in [(0,.669,.0),(.193,.97,.032),(.467,1.,.088),(.657,.866,.122),(.763,.667,.132),(.914,.153,.222),(.943,.083,.217),(1.,.264,.331)]:
  rings.append(profile(a,b,c))
 f.m.shell(rings,ma,R.uniform(.68,1.15),R.uniform(.145,.381))
 q=f.at(x+.221*r,d);f.m.cyl(q,z+.896*h,z+.93*h,.167*r,'rust',7)
def drum(m,f,l,w,h):
 R=rng('George street repairs')
 teal='street_skip';tail='street_orange'
 g=f.sub(0,l,-w)
 end=m.wall(f.at(0,-w),f.at(0,w))
 # Skids, pitched sides, the hinge and rolled upper margin
 f.block(.407,l-.329,.036,.216,-w+.104,w-.104,'street_iron',1,.61)
 for d in [-w+.192,w-.192]:
  f.block(.303,l-.26,.008,.171,d-.085,d+.084,'street_pitch')
  for i in [.457,l-.411]:
   f.rod((i,d-.124,.145),(i,d+.124,.145),.148,'street_iron',12,.73,.61)
 for face in [-1,1]:
  t=face*w
  profile=[(.312,.172),(l-.228,.172),(l,.926),(l,h),(.006,h),(.006,.866)]
  f.extrusion(profile,t-.024,t+.022,teal,1,.336)
  for z in [.906,h-.072]:
   f.block(-.047,l+.061,z-.068,z+.065,t-.074,t+.078,teal,.842,.271)
   f.block(-.046,l+.056,z+.057,z+.073,t-.076,t+.079,'rust',.564,.328)
  for x in [.122,l*.326,l*.673,l-.123]:
   f.block(x-.058,x+.061,1.,h-.092,t-.062,t+.061,teal,1.043,.224)
   for y in [1.06,h-.211]:
    f.rod((x,t-.069,y),(x,t+.067,y),.026,'street_iron',8)
  for x in [.447,l-.467]:
   f.rod((x,t-face*.018,.817),(x,t+face*.121,.821),.063,'street_edge',10)
   f.rod((x,t+face*.112,.817),(x,t+face*.153,.817),.093,'street_iron',10)
  for x in [.308,l-.307]:
   f.block(x-.096,x+.096,h-.236,h-.18,t-.072,t+.074,'ochrewood')
 # Folded ends taper only below the side rail.
 for back in [0,1]:
  a=end if not back else m.wall(f.at(l,w),f.at(l,-w))
  ma=tail if not back else teal
  a.block(.007,2*w-.01,.873,h,-.052,.031,ma)
  a.section(.013,2*w-.023,[(-.367,.194),(-.28,.167),(.032,.875),(-.061,.937)],'street_skip',.786,.342)
  for x in [.047,2*w-.047]:a.block(x-.053,x+.055,.842,h+.012,-.05,.053,ma,.919,.358)
  for y in [.896,h-.054]:
   a.block(-.034,2*w+.036,y-.063,y+.067,-.072,.074,ma,.914,.22)
   a.block(.035,2*w-.033,y+.061,y+.071,-.074,.078,'rust',.736,.358)
  for x in [.258,2*w-.258]:
   a.block(x-.058,x+.056,.942,h-.116,.021,.089,ma,.87,.218)
   for z in [1.082,h-.242]:a.rod((x,.081,z),(x,.109,z),.025,'street_edge',8)
  for x in [.121,2*w-.17]:
   a.rod((x,.032,h-.278),(x,.082,h-.283),.041,'pub_crimson',8)
  for k in range(63):
   x=R.uniform(.125,2*w-.129);y=R.uniform(1.057,h-.144)
   a.block(x-.021,x+R.uniform(.005,.062),y,y+R.uniform(.003,.019),.023,.033,'street_edge',.527,.27)
 f.block(.035,l-.042,.862,h-.416,-w+.028,w-.032,'street_pitch')
 for i in range(18):
  x=R.uniform(.431,l-.437);y=R.uniform(-w+.279,w-.293);z=h-R.uniform(.269,.429)
  binbag(f,x,y,z,R.uniform(.221,.362),R.uniform(.262,.657),R)
 for i in range(54):
  x=R.uniform(.225,l-.248);d=R.uniform(-w+.212,w-.209);z=h-R.uniform(.181,.396)
  a=m.wall(f.at(x,d),xyplus(f.at(x,d),R.random()*tau,1.))
  a.block(-.091,R.uniform(.084,.228),z,z+R.uniform(.071,.153),-.068,R.uniform(.081,.179),R.choice(['smoke','rust','ochre','grime','vermiculated']))
 for x,y,z,angle in [(2.115,-.23,h-.121,.32),(.966,.127,h+.014,1.821),(2.902,.327,h-.106,.61)]:
  a=m.wall(f.at(x,y),xyplus(f.at(x,y),angle,1.))
  a.beam((-.71,z-.218),(.78,z+.148),-.081,.057,.055,'pub_ash')
  for u in [.426,.643]:a.rod((u,-.041,z+.062),(u,-.023,z+.186),.006,'street_edge',6)
def builder(out):
 path=out.group('04 / Cockburn Street / Temporary works','Separate skids, rails, lifting lugs and bags behind the descending compact.')
 # Skids clear the paving toe and the adjacent lane; position is adjustable.
 p=track(cock,29.236,2.781);theta=2.095
 L=3.725
 with out.begin(path,'Open skip and rubble',.0033,origin=(*p,grade(*p)))as m:
  u=m.wall(xyplus(p,theta,-L*.5),xyplus(p,theta,L*.5))
  with pitch(m,p,grade,.018):drum(m,u,L,.878,1.937)
