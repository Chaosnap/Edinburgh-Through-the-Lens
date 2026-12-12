"""The Malt Shovel Inn at 11-15 Cockburn Street, continuing to the 1860 oriel.
The later public house occupies two tenements. The fascias step independently.
"""
from lowerodd import *
GREEN='pub_green'
GOLD='pub_gilt'
def old_sign(f,x,z,small=False):
 d=1.124 if not small else .886
 bracket(f,x,z,d+.121,.723,'iron')
 L=.739 if not small else .614
 a=d-L-.013;b=d-.009
 for u in [a+.084,b-.08]:
  for k in range(4):
   p=f.pos(x,u,z-.038*k-.045)
   if k%2:
    f.tube(arc(x,p[2],.018,12,0,tau,rz=.029)[:-1],u,.006,'brass',4,closed=True)
   else:
    f.m.pipe([f.pos(x,u+.017*cos(k0),p[2]+.028*sin(k0))for k0 in seq(0,tau,12)[:-1]],.005,'brass',5,closed=True)
 low=z-1.149
 f.block(x-.052,x+.052,low,z-.172,a,b,GREEN)
 f.block(x-.079,x+.078,z-.214,z-.144,a-.054,b+.054,'pub_fir')
 f.block(x-.069,x+.063,low-.03,low+.019,a-.02,b+.024,'pub_ink')
 for sg in [-1,1]:
  u,v=(b,a) if sg==1 else (a,b)
  g=f.m.wall(f.at(x+.053*sg,u),f.at(x+.053*sg,v));W=g.L;y=W/2
  g.block(.024,W-.024,low+.034,z-.216,-.001,.008,'pub_teal')
  g.windowframe(y,low+.041,W-.069,.881,.017,.007,.021,'pub_brass')
  g.windowframe(y,low+.064,W-.119,.846,.009,.017,.022,'pub_ticket')
  # Rising sun, shaft, blue steel blade and the small barrel heads.
  g.rod((y,.011,low+.613),(y,.024,low+.613),.187,'pub_yellow',26)
  for i in range(6):
   p=low+.382-.028*i
   g.block(.094,W-.092,p,p+.012,.019,.027,'pub_sea'if i%2 else'pub_golden')
  g.beam((y-.071,low+.449),(y+.14,low+.846),.026,.037,.043,'pub_tavern')
  g.tube(arc(y+.147,low+.858,.057,15,0,tau,rz=.045)[:-1],.036,.011,'pub_milk',6,closed=True)
  g.extrusion([(y-.146,low+.30),(y+.013,low+.379),(y+.019,low+.571),(y-.194,low+.459)],.031,.042,'pub_ink')
  for c in [y-.158,y+.169]:
   g.rod((c,.036,low+.366),(c,.049,low+.366),.073,'pub_stain',12)
   g.tube(arc(c,low+.366,.071,14,0,tau)[:-1],.053,.007,'pub_brass',5,closed=True)
  g.sign('MALT SHOVEL',y,.049,low+.197,W-.123,.068,'pub_ticket',font='roman',extrude=.003)
  g.sign('EDINBURGH',y,.053,low+.115,W*.49,.036,GOLD,font='carved',extrude=.002)
def basket(f,x,z,s=.547):
 p=f.at(x,.558)
 f.rod((x,.082,z+.491),(x,.569,z+.501),.016,'rail',6)
 f.rod((x,.114,z+.33),(x,.452,z+.493),.012,'rail',6)
 f.m.lathe(p,[(z+s*y,s*r)for y,r in [(-.244,.155),(-.184,.282),(-.093,.36),(.017,.424),(.071,.424)]],'iron',14)
 for u in [.163,2.242,4.35]:
  f.m.rod((*xyplus(p,u,.386*s),z),(*p,z+.497),.005,'iron',5)
 floral(f.m,p,z,s*.706,'pub_leaf',None,13,'pub_rose'if x>3.213 else 'pub_oat')
 R=rng('hanging',p)
 for q in seq(0,tau,14)[:-1]:
  start=(*xyplus(p,q,.327*s),z+.072)
  end=(*xyplus(p,q+.049,.481*s),z-R.uniform(.063,.319))
  f.m.rod(start,end,.004,'pub_holly',4)
  for v in [.12,.36,.632,.835]:
   y=lerp(start,end,v)
   f.m.ball(y,R.uniform(.013,.036),'pub_leaf' if R.random()<.681 else R.choice(['pub_ivory','pub_yellow','pub_rose','pub_sage']),5,3,t=R.uniform(.814,1.216),rz=.024)

