"""Continuous urban surface with separate deck, station cut and pavements."""
from craft import *
from geography import sample,spot,ds,dt,buildings,select
from streets import *
import triangle
from shapely import set_precision,make_valid
from shapely.ops import unary_union
from scipy.spatial import cKDTree
def unify(*p):return unary_union(p).buffer(0)
def square(g,t=.004):return set_precision(g.buffer(0),t)
def clean(g,t=.006):
 return square(g.simplify(t),.001)
def paving(m,shape,fn,ma,step=1.0,w=None,side=None,depth=.15,tex=None,t=1):
 # Constrained triangulation of the surface, with all cut edges retained
 for poly in polylist(clean(shape)):
  if poly.area<.0001:continue
  v=[];e=[];holes=[]
  for i,ring in enumerate([poly.exterior,*poly.interiors]):
   j=len(v)
   v+=list(ring.segmentize(step).coords[:-1])
   e.extend([(u,u+1 if u+1<len(v) else j)for u in range(j,len(v))])
   if i:holes.append(Polygon(ring).representative_point().coords[0])
  spec=dict(vertices=np.array(v),segments=np.array(e))
  if holes:spec['holes']=np.array(holes)
  a=triangle.triangulate(spec,'pYQqa%.6f'%(step*step*.56))
  if 'triangles' not in a:continue
  xy=a['vertices'];z=np.array([fn(x,y) for x,y in xy.tolist()])
  verts=np.column_stack((xy,z)).tolist()
  i=len(m.v);m.v.extend(verts)
  uv=None if tex is None else [tex(*pt) for pt in xy.tolist()]
  for ids in a['triangles'].tolist():
   m.indices((ids[0]+i,ids[1]+i,ids[2]+i),ma,t,w,None if uv is None else [uv[k] for k in ids])
  if side:
   k=len(m.v)
   m.v.extend([(x,y,h-depth)for x,y,h in verts[:len(v)]])
   for u,b in e:m.indices((k+u,k+b,i+b,i+u),side,t,w)
# Waverley kerb lines include the setbacks to the taxi and coach ranks.
deckcurb=[(-37,-5.9,12),(-23,-5.65,11.65),(-13,-5.5,10.1),(4,-4.61,9.6),(12,-3.96,8.78),(25,-3.974,8.62),(50,-3.959,8.45),(62,-3.96,8.33),(65,-3.96,8.33),(66.15,-3.89,7.953),(67.83,-3.696,6.668),(69.7,-3.128,4.88),(71.0,-2.979,4.354),(72,-2.95,4.25),(94,-3.063,4.101),(108.7,-3.15,3.98),(109.65,-3.163,4.314),(111.85,-3.19,6.07),(113,-3.20,6.45),(130,-3.384,6.312),(145,-3.51,6.19),(152,-3.685,6.108),(161,-3.74,6.02),(168,-3.66,6.48),(173,-3.65,7.78),(179,-6.5,11.2),(183,-8.55,12.06)]
def kerb(y,s=0):return float(np.interp(y,*np.asarray(deckcurb).T[[0,1+s]]))
asphalt=Polygon([(l,y) for y,l,r in deckcurb]+[(r,y) for y,l,r in deckcurb[::-1]])
cobbles=cock.buffer(3.85,resolution=4,cap_style=2).intersection(box(-245,190.6,18,313))
marketway=market.buffer(4.76,resolution=8)
princesway=princes.buffer(8.37)
roundabout=Point(2.5,181.13).buffer(7.84)
forecourt=unify(asphalt,marketway,cobbles,roundabout,princesway)
way=clean(forecourt.buffer(3.2,quad_segs=8).buffer(-3.2,quad_segs=8),.023)
highway=mile.buffer(4.05,resolution=4)
way=unify(way,highway)
run=way.intersection(box(-292,-90,230,425))
up=run.intersection(box(-196,190.65,5.48,312.75)).intersection(cock.buffer(5.7)).difference(marketway)
setts=unify(up,run.intersection(box(-282,307,225,336)))
stone_high=box(-254,302,176,366)
main=run.difference(setts)
waverley=Polygon([(-10.38,-27),(-9.41,7),(-9.57,31),(-9.787,59.15),(-9.972,83),(-10.219,118.6),(-10.554,157.13),(-10.92,174),(13.1,174),(12.024,157.02),(11.898,153.68),(12.514,51.2),(12.807,30),(13.554,-27)])
# Returns against the cast iron fences are paved up to the rail, not buried under grass.
north_return=Polygon([(10.,-25.),(27.8,-24.992),(31.454,-19.603),(29.71,-18.963),(27.011,-17.71),(25.317,-16.706),(23.694,-15.7),(21.26,-13.515),(18.7,-10.81),(16.328,-7.446),(15.426,-4.809),(14.649,-2.229),(13.868,.735),(13.325,4.481),(12.786,30.3),(10,30.3)])
south_return=Polygon([(11.41,154.09),(11.996,154.08),(11.933,158.637),(12.143,163.57),(12.585,166.285),(13.537,168.232),(14.362,169.999),(15.52,171.92),(16.183,172.962),(17.463,174.537),(18.798,175.942),(20.152,177.349),(22.868,179.07),(25.09,180.26),(26.556,185.),(10.374,183.126)])
waverley=unify(waverley,north_return,south_return)
tarmac_margin=unify(waverley,market.buffer(10.8),cock.buffer(10.25),mile.buffer(14),princes.buffer(14),box(-21,158,16,198),box(-71,297,105,371))
from flights import cutouts
stairs=unify(warr.buffer(3.25),flesh.buffer(2.10),adv.buffer(2.10),box(-10.5,266,15,295),box(-21,279,-9,296),box(11.8,271,15,307),box(28,222,36,243),box(24,277,32,291),box(-156,291,-142,308))
walkway=unify(tarmac_margin.difference(run),stairs.difference(run))
stairs=unify(stairs,news.buffer(2.521),box(44.194,238.811,50.4,241.88),box(26.348,227.44,44.918,244.03),box(31.02,243.985,46.276,257.98),box(14.023,273.134,30.88,296.012))
walkway=unify(walkway,stairs.difference(run))
walkway=unify(walkway,byre.buffer(2.007),box(37.045,255.879,47.854,262.731))
cut=cutouts()
walkway=unify(walkway,box(-65.2,232,-11.14,243.11).difference(run),box(-26,226,-11.136,235.572).difference(run),box(-57.1,264.1,-26.37,305.556))
walkway=unify(walkway,box(-69.28,241.12,-63.507,259.917).difference(run))
# The rail cutting and park land have separate, coincident boundaries.
from geography import ways
railway=Polygon(ways[529035076][0]).buffer(0)
gardens=Polygon(ways[5585005][0]).buffer(0).difference(railway)
scott=box(59,-21.7,93.5,6.6)
walkway=unify(walkway,scott,box(-76,332,93,375))
from plinth import excavation
from station_bounds import steps_cut
from terrace_bounds import terrace_cut
pavement=clean(walkway.difference(unify(cut,excavation,steps_cut,terrace_cut)),.004)
ground_cut=unify(excavation,steps_cut,terrace_cut,railway.intersection(box(11.95,26,214,157)).buffer(-.133))
park_surface=gardens.difference(pavement.buffer(-.118)).difference(run)
# Footway height above road at the four marked crossings and the two arms
# of the Princes Street junction. Receding wings allow wheels to roll up.
def ease(v):v=max(0.,min(1.,v));return v*v*(3-2*v)
def ramp(x,y,dock=True):
 if dock and 19.2<y<31.5 and -7.343<x<-3.36:
  # Lowered granite on the old service dock, with a smooth transition.
  toe=-3.961-(y-12)*.001
  return .109*ease((4.158-abs(y-25.598))/1.192)*ease((x-toe+2.881)/2.574)
 if 165<y<175 and -7.9<x<11.6:
  a=abs(y-170.052+.1057*(x-1.505));b=(-x-3.66 if x<1 else x-6.74)
  return .118*ease((2.618-a)/1.037)*ease((2.374-b)/2.112)
 if -19.5<y<-9.7 and -10.<x<15:
  a=abs(y+14.39-.012*(x-2.13));b=(-x-5.489 if x<1 else x-10.212)
  return .119*ease((2.851-a)/1.011)*ease((2.429-b)/2.047)
 if -47<y<-23 and -13.93<x<-5.44:
  a,b=(-9.85,-27.11) if y>-35 else (-9.03,-43.83)
  return .119*ease((2.73-abs(x-a+.036*(y-b)))/.917)*ease((2.387-abs(y-b-.036*(x-a)))/2.116)
 return 0.
