"""Advocate's Close. Printing office and 1882 doorway at the foot, modern infill,
the older harled wings higher up the hill. Metres relative to the survey origin.
"""
from royal import *
import clad
from streets import adv,track
from geography import buildings
from shapely.geometry.polygon import orient
def course(out,path):
 # The lower passage is covered at this point, wide to the east and pinched into the stair.
 C0=(17.536,211.33);C1=(22.406,211.48);C2=(22.473,213.369);C3=(28.20,213.486)
 C4=(28.186,215.627);C5=(17.448,215.196)
 with out.begin(path,'Hotel link  ·  soffit, stone cheeks and windows') as m,out.begin(path,'Cloister  ·  hotel bridge and cowl lights',.004) as j:
  G=Polygon([C0,C1,C2,C3,C4,C5])
  m.solid(G,70.787,71.363,'ashlar',.849,.215,bottom='grime')
  m.solid(G,80.425,80.749,'coping')
  for k,(a,b) in enumerate([(C5,C0),(C3,C4),(C1,C2),(C2,C3),(C0,C1)]):
   f=m.wall(a,b);L=f.L;g=f.swap(j)
   wins=[]
   if k==0:
    for z in [71.413,74.772,78.063]:
     wins.append(Light(L*.5,z,2.148,1.919,2,2,'sash','slab',trim='dressdark'))
   if k==1:
    for z in [71.483,74.776,78.013]:
     wins.append(Light(L*.5,z,1.048,1.787,2,1,'sash','slim',trim='dressdark'))
   for v in wins:sash(g,v,1)
   coursing(f,70.862,80.589,[v.poly()for v in wins],'smoke'if k<2 else 'ashlar','rustic',.955,sills=[71.138,74.577,77.645],exposure=1.423,rich=1 if k<2 else -1)
   mould(g,-.074,L+.077,70.825,.847,'dressdark',.015,'belt')
   mould(g,-.116,L+.144,80.127,.941,'dressdark',.056,'cornice')
   if k in [0,1]:
    for u in [.143,L-.142]:
     for i in range(4):
      q=i*.16
      g.block(u-.234,u+.232,70.079+q,70.24+q,-.369,.043+i*.051,'dressdark',.831,.232)
   if k==3:
    g.block(-.061,L+.024,65.76,70.924,-.241,-.012,'whinstone')
    for i in [1.312,3.711]:
     g.windowframe(i,68.041,1.341,2.13,.163,-.292,-.049,'dressdark')
     g.panel(i-.522,i+.522,68.175,70.057,-.088,'glass')
     for u in seq(i-.49,i+.49,7):g.rod((u,-.03,68.176),(u,-.03,70.133),.014,'iron',6)
  for x,y in [(18.776,213.253),(21.367,213.396),(25.614,214.465)]:
   m.cyl((x,y),70.628,70.861,.176,'rail',14)
   m.cyl((x,y),70.601,70.658,.127,'downlight',14)
   out.light(path,'Covered stair', (x,y,70.459),[1,.628,.286],39,.233)
  m.solid(G.buffer(-.06,join_style=2),80.581,80.712,'zinc')
