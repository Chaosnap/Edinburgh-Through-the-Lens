"""No 6, Warriston’s Close and the lower closes."""
from craft import *
from geography import buildings
from streets import *
from stone import *
from joinery import *
from roofscape import *
def no6(out):
 path=out.group('06 / The closes / 6 · Cockburn Street','Peddie & Kinnear attribution. Concave front between two closes.',Record='HES LB30086',OSM='288813516 · north')
 A=(-6.065,223.31);B=(-2.03,219.2);C=(1.6,214.40);D=(15.58,215.1);E=(14.77,242.55);F=(-5.88,242.7)
 G=Polygon([A,B,C,D,E,F])
 zbase=62.98;ledge=67.02;eaves=74.03
 with out.begin(path,'Six  ·  hand-set sandstone and lime') as walls,out.begin(path,'Six  ·  tabbed surrounds and mouldings',.006) as trim,out.begin(path,'Six  ·  sashes and shutters',.003) as windows,out.begin(path,'Six  ·  hoppers and hardware') as fittings,out.begin(path,'Six  ·  slate and skews') as roof:
  walls.solid(G.buffer(-.46,join_style=2),60,62.77,'rubble')
  walls.solid(G.buffer(-.43,join_style=2),eaves-.21,eaves+.07,'soot')
  for j,(a,b) in enumerate([(A,B),(B,C),(C,D),(D,E),(E,F),(F,A)]):
   f=walls.wall(a,b);t=f.swap(trim);s=f.swap(windows);iron=f.swap(fittings);r=f.swap(roof)
   L=f.L;basis=grade(*f.at(L*.5,.35))
   p=[];cut=[];pipes=[]
   if j<2:
    xs=([1.46,4.38] if j==0 else [1.51,4.6])
    if j==0:
     for u in [1.01,1.96,4.02,4.97]:p.append(Light(u,64.57,.684,1.97,1,1,'sash','slim'))
    else:
     dz=grade(*f.at(xs[0],.25))+.236
     cut.append(box(xs[0]-.7,dz-.05,xs[0]+.7,66.61))
     door(t,xs[0],dz,1.4,66.6-dz,'door',2,.63,'dressdark',.124)
     p.append(Light(xs[1],64.16,1.047,2.25,1,1,'sash','baronial'))
     t.block(2.49,2.72,65.31,65.68,.018,.091,'ivory')
     t.sign('6',2.605,.096,65.51,.125,.192,'iron')
     t.block(.27,2.71,66.63,66.96,.039,.196,'dressdark',.88,.23)
    for z,h in [(67.77,2.29),(70.97,2.23)]:
     for u in xs:p.append(Light(u,z,1.096,h,1,1,'sash','baronial' if z>70 else 'tab',shade=.91))
    pipes=[.076,L-.091] if j==0 else [L-.061]
    for x in pipes:castpipe(iron,x,grade(*f.at(x,.13))+.119,eaves+.27,.174,.064,detail=2)
    if j==1:
     t.band(63.88,.162,.068,'dressdark',0,xs[0]-.89,back=-.135)
     t.band(63.88,.162,.068,'dressdark',xs[0]+.89,L,back=-.135)
    else:t.band(63.88,.162,.068,'dressdark',back=-.135)
    mould(t,-.084,L+.069,ledge,1.08,'dressdark',kind='string')
    mould(t,-.075,L+.08,70.462,.83,'dressdark',kind='string')
    if j:
     tooth(t,.005,L,70.026,15,'dressdark',.211,.423,style=1)
     mould(t,-.066,L+.03,70.342,.5,'dressdark',.113,'string')
    tooth(t,.012,L,73.37,17,'dressdark',.194,.26,style=0)
    mould(t,-.068,L+.074,73.55,.74,'dressdark',kind='cornice')
    gutter(iron,73.986,-.05,L+.05,.306)
    if j:
     gable(r,L/2,73.97,L+.026,79.84,5.12,'crow',Light(L/2,74.58,1.637,2.03,1,2,'sash','roll'),ma='aged',detail=1)
     for i in (-1,1):t.block(L*.5+i*.93-.077,L*.5+i*.93+.077,74.5,76.91,.03,.169,'dressdark')
     t.block(L/2-1.074,L/2+1.074,76.84,77.10,.08,.159,'dressdark',.79,.121)
     t.block(L/2-.425,L/2+.425,77.25,77.94,.03,.163,'dressdark',.72,.28)
     carved_roundel(t,L/2,.17,77.602,.257)
    else:
     for x,label in zip(xs,['WC','RC']):
      dormer(r,x,73.88,1.772,3.46,'smoke','dormer',depth=3.58)
      r.sign(label,x,.075,76.512,.386,.282,'dressdark',font='carved',extrude=.031)
      r.tube(ngon(x,76.515,.295,20),.094,.033,'dressdark',7,closed=True)
   elif j==2:
    for k,x in enumerate(seq(1.5,L-1.12,4)):
     for z in [65.1,68.23,71.36]:
      if z>grade(*f.at(x,.12))+.6:p.append(Light(x,z,1.032,1.95,1,1,'sash','tab'))
    pipes=[3.02,10.23]
    for x in pipes:castpipe(iron,x,grade(*f.at(x,.15))+.107,eaves,.185)
    mould(t,0,L,73.62,.66,'dressdark',kind='cornice');gutter(iron,73.99,d=.29)
    for x in [3.09,6.6,10.17]:dormer(r,x,73.91,1.743,2.78,'smoke','dormer',depth=4.2)
   elif j==5:
    for i,x in enumerate([17.43,14.81,12.852,7.93,4.814,1.91]):
     for z in [65.36,68.47,71.41]:
      if x<14 and z<71.3 and x<9:continue
      if z>=grade(*f.at(x,.3))+.96:p.append(Light(x,z,1.012 if i<2 else .854,1.915 if i<2 else 1.74,1,1,'sash','tab' if i<2 else 'slim',trim='dressdark'))
    mould(t,L-6.4,L,73.58,.73,'dressdark',kind='cornice');gutter(iron,73.98,l=L-6.4,d=.26)
    t.band(73.85,.21,.156,'grime',0,L-6.4)
    gutter(iron,74.013,r=L-6.4,d=.14)
    for x in [11.452,18.983]:
     castpipe(iron,x,grade(*f.at(x,.16))+.14,eaves,.116,.062,detail=2);pipes.append(x)
    gable(r,L-3.228,73.992,6.405,79.72,4.77,'crow',Light(L-3.23,74.55,2.17,1.928,1,2,'sash','baronial'),ma='aged',detail=1)
    mould(t,L-6.36,L,67.02,.98,'dressdark',kind='string')
    mould(t,L-6.36,L,70.462,.78,'dressdark',kind='string')
    streetname(t,L-1.792,67.371,'WARRISTON’S CLOSE',2.075,.116)
   elif j==3:
    for x in seq(1.89,L-2,6):
     if x<5:continue
     p.append(Light(x,71.64,.85,1.42,1,1,'sash','slim'))
    gutter(iron,74.045)
    castpipe(iron,4,grade(*f.at(4,.1))+.1,eaves,.165)
   cut+=[v.poly() for v in p]
   if j in (0,1,2,5):
    coursing(f,61.85 if j<3 else 63.14,eaves,cut,'stone' if j<2 else ('grey' if j==5 else 'smoke'),'sneck' if j<2 else 'rustic',.893,baseZ=basis+.063,sills=[ledge+.215,70.59,73.955],pipes=pipes,exposure=1.04 if j<2 else 1.18,rich=1)
   else:f.poly(box(0,62.23,L,eaves).difference(unary_union(cut)),-.45,0,'rubble')
   for v in p:
    margins(t,v,1)
    sash(s,v,1 if j!=3 else 0,False)
  # Individual stone returns to the slate intersection, no billboard end-gables.
  scots(roof,G,74.00,4.47,1.076,overhang=.153)
  stack(roof.wall(C,D),9.86,-9.92,75.17,79.83,1.225,.73,3,'smoke',1)
  stack(roof.wall(C,D),9.02,-2.64,75.08,78.86,1.45,.75,3,'smoke',1)
  stack(roof.wall(F,A),3.68,-4.28,74.68,78.75,1.17,.62,3,'smoke',1)
def main(out):
 out.exposure=Exposure('closes')
 no6(out)
 from roxburgh import roxburgh
 roxburgh(out)
 from ridge import ridge
 ridge(out)
 out.exposure.save()
if __name__=='__main__':
 with File('closes') as out:main(out)