def walk(x,y,dock=True):return grade(x,y)+.137-ramp(x,y,dock)
def terrain(m):
 # Coarse secondary terrain is lowered below active streets. Under the tracks use the rail formation.
 def base_z(x,y):
  if -335<=x<12.36 and 29.0<=y<=161.9:return 48.69
  return grade(x,y)-.65
 for x0,x1 in [(-335,-220),(-220,-145),(-145,-65),(-65,0),(0,60),(60,130),(130,249)]:
  for y0,y1 in [(-110,-20),(-20,31),(31,155),(155,186),(186,228),(228,275),(275,318),(318,411),(411,438)]:
   r=box(x0,y0,x1,y1).difference(ground_cut)
   inner=y0 in [155,186,228,275,318] and x1>-220 and x0<60
   paving(m,r,base_z,'ballast' if y0==31 else 'earth' if x0>=60 and -20<=y0<=228 else 'courtyard',2.4 if inner else 4.7)
 # Managed slopes follow local terrain. Only the railway cut is at track level.
 paving(m,park_surface,lambda x,y:grade(x,y)+.064,'earth',1.658,side='earth',depth=1.22)
 # Downward perimeter keeps the distant city above its base from low angles.
 m.xyzbox((-1400,-1400,28),(1400,1400,40),'earth')
def streetfield(out,detail=False):
 path='01 / Street levels'
 with out.begin(path,'Bank, valley and railway formation') as m:terrain(m)
 with out.begin(path,'Tarmac  ·  Princes, Waverley & Market') as m:
  paving(m,main,grade,'tar',.85 if detail else 1.5,side='tar',depth=.8)
 with out.begin(path,'Setts  ·  Cockburn and High Street') as m:
  paving(m,setts,lambda x,y:grade(x,y)-(.017 if detail else 0.),'setts',.643 if detail else 1.42,side='tar',depth=.8)
 with out.begin(path,'Yorkstone walks  ·  plinth and bedding') as m:
  paving(m,pavement,lambda x,y:walk(x,y)-(.029 if detail else 0.),'flags',.692 if detail else 1.2,side='kerb',depth=1.)
 # Individual stones are emitted independently by paving.py, above this bedding.
if __name__=='__main__':
 import sys
 with File('street') as out:streetfield(out,'--detail' in sys.argv)
