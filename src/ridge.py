"""The High Street wing spanning Writers’ Court and the elevated face at Roxburgh Court."""
from details import *
from roofscape import *
from roxburgh import dressed_lights
from streets import grade
def rox_elevation(f,t,iron,roof):
 L=f.L;x=L*.5
 z0=82.142;top=107.433
 x-=1.034
 rows=[(84.285,2.167),(87.778,2.691),(91.67,2.479),(95.452,2.818),(99.912,2.76),(104.513,1.236)]
 xs=seq(1.233,L-1.233,6);windows=[]
 for k,(z,h) in enumerate(rows):
  for i,u in enumerate(xs if k<5 else [2.361,4.829,x,10.362,12.944,15.301]):
   if k==0 and i in (1,5):continue
   mid=i==(3 if k<5 else 2)
   if k<5:
    if i==2:u-=.633
    if mid:u=x
   v=Light(u,z-.039 if mid else z,1.12 if not mid else 1.247,h,3,1,'sash' if i!=2 or k!=2 else 'whitewood','slim' if k==5 else 'gibbs' if mid and k in (3,4) else 'slab',trim='dress' if k>2 else 'dressdark',shade=1.03)
   if k==0 and i in (0,2,4,6):
    v.z=85.965;v.h=.923;v.panes=2
   if k==5:
    v.lit=.0;v.style='bare';v.w=1.286 if not mid else 1.361;v.paint='whitewood'
    g=t.sub(0,L,.236 if mid else 0)
    g.block(u-v.w*.5-.084,u+v.w*.5+.084,z+v.h-.006,z+v.h+.118,-.194,.059,'grime',.762)
    g.block(u-v.w*.5-.034,u+v.w*.5+.034,v.z-.069,v.z,-.186,.085,'whitewood',.905)
    if i in (0,1,3,5):
     low=v.z+(.09 if i!=5 else .55)*v.h
     g.block(u-.646,u+.646,low,v.z+v.h,-.347,-.321,'netting',.865)
     g.rod((u-.649,-.307,low),(u+.649,-.307,low),.017,'putty',9)
   windows.append((i,k,v))
   sash(t.sub(0,L,.236 if mid else 0),v,1)
 holes=[v.poly() for _,_,v in windows]
 for u in [xs[1],xs[5]]:
  z=grade(*f.at(u,1.01))+.337
  holes.append(box(u-.713,z-.041,u+.713,z+3.164))
  door(t,u,z,1.411,3.164,'blackwood',2,.69,'dressdark',.17)
  streetname(t,u,z+3.776,'ROXBURGH COURT',1.923,.132)
 cut=box(x-1.415,z0,x+1.415,top)
 for i,g in enumerate([f,f.sub(0,L,.235)]):
  surface=cut if i else box(0,z0,L,top).difference(cut.buffer(-.052,join_style=2))
  for a,b,mat in [(z0,87.457,'brown'),(87.457,91.27,'dressdark'),(91.27,top,'stone')]:
   if a>87 and a<89:
    l=x-1.413;r=x+1.413
    if i:dressed_band(f.sub(l,r,.231),a,b,[translate(h,-l,0) for h in holes],mat,.448)
    else:
     for l,r in [(0,l),(r,L)]:dressed_band(f.sub(l,r),a,b,[translate(h,-l,0) for h in holes],mat,.436)
   else:
    coursing(g,a,b,holes,mat,'ashlar',1.052,baseZ=z0+1.31,sills=[87.29,91.001,103.809,105.97],pipes=[.296,L-.192],exposure=1.049,rich=0,skin=surface.intersection(box(0,a,L,b)))
 for l,r,d in [(0,x-1.412,0),(x-1.413,x+1.413,.236),(x+1.412,L,0)]:
  for z,sc,kind in [(87.231,.98,'string'),(90.874,.79,'belt'),(98.96,.85,'string'),(104.113,1.09,'string'),(106.142,1.024,'cornice')]:
   mould(t,l-.071,r+.071,z,sc,'harl_flue' if z>=104 else 'dressdark',d,kind,1.072,.193)
  topwall=t.sub(l,r,d+.043)
  level=107.961 if d>.01 else 107.577
  topwall.block(-.024,topwall.L+.024,106.618,level,-.314,.049,'grime',.788,.379)
  n=round(topwall.L/.959)
  for j in range(n):
   a=topwall.L*j/n;b=topwall.L*(j+1)/n
   for v in range(2):
    u=106.598+(level-106.618)*v*.5
    topwall.block(a+.004,b-.005,u+.007,u+(level-106.619)/2,-.025,.108,'harl_flue',1.383+.273*sin(17.252*j+v*.337),.056)
   topwall.block(a+.003,b-.003,level-.08,level+.073,-.38,.16,'grime',.821,.18)
  topwall.block(-.078,topwall.L+.076,106.57,106.637,-.236,.259,'lead',.911)
  tooth(t,l,r,106.22,round((r-l)/.169),'dress',.182,.146,d)
 for z in [95.02,99.05]:
  mould(t,x-1.17,x+1.172,z-.375,.833,'dress',.307,'cornice')
 tympanum(t,x-2.27,x+2.27,106.474,107.612,'soot',.259,.351)
 t.block(x-1.279,x+1.291,103.117,103.339,.168,.608,'soot',.701,.24)
 t.block(x-1.181,x+1.172,103.029,103.112,.07,.533,'grime',.702,.299)
 t.block(x-1.272,x+1.273,104.337,104.455,.154,.388,'smoked',1.123,.349)
 for u in (x-1.139,x+1.139):
  t.block(u-.088,u+.088,102.96,103.094,.214,.48,'aged',.798,.188)
 t.block(x-.109,x+.119,106.676,106.855,.414,.594,'lead')
 for u in (x-1.16,x+1.16):
  t.rod((u,.61,106.588),(x,.612,107.315),.022,'grime',7,.918)
 for u in [.227,L-.182]:
  castpipe(iron,u,83.176,107.498,.195,.062,detail=2)
 for u in [2.11,6.73,10.58,14.94]:
  lamp(iron,u,86.57,.733,scale=.809,power=19 if u>7 else 0)
 for u in seq(.882,L-1.278,4):
  iron.block(u-.152,u+.145,84.708,84.927,.005,.147,'iron')
  iron.block(u-.102,u+.099,84.765,84.912,.149,.154,'lampglow')
