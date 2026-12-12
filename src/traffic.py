"""Waverley Bridge traffic in local rigs, historic traffic-era interpretation.
One local collection per vehicle. Layout is a spawn table, never baked into panels.
"""
from craft import *
from bridge_table import driving
from dataclasses import dataclass
from math import atan
from scipy.spatial.transform import Rotation
from traffic_core import Fleet
import traffic_cab,traffic_bus,traffic_van,traffic_saloon

@dataclass(frozen=True)
class Model:
 name:str
 wheelbase:float
 rear:float
 front:float
 width:float
 track:float
 fronttrack:float
 radius:float
 tyre:float
 @property
 def nose(self):return self.wheelbase+self.front
 @property
 def length(self):return self.nose+self.rear
# wheelbase, rear and front overhang, overall width, tracks, rolling radius and tyre width
TAXI=Model('TX4',2.886,.930,.764,1.8,1.482,1.422,.337,.206)
AIR=Model('Airlink',5.392,3.14,2.607,2.55,1.883,2.067,.477,.277)
TOUR=Model('Majestic',5.392,3.14,2.607,2.55,1.883,2.067,.477,.277)
SAL=Model('Saloon',2.793,1.029,.944,1.851,1.58,1.576,.324,.221)
EST=Model('Estate',2.793,1.029,.944,1.851,1.58,1.576,.324,.221)
HATCH=Model('Hatchback',2.588,.746,.847,1.787,1.537,1.532,.313,.201)
VAN=Model('Van',2.934,1.021,1.017,1.993,1.68,1.713,.353,.218)
@dataclass
class Car:
 title:str
 model:Model
 x:float
 y:float
 heading:float
 paint:str
 plate:str
 motion:str='parked'
 def sample(self,u,v):
  c,s=cos(self.heading),sin(self.heading)
  return driving(self.x+u*c-v*s,self.y+u*s+v*c)
 @property
 def pose(self):
  m=self.model
  low=[self.sample(d*m.track*.5,0)for d in [-1,1]]
  high=[self.sample(d*m.fronttrack*.5,m.wheelbase)for d in [-1,1]]
  z=(low[0]+low[1])*.5
  pitch=atan(((high[0]+high[1])*.5-z)/m.wheelbase)
  roll=atan(.5*((low[0]-low[1])/m.track+(high[0]-high[1])/m.fronttrack))
  return z-.0021,pitch,roll
 def suspension(self,x,y):
  # Cross-axle twist on the Market Street crown is visible at the tyre. The
  # body follows the mean attitudes. The final millimetres are at the hub.
  z,pitch,roll=self.pose
  u,v,h=Rotation.from_euler('xyz',[pitch,roll,self.heading]).apply((x,y,0))
  terrain=driving(self.x+u,self.y+v)
  return float(max(-.026,min(.026,(terrain-(z+h)-.0023)/(cos(pitch)*cos(roll)))))
 def group(self,out,path):
  z,pitch,roll=self.pose;m=self.model
  return out.group(path+' / '+self.title,'All parts local. Pivot is the rear axle footprint. Positive Y points ahead, positive X towards the driver side.',
       TrafficRig=m.name,VehicleFinish=self.paint,X=self.x,Y=self.y,Z=z,Pitch=pitch,Roll=roll,Heading=self.heading,
       Wheelbase=m.wheelbase,WheelRadius=m.radius,RearTrack=m.track,FrontTrack=m.fronttrack,
       Front=m.nose,Rear=m.rear,Width=m.width,Motion=self.motion,Direction='metres. +Y forward. Heading radians, CCW about +Z.')
def layout():
 yield Car('01 · Red taxi',TAXI,-.04,49.086,-.004,'currant','SF07 HXE','forward')
 yield Car('02 · Black cab',TAXI,-2.456,24.539,.031,'onyx','SK10 RCE')
 yield Car('03 · Black cab',TAXI,-2.61,31.652,-.011,'onyx','SO12 RHT')
 yield Car('04 · Black cab',TAXI,-2.847,37.321,-.036,'onyx','SG07 KXE')
 yield Car('05 · Accessible taxi',VAN,-2.824,43.764,.016,'onyx','SL16 EYW')
 yield Car('06 · Majestic tour',TOUR,6.25,53.601,-pi+.086,'saffron','SJ16 ZWR')
 yield Car('07 · Airlink 100',AIR,4.931,122.576,-pi+.052,'aqua','SF17 XWU')
 yield Car('08 · Claret saloon',SAL,4.462,35.639,-pi+.186,'bordeaux','SN14 MFA','northbound')
 yield Car('09 · Silver saloon',SAL,-1.574,155.282,.027,'silver','SW15 RYU','forward')
 yield Car('10 · White van',VAN,2.769,159.314,pi-.024,'porcelain','SJ17 WHP','northbound')
 yield Car('11 · Market Street',SAL,2.844,184.113,-1.858,'silver','SY62 GDP','turning')
 yield Car('12 · Cockburn compact',HATCH,-6.665,213.611,-2.602,'silver','SL64 LSK','descending')
 yield Car('13 · Market estate',EST,13.541,188.651,-1.226,'onyx','SO66 XKB')
def build(out):
 path=out.group('10 / Traffic','Road vehicles in metres. Parent by the rear axle footprint. Rights and routes interpreted for the traffic era.')
 fleet=Fleet(out)
 for car in layout():
  if car.model==TAXI:traffic_cab.build(fleet,car,car.group(out,path))
  elif car.model in [AIR,TOUR]:traffic_bus.build(fleet,car,car.group(out,path))
  elif car.model==VAN:traffic_van.build(fleet,car,car.group(out,path))
  elif car.model in [SAL,HATCH,EST]:traffic_saloon.build(fleet,car,car.group(out,path))
if __name__=='__main__':
 with File('traffic')as out:build(out)
