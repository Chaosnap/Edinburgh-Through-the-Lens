"""Edges of the surveyed ground. A continuous approach to the distant tower.

The street mesh ends at x=230 and the secondary terrain at x=249. Clip new
aprons to their actual boundaries. The distant ridge rises against measured
DTM values instead of following the edge-clamped walking surface.
"""
from uppermile_fabric import *
from earthworks import pavement,run,paving,unify

def high(x,y):
 # The film-grade saddle is slightly lower than the DTM on upper Lawnmarket.
 # Ease back onto the DTM before the narrow road passes the clock tower.
 t=max(0.,min(1.,(x-229.59)/31.2))
 if not t:return grade(x,y)+.139
 g=grade(x,y)+.139
 target=91.586+.105*(min(x,260.)-230.)
 if x>260:target+=.0549*(x-260.)+.000074*min(74,x-260.)**2
 target-=max(0.,y-337.)*.038
 return max(g,min(target+.251,g+.151)*(1-t)+target*t) if x<263.7 else target
def carriage(x,y):return high(x,y)-.136*max(0.,min(1.,(x-260.)/5.))
def kerb(m,a,b,width=.245):
 line=LineString([a,b]);n=max(1,round(line.length/1.283))
 for j in range(n):
  p=line.interpolate((j+.005)/n,normalized=True).coords[0]
  q=line.interpolate((j+.997)/n,normalized=True).coords[0]
  f=m.wall(p,q)
  shape=[f.at(u,d)for u,d in [(0,0),(f.L,0),(f.L,-width),(0,-width)]]
  rings=[[(x,y,grade(x,y)+c)for x,y in shape]for c in [-.159,.136]]
  m.shell(rings,'kerb',.872+.065*cos(j),.192)

def here(out,root):
 path=out.group(root+' / 07   Thresholds','Supporting terrain where the shared terrain stops. Raised tables, cast keys and a rising road under the two towers.')
 with out.begin(path,'Bank and St Giles streets  ·  footways and crossing tables')as m:
  # Only the side-street mouths enter the view. Pitch a raised stone table
  # above the shared continuous subbase so there is no exposed road cut.
  cabs=[(76.153,317.923,3.114,-.0565),(123.886,318.795,4.261,.0492)]
  active=[]
  for x,y,w,ang in cabs:
   axis=LineString([(x-ang*(i-y),i)for i in ([274.,319.]if x<80 else [280.,359.])])
   g=axis.buffer(w,cap_style=2)
   active.append(g)
   # Highway threshold bows slightly at the corner rather than overlapping
   # the bedding with two coincident surfaces.
   paving(m,g,lambda x,y:grade(x,y)+.164,'tar',.976,.162,'kerb',.317,t=.742)
   for side in [-1,1]:
    if side==1 and x<80:continue
    for s in [-1,1]:
     d=w*s
     pts=[(x+d-ang*k,y+k)for k in [side*5.388,side*24.6]]
     kerb(m,*pts)
   for s in [-1,1]:
    a=x+w*s;edge=a+s*1.621
    half=3.896 if x<80 else 3.969
    strip=box(min(a,edge),y-half,max(a,edge),y+half)
    paving(m,strip,lambda u,v:grade(u,v)+.16*(1-abs(u-a)/1.621),'setts',.714,.152,'kerb',.311,t=.939)
  apron=unify(box(56.817,277.21,115.4,307.6),box(79.43,255.56,128.16,308.6),box(111.738,280.04,148.,350.34),box(107.261,330.6,135.05,362.54),box(131.,289.32,223.141,346.113))
  fill=apron.difference(unify(run,pavement,*active))
  paving(m,fill,lambda x,y:grade(x,y)+.098,'flags',1.863,.162,'kerb',1.427,t=.904)
  # The junctions interrupt the stone curb.
  for a,b in [((71.052,313.338),(72.896,313.527)),((79.565,313.938),(119.461,314.695)),((128.476,314.841),(184.9,315.507)),((184.9,315.507),(214.971,322.315)),((119.406,322.796),(71.05,321.546)),((184.5,323.54),(128.682,322.908))]:
   kerb(m,a,b)
 with out.begin(path,'Support under Castlehill   ·   shallow transverse fall')as m:
  strip=LineString([(228.8,329.41),(237.137,331.255),(241.359,331.486),(246.76,329.749),(255.474,328.242),(261.638,328.493),(275.344,330.262),(292.881,331.804),(303.829,332.42),(319.138,331.078),(328.277,329.957),(344.704,327.519),(365.429,324.408),(367.545,324.233)])
  taper=strip.buffer(3.224,cap_style=2,quad_segs=4).intersection(box(230.,305.,367.711,350.))
  # Keep the original ground cut flush at every boundary. Under the outer
  # roofs the new formation drops to a common rock footing.
  mass=Polygon([(223.141,299.),(287.,304.91),(321.415,310.682),(328.602,312.76),(364.66,308.808),(367.913,316.982),(367.984,344.446),(329.6,349.711),(311.938,366.14),(261.5,365.597),(244.11,346.667),(223.142,346.096)])
  carve=unify(run,pavement.intersection(box(0.,0.,230.,410.)))
  fill=mass.difference(unify(carve,taper))
  paving(m,fill,high,'flags',2.327,.114,'kerb',4.672,t=.857)
  paving(m,taper,carriage,'setts',1.349,.132,'kerb',2.269,t=.963)