def taproom(f,j,left):
 L=f.L;Z=65.462 if left else 66.117;H=68.766 if left else 69.85;ha=H-.615;D=4.32
 # The west entrance to the upstairs flats has its own paneled door and fanlight.
 if not left:
  l=L-1.482
  f.block(l-.048,L+.014,Z-.849,H,-.081,.121,'pub_fir')
  x=L-.742
  g=f.sub(0,L,.239)
  door(g,x,66.426,1.158,3.109,'pub_fir',1,.696,'pub_oat',.134,2)
  g.sign('17',x,-.047,68.125,.183,.153,GOLD,font='sans',extrude=.006)
  g.block(x-.729,x+.751,66.047,66.431,-.334,.232,'step')
  L-=1.457
 # Early sign scheme with a separate central fascia above 15.
 rear=f.swap(j).sub(0,L)
 shell(rear,.147,L-.184,Z,ha+.121,D,'pub_stain','pub_butcher','pub_tavern')
 f.block(.001,L+.016,ha-.017,H,-.269,.092,GREEN,.867)
 f.block(.016,L-.009,ha-.043,ha+.013,-.114,.146,'pub_brass')
 f.block(-.03,L+.034,H-.061,H+.037,-.107,.196,'pub_fir')
 f.block(.044,L-.029,H-.002,H+.031,.152,.206,'pub_brass')
 if left:
  for u in [.747,L-.748]:f.sign('11–15',u,.129,H-.353,.816,.269,GOLD,font='roman',extrude=.028)
  ltr=4.19;size=.284
  windows=[(.186,1.434),(2.734,4.723),(6.022,L-.141)]
  doors=[(1.542,2.604),(4.834,5.903)]
 else:
  ltr=4.76;size=.329
  windows=[(.208,2.186),(4.161,L-.176)]
  doors=[(2.314,4.026)]
 f.sign('THE  MALT  SHOVEL',L/2,.129,H-.337,ltr,size,GOLD,font='roman',extrude=.026,tracking=1.112)
 gaps=sorted(windows+doors)
 for a,b in zip([0]+[e for s,e in gaps],[s for s,e in gaps]+[L]):
  f.block(a-.01,b+.008,Z-.702,ha,-.136,.118,GREEN,.872)
  f.block(a-.027,b+.028,Z-.373,Z+.175,-.171,.173,'pub_fir')
  for i in [a+.017,b-.016]:f.block(i-.009,i+.01,Z+.202,ha,-.054,.133,'pub_gilt')
 for n,(a,b)in enumerate(doors+windows):
  w=b-a;x=(a+b)/2;is_door=n<len(doors)
  f.windowframe(x,Z+.067,w+.045,ha-Z-.028,.044,-.097,.087,'pub_brass')
  f.windowframe(x,Z+.117,w-.048,ha-Z-.193,.073,-.221,.108,'pub_fir')
  if is_door:
   e=.619
   f.block(a,b,Z-.714,Z+.008,-e-.142,.132,'step')
   f.block(a,b,Z+.002,Z+.012,-.047,.146,'pub_brass')
   for q in [a,b]:f.block(q-.046,q+.046,Z+.017,ha,-e-.19,.102,GREEN)
   f.block(a,b,Z+2.188,ha,-e-.155,.046,GREEN)
   f.block(a+.115,b-.102,Z+2.286,ha-.084,.039,.069,'pub_ink')
   for h in seq(Z+2.314,ha-.113,7):f.block(a+.128,b-.117,h,h+.023,.062,.088,'pub_fir')
   tradedoor(f.sub(0,f.L,-e),x,Z+.018,w-.066,Z+2.243,'pub_milk',2 if w>1.31 else 1,'','roman',False,False)
   if not left:
    f.block(x-.163,x+.159,Z+2.643,ha-.052,.078,.132,'ivory')
    for h in seq(Z+2.686,ha-.102,8):f.block(x-.133,x+.13,h,h+.019,.127,.138,'rail')
  else:
   display(f,a+.034,b-.036,Z,ha-.025,GREEN,2,max(.457,ha-Z-2.164),.524,0)
   v=Z+2.201
   f.block(a+.084,b-.084,v,ha-.077,-.245,.026,'pub_moss')
   for side in [-1,1]:
    q=x+(w*.5-.086)*side
    f.block(q-.012,q+.012,Z+.536,ha-.044,.031,.101,GOLD)
   if n==len(doors):
    f.windowframe(x,Z+2.304,.329,.224,.017,.02,.084,GOLD)
    f.sign('ALES',x,.092,Z+2.415,.223,.075,'pub_ticket',font='roman')
   if w>1.32:
    for r0 in [x-.362,x+.403]:
     rear.block(r0-.012,r0+.012,Z+.536,Z+2.212,-.271,-.228,'pub_elm')
  if a>.294:basket(f,a-.059,ha-.702,.557 if left else .711)
 for u in seq(.361,L-.361,4)[1:-1]:
  pierlight(f,u,H+.086,.626,'rail',True)
 merchandise(rear,windows,L,Z,ha,D,Store('The Malt Shovel',GREEN,'bar'),1)
 old_sign(f,L-.11 if left else L-.149,H+.174,not left)
 for a,b in windows:
  if not left and a>1.9:continue
  x=(a+b)*.5;d=.817;base=grade(*f.at(x,d))+.146
  # Slightly tilted folding chairs and a narrow outdoor table with iron feet.
  table(f,x,d,base,.276,.747,'pub_butcher',GREEN,True)
  for sign in [-1,1]:
   v=x+sign*.467;y0=d+(.091 if sign>0 else -.044)
   fold(f,v,y0,grade(*f.at(v,y0))+.146,pi*.493*sign+.131,'pub_elm',GREEN)
  if left:
   f.m.cyl(f.at(x+.056,d-.068),base+.739,base+.871,.039,'pub_lager',10)
   f.m.cyl(f.at(x+.056,d-.068),base+.864,base+.896,.04,'pub_ticket',10)
 u=L-.596;d=1.523
 if left:
  for v in [L-.307,L-2.453]:
   z0=grade(*f.at(v,d))+.141
   f.m.lathe(f.at(v,d),[(z0-.052,.162),(z0+.026,.186),(z0+.052,.086),(z0+.091,.028),(z0+.956,.026),(z0+.989,.043)],'rail',10)
   f.m.ball(f.pos(v,d,z0+1.013),.049,'rail',9,4)
  h0=grade(*f.at(L-1.369,d))+.32
  f.block(L-2.397,L-.346,h0+.132,h0+.691,d-.041,d+.012,'pub_awning')
  f.sign('MALT SHOVEL',L-1.373,d+.022,h0+.423,1.481,.147,GOLD,font='roman',extrude=.004)
 else:
  easel(f,L-1.037,1.134,grade(*f.at(L-1.035,1.106))+.134,[('Today',1.86,'ivory','brush'),'','Cask ales','Soup & bread','Fish supper','',('Open',1.55,GOLD,'italic')],.657,1.143,'pub_fir')
 return [box(.022,Z-.543,L-.022,H-.046)],H

