"""The low eastern corner and the end gable beyond the Mount Royal."""
from princes_lib import *
def bay(f,l,r,d,z,h,s=.651,stone='dress',frame='sash',granite=False):
 # Canted oriel wall, with the sill carried round the change in plane.
 w=r-l
 for i,q in enumerate([f.sub(l,l+w*.253,d,d+s),f.sub(l+w*.253,r-w*.253,d+s),f.sub(r-w*.253,r,d+s,d)]):
  a=q.L*.5
  q.block(0.,q.L,z,h,-.343,-.233,stone,.875,.159)
  pane(q,a,z+.44,h-.613,q.L-.318,.0,cols=2 if i==1 else 1,rows=2,frame=frame,rim=.061,stone=stone,casing=.122,sill=stone,detail=False)
  q.block(.0,q.L,z,z+.391,-.329,.103,stone,.862,.204)
  q.block(.0,q.L,h-.579,h,-.357,.077,stone,.926,.194)
  band(q,h-.427,.044,stone,.687,'string',-.054,q.L+.065)
  if granite:repeat_columns(q,[.06,q.L-.061],.113,z+.356,h-.408,.087,'granite',0)
def attic(f,c,d,z,width,h,ma='render',gable=False):
 f.block(c-width*.5,c+width*.5,z-.164,z+h,d-1.582,d-.299,ma,.916,.237)
 with Skin(f,c-width*.5,c+width*.5,z-.066,z+h,ma,.933,.127,d)as s:
  s.light(c,z+.171,z+h-.216,width-.47,cols=2,rows=2,frame='sash',rim=.056,stone='dress',sill=True,casing=.116,warm=.048,detail=False)
 if gable:pediment(f,c,d-.041,z+h,width+.18,.593,'dress')
 else:f.block(c-width*.5-.064,c+width*.5+.065,z+h-.077,z+h+.087,d-1.618,d+.168,'lead')
def british(out):
 p=zone(out,'indigo','19–20  ·  Royal British Hotel','Pavilion roof, bowed tripartite windows and paired Dutch gables.')
 with out.begin(p,'Royal British Hotel  ·  upper storeys and tower',.005)as m:
  f=axis(m,'indigo');d=-2.261
  body(m,'indigo',65.579,86.325,[f],'ashlar',.956,.231,2.619)
  f.block(0.,f.L,65.932,72.251,d-.671,-.577,'renderdark')
  f.block(-.066,f.L+.026,72.073,72.453,d-.366,.041,'coping',.92,.211)
  display(f,.0,5.208,67.327,72.131,-.061,'20   PRINCES STREET','ink','gold',3,1,font='roman')
  display(f,5.208,f.L,67.328,72.131,-.061,'Sainsbury’s Local','oxblood','ivory',5,2)
  f.block(.0,4.827,72.133,89.834,-10.379,d-.358,'ashlar',.828,.209)
  with Skin(f,.0,4.831,72.251,89.764,'pale',.863,.214,d,.457,[76.429,81.281,85.42,89.148])as s:
   s.light(2.396,73.025,76.54,2.841,rise=1.374,cols=3,rows=2,frame='blackwood',stone='dress',sill=True,casing=.193)
   s.light(2.396,77.966,80.842,2.464,cols=2,rows=2,frame='umber',stone='dress',sill=True)
   s.light(2.396,82.058,84.862,2.179,cols=2,rows=2,frame='sash',stone='dress',sill=True)
   for x in (1.123,2.398,3.675):s.light(x,86.821,89.011,.93,rise=.438,cols=1,rows=2,frame='sash',stone='dress',sill=True)
   pediment(f,2.396,d+.056,85.044,2.827,.898,'dress')
   repeat_columns(f,[.618,4.162],d+.19,81.892,85.076,.163,'dress',0)
   for z in [76.894,81.258,86.148,89.315]:band(f,z,d,'dress',.931,'cornice',0.,4.863)
  for q in (.198,4.62):
   f.block(q-.203,q+.201,72.301,89.313,d-.06,d+.208,'dress',.864,.237)
   f.block(q-.228,q+.226,89.212,90.142,d-.351,d+.273,'dress',.943,.178)
  caproof(f,0.,4.821,d+.228,-8.161,89.677,94.438,2.238)
  attic(f,2.4,d-.134,89.962,1.476,1.845,'zinc',True)
  m.ball(f.pos(2.399,-5.24,94.443),.19,'zinc',8,5)
  m.cyl(f.at(2.399,-5.24),94.439,95.169,.049,'zinc',6)
  caproof(f,4.613,f.L,d+.196,-10.914,86.236,90.895,1.252)
  for l,r in pairs(seq(4.828,f.L,2)):
   c=(l+r)*.5
   f.block(l,r,72.278,86.425,d-.516,d,'pale',.942,.181)
   bay(f,l+.153,r-.153,d+.06,72.412,77.23,.952,'dress','blackwood',True)
   bay(f,l+.153,r-.153,d+.062,77.23,81.623,.952,'dress','blackwood')
   for x in (c-.796,c+.796):
    pane(f,x,82.304,85.348,1.283,d+.313,rise=.631,rows=2,frame='sash',stone='dress',sill=True,depth=.22)
    attic(f,x,d-.526,88.788,1.16,1.363,'zinc',True)
   band(f,85.738,d+.076,'dress',1.191,'cornice',l,r)
   pedestals(f,l+.124,r-.128,d+.951,81.417,82.259,9,'dress',2)
   attic(f,c,d+.053,86.143,3.43,2.482,'pale')
   pediment(f,c,d+.141,88.703,3.416,1.25,'dress',True)
   for x in (c-1.601,c+1.601):urn(f,x,d+.037,88.644,.827,'dress')
  chimney(f,9.677,-3.616,85.738,90.934,1.077,.857,3,'smoke')
  chimney(f,13.682,-10.754,86.088,91.854,1.293,.72,3)
