"""The split elevation of 367-381 High Street and both covered portions of Byres' Close."""
from pends import *
from riven import roughcast
import shapely.affinity
from streets import byre
AL=(33.947,303.429)
AR=(61.046,307.492)
N0=(34.544,293.554)
N1=(45.891,294.804)
N2=(47.613,295.413)
N3=(60.662,294.691)
P0=(47.568,280.794)
P1=(47.297,286.485)
P2=(46.736,297.274)
P3=(46.345,305.285)
UPPER=('Byres’ Close',P2,P3,1.521,86.714,88.071,2.257,.263)
LOW=('Byres’ Close · arch',P0,P1,1.677,83.561,85.043,2.616,.284)
HALL=Polygon([N0,N1,(45.931,297.154),(47.539,297.218),N2,N3,AR,AL])
def steps(f,g,x,z,w,top):
 # Retain independent access between the shops, a short stair behind an iron grille.
 h=top-z;L=x-w/2;R=x+w/2
 f.block(L,R,z-.236,z+.041,-2.763,.175,'granite')
 g.block(L,R,z,top,-2.614,-2.574,'room')
 for i in range(8):
  t=.137-i*.216
  f.block(L-.07,R+.07,z-.281,z+.185*(i+1),t-.231,t,'step',.82+.083*sin(i))
  f.block(L-.044,R+.044,z+.185*(i+1)-.038,z+.185*(i+1)+.013,t-.111,t+.027,'coping',.86)
 for u in [L,R]:
  f.block(u-.049,u+.047,z,top,-2.287,.084,'dressdark')
  f.block(u-.1,u+.1,z-.284,top,-.074,.148,'dress')
  f.rod((u-.059,.08,z+1.019),(u-.059,-1.673,z+2.523),.022,'iron',8)
 f.block(L,R,top-.079,top+.114,-2.469,.181,'soot')
 for v in seq(L+.117,R-.116,9):
  f.rod((v,.019,z+.265),(v,.019,z+2.744),.011,'iron',6)
  f.m.lathe(f.at(v,.019),[(z+y,r)for y,r in [(2.739,.014),(2.778,.033),(2.799,.034),(2.869,.006)]],'iron',6)
 for y in [.264,.497,1.268,2.482,2.715]:f.block(L+.037,R-.037,z+y,z+y+.047,-.011,.044,'iron')
 for v in [L+.232,x,R-.232]:
  g.tube(arc(v,z+2.591,.093,16),.031,.012,'iron',6)
 g.block(L+.073,L+.366,z+1.298,z+1.52,.044,.074,'pub_ink')
 g.sign('369',L+.222,.079,z+1.421,.222,.117,'pub_gilt',font='roman')
 door(f.sub(0,f.L,-1.784),x,z+1.47,w-.143,2.107,'pub_ink',1,.07,'dressdark',.108)
 f.m.out.light(f.m.path,'Open stair',f.pos(x,-.673,z+3.126),[1,.537,.272],19,.177)
