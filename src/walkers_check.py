"""Optional geometric contact and deformation tests through --extra.

The checker leaves every root in its rest pose without adding keyframes.
For a mid-step test, use a tag containing 'stride' and omit --save. Including
'bake' also inserts throwaway keyframes in this unsaved verification scene.
"""
import walkers_bind as WB
from walkers_pose import skeleton
from mathutils.bvhtree import BVHTree
import json

def inspect_walkers(scene):
 view=bpy.context.view_layer
 roots=sorted([o for o in scene.objects if o.get('Performer')],key=lambda o:o.name)
 assert len(roots)==32
 meshes=[next(ch for ch in o.children if ch.type=='MESH')for o in roots]
 def evaluated(o):
  return o.evaluated_get(bpy.context.evaluated_depsgraph_get())
 def terrain(a):
  co=[a.matrix_world@Vector(v)for v in a.bound_box]
  return [min(v)for v in zip(*co)],[max(v)for v in zip(*co)]
 def link(a,b):
  return all(u<=w and v>=t for u,v,t,w in zip(*a,*b))
 def tree(a):
  m=a.data
  return BVHTree.FromPolygons([a.matrix_world@v.co for v in m.vertices],[p.vertices[:]for p in m.polygons])
 def against():
  view.update();pairs=[]
  for m in meshes:
   o=evaluated(m)
   pairs.append((m.name,terrain(o),tree(o)))
  for m in scene.objects:
   if m.type!='MESH' or m.hide_render:continue
   o=evaluated(m);bounds=terrain(o);tri=None
   for tag,box,t in pairs:
    if m.name==tag:continue
    if not link(box,bounds):continue
    if tri is None:tri=tree(o)
    n=len(t.overlap(tri))
    if n:
     detail=''
     if n>28:
      held=evaluated(bpy.data.objects[tag]);geo=held.data;data={}
      for poly,_ in t.overlap(tri):
       v=geo.vertices[geo.polygons[poly].vertices[0]]
       if not v.groups:continue
       label=held.vertex_groups[max(v.groups,key=lambda g:g.weight).group].name
       data[label]=data.get(label,0)+1
      detail=str(data)
     print('CONTACT',tag,m.name,n,detail,flush=True)
 def deform(u):
  for root in roots:
   phase=root['Phase']+u
   WB.pose(root,phase,advance=True)
  view.update()
  worst=0.
  for root in roots:
   rig=next(ch for ch in root.children if ch.type=='ARMATURE')
   body=json.loads(root['Body'])
   bones=skeleton(body,root['Phase']+u)
   ob=evaluated(rig)
   for name,(parent,p,q)in bones.items():
    pb=ob.pose.bones[name]
    off=(Vector(p)-pb.head).length
    worst=max(worst,off)
   shape=next(ch for ch in root.children if ch.type=='MESH')
   assert all(abs(sum(g.weight for g in v.groups)-1)<1e-4 for v in shape.data.vertices)
  print('SOLVER',u,'max head error (m)',worst,flush=True)
  assert worst<.0001
 against()
 for u in (.3,.67,0.):deform(u)
 if 'stride' in args.tag:
  assert not args.save
  deform(.343)
  against()
 if 'bake' in args.tag:
  assert not args.save
  for tag in ('W01','W05','W12','W14','W15','W16','W20','W29'):
   root=WB.find(tag)
   for step in range(5):
    rig=WB.pose(root,root['Phase']+step*.1715,advance=True,frame=1+step*5)
   assert rig.animation_data and rig.animation_data.action
  scene.frame_set(11)
  view.update()
  print('KEYED',8,'armatures in disposable test',flush=True)
 print('CHECKED',len(roots),'independent roots, no active drivers.',flush=True)
inspect_walkers(sc)
