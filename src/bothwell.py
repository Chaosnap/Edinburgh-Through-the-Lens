"""West of Advocate's Close. Sixteenth and seventeenth century cores,
later ashlar refronting of the High Street and the covered garden walk.
"""
from pends import *
from riven import roughcast
from advocates import plane,parapet
from geography import ways
from shapely.geometry.polygon import orient
R0=(43.019,278.305)
R1=(43.421,265.057)
R2=(44.504,264.186)
R3=(46.226,264.235)
R4=(47.178,265.147)
R5=(46.679,278.388)
BA=(30.592,277.963)
BB=(46.694,278.375)
BC=(46.372,289.543)
BD=(30.079,289.133)
def thistle(f,x,z,d,r=.096):
 p=f.at(x,d)
 f.m.lathe(p,[(z+r*k,r*w)for k,w in [(-.59,.852),(.08,.752),(.096,1.412),(.562,1.169),(.739,.666),(1.16,.663),(1.49,1.017),(2.046,1.003),(2.294,.822),(2.511,.591),(3.422,.71),(3.746,.281),(3.88,.014)]],'dressdark',11,.914,.213)
 for a in range(0,360,45):
  u=r*cos(radians(a));v=r*sin(radians(a))
  f.m.rod((p[0]+u*.607,p[1]+v*.607,z+r*1.09),(p[0]+u*1.259,p[1]+v*1.259,z+r*2.534),r*.195,'dressdark',5)
def bothwell(out,path):
 ring=[R0,R1,R2,R3,R4,R5];house=Polygon(ring);cuts=[]
 with out.begin(path,'c.1630  ·  returning rubble courses, six bays')as m,out.begin(path,'Canted apse  ·  window pediments and thistle finials',.0038)as j,out.begin(path,'Ash and slate  ·  north skew and flues')as r:
  for k,(a,b)in enumerate(zip(ring,ring[1:]+ring[:1])):
   f=m.wall(a,b);q=f.swap(j);t=f.swap(r);L=f.L
   if k==5:
    f.block(-.052,L+.049,79.819,90.418,-.338,.005,'rubble')
    continue
   nose=k in (1,2,3)
   if nose:xs=[L*.5]
   else:xs=seq(1.267,L-1.179,5)
   holes=[]
   for i,x in enumerate(xs):
    for h,(z,H) in enumerate([(81.521,1.586),(84.101,1.61),(86.867,1.522),(89.497,1.468)]):
     if k==0 and i==1 and h==0:
      door(q,x,82.048,1.104,2.052,'oak',1,.169,'dressdark',.162,2)
      holes.append(box(x-.557,81.962,x+.557,84.093))
      q.block(x-.777,x+.777,81.264,82.008,-.196,.321,'dressdark')
      for v in range(3):q.block(x-.681,x+.682,80.862,81.863-.146*v,-.044,.458+.267*v,'step')
      continue
     if h==0 and k==4 and i>3:continue
     if k==0 and i==1 and h==1:z+=.299;H-=.247
     if h==3 and not nose:
      if i in (0,3,5):continue
      dormer(t,x,89.554,1.369,1.977,'stone','dormer',1,1.947,1)
      holes.append(box(x-.431,89.734,x+.431,90.862));cuts.append(recess(t,x,1.003,.584))
      continue
     w=.729 if k in (1,3) else .916
     p=Light(x,z,w,H,3,1,'sash','roll'if h!=3 else 'slim',trim='dressdark',lit=.034)
     sash(q,p,1);holes.append(p.poly())
     if h==3:
      g=q.sub(.021,L-.018);u=g.L*.5;cuts.append(recess(q,x,w+.153,.627))
      g.poly(box(0,89.837,g.L,91.123).difference(box(u-w*.5,z,u+w*.5,z+H)),-.731,-.008,'grey',.954,.181)
      # Narrow triangular returns disappear into the slate pitch behind the pediment.
      for sign in [-1,1]:
       v=u+(u-.064)*sign
       g.block(v-.078,v+.074,90.384,91.064,-1.052,-.009,'soot')
      g.block(.035,g.L-.036,z+H,91.187,-1.161,.046,'grey')
      g.block(.011,g.L-.009,91.109,91.203,-1.198,.086,'lead')
      tympanum(g,.012,g.L-.012,91.19,91.657,'dressdark',.018,.18,'segmental',1)
      thistle(g,u,91.751,.074,.132)
      if k==1:
       g.sign('EXITVS ACTA PROBAT',u,.126,91.317,g.L*.707,.081,'grime',font='carved',extrude=.003)
      elif k==2:
       for i0,txt in enumerate(['NIHIL EST EX','OMNI PARTE BEATVM']):
        g.sign(txt,u,.126,91.435-.126*i0,.839+.127*i0,.084,'grime',font='carved',extrude=.003)
      else:carved_roundel(g,u,.143,91.346,.093,'dressdark')
   high=90.34
   runs=[.279,L-.258]if not nose else []
   roughcast(f,78.897,high,holes,'smoke'if not nose else 'grey',1.142,baseZ=80.822,sills=[83.672,86.701,89.288],pipes=runs,exposure=1.263,rich=1,course=.169)
   for x in runs:castpipe(q,x,grade(*q.at(x,.112)),90.456,.111,.042,'iron',0,1)
   if not nose:
    u0=-.052
    for n in [1,2,4]:
     gutter(t,90.422,u0,xs[n]-.703,.201)
     u0=xs[n]+.703
    gutter(t,90.422,u0,L+.049,.201)
    if k==0:
     lamp(q,2.264,84.957,.687,'iron',.73,True,27)
     lamp(q,L-1.551,84.705,.682,'iron',.785,True,29)
    else:lamp(q,L-2.164,85.615,.675,'iron',.798,True,23)
    for v in [.119,L-.112]:
     for i in range(25):
      z=80.877+.378*i
      w=.196 if i%2 else .319
      q.block(v-w,v+w,z,z+.366,-.178,.028,'dressdark',.827+.111*sin(v+i),.154)
  scots(r,house,90.361,2.46,1.264,'tiles',.834,1,.102,notches=unary_union(cuts))
  f=r.wall(R0,R1)
  for x in [2.747,7.848,11.976]:stack(f,x,-1.906,91.106,93.707+x*.018,.998,.685,2,'smoke',1)
  for z in [83.611,86.328,89.142]:m.solid(house.buffer(-.291),z-.155,z,'room')
