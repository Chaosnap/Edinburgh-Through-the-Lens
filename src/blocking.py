"""Compute paths on the original street mesh. Ordinary Python, before invoking Blender.
Heading, wheel travel, front steer and suspension in the vehicle's axle frame.
"""
from math import *
from dataclasses import replace
from traffic import layout
from pathlib import Path
from itinerary import takes
from scipy.interpolate import CubicSpline, PchipInterpolator
from earthworks import forecourt,walk
from shapely.geometry import Polygon, Point
from walkers_layout import people
import numpy as np,json
root=Path(__file__).resolve().parents[1]
def car_paths():
 data={}
 cars={i+1:x for i,x in enumerate(layout())}
 # Knots of the rear axle path. Keep northbound traffic to the south
 # bridge's west half. Turn before the bus stop and the raised island.
 curves={
 1:[(0,-.04,49.086),(3,-.005,58.781),(5,-.154,66.92),(8,-.697,81.814),(11,-.72,96.95)],
 8:[(0,4.462,35.639),(1.8,5.184,29.697),(4.1,5.183,20.17),(6.,4.776,11.746)],
 9:[(0,-1.574,155.282),(2.,-1.705,161.56),(4.2,-1.438,168.033),(6.1,-1.262,173.482),(7.625,-2.515,177.462),(8.875,-5.264,180.091),(10.24,-9.027,182.124),(11.5,-13.804,183.231)],
 10:[(0,2.769,159.314),(2.,2.619,152.796),(5,2.464,141.614),(7.1,1.974,134.403),(9.57,1.269,126.371),(11.5,1.024,120.143)],
 11:[(0,2.844,184.113),(1.,5.779,184.892),(2.4,10.016,185.494),(3.62,13.913,186.187),(5.06,18.673,187.44),(7.96,28.893,191.026),(11.5,40.637,193.075)]
 }
 rects={i:[]for i in cars}
 for i,c in cars.items():
  if i in curves:
   points=np.asarray(curves[i]);t=points[:,0]
   controls=CubicSpline(t,points[:,1:],bc_type='natural')
  acc=0.;last=None
  for f in range(-1,280,2):
   sec=(f-1)/24
   if i in curves:
    if sec>t[-1]+.06:continue
    x,y=controls(sec)
    dx,dy=controls(sec,1)
    yaw=atan2(-dx,dy)
    while yaw-c.heading>pi:yaw-=tau
    while yaw-c.heading<-pi:yaw+=tau
    sx,sy=controls(sec,2)
    k=(dx*sy-dy*sx)/max(.0001,hypot(dx,dy)**3)
    steer=atan(k*c.model.wheelbase)
    if not last:acc=-hypot(dx,dy)*2/24
    else:acc+=dist(last,(x,y))
    last=(x,y)
    a=replace(c,x=x,y=y,heading=yaw)
    z,pitch,roll=a.pose
    track={}
    for rear in (True,False):
     for side in (-1,1):
      xx=side*.5*(a.model.track if rear else a.model.fronttrack)
      track['r'if rear else 'f',side]=a.suspension(xx,0. if rear else a.model.wheelbase)
    data.setdefault(i,[]).append((f,x,y,z,pitch,roll,yaw,acc,steer,*track.values()))
   else:x,y,yaw=c.x,c.y,c.heading
   u,v=cos(yaw),sin(yaw);w=c.model.width/2
   poly=Polygon([(x+u*a-v*b,y+v*a+u*b)for a,b in [(-w,-c.model.rear),(w,-c.model.rear),(w,c.model.nose),(-w,c.model.nose)]])
   rects[i].append(poly)
 for i in sorted(curves):
  gaps=[(a.distance(b),j,f*2-1)for j in rects if i!=j for f,(a,b)in enumerate(zip(rects[i],rects[j]))]
  hr=[(a.difference(forecourt).area,f*2-1)for f,a in enumerate(rects[i])]
  mn=min(gaps);worst=max(hr)
  print('CAR',i,'minimum clearance',round(mn[0],3),'to',mn[1],'frame',mn[2],'offroad footprint',round(worst[0],4),'at',worst[1],flush=True)
  for key in 'ABC':
   shot=takes[key]
   gap=min((e.distance(Point(shot.view((f*2-1-shot.first)/(shot.frames-1))[0][:2])),f*2-1)for f,e in enumerate(rects[i])if shot.first<=f*2-1<=shot.last)if len(rects[i])*2>shot.first+1 else (100,0)
   if gap[0]<2:print('  CAMERA',key,gap)
 return data
def cast():
 all_people=people()+people(True)
 results={}
 for x,y,z,a,cfg in all_people:
  i=cfg['key']
  if i<=28:
   start,end=0,(186 if i in (19,20,21,22,23,24,25,27,28) else (269 if i==26 else 128))
  elif i<=32:start,end=388,485
  elif i==33:start,end=829,933
  else:start,end=705,840
  rate=.748+.153*(.5+.5*sin(i*136.687))
  rate={5:.811,6:.789,12:.81,13:.749,14:.779,17:.721,18:.84,22:.891,23:.821,24:.73,25:.754,27:.78,28:.827,29:.829,30:.867,31:.849,32:.812,33:.778,34:.782,35:.849,36:.901,38:.815,39:.771}.get(i,rate)
  if cfg['pose']!='walking':rate=.27
  turn={5:-.112,9:.721,10:-.042,11:.641,12:-.029,13:-.044,14:-.13,16:-.034,17:-.185,19:.037,23:.316,24:-.106,25:-.089,26:-.112,29:.033,30:.021,38:-.175,39:-.164}.get(i,0.)
  step=cfg['stride']*cfg['scale']
  def pose(f):
   t=(f-start)/24;T=(end-start)/24
   phase=cfg['phase']+t*rate
   if cfg['pose']!='walking':return phase,x,y,z,a
   length=step*rate*t
   yaw=a+turn*t/T
   if abs(turn)<.001:
    u=x-sin(a)*length;v=y+cos(a)*length
   else:
    r=step*rate*T/turn
    u=x+r*(cos(yaw)-cos(a));v=y+r*(sin(yaw)-sin(a))
   h=walk(u,v)if i!=33 else z+length*cfg['sy']
   return phase,u,v,h,yaw
  results[i]=[(f,*pose(f))for f in range(start,end+1,3)]
 for i,r in results.items():
  if i==33:continue
  for j,r2 in results.items():
   if j<=i or j==33 or r[0][0]!=r2[0][0]:continue
   gap,t=min((hypot(xx[2]-yy[2],xx[3]-yy[3]),xx[0])for xx,yy in zip(r,r2))
   if gap<.711:print('CROWD',i,j,'frame',t,'gap',round(gap,4))
  if i<29 and i not in [7,8] and any(forecourt.contains(Point(u,v))for f,p,u,v,h,a in r):print('ROAD WALK',i)
 return results
def main():
 data={'cars':car_paths(),'walkers':cast()}
 (root/'cache'/'staging.json').write_text(json.dumps(data,default=float),'utf8')
if __name__=='__main__':main()
