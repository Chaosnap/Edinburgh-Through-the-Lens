"""The accessible terrace and drops to street, threshold, and train levels."""
from terrace_lib import *
SQUARE=Wall(None,(-103.798,-28.176),(-65.979,-26.825))
DIAMOND=Wall(None,(-88.511,-21.663),(-97.933,-13.077))
STREETAX=Wall(None,(-9.415,6.912),(-9.616,30.8))
STAIR_TOP=5.428
COURT=66.281
TURF_CUT=[]
for point in [(-25.64,-2.05),(-33.73,-10.83)]:
 axis=Wall(None,point,(point[0]-2.864,point[1]+2.603))
 a=-1.221;b=.569;wide=1.004
 TURF_CUT.append([axis.at(a,-wide),axis.at(a,wide),axis.at(b,-wide),axis.at(b,wide)])
LAWN_LEVEL=67.201
GRASS_BEDS=[(LAWN,LAWN_LEVEL),(STRIP,66.537),(EAST_GARDEN,67.275),(LAST_GARDEN,67.193),(ISLE,66.919)]
def west_flags(m,shape):
 from paving import coursestone
 R=rng('raised market forecourt')
 y=-24.531
 j=0
 while y<31.092:
  width=R.choice([.61,.605,.631,.66,.702])
  x=-29.518+(.326 if j%2 else 0.)
  while x<-9.212:
   length=R.choice([.854,.941,.981,1.174,1.218,1.207,1.021,1.197,1.36])
   if x>-14. and y<-20.:length*=.381
   g=shape.intersection(box(x,y,x+length,y+width))
   for p in polylist(g.simplify(.003)):
    if p.area<.002:continue
    tone=R.uniform(.743,1.216)
    ma='street_flags'if R.random()>.034 else'street_mend'
    coursestone(m,list(p.exterior.coords[:-1]),shoulder,ma,R,tone,R.uniform(.041,.207),.0051,0.,.154,.0031)
   x+=length
  y+=width;j+=1
def plinth(out,path):
 # Structural fill below the public routes, masked by the three entrance wells.
 outside=BRIDGE_WALK.difference(union(ENTRANCE,DEPOT_FADE))
 with out.begin(path,'Retaining walls  ·  stepped perimeter and delivery opening')as m:
  m.solid(BASE.difference(DEPOT).buffer(0),49.786,64.978,GR,.827,.351)
  m.solid(GROUND.difference(DEPOT),64.976,65.935,G,.862,.178)
  m.solid(GROUND.segmentize(.746),65.934,liftz(roof_deck,-.032),G,.868,.201,top=False)
  m.solid(outside.segmentize(.537),49.774,liftz(shoulder,-.026),G,.737,.206,top=False)
  # The low flank below the stairs meets the ramp opening, not the canopy.
  m.solid(ENTRANCE,49.784,MOUTH_FLOOR-.023,GR,.744,.183)
  m.solid(UP_STAIR,49.784,64.217,G,.813,.137)
  m.solid(C_WELL,64.814,C_BACK-.025,GR,.824,.173)
  m.solid(V_WELL,64.818,V_BACK-.025,GR,.813,.153)
 with out.begin(path,'Screed  ·  movement joints and underpaving')as m:
  paving(m,GROUND,liftz(roof_deck,-.028),'darkjoint',1.393,side='darkjoint',depth=.074,t=.728)
  paving(m,outside,liftz(shoulder,-.101),'darkjoint',.496,side=GR,depth=.164,t=.678)
 with out.begin(path,'West footway  ·  wet slabs by the service bay')as m:
  west_flags(m,outside)
 with out.begin(path,'Upper concourse  ·  diagonal bond and granite border',.0035)as m:
  mask=union(*PAVS,*[g for g,h in GRASS_BEDS],LIFT_FRONT,*[patch(*p)for p in TURF_CUT])
  visible=GROUND.difference(mask.buffer(-.051,join_style='mitre'))
  # Staggered stripes are registered to the surveyed diagonal, interrupted by
  # the lower shop wells and the five triangular planters.
  middle=visible.intersection(box(-105.487,-26.553,-63.07,28.998))
  wings=visible.difference(middle)
  def kind(i,j):
   if (i+2)%8==0 or (j-1)%8==0:return 'terrace_pink'
   if (j+i)%2==0:return T
   return 'terrace_ash'
  flag(m,middle,roof_deck,DIAMOND,66,.817,.817,offset=.0,col=kind,tint=.934)
  flag(m,wings,roof_deck,SQUARE,27,.819,.681,tint=1.02,rain=.125)
 with out.begin(path,'Coffee court and east entry  ·  two sunken landings',.005)as m:
  for j,(g,h,f)in enumerate([(C_WELL,C_BACK,WEST_SHOP),(V_WELL,V_BACK,EAST_SHOP)]):
   flag(m,g,h,f,39+j,.722,.663,ma='terrace_ash',tint=.923)