def eastern(out):
 path=zone(out,'east','21–23  ·  Former tenement','Five bays with canted window at the east end, set back from the shop line.')
 with out.begin(path,'No. 21–23  ·  canted windows and stucco',.005)as m:
  f=axis(m,'east');d=-3.125
  body(m,'east',65.801,81.548,[f],'renderdark',.947,.176,3.571)
  f.block(.0,f.L,65.543,71.982,d-.744,-.433,'render',.95,.22)
  f.block(.0,f.L,71.864,72.209,d-.347,-.043,'coping',.913,.265)
  display(f,0.,6.333,67.397,71.999,-.07,'WHITTARD','bottle','gold',3,1,font='roman')
  display(f,6.333,f.L,67.368,72.002,-.078,'EE','teal','gold',4,2)
  split=seq(0.,10.412,4)
  with Skin(f,0.,f.L,72.072,81.462,'render',1.,.121,d)as s:
   for i,(a,b)in enumerate(pairs(split)):
    for j,(z,h)in enumerate(pairs([72.156,75.591,78.667,81.374])):
     width=1.249 if j else 1.574
     x=(a+b)*.5
     s.light(x,z+.441,h-.472,width,rows=2,cols=2,frame='whitewood',stone='lime',sill=True,rim=.061)
     if j==0 and i<3:
      f.block(a+.016,a+.294,z+.203,h-.121,d-.057,d+.196,'lime',.909,.188)
      band(f,h-.284,d+.069,'lime',.653,'cornice',a,b)
  for z,h in pairs([72.102,75.593,78.661,81.39]):bay(f,10.473,f.L-.05,d+.169,z,h,.754,'lime','whitewood')
  band(f,81.053,d,'lime',.94,'cornice')
  caproof(f,.103,f.L,d+.042,-10.898,81.283,84.31,2.614)
  for x in [1.718,4.475,7.587,12.046]:attic(f,x,d-.42,81.337,1.686 if x<10 else 2.27,2.143,'renderdark')
  chimney(f,9.782,-8.199,83.131,85.376,1.45,.745,3,'grey')
 path=zone(out,'corner','24–25  ·  South St Andrew Street','Three-bay plastered corner building with the projecting shop platform, railings and side entrance.')
 with out.begin(path,'Corner  ·  plaster, parapet and railings',.006)as m:
  f=axis(m,'corner');g=axis(m,'corner',3,0);d=-3.063
  body(m,'corner',65.789,82.091,[f,g],'render',.976,.177,3.498)
  f.block(.001,f.L,65.844,72.195,-10.968,-.341,'renderdark',.911,.166)
  f.block(-.044,f.L,72.09,72.407,-10.979,.029,'coping',.94,.198)
  display(f,.0,f.L,67.389,72.164,-.049,'COFFEE','blackwood','ivory',6,2)
  display(g,.0,g.L-.089,67.592,72.158,-.017,'','blackwood','ivory',5,2)
  iron(f,.141,f.L-.137,-.144,72.337,73.37)
  iron(g,.162,g.L-.137,-.151,72.337,73.37)
  g=m.wall(g.at(.0,-1.398),f.at(1.398,d))
  q=f.sub(1.397,f.L,d)
  m.solid(Polygon([q.a,q.b,f.at(f.L,-10.982),g.a]),72.104,82.295,'render',1.,.148)
  for r,n in ((q,3),(g,2)):
   u=r.sub(0.,r.L,.346)
   with Skin(u,-.07,u.L+.074,72.109,82.244,'render',1.03,.136)as s:
    for x in centres(.113,u.L-.126,n):
     for i,(z,h)in enumerate(pairs([72.369,75.842,79.083,82.117])):
      s.light(x,z+.463,h-.495,1.451 if i==0 else 1.273,rows=2,cols=2,frame='sash',stone='lime',sill=True,casing=.158,warm=.027)
   for z in [75.627,76.205,79.167]:band(u,z,.006,'lime',.842)
   band(u,81.924,.019,'lime',.895,'cornice',-.221,u.L+.231)
   pedestals(u,-.121,u.L+.126,.074,82.332,83.127,round(u.L/.366),'lime',n)
  for x in (q.a,g.a):
   m.cyl(x,72.438,82.212,.382,'lime',8,.896,.156)
   for z,h in pairs(seq(75.628,82.21,15)):m.cyl(x,z+.016,h-.016,.435,'lime',8,.96,.132)
  caproof(f,1.07,f.L,d+.161,-11.284,82.13,83.607,2.382)
  for x in [4.738,12.813]:chimney(f,x,-8.897,82.637,83.912,1.362,.712,3,'render')
