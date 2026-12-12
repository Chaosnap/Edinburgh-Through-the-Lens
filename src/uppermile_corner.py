"""St Giles' Street at the end of High Street, LB30161.
The bowed bay is the junction of two walls. Attic bays are part of the
gable wall rather than dormer façades superimposed on the upper windows.
"""
from uppermile_fabric import *
from joinery import door
from orders import shield

AR=(61.046,307.492)
N3=(60.662,294.691)
TIP=(65.719,305.325)
RADIUS=2.088
BEND=[xyplus(TIP,a,RADIUS) for a in (0.,.308,1.246,pi*.5)]
LONG=(66.983,281.027)
BOUND=[(57.81,280.91),LONG,*BEND,AR,N3,(58.083,294.642),(58.05,290.044)]
PLOT=Polygon(BOUND)
EAVE=104.824

def merchandise(f,l,r,z,h,first,cloth):
 R=rng('knitwear',f.a,l)
 x=(l+r)/2
 f.block(l-.046,r+.057,z-.11,h+.15,-1.468,-1.422,('linenroom' if cloth and not first else 'room') if cloth else 'blackroom')
 f.block(l-.15,r+.142,z-.121,z+.035,-1.597,-.047,'umber')
 for u in [l,r]:f.block(u-.057,u+.052,z-.136,h+.11,-1.461,-.196,'room')
 if not cloth:return
 f.block(l-.042,r+.053,h-.056,h+.119,-1.485,-.064,'canvas')
 rail=z+(h-z)*.715
 f.rod((l,-.977,rail),(r,-.977,rail),.023,'brass',7)
 n=max(3,int((r-l)/.202))
 for u in row(r-l-.12,n,l+.06):
  shade=R.choice(['claret','greenwood','bluegrey','blackwood','muslin','umbercloth','leaf','copper'])
  d=R.uniform(-1.08,-.912)
  y=rail-R.uniform(.83,1.22)
  # Sleeved garments, staggered along a real rack
  f.block(u-.062,u+.071,y,rail-.112,d-.181,d+.242,shade)
  f.block(u-.068,u+.059,y+.144,rail-.169,d+.217,d+.295,shade,.851,.087)
  f.rod((u,d,rail-.152),(u,-.977,rail),.013,'brass',5)
 if not first:
  for i in range(4):
   c=R.choice(['claret','teal','muslin','canvas','greenwood','umbercloth'])
   f.block(x-.346,x+.331,z+.072*i,z+.069+.072*i,-.676,-.226,c)
 p=f.pos(x,-.576,h-.296)
 f.rod((x,-.576,h),(x,-.576,h-.235),.011,'iron',6)
 f.m.ball(p,.074,'lampglow',8,5)
 if not first or R.random()<.65:f.m.out.light(f.m.path,'Linen pendants',f.pos(x,-.45,h-.668),(1.,.57,.243),16.142,.205)

def luxury(f,x,w,z,first,corner=False,title='',cloth=True,paint='ivory',entrance=False):
 l=x-w*.5;r=x+w*.5
 y=z+(.321 if not entrance else -.132)
 h=(95.272 if first else 91.509)
 f.block(l-.099,r+.097,z-.66,y+.086,-.229,.077,paint,.875)
 f.block(l-.059,r+.056,y+.015,y+.136,-.151,.136,paint)
 f.block(l-.035,r+.035,y+.137,h,-.132,-.113,'shopglass'if cloth else 'glass')
 f.windowframe(x,y+.09,w,h-y-.092,.072,-.164,.046,paint)
 if first or not entrance:
  f.block(l,r,h-.511,h-.443,-.169,.022,paint)
  if first and not corner or w>2.05:
   f.block(x-.064,x+.064,y+.06,h,-.168,.084,paint)
  for u,s in ((l,1),(r,-1)):
   f.beam((u,h-.246),(u+s*.223,h-.024),-.088,.037,.083,paint)
 else:
  for u in [l+.086,r-.086]:
   f.block(u-.027,u+.027,y+.718,y+1.236,-.067,.046,'brass')
  f.block(l-.078,r+.069,z-.377,z+.059,-.716,.344,'coping')
  f.block(l-.17,r+.17,z-.428,z-.023,.271,.55,'step')
 merchandise(f,l,r,y+.089,h,first,cloth)
 for u in [l-.118,r+.118]:
  f.block(u-.118,u+.118,z-.363,h+.221,-.223,.135,'dress')
  if not first:
   f.m.lathe(f.at(u,.128),[(z+v,a) for v,a in [(-.37,.127),(.211,.125),(.236,.091),(.463,.087),(2.659,.081),(2.782,.094),(2.833,.131),(2.912,.109)]],'dress',9,.967,.121)
  else:f.block(u-.061,u+.061,z+.11,h-.203,.111,.172,'dress')
  f.block(u-.135,u+.135,h-.354,h-.251,-.083,.203,'dressdark')
  f.block(u-.141,u+.141,h-.251,h-.03,-.054,.203,'dress')
  for j in [-1,0,1]:
   f.beam((u+j*.061,h-.274),(u+j*.109,h-.032),.177,.233,.062,'dressdark')
  f.block(u-.162,u+.162,h-.036,h+.047,-.058,.234,'dressdark')
 f.block(l-.134,r+.134,h,h+.363,-.269,.103,paint,.926)
 if title:
  f.sign(title,x,.112,h+.179,min(w-.064,len(title)*.189),.152 if len(title)<9 else .097,'ink',font='roman',tracking=1.047)
 return box(l,y,r,h-.003)

