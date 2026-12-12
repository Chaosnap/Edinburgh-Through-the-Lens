"""249 High Street • the north elevations seen above Craig's Close.

The parcel and its separate rear arm come from 70870585. The survey grid
resolves the setback of the high block, two links, the flat crown and the
hipped slate apron. Bay spacing and joinery interpret the municipal neighbours.
"""
from princes_lib import (File,lot,rect_plan,body,Skin,centres,pairs,seq,
                         pane,tooth,band)
from joinery import castpipe
from roofscape import slate

PARCEL=70870585
NORTH_A=(-94.997,292.018)
NORTH_B=(-74.641,290.856)
PATH='07 / City Chambers / 249 High Street'

def copes(f,z,l,r,d,thick,n,ma='coping'):
 # Individual oversailing stones with an uninterrupted lead drip below.
 f.block(l-.041,r+.041,z-.064,z+.009,d-thick*.49,d+thick*.51,'grime',.891,.226)
 for k,(a,b) in enumerate(pairs(seq(l-.068,r+.068,n))):
  f.block(a+.004,b-.004,z,z+.138,d-thick*.56,d+thick*.56,ma,
          (.89,.944,.908,.975,.911,.856,.93)[k%7],.215)

def window(s,j,x,z,h,w,cols,rows,frame='sash',warm=False,**kw):
 p=pane(j,x,z,h,w,cols=cols,rows=rows,frame=frame,glass='warmglass' if warm else None,
        warm=0.,rim=.061,depth=.227,sill='dressdark',**kw)
 s.holes.append(p)

def principal(out,path):
 with out.begin(path,'No. 249  ·  north wall and returns')as stone,\
      out.begin(path,'No. 249  ·  dressed heads and oversailing cornice',.004)as trim,\
      out.begin(path,'No. 249  ·  recessed office sashes',.002)as windows,\
      out.begin(path,'No. 249  ·  iron rainwater goods')as pipes:
  f=stone.wall(NORTH_A,NORTH_B)
  j,t,u=f.swap(windows),f.swap(trim),f.swap(pipes)
  L=f.L
  plot=lot(PARCEL).intersection(rect_plan(f,-.32,L,.0,-16.4))
  body(stone,PARCEL,77.84,105.62,[f],ma='ashlar',t=.798,w=.192,d=.417,g=plot)
  f.block(.0,L,77.84,92.605,-.453,-.011,'ashlar',.816,.234)
  centres_x=seq(1.681,L-1.683,6)
  down=[.388,(centres_x[2]+centres_x[3])*.5,(centres_x[5]+centres_x[6])*.5]
  with Skin(f,.0,L,92.594,105.608,'stone',.94,.128,courses=.403,
            bands=(94.16,98.165,102.083,105.355),piers=down) as s:
   for i,x in enumerate(centres_x):
    for k,(z,h,w) in enumerate([(94.483,97.108,1.392),(98.517,101.032,1.387),
                                (102.571,104.716,1.307)]):
     width=w-.115 if i in (0,6) else w
     window(s,j,x,z,h,width,3,4 if k<2 else 3,stone='dressdark',
            casing=.156 if k<2 else .129,warm=(i,k)==(4,1))
     if k==0:
      t.extrusion([(x-.093,h-.022),(x+.093,h-.022),(x+.144,h+.361),
                   (x-.144,h+.361)],-.084,.178,'dress',.932,.211)
      band(t,h+.222,.012,'dressdark',.783,'string',x-.954,x+.954,.221)
     if k==1:
      t.block(x-.94,x+.94,h+.08,h+.226,-.056,.176,'dressdark',.96,.18)
    if i in (0,6):
     for xx in (x-.97,x+.97):
      t.block(xx-.103,xx+.103,94.157,105.385,-.078,.115,'dressdark',.932,.157)
  for z,k,scale in [(93.78,'belt',.852),(98.112,'string',1.06),
                    (102.201,'string',.875),(105.253,'cornice',1.138)]:
   band(t,z,0,'dressdark',scale,k,-.071,L+.056,.217)
  tooth(t,.0,L,105.167,51,'dressdark',.285,.207,.018,1)
  t.block(.0,L,105.606,105.963,-.559,.121,'aged',.893,.181)
  copes(t,105.944,.0,L,-.105,.708,19)
  for a,b in [(.0,2.922),(L-2.918,L)]:
   t.block(a,b,106.05,106.255,-.948,.079,'dressdark',.871,.205)
   copes(t,106.241,a,b,-.366,1.001,3)
  for x in down:
   castpipe(u,x,92.667,105.341,.228,.075,bend=-.291)
   u.block(x-.433,x-.15,104.913,105.342,.038,.377,'iron')
   u.block(x-.495,x-.096,105.138,105.241,.031,.394,'rail')
  u.rod((.0,-.646,105.807),(L,-.646,105.807),.106,'zinc',8)