def flights(out,path):
 with out.begin(path,'Thirteen steps  ·  Waverley Bridge to lawn',.004)as m:
  p=[UP.at(STAIR_TOP,-1.248),UP.at(STAIR_TOP,1.226),UP.at(.06,-1.248),UP.at(.06,1.226)]
  def goal(x,y):return shoulder(x,y)
  step(m,p,13,COURT,goal,True,rails=(.122,.879),ma='terrace_ash')
  g=outline(UP,STAIR_TOP-.01,UP.L+.037,-1.264,1.252)
  m.solid(g,64.176,COURT-.028,G,1.,.173)
  flag(m,g,COURT,UP,23,.713,.682,ma='terrace_ash')
  for d in [-1.236,1.225]:
   parapet(m,[UP.at(STAIR_TOP,d),UP.at(UP.L,d)],COURT-.068,COURT+.163,C,C,.226)
 with out.begin(path,'Twin flights onto the old garden  ·  six risers',.004)as m:
  for p in TURF_CUT:
   step(m,p,6,LAWN_LEVEL,roof_deck,True,rails=(.097,.906),ma=T)
 with out.begin(path,'Western well  ·  four flared approaches',.0031)as m:
  for i,p in enumerate(C_FLIGHTS):
   step(m,p,12,roof_deck,C_BACK,True,rails=(.061,.939),centre=(.50,)if i in (1,2)else (),wear=.241,ma='terrace_ash')
 with out.begin(path,'Eastern well  ·  stone flight and the folded ramp',.004)as m:
  step(m,V_FLIGHT,12,roof_deck,V_BACK,True,rails=(.034,.966),centre=(.329,.668),wear=.217,ma='terrace_ash')
  mid=66.184
  rampstrip(m,V_R1,roof_deck,mid,T)
  rampstrip(m,V_R2,mid,V_BACK,T)
  m.solid(V_FLAT,64.821,mid,'terrace_ash',1.036,.118)
 with out.begin(path,'Four risers between the stone planters',.0031)as m:
  for i in range(4):
   g=stepbank(i*.4965,(i+1)*.4965)
   def height(x,y):
    return street(x)+(roof(x,y)-street(x))*(i+1)/4.
   # The fourth step meets the lower court. Adjust its seam at the front lip.
   if i==3:g=stepbank(i*.4965,2.063)
   m.solid(g,64.914,liftz(height,-.027),G,.82,.187)
   pts=[x for x,y in PRINCES if P0<=x<=P1]
   for a,b in chain(pts):
    for x,u in chain(seq(a,b,max(1,round((b-a)/1.368)))):
     l=bank(x+.004,i*.4965);r=bank(u-.004,i*.4965)
     q=bank(x+.004,(i+1)*.4965+.008);s=bank(u-.004,(i+1)*.4965+.008)
     polyshape(m,patch(l,r,q,s),liftz(height,-.041),height,'terrace_ash',.964+.081*sin(x*3.254+i),.132)
     p=patch(lerp(l,q,.891),lerp(r,s,.891),lerp(l,q,.96),lerp(r,s,.96))
     polyshape(m,p,liftz(height,-.004),liftz(height,.004),C,.92,.08)
