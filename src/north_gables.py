"""The twin lands seen over the steps, above Roxburgh's and Advocate's Close."""
from riven import roughcast
from joinery import *
from roofscape import *
def grey(x,z,ma,v,d,R):
 return 'harl_stone',.793+.371*(v-.55),R.uniform(.024,.149)+.029*d
def pale(x,z,ma,v,d,R):
 return 'harl_bed',v*R.uniform(.895,1.128),R.uniform(.067,.269)
def slaked(p,shape,holes,i):
 # A brittle skin survives on the upper part of the old gable. There are
 # several much smaller islands below, following washed joints in the masonry.
 w=p.L
 R=rng('flaked bedding',i)
 def breakline(poly,h=.163):
  return Polygon([(x+R.gauss(0,.388*h),z+R.gauss(0,.287*h)) for x,z in poly.exterior.segmentize(h).coords]).buffer(0)
 if i:
  cover=Polygon([(.083,104.432),(.66,102.883),(2.056,103.071),(2.416,103.871),(4.722,104.058),(5.804,103.251),(w+1,101.556),(w+1,112),(-1,112),(-1,103.813)])
  spall=breakline(cover,.204)
 else:
  spall=shape
 holes1=[]
 for j in range(75 if i else 25):
  x=R.uniform(.307,w-.32)
  z=R.choice([104.156,105.298,105.819])+R.uniform(-.705,.514) if j<53 and i else R.uniform(99,108.)
  for k in range(R.randint(1,4)):
   a=x+R.uniform(-.216,.269);b=z+R.gauss(0,.167)
   holes1.append(breakline(box(a,b,a+R.uniform(.045,.462),b+R.uniform(.066,.243)),.086))
 h=spall.intersection(shape).difference(unary_union(holes1+[v.buffer(.099)for v in holes]))
 p.poly(h,.004,.028,'harl_lime' if i else 'harl_skim',1,.045)
 if i:
  retouch=[]
  for k in range(36):
   x=R.uniform(.094,w-1.107);z=R.uniform(100.334,104.207)
   retouch.append(breakline(box(x,z,x+R.uniform(.084,.839),z+R.uniform(.053,.397)),.088))
  patches=unary_union(retouch).difference(unary_union(holes+[h.buffer(.035)])).intersection(shape)
  p.poly(patches,.001,.035,'harl_patch',.922,.055)
def white(p,v,cloth):
 sash(p,v,2,False)
 l=v.x-v.w*.5;r=v.x+v.w*.5;a=v.z;b=a+v.h
 for u in (l,r):
  p.block(u-.098,u+.098,a-.059,b+.053,-.113,.042,'harl_stone',.629,.116)
  p.block(u-.036,u+.037,a,b,-.179,-.039,'whiting',1.044)
 p.block(l-.156,r+.151,b,b+.208,-.148,.073,'harl_stone',.718,.115)
 p.block(l-.132,r+.13,a-.118,a,-.154,.191,'harl_stone',.618,.417)
 p.block(l-.089,r+.089,a-.021,a+.031,-.18,.127,'whitewood',1.053)
 if cloth>0:
  p.block(l+.015,r-.015,b-cloth*v.h,b,-.337,-.326,'netting',.618 if cloth<.35 else .92)
  p.block(l+.015,r-.015,b-cloth*v.h,b-cloth*v.h+.026,-.333,-.319,'putty',.78)
def flues(f,x,base,top,w,n,side=False):
 # Replacement flue on an older skews, with missing cans and long runs of soot.
 l=x-w*.5;r=x+w*.5
 R=rng('flue',top)
 stack(f,x,-.343,base,top,w,.768,0,'harl_flue',1)
 for j in range(n):
  u=l+w*(j+.5)/n
  z=top+.106;ht=R.uniform(.412,.844)
  a=f.at(u,-.373+R.uniform(-.04,.092))
  f.m.lathe(a,[(z,.139),(z+.061,.144),(z+.113,.118),(z+ht-.145,.096),(z+ht-.13,.121),(z+ht-.073,.124),(z+ht-.065,.096),(z+ht,.095),(z+ht,.068),(z+ht-.163,.061)],R.choice(['soot','pots','soot','terracotta']),12,.593,.46)
  f.m.cyl(a,z+ht-.138,z+ht-.136,.081,'void',9)
  if j==1:
   for d in (-1,1):f.rod((u+d*.067,-.348,z+ht-.018),(u+d*.076,-.348,z+ht+.097),.009,'rail',6)
   f.m.lathe(a,[(z+ht+.054,.147),(z+ht+.102,.146),(z+ht+.157,.027)],'soot',12)
  if not side:
   f.block(u-.091,u+.091,base+.042,top-.047,.034,.097,'harl_flue',.598,.318)
   f.block(u-.113,u+.119,base+.037,base+.147,.035,.101,'grime',.728,.309)
 # Raking flashings folded round the stack.
 for i in (-1,1):
  u=x+i*w*.5
  f.block(u-.075,u+.075,base+.091,base+.237,-.824,.066,'lead',.548)