def upper_roof(out,path):
 # The laser profile is not a sharp ridge. The pitched apron breaks to a
 # nearly level lead-covered crown just over four metres behind the eaves.
 with out.begin(path,'No. 249  ·  four slate falls and flat lead crown')as m:
  f=m.wall(NORTH_A,NORTH_B)
  L=f.L
  def rim(a,b,c,d,z):
   return [f.pos(x,-y,z)for x,y in [(a,c),(b,c),(b,d),(a,d)]]
  skirt=rim(.122,L-.014,1.568,15.597,105.548)
  eaves=rim(1.837,L-.202,1.764,15.429,105.84)
  crown=rim(5.062,L-4.144,4.512,10.738,108.288)
  m.shell([skirt,eaves],'zinc',.97,.161)
  for i in range(4):
   k=(i+1)%4
   slate(m,[eaves[i],eaves[k],crown[k],crown[i]],'tiles',.941,.125)
   m.rod(eaves[i],crown[i],.079,'lead',7,.879,.183)
   m.rod(crown[i],crown[k],.058,'ridge',7,.918,.149)
   m.rod(eaves[i],eaves[k],.082,'iron',7)
  m.face(crown,'lead',.857,.251)
  for x in seq(5.238,L-4.399,15):
   f.rod((x,-4.514,108.273),(x,-10.722,108.273),.046,'pewter',6)
  # Slim zinc cowls and an earth conductor. Keep the surveyed roofline low.
  for x,d,h in [(7.513,-5.023,108.702),(8.021,-5.024,108.572),
                (15.583,-4.951,108.822)]:
   p=f.at(x,d)
   m.lathe(p,[(108.241,.19),(108.358,.18),(108.419,.119),
              (h-.093,.114),(h-.084,.171),(h,.174),(h+.043,.016)],'zinc',8)
  m.cyl(f.at(12.077,-4.681),108.236,108.722,.022,'graphite',5)
  f.rod((12.077,-4.706,108.331),(12.077,-1.915,106.009),.018,'iron',5)


  # At the east skew two rectangular flue banks rise out of a lower party
  # wall. The second view past the buses exposes their full length.
  a=1.855
  f.block(a-.355,a+.355,105.437,108.108,-11.69,-4.78,'ashlar',.872,.319)
  f.block(a-.399,a+.413,108.091,108.224,-11.737,-4.692,'coping',.851,.276)
  for i,(b,c)in enumerate([(4.823,7.038),(9.128,11.647)]):
   x=a+i*.204
   f.block(x-.457,x+.466,105.422,109.235,-c,-b,'ashlar',.821,.267)
   for z,w,h,ma in [(106.263,.092,.198,'lead'),(108.802,.055,.17,'dressdark'),
                    (109.162,.089,.18,'grime'),(109.317,.123,.148,'coping')]:
    f.block(x-.457-w,x+.466+w,z,z+h,-c-w,-b+w,ma,.869,.284)
   for k,y in enumerate(centres(b+.032,c-.046,5)):
    ht=(109.717,109.79,109.677,109.704,109.754)[(i+k)%5]
    m.cyl(f.at(x,-y),109.448,ht,.146,'clay'if k%3 else 'pots',7,.776,.291,r2=.106)
    m.cyl(f.at(x,-y),ht-.075,ht+.038,.13,'soot',7,.757,.315)

def links(out,path):
 g=lot(PARCEL)
 pr=g.exterior.coords
 with out.begin(path,'Courtyard  ·  upper and lower links')as m,\
      out.begin(path,'Courtyard  ·  clerestories and gritstone oversails',.003)as trim:
  base=m.wall(NORTH_A,NORTH_B)
  f=m.wall(pr[7],pr[5])
  t=f.swap(trim)
  L=f.L
  # The OSM arm nearly touches the backs of the Cockburn Street tenements.
  # A second setback is visible in the laser profile above the first strip.
  wing=g.intersection(rect_plan(base,-.28,base.L,8.682,-.076))
  body(m,PARCEL,75.58,89.428,[f],'mass',.791,.235,.418,wing)
  f.block(.0,L,75.58,85.373,-.486,.0,'mass',.841,.298)
  with Skin(f,.0,L,85.36,89.434,'smoke',.829,.193,courses=.355,
            bands=(85.894,89.231),piers=(7.47,15.04))as s:
   for x in centres(.138,L-.138,8):
    window(s,t,x,86.228,88.504,1.409,2,3,frame='bluegrey',detail=False)
  band(t,88.87,.0,'aged',.758,'cornice')
  copes(t,89.416,.0,L,-.091,.618,17,'grime')
  for x in (2.568,7.59,15.075,19.898):
   castpipe(t,x,85.35,89.15,.191,.07,detail=0)
  # High-level clerestory, small panes below the raised roof light.
  h=f.sub(.157,L-.086,-3.265)
  p=h.swap(trim)
  h.block(.0,h.L,89.394,92.644,-5.512,-.445,'ashlar',.864,.161)
  with Skin(h,.0,h.L,89.398,92.655,'ashlar',.83,.213)as s:
   for x in centres(.256,h.L-.255,8):
    window(s,p,x,90.141,91.973,1.697,3,3,frame='casing',detail=False)
  band(p,92.216,.0,'aged',.892,'string')
  copes(p,92.614,.0,h.L,-.107,.548,19,'coping')
  for x in (3.471,11.085,18.558):
   castpipe(p,x,89.384,92.319,.178,.065,detail=0)
  # A shallow pitched lantern: opaque end cheeks, individually bedded panes,
  # ridge cap and narrow bars in relief on both slopes.
  a,b=4.788,16.694
  p.block(a,b,92.632,92.936,-4.773,-1.185,'graphite')
  d1,d2,d3=-1.137,-3.02,-4.836
  for x in (a,b):
   p.section(x-.077,x+.076,[(d1,92.817),(d2,93.68),(d3,92.817)],'zinc')
  for d in (d1,d3):
   for x,y in pairs(seq(a,b,17)):
    p.section(x,y,[(d,92.826),(d,92.929),(d2,93.685),(d2,93.524)],'glazing',.969,.113)
   for x in seq(a,b,17):p.rod((x,d,92.954),(x,d2,93.719),.038,'graphite',square=True)
   p.rod((a,d,92.928),(b,d,92.928),.065,'zinc',7)
  p.rod((a-.077,d2,93.697),(b+.077,d2,93.697),.087,'lead',8)
  # Low handrail above the service terrace; narrow stanchions, not stone.
  for x in seq(.528,4.554,3)+seq(16.973,h.L-.41,2):
   p.rod((x,-.416,92.571),(x,-.416,93.589),.031,'rail',6)
  for l,r in ((.528,4.554),(16.973,h.L-.41)):
   for z in (93.071,93.565):p.rod((l,-.416,z),(r,-.416,z),.029,'rail',6)

