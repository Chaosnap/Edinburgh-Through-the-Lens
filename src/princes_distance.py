"""Only the few roofs exposed through the gateway beyond Scott.
The real side-street alignment puts these over half a kilometre from the close.
"""
from princes_lib import *
from geography import sample,dt
def lights(f,z,h,n,rows,ma,modern=False,offset=.0):
 R=rng('distant glazing',f.a)
 with Skin(f,-.017,f.L+.024,z-.183,h,ma,.865,.207,offset)as wall:
  for i,(s,k)in enumerate(pairs(seq(z,h,rows))):
   for a,b in pairs(seq(.236,f.L-.246,n)):
    width=min(2.229,(b-a)*(.709 if modern else .534))
    lo=s+.569;hi=k-.507
    shade=R.choices(['stationglass','glass','glazing'],[.456,.307,.231])[0]
    wall.light((a+b)*.5,lo,hi,width,rows=1,cols=2 if modern else 1,frame='anodised' if modern else 'pewter',rim=.095,depth=.19,glass=shade,detail=False)
   if not modern and i%2==1:
    f.block(-.073,f.L+.071,s-.111,s+.14,offset-.089,offset+.169,'coping',.886,.192)
  f.block(-.083,f.L+.096,h-.309,h+.128,offset-.469,offset+.258,'coping',.93,.212)
def distant(out):
 path=out.group(PATH+' / North St David Street','Distant, simplified roofs behind South St David Street. These terminate the view from the upper close. No continuation of the navigable streets.',
                OSM='73092431 · 290139263 · 306096401 · 73092937')
 with out.begin(path,'The western edge of St Andrew Square')as m:
  # Keep only the section at the east end of the much longer George Street block.
  k=73092431
  f=axis(m,k,12,16);g=axis(m,k,16,17);q=axis(m,k,18,20)
  p=lot(k).intersection(box(93,-260.23,120.349,-214))
  body(m,k,61.541,86.791,[f,g,q],'grey',.851,.163,.39,p)
  for v,n in [(f,7),(g,5),(q,7)]:
   lights(v,70.372,87.141,n,4,'grey',False,.0)
   v.block(0.,v.L,61.778,70.326,-.572,.016,'grey',.825,.246)
  m.solid(p.buffer(-1.449,join_style=2),86.287,88.113,'renderdark',.85,.21,top='zinc')
  caproof(g,.165,g.L-.01,.064,-13.096,87.005,89.93,3.435)
  caproof(q,.123,q.L-.03,.0,-14.35,87.052,91.229,4.225)
  for x in [1.115,10.788,20.218]:chimney(q,x,-3.823,87.937,91.904,1.996,.88,4,'grey')
 with out.begin(path,'Two projecting bays at the corner of the square')as m:
  k=290139263;f=axis(m,k,0,14);g=axis(m,k,20,0)
  body(m,k,61.214,91.027,[f,g],'smoke',.885,.178,.423)
  for v,n in [(f,8),(g,6)]:
   lights(v,68.037,91.152,n,6,'grey')
   v.block(0.,v.L,61.275,68.047,-.513,.011,'ashlar',.881,.212)
   band(v,90.692,.009,'grey',1.046,'cornice')
  caproof(f,.0,f.L-.093,.067,-11.128,91.019,93.776,3.168)
  m.solid(lot(k).buffer(-4.437,join_style=2),90.322,95.288,'renderdark',.85,.234,top='zinc')
  for a,b in [(2,3),(10,11)]:
   g=axis(m,k,a,b)
   lights(g,67.482,91.816,1,6,'grey',False,.176)
   caproof(g,-.228,g.L+.296,.259,-4.695,91.796,94.013,1.26)
  chimney(f,1.624,-3.554,91.516,95.921,1.874,.842,4,'ashlar')
  chimney(f,16.985,-4.196,91.625,94.158,1.932,.817,5,'smoke')
 with out.begin(path,'St Andrew House  ·  the further roofline')as m:
  for k,a,b,h,ma in [(306096401,4,7,87.728,'grey'),(73092937,2,4,86.477,'ashlar')]:
   f=axis(m,k,a,b);g=axis(m,k,b,b+1);modern=k==306096401
   body(m,k,60.816,h-.223,[f,g],ma,.828,.196,.411)
   for v in [f,g]:
    lights(v,66.461,h,max(3,round(v.L/3.027)),6 if modern else 5,ma,modern)
    v.block(0.,v.L,60.791,66.493,-.537,.004,'grey',.821,.218)
   m.solid(lot(k).buffer(-2.438,join_style=2),h-.361,h+(2.107 if modern else 1.357),'renderdark',.916,.154,top='lead')
   if modern:
    m.solid(lot(k).buffer(-6.185,join_style=2),h+2.0,h+4.665,'renderdark',.939,.218,top='zinc')
   else:
    caproof(g,.03,g.L-.06,.116,-12.518,h-.177,h+4.126,3.725)
    chimney(g,8.811,-3.82,h+1.23,h+4.685,1.988,.929,4,'smoke')
 with out.begin(path,'Far ground under the terminal blocks')as m:
  def z(x,y):
   if y>-145:return 69.338
   return sample(x,y,dt)+min(0.,y+315.)*.031
  paving(m,box(63.638,-343.517,121.608,-123.516),z,'courtyard',8.159,side='courtyard',depth=31.,t=.729)

 junctions(out,path)

