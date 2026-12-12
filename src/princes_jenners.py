"""Jenners before the fire. LB29505, splayed corner and flying buttresses."""
from princes_lib import *
from princes_forsyth import maid
KEY='jenners'
S='stone'
B='rose'
K='brown'
K2='brown'
FLOORS=[71.316,75.612,79.712,83.538,87.001,90.597]
def arcade(f,a,b,d,z,h,portal=False,side=False):
 c=(a+b)*.5
 w=(b-a)-(.893 if side else 1.517)
 r=w*.5
 rise=min(r*.84,(h-z)*.355)
 top=h-.705;spring=top-rise
 # Stone arch carries the upper storey, with a separate fanlight and wrought radial bars.
 with Skin(f,a,b,z-.736,h,S,.981,.224,d,.531 if not side else 0.,[h])as wall:
  wall.light(c,z-.209,top,w,rise=rise,cols=max(2,round(w/1.226)),rows=1,frame='blackwood',
             glass='glass',stone=B,casing=.208,depth=.242,detail=not side)
  if portal:
   entry=min(1.289,w*.393)
   f.block(c-entry,c+entry,z-.463,z+2.753,d-.31,d-.104,'mahogany')
   for x in (c-entry*.5,c+entry*.5):pane(f,x,z+.135,z+2.458,entry-.161,d+.056,rows=1,frame='brass',rim=.043,depth=.123,glass='stationglass')
   pediment(f,c,d+.181,z+2.88,w+.43,.854,B,True)
  f.block(a+.142,b-.144,z-.517,z+.29,d-.313,d+.123,K,.817,.322)
  f.block(c-r,c+r,spring-.027,spring+.074,d-.313,d-.108,'railblack')
  if not side:
   for q in seq(0.,pi,8)[1:-1]:
    f.rod((c,d-.134,spring),(c+cos(q)*r,d-.134,spring+sin(q)*rise),.033,'blackwood',5)
   f.block(c-.208,c+.209,top-.021,top+.431,d+.051,d+.336,B,.954,.184)
   for q in (a+.259,b-.259):
    f.block(q-.182,q+.182,z-.397,h,d-.061,d+.198,S,.896,.238)
    f.block(q-.218,q+.218,spring-.217,spring+.133,d-.076,d+.319,B,.93,.191)
   f.block(c-r+.095,c+r-.094,z+2.127,z+2.252,d-.196,d-.121,'warmroom')
def swans(f,c,d,z,width,height,ma=B):
 # Curving broken pediment with volutes and a central urn.
 span=width*.5
 for s in (-1,1):
  path=[(c+s*span*(1-.752*t1),z+height*(.61*t1+.41*sin(.863*pi*t1)))for t1 in seq(0,1,7)]
  for a,b in pairs(path):f.beam(a,b,d-.029,d+.254,.188,ma,.96,.221)
  f.tube([(x,y+.118)for x,y in path],d+.218,.052,ma,5)
  x,y=path[-1];f.rod((x,d-.022,y-.146),(x,d+.292,y-.146),.212,ma,8,.893,.148)
  f.rod((x,d+.259,y-.148),(x,d+.357,y-.148),.103,K2,7,.924,.242)
 f.block(c-.257,c+.261,z-.024,z+.553*height,d-.145,d+.149,S,.958,.127)
 urn(f,c,d+.023,z+.532*height,max(.582,height*.411),ma)
