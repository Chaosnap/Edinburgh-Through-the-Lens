"""Placements and wardrobe for the background performers. No photo geometry.
Metres, +Y towards Market Street. Heading in degrees, positive looking left.
"""
from math import radians,sin,cos,pi,degrees
from craft import Wall,rng
from earthworks import walk,grade

def chair(k,s):
 # Match station_tavern.outdoor_table including the slight yaw to the street.
 f=Wall(None,(-9.615,77.52),(-9.979,98.83))
 u=[1.699,4.808,6.731,14.306,16.835,19.474][k]
 x,y=f.at(u+.519*s,.681+.059*sin(k+s))
 z=grade(*f.at(u,.681))+.137
 a=f.angle-s*pi*.484+.138*sin(3*k+s)-pi
 return x,y,degrees(a),z

def people(upper=False):
 # x, y, heading, nominal stature, torso, stride seed, wardrobe / hands
 cast=[]
 def add(place,height,width,phase,coat,shell,style,pose='walking',R='free',L='free',**kw):
  i=len(cast)+1
  x,y,h=place[:3];a=radians(h)
  z=place[3] if len(place)>3 else walk(x,y)
  # Keep rigid soles in contact with the sloping granite. Nominal scale remains
  # a single parameter on a movable Empty, including the umbrella and luggage.
  def slope(u,v):
   dx=.143*(u*cos(a)-v*sin(a));dy=.143*(u*sin(a)+v*cos(a))
   return (walk(x+dx,y+dy)-walk(x-dx,y-dy))/.286
  size=height/1.74;r=rng(720,i)
  cfg=dict(pose=pose,scale=size,width=width,phase=phase,coat=coat,shell=shell,style=style,
           R=R,L=L,seat=.446/size,bias=r.choice([-1,1])*r.uniform(.39,.87),
           sx=slope(1,0),sy=slope(0,1),stride=r.uniform(1.014,1.128),
           pitch=r.uniform(-.01,.036),turn=r.uniform(-.149,.179),nod=r.uniform(.065,.22),
           pants=r.choice(['denim','ink','marl','slate']),boot=r.choice(['black','tobacco','oxblood']),
           skin=r.choice(['cream','honey','umber','peach','wheat','peach','rose']),
           hair=r.choice(['brown','brown','walnut','straw','silver','espresso','walnut']),
           knit=r.choice(['ink','taupe','black','rust']),tint=r.uniform(.76,1.14),
           lining=r.choice(['ink','marl','black']),key=i)
  cfg.update(kw)
  cast.append((x,y,z,a,cfg))
 # The taxi queue. This pair is behind the lower, moving camera.
 add((-5.189,42.867,-5),1.637,.932,.058,'black','mac','bob',R='umbrella',L='pocket',
     canopy='black',radius=.582,turn=-.285,pants='black',hair='walnut')
 add((-4.437,43.489,147),1.627,.953,.818,'scarlet','padded','beanie','still','pocket','pocket',
     knit='linen',hair='walnut',pants='slate',turn=.501,nod=.183)
 # Passing the ramp, leaving the southbound view and telephone kiosk clear.
 add((-8.011,65.534,-61),1.768,1.121,.31,'ink','roll','short','still','pocket','free',
     turn=-.21,hair='espresso',scarf='merlot',pants='denim')
 add((-7.159,65.891,104),1.663,.926,.734,'fawn','mac','beanie','still','reader','reader',
     knit='copper',hair='straw',nod=.417,turn=.04,pants='marl')
 add((-6.376,73.182,177),1.622,.94,.227,'harbour','shell','hood',L='tote',R='pocket',
     turn=.137,nod=.245,bag='linen',pants='ink',hair='brown',skin='peach')
 add((-5.069,71.155,-9),1.792,1.048,.803,'slate','padded','beanie','walking','free','free',
     knit='rust',pack='tobacco',boot='black',pants='denim',nod=.254,turn=.273)
 # Two patrons, with the complete pair of bent steel chairs already in station.
 add(chair(0,-1),1.651,.94,.73,'peat','roll','bob','seated','cup','lap',
     skin='rose',hair='copper',turn=-.117,nod=.054,pants='black')
 add(chair(0,+1),1.81,1.07,.479,'navy','shell','short','seated','lap','cup',
     skin='peach',hair='silver',turn=.203,nod=.156,scarf='marl',stubble=True)
 add((-7.761,83.318,169),1.634,.933,.969,'camel','mac','long',L='tote',R='pocket',
     bag='slate',hair='espresso',turn=.225)
 add((-5.613,82.47,-11),1.817,1.014,.438,'tobacco','shell','short',
     L='collar',pack='ink',turn=.401,pants='denim',scarf='marl',hair='walnut')
 add((-6.423,82.961,2),1.669,.93,.695,'black','padded','bun',R='pocket',L='pocket',
     turn=-.617,hair='straw',pants='faded')
 add((-6.059,91.359,179),1.625,.941,.796,'navy','roll','long',R='umbrella',
     canopy='rosewood',radius=.526,turn=-.184,nod=.211,hair='espresso',pants='ink')
 add((-5.289,93.169,165),1.697,1.113,.245,'scarlet','shell','hood',R='pocket',L='free',
     turn=.489,nod=.19,skin='wheat',pants='marl',tint=1.037)
 add((-7.683,95.163,4),1.851,1.017,.741,'ink','mac','short',R='free',L='luggage',
     case='fir',turn=-.21,skin='umber',hair='espresso',scarf='navy')
 add((-5.71,100.814,-6),1.77,.978,.092,'navy','shell','cap',R='free',L='tote',
     bag='copper',turn=.499,knit='marl',pants='denim',hair='brown')
 add((-6.579,100.573,6),1.726,.964,.562,'chestnut','mac','bob',R='elbow',L='pocket',
     turn=-.485,hair='walnut',scarf='linen',pants='black')
 add((-8.137,103.617,172),1.69,1.063,.364,'black','roll','bun',R='free',L='umbrella',
     canopy='pine',radius=.60,turn=-.08,pants='faded')
 add((-6.889,110.24,12),1.855,1.087,.172,'tobacco','padded','cap',R='luggage',
     case='navy',turn=.221,pants='denim',knit='ink')
 add((-5.324,112.293,178),1.635,.921,.382,'merlot','padded','hood',R='pocket',L='pocket',
     pants='ink',turn=-.104,boot='black')
 # The parapet sits 1.46 m above the footway. A tall traveller looks across the roofs.
 add((-9.478,124.149,90.5),1.864,1.062,.5,'peat','shell','short','rail','rail','rail',
     turn=.073,nod=.291,pack='tobacco',skin='peach',hair='brown',bias=-.506)
 add((-8.501,124.94,118),1.671,.872,.38,'fawn','mac','beanie','still','pocket','pocket',
     knit='navy',turn=.097,scarf='merlot',pants='black')
 add((-6.68,130.42,6),1.719,.96,.651,'slate','roll','bob',R='umbrella',L='tote',
     canopy='black',radius=.633,bag='burnt',turn=-.169,pants='ink')
 add((-6.003,131.279,-19),1.758,1.035,.826,'scarlet','shell','hood',R='free',L='free',
     pants='slate',turn=.309,tint=1.096)
 # To the TravelHub and Market Street junction.
 add((-7.744,154.611,172),1.667,.913,.155,'red','mac','bob',L='tote',R='free',
     bag='linen',hair='brown',turn=.31,pants='marl')
 add((-8.761,157.543,183),1.86,1.119,.342,'navy','roll','cap',R='luggage',L='free',
     case='ink',knit='rust',hair='silver',pants='denim')
 add((-7.734,166.115,3),1.697,.947,.881,'fir','shell','bun',R='pocket',L='umbrella',
     canopy='rosewood',radius=.548,pants='black',hair='espresso')
 # Along the town side of the rail while passengers wait for the next 100.
 add((9.371,124.644,169),1.804,1.042,.139,'ink','padded','hood',
     R='free',L='pocket',pants='marl',skin='honey',hair='espresso')
 add((10.067,125.031,178),1.635,.974,.677,'camel','mac','beanie',
     R='pocket',L='tote',turn=-.429,bag='tobacco',knit='taupe',hair='brown',pants='black')
 # Both sides of the rising curve on Cockburn Street.
 add((-47.31,227.666,82),1.788,1.041,.533,'slate','shell','cap',
     R='free',L='free',turn=.37,pack='ink',hair='walnut',skin='rose',scarf='merlot',nod=.196)
 add((-47.99,226.971,82),1.638,.905,.824,'burnt','roll','bob',
     L='collar',R='pocket',turn=-.357,hair='copper',pants='denim')
 add((-68.3,240.232,-103),1.751,.977,.201,'navy','mac','bun',R='umbrella',L='tote',
     canopy='pine',bag='camel',radius=.57,turn=.164,hair='brown',pants='black')
 add((-70.26,240.586,79),1.829,1.045,.942,'peat','padded','beanie',
     R='pocket',L='pocket',knit='rust',hair='silver',pants='faded')
 if upper:
  from highcast import join
  join(add)
  return cast[32:]
 return cast
