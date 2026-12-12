"""Optional western extension for the open 01 scene. First run python src/mound.py."""
from pathlib import Path
import json,pickle
import bpy,numpy as np
root=Path(__file__).resolve().parents[1]/'cache'
def add(sc):
 name='West   /   Across the East Gardens'
 if name in sc.collection.children:return sc.collection.children[name]
 c=bpy.data.collections.new(name)
 sc.collection.children.link(c)
 c['Sources']='© OpenStreetMap contributors (ODbL) · Scottish Public Sector LiDAR NT27SE (OGL v3.0)'
 c['Use']='Simplified, distant west sight lines for the view from Waverley Bridge. The eaves and tower crowns are estimates.'
 mm={m.name:m for m in bpy.data.materials}
 def material(key):
  if key=='turf':label='Gardens  /  Soft turf · winter wear'
  elif key=='gravel':label='Gardens  /  Oil-bound gravel · shower'
  elif key=='brick':label='Sandstone  /  Smoke'
  elif key in ('ashlar','courses','whinstone','slate'):label='Masonry  /  '+key.title()
  elif key in ('glazing','glass','window'):label='Glass  /  '+key.title()
  elif key=='warmroom':label='Light  /  Warmroom'
  else:label='Sandstone  /  '+key.title()
  if label not in mm:
   print('Garden shade fallback',key,flush=True)
   return mm.get('Sandstone  /  Smoke') or mm.get('Masonry  /  Ashlar')
  return mm[label]
 with (root/'mound.bin').open('rb') as stream:
  while True:
   try:record=pickle.load(stream)
   except EOFError:break
   pts=record['verts'];origin=pts.mean(axis=0,dtype='d').astype('f')
   counts=record['counts'];indices=record['loops'];n=len(counts)
   mesh=bpy.data.meshes.new(record['name'])
   for key in record['slots']:mesh.materials.append(material(key))
   mesh.vertices.add(len(pts));mesh.vertices.foreach_set('co',(pts-origin).ravel())
   mesh.loops.add(len(indices));mesh.loops.foreach_set('vertex_index',indices)
   mesh.polygons.add(n);mesh.polygons.foreach_set('loop_start',np.cumsum(counts,dtype='i')-counts)
   mesh.polygons.foreach_set('material_index',record['indices'])
   mesh.polygons.foreach_set('use_smooth',record['smoothing']if record['smoothing']is not None else np.full(n,record['smooth'],'?'))
   mesh.update(calc_edges=True)
   for key,attr in [('Quarry','tone'),('Patina','age')]:
    if record[attr] is not None:
     a=mesh.attributes.new(key,'FLOAT','FACE')
     a.data.foreach_set('value',record[attr])
   obj=bpy.data.objects.new(record['name'],mesh)
   obj.location=origin;c.objects.link(obj)
   if 'OSM'in record['props']:obj['OSM']=record['props']['OSM']
 grove=bpy.data.collections.new('West   /   Winter canopy')
 c.children.link(grove)
 forms=[ob for ob in sc.objects if ob.type=='MESH' and ob.get('Habit','') in ('lime','ash','sycamore','birch','beech') and ob.get('Height',0)>8 and ob.get('Spread',0)>0 and len(ob.data.polygons)<16000]
 if not forms:
  print('Original winter canopy meshes missing; loading masonry only',flush=True)
  return c
 print('Western garden stock',[(f.name,len(f.data.polygons))for f in forms],flush=True)
 stations=json.loads((root/'grove.json').read_text('utf8'))
 for j,(id,x,y,z,h,span,turn)in enumerate(stations):
  if x>290 and y<0:continue
  sample=forms[(j*31+int(x*33))%len(forms)]
  ob=bpy.data.objects.new('Winter   /   '+id,sample.data);grove.objects.link(ob)
  ob.location=(x,y,z);ob.rotation_euler[2]=turn
  s=span/sample['Spread']
  ob.scale=(s,s,h/sample['Height'])
 print('West   ·   Western horizon',len(c.objects),'meshes and',len(grove.objects),'trees',flush=True)
 return c
if __name__=='__main__':
 sc=next(s for s in bpy.data.scenes if s.get('Print')=='01')
 c=add(sc)
 for obj in c.objects:
  print(obj.name, [mat.name for mat in obj.data.materials],obj.data.validate(),flush=True)
