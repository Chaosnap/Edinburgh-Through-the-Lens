"""The two conspicuously non-Victorian buildings in this stretch of Princes Street."""
from princes_lib import *

def cladding(f,a,b,z,h,back,d,n=None,rows=None,ma='lime',t=1,w=.079):
 # Separate cream sandstone cassettes over a darker sub-frame.
 if b-a<.025:return
 n=n or max(1,int((b-a)/1.225+.46))
 rows=rows or max(1,int((h-z)/.84+.44))
 R=rng('clad',a,b,z,h)
 f.block(a,b,z,h,back,d-.036,'anodised',.973,.09)
 for i,(u,v)in enumerate(pairs(seq(a,b,n))):
  for j,(s,k)in enumerate(pairs(seq(z,h,rows))):
   shade=R.uniform(.91,1.074)*t
   age=R.uniform(.01,.062)+(.09 if j==rows-1 else 0)+w+(.066 if i==0 else .0)
   f.block(u+.006,v-.006,s+.008,k-.008,d-.056,d+R.uniform(-.003,.004),ma,shade,age)
def optics(f,a,b,z,h,d,n,kind='office',bars=True,lights=True):
 # Real reflecting glass and a second plane at the room side of each mullion.
 R=rng('lift',f.a,a,z,kind); retail=kind=='shop';s=kind=='lift'
 mat='anodised' if not s else 'pewter'
 if bars:
  f.block(a,b,z,z+.059,d-.242,d+.043,mat)
  f.block(a,b,h-.061,h,d-.255,d+.044,mat)
  for x in seq(a,b,n):
   f.block(x-.036,x+.036,z,h,d-.197,d+.067,mat)
   f.block(x-.019,x+.019,z,h,d+.044,d+.093,'rail')
 for i,(l,r)in enumerate(pairs(seq(a,b,n))):
  chroma=R.choices(['navy','shadowblue','bluegrey','glazing','charcoal','slateblue'],[.26,.13,.18,.11,.067,.28])[0]
  if s:chroma='stationglass'
  f.block(l,r,z,h,d-.688,d-.623,chroma,R.uniform(.776,1.21))
  f.block(l,r,z,h,d-.615,d-.093,'graphite') if h-z<.588 else None
  if retail or (not s and d>-.62 and i%4==1):
   f.block(l,r,z,h,d-.028,d-.006,'window')
  else:
   pane_type=R.choices(['glazing','stationglass','skyglass'],weights=[4.,4.,.79 if not s else 1.33])[0]
   f.block(l,r,z,h,d-.031,d-.005,pane_type,R.uniform(.76,.969))
   if h-z>1.146 and pane_type!='skyglass' and not s:
    f.block(l,r,h-.75,h-.077,d-.016,d+.004,'glazing',R.uniform(.74,.97))
    if R.random()<.36:f.block(l+.167,r-.181,h-.651,h-.627,d-.003,d+.008,'linenroom')
  if h-z>1.117:
   f.block(l,r,h-.796,h-.743,d-.097,d+.042,'anodised')
   f.block(l,r,h-.073,h,d-.656,d-.086,'graphite')
   if lights and (R.random()<(.794 if retail else .296)):
    f.block(l+.11,r-.086,h-.371,h-.317,d-.513,d-.228,'linenroom' if not retail else 'station_signlit')
   if retail:
    for q in [l+.237,r-.361]:
     v=R.uniform(z+.891,h-.574)
     f.block(q-.165,q+.165,z,v,d-.512,d-.338,R.choice(['sage','claret','oxblood','linen','casing','teal','sand','umbercloth']))
     f.block(q-.185,q+.185,v-.159,v-.087,d-.369,d-.323,'paper')
   elif not s and R.random()<.37:
    low=R.uniform(z+.457,h-.427)
    f.block(l+.06,r-.063,low,h-.075,d-.322,d-.297,R.choice(['bluegrey','shade','slateblue','muslin','navy']))
    f.block(l+.055,r-.058,low,low+.041,d-.334,d-.229,'silver')
def rail(f,a,b,z,d):
 f.block(a,b,z,z+.14,d-.072,d+.062,'pewter')
 f.block(a,b,z+.114,z+1.09,d-.017,d+.01,'canopy')
 f.block(a-.013,b+.016,z+1.065,z+1.135,d-.062,d+.058,'silver')
 for x in seq(a,b,max(1,round((b-a)/1.302))):
  f.block(x-.029,x+.029,z+.052,z+1.108,d-.052,d+.051,'pewter')
BAYS=[(0.,1.342,-.658,1),(1.342,10.493,-.127,6),(10.493,14.957,-.788,3),
      (14.957,23.732,-.137,6),(23.732,30.531,-.76,5),
      (30.531,36.438,.019,4),(36.438,43.325,-.137,5),(43.325,44.693,-.621,1)]