def gables(f,cuts,centres,mids):
 # Fold the upper sash openings into the stepped silhouette.
 crown=[box(0,84.722,f.L,EAVE)]
 for x,w,H in centres:
  n=8;levels=stepshape(x,EAVE-.05,w,H-EAVE+.05,n)
  crown.append(Polygon(levels))
  for sign in [-1,1]:
   for j in range(n):
    l=x+sign*w*.5*(1-j/n);r=x+sign*w*.5*(1-(j+1)/n)
    y=EAVE+(H-EAVE)*(j+1)/n
    f.block(min(l,r)-.05,max(l,r)+.05,y-.085,y+.076,-.479,.136,'coping',.749,.3)
  f.block(x-.662,x+.662,H-.716,H+1.028,-.565,.064,'ashlar',.894,.232)
  f.block(x-.721,x+.721,H+.976,H+1.097,-.663,.147,'dressdark',.853,.164)
  f.block(x-.788,x+.788,H+1.091,H+1.214,-.717,.202,'coping',.785,.232)
  # The small heraldic tablet distinguishes Bryce's three apex stacks.
  f.block(x-.431,x+.431,H-2.533,H-1.402,-.081,.081,'dressdark')
  shield(f,x,H-1.937,.109,.557,.81,'dress')
 for x in mids:
  width=1.868
  crown.append(Polygon([(x-width/2,EAVE-.05),(x+width/2,EAVE-.05),(x+width/2,105.967),(x,107.282),(x-width/2,105.967)]))
  crest(f,x,105.977,width,1.34,.112,'dressdark')
  finial(f.m,f.at(x,-.05),107.308,.665,'lead',8)
 return unary_union(crown)