def high(out,path):
 with out.begin(path,'Irregular bays  ·  ashlar refronting') as m,out.begin(path,'Plaster rosettes  ·  cornices and first floor')as r,out.begin(path,'Shop fronts  ·  Byres and Weavers',.0038)as j,out.begin(path,'Tartan and malts  ·  floor and lit displays')as inn:
  f=m.wall(AR,AL);t=f.swap(r);g=f.swap(j);L=f.L
  x=f.local(P3)[0];z=88.071;split=x+.99
  holes=[Polygon(arcwindow(x,z-.433,1.563,z+2.257,.263,18))]
  round_crown(g,x,z-.284,1.563,2.541,.263,'Byres’ Close')
  pend_lights(g,x,91.36,'iron')
  # The ground-floor tenants change. Retain the two florid pilasters, the cast
  # console kneelers at the western end and the tall stair between the shops.
  tenants=[(.112,6.197,88.303,91.767,Store('ROYAL   MILE   WHISKIES','pub_green','off','','roman','pub_gilt',.492,1,1,False,.563,0,.236,'',.941,.476)),
           (7.544,x-1.029,88.228,91.781,Store('MARCHBRAE','pub_ink','cloth','','sans','pub_ticket',.45,2,2,True,.526,2,.453,'',.98,.55)),
           (split+.154,21.391,88.139,91.612,Store('JAMES  PRINGLE  WEAVERS','pub_fir','cloth','371','carved','pub_gilt',.497,2,1,True,.581,2,.445,'',.837,.461)),
           (23.348,L-.088,88.056,91.599,Store('ness','pub_charcoal','bag','367','light','pub_ticket',.286,1,1,False,.579,0,.116,'',1.17,.442))]
  tenants[0][-1].width_factor=.917
  tenants[2][-1].roomdepth=2.876
  for l,h,base,v,shop in tenants:
   if shop.number=='371':l+=.081
   holes.append(box(l,base-.374,h,v-.133))
   tenancy(g,l,h,base,v,shop,inn,1)
  for u in [.181,6.094]:
   console(t,u,.112,91.422,.344,.738,'dressdark',1)
  # Cream lettering on the dark awning board and gilded tumbler marks.
  g.block(.289,6.021,91.679,91.941,.102,.233,'pub_dark')
  g.sign('SPECIALIST     WHISKY     MERCHANTS',3.147,.24,91.786,4.568,.136,'pub_ticket',font='roman')
  for u in [.515,5.787]:
   g.windowframe(u,91.395,.156,.173,.015,.152,.176,'pub_gilt')
   g.rod((u,.168,91.374),(u,.168,91.432),.011,'pub_gilt',8)
  x0=6.871
  holes.append(Polygon(arcwindow(x0,87.766,1.154,90.705,.546)))
  door(g,x0,88.283,1.151,2.951,'pub_teal',1,.597,'dressdark',.165,2)
  g.sign('ROYAL MILE',x0,-.086,90.058,.823,.104,'pub_gilt',font='roman')
  g.sign('APARTMENTS',x0,-.086,89.874,.783,.086,'pub_gilt',font='roman')
  arch_trim(g,x0,88.2,1.157,2.509,.549,'pub_sea',.169)
  steps(g,t,22.339,88.106,1.511,91.762)
  holes.append(box(21.568,87.692,23.111,91.761))
  for u in [split+.278,21.28]:
   order(t,u,88.073,3.024,.247,.182,'dress','corinthian',True)
   t.block(u-.195,u+.195,91.039,91.744,-.221,.288,'dress')
   carved_roundel(t,u,.309,91.383,.132,'dressdark',9)
  left=seq(1.768,13.197,3);right=[16.768,18.657,20.447,22.352,24.139,26.148]
  for side,xs in enumerate([left,right]):
   levels=([(92.131,2.421),(95.817,2.263),(99.294,2.131),(102.554,1.739)]if not side else [(92.003,1.892),(94.827,1.827),(97.574,1.737),(100.19,1.619),(102.796,1.511)])
   for n,u in enumerate(xs):
    for l,(y,h)in enumerate(levels):
     blind=side and n==3
     v=Light(u,y,1.446 if not side else 1.011,h,2 if not side else 3,1,'whitewood'if side else 'sash','slim',trim='dressdark',lit=.032)
     holes.append(v.poly())
     if blind:
      g.block(u-.499,u+.5,y,y+h,-.336,-.137,'renderdark',.822,.258)
      margins(g,v,1)
     else:sash(g,v,1)
     if not side and not l:
      t.block(u-.781,u+.781,91.944,92.117,-.151,.189,'dressdark')
      t.block(u-.774,u+.77,94.649,94.908,-.217,.138,'dressdark')
   l=0 if not side else split;h=L if side else split
   mould(g,l-.059,h+.052,91.698 if side else 91.908,1.039,'dressdark',.117,'belt')
   mould(g,l-.034,h+.041,94.137 if side else 95.111,.922,'dressdark',.088)
   mould(g,l-.021,h+.099,104.639,1.051 if not side else .801,'dressdark',.116,'cornice')
  for u in [.326,3.815,7.527,11.276,15.36]:
   t.block(u-.233,u+.233,92.035,95.191,-.19,.122,'dress')
   t.block(u-.199,u+.199,92.164,94.647,.114,.161,'dressdark')
   t.block(u-.12,u+.12,92.321,94.454,.147,.174,'stone')
   t.block(u-.266,u+.267,94.583,95.089,-.094,.188,'dress')
   carved_roundel(t,u,.193,94.829,.209,'dressdark',8)
   mould(t,u-.307,u+.31,94.981,.631,'dress',.191)
  tooth(t,.087,split-.134,104.627,36,'dressdark',.264,.213,.225)
  pipes=[.685,10.342,15.784,23.304,L-.247]
  coursing(f,85.671,105.213,holes,'stone','ashlar',1.118,baseZ=88.212,sills=[91.638,94.007,95.028,99.013,102.113,104.527],pipes=pipes,exposure=1.33,rich=1)
  for x in pipes:castpipe(g,x,91.893 if x<L-.284 else 88.084,105.362,.121,.054,'rail',.005,2)
  gutter(t,105.265,-.029,L+.057,.233)
  for u in [10.315,23.281]:
   lamp(g,u,92.784,1.012,'rail',.946,True,44)