def distant_slots(f,z,h,bays,rows,ma='grey',t=.9):
 """Solid reveals and dark back wall at a distance of 330 to 460 metres."""
 R=rng(f.a,'northern returns')
 f.block(0.,f.L,z,h,-.491,-.327,'shadowblue',.876)
 for j,(s,k)in enumerate(pairs(seq(z,h,rows))):
  f.block(-.018,f.L+.024,s,s+.643,-.37,.061,ma,t,.236)
  f.block(-.032,f.L+.026,k-.465,k,-.391,.044,ma,t,.229)
  for a,b in pairs(seq(0.,f.L,bays)):
   u=.158*(b-a)
   f.block(a,a+u,s+.642,k-.456,-.362,.04,ma,t,.221)
   f.block(b-u,b,s+.642,k-.456,-.367,.036,ma,t,.184)
   f.block(a+u-.022,b-u+.01,s+.62,k-.416,-.339,-.223,R.choice(['stationglass','glazing','glass','glass']))
   f.block((a+b)*.5-.061,(a+b)*.5+.063,s+.591,k-.412,-.261,-.139,'anodised')
 f.block(-.16,f.L+.184,h-.303,h+.178,-.627,.231,'coping',.848,.24)
def junctions(out,path):
 # These limited cuts close the two narrow vistas (bridge reverse).
 with out.begin(path,'Eastern end of the square  ·  stepped returns',OSM='73088677 · 316535914')as m:
  k=73088677
  f=axis(m,k,0,2);g=axis(m,k,2,5)
  p=lot(k).intersection(box(-81.711,-157.19,-59.,-122.))
  body(m,k,39.535,95.508,[f,g],'grey',.898,.26,.431,p)
  for q,n in [(f,7),(g,5)]:
   distant_slots(q,70.971,95.823,n,5,'grey',.872)
   q.block(0.,q.L,66.944,71.11,-.603,.03,'ashlar',.85,.225)
   for h in (77.014,91.262):q.block(-.1,q.L+.136,h,h+.246,-.252,.288,'grey',.958,.172)
  m.solid(p.buffer(-1.911,join_style=2),95.331,98.213,'renderdark',.876,.238,top='lead')
  m.solid(p.buffer(-4.083,join_style=2),98.163,101.806,'zinc',.888,.236,top='pewter')
  k=316535914;p=lot(k).intersection(box(-96.826,-273.511,-57.422,-222.))
  f=axis(m,k,6,7);g=axis(m,k,8,10)
  body(m,k,39.822,91.087,[f,g],'renderdark',.94,.196,.42,p)
  for q in (f,g):
   distant_slots(q,68.731,91.241,6,5,'grey',.961)
   q.block(0.,q.L,62.773,68.797,-.658,.023,'renderdark')
  m.solid(p.buffer(-2.893,join_style=2),91.053,93.457,'renderdark',.975,.223,top='lead')
  m.solid(p.buffer(-6.547,join_style=2),93.116,94.404,'pewter',.89,.171)
  paving(m,box(-86.,-242.5,-59.91,-124.88),lambda x,y:sample(x,y,dt)-.125,'courtyard',6.127,side='courtyard',depth=31.,t=.706)
 with out.begin(path,'West return beyond Jenners  ·  Rose Street',OSM='345244713')as m:
  k=345244713;f=axis(m,k,4,7);g=axis(m,k,7,9)
  body(m,k,39.477,93.847,[f,g],'grey',.856,.239,.441)
  for q,n in [(f,8),(g,9)]:
   distant_slots(q,69.251,94.038,n,5,'grey',.838)
   q.block(.0,q.L,62.511,69.419,-.568,.017,'ashlar',.86,.215)
  p=lot(k)
  m.solid(p.buffer(-1.898,join_style=2),93.786,95.671,'renderdark',.883,.198,top='lead')
  m.solid(p.buffer(-6.084,join_style=2),95.557,98.017,'renderdark',.873,.157,top='pewter')
  for x in (4.284,8.746,23.142):
   chimney(f,x,-3.488,94.127,97.473,1.827,.821,3,'grey')
