"""Enoteca and coffee shop. Crowstepped stone gables at the far end of the shot."""
from lowerodd import *
def fern(f,x,d,z,s=.83):
 # Cordyline planter outside the restaurant.
 R=rng('cordyline',x,d,z)
 p=f.at(x,d)
 f.m.lathe(p,[(z+.043,.223),(z+.482,.297),(z+.534,.297),(z+.548,.245)],'pub_charcoal',4,.942,.131,pi*.25)
 f.m.cyl(p,z+.491,z+.521,.243,'earth',8)
 f.m.cyl(p,z+.506,z+.811,.045,'pub_tavern',7)
 for i in range(56):
  a=i*2.399;reach=R.uniform(.201,.535)*s;h=R.uniform(.293,.866)*s
  hue=R.choice(['pub_bracken','pub_ivy','pub_leaf','pub_rose','pub_port','pub_laurel'])
  w=R.uniform(.014,.032)*s
  def at(t,r):
   u=xyplus(p,a,reach*t**1.19)
   return (*xyplus(u,a+pi*.5,r*w*(1-t**3)),z+.802+h*t-.772*reach*t**3)
  for j in range(5):
   u=j/5;v=(j+1)/5
   f.m.face([at(u,-1),at(u,1),at(v,1),at(v,-1)],hue,1.025+.116*sin(i))
def ecco(f,j,U):
 h=70.557;L=U;z=66.819
 a=f.sub(0,L);m=a.swap(j);s=m.sub(.093,L-.093,-.088)
 shell(s,.043,s.L-.179,z,h-.244,4.129,'pub_stain','pub_butcher','pub_ink')
 # Two-member original shop opening. In wet weather the French doors close.
 for u in [.134,2.362,L-.152]:
  a.block(u-.132,u+.131,z-.743,h,-.277,.143,'pub_ivory')
  a.block(u-.152,u+.149,z-.527,z+.239,-.204,.163,'pub_oat')
  a.rod((u+.092,.138,z+.219),(u+.092,.138,h-.431),.018,'ivory',6)
 a.block(.029,L-.026,h-.476,h,-.198,.139,'pub_ivory')
 a.sign('ecco vino',L*.494,.161,h-.277,L*.474,.317,'pub_ink',font='roman',tracking=1.044,extrude=.017)
 for i,(l,r)in enumerate([(.279,2.224),(2.505,L-.293)]):
  x=(l+r)*.5
  a.block(l,r,h-1.187,h-.496,-.259,.018,'pub_dark')
  a.windowframe(x,h-1.224,r-l,.748,.049,-.243,.067,'pub_ink')
  if i:
   a.sign('ENOTECA',x,.037,h-.746,2.019,.171,'pub_ticket',font='roman',tracking=1.45)
   a.sign('Food   Wine   Beer',x,.039,h-1.04,2.247,.134,'pub_ticket',font='roman')
   display(a,l,r,z-.037,h-1.207,'pub_ink',5,.518,.251,0)
   for k in range(4):a.block(l,r,z+.622+.351*k,z+.643+.351*k,-.067,.026,'pub_ink')
  else:
   g=a.sub(0,L,-.284)
   tradedoor(g,x,z-.139,r-l,h-1.162,'pub_dark',2,'','roman',True,False)
   for u in [l,r]:a.block(u-.051,u+.053,z-.359,h-1.024,-.529,.105,'pub_ink')
   a.block(l-.035,r+.042,z-.611,z-.208,-.071,.473,'granite')
   for v in seq(.43,2.11,4):g.block(l,r,z+v,z+v+.027,-.102,-.039,'pub_ink')
  a.block(l-.037,r+.035,h-1.268,h-1.157,-.134,.332,'pub_awning')
  for u in [l+.052,r-.048]:a.rod((u,.101,h-1.472),(u,.319,h-1.266),.027,'pub_dark',7)
  a.rod((l,.298,h-1.241),(r,.298,h-1.241),.056,'pub_coal',10)
  pierlight(a,x,h+.041,.463,'rail',True)
 merchandise(m,[(2.542,L-.329)],L,z,h-.654,4.14,Store('Enoteca','pub_ink','dining'),1)
 # Tall stemmed glasses, wine bottles, paired café chairs and chalkboard.
 for x in seq(2.93,L-.682,2):
  Z=grade(*a.at(x,.779))+.147
  table(a,x,.717,Z,.352,.767,'pub_butcher','pub_ink',True)
  for v in [-1,1]:fold(a,x+.104*v,.717+v*.576,grade(*a.at(x,.717+v*.576))+.131,pi*.5*(1+v)+.186*sin(x*7),'pub_elm','iron')
  bottle(a.m,a.at(x-.109,.669),Z+.769,.247,'pub_merlot','pub_ticket',False)
  a.m.lathe(a.at(x+.146,.756),[(Z+.771,.043),(Z+.785,.044),(Z+.793,.004),(Z+.842,.004),(Z+.867,.043),(Z+.922,.047),(Z+.974,.043)],'canopy',10)
 fern(a,.482,1.046,grade(*a.at(.482,1.046))+.124)
 fern(a,L-.169,.746,grade(*a.at(L-.169,.746))+.119)
 easel(a,2.157,1.27,grade(*a.at(2.157,1.259))+.141,[('vino',1.58,'ivory','brush'),'','By the glass','Risotto','Mussels','Sea trout','',('Lunch',1.37,'ivory','italic')],.623,1.101,'pub_dark',.066)
 return box(.149,z-.631,L-.15,h-.159)