def main(out):
 path=out.group('07 / High Street / 367–381 · The weavers','Two roof lines, six floors behind the eastern parapet, the narrow access to Byres’ Close and the merchants’ windows.',HES='LB29052',OSM='288813519 and 69907223')
 high(out,path);back(out,path);wings(out,path)
 for row in [UPPER,LOW]:bore(out,path,row)

def back(out,path):
 with out.begin(path,'The two rear ranges  ·  harling to the court')as m,out.begin(path,'Garden stairs  ·  external downpipes and attic frames')as j,out.begin(path,'Wall-head stacks  ·  two ladders of cans')as r:
  a=(45.943,297.272);b=(47.552,297.361)
  ring=[AL,N0,(36.701,292.613),(38.842,292.694),(39.033,289.317),(46.39,289.526),a,b,N2,N3,AR,AL]
  for k,(p,q) in enumerate(zip(ring,ring[1:])):
   f=m.wall(p,q);g=f.swap(j);L=f.L;windows=[];holes=[]
   if k==10:continue
   if k in (0,9):
    f.block(0,L,85.016,105.197,-.266,-.004,'ashlar',.836,.209)
    continue
   if k==6:
    x=f.local(P2)[0];z=UPPER[5]
    holes.append(Polygon(arcwindow(x,z-.366,1.545,z+2.257,.263,15)))
    arch_trim(g,x,z-.341,1.566,2.606,.263,'dressdark',.133)
   if k in (1,2,3,4,5,7,8):
    if k==8:xs=[2.122,4.648,7.409,10.134,12.077]
    elif k==4:xs=[1.816,4.388,6.031]
    elif k==5:xs=[1.588,4.221,6.675]
    else:xs=[L*.5]
    for n,x in enumerate(xs):
     levels=[(86.244,1.612),(89.297,1.739),(92.429,1.82),(95.637,1.77),(98.813,1.868),(102.154,1.68)]
     for y,h in levels:
      if k==3 and y<89:continue
      if k==8 and n<3 and y<101:continue
      if k==4 and y<95:continue
      if k==7 and y<91:continue
      if k==5 and y<87:
       if n!=1:continue
       door(g,x,86.355,1.09,2.247,'oak',1,.142,'dressdark',.142)
       holes.append(box(x-.561,86.321,x+.561,88.617))
       g.block(x-.722,x+.72,85.683,86.32,-.129,.261,'step')
       g.block(x-.664,x+.664,85.676,86.13,-.149,.467,'step')
       continue
      windows.append(Light(x,y,1.022 if k!=7 else .761,h,3,1,'sash','slim',trim='dressdark'if k!=2 else 'grey',lit=.027))
    for v in windows:sash(g,v,1 if k==5 or v.z<91 else 0);holes.append(v.poly())
   if k in [1,2,3,5,6,7]:
    coursing(f,83.501,94.432,holes,'stone','rustic',.988,baseZ=85.652,sills=[89.13,92.136],pipes=[.263],exposure=1.251,rich=1)
    coursing(f,94.432,105.224,holes,'harled','sneck',.843,rich=-1)
    castpipe(g,.213,grade(*g.at(.221,.123))+.127,105.266,.094,.047,'rail')
    if k==5:lamp(g,L-.821,89.182,.416,'iron',.683,True,21)
    if k==2:lamp(g,.263,88.311,.534,'iron',.699,True,18)
   else:coursing(f,83.887,105.159,holes,'rubble',tone=1.093,rich=-1)
   gutter(g,105.232,-.044,L+.043,.173)
  h=Polygon(ring).buffer(0)
  m.solid(h.buffer(-.211,join_style=2),91.793,91.953,'room')
  for zz in [95.279,98.474,101.934,104.939]:m.solid(h.buffer(-.34),zz-.12,zz,'blackroom')
  f=r.wall(AR,AL);g=r.wall(N2,N3);L=f.L
  cuts=[]
  for x in [1.922,5.619,9.282,12.971,17.826,20.744,23.889,25.944]:
   dormer(f,x,105.306,1.451,1.981,'grey','timber',1,3.827,1,'sash')
   cuts.append(recess(f,x,1.349,.976))
  scots(r,h,105.117,3.18,.651,'tiles',.772,1,.092,notches=unary_union(cuts))
  for x,d,z,h0,w in [(.398,-5.423,105.073,109.838,1.114),(7.217,-6.11,106.043,109.756,1.81),(14.662,-4.945,106.149,108.874,1.879),(20.266,-5.384,107.196,109.529,1.366),(26.967,-5.654,104.247,110.049,1.369)]:
   stack(f,x,d,z,h0,w,.878,4,'smoke',1)
   for q in seq(x-w*.37,x+w*.37,3):
    r.lathe(f.at(q,d+.034),[(h0+.088,.121),(h0+.416,.107),(h0+.489,.149),(h0+.531,.116),(h0+.546,.075),(h0+.216,.079)],'pots',11)