def window(f,l,r,d,z,h,j,side=False,important=False):
 c=(l+r)*.5;w=r-l
 a=l+(.559 if side else .927);b=r-(.559 if side else .927)
 q=(b-a)
 arch=(j==4)
 spandrel=(.961 if arch else .681)
 thick=.142 if not side else .109
 lo=z+.663;hi=h-spandrel
 relief=.421 if (not side or important) else .0
 with Skin(f,l,r,z,h,S,.893,.239+.037*j,d,relief,[h-.176],[l,r])as wall:
  if arch:
   n=max(1,round(q/1.81))
   for x,y in pairs(seq(a,b,n)):
    width=y-x-.218
    wall.light((x+y)*.5,lo,hi,width,rise=min(.763,width*.49),cols=1,rows=2,frame='blackwood',rim=.065,stone=B,casing=.12,sill=S,detail=not side,warm=.047)
   if important or not side:
    swans(f,c,d+.079,hi-.253,w-.516,1.339,B)
  else:
   n=max(2,round(q/(1.358 if j<3 else 1.172)))
   wall.light(c,lo,hi,q,rows=2 if j<3 else 3,cols=n*(2 if j==3 else 1),frame='umber',rim=.064,sill=S,stone=B,casing=.117,warm=.107,detail=not side)
   for x in seq(a,b,n)[1:-1]:
    f.block(x-thick*.5,x+thick*.5,lo,hi,d-.274,d+.111,S,.955,.191)
   if j<3:
    f.block(a-.031,b+.031,hi-.882,hi-.741,d-.238,d+.081,S,.916,.184)
   if not side or important:
    band(f,hi+.072,d+.014,B,.693,'string',a-.224,b+.224,.231)
  if side and not important:
   for x in (l+.187,r-.187):
    f.block(x-.121,x+.121,z+.214,h-.29,d-.064,d+.163,B,.903,.252)
   return
  # Paired shafts, replaced with caryatids on the canted first floor.
  if j==0 and important:
   for x in [a-.356,b+.356]:maid(f,x,d+.244,z+.325,1.234,S)
  else:
   repeat_columns(f,[a-.332,b+.332],d+.142,z+.218,h-.314,.174 if not side else .132,B,0)
  if j in (0,2,4):
   if j==4:
    pedestals(f,a-.205,b+.213,d+.279,z+.037,z+.772,max(3,round(q/.423)),S)
   else:
    f.block(a-.136,b+.136,z+.072,z+.616,d+.025,d+.188,K,.941,.257)
    for x,y in pairs(seq(a-.033,b+.041,n if not arch else 2)):
     path=[(x+.034,z+.314),((x+y)*.5,z+.522),(y-.034,z+.314),((x+y)*.5,z+.126)]
     f.tube(path,d+.231,.045,S,4,closed=True)
     f.rod(((x+y)*.5,d+.177,z+.323),((x+y)*.5,d+.274,z+.323),.114,B,7)
    f.block(a-.198,b+.199,z+.536,z+.718,d-.143,d+.358,B,.927,.165)
  else:
   for x in centres(a,b,n):
    f.block(x-.343,x+.343,z+.245,z+.559,d-.052,d+.141,B,.921,.246)
    f.block(x-.242,x+.242,z+.316,z+.468,d+.127,d+.181,K2,.841,.289)
def facade(f,side=False,cant=False):
 if side:pts=seq(0.,f.L,16)
 elif cant:pts=[0.,f.L]
 else:pts=[0.,7.297,14.653,22.857,28.751,f.L]
 for i,(l,r)in enumerate(pairs(pts)):
  important=cant or (not side and i in (2,4)) or (side and i in (0,5,8,12,15))
  d=(.367 if important else .161 if not side and i<=1 else .0)
  z=walk(*f.at((l+r)*.5))
  # South St David climbs several metres over the length of this elevation.
  offset=0. if not side else .238+3.86*min(1,max(.0,(i-2)/10))
  level=[a+offset for a in FLOORS]
  arcade(f,l,r,d,z,level[0],(i==8 if side else i==2 and not cant),side)
  for j,(a,b)in enumerate(pairs(level)):
   window(f,l,r,d,a,b,j,side,important)
   if not side or important:band(f,a-.2,d+.048,B,.751,'belt',l,r)
   else:f.block(l,r,a-.097,a+.198,d-.067,d+.196,B,.94,.228)
  band(f,level[-1]-.332,d+.106,S,1.107,'cornice',l-.025,r+.031)
  if not side or important:tooth(f,l,r,level[-1]-.507,round((r-l)*1.71),B,.267,.312,d+.114,1)
  if not side:
   for x in [l+.209,r-.209]:
    f.block(x-.189,x+.189,level[0],level[-1]-.36,d-.011,d+.175,B,.907,.233)
    f.block(x-.229,x+.229,level[-1]-.493,level[-1]+.53,d-.088,d+.264,S,.962,.214)
    urn(f,x,d+.061,level[-1]+.455,.873,S)
   if not cant:
    fascia(f,l+.356,r-.356,70.284,71.011,d+.382,'J E N N E R S' if i in (0,2,4)else '','bottle','gold','roman')
  elif important:
   f.block(l,r,level[-1]-.074,level[-1]+.755,d-.724,d+.172,K,.881,.249)
   band(f,level[-1]+.621,d,S,.836,'cornice',l-.083,r+.076)
   for x in [l+.392,r-.36]:urn(f,x,d+.122,level[-1]+1.067,.928,S)