def trough(p,i,z,h,w,apex,win):
 # Some earlier roofs meet the rear wall underneath the later gable.
 # The top is truncated against the chimney, a common Old Town profile.
 l=apex-(1.085 if i else .929);r=apex+(.991 if i else 1.021)
 shape=Polygon([(0,95.073),(w,95.073),(w,z-.237),(r,h),(l,h),(0,z+.196)])
 holes=[a.poly()for a in win]
 roughcast(p,95.073,h,holes,'harl_stone',1.045,baseZ=94.901,sills=[99.734,102.779,106.224],rich=1,skin=shape,course=.137 if i else .177,dye=pale if i else grey,mortar='harl_point')
 slaked(p,shape,holes,i)
 for k,v in enumerate(win):
  white(p,v,.837 if k==1 and not i else .324 if i or k==2 else .093)
 # Fitted skews are darkened and broken down joint by joint.
 R=rng('skews',i)
 for a,b,y,sg in [(0,l,z+.196,-1),(w,r,z-.237,1)]:
  L=hypot(a-b,h-y)
  for j in range(6):
   aa,ab=lerp((a,y),(b,h),(j+.011)/6)
   ba,bb=lerp((a,y),(b,h),(j+.99)/6)
   p.beam((aa,ab),(ba,bb),-.46,.076,R.uniform(.09,.166),'harl_flue',R.uniform(.431,.751),.291)
  for d in (-.21,-6.91):
   p.rod((a-.01*sg,d,y-.097),(b,d,h-.092),.071,'lead',9,.717)
  slate(p.m,[p.pos(a-.068*sg,-.24,y-.116),p.pos(b,-.24,h-.114),p.pos(b,-7.536,h-.299),p.pos(a-.106*sg,-7.548,y-.202)],'tiles',1.064)
  p.block(a-.123-.097*sg,a+.16-.092*sg,104.52,y-.076,-6.95,-.146,'renderdark',.762,.217)
  p.rod((a+sg*.057,-.243,y-.176),(a+sg*.057,-6.636,y-.272),.085,'rail',9,.73)
  if a==0:castpipe(p,.073,94.78,y-.23,.176,.042,'rail',0,1)
 # Lead flat between the separate chimney backs.
 p.block(l,r,h-.166,h-.112,-7.54,-.396,'lead',.68)
 if i:
  flues(p,apex,h-.305,111.197,2.095,5)
 else:
  flues(p,apex-.151,h-.301,111.836,1.737,4)
  flues(p,apex+1.017,h-1.388,110.992,.773,2,True)
def double(out,path,F,E):
 with out.begin(path,'High Street  ·  the two north gables')as m,out.begin(path,'Rear wallheads and chimney pots')as roof,out.begin(path,'Harled windows  ·  quoins and pipes',.004)as j:
  f=m.wall(F,E);L=f.L;b=f.swap(j);q=f.swap(roof)
  coursing(f,84.142,95.211,[],'harled',tone=.893,rich=-1)
  for u in [.107,5.558,11.654]:castpipe(b,u,87.529,95.41,.14,.051)
  # The two heights of adjacent chimneyheads also control the skyline.
  a=q.sub(-.056,5.647,.21)
  w=[Light(x,z,.907,h,3,1,'whiting','bare',lit=1 if x>3 and 101<z<104 else 0)for x in [1.747,4.342]for z,h in [(99.561,1.729),(102.928,1.785),(106.21,1.643)]]
  trough(a,0,106.916,109.367,a.L,3.136,w)
  c=q.sub(5.521,L+.148,.043)
  w=[Light(c.L-.721,z,.74,1.271,3,1,'whitewood','bare',lit=0)for z in [99.518,102.706,105.544]]
  trough(c,1,106.795,109.376,c.L,3.758,w)
  # Short return pipe passes to the adjoining land and turns at the gutter.
  castpipe(c,c.L-.079,94.804,106.397,.115,.038,'iron',0,1)
  c.rod((c.L-.085,.115,106.368),(c.L+.082,-.314,106.46),.046,'iron',10)
  # A small swept light on the neighbouring eaves. Rear roof joins over
  # the top of the return wall, short of the turret.
  k=q.sub(-1.981,-.358,-4.214)
  k.block(-.027,k.L+.027,104.45,106.629,-2.841,-.647,'slate',.874)
  k.block(-.071,k.L+.078,106.533,106.639,-2.943,.094,'lead')
  k.windowframe(k.L*.5,104.593,k.L,1.938,.194,-.671,.043,'lead')
  v=Light(k.L*.5,104.688,k.L-.259,1.737,3,1,'whiting','bare')
  white(k,v,.531)
  for i in [-1,1]:
   x=k.L*.5*(1+i)
   slate(roof,[k.pos(x,.016,106.595),k.pos(x+.278*i,.007,104.659),k.pos(x+.476*i,-2.28,104.915),k.pos(x,-2.934,106.607)],'tiles',.911)