def wings(out,path):
 A=(46.56,280.791);B=(57.81,280.91);C=(58.05,290.044);D=(55.484,289.977)
 E=(55.287,294.82);F=(48.264,295.363);G=(48.187,286.487);H=(46.509,286.444)
 pts=[A,B,C,D,E,F,G,H]
 with out.begin(path,'The little pend  ·  under the high wing')as m,out.begin(path,'Chambers  ·  risers and wall lights')as j,out.begin(path,'A long gable  ·  cut skews and roof hatches')as r:
  for k,(p,q)in enumerate(zip(pts,pts[1:]+pts[:1])):
   f=m.wall(p,q);g=f.swap(j);t=f.swap(r);L=f.L;holes=[];windows=[]
   if k==0 or k==6:
    x=f.local(P0 if k==0 else P1)[0];z=83.564 if not k else 85.036
    holes.append(Polygon(arcwindow(x,z-.53,1.719,z+2.613,.284,18)))
    arch_trim(g,x,z-.192,1.681,2.807,.284,'dressdark',.17)
    if k==0:
     g.block(.056,2.291,86.537,86.851,-.211,.083,'dressdark')
     g.sign('BYRES’   CLOSE',x+.066,.102,86.704,1.314,.137,'pub_ticket',font='carved')
     lamp(g,2.52,86.363,.663,'rail',.74,True,29)
     xs=[1.477,3.817,6.973,9.482]
    else:xs=[.851]
   elif k==5:xs=[1.417,4.02,6.478,7.877]
   elif k==7:
    # Common wall with the old east range.
    f.block(0,L,82.461,97.179,-.181,.019,'rubble')
    continue
   else:xs=seq(1.23,L-1.216,max(1,round((L-2.46)/2.837)))if L>4 else [L*.5]
   for i,x in enumerate(xs):
    for j0,z in enumerate([84.317,87.365,90.221,93.164,96.038]):
     if (k in [6,5] or (not k and i==0))and not j0:continue
     if k==6 and j0==1:continue
     if k==4 and z<96:continue
     if k==5 and i==0 and j0==1:
      door(g,x,86.487,1.184,2.199,'greenwood',1,.243,'dressdark',.153)
      holes.append(box(x-.594,86.43,x+.594,88.686))
      g.block(x-.737,x+.731,85.967,86.447,-.184,.211,'step')
      lamp(g,x+1.14,89.472,.482,'rail',.742,True,24)
      continue
     if k==5 and i==3 and j0<3:continue
     windows.append(Light(x,z,.958 if i!=3 else .796,1.592 if j0<4 else 1.321,3,1,'sash','slim',trim='dressdark',lit=.028))
   for v in windows:sash(g,v,1 if v.z<92 else 0);holes.append(v.poly())
   if k in [0,5,6]:
    coursing(f,81.621,98.124,holes,'smoke','rustic',1.16,baseZ=84.321,sills=[86.477,89.686,92.813,95.736,97.82],pipes=[L-.372],exposure=1.14,rich=1)
    if k in [0,5]:
     castpipe(g,L-.431,grade(*g.at(L-.38,.122)),98.144,.113,.049,'iron',0,2)
   else:coursing(f,81.531,98.083,holes,'ashlar',tone=.82,rich=-1)
   mould(t,-.097,L+.053,97.878,.617,'dressdark',.036)
   gutter(t,98.127,-.07,L+.063,.173)
  body=Polygon(pts)
  for z in [88.956,92.694,95.574]:m.solid(body.buffer(-.185),z-.085,z,'room')
  scots(r,body,98.079,3.211,.899,'tiles',.834,1,.112)
  f=r.wall(A,B)
  for x in [2.093,5.327,9.239]:dormer(f,x,98.292,1.441,1.777,'stone','timber',1,2.359,1)
  for x in [3.272,7.668]:stack(f,x,-4.383,99.011,102.653,1.144,.693,3,'smoke')