def yard(out,path):
 # The longer intervening building is in the form of a shallow gallery:
 # low flues along the parapet and a rubbed stone door surround in the lane.
 with out.begin(path,'Between Byres’ Close and the garden') as m,out.begin(path,'The pierced wall above the public stair',.004)as j,out.begin(path,'Long shallow roofs and attic lights')as r:
  G=Polygon([BA,BB,BC,BD])
  for k,(a,b) in enumerate([(BA,BB),(BB,BC),(BC,BD),(BD,BA)]):
   f=m.wall(a,b);g=f.swap(j);t=f.swap(r);L=f.L
   win=[];holes=[]
   if k==0:
    xs=[1.621,4.487,7.77,10.951]
   elif k==1:xs=[1.453,4.279,7.568,9.962]
   elif k==2:xs=[8.621,11.893,14.947]
   else:xs=[1.471,5.013,6.611,9.907]
   for i,x in enumerate(xs):
    if k==3 and i in [0,3]:pass
    elif k==2 and i==2:
     door(g,x,85.187,1.116,2.181,'oak',2,.099,'dressdark',.163,2)
     g.block(x-.781,x+.788,84.601,85.118,-.291,.366,'step')
     holes.append(box(x-.561,85.096,x+.561,87.367))
    else:
     z=83.279 if k in [0,3] else 85.49
     win.append(Light(x,z,.914 if k==3 else .968,1.579,3,1,'whitewood' if k==3 else 'sash','roll',trim='dressdark'))
    for ii,z in enumerate([86.205,89.143,92.112]):
     if k in [1,2] and not ii:continue
     if k==3 and i in [0,3] and ii<2:continue
     win.append(Light(x,z,.898 if k==3 else .989,1.683 if ii!=2 else 1.567,3,1,'whitewood' if k in [0,3]else 'sash','slim',trim='dressdark',lit=.037))
   for v in win:sash(g,v,1);holes.append(v.poly())
   pipes=[L-.394,.347] if k in [1,3] else [1.027,L*.42,L-1.248]
   if k==3:roughcast(f,80.186,94.365,holes,'stone',1.398,baseZ=82.738,sills=[86.041,88.964,91.793,94.135],pipes=pipes,exposure=1.081,rich=1,course=.098)
   else:coursing(f,80.186,94.365,holes,'smoke' if k==1 else 'grey','rustic',1.129,baseZ=82.738,sills=[86.041,88.964,91.793,94.135],pipes=pipes,exposure=1.173,rich=1 if k!=2 else 0)
   for x in pipes:castpipe(g,x,grade(*g.at(x,.353))+.105,94.447,.114,.044,'rail',0,2)
   mould(g,-.092,L+.082,94.084,.708,'dressdark',.035)
   gutter(g,94.412,-.055,L+.052,.223)
   if k==2:lamp(g,10.248,88.284,.782,'iron',.77,True,23)
   if k==0:lamp(g,2.826,85.801,.588,'rail',.88,True,29)
   if k==3:
    for z in [83.15,85.942,88.956]:
     g.block(4.214,7.441,z,z+.166,-.097,.149,'dressdark',.927,.142)
     for u in [4.253,5.794,7.412]:
      for i in range(3):g.block(u-.102,u+.117,z+.157+i*.547,z+.693+i*.547,-.127,.096,'dress',.988-.066*i,.156)
     for h in [.527,1.129]:g.block(5.641,5.959,z+h,z+h+.083,-.119,.123,'dressdark')
  for z in [85.879,88.696,91.743,94.039]:m.solid(G.buffer(-.198),z-.126,z,'blackroom')
  pitched(r,G,94.376,2.056,BA,BB,3.64,'tiles','ashlar',.664,1)
  f=r.wall(BA,BB)
  for x in [2.289,6.422,11.347]:dormer(f,x,94.149,1.655,1.712,'grey','timber',1,4.185,1)
  stack(f,13.757,-3.326,94.814,97.882,1.246,.751,3,'smoke')
  # Broken downstand and the thick boundary wall follow the falling stair.
  f=m.wall((28.445,292.901),(29.484,274.129));g=f.swap(j)
  for start,stop,z in [(0,1.819,86.73),(1.819,4.473,86.298),(4.473,7.202,85.612),(7.202,10.323,84.908),(10.323,12.735,84.101),(12.735,15.315,83.72),(15.315,f.L,82.719)]:
   h=f.sub(start,stop)
   roughcast(h,z-3.324,z,[],'smoke',.914,baseZ=z-1.65,sills=[z-.127],exposure=1.447,rich=2,course=.119)
   for k in range(3):
    x=start+(stop-start)/3*k
    g.block(x-.007,x+(stop-start)/3-.003,z-.013,z+.117,-.572,.062,'mossstone',.787+.131*cos(k*start),.357)
  for u,z in [(4.443,86.553),(10.314,85.098),(15.279,83.791)]:
   g.block(u-.241,u+.246,z-1.892,z+.058,-.56,.079,'grey',.912,.311)
   g.block(u-.274,u+.273,z+.048,z+.154,-.589,.104,'coping',.811,.217)
  # Courtyard flagged surface beyond the old wall.
  from earthworks import paving,pavement
  p=Polygon([(29.48,274.098),(29.93,274.096),(36.47,273.312),(37.024,261.621),(43.645,261.606),(43.299,278.422),(30.358,277.817),(30.221,289.103),(39.128,289.232),(39.001,293.777),(28.455,294.296)]).buffer(0)
  paving(m,p.difference(pavement.buffer(.012)),lambda x,y:grade(x,y)+.133,'flags',.598,side='grime',depth=1.04)