def lower(out,path):
 with out.begin(path,'Chambers  ·  printers’ stonework') as m,out.begin(path,'Chambers  ·  eight-pane sashes',.004)as j,out.begin(path,'Chambers  ·  canted slate roof and creeps')as r:
  A=(17.471,215.178);B=(28.184,215.627);C=(28.097,230.914);D=(16.847,230.711)
  G=Polygon([A,B,C,D])
  EAVE=80.274
  for k,(a,b)in enumerate([(A,B),(B,C),(C,D),(D,A)]):
   f=m.wall(a,b);t=f.swap(j);g=f.swap(r);L=f.L
   holes=[];windows=[]
   if k==1:
    # Lower flight rises the height of a storey along this wall.
    wz=[(1.827,68.516,1.641),(4.396,69.563,1.564),(6.986,70.477,1.593),(9.597,71.749,1.418),(12.889,72.511,1.688)]
    for x,z,h in wz:
     windows.append(Light(x,z,.973,h,2,1,'sash','roll',trim=DR))
     if x<10:windows.append(Light(x,73.92,1.153,2.101,2,1,'sash','slim'))
     windows.append(Light(x,77.473,1.093,1.853,2,1,'sash','roll'))
    for x in [3.077,10.743]:castpipe(g,x,grade(*f.at(x,.256))+.138,80.307,.113,.047,'iron',0,2)
    for x in [1.829,6.983,12.864]:
     dormer(g,x,79.798,1.84,2.548,'grey','dormer',1,2.908,1)
    lamp(g,4.764,73.231,.708,'rail',.806,True,27)
    lamp(g,11.716,75.183,.726,'rail',.795,True,32)
    for x in [.662,6.155,9.049,14.453]:
     u=grade(*f.at(x,.133))
     t.block(x-.107,x+.111,u+.237,u+.452,-.028,.082,'rail')
     t.block(x-.082,x+.077,u+.256,u+.31,.053,.106,'lampglow')
   if k==0:
    for x in [1.733,4.012,6.371,8.965]:
     windows.append(Light(x,67.784,.826,1.805,2,1,'sash','slim'))
    streetname(t,3.88,69.963,'ADVOCATE’S CLOSE',1.916,.087)
   if k==3:
    windows=[Light(x,z,1.066,1.899,2,1,'sash','slim')for z in [69.642,73.733,77.357]for x in [2.162,5.043,8.212,11.295,14.01]]
   for v in windows:sash(t,v,1 if k!=3 else 0);holes.append(v.poly())
   rich=1 if k in [1,0] else -1
   coursing(f,65.877,EAVE,holes,'smoke' if rich>0 else 'ashlar','rustic',.921,baseZ=67.261,sills=[70.28,73.443,77.145,79.784],pipes=[3.077,10.743],exposure=1.33,rich=rich)
   mould(g,-.019,L+.024,79.938,.675,'dressdark',.043,'belt')
   if k==1:
    mould(g,.007,L,73.255,.921,'dressdark',.038)
    gutter(g,EAVE,.042,L,.174)
   if k==0:
    lamp(g,.66,69.777,.495,'rail',.739,True,26)
  scots(r,G,EAVE-.039,3.377,1.521,'tiles',.765,1,.074)
  for z in (70.579,73.461,77.044,80.089):m.solid(G.buffer(-.305,join_style=2),z-.138,z,'room')
def wc_door(t,x,z):
 # Octagonal colonnettes, rosettes, date and the Chambers WC monogram.
 w=1.465;h=2.579
 door(t,x,z,w,h,'oak',2,.274,'dress',.151,2)
 t.block(x-1.338,x+1.344,z-.944,z-.032,-.219,.386,'dressdark',.803,.267)
 t.block(x-1.038,x+1.037,z-.86,z-.269,-.138,.705,'step',.751,.225)
 for s in [-1,1]:
  u=x+s*1.051
  t.m.lathe(t.at(u,.134),[(z+d,r)for d,r in [(-.051,.248),(.386,.242),(.459,.2),(.491,.187),(.501,.219),(.605,.173),(.635,.149),(2.21,.149),(2.253,.184),(2.315,.161),(2.412,.236),(2.484,.254),(2.517,.268)]],'dressdark',8,.861,.152,pi/8)
  t.block(u-.257,u+.246,z+2.486,z+2.672,-.192,.361,'dressdark')
  # Blind arched niches beyond the reused medieval stonework.
  v=x+s*1.619
  t.extrusion(arcwindow(v,z+.539,.498,z+1.955,.32),-.019,.046,'soot')
  arch_trim(t,v,z+.539,.523,1.416,.332,'dressdark',.125)
  t.block(v-.38,v+.39,z+.428,z+.609,-.062,.151,'dressdark')
  t.block(v-.318,v+.317,z-.77,z+.521,-.021,.087,'dressdark',.723,.247)
  t.m.ball(t.pos(v,.113,z+2.519),.091,'dressdark',9,5)
 t.block(x-1.367,x+1.362,z+2.64,z+3.029,-.207,.212,'dress',.947,.191)
 t.sign('HE THAT THOLES OVERCOMES',x,.222,z+2.822,2.432,.132,'grime',font='carved')
 t.block(x-.642,x+.638,z+3.234,z+3.639,-.142,.138,'dressdark')
 t.sign('18    WC    82',x,.155,z+3.433,1.117,.188,'pale',font='roman')
 for j in range(11):carved_roundel(t,x-1.156+.231*j,.21,z+3.125,.102,'dressdark',7)
 mould(t,x-1.536,x+1.535,z+3.184,.692,'dressdark',.197)
 return box(x-w/2,z-.061,x+w/2,z+h)