def gardens(out,path):
 for j,(bed,h)in enumerate(GRASS_BEDS):
  if j==0:bed=bed.difference(union(*[patch(*p)for p in TURF_CUT]))
  else:bed=bed.difference(union(*PAVS).buffer(.008))
  if j==1:bed=bed.difference(LIFT_FRONT)
  with out.begin(path,['Oval lawn','Glasshouse lawn','Steps margin','Terrace by the lifts','Low triangular garden'][j],.007)as m:
   m.solid(bed,66.076 if j!=2 else 66.731,h-.072,G,.917,.145)
   rim=bed.difference(bed.buffer(-.206,join_style='mitre'))
   m.solid(rim,h-.123,h+.058,C,.87,.138)
   turf=bed.buffer(-.204,join_style='mitre')
   m.solid(turf,h-.078,h-.002,LAWNMA,1.,.11)
 with out.begin(path,'Five pointed sandstone planters  ·  Princes Street',.006)as m:
  for g in PLANTERS:
   z=street(g.centroid.x)
   a=g.buffer(-.134,join_style='mitre')
   b=g.buffer(-.196,join_style='mitre')
   m.solid(g,z-.751,z+.414,S,.976,.162)
   m.solid(g.buffer(.033,join_style='mitre').difference(a),z+.395,z+.534,C,1.,.142)
   m.solid(b,z+.424,z+.49,'earth')
   for f in facades(m,g):
    n=max(1,round(f.L/1.21))
    for u,v in chain(seq(0,f.L,n)):
     for h in range(3):
      f.block(u+.004,v-.004,z+.371*(h-2)+.013,z+.371*(h-1)+.003,-.027,.026,S,.923+.093*sin(h*27.1+u),.17+.11*(2-h))
def shop_roofs(out,path):
 names=['Coffee court','East portal','Canal Street','Balcony','Rooftop lantern']
 for k,(g,title)in enumerate(zip(PAVS,names)):
  f=[WEST_SHOP,EAST_SHOP][k]if k<2 else None
  lower=[C_BACK,V_BACK][k]if k<2 else 66.214
  recess=outline(f,.252,f.L-.252,-.971,.122)if f else None
  with out.begin(path,title+'  ·  recessed ground and fascia',.006)as m:
   mass=g.difference(recess) if recess else g
   m.solid(mass,lower-.127,67.882,GR,.877,.173)
   m.solid(g.buffer(.088,join_style='mitre'),67.824,67.972,G,.867,.129)
   m.solid(g.buffer(.121,join_style='mitre'),67.972,68.049,Z,.853,.188)
   m.solid(g.buffer(-.164,join_style='mitre'),68.029,68.063,'terrace_ash',.971,.183)
   for j,w in enumerate(facades(m,g)):
    if f and dist(w.a,f.a)<.12 and dist(w.b,f.b)<.12:continue
    n=max(1,round(w.L/1.326))
    for i,(u,v)in enumerate(chain(seq(.0,w.L,n))):
     t=.929+.108*sin(i*23.43+j*13.+k)
     w.block(u+.007,v-.007,66.037,67.838,-.012,.051,S,t,.173 if i%4 else .274)
     w.block(u+.008,v-.008,67.758,67.924,.026,.109,C,t,.146)
    w.block(-.013,w.L+.013,66.049,66.451,-.013,.086,GR,.92,.204)
    w.block(-.007,w.L+.007,67.242,67.307,.018,.084,G,.925,.073)
    w.block(-.013,w.L+.013,67.827,67.856,.072,.112,D,.96,.107)
    w.block(-.013,w.L+.013,67.922,67.961,.043,.132,Z,.982,.153)
    # Rainwater heads occur on the long retaining faces.
    for x in seq(.846,w.L-.846,max(1,round(w.L/6.31)))[1:-1]:
     w.block(x-.119,x+.119,67.613,67.864,.061,.182,Z,.87,.262)
     w.block(x-.056,x+.056,66.26,67.635,.084,.166,Z,.964,.192)
  with out.begin(path,title+'  ·  gridded terrazzo coping')as m:
   g1=g.buffer(.054,join_style='mitre')
   m.solid(g1.difference(g.buffer(-.251,join_style='mitre')),68.044,68.079,C,.865,.091)
   # Grey scuppers and raised glazing caps mark the short spans.
   for w in facades(m,g,4.81):
    n=round(w.L/2.211)
    for u in seq(.731,w.L-.731,n):
     w.block(u-.063,u+.063,68.056,68.088,-.321,.085,GR,.845,.233)
def main(out):
 path=out.group(PATH+' / Roof and stair courts','1980s roof grid, five planters, the two sunken entrances, lift route and lawn. Trimmed against the 50 cm surface survey.',OSM='1113940 · 71004562 · 71234088 · 458824573')
 plinth(out,path+' / Underpinning')
 flights(out,path+' / Public flights')
 shop_roofs(out,path+' / Pavilion walls')
 gardens(out,path+' / Raised lawns')