def shovel(out):
 path=out.group('04 / Cockburn Street / 11–15 · The Malt Shovel','Street and pub floors step uphill while the two tenements retain their own roof forms. Façade colours follow historic photographs.',HES='LB28572 and LB28573',OSM='289919560 and 70836458')
 with out.begin(path,'Maltmen  ·  stepped corbel course and carved tablets')as m,out.begin(path,'Inn frontage  ·  tongue and groove, gold letters',.0034)as j,out.begin(path,'Exterior  ·  pipe clips and window frames')as b,out.begin(path,'Greens  ·  backbars and dining rooms')as inn,out.begin(path,'Louvre roof  ·  three slate-hung dormers')as r:
  for idx,(a,e)in enumerate([(D,E),(E,F)]):
   f=m.wall(a,e);t=f.swap(j);g=f.swap(b);q=f.swap(r);L=f.L
   holes,H=taproom(t,inn,not idx)
   z=H+.638;z2=H+4.127;head=H+6.967
   xs=seq(1.376,L-1.419,2) if not idx else [1.558,3.937,6.335]
   for i,x in enumerate(xs):
    v=Light(x,z,1.219,2.221,2,1,'whitewood','tab',trim='dress')
    sash(g,v,1);holes.append(v.poly())
    if idx and i==1:continue
    p=Light(x,z2,1.202,2.057,1 if idx else 2,1,'sash','tab'if not idx else 'slim',trim='dress',lit=.042)
    sash(g,p,1);holes.append(p.poly())
   pipes=[.148,L-.173] if not idx else [L-.231]
   coursing(f,62.684,head,holes,'stone','sneck',1.228 if not idx else 1.129,baseZ=H-3.203,sills=[H-.009,z-.216,z2-.234,head-.169],pipes=pipes,exposure=1.19,rich=1)
   for v in pipes:castpipe(g,v,H+.015,head+.182,.146,.055,'iron'if not idx else'ivory',0,2)
   cable(g,H+.181,H+.18,.238)
   if not idx:
    mould(t,-.029,L+.064,H+.053,.877,'dressdark',.061)
    # Vertically stepped head moulding over the three upper sashes.
    for i,x in enumerate(xs):
     a0=x-.827;b0=x+.821
     mould(g,a0,b0,z2+2.246,.728,'dress',.094)
     for u in [a0,b0]:
      g.block(u-.072,u+.072,z2+2.021,z2+2.297,-.037,.144,'dress')
      g.block(u-.067,u+.082,z2+2.008,z2+2.107,-.098,.178,'dressdark')
     if not i:
      g.block(.161,.573,z2+1.759,z2+2.094,-.051,.074,'dressdark')
      g.sign('PK',.363,.085,z2+1.918,.331,.162,'dress',font='roman',extrude=.017)
   else:
    mould(t,-.094,L+.038,H,.789,'dressdark',.105)
    for i,u in enumerate([.312,2.732,5.169,7.48]):
     t.block(u-.187,u+.181,H+.05,H+.483,-.066,.182,'dressdark')
     carved_roundel(t,u,.221,H+.281,.143,'dress',11)
     for s in [-1,1]:
      v=u+s*.271;t.block(v-.106,v+.107,H+.072,H+.476,-.188,.243,'dress')
     mould(t,u-.365,u+.363,H+.469,.563,'dress',.178)
    for x in xs:mould(t,x-.842,x+.817,H+.195,.782,'dress',.116)
   mould(g,-.051,L+.059,head-.289,.792,'dressdark',.039)
   gutter(g,head+.061,-.067,L+.054,.225)
   # Dormers have a slate casing, carved kneelers and a short iron spire.
   cuts=[]
   for i,x in enumerate(xs):
    if idx and i==1:continue
    if not idx:dormer(q,x,head+.165,1.519,2.435,'slate','timber',1,3.641,1,'sash')
    else:
     gable(q,x,head+1.921,1.837,head+2.89,4.033,'stone',Light(x,head+.241,1.121,1.461,1,1,'sash','slim'),'stone',lower=2.073)
     tympanum(q,x-.791,x+.798,head+1.884,head+2.551,'dress',.083,.165,'segmental')
     carved_roundel(q,x,.186,head+2.163,.148,'dressdark',10)
    cuts.append(recess(q,x,1.372,.99))
    r.lathe(q.at(x,-.237),[(head+2.32,.036),(head+2.563,.037),(head+2.631,.068),(head+2.717,.019),(head+2.99,.014)],'rail',7)
   pts=[D,E,R4,R3]if not idx else [E,F,R5,R4]
   G0=Polygon(pts)
   servants(m,b,r,[pts[2],pts[3]],[63.145,66.326,69.864,73.501],head,'rubble')
   for p1,p2 in [(pts[3],a),(e,pts[2])]:m.wall(p1,p2).block(0,dist(p1,p2),58.065,head,-.142,-.041,'ashlar')
   for v in [H+.096,z2-.521,head-.468]:m.solid(G0.buffer(-.254),v-.119,v,'room')
   if idx:
    oriel(q,b,3.941,z2,head)
    cuts.append(recess(q,3.937,1.89,2.138))
   pitched(r,G0,head-.037,4.136 if not idx else 4.619,a,e,.059,'tiles','rubble',.794,1,.093,notches=unary_union(cuts))
   stack(q,L-.452,-5.161,head+2.214,head+6.171,1.438,.798,5,'brown')
   if idx:
    stack(q,.711,-4.561,head+2.311,head+5.328,1.144,.724,3,'smoke')
    # Old stair at the return, tucked in the crook of the lower Market properties.
    p=(-44.126,213.589)
    r.lathe(p,[(61.277,2.042),(78.818,2.05),(78.891,2.149),(79.054,2.167)],'rubble',22,.897,.211)
    roofcone(r,p,79.048,85.061,2.203,12,.054,'oldtiles',False,.853)
