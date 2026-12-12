"""A dark point above the ridge. The Hub, LB27542.

Only this distant terminal elevation and its roofwork enter the western
eyelines. The spire axis, with its own foundations, must not move to make it
visible from the reverse of the High Kirk.
"""
from uppermile_fabric import *
from kirk_craft import spring,head,crown,roc,arch_trim
AXIS=(267.523,343.066)
ANGLE=.10192
MA='gothic'
def base(m):return m.wall(AXIS,xyplus(AXIS,ANGLE,1.))
def lancets(f,holes,x,z,top,w,n,ma='glazing',shutters=False):
 rise=w*.691
 p=head(x,z,w,top,rise,6)
 holes.append(p)
 f.poly(p.buffer(.061,join_style=2),-.419,-.328,ma,.637,.188)
 arch_trim(f,crown(x,z,w,top,rise,6),.193,.192,.361,'aged',.712,0)
 sill=top-rise
 f.block(x-w*.5-.192,x+w*.5+.192,z-.172,z+.01,-.151,.167,'aged',.757,.211)
 pitch=w/n
 for j in range(1,n):
  u=x-.5*w+j*pitch
  f.block(u-.059,u+.059,z-.031,sill+.032,-.346,.042,'aged',.673,.203)
 for u in row(w,n,x-w*.5):
  roc(f,spring(u,sill,pitch*.5,pitch*.641,3),.116,.045,'aged',.721)
 if shutters:
  for y in seq(z+.102,sill-.08,max(3,int((sill-z)/.351))):
   for k in range(n):
    u=x-w*.5+k*pitch
    f.section(u+.059,u+pitch-.059,[(-.201,y-.075),(-.113,y-.092),(-.194,y+.144),(-.24,y+.158)],'oxblood',.822,.216)
 else:
  for y in seq(z+.711,sill-.524,max(1,round((sill-z)/1.73))):
   f.block(x-.5*w,x+.5*w,y-.029,y+.027,-.317,-.139,'iron',.642)
 if n>=4:
  h=rise*.338;r=rise*.28
  f.tube(ngon(x,top-rise+h*1.46,r,16),-.009,.079,'aged',6,.816,.172,True)
  for i in range(4):
   x1,y1=xyplus((x,top-rise+h*1.46),i*pi/2,r*.488)
   f.tube(ngon(x1,y1,r*.448,8),-.016,.055,'aged',5,.735,.188,True)
  for i in [-1,1]:
   p=spring(x+i*w*.25,sill,w*.25,rise*.584,5)
   roc(f,p,.119,.054,'aged',.739)
def clock(f,x,z):
 f.rod((x,.062,z),(x,.294,z),1.648,'aged',24,.84,.194)
 f.rod((x,.282,z),(x,.375,z),1.434,'ink',24)
 f.tube(ngon(x,z,1.396,24),.387,.053,'brass',6,.862,.164,True)
 for i in range(12):
  a=tau*i/12.
  p=xyplus((x,z),a,1.173)
  f.rod((p[0],.362,p[1]),(p[0],.419,p[1]),.098,'gold',6)
  f.beam(xyplus((x,z),a,1.006),xyplus((x,z),a,1.314),.336,.442,.097,'gold')
 for a,d in [(.94,.826),(2.28,1.034)]:
  f.beam((x,z),xyplus((x,z),a,d),.389,.448,.104,'gold')
 f.rod((x,.366,z),(x,.464,z),.107,'brass',8)
def aisle_face(m,f):
 holes=[]
 for u in row(f.L,5):
  lancets(f,holes,u,99.871,111.227,3.476,4)
  for s in [-1,1]:lancets(f,holes,u+s*.682,95.819,98.763,.956,1,'glass')
 shell(f,89.213,112.611,holes,'whinstone',.431,.252)
 for y in [95.121,99.238,111.514,112.616]:
  mould(f,-.048,f.L+.04,y,1.342,'aged',.024,'string',.673,.23)
 for u in row(f.L,31):
  f.block(u-.093,u+.093,112.63,113.618,-.334,.072,MA,.835,.226)
 f.block(-.096,f.L+.096,113.477,113.796,-.402,.158,'aged',.756,.237)
 for u in seq(.356,f.L-.356,5):
  f.block(u-.627,u+.627,89.471,111.793,-.216,1.064,'whinstone',.517,.205)
  f.block(u-.533,u+.533,110.261,115.197,-.249,.883,MA,.814,.173)
  for y in [95.081,99.184,105.126,109.551,111.794,114.725]:
   f.block(u-.723,u+.723,y,y+.254,-.277,1.169,'aged',.736,.216)
  pinnacle(m,f.at(u,.376),114.911,120.739,.694)