# Re-use beside the printed works. Floor heights determined from the slopes and
# from the DSM returns around the stepped roofline.
def plane(f,start,top,lights,ma='zinc',spacing=.56,screen=False):
 seam(f,start,top,lights,ma,'rainpane',spacing,1.001,flush=.033,rails=screen)
 rnd=rng('infill',f.a,f.b,start)
 for l,r,z,h,n in lights:
  for i in range(n):
   a=l+(r-l)*i/n;b=l+(r-l)*(i+1)/n
   shadowbox(f,a,b,z,h,rnd,rnd.random()<.084,1,-.248)
   if rnd.random()<.123:
    for p in seq(z+.048,h-.043,round((h-z)/.077)):
     f.block(a,b,p,p+.04,-.215,-.145,'muslin',.83)
  if ma in ('graphite','patent','courtmetal','clay'):
   f.block(l-.076,r+.068,h-.024,h+.034,-.274,.065,ma)
 if top-start>2.264:
  for z in seq(start+.345,top-.33,round((top-start)/.944)):
   p=LineString([(0,z),(f.L,z)]).difference(unary_union([box(l,a,r,b)for l,r,a,b,n in lights]))
   for k in get_parts(p):
    if k.geom_type=='LineString'and k.length>.009:f.block(k.bounds[0],k.bounds[2],z,z+.009,.032,.043,'iron',.636)
def parapet(f,z,l=0,r=None):
 if r is None:r=f.L
 f.block(l,r,z,z+.063,-.038,.076,'zinc')
 f.block(l,r,z+1.079,z+1.116,-.03,.059,'chrome')
 for u in seq(l+.045,r-.045,max(1,round((r-l)/1.266))):f.block(u-.017,u+.017,z-.035,z+1.099,-.088,-.012,'anodised')
 f.panel(l+.011,r-.015,z+.053,z+1.094,.004,'canopy')