def oriel(f,b,x,z,head):
 # Square machicolations on the original projecting bay, upstairs of no.15.
 u=f.sub(x-1.232,x+1.232,.779);c=u.L/2
 for i in range(6):
  v=x-1.029+i*.413
  for j in range(5):
   h=z-.981+j*.147;w=.108+.009*j
   f.block(v-w,v+w,h,h+.146,-.194,.197+.141*j,'dressdark'if j in [1,4]else'dress',.849+.131*cos(7.92*v+j*4.87),.129)
 u.block(-.102,u.L+.088,z-.268,z-.086,-.907,.083,'dressdark')
 mould(u,-.074,u.L+.073,z-.219,.849,'dress',.102)
 p=Light(c,z+.078,1.243,1.976,1,1,'sash','roll',trim='dressdark')
 coursing(u,z-.105,head,[p.poly()],'stone','ashlar',1.128,baseZ=z-2.762,sills=[z,head-.111],exposure=1.31,rich=0)
 sash(u.swap(b),p,1)
 u.block(c-.482,c+.475,head-.638,head-.174,-.129,.113,'dressdark')
 u.windowframe(c,head-.599,.879,.381,.042,.074,.163,'dress')
 u.sign('1860',c,.146,head-.402,.639,.205,'dress',font='carved',extrude=.039)
 for v in [0,u.L]:
  u.block(v-.023,v+.032,z-.227,head+.129,-.884,-.007,'ashlar')
 mould(u,-.096,u.L+.096,head-.092,.787,'dress',.126)
 gable(u,c,head+.055,u.L+.178,head+4.288,5.847,'stone',Light(c,head+.379,1.096,1.388,2,1,'sash','roll'),'stone',topper=True)
 tympanum(u,c-.867,c+.867,head+1.998,head+2.687,'dressdark',.142,.347,'segmental')
 u.sign('P · K',c,.356,head+2.201,.531,.181,'dress',font='roman',extrude=.029)
 for v in [-.067,u.L+.053]:
  u.block(v-.189,v+.186,head+.032,head+.539,-.39,.277,'dress')
  finial(f.m,u.at(v,.041),head+.501,.699,'dressdark',9)