FLOORS=[70.525,74.674,78.798,82.182,85.603,89.036,92.493,95.916]
def upper(f):
 for j,(l,r,d,n)in enumerate(BAYS):
  if j==7:r=f.L
  framed=j in (1,3,6)
  for i,(z,h)in enumerate(pairs(FLOORS)):
   shop=i in (0,1);top=i==6;tower=j==5
   mode='lift'if tower else 'shop'if shop else 'office'
   if top and not tower:
    a=max(1.312,l);b=min(r,f.L-1.337)
    if b-a>1.:
     optics(f,a,b,z+.252,h-.122,-1.596,n,'office')
     rail(f,a,b,z+.093,.024)
     f.block(a,b,z-.186,z+.103,-2.47,.069,'lead')
     f.block(a,b,h-.109,h+.095,-2.61,-1.399,'pewter')
    continue
   if not framed:
    z0=z+.151 if i else z
    optics(f,l,r,z0,h-.272,d,n,mode)
    f.block(l,r,h-.329,h+.109,d-.583,d-.031,'glazing'if tower else 'stationglass',.71)
    f.block(l,r,h-.273,h-.207,d-.163,d+.039,'anodised')
    f.block(l,r,h+.078,h+.163,d-.149,d+.048,'pewter')
    if tower:
     for x in seq(l,r,n):
      f.block(x-.077,x+.077,z,h,d-.099,d+.142,'pewter')
      f.block(x-.025,x+.025,z,h,d+.108,d+.168,'silver')
    if j in (2,4) and i in (2,4):
     f.block(l,r,z-.049,z+.182,d-.308,.149,'zinc')
     rail(f,l,r,z+.145,.043)
   else:
    # Flanking wings and the deep middle opening vary in height.
    lo=0 if j!=3 else 1
    cap=(i in (1,3,5) if j==3 else i in (0,1,4,5))
    if i<lo:
     optics(f,l,r,z,h-.124,-.244,n,mode)
     f.block(l,r,h-.13,h+.083,-.887,-.176,'anodised')
     continue
    pier=.543 if j==6 else .659
    cham=.13 if i<=1 else .27
    z2=h-(.719 if cap else .337)
    for a,b in ((l,l+pier),(r-pier,r)):cladding(f,a,b,z,z2,-1.035,.129,1,4,'lime',1.007,.046)
    a=l+pier;b=r-pier
    optics(f,a,b,z,z2,d-cham,n,mode)
    if cap:cladding(f,l,r,z2,h,-.912,.128,n,1,'lime',1.019,.038)
    else:
     f.block(a,b,z2,h,-.943,d-cham+.056,'glazing')
     f.block(a,b,z2+.012,z2+.076,d-cham-.093,d-cham+.069,'pewter')
     for q,w in ((l,a),(b,r)):cladding(f,q,w,z2,h,-.905,.129,1,1,'lime',.967,.052)
    if i in (2,5):
     f.block(l-.012,r+.019,z-.079,z+.103,-.842,.229,'pewter')
  if j==5:
   f.block(l-.025,r+.025,95.871,96.332,-3.723,.137,'pewter')
   for x in (l+.114,r-.323):
    cladding(f,x,x+.198,70.525,96.197,-1.992,.18,1,16,'lime',.945,.081)
  elif j in (0,7):
   f.block(l,r,92.368,92.827,-1.958,-.248,'zinc')
  else:f.block(l,r,92.423,92.662,-2.088,.086,'pewter')
def forty(out):
 key='forty'
 p=zone(out,key,'33–41  ·  No. 40','Shop floors and a recessed office wall. The glazed lift enclosure rises on the axis of Waverley Bridge.')
 with out.begin(p,'Meuse Lane returns and recessed seventh floor')as m:
  f=axis(m,key)
  body(m,key,63.91,92.392,[f],'render',.981,.109,1.398)
  f.block(.532,f.L-.604,92.389,95.957,-20.531,-2.173,'renderdark',1.,.172)
  f.block(1.103,f.L-1.163,95.91,96.127,-20.563,-1.58,'anodised')
  for x,y in ((1.498,15.681),(18.091,29.318),(34.02,42.064)):
   f.block(x,y,96.051,96.588,-16.346,-7.023,'pewter')
  f.block(3.314,6.023,96.105,97.852,-19.017,-15.122,'anodised')
  for x in seq(9.2,25.3,4):
   f.block(x-.418,x+.419,96.449,97.704,-16.393,-15.517,'zinc')
   f.block(x-.481,x+.476,97.59,97.83,-16.459,-15.436,'pewter')
  for a,b in [(0.,1.341),(f.L-1.36,f.L)]:
   f.block(a,b,92.393,95.927,-8.343,-3.641,'anodised')
 with out.begin(p,'Sandstone cassettes and protected glazing',.004)as m:upper(axis(m,key))
 with out.begin(p,'H&M  ·  glazed entrances and No. 40 reception',.004)as m:
  f=axis(m,key)
  for l,r,n,door,z in [(0.,8.953,4,2,65.613),(8.953,23.731,7,3,65.926),(23.731,30.089,3,1,66.21),(30.089,f.L,7,2,66.499)]:
   display(f,l,r,z,70.525,-.052,'','anodised','ivory',n,door,True,False)
   f.block(l,r,69.914,70.58,-.487,.033,'graphite')
   f.block(l,r,69.841,69.934,-.378,.073,'silver')
   for x in seq(l,r,n):f.block(x-.061,x+.061,z-.534,70.584,-.218,.038,'pewter')
  for l,r in [(.024,.641),(22.933,24.054),(29.764,30.431),(43.968,f.L)]:
   cladding(f,l,r,65.121,70.713,-.86,.182,1,6)
   f.block(l,r,65.046,66.368,-.889,.211,'granite',.924,.147)
  for x,w in [(10.889,3.673),(36.849,3.253)]:
   f.sign('H&M',x,.271,70.103,w,1.123,'red',font='sans',extrude=.067)
  f.sign('40',26.873,.272,70.001,1.811,.799,'whiting',font='sans',extrude=.036)
  for x in (1.572,7.169,14.811,18.959,24.745,31.561,42.021):
   f.block(x-.69,x+.69,69.593,69.641,-.382,.347,'linenroom')