def north_arm(out,path):
 g=lot(PARCEL)
 pr=g.exterior.coords
 with out.begin(path,'Craig’s Close  ·  north end of the office arm')as m,\
      out.begin(path,'Craig’s Close  ·  metal casements, side return and parapet',.002)as trim:
  base=m.wall(NORTH_A,NORTH_B)
  f=m.wall(pr[1],pr[0])
  L=f.L
  r=m.wall(pr[3],pr[1])
  t=f.swap(trim)
  # The arm is a narrow, oblique three-sided projection beside the close.
  # The survey shows an almost level lead deck, stepped at its west edge.
  wing=g.intersection(rect_plan(base,23.55,34.2,30.3,-2.467))
  body(m,PARCEL,72.383,92.779,[f,r],'ashlar',.779,.174,.415,wing)
  f.block(.0,L,72.383,82.308,-.474,.0,'mass',.817,.291)
  with Skin(f,.0,L,82.293,92.762,'stone',.875,.158,courses=.386,
            bands=(85.316,88.787,92.337),piers=(.311,5.486))as s:
   for i,x in enumerate(centres(.253,L-.239,3)):
    for k,z in enumerate((82.992,86.13,89.55)):
     window(s,t,x,z,z+(2.054 if k==2 else 2.241),1.378,2,3,
            frame='sash',stone='dressdark',casing=.123,detail=False)
    if i==0:
     t.block(x-1.132,x-.913,85.187,92.322,-.063,.112,'aged',.871,.222)
  for z,kind in [(85.605,'string'),(89.024,'string'),(92.055,'cornice')]:
   band(t,z,.0,'dressdark',.912,kind,-.039,L+.039,.235)
  t.block(.0,L,92.526,93.17,-.524,.076,'aged',.882,.253)
  copes(t,93.115,.0,L,-.197,.642,8)
  for x in (.282,5.467):castpipe(t,x,82.322,92.439,.231,.071,detail=1)
  r.block(.0,r.L,72.383,82.244,-.456,.0,'mass',.821,.247)
  # Only the last few metres of return rise above the other roofs.
  cutoff=r.L-13.642
  r.block(.0,cutoff,82.215,92.815,-.463,.0,'ashlar',.829,.221)
  with Skin(r,cutoff,r.L,82.215,92.754,'ashlar',.832,.189)as s:
   for x in centres(cutoff+.141,r.L-.312,5):
    for z in [85.987,89.653]:
     window(s,r.swap(trim),x,z,z+1.98,1.23,2,3,detail=False)
  p=r.swap(trim)
  p.block(.0,r.L,92.57,93.148,-.441,.081,'aged',.834,.245)
  copes(p,93.097,.0,r.L-.306,-.141,.609,27,'grime')
  band(p,92.076,.0,'dressdark',.872,'cornice')
  # Offset raised portion measured behind the east return of the Chambers.
  t.block(3.274,6.684,92.764,93.409,-25.069,-5.251,'zinc')
  t.block(3.192,6.767,93.401,93.517,-25.12,-5.199,'pewter')

def build():
 with File('eastsky')as out:
  path=out.group(PATH,'The separate council offices behind Craig’s Close. The crown, two setbacks and lower arm follow the measured roof profile.',OSM=str(PARCEL))
  principal(out,path)
  upper_roof(out,path)
  links(out,path)
  north_arm(out,path)

if __name__=='__main__':build()