def main(out,root):
 path=out.group(root+' / 01   St Giles Street','Three crowsteps and a bow between the whisky merchant and St Giles Street.',HES='LB30161',OSM='288813517 + 288813524')
 with out.begin(path,'Two fronts  ·  the eight bays and High Street')as m,out.begin(path,'Knitwear  ·  Kiltane and the corner entrance',.006)as j,out.begin(path,'Crows, capstones, heraldry and downpipes',.006)as r:
  for idx,(a,b) in enumerate(zip(BOUND,BOUND[1:]+BOUND[:1])):
   f=m.wall(a,b);L=f.L;cuts=[];g=f.swap(j);t=f.swap(r)
   if idx not in range(1,6):
    # Party wall turns against the return already built with Byres' Close.
    if idx==0:
     for z in [88.267,92.617,96.489,100.073,103.691]:
      for x in [1.794,4.484,7.346]:reveal(g,cuts,x,z,1.248,1.75,'sash','glass',(2,2),None)
    shell(f,84.768,EAVE,cuts,'rubble',.85)
    continue
   straight=idx in [1,5];corner=idx==3
   if straight or corner:
    count=8 if idx==1 else 2 if idx==5 else 1
    xs=row(L,count)
    for u,x in enumerate(xs):
     here=ground(f.at(x,.04))
     w=L/count
     primary=idx>1 or u>4
     doorhere=idx==3
     if idx==1 and u==4:
      door(g,x,here,1.233,3.052,'blackwood',1,.643,'dressdark',.083,0)
      cuts.append(box(x-.614,here,x+.614,here+3.048))
      g.block(x-.776,x+.776,91.438,91.966,-.18,.129,'dressdark')
     else:
      title='KILTANE' if doorhere else ('FINEST CASHMERE' if idx==5 and not u else 'HARRIS TWEED' if idx==5 else 'MADE IN SCOTLAND' if u==6 else 'HARRIS TWEED'if u==7 else 'CAFÉ KILTANE' if u==2 else '')
      cuts.append(luxury(g,x,w-(.384 if corner else .468),here,False,corner,title,primary or u<4,'ivory' if primary or u<4 else 'blackwood',doorhere))
     title='EST 1989' if corner else 'KILTANE' if idx==5 and not u or idx==1 and u%4==2 else ''
     cuts.append(luxury(g,x,w-(.331 if corner else .473),92.125,True,corner,title,primary))
     for k,(z,h) in enumerate([(96.493,2.418),(100.128,2.306),(103.588,2.104)]):
      if corner and k==2:continue
      if k==2 and idx==1 and u in [2,5]:width=1.096
      else:width=1.305 if not corner else 1.221
      reveal(g,cuts,x,z,width,h,'sash','glass',(1,2)if k else (2,2),'dressdark',1)
    if idx==1:
     groups=[(L*j/8,5.831,109.801+.228*(j==7))for j in [1,4,7]]
     shape=gables(t,cuts,groups,[L*j/8 for j in [2.5,5.5]])
     for x in [.188,L*3./8,L-.193]:pipe(t,x,91.954,104.465,.177)
    elif idx==5:
     shape=gables(t,cuts,[(L*.5,L-.025,110.191)],[])
     pipe(t,L-.135,91.978,104.42,.242)
    else:shape=box(0,84.683,L,EAVE+.19)
   else:shape=box(0,84.683,L,EAVE+.19)
   shell(f,84.683,110.53,cuts,'stone',1.031,.069,shape,True,.431)
   drift=.072 if straight else .245
   for y in [91.844,95.661]:
    mould(t,-drift,L+drift,y,.767,'aged',.063,'cornice',.758,.186)
   if straight:
    mould(t,.004,L-.006,103.163,.953,'dressdark',.018,'string',.953,.181)
   else:
    mould(t,-.236,L+.236,104.852,1.06,'aged',.03,'cornice',.768,.232)
   if idx in [2,4]:
    for u in [L*.5]:
     for h in [88.586,92.416]:t.block(.026,L-.026,h,h+2.599,-.058,.042,'dressdark')
    t.block(.054,L-.054,89.886,90.134,.047,.076,'patinated')
   if idx==5:
    t.block(.012,1.316,92.105,92.308,.225,.286,'ivory')
    t.sign('HIGH STREET',.66,.295,92.209,1.099,.117,'blackwood')
   if idx==1:
    t.block(L-1.58,L-.041,92.105,92.308,.225,.286,'ivory')
    t.sign('ST GILES STREET',L-.821,.294,92.207,1.411,.114,'blackwood')
  m.solid(PLOT.buffer(-.739,join_style=2),103.594,105.246,'soot',.734,.209)
  for z in [91.917,95.932,99.458,102.769]:
   m.solid(PLOT.buffer(-.224,join_style=2),z-.102,z,'blackroom')
  # Roof returns run from the stepped gables into the main north/south pitch.
  from roofscape import recess
  cuts=[]
  for a,b,n in [(LONG,BEND[0],8),(BEND[3],AR,2)]:
   face=r.wall(a,b)
   for idx,x in enumerate(row(face.L,n)):
    cuts.append(recess(face,x,1.403,1.481,.419))
    face.block(x-.764,x+.764,103.135,106.128,-1.589,-1.501,'blackroom')
  pitched(r,PLOT,EAVE-.036,5.257,LONG,BEND[0],.32,'oldtiles','ashlar',.863,1,.061,notches=unary_union(cuts))
  roofcone(r,TIP,105.215,113.421,RADIUS+.105,14,.045,'tiles',True,.898)
  for a,b,n in [(LONG,BEND[0],8),(BEND[3],AR,2)]:
   f=r.wall(a,b)
   for i in ([1,4,7]if n==8 else [1]):
    x=f.L*i/n;w=f.L/n;A=f.pos(x-w+.152,-.246,104.698);B=f.pos(x,-.246,109.486)
    C=f.pos(x+w-.152,-.246,104.698)
    back=vec(f.pos(0,0,0),f.pos(0,-4.17,0))
    for a1,b1 in [(A,B),(B,C)]:slate(r,[a1,b1,shift(b1,back),shift(a1,back)],'oldtiles',.87,.154)
    r.rod(B,shift(B,back),.093,'ridge',6)
  for u in [.457,9.494,18.695]:
   f=r.wall(LONG,BEND[0]);p=f.at(u,-3.775)
   w=r.wall(f.at(u,-2.885),f.at(u,-4.665))
   stack(w,.89,0,108.138,110.631+.109*sin(u),1.783,.657,4,'smoke',0)
  bow=r.wall(BEND[1],BEND[2]);x=bow.L/2;v=Light(x,105.71,.713,1.187,1,1,'sash','slim')
  gable(bow,x,107.116,1.113,108.423,1.66,'timber',v,'sash',detail=0,topper=False,lower=1.683)
  r.cyl(TIP,113.237,114.491,.037,'iron',7)
  a=r.wall(BEND[1],BEND[2]);q=a.local(TIP);x,d=q
  a.rod((x-.518,d,114.132),(x+.485,d,114.132),.029,'iron',6)
  a.extrusion([(x+.377,114.013),(x+.67,114.132),(x+.377,114.255)],d-.024,d+.024,'brass')
  a.extrusion([(x-.182,114.086),(x-.467,113.952),(x-.467,114.278),(x-.182,114.162)],d-.026,d+.026,'brass')
