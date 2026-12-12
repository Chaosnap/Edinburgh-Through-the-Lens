"""Blender-side audit for standalone study renders via --extra."""
from collections import Counter
from mathutils import Vector
def movement(roots):
 # Transform all thirteen independently, with no keyframes, then restore
 # before the cameras are evaluated and the optional study file is written.
 initial={r:(r.location.copy(),r.rotation_euler.copy())for r in roots}
 rig={r:[(o,o.matrix_basis.copy())for o in r.children]for r in roots}
 wheels={o:o.rotation_euler.copy()for r in roots for o in r.children if o.get('RollingRadius')}
 residual=0.
 try:
  for i,r in enumerate(roots):
   r.location+=Vector((.31+i*.011,.841,.024))
   r.rotation_euler.z+=.053+i*.037
  for o in wheels:o.rotation_euler.x+=o['SpinSign']*.84/o['RollingRadius']
  bpy.context.view_layer.update()
  for r,parts in rig.items():
   pose=r.matrix_world
   for ob,local in parts:
    expected=pose@local
    residual=max(residual,(expected.translation-ob.matrix_world.translation).length)
    if ob in wheels:
     axis=pose.to_3x3().transposed()@(ob.matrix_world.to_3x3()@Vector((ob['SpinSign'],0,0)))
     assert (axis-Vector((-1.,0.,0.))).length<.0001,(ob.name,axis)
     assert abs(ob['SpringTravel'])<.027
    else:
     residual=max(residual,max(abs(expected[i][j]-ob.matrix_world[i][j])for i in range(3)for j in range(3)))
  assert residual<.0001,residual
 finally:
  for ob,rot in wheels.items():ob.rotation_euler=rot
  for r,(p,a)in initial.items():r.location=p;r.rotation_euler=a
  bpy.context.view_layer.update()
 print('Motion audit',len(roots),'roots',len(wheels),'wheel pivots. Residual',residual,'Restored every transform.')
def validate():
 bpy.context.view_layer.update()
 roots=[o for o in sc.objects if o.get('RoadPivot')]
 assert len(roots)==13,('expected all traffic rigs',len(roots))
 cars={o['TrafficRig']for o in roots}
 print('Fleet classes',sorted(cars))
 by_kind=Counter();paint={'onyx','currant','silver','porcelain','bordeaux'}
 for ob in roots:
  links=ob.children
  wheels=[o for o in links if o.get('RollingRadius')]
  assert len(wheels)==(6 if ob['TrafficRig']in ('Airlink','Majestic')else 4)
  wanted=ob['VehicleFinish']
  found=set()
  for part in links:
   by_kind[part.type]+=1
   assert max(abs(x)for x in part.location)<12,(ob.name,part.name,part.location)
   if part.type=='MESH':
    for slot in part.material_slots:
     if slot.material is None:continue
     colour=slot.material.get('FleetFinish')
     if colour in paint:found.add(colour)
  if wanted in paint:assert found=={wanted},(wanted,found,ob.name)
  tops=[tuple(round(k,4)for k in o.matrix_world.translation)for o in wheels]
  print(f'OK {ob.name}: {len(links)} parts · {len(wheels)} wheels · paint {wanted}',tops)
 movement(roots)
 print('LOCAL RIG SUMMARY',dict(by_kind))
validate()
# A local vehicle study intentionally leaves the city façades to the assembled
# project. Open this study beside the Airlink where all contact details are visible.
if args.save.startswith('studies/traffic') and 'airwheel' in cams:
 lens.select(sc,cams['airwheel'])
 sc['Study']='Waverley Bridge. Vehicle and road contact tests. Full city in the assembled district.'
