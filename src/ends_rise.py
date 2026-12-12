"""The Market Street bank, garden railings and the lower end of the
News Steps. The stair flights themselves are in flights.py.
"""
from craft import *
from geography import ways,nd
from earthworks import grade,walk,paving,run
from bridge_structure import panel_section,segment
from garden_trees import tree
from streets import market,track,bearing

def strip(x):return 183.032+(x-41.256)*.08657
def lawn(x,y):return grade(x,y)+.186
def gate(m,p,q,short=False):
 f=m.wall(p,q)
 n=max(1,round(f.L/2.73))
 R=rng('Garden rise',p)
 # Over the brow the vertical section becomes shorter but is still centred
 # on the same cast posts. No members follow the slope across their width.
 for a,b in zip(seq(0.,f.L,n),seq(0.,f.L,n)[1:]):
  z=walk(*f.at(a));h=walk(*f.at(b))
  lower=.157 if short else .273
  top=1.585 if short else 1.389
  v=.112 if short else .143
  panel_section(f,a-.004,b+.004,z,h,[(-v,-.46),(v,-.46),(v,lower-.03),(.75*v,lower),(-.9*v,lower),(-v,lower-.024)],'garden_hollow',R.uniform(.834,1.128),.467)
  if not short:
   panel_section(f,a+.006,b-.006,z,h,[(-.182,lower-.072),(.175,lower-.072),(.175,lower-.027),(.145,lower+.021),(-.161,lower+.021)],'garden_cap',R.uniform(.714,1.035),.377)
  for lift in [lower+.228,top-.194]:
   segment(f,a-.032,b+.031,z+lift,h+lift,.039,-.023,.023,'rail',.754)
  count=max(1,round((b-a)/.189))
  for j in range(count):
   u=a+(b-a)*j/count;base=z+(h-z)*j/count
   if not j:
    m.lathe(f.at(u),[(base+o,d)for o,d in [(lower-.069,.069),(lower+.112,.065),(lower+.17,.041),(top-.074,.037),(top+.004,.068),(top+.076,.041),(top+.142,.003)]],'railblack',6)
   else:
    m.lathe(f.at(u),[(base+o,d)for o,d in [(lower-.016,.019),(top-.104,.014),(top-.074,.038),(top,.002)]],'iron',4,.725,.343,phase=pi/4,caps=False)
   if short and (b-a)/count>.14:
    x=a+(b-a)*(j+.5)/count;t=z+(h-z)*(j+.5)/count
    f.block(x-.012,x+.012,t+.15,t+.561,-.014,.014,'rail')