def passage(f,x,z,forwards=True):
 width=1.831
 a=x-width*.5;b=x+width*.5
 h=2.611
 ma='dressdark'
 for sign in [-1,1]:
  v=x+sign*(width*.5+.134)
  f.block(v-.133,v+.133,z-.041,z+h+.671,-.346,.084,ma,.969,.18)
  f.block(v-.148,v+.148,z-.044,z+.31,-.247,.147,ma,.811,.347)
  f.block(v-.156,v+.156,z+.302,z+.366,-.233,.157,ma,.84,.271)
  for s in [-1,1]:f.rod((v+.091*s,.089,z+.363),(v+.091*s,.089,z+h+.143),.024,ma,8)
 f.block(a-.258,b+.258,z+h,z+h+.727,-.27,.083,ma)
 f.block(a-.116,b+.116,z+h+.084,z+h+.181,-.055,.118,ma)
 mould(f,a-.318,b+.317,z+h+.636,.859,ma,.061,'string')
 if forwards:
  f.block(x-.705,x+.705,z+h+.071,z+h+.709,.071,.155,'dress')
  for v,line,s in [(.534,'WRITERS’ · COURT',1.13),(.357,'LEADING · TO',.658),(.208,'WARRISTON’S · CLOSE',1.216)]:
   f.sign(line,x,.16,z+h+v,s,.092 if s>1 else .063,'grime',font='carved',tracking=1.033,extrude=.008)
  f.block(a-.024,b+.024,z-.215,z+.013,-.092,.43,'wornedge')
 else:
  f.sign('WRITERS’  COURT',x,.131,z+h+.356,1.568,.172,'grime',font='carved',tracking=1.064)
 return box(a,z-.276,b,z+h)