def main(out):
 path=out.group('05 / Advocate’s Close / 3 · Adam Bothwell’s House','Apsidal northern return and restored range, local site name as listed. Parts of the rear court are inferred.',OSM='288813519',HES='LB29053')
 bothwell(out,path);yard(out,path)
 gallery(out,path)

def gallery(out,path):
 a=(30.534,254.254);b=(37.348,254.568);c=(36.407,274.411);d=(29.473,274.153)
 wing=Polygon([a,b,c,d])
 with out.begin(path,'Link apartment  ·  private passage and new returns')as m,out.begin(path,'Retained wall  ·  gallery windows, planter and lamps',.0033)as j,out.begin(path,'Recessed gallery  ·  zinc, glass and gravel')as r:
  for k,(s,t)in enumerate([(a,b),(b,c),(c,d),(d,a)]):
   f=m.wall(s,t);g=f.swap(j);q=f.swap(r);L=f.L
   holes=[];slots=[]
   if k in (1,3):
    x=1.426 if k==1 else L-1.458
    H=79.373 if k==1 else 79.266
    holes.append(box(x-.93,75.391,x+.93,H))
    g.block(x-1.115,x+1.115,H,H+.238,-.451,.042,'dressdark')
    for u in [x-1.031,x+1.031]:
     g.block(u-.094,u+.097,76.358,H,-.376,.047,'dressdark')
     g.block(u-.112,u+.106,76.218,76.816,-.387,.083,'dressdark')
    if k==3:
     g.block(x-.758,x+.752,H+.053,H+.204,.048,.067,'rail')
     g.sign('RESIDENTS      ONLY',x,.073,H+.127,1.156,.096,'pub_ticket',font='sans')
     for u,z in [(3.616,83.048),(11.522,81.275),(16.51,80.193)]:
      lamp(g,u,z,.576,'iron',.729,True,21)
     for u in [6.869,14.86]:
      z=grade(*f.at(u,.224))+.142
      for h in [z+.232,z+.833]:
       g.block(u-.134,u+.134,h,h+.106,-.126,.044,'iron')
       g.block(u-.102,u+.103,h+.021,h+.069,.041,.055,'downlight')
      castpipe(g,u+.389,z,83.882,.11,.041,'rail')
     for u,z in [(1.406,81.277),(4.203,81.042),(6.134,80.773),(9.129,79.861),(11.914,79.571),(15.699,78.881)]:
      h=min(2.295,83.216-z)
      p=Light(u,z,1.128 if u<8 else 1.575,h,1,1,'graphite','slim',trim='grey',lit=.072)
      holes.append(p.poly());sash(g,p,1)
      if u>8:
       for x0 in [u-.835,u+.822]:g.block(x0-.062,x0+.062,z-.047,z+h+.04,-.136,.082,'zinc')
     for u,z in [(9.171,78.974),(15.609,78.139)]:
      g.block(u-.336,u+.335,z,z+.266,-.111,.058,'iron')
      for h in seq(z+.019,z+.263,6):g.block(u-.296,u+.296,h,h+.013,.034,.078,'anodised')
    else:
     for u in [10.794,13.683,16.645,18.703]:
      slots.append((u-.693,u+.698,81.209 if u<16 else 81.822,83.337,1))
     for u in [9.186,15.525]:
      lamp(g,u,83.36,.619,'rail',.714,True,19)
      castpipe(g,u+.379,grade(*g.at(u,.125)),84.001)
   elif k==0:
    for u in [1.023,3.411,5.719]:
     for z in [77.298,81.14]:
      slots.append((u-.602,u+.637,z,z+2.082,1))
    g.block(-.028,L+.022,80.141,80.315,-.31,.141,'dressdark')
   else:slots=[(.611,L-.584,82.207,83.46,4)]
   for l,h,z,w,n in slots:
    holes.append(box(l,z,h,w))
    facing=(k==0 and z<80)
    framed_glass(g,l,h,z,w,n,'anodised','rainpane',-.067,not facing)
    if facing:g.block(l-.014,h+.014,z-.015,w+.016,-.337,-.319,'blindroom')
    g.block(l-.049,h+.059,z-.109,z,-.131,.106,'dressdark')
   if k in [3,0]:
    coursing(f,75.751,83.732,holes,'grey'if k==3 else 'stone','sneck',1.128,baseZ=76.61,sills=[79.681,83.482],pipes=[6.869,14.86],exposure=1.021,rich=1)
   else:coursing(f,75.667,83.716,holes,'ashlar','rustic',.948,rich=-1)
   g.block(-.11,L+.105,83.714,83.972,-.456,.098,'coping',1.068,.127)
   for x in seq(.351,L-.293,round((L-.631)/1.187)):
    g.block(x-.019,x+.018,83.612,83.779,-.065,.116,'lead')
  m.solid(wing,83.363,83.637,'blackroom',top='ballast')
  for x,y,z in [(33.56,256.845,83.722),(32.811,268.987,83.701)]:
   m.xyzbox((x-1.335,y-.882,z-.167),(x+1.352,y+.882,z+.123),'zinc')
   m.xyzbox((x-1.221,y-.779,z+.113),(x+1.192,y+.796,z+.161),'rainpane')
   for u in seq(x-1.28,x+1.28,4):m.xyzbox((u-.022,y-.818,z+.121),(u+.022,y+.811,z+.182),'silver')
  # The walkway under the edge of the wing goes all the way through.
  t=m.wall((30.429,255.721),(37.279,255.941));L=t.L
  for i in [-1,1]:
   f=t.sub(0,L,-.923)if i<0 else t.sub(L,0,.923)
   coursing(f,75.673,79.668,[],'stone','ashlar',.859,baseZ=76.64,sills=[79.173],rich=1)
   g=f.swap(j)
   g.block(-.017,L+.025,76.237,76.976,-.144,.058,'granite')
   g.rod((.12,.075,78.977),(L-.106,.075,79.1),.021,'iron',8)
  t.block(0,L,79.249,79.724,-1.235,1.201,'soot')
  for u in [1.056,3.618,5.908]:
   t.block(u-.148,u+.147,79.138,79.332,-.13,.13,'graphite')
   t.block(u-.129,u+.131,79.117,79.141,-.106,.106,'pearl')
   out.light(path,'Gallery lamps',t.pos(u,0,79.019),[1,.683,.294],14,.206)
  garden=[(37.092,257.352),(45.306,257.589),(45.509,262.217),(36.887,262.186)]
  m.solid(Polygon(garden),75.629,80.253,'rubble',.877,.182,top='flags')
  for i in range(2):
   g=j.wall(garden[i],garden[i+1]);L=g.L
   g.block(0,L,80.106,80.421,-.298,.127,'coping')
   railing(g,80.342,1.011,'graphite',0,.132)
   for x in seq(1.012,L-.976,2):
    g.block(x-.584,x+.582,80.286,80.69,-.643,-.104,'pub_stain')
    floral(j,g.at(x,-.306),80.704,.351,'pub_ivy',None,6)
  g=j.wall(garden[0],garden[1])
  for x in [1.325,3.944,6.805]:
   g.block(x-1.014,x+.998,77.003,79.718,.006,.026,'iron')
   for y in seq(77.038,79.697,29):g.block(x-.991,x+.977,y,y+.058,.018,.073,'graphite')
  # The upper terrace returns to the pub balcony with two steps and a drain.
  f=j.wall((30.676,251.849),(32.788,251.926))
  for i in range(3):f.block(0,f.L,75.247,76.143-i*.17,-.231,.258+i*.299,'step',.88)
  g=m.wall((30.51,254.239),(30.681,251.845));g.block(0,g.L,74.931,76.294,-.349,.036,'rubble')
  g.block(0,g.L,76.224,76.417,-.436,.084,'coping')