def belvedere(m,f):
 p=f.at(f.L*.5,-4.068);a0=f.angle-pi*.5;phase=a0+pi/8
 m.lathe(p,[(89.651,4.845),(91.419,4.875),(91.715,4.996),(91.936,4.806),(92.147,4.497),(94.914,4.48),(95.15,4.914),(95.376,4.904),(95.476,4.394)],S,8,.928,.193,phase)
 def ring(r):
  circle=ngon(*p,r,8,phase)
  for a,b in pairs(circle+circle[:1]):yield m.wall(a,b)
 for q in ring(4.513):
  c=q.L*.5
  for x in (c-.64,c+.64):pane(q,x,92.247,94.767,.981,.292,rise=.465,cols=1,rows=2,stone=S,sill=B,casing=.15,frame='blackwood',detail=False)
  repeat_columns(q,[.162,q.L-.167],.091,92.072,94.977,.153,B,0)
  band(q,94.823,.065,B,.932,'cornice',-.278,q.L+.278)
  pedestals(q,-.154,q.L+.141,.119,95.307,96.167,7,S)
 # Octagonal drum with eight oculi, open flying braces and carved finials.
 m.lathe(p,[(95.327,2.537),(95.689,2.443),(97.968,2.454),(98.196,2.72),(98.391,2.757),(98.501,2.588)],S,8,.943,.184,phase)
 for q in ring(2.484):
  c=q.L*.5
  q.rod((c,-.019,96.978),(c,.104,96.978),.578,'glass',12)
  sweep(q,[(.561,-.136),(.561,.283),(.648,.32),(.694,.254),(.732,.095),(.781,.181),(.807,-.112)],c,96.98,.561,0,tau,14,B)
  band(q,97.976,.044,B,.81,'cornice',-.228,q.L+.228)
  q.block(.189,q.L-.189,98.483,98.912,-.215,.049,S,.953,.171)
  q.block(.112,q.L-.112,98.861,99.018,-.243,.147,B,.922,.199)
  pediment(q,c,.058,99.031,1.17,.397,S)
 for a in seq(phase,phase+tau,8)[:-1]:
  q=m.wall(p,xyplus(p,a,5.))
  path=[(2.178,96.622),(2.348,96.521),(2.591,96.481),(2.806,96.406),(3.135,96.217),(3.425,95.977),(3.662,95.524),(3.794,95.231),(4.58,95.231),
        (4.64,96.075),(4.178,96.215),(3.799,96.488),(3.328,96.934),(2.948,97.521),(2.528,98.187),(2.232,98.176)]
  q.extrusion(path,-.159,.16,S,.961,.225)
  for x,y in pairs(path[9:15]):q.beam(x,y,-.238,.233,.142,B,.931,.186)
  m.cyl(xyplus(p,a,4.529),95.115,96.289,.267,B,8,.929,.23)
  urn(q,4.583,.023,96.187,.909,S)
  q.block(2.189,2.617,97.384,99.027,-.243,.231,B,.936,.224)
  urn(q,2.461,.019,99.027,1.323,S)
 m.cyl(p,98.429,99.186,2.645,'lead',8,.954,.171,r2=.198,phase=phase)
 m.cyl(p,98.337,104.445,.072,'pewter',8,r2=.054)
 m.ball((*p,104.524),.121,'gold',8,4)