def pinnacle(m,p,z,h,r):
 # Crockets in rings, each inclined slightly towards the sky.
 ma='aged';R=r*1.117
 m.lathe(p,[(z-.323,R),(z+.142,R),(z+.394,r*.861),(z+.732,r*.878),(z+.843,R*.927),(z+1.068,r*.838),(h-.208,.095),(h,.035)],ma,4,.683,.247,phase=ANGLE+pi/4)
 for j in range(1,5):
  d=j/5.;y=(z+1.068)*(1-d)+(h-.208)*d;w=r*.838*(1-d)+.096*d
  for a in seq(ANGLE+pi/4,ANGLE+pi*2+pi/4,4)[:-1]:
   b=xyplus(p,a,w*.737);c=xyplus(p,a,w+.141)
   m.rod((*b,y-.169),(*c,y+.17),.112,ma,4,.648,.284,r2=.041)
def tower(out,path):
 # Upper four belfry faces linked around the same surveyed centre.
 tag='uppermile.hub.four.faces'
 origin=(*AXIS,114.226)
 with out.begin(path,'The four clock faces  ·  east',origin=origin,prototype=tag)as m:
  frame=base(m);w=4.189;f=m.wall(frame.at(-w,-w),frame.at(-w,w));holes=[]
  for u in [w-1.886,w,w+1.886]:
   mid=abs(u-w)<.3
   for a,b in [(118.263,124.694),(125.313,132.413)]:
    if mid:lancets(f,holes,u,a,b,1.658,2,'claret',True)
    else:lancets(f,holes,u,a+.462,b-.687,.829,1,'blackwood',True)
  shell(f,112.434,132.729,holes,'whinstone',.425,.216)
  clock(f,w,115.836)
  roc(f,spring(w,115.912,1.774,2.107,7),.209,.331,'aged',.792)
  for z in [112.517,117.946,124.706,132.546]:
   mould(f,-.167,f.L+.177,z,1.128,'aged',.166,'string',.735,.232)
  for u in [1.41,w-1.198,w+1.198,f.L-1.41]:
   f.block(u-.117,u+.117,112.48,133.237,-.082,.186,MA,.841,.177)
   pinnacle(m,f.at(u,.004),132.95,136.623,.334)
  for u in row(f.L,9):
   f.block(u-.153,u+.153,132.822,133.924,-.264,.082,'aged',.694,.215)
  f.block(0,f.L,133.763,133.964,-.291,.094,MA)
 for j in range(1,4):out.repeat(path,'Belfry  ·  '+['north','west','south'][j-1],tag,origin,j*pi/2)
 with out.begin(path,'Festival centre   ·   clock tower, door and buttress pairs')as m:
  f=base(m);w=4.217
  ring=[f.at(-w,w),f.at(w,w),f.at(w,-w),f.at(-w,-w)]
  for j,(a,b) in enumerate(zip(ring,ring[1:]+ring[:1])):
   g=m.wall(a,b);x=g.L*.5;holes=[]
   if j==3:
    d=Polygon(pointed(x,92.429,3.883,98.312,1.863))
    holes.append(d)
    g.poly(d,-.502,-.311,'red',.624,.137)
    arch_trim(g,list(d.exterior.coords)[1:-1],.347,.373,.645,'aged',.739,1)
    g.block(x-.057,x+.057,93.116,99.811,-.349,-.113,'ink')
   if j!=1:
    lancets(g,holes,x,100.438,112.39,3.943,6,'glazing')
    for u in [x-2.501,x+2.501]:g.block(u-.116,u+.116,94.037,112.82,-.212,.271,'aged',.683,.184)
   shell(g,89.117,112.572,holes,'whinstone',.436,.203)
   for z in [95.191,99.93,112.662]:mould(g,-.037,g.L+.077,z,1.318,'aged',.147,'string',.78,.184)
   # Buttress stepped in depth and width with paired corner gablets
   for u in [.542,g.L-.542]:
    for z,h,d,wid in [(89.722,114.636,1.304,1.284),(114.477,124.638,1.008,1.118),(124.262,132.903,.865,.967)]:
     g.block(u-wid*.5,u+wid*.5,z,h,-.486,d,'whinstone',.487,.215)
     g.block(u-wid*.49,u-wid*.35,z,h,d-.041,d+.104,'aged',.716,.164)
     g.block(u+wid*.35,u+wid*.49,z,h,d-.041,d+.104,'aged',.702,.189)
     for y in ([95.151,99.924,106.736,h-.201] if h<115 else [h-.194]):
      g.block(u-wid*.592,u+wid*.592,y,y+.298,-.381,d+.226,'aged',.71,.226)
    g.extrusion([(u-.766,115.197),(u+.766,115.197),(u,117.716)],.628,1.427,MA,.778,.221)
    for s in [-1,1]:g.beam((u+s*.762,115.116),(u,117.812),.986,1.521,.168,'aged',.726,.184)
    pinnacle(m,g.at(u,.163),132.811,140.894,.876)
    g.rod((u,.173,135.286),(u,-1.835,137.877),.167,'aged',6,.715,.181)
  f.block(-4.194,4.194,132.17,132.764,-4.194,4.194,MA)
  m.lathe(AXIS,[(132.46,4.253),(133.194,4.207),(134.096,3.287),(137.182,2.991)],'whinstone',8,.429,.214,phase=ANGLE+pi/8)
  for a in seq(ANGLE+pi/4,ANGLE+2*pi+pi/4,4)[:-1]:
   p=xyplus(AXIS,a,4.782);q=xyplus(AXIS,a,2.945)
   m.rod((*p,134.53),(*q,137.124),.194,'aged',5,.737,.172)
 with out.begin(path,'The Hub   ·   eight ribs, diaper courses and cross')as m:
  start=133.782;end=165.324;r=3.092
  def width(z):return .038+r*(end-z)/(end-start)
  phase=ANGLE+pi/8
  m.lathe(AXIS,[(start,width(start)),(end,.042)],MA,8,.563,.221,phase)
  for a in seq(phase,phase+tau,8)[:-1]:
   p=xyplus(AXIS,a,width(start));q=xyplus(AXIS,a,.051)
   m.rod((*p,start),(*q,end),.089,'aged',6,.69,.218,r2=.034)
  for z in seq(136.977,163.083,14):
   r0=width(z)
   m.lathe(AXIS,[(z-.034,r0),(z+.016,r0+.064),(z+.094,r0+.057),(z+.127,r0-.006)],'aged',8,.511,.257,phase)
  m.lathe(AXIS,[(165.021,.114),(165.37,.147),(165.68,.066),(167.633,.047)],'iron',7)
  m.ball((*AXIS,165.359),.172,'brass',8,5)
  p=xyplus(AXIS,ANGLE+pi/2,.624);q=xyplus(AXIS,ANGLE-pi/2,.624)
  m.rod((*p,166.948),(*q,166.948),.046,'iron',6)
  for centre in [(*p,166.948),(*q,166.948),(*AXIS,167.624)]:m.ball(centre,.089,'brass',6,4)