def royal(f,t,iron,roof,end):
 # Left (west) pavilion and recessed shopping frontage.
 L=f.L;mid=L*.5
 xs=seq(1.27,L-1.27,2 if end else 8)
 rows=[(93.452,2.809),(98.29,2.609),(102.608,2.202)]
 holes=[]
 ma='stone';decor='dress'
 for k,(z,h) in enumerate(rows):
  for i,x in enumerate(xs):
   if not end and i==len(xs)-1:x-=.39
   style=['gibbs','classic','slab'][k]
   if end and k==0 and i==1:style='classic'
   p=Light(x,z,1.197 if not end else 1.137,h,1 if k==0 else 3,1,'sash',style,trim=decor,shade=.934,lit=.041)
   if k==0 and end and i==1:tympanum(t,x-.98,x+.98,z+h+.431,z+h+.956,decor,.062,.233)
   sash(t,p,1)
   if k==0:
    for x1 in [x-.26,x+.26]:
     t.block(x1-.011,x1+.011,z+h*.51,z+h-.063,-.178,-.102,'sash')
   holes.append(p.poly())
 z=grade(*f.at(L*.5,.75))+.137
 if end:
  for x in [xs[0],xs[2]]:
   for lo,h in [(87.508,1.35),(89.776,1.741)]:
    p=Light(x,lo,.976,h,1,style='bare')
    holes.append(p.poly());sash(t,p,1)
  lo=z+.365;w=2.117;h=2.411;head=lo+h
  holes.append(Polygon(arcwindow(mid,lo-.094,w,head)))
  arch_trim(t,mid,lo,w,h,w*.5,decor,.582)
  door(t,mid,lo,w,h,'oak',2,0,None,0,1)
  t.face(arcwindow(mid,head-.096,w,head),-.166,'glass')
  t.tube(arc(mid,head,w/2-.05,21),-.102,.035,'sash')
  for angle in seq(pi*.101,pi*.899,6):
   t.rod((mid,-.112,head),(mid+(w*.5-.026)*cos(angle),-.112,head+(w*.5-.026)*sin(angle)),.023,'sash',9)
  t.block(mid-1.269,mid+1.269,head-.075,head+.013,-.133,.339,'graphite')
  t.sign('OLD TOWN CHAMBERS',mid,.353,head+.028,2.124,.128,'gold',font='carved',extrude=.021)
  for i in range(3):
   t.block(mid-1.372-.064*i,mid+1.372+.064*i,lo-.83,lo-.141*i,-.226,.376+.338*i,'step',.938,.116)
  for s in [-1,1]:
   lamp(iron,mid+s*1.234,head+.29,.735,scale=.763,power=17)
   banner(iron,mid+s*1.186,94.437,.087,2.691,1.106,'union' if s>0 else 'saltire')
 else:
  h=90.037
  for i,x in enumerate(xs[:-1]):
   zz=grade(*f.at(x,.457))+.139
   if not i:
    zz+=.536
    w=1.562
    holes.append(box(x-w*.5,zz-.146,x+w*.5,h))
    door(t,x,zz,w,h-zz,'mahogany',2,.43,'dress',0)
    framed_glass(t,x-.612,x+.612,zz+.286,h-.536,2,'oak','warmglass',-.073)
    for v in range(4):
     t.block(x-1.445,x+1.391,zz-1.23,zz-v*.147,-.164,.43+.325*v,'step',.98,.188)
    mould(t,x-1.294,x+1.237,h+.27,1.,'dress',.12,'cornice')
    for s in [-1,1]:
     t.block(x+1.496*s-.166,x+1.496*s+.166,z-.623,zz+.278,.054,1.355,'dressdark')
     lantern_post(t.m,t.at(x+1.496*s,1.10),zz+.269,1.824,.86,lit=True,power=16)
   else:
    w=1.289
    holes.append(box(x-w/2,zz+.655,x+w/2,h-.01))
    framed_glass(t,x-w/2,x+w/2,zz+.669,h,2,'sash','glass',-.142,True,split=[h-.75])
    mould(t,x-w*.5-.03,x+w*.5+.03,zz+.591,.784,'dress',.004,'ledge')
   holes.append(box(x-.583,h+.88,x+.583,h+1.698))
   framed_glass(t,x-.583,x+.583,h+.88,h+1.698,1,'sash','glazing',-.16,False)
   t.block(x-.69,x+.69,h+.768,h+.879,-.221,.071,'dress')
  hole=passage(t,L-1.104,86.566)
  holes.append(hole)
  castpipe(iron,L-2.568,86.637,105.93,.213,.073,detail=2)
  castpipe(iron,.331,87.09,105.97,.197,.074,detail=2)
  streetname(t,L-3.859,89.217,'HIGH STREET',1.559)
 dressed_band(f,85.312,92.254,holes,decor,.484,rich=True)
 coursing(f,92.254,105.861,holes,ma,'ashlar',1.074,baseZ=z,sills=[92.767,97.665,101.95,105.752],pipes=[.33] if not end else [],exposure=.821,rich=0)
 for u,k,v in [(91.951,'belt',1.114),(92.991,'string',1.142),(97.71,'string',.677),(102.14,'string',.859),(105.217,'cornice',1.294)]:
  mould(t,-.138,L+.132,u,v,decor,0,k)
 tooth(t,.028,L-.022,105.286,round(L/.232),decor,.208,.228)
 t.band(105.894,.651,.177,'dressdark',-.073,L+.078,-.288)
 t.band(106.521,.183,.245,'coping',-.111,L+.113,-.323)
 gutter(iron,106.227,d=.188)
