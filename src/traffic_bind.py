"""Blender-only binding. Each vehicle's cache is in its own local metre system.
The parent carries yaw, longitudinal grade and camber. All children stay editable.
"""
import bpy
from mathutils import Matrix
def bind(collections):
 roots=[]
 lacquers={m.get('FleetFinish'):m for m in bpy.data.materials if m.get('FleetFinish')}
 panels={'currant','onyx','bordeaux','silver','porcelain'}
 for key,group in collections.items():
  if not group.get('TrafficRig'):continue
  existing=next((o for o in group.objects if o.get('RoadPivot')),None)
  if existing:
   roots.append(existing)
   continue
  components=list(group.all_objects)
  coat=group.get('VehicleFinish')
  # A deterministic offset per vehicle keeps water beads fixed to each rig,
  # including when its mesh data are linked to a differently painted cab.
  wet_seed=sum((i+1)*ord(c)for i,c in enumerate(group.name))%347*.0293
  if lacquers and coat in panels and coat not in lacquers:
   from traffic_finish import paint
   lacquers[coat]=paint(coat)
  root=bpy.data.objects.new('Axle  ·  '+group.name,None)
  group.objects.link(root)
  root.empty_display_type='ARROWS';root.empty_display_size=.48
  root.rotation_mode='XYZ'
  root.location=[group[k]for k in ('X','Y','Z')]
  root.rotation_euler=[group[k]for k in ('Pitch','Roll','Heading')]
  root['RoadPivot']=True
  for k in ('TrafficRig','Wheelbase','WheelRadius','RearTrack','FrontTrack','Front','Rear','Width','Heading','Pitch','Roll','Motion','Direction'):root[k]=group[k]
  if coat:root['VehicleFinish']=coat
  for ob in components:
   if ob.parent is not None:continue
   ob.parent=root;ob.matrix_parent_inverse=Matrix.Identity(4)
   if ob.type=='MESH':
    ob['Road mist']=wet_seed
    ob['Axle span']=group['Wheelbase']
   if ob.type=='MESH' and coat in panels and coat in lacquers:
    # Object material overrides keep different paint colours on a single
    # reusable coachwork mesh. The second cab never recolours the first.
    for slot in ob.material_slots:
     if slot.material and slot.material.get('FleetFinish')in panels:
      slot.link='OBJECT';slot.material=lacquers[coat]
   if ob.name.startswith('Wheel '):
    ob['RollingRadius']=group['WheelRadius']
    ob['SpinAxis']='local X';ob['Axle']='rear'if abs(ob.location.y)<.08 else'front'
    ob['SpinSign']=-1 if ob.location.x>0 else 1
    ob['SpringTravel']=ob.location.z-group['WheelRadius']
   if ob.type=='LIGHT':
    ob.data.specular_factor=.76
  roots.append(root)
 return roots