def roof(out,path):
 with out.begin(path,'Saloon roof and parapeted wings')as m:
  f=axis(m,KEY);g=axis(m,KEY,25,24);q=axis(m,KEY,24,20)
  body(m,KEY,62.878,90.321,[f,g,q],'ashlar',.922,.187,.398)
  corner(m,f,g,64.876,90.572,.225,.397,B)
  corner(m,g,q,64.871,90.566,.241,.39,B)
  caproof(f,.043,f.L+.546,.093,-12.739,90.245,92.513,1.615)
  caproof(f,.005,15.368,-.498,-11.929,90.335,95.073,3.684)
  caproof(f,16.917,21.103,.026,-11.846,90.412,94.825,1.083)
  f.block(7.424,17.879,90.111,92.173,-54.236,-10.685,'renderdark',.923,.256)
  for i in range(5):
   a=7.467+i*2.06
   f.section(a,a+2.074,[(-53.723,92.083),(-10.811,92.083),(-11.934,92.722),(-52.362,92.673)],'stationglass',.856,.129)
   f.block(a,a+.061,92.189,92.797,-52.837,-11.679,'zinc')
  for j,(l,r)in enumerate(pairs([0.,9.25,17.477,23.39,30.57,36.303,43.69,51.619,q.L])):
   rise=[93.336,92.661,95.217,94.181,95.652,94.482,94.781,94.981][j]
   ridge=[96.543,95.822,98.973,95.418,96.042,95.79,95.438,95.483][j]
   q.block(l,r,90.14,rise,-12.091,-.462,'ashlar',.967,.231)
   caproof(q,l,r,-.221,-11.945,rise-.248,ridge,1.271)
   if j in(2,4,6):
    chimney(q,(l+r)*.5,-1.717,ridge-.638,ridge+.311,1.661,.784,4,'rose')
  for x,v,h in [(1.648,-3.887,95.178),(13.62,-2.235,95.251),(25.106,-5.7,92.753)]:
   chimney(f,x,v,91.837,h,1.235,.871,3,'rose')
 with out.begin(path,'Baroque gables and the shop clock',.006)as m:
  f=axis(m,KEY)
  for u,w,h in [(3.572,6.794,92.63),(10.991,6.865,92.679),(18.88,7.651,95.832),(25.985,4.927,92.343)]:
   z=90.613
   f.block(u-w*.419,u+w*.419,z-.32,h-1.172,-1.494,.326,S,.941,.218)
   if u==18.88:
    f.block(u-2.156,u+2.15,z+.2,h-.371,-2.381,.327,S,.923,.262)
    for x in (u-.764,u+.764):
     pane(f,x,z+.368,z+2.628,1.198,.539,rise=.575,cols=1,rows=2,frame='blackwood',stone=S,sill=B)
    pediment(f,u,.331,z+2.946,4.739,1.741,B,True)
    f.rod((u,.454,z+3.521),(u,.731,z+3.521),.446,K2,12)
    f.rod((u,.719,z+3.521),(u,.796,z+3.521),.343,B,12)
    for x in (u-2.421,u+2.421):
     f.block(x-.216,x+.216,z-.144,z+3.052,-.201,.622,B,.927,.231)
     urn(f,x,.398,z+3.043,1.136,S)
   else:
    for x in (u-.76,u+.76):
     f.block(x-.45,x+.45,z+.018,h-1.212,.253,.457,'dressdark',.977,.189)
    swans(f,u,.359,z+.038,w-.222,1.996,S)
  for x in [1.316,14.451,22.653,28.501]:
   m.cyl(f.at(x,.419),89.836,96.763,.049,'pewter',7,.94,.14,r2=.031)
   m.ball(f.pos(x,.419,96.795),.087,'gold',7,4)
  q=axis(m,KEY,24,20)
  pediment(q,32.296,.337,95.366,6.911,3.12,S,True)
  urn(q,32.299,.453,98.444,1.455,S)
  for x in [29.517,35.01]:
   q.block(x-.279,x+.279,94.498,96.559,-.543,.469,S,.923,.166)
   urn(q,x,.355,96.557,.92,S)
 with out.begin(path,'Flying buttresses and octagonal lantern',.007)as m:belvedere(m,axis(m,KEY,25,24))
def main(out):
 path=zone(out,KEY,'47–52  ·  Jenners','Beattie’s pink sandstone department store. The splayed tower turns the corner into the ascending street.')
 roof(out,path)
 with out.begin(path,'Jenners  ·  shop arches, transoms and paired shafts',.006)as m:facade(axis(m,KEY))
 with out.begin(path,'Splayed return  ·  caryatids',.007)as m:facade(axis(m,KEY,25,24),cant=True)
 with out.begin(path,'Jenners  ·  South St David Street arcade',.004)as m:facade(axis(m,KEY,24,20),side=True)