def mount(out):
 key='mount';path=zone(out,key,'53–59  ·  Mount Royal','Panelled hotel, upper bays and Marks & Spencer below.')
 with out.begin(path,'Mount Royal  ·  back wall & plant')as m:
  f=axis(m,key)
  body(m,key,62.9,91.453,[f],'renderdark',1.,.172,1.176)
  f.block(.514,f.L-.23,91.316,91.673,-11.446,-.991,'pewter',.866,.237)
  for a,b in [(5.221,19.631),(23.756,36.998),(37.015,42.567)]:
   f.block(a,b,91.281,94.881,-11.796,-6.489,'renderdark',.91,.211)
   f.block(a-.109,b+.123,94.805,95.063,-11.865,-6.291,'zinc')
   for q in seq(a+.229,b-.229,max(1,int((b-a)/2.111))):
    f.block(q-.08,q+.08,91.557,94.773,-6.574,-6.357,'pewter')
  body(m,313576423,62.6,88.513,ma='renderdark',w=.224)
 with out.begin(path,'Canted bays, window boxes and hotel lettering',.004)as m:
  f=axis(m,key)
  zrow=seq(73.207,88.634,5)
  axes=seq(.42,f.L-.41,14)
  for i,(l,r)in enumerate(pairs(axes)):
   a=l+.573;b=r-.573
   for j,(z,h)in enumerate(pairs(zrow)):
    sidewalls=[f.sub(l,a,-.427,.09),f.sub(a,b,.09),f.sub(b,r,.09,-.427)]
    for k,g in enumerate(sidewalls):
     v=h-.327;w=z+.667
     g.block(0,g.L,z,w,-.391,.0,'grey',.918,.144)
     g.block(0,g.L,v,h,-.401,.01,'grey',.963,.198)
     g.block(-.031,g.L+.04,w-.117,w,-.243,.073,'coping',.9,.209)
     pane(g,.5*g.L,w,v,g.L-.028,0,cols=2 if k==1 else 1,rows=2,frame='anodised',rim=.07,depth=.117,warm=.051,detail=k==1)
     g.block(0,.102,w,v,-.256,.004,'lime',.89,.23)
     g.block(g.L-.081,g.L,w,v,-.253,.013,'lime',.891,.221)
   f.block(l-.101,l+.101,73.159,88.626,-.667,-.237,'grey',.965,.229)
  for a,b in [(0,.538),(f.L-.544,f.L)]:f.block(a,b,73.181,91.51,-1.327,.046,'grey',.951,.211)
  cladding(f,.373,f.L-.413,88.631,89.538,-.921,.06,14,1,'grey',.998,.087)
  optics(f,.461,f.L-.423,89.541,91.255,-.718,28,'office')
  for u in axes:f.block(u-.121,u+.121,89.501,91.254,-.815,-.162,'grey',1.,.21)
  f.block(-.012,f.L+.013,91.252,91.564,-1.664,.018,'coping',1.,.137)
  f.sign('MOUNT  ROYAL  HOTEL',f.L*.5,.154,89.093,17.058,.691,'railblack',font='roman',extrude=.048)
  f.block(0,f.L,73.022,73.412,-1.341,.173,'grey',.951,.244)
  optics(f,.057,f.L-.064,69.125,73.131,-.283,25,'shop')
  for u in axes:f.block(u-.144,u+.144,69.018,73.145,-.763,.002,'grey',.888,.257)
  for a,b,n,name,z in [(0.,15.693,7,'M&S',64.61),(15.693,36.747,9,'MARKS & SPENCER',64.891),(36.747,f.L,3,'MOUNT ROYAL',65.118)]:
   display(f,a,b,z,69.551,.0,name,'ink','ivory',n,n//2)
def main(out):
 forty(out);mount(out)