def ridge(out,path):
 # Preserve the exact landing and both independent railing runs beside the steps.
 P=ways[218174914][0]
 rail=P[P.index((51.646,224.68)):]
 lawnshape=Polygon(ways[284341900][0]).intersection(box(51.64,198.45,84.14,224.904))
 ends=Polygon([(104.551,strip(104.551)),(217.201,strip(217.201)),(217.201,184.157),(104.551,179.783)])
 yard=Polygon([(155.704,208.378),(195.739,210.833),(194.813,211.934),(156.041,209.414)])
 bend=Polygon(ways[284341899][0]).intersection(box(198.901,210.884,214.47,221.))
 with out.begin(path,'Banks  ·  the News Steps and upper Market Street')as m:
  for shape in [lawnshape,ends,yard,bend]:
   k=len(m.f)
   paving(m,shape,lawn,'garden_turf',1.43,.067,'garden_loam',.588,tex=lambda x,y:(.932,.019))
   for i in range(k,len(m.f)):
    if len(m.f[i])==3:m.round.append((i,i+1))
 with out.begin(path,'Climbing iron gates  ·  continues towards The Mound')as m:
  for p,q in zip(rail,rail[1:]):gate(m,p,q)
  gate(m,(104.55,188.51),(159.21,strip(159.21)),True)
  # At the vanishing point the ironwork runs on in front of a line of
  # pollards. Only the parts which frame the mouth of the street are carried on.
  for a,b in [((159.21,strip(159.21)),(217.2,strip(217.2))),
              ((159.243,207.888),(194.925,210.636)),((199.38,210.98),(214.13,212.13))]:
   f=m.wall(a,b);n=max(1,round(f.L/3.205))
   for j in range(n):
    l=f.L*j/n;r=f.L*(j+1)/n
    z=walk(*f.at(l));h=walk(*f.at(r))
    segment(f,l,r,z-.271,h-.271,.484,-.108,.11,'mossstone',.616,.393)
    for t in [.367,1.265]:segment(f,l,r,z+t,h+t,.036,-.027,.027,'railblack')
    f.block(l-.046,l+.046,z+.127,z+1.525,-.046,.046,'railblack')
    for k in range(1,12):
     u=l+(r-l)*k/12;v=z+(h-z)*k/12
     f.block(u-.017,u+.017,v+.186,v+1.437,-.017,.017,'iron')
  yg=m.wall((155.443,214.049),(197.413,217.862))
  yg.block(-.28,yg.L,70.453,79.794,-6.383,.292,'mass',.743,.351)
  yg.band(79.738,.29,.309,'mossstone',back=-.367)
  # The first few metres of the parking court sit below the higher south bank.
  # Recess the outer gate from the carriageway and leave the two access drives open.
  segment(yg,.0,yg.L,72.571,75.984,3.511,.061,1.133,'whinstone',.835,.419)
  segment(yg,.0,yg.L,76.066,79.427,.281,.689,1.192,'garden_cap',.741,.388)
  # Grade at the bottom of the News Steps is almost flat. A separate railing
  # closes the narrow paved lightwell beside the old newspaper offices.
  p,q=ways[289421095][0][:2]
  r=lerp(p,q,.673)
  gate(m,p,r)
  for a,b in [(p,(52.299,198.221))]:
   f=m.wall(a,b)
   z=walk(*a);v=walk(*b)
   for t in [.191,.866]:
    f.rod((.0,0,z+t),(f.L,0,v+t),.027,'railblack',6)
   for j in seq(.0,f.L,9):
    h=z+(v-z)*j/f.L
    f.rod((j,0,h-.069),(j,0,h+.968),.021,'iron',5)
  # Tall stone enclosure, hidden from the road behind the shrubs.
  g=m.wall((82.974,208.171),(83.899,224.921))
  g.block(-.048,g.L,63.491,78.28,-3.724,.061,'mass',.769,.59)
  g.band(78.152,.284,.158,'mossstone',back=-3.774)
def lights(out,path):
 with out.begin(path,'MDK13–19  ·  ten-metre lanterns above the crest')as m:
  for uid in [13923695694,13923695693,13923695692,13923695691,13923695690,13923695689]:
   p,t=nd[uid];z=walk(*p)
   angle=1.632 if uid in (13923695693,13923695691,13923695689)else -1.512
   f=m.wall(p,xyplus(p,angle,1.))
   m.lathe(p,[(z+h,d)for h,d in [(-.193,.203),(.117,.199),(.154,.151),(1.123,.144),(1.209,.106),(9.318,.064),(9.453,.052)]],'bridge_column',9)
   f.tube([(.0,z+9.092),(.064,z+9.354),(.271,z+9.607),(.424,z+9.688),(1.417,z+9.878)],0,.054,'bridge_column',7)
   f.block(1.377,2.19,z+9.839,z+9.937,-.214,.211,'bridge_shade')
   f.block(1.53,2.128,z+9.797,z+9.845,-.162,.161,'ivory')
  p,t=nd[502534016]
  h=walk(*p)
  g=m.wall(p,xyplus(p,.083,1.))
  m.cyl(p,h-.134,h+3.359,.047,'rail',7)
  g.block(-.308,.308,h+2.36,h+3.404,-.089,-.031,'ivory')
  g.block(-.284,.284,h+3.023,h+3.369,-.095,-.01,'claret')
  g.block(-.263,.269,h+2.541,h+2.932,-.124,-.099,'graphite')
  g.block(-.144,.143,h+1.022,h+1.765,-.176,-.035,'rail')
  g.block(-.106,.103,h+1.106,h+1.717,-.192,-.071,'paper')