def enoteca(out):
 path=out.group('04 / Cockburn Street / 19–21 · Enoteca','Strapped twin crowsteps with moulded kneelers and a studded central timber dormer',HES='LB28574')
 with out.begin(path,'Two tenancies · individual stone courses')as m,out.begin(path,'Stop chamfers · double lights · crowsteps',.0058)as j,out.begin(path,'Venetian glass and folding bistro chairs',.0038)as b,out.begin(path,'Coffee counter and wine bar')as inside,out.begin(path,'Ridge lead and timber dormer')as r:
  f=m.wall(F,G);L=f.L;t=f.swap(j);s=f.swap(b);q=f.swap(r)
  U=6.561
  holes=[ecco(s,inside,U)]
  opt=Store('BLUEPRINT','pub_charcoal','cafe','21','narrow','pub_ticket',.715,1,2,False,.503,2,.44,'',.878,.537,False,4.304,.632)
  tenancy(s,U+.041,L-.063,67.243,70.563,opt,inside,1)
  holes.append(box(U+.055,66.681,L-.118,70.443))
  s.block(U+.069,L-.07,69.891,70.023,.101,.132,'pub_brass',.853,.147)
  for i,x in enumerate([7.513,9.279]):
   s.sign('BARISTA'if i==0 else 'COFFEE',x,.023,69.376,1.331,.147,'pub_gilt',font='roman')
  for x in [7.233,8.022,8.856]:
   z=grade(*s.at(x,.639))+.138
   fold(s,x,.613,z,.15*cos(x*3.47),'pub_sage','rail',False)
  s.block(U-.031,U+.074,66.615,70.379,-.083,.122,'pub_ivory')
  pts=[F,G,R6,(-50.286,214.227),(-46.196,213.887),R5]
  head=77.834
  for x in [1.881,4.25,8.297,10.693]:
   w=Light(x,71.239,1.279,2.184,1,1,'whitewood','slim',trim='dress')
   holes.append(w.poly());sash(t,w,1)
  gaps=[]
  for x in [3.036,L-3.104]:
   v=Light(x,74.77,2.334,2.017,1,2,'whitewood','roll',trim='dress')
   holes.append(v.poly());sash(t,v,1)
   gable(t,x,head-.016,5.315,81.714,4.966,'crow',Light(x,head+.419,1.066,1.424,1,1,'sash','tab'),'stug',topper=True)
   gaps.append(recess(q,x,1.517,1.812))
   # Label mould over the small light, and stone stops at the corners.
   mould(t,x-.85,x+.85,head+2.133,.648,'dress',.157)
   for side in [-1,1]:
    u=x+side*2.559
    for k in range(4):
     w=.12+.051*k;d=.149+.043*k
     t.block(u-w,u+w,head-.561+.122*k,head-.443+.122*k,-.176,d,'dressdark',.87,.213)
    t.block(u-.298,u+.296,head-.081,head+.128,-.106,.304,'pale',.816,.187)
    carved_roundel(t,u,.29,head-.174,.128,'grime',7)
    finial(r,q.at(u,.047),head+.119,.582,'dress')
    # Small copes cut to a gable profile.
    for k in range(1,7):
     mid=x+side*(2.6575-(k+.5)*2.6575/7);high=head-.016+3.896*(k+1)/7
     t.extrusion([(mid-.196,high+.043),(mid+.196,high+.043),(mid,high+.213)],-.396,.099,'coping',.872,.186)
  dormer(q,6.225,77.8,1.557,2.708,'slate','timber',1,3.056,1,'sash')
  gaps.append(recess(q,6.225,1.364,1.117))
  coursing(f,61.033,head,holes,'stug','sneck',.958,baseZ=66.685,sills=[70.557,71.124,74.652,77.733],pipes=[U+.029,L-.118],exposure=1.497,rich=1)
  for z in [70.578,71.066,74.621,77.498]:mould(t,-.046,L+.062,z,1.095 if z<71 else .649,'dress' if z>71 else 'dressdark',.074)
  cable(s,70.705,d=.222,pairs=2)
  for x in [U+.012,L-.137]:
   castpipe(t,x,grade(*f.at(x,.167))+.057,head+.058,.19,.047,'iron',0,1)
  for l,h in [(0,.447),(5.683,5.833),(6.737,6.877),(L-.486,L)]:gutter(t,head-.012,l,h,.154)
  servants(m,j,r,pts[2:],[62.118,65.379,69.132,73.02],head-.091,'rubble')
  for u,v in [(G,R6),(R5,F)]:m.wall(u,v).block(0,dist(u,v),57.324,head,-.19,-.05,'whinstone')
  shape=Polygon(pts)
  for z in [70.713,74.001,77.538]:m.solid(shape.buffer(-.24),z-.121,z,'room')
  pitched(r,shape,head-.032,3.977,F,G,.1,'tiles','rubble',.862,1,.079,notches=unary_union(gaps))
  for x,z in [(.931,83.108),(6.468,83.675),(L-.448,83.091)]:
   stack(q,x,-5.218,78.842,z,1.286,.786,4,'smoke')