def narrow(out,path):
 with out.begin(path,'The side lane  ·  earlier works and reopened windows') as m,out.begin(path,'Restored window boxes, framed and sleeved',.004)as j,out.begin(path,'Recessed zinc, roof lights and terraces') as r:
  A=(16.846,230.684);B=(28.108,230.887);C=(27.44,254.665);D=(15.873,254.396)
  plan=Polygon([A,B,C,D])
  # Eight bays along the Close. Preserve the WC door lintel and stepped dormer.
  f=m.wall(B,C);b=f.swap(j);g=f.swap(r);w=f.L
  xs=[1.216,3.918,7.127,10.451,13.537,16.668,19.583,22.353]
  holes=[]
  for i,x in enumerate(xs):
   if i==3:
    z=73.621;holes.append(wc_door(b,x,z))
    for c in [1.533,-1.538]:
     b.rod((x+c,.031,z+.853),(x+c,.251,z+.864),.028,'rail',8)
     b.block(x+c-.184,x+c+.189,z+.491,z+1.004,.153,.267,'brass',.875)
     b.block(x+c-.177,x+c+.18,z+.502,z+.991,.264,.275,'rail')
     b.sign('W C',x+c,.284,z+.884,.214,.094,'gold',font='carved')
     for h,text in [(.78,'CHAMBERS'),(.693,'OF EDINBURGH'),(.58,'1 8 8 2')]:b.sign(text,x+c,.281,z+h,.323,.041,'ivory',font='roman',extrude=.002)
    continue
   if i>=5:continue
   z=73.348 if i<2 else 73.647
   h=1.912 if i<2 else 2.098
   p=Light(x,z,1.224,h,2,1,'sash','roll',trim='pale',lit=.085)
   holes.append(p.poly());sash(b,p,1)
  for i,x in enumerate(xs):
   if i>=4:
    p=Light(x,76.341,1.285,2.048,2,1,'sash','roll',trim='pale',lit=.131)
    holes.append(p.poly());sash(b,p,1)
   if i>=5 or i==4:continue
   p=Light(x,77.432,1.248 if i!=3 else 1.716,1.875,2,1 if i!=3 else 2,'sash','roll',trim='pale',lit=.052)
   holes.append(p.poly());sash(b,p,1)
  for z in [80.686,83.731]:
   for i,x in enumerate(xs):
    if z==83.731 and i>=5:continue
    p=Light(x,z,1.103 if i==4 else 1.341,1.818,2,1,'sash','slab',trim='pale',lit=.051)
    holes.append(p.poly());sash(b,p,1)
  pipes=[2.465,8.442,14.989,18.107,21.201]
  tall=f.sub(0,14.989);cut=f.sub(14.989,w)
  coursing(tall,69.687,86.231,holes,'stug','rustic',1.12,baseZ=72.716,sills=[72.945,76.644,80.15,83.272,86.033],pipes=pipes,exposure=1.267,rich=2)
  shifted=[__import__('shapely').affinity.translate(p,xoff=-14.989) for p in holes]
  coursing(cut,71.316,83.523,shifted,'grey','sneck',1.106,baseZ=74.592,sills=[76.097,79.374,82.805],pipes=[u-14.989 for u in pipes if u>=14.989],exposure=1.006,rich=1)
  for x in pipes:castpipe(b,x,grade(*f.at(x,.234))+.113,86.356 if x<15 else 83.669,.127,.051,'graphite',0,2)
  for x in [1.422,8.273,12.726,18.366]:
   lamp(b,x,75.584 if x<13 else 78.861,.649,'rail',.709,True,31)
  for l,h in [(-.043,9.029),(11.83,14.921)]:mould(b,l,h,76.562,.97,'dressdark',.049)
  mould(b,14.978,w+.033,79.39,.993,'dress',.021)
  for l,h,z in [(0,14.992,86.195),(14.974,w,83.51)]:
   mould(b,l,h,z-.147,.918,'dressdark',.038);gutter(g,z+.136,l,h,.184)
  # A crowstepped pediment over the entrance. The other rows remain under
  # their traditional sills while standing-seam cladding sits back.
  x=xs[3];q=g.sub(0,w,.163)
  gable(q,x,79.928,3.105,82.962,1.038,'crow',Light(x,80.547,1.519,1.51,2,2,'sash','slim'),'grey',lower=.49,topper=False)
  # Facing the hotel well the infill is plainer. Recessed windows still have reveals.
  for k,(a,b)in enumerate([(D,A),(A,B),(C,D)]):
   h=m.wall(a,b);u=h.swap(j)
   L=h.L;H=86.268 if k!=2 else 83.541
   if k==1:
    clad.top_view(h)
    H=81.355
   xs=seq(1.587,L-1.471,max(1,round((L-3.056)/3.407)))
   lights=[Light(x,z,1.106,1.752,2,1,'sash','slim',lit=.061) for x in xs for z in [76.553,79.755,83.342] if z+2.057<H]
   for p in lights:sash(u,p,0)
   coursing(h,68.138,H,[v.poly()for v in lights],'ashlar' if k!=1 else 'stone','sneck',.84,sills=[80.12,82.081],rich=0 if k==1 else -1)
   gutter(u,H,.039,L)
   castpipe(u,L-.421,73.014,H)
  for z in [76.027,79.467,82.791]:m.solid(plan.buffer(-.28,join_style=2),z-.123,z,'room')
  a0=(16.805,230.944);b0=(28.284,231.084);c0=(27.772,246.258);d0=(16.235,245.956)
  hi=Polygon([a0,b0,c0,d0]);lo=Polygon([d0,c0,C,D])
  # Copper-clad projecting bay against a blue-grey terrace. Shapes and colours
  # chosen from the photograph, then returned around the upper-storey corner.
  for k,(a,b)in enumerate([(a0,b0),(b0,c0),(c0,d0),(d0,a0)]):
   t=r.wall(a,b);L=t.L
   if k==0:clad.copper(t)
   else:
    arr=[(u-.577,u+.579,87.326,89.754,1,'blind' if u<6 else 'open')for u in seq(1.376,L-1.46,max(1,round((L-2.81)/2.927)))]
    clad.panels(t,86.184,91.249,arr,'clad_anthracite' if k!=2 else 'clad_lead',.617)
  m.solid(hi,86.038,86.309,'zinc');m.solid(hi.buffer(.064,join_style=2),91.165,91.313,'clad_lead')
  clad.folded_roof(r)
  # Set-back terrace between two historic parcels.
  for k,(a,b)in enumerate([(c0,C),(C,D),(D,d0),(d0,c0)]):
   t=r.wall(a,b);L=t.L
   plane(t,83.318,87.332,[(.396,L-.355,83.564,86.434,max(2,round((L-.796)/1.629)))],'courtmetal',.612,True)
  m.solid(lo,87.306,87.54,'patent')
  m.solid(lo.buffer(-.537),87.505,88.384,'zinc')
  for a,b in [(c0,C),(D,d0)]:
   parapet(r.wall(a,b),87.471)