def trees(out,path):
 # The two closest trunks are displaced inward by 30–50 cm, so that the plane
 # of the ironwork remains completely unobstructed. Only true crown geometry.
 def high(pos,x,y,z):
  d=hypot(x-pos[0],y-pos[1])
  if d<.831:return z
  return max(z,pos[2]+min(1.,(d-.831)/1.381)*4.81)
 tokens={}
 rows=[
  (4618730647,'ash',529,13.496,9.971,.368),
  (4618730688,'beech',529,17.763,13.496,1.012),
  (4618730689,'lime',86,19.86,14.381,2.448),
  (4618730686,'ash',529,16.84,12.807,2.116),
  (5026716396,'lime',86,14.938,11.341,-1.166),
  (5026716414,'ash',529,8.882,7.521,1.112),
  (5026716413,'beech',529,13.98,12.756,-.644),
  (5026716412,'ash',529,16.78,14.275,-.238),
  (5026716830,'lime',86,16.672,14.311,-2.27),
  (5026716831,'beech',529,18.281,15.286,.891),
  (5026716832,'ash',529,21.56,16.721,2.17),
  (5026716833,'lime',86,13.577,13.965,2.741),
  (5026716835,'ash',529,13.13,12.473,2.138),
  (2931382090,'lime',86,16.318,15.198,-2.483),
  (2931382307,'beech',529,12.887,14.913,-.795),
  (2931382314,'ash',529,11.629,13.842,1.915)]
 for j,uid in enumerate([2931382398,2931382388,2931382385,2931382378,2931382366,2931382361,2931382359,2931382355,2931382348]):
  rows.append((uid,'beech'if j%3==2 else 'lime',529,6.37+1.47*sin(j*1.707),4.314+.943*cos(j*2.133),j*1.432))
 # Use orientations that keep the actual lowest twigs off the road and its
 # usable pavements. Offsets refer to the linked geometry, in radians.
 rotations={5026716396:.2066,5026716413:-.4132,5026716830:-.2066,
            5026716831:1.4462,5026716833:.6198,2931382398:.4132,
            2931382378:2.2726,2931382366:.6198,2931382361:-.8264,
            2931382359:-1.6528,2931382355:-.8264}
 for uid,kind,seed,h,w,t in rows:
  t+=rotations.get(uid,0.)
  if uid in (2931382359,2931382378):w*=.813;h*=1.184
  if uid==2931382385:h*=1.124
  x,y=nd[uid][0];label=f'{kind.title()} · {uid}'
  if uid==4618730647:x+=.617
  if uid==5026716396:y-=.481
  if 161.<x<196. and y>205. and y<212.:y+=.31
  height=lawn(x,y)-.067
  if x<104.564 and y<190.:
   from garden_ground import lawn as site
   height=site(x,y)-.044
  pt=x,y,height
  if kind in tokens:
   token,H,W,rot=tokens[kind]
   out.repeat(path,label,token,pt,t-rot,(w/W,w/W,h/H))
   continue
  token=tree(out,path,label,pt,height=h,spread=w,kind=kind,seed=seed,yaw=t,quality=0,leaves=.062 if kind!='beech'else .142,clearance=high)
  tokens[kind]=token,h,w,t

def rise(out,root):
 path=out.group(root+' / The News Steps · Market Street','A planted verge and railings climb behind the printing offices. The paved steps are linked to the shared street levels.',OSM='284341900, 218174914')
 ridge(out,path);lights(out,path);trees(out,path);crest(out,path)


def crest(out,path):
 # One road-facing pair for the signal-controlled junction at OSM 606373.
 # Sizes are visual estimates for the rise seen from below. Nothing past it.
 with out.begin(path,'North Bank Street  ·  far signal heads',OSM='606373')as m:
  for s in [-1.,1.]:
   chain=market.length-(11.984 if s>0 else 12.431)
   p=track(market,chain,s*5.391);a=bearing(market,chain)
   z=walk(*p)
   f=m.wall(p,xyplus(p,a-pi/2,1.))
   m.lathe(p,[(z+h,r)for h,r in [(-.137,.104),(.138,.106),(.331,.073),(3.752,.056),(3.756,.036)]],'railblack',8)
   x=-s*.312
   h=z+3.11
   for u in [h-.486,h+.499]:
    f.block(min(0,x)-.043,max(0,x)+.053,u-.035,u+.041,.016,.104,'rail')
   f.block(x-.236,x+.236,h-.587,h+.589,.071,.166,'ivory')
   f.block(x-.193,x+.193,h-.549,h+.546,.141,.288,'black')
   for i,ma in enumerate(['bridge_redlight','bridge_darkamber','bridge_darkgreenlens']):
    v=h+.311-i*.311
    f.rod((x,.277,v),(x,.319,v),.105,ma,9)
    f.block(x-.122,x+.123,v+.101,v+.135,.215,.478,'iron')
   f.block(-.128,.139,z+.93,z+1.37,-.117,.179,'bridge_signyellow')
   f.block(-.096,.096,z+.981,z+1.338,.173,.196,'rail')