def sixty(out):
 p=zone(out,'sixty','60  ·  Blanc’s gable','Two bays, a columned gallery and corbelled corner turrets. The outermost west gable visible beyond the hotel.')
 with out.begin(p,'Gallery  ·  gabled shop',.004)as m:
  f=axis(m,'sixty')
  body(m,'sixty',62.102,85.319,[f],'ashlar',.956,.177,.385)
  display(f,.0,f.L,64.388,68.759,.034,'M&S','black','whitewood',4,2)
  for a,b in pairs(seq(0.,f.L,2)):
   for z,h in pairs([68.731,73.326,77.456]):bay(f,a+.268,b-.257,.017,z,h,.575,'pale','umber')
   for x in centres(a+.336,b-.319,2):
    pane(f,x,78.453,80.637,1.621,.342,cols=2,rows=2,frame='blackwood',stone='dress',sill=True,detail=False)
    pane(f,x,82.092,84.687,1.479,.343,cols=2,rows=2,frame='blackwood',stone='dress',sill=True,detail=False)
  f.block(.011,f.L-.012,68.688,85.319,-.453,.072,'pale',.927,.18)
  repeat_columns(f,seq(.31,f.L-.319,6),.626,77.475,81.132,.123,'dress',0)
  pedestals(f,.167,f.L-.162,.639,77.292,78.186,23,'dress',3)
  for z in [77.211,81.076,85.091]:band(f,z,.296,'dress',1.027,'cornice')
  peak=f.L*.5
  f.extrusion([(0.,85.017),(f.L,85.017),(peak,91.642)],-8.772,.05,'pale',1.,.219)
  for x in [peak-.96,peak+.96]:pane(f,x,85.893,88.311,1.231,.316,cols=2,rows=2,frame='blackwood',stone='dress',sill=True,detail=False)
  for x in [.173,f.L-.177]:
   f.beam((x,85.456),(peak,91.642),-9.0,.218,.226,'coping',.894,.239)
   m.lathe(f.at(x,.267),[(83.484,.204),(84.524,.433),(84.971,.391),(86.917,.391),(87.027,.469),(87.174,.417),(87.456,.312),(87.774,.117)],'dress',8,.907,.181)
   m.ball(f.pos(x,.267,87.858),.136,'coping',7,4)
   chimney(f,x,-6.,85.08,91.342,.976,.829,3)
def main(out):
 british(out);eastern(out);sixty(out)