def upper(out,path):
 with out.begin(path,'Historic spine  ·  8 Advocate’s Close')as m,out.begin(path,'Six storeys  ·  projecting mullions and doors',.004)as j,out.begin(path,'Interlocking roofs  ·  slates and weathered zinc')as r:
  A=(15.893,254.323);B=(27.479,254.594);C=(26.427,272.572);D=(15.104,272.18)
  shape=Polygon([A,B,C,D])
  for k,(a,b)in enumerate([(A,B),(B,C),(C,D),(D,A)]):
   f=m.wall(a,b);g=f.swap(j);q=f.swap(r);L=f.L
   if k==1:
    holes=[];windows=[]
    for i,x in enumerate([1.787,5.424,8.432,11.816,15.827]):
     levels=[(80.962,2.252),(84.575,2.154),(88.023,1.984)]
     if i<2:
      if i:
       z=77.703
       door(g,x,z,1.362,2.461,'graphite',1,.371,'pale',.141)
       holes.append(box(x-.689,z-.013,x+.689,z+2.461))
       g.block(x-.987,x+.983,z-.928,z-.209,-.048,.507,'step')
       g.block(x-.902,x+.909,z-.938,z-.059,-.162,.339,'dressdark')
       g.sign('8',x+.973,.137,z+1.853,.092,.168,'gold',font='roman')
      else:levels+=[(77.466,1.806)]
     for z,h in levels:
      w=1.897 if i in [0,3]else 1.125
      windows.append(Light(x,z,w,h,2 if i in [0,3]else 3,2 if i in [0,3]else 1,'sash','slab',trim='pale',lit=.047))
    for p in windows:
     sash(g,p,1)
     holes.append(p.poly())
     if p.group==2:g.block(p.x-p.w*.5,p.x+p.w*.5,p.z+p.h*.711,p.z+p.h*.711+.128,-.247,.121,'dress')
    coursing(f,74.71,90.727,holes,'stone','rustic',1.018,baseZ=78.34,sills=[80.242,83.979,87.581,90.316],pipes=[3.412,10.072,13.921],exposure=1.082,rich=1)
    for u in [3.412,10.072,13.921]:castpipe(g,u,grade(*f.at(u,.439))+.128,90.722,.126,.054,'graphite',0,2)
    for x,z in [(4.007,80.125),(13.977,82.321)]:lamp(g,x,z,.574,'graphite',.848,True,28)
    mould(g,-.083,L+.041,90.418,.951,'dressdark',.073)
    g.block(-.012,L+.096,90.641,90.799,-.311,.181,'zinc')
   else:
    hi=90.817
    windows=[Light(x,z,1.14,1.941,2,1,'sash','slim') for z in [81.295,84.633,87.944] for x in seq(1.558,L-1.257,round((L-2.8)/3.252))]
    if k==0:windows=[v for v in windows if v.z>87.]
    for p in windows:sash(g,p,0)
    coursing(f,74.287,hi,[p.poly()for p in windows],'rubble'if k!=0 else 'harled','rustic',.82,rich=-1)
    gutter(g,hi)
  for z in [80.237,84.117,87.621,90.594]:m.solid(shape.buffer(-.258,join_style=2),z-.147,z,'room')
  # Penthouse set back inside the original rubble walls.
  outer=[(15.491,254.294),(27.571,254.531),(27.106,261.433),(15.581,261.152)]
  inner=[(15.512,260.59),(26.81,260.788),(26.136,272.41),(15.157,272.097)]
  for pts,top in [(outer,94.029),(inner,96.695)]:
   for k,(a,b)in enumerate(zip(pts,pts[1:]+pts[:1])):
    t=r.wall(a,b);L=t.L
    if k in (1,3):
     pattern=[(x-.768,x+.766,z,z+2.045,1)for z in [91.026,94.106]if z+2.18<top for x in seq(1.246,L-1.246,max(1,round((L-2.497)/3.012)))]
    elif pts==outer and k==0:pattern=[(.331,3.257,91.226,93.401,2),(5.061,6.363,91.626,93.043,1),(8.09,L-.446,91.263,93.505,3)]
    else:pattern=[(x-.658,x+.658,z,z+1.936,1)for z in [91.147,94.109]if z+1.976<top for x in seq(1.56,L-1.55,max(1,round((L-3.124)/2.989)))]
    if not k and pts==inner:
     pattern=[(.368,1.81,93.351,95.116,1),(2.196,3.021,94.214,95.296,1),(6.133,7.211,93.781,95.366,1)]
    if k==0:
     clad.panels(t,90.544,top,[(*p,'open' if j==0 else 'blind')for j,p in enumerate(pattern)],'clad_anthracite',.57,1.26,depth=.017)
     if pts==inner:
      t.block(3.51,L+.03,94.179,96.737,.116,.179,'clad_russet',.728)
      for x in seq(3.533,L-.011,12):t.block(x-.011,x+.011,94.177,96.713,.152,.216,'clad_russet',.64)
     else:
      clad.rail(t,.138,L-.119,91.146,.613)
    else:plane(t,90.544,top,pattern,'courtmetal'if k!=3 else 'patent',.518,pts==outer)
   r.solid(Polygon(pts).buffer(.091,join_style=2),top-.082,top+.123,'zinc',.988,.109)
  # Traditional upper harled wing and slate gables below the High Street properties.
  E=(25.311,289.002);F=(14.473,288.798)
  body=Polygon([D,C,E,F])
  for k,(a,b)in enumerate([(D,C),(C,E),(E,F),(F,D)]):
   f=m.wall(a,b);L=f.L;g=f.swap(j);q=f.swap(r)
   if k==0:
    f.block(-.018,L+.031,80.675,91.206,-.365,.012,'ashlar')
    continue
   holes=[];windows=[]
   if k==1:
    for u,z in [(1.178,81.543),(9.92,83.794)]:
     door(g,u,z,1.038,2.185,'greenwood',1,.329,'dressdark',.139,2)
     g.block(u-.786,u+.793,z-1.184,z-.139,-.208,.517,'dressdark',.798)
     for i in range(3):g.block(u-.687,u+.783,z-1.052,z-.283-i*.152,-.199,.659+.156*i,'step',.87+.054*i)
     holes.append(box(u-.532,z-.067,u+.532,z+2.191))
     g.block(u-.856,u+.843,z+2.197,z+2.569,-.272,.107,'dressdark')
     g.sign('CC   SPES ALTERA VITAE   HB'if u<5 else 'BLISSIT BE GOD OF AL HIS GIFTIS 1590',u,.122,z+2.389,1.617,.107,'grime',font='carved',extrude=.006)
     for c in [u-.592,u+.592]:console(g,c,.009,z+2.664,.268,.397,DR)
    windows.extend([Light(u,z,.991,1.801,3,1,'sash','roll',trim='dressdark')for u,z in [(3.987,82.753),(6.864,83.602),(12.957,85.012),(15.281,85.937)]])
    for u,z in [(1.261,85.437),(4.616,86.137),(7.407,86.318),(10.256,86.709),(13.078,87.414)]:
     if u<11:windows.append(Light(u,z,.889,1.505,3,1,'sash','slim',trim='dressdark'))
    windows.extend([Light(u,89.137,.911,1.417,3,1,'sash','slim',trim='dressdark')for u in [1.261,4.62,7.384,10.324,13.15,15.214]])
    for x in [2.586,8.679,14.142]:castpipe(g,x,grade(*g.at(x,.24)),91.324,.097,.044,'rail',.02,2)
    # Existing upper lamp on this bay is modelled separately, including the bracket.
   if k==3:
    for x in seq(1.464,L-1.36,4):
     for z in [84.326,87.216,89.576]:
      if z<85 and x<4:continue
      windows.append(Light(x,z,1.043,1.566 if z<89 else 1.285,3,1,'sash','slim',trim='dressdark'))
    castpipe(g,4.638,83.181,91.212,.114,.057)
    castpipe(g,L-2.62,80.182,91.167,.127,.056)
    lamp(g,4.537,86.187,.653,'rail',.803,True,31)
    lamp(g,12.48,84.343,.585,'rail',.761,True,24)
   for v in windows:sash(g,v,1);holes.append(v.poly())
   coursing(f,78.88,85.978,holes,'smoke','rustic',.876,baseZ=82.218,sills=[84.334,85.7],exposure=1.294,rich=1)
   coursing(f,85.978,91.079,holes,'harled',tone=1.052,rich=-1)
   gutter(q,91.133)
   mould(g,-.083,L+.019,85.912,.683,DR,.007)
  pitched(r,body,91.087,3.479,C,E,.266,'tiles','harled',.884,1)
  q=r.wall(C,E)
  for x in [4.744,10.287]:dormer(q,x,90.98,1.759,2.138,'stone','timber',1,3.437,1)
  for u,z in [(2.568,95.268),(8.689,95.966),(15.51,96.587)]:
   stack(q,u,-4.531,92.369,z,1.151,.751,3,'brown')
  # The north gable and stove stack stand above the modern street-front flats.
  q=r.wall(D,C)
  gable(q,q.L/2,91.028,q.L,95.043,3.984,'stone',Light(q.L/2,91.366,1.012,1.748,3,1,'sash','slim'),'grey',topper=False)
  stack(q,q.L*.5,-.444,93.414,96.339,1.292,.701,4,'smoke')
