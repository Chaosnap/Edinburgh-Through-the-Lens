"""Bake cameras, axle & kerb contact, flags and the small supporting cast.
The finished Blender timeline plays without an external script or Python callbacks.
"""
from pathlib import Path
from math import *
import bpy, json, mathutils, time
import lens,folio
from itinerary import takes,sequence
from walkers_bind import pose
import flagwave
base=Path(__file__).resolve().parents[1]
def camera(sc,group,key,shot):
 ca=bpy.data.cameras.new('Reel '+key+'  ·  '+shot.name)
 ob=bpy.data.objects.new(ca.name,ca);group('00 / Cameras / The Flowers of Edinburgh').objects.link(ob)
 ca.lens=shot.mm;ca.shift_y=shot.gate;ca.sensor_fit='HORIZONTAL';ca.sensor_width=36.;ca.clip_end=2800;ca.clip_start=.075
 ca.passepartout_alpha=1.;ca.display_size=.617
 ob['Take']=key;ob['First']=shot.first;ob['Last']=shot.last;ob['Exposure trim']=shot.trim
 folio.optics(ob,shot.focus[0],shot.stop)
 ob.rotation_mode='QUATERNION';last=None
 # Let the cubic settle before the precision dolly moves. Preserve the
 # existing gate and handles on F–J for the frames already photographed.
 pad=2 if key in 'FGHIJ' else 12
 for i in range(shot.first-pad,shot.last+pad+2,2):
  p,q,mm,shift,focus=shot.view((i-shot.first)/(shot.frames-1))
  ob.location=p
  quat=(mathutils.Vector(q)-mathutils.Vector(p)).to_track_quat('-Z','Y')
  if last is not None and quat.dot(last)<0:quat.negate()
  ob.rotation_quaternion=quat
  last=quat
  ob.keyframe_insert(data_path='location',frame=i,group='Track')
  ob.keyframe_insert(data_path='rotation_quaternion',frame=i,group='Head')
  ca.dof.focus_distance=focus
  ca.dof.keyframe_insert(data_path='focus_distance',frame=i,group='Focus pull')
 return ob
def staging(sc,keys):
 paths=json.loads((base/'cache'/'staging.json').read_text('utf8'))
 # Key each moving vehicle only for the duration of the establishing sequence.
 start=time.monotonic()
 actors,cars={},{}
 for obj in sc.objects:
  if obj.get('Performer'):actors[int(obj['Performer'][1:])]=obj
  if obj.get('RoadPivot'):cars[int(obj.name.split('·')[1].strip()[:2])]=obj
 if set('ABC').intersection(keys):
  for i,body in cars.items():
   if str(i)not in paths['cars']:continue
   wheels=[w for w in body.children if w.get('RollingRadius')]
   assert len(wheels)==4,(i,len(wheels))
   for f,x,y,z,p,r,yaw,d,turn,rl,rr,fl,fr in paths['cars'][str(i)]:
    body.location=(x,y,z);body.rotation_euler=(p,r,yaw)
    body.keyframe_insert(data_path='location',frame=f,group='Bearing')
    body.keyframe_insert(data_path='rotation_euler',frame=f,group='Bearing')
    for wheel in wheels:
     front=wheel['Axle']=='front'
     pos=wheel.location.x>0
     wheel.location.z=wheel['RollingRadius']+((fr if pos else fl) if front else (rr if pos else rl))
     wheel.rotation_euler.x=wheel['SpinSign']*d/wheel['RollingRadius']
     wheel.keyframe_insert(data_path='location',index=2,frame=f,group='Road crown')
     wheel.keyframe_insert(data_path='rotation_euler',index=0,frame=f,group='Wheel travel')
     if front:
      wheel.rotation_euler.z=(0 if pos else pi)+turn
      wheel.keyframe_insert(data_path='rotation_euler',index=2,frame=f,group='Steering')
 print('RUNNING GEAR',len(cars),round(time.monotonic()-start,2),flush=True)
 for i,actor in actors.items():
  stages='ABC' if i<=28 else ('F' if i<=32 else ('M' if i==33 else 'KL'))
  if not set(stages).intersection(keys):continue
  for frame,phase,x,y,z,a in paths['walkers'][str(i)]:
   pose(actor,phase,False,frame)
   if actor['Staging']!='walking':continue
   actor.location=(x,y,z);actor.rotation_euler.z=a
   actor.keyframe_insert(data_path='location',frame=frame,group='Path')
   actor.keyframe_insert(data_path='rotation_euler',index=2,frame=frame,group='Path')
 print('CHOREOGRAPHY',len(actors),round(time.monotonic()-start,2),flush=True)
 if set('ABCDKL').intersection(keys):flagwave.animate(1,1000)
 print('WIND',round(time.monotonic()-start,2),flush=True)
def shoot(sc,group,keys,markers=False):
 sc.frame_start=1;sc.frame_end=max(takes[k].last for k in keys)
 sc.render.fps=24;sc.render.fps_base=1.
 sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100
 lenses={}
 for key,o in sequence(keys):
  ob=camera(sc,group,key,o);lenses[key]=ob
  if markers:
   m=sc.timeline_markers.new(key+'   /   '+o.name,frame=o.first);m.camera=ob
   sc.view_settings.exposure=.704+o.trim
   for frame in [o.first,o.last]:
    sc.view_settings.keyframe_insert(data_path='exposure',frame=frame,group='Print density')
 staging(sc,keys)
 sc.frame_set(takes[keys[0]].first);sc.camera=lenses[keys[0]]
 return lenses