def ridge(out):
 p=out.group('07 / High Street / 323–329 · City Chambers','Uphill street facade, north projection and pend through to Warriston’s Close.',OSM='69907224',HES='LB17597')
 a=(-18.47,293.178);b=(-5.59,292.183);c=(-5.595,286.283);d=(11.611,285.366);e=(12.61,302.908);j=(4.914,303.338);k=(4.857,302.051);l=(-17.773,303.275)
 shape=Polygon([a,b,c,d,e,j,k,l])
 with out.begin(p,'North pavilion  ·  coursed elevations')as m,out.begin(p,'North pavilion  ·  pediments, arches and joinery',.005)as win,out.begin(p,'High Street  ·  passage fixings and standards')as pipes,out.begin(p,'Hipped slate and parapet gutters')as roof:
  for i,(u,v) in enumerate(zip([a,b,c,d,e,j,k,l],[b,c,d,e,j,k,l,a])):
   f=m.wall(u,v);L=f.L;t=f.swap(win);iron=f.swap(pipes);r=f.swap(roof)
   if i==2:rox_elevation(f,t,iron,r)
   elif i in (4,6):royal(f,t,iron,r,i==4)
   elif i==0:
    x=1.091;holes=[passage(t,x,86.311,False)]
    def style(ii,jj,xx,z,h):return Light(xx,z,1.244 if jj<3 else 1.052,h,3,1,'sash','slim',trim='dressdark')
    dressed_lights(f,t,t,[(87.638,2.143),(91.664,2.479),(95.452,2.818),(99.912,2.76),(104.272,1.406)],seq(1.461,L-1.369,4),lambda i,j,*args:None if i==j==0 else style(i,j,*args),holes,detail=1)
    coursing(f,83.95,106.57,holes,'brown','ashlar',1.195,baseZ=85.62,sills=[90.938,97.388,103.666,105.911],pipes=[3.042],exposure=1.094,rich=1)
    castpipe(iron,3.043,85.971,106.757,.156,.079,detail=2)
    lamp(iron,2.553,88.629,.776,lit=True,power=23)
    for h in [90.886,97.74,103.918,105.934]:mould(t,0,L,h,.836,'dressdark')
    mould(t,0,L,106.334,.824,'dressdark',kind='cornice')
    t.sign('WARRISTON’S    CLOSE',L-4.76,.075,88.356,2.072,.17,'brass',font='carved')
   elif i in (1,3):
    rows=[(85.148,1.901),(88.593,1.887),(92.582,2.41),(96.754,2.317),(100.742,2.015),(104.135,1.21)]
    holes=[]
    for u1 in seq(1.51,L-1.585,1 if i==1 else 5):
     for z,h in rows:
      if grade(*f.at(u1,.41))+.67>z:continue
      v=Light(u1,z,1.031,h,3,1,'sash','slim',trim='dressdark')
      sash(t,v,0);holes.append(v.poly())
    coursing(f,81.846,106.687,holes,'smoke','ashlar',1.165,baseZ=84.357,sills=[91.109,103.866,105.945],rich=0)
    mould(t,-.06,L+.053,106.238,.875,'dressdark',kind='cornice')
    castpipe(iron,L*.5,grade(*f.at(L*.5,.39))+.114,106.695,.178,.077)
    if i==1:lamp(iron,2.735,87.711,.766,scale=.837,power=21)
   elif i==5:
    f.block(0,L,85.955,106.671,-.471,.012,'ashlar')
    for h in [92.143,92.98,97.636,102.153,105.513,106.383]:mould(t,0,L,h,.812,'dressdark')
   else:
    f.block(0,L,84.119,106.678,-.101,.037,'ashlar')
  m.solid(shape.buffer(-.36,join_style=2),90.98,91.18,'soot')
  m.solid(shape.buffer(-.36,join_style=2),105.911,106.531,'soot')
  scots(roof,shape,106.581,3.643,.718,ma='silverslate',rich=2,overhang=-.085)
  for x,y,w,h in [(7.42,293.37,1.146,109.624),(-2.31,298.371,1.192,109.51),(-12.762,299.661,1.434,109.939)]:
   stack(roof.wall((x-1,y),(x+1,y)),1,0,106.51,h,w,.753,3,'brown',1)
  # Return the junction at each side of the slightly oblique pend.
  A=m.wall(a,b).at(1.091,-.107);B=m.wall(k,l).at(dist(k,l)-1.104,-.057)
  pend(out,p,A,B,1.817,86.311,86.566,2.611,0,'render')
  street=m.wall(k,l)
  pl=street.at(dist(k,l)-1.104)