def main(out,root):
 path=out.group(root+' / 06   Castlehill','The former Highland Tolbooth St John’s Church. Distant nave and the ribbed octagon on its real alignment.',HES='LB27542',OSM='42997989')
 tower(out,path)
 with out.begin(path,'The nave   ·   roof, gable ends and reduced west extension')as m:
  f=base(m)
  a,b,c,d=f.at(3.347,9.024),f.at(34.031,9.024),f.at(34.031,-10.446),f.at(3.347,-10.446)
  for p,q in [(b,c),(d,a)]:
   g=m.wall(p,q);x=g.L*.5;holes=[]
   for u in [1.995,g.L-2.148]:
    lancets(g,holes,u,98.922,110.223,1.828,2)
   shell(g,89.127,112.796,holes,'whinstone',.451,.213)
   mould(g,-.154,g.L+.154,112.532,1.027,'aged',.026,'string')
  pitched(m,Polygon([a,b,c,d]),112.659,5.188,a,b,0,'oldtiles','whinstone',.681,1)
  f.block(33.761,44.947,89.013,109.711,-12.692,8.41,'whinstone',.531,.201)
  f.block(33.541,45.113,109.632,110.081,-12.906,8.602,'aged',.687,.209)
  for q,p in [(f.at(34.178,8.44),f.at(44.894,8.44)),(f.at(44.977,8.067),f.at(44.977,-12.68))]:
   g=m.wall(q,p)
   for x in row(g.L,max(3,round(g.L/3.964))):
    for y in [95.06,99.683,104.08]:
     g.block(x-.768,x+.768,y,y+2.797,.001,.04,'glass')
     g.windowframe(x,y,1.579,2.829,.126,-.096,.198,'aged',.763,.233)
     g.block(x-.061,x+.064,y,y+2.796,.027,.147,'aged')
  # North and south buttresses are made from the same masonry.
  tag='uppermile.hub.nave'
  pivot=centroid([a,b,c,d])+(100.,)
  with out.begin(path,'Five bays above Castlehill',origin=pivot,prototype=tag)as t:
   aisle_face(t,t.wall(a,b))
  out.repeat(path,'Five bays to Johnston Terrace',tag,pivot,pi)
