"""Create an independent root and armature for each pedestrian.

No handler or add-on is registered. The film tool can opt into sampled poses on
specific actors with pose(root, absolute_phase, advance=True, frame=number).
"""
import bpy,json
from math import cos,sin,tau
from mathutils import Matrix,Vector
from walkers_pose import skeleton

def bind():
 groups=sorted([c for c in bpy.data.collections if c.get('WalkerRig')and
          any('Fit'in m for m in c.objects if m.type=='MESH')],key=lambda c:c.name)
 if not groups:return
 view=bpy.context.view_layer
 old=view.objects.active;sel=list(bpy.context.selected_objects)
 for ob in sel:ob.select_set(False)
 todo=[]
 for c in groups:
  tag=c['WalkerRig'];cfg=json.loads(c['Body']);b=skeleton(cfg)
  meshes=[m for m in c.objects if m.type=='MESH'and 'Fit'in m]
  base=bpy.data.objects.new(tag+'  ·  Footfall',None);c.objects.link(base)
  base.empty_display_size=.173;base.empty_display_type='ARROWS'
  base.location=(c['X'],c['Y'],c['Z']);base.rotation_euler.z=c['Heading']
  base.scale=(c['Size'],)*3
  base['Performer']=tag;base['Body']=c['Body'];base['Rest location']=tuple(base.location)
  base['Staging']=cfg['pose'];base['Phase']=cfg['phase'];base['Cycle metres']=cfg['stride']*cfg['scale']
  data=bpy.data.armatures.new(tag+'  ·  joints')
  rig=bpy.data.objects.new(tag+'  ·  Pose',data);c.objects.link(rig)
  rig.parent=base;rig.display_type='WIRE';data.display_type='STICK'
  rig.show_in_front=False
  todo.append((base,rig,meshes,b))
 # All the armatures are edited in one operation to avoid reevaluating a
 # large city file for every actor or disturbing its previous selection.
 view.update()
 for base,rig,meshes,b in todo:rig.select_set(True)
 view.objects.active=todo[0][1]
 bpy.ops.object.mode_set(mode='EDIT')
 try:
  for base,rig,meshes,b in todo:
   bones=rig.data.edit_bones
   for name,(parent,p,q)in b.items():
    bone=bones.new(name);bone.head=p;bone.tail=q;bone.use_connect=False
    if parent:bone.parent=bones[parent]
 finally:
  bpy.ops.object.mode_set(mode='OBJECT')
 for base,rig,meshes,b in todo:
  rig.select_set(False)
  assert len(rig.data.bones)==len(b)
  for ob in meshes:
   ob.parent=base
   vg={name:ob.vertex_groups.new(name=name)for name in b}
   fit=json.loads(ob['Fit'])
   for i,j,main,sec,w in fit:
    inds=list(range(i,j))
    vg[main].add(inds,1.-w,'REPLACE')
    if sec:vg[sec].add(inds,w,'REPLACE')
   del ob['Fit']
   arm=ob.modifiers.new('Rainwear and accessories','ARMATURE')
   arm.object=rig;arm.use_deform_preserve_volume=True
 for ob in sel:ob.select_set(True)
 view.objects.active=old
 print('WALKERS',len(todo),'armatures',sum(len(v[-1])for v in todo),'bones',flush=True)

def find(tag):
 return next(ob for ob in bpy.data.objects if ob.get('Performer')==tag)
def pose(root,phase,advance=False,frame=None):
 """Sample one phase in the local actor frame. A cycle has two footfalls.

 Set advance for a short walk along the initial pavement tangent. When frame
 is omitted no animation channels are created. Idle poses breathe subtly.
 """
 if isinstance(root,str):root=find(root)
 rig=next(o for o in root.children if o.type=='ARMATURE')
 cfg=json.loads(root['Body']);target=skeleton(cfg,phase)
 rest=rig.data.bones;posed=rig.pose.bones
 directions={}
 for name,(parent,p,q)in target.items():
  bone=rest[name];p=Vector(p);q=Vector(q)
  d=bone.tail_local-bone.head_local
  delta=d.rotation_difference(q-p)
  if name=='head':
   yawdelta=.054*(sin(tau*phase)-sin(tau*cfg['phase']))
   if cfg['pose']=='walking':yawdelta=-.05*(cos(tau*phase)-cos(tau*cfg['phase']))
   from mathutils import Quaternion
   delta=Quaternion((q-p).normalized(),yawdelta)@delta
  dest=delta.to_matrix().to_4x4()@bone.matrix_local
  dest.translation=p;directions[name]=dest
  basis=bone.matrix_local.inverted()
  if parent:basis=basis@rest[parent].matrix_local@directions[parent].inverted()
  pb=posed[name];v,rot,_=(basis@dest).decompose()
  if rot.dot(pb.rotation_quaternion)<0:rot.negate()
  pb.rotation_mode='QUATERNION';pb.rotation_quaternion=rot;pb.location=v
  if frame is not None:
   pb.keyframe_insert(data_path='location',frame=frame,group=name)
   pb.keyframe_insert(data_path='rotation_quaternion',frame=frame,group=name)
 if advance and cfg['pose']=='walking':
  d=(phase-cfg['phase'])*cfg['stride']*root.scale.y
  root.location=Vector(root['Rest location'])+Vector((-sin(root.rotation_euler.z),cos(root.rotation_euler.z),cfg['sy']))*d
  if frame is not None:root.keyframe_insert(data_path='location',frame=frame,group='Stepping')
 return rig
