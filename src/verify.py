"""Independent reopen of the two packed camera projects in Blender 5.2 LTS."""
from pathlib import Path
import bpy,os,sys,hashlib,json,math
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'src'))
from itinerary import takes
from folio import shots
data=bpy.data
path=Path(data.filepath)
pilot='pilot'in path.stem
sc=bpy.context.scene
album=len(data.scenes)==14
kind='album'if album else 'timeline'
def digest(path):
 with open(path,'rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def packed(block):
 if getattr(block,'packed_file',None):return True
 if getattr(block,'packed_files',None):return True
 if isinstance(block,bpy.types.VectorFont)and block.filepath=='<builtin>':return True
 return not block.filepath
assets=[item for kindset in [data.images,data.fonts,data.sounds]for item in kindset if getattr(item,'filepath',None)and item.filepath!='<builtin>'and getattr(item,'source','FILE')=='FILE' and getattr(item,'type','IMAGE')not in ['RENDER_RESULT','COMPOSITING']]
for item in assets:
 assert packed(item),item.name
 assert 'reference.png'not in item.filepath.lower()
assert not data.libraries
cars=[o for o in data.objects if o.get('RoadPivot')]
cast=list(data.armatures)
real=[o for o in data.objects if o.type=='MESH']
planes=[o.name for o in real if len(o.data.polygons)==1]
num=sum(len(x.polygons)for x in data.meshes)
details=dict(file=path.relative_to(base).as_posix(),size=path.stat().st_size,SHA256=digest(path),blender=bpy.app.version_string,edition=kind,scenes=len(data.scenes),cameras=len(data.cameras),meshes=len(data.meshes),objects=len(data.objects),polygons_unique=num,materials=len(data.materials),armatures=len(cast),bones=sum(len(a.bones)for a in cast),vehicles=len(cars),packed=len(assets),assets=[u.name for u in assets],actions=len(data.actions),locations=[])
if not pilot:
 assert len(data.meshes)>1398 and num>8200000 and len(cars)==13 and len(cast)>=40
 assert len(assets)>36 and len(data.materials)>650
 assert sc.render.engine=='CYCLES' and sc.unit_settings.system=='METRIC'
print('REOPEN',kind,len(data.objects),num,len(cast),len(cars),len(assets),flush=True)
if album:
 items=json.loads((base/'Edinburgh'/'Manifest.json').read_text('utf8'))
 picks=json.loads((base/'manifests'/'selection.json').read_text('utf8'))
 assert [s['Print'] for s in sorted((s for s in data.scenes if 'Selection' in s),key=lambda s:s['Selection'])]==[p['key'] for p in picks]
 assert all(s.get('Selection')==s.camera.get('Selection') for s in data.scenes)
 assert sc==data.scenes[0]and sc['Print']=='01'
 assert len({v.compositing_node_group.as_pointer() for v in data.scenes})==14
 for v,ref in zip(data.scenes,items):
  tag=v['Print']
  assert ref['key']==tag
  assert v.render.resolution_x==ref['w'] and v.render.resolution_y==ref['h']
  assert v.render.resolution_percentage==100 and v.cycles.samples==ref['spp']
  # Caption values in the viewer are rounded to one decimal place.
  fixed=tag=='01'
  mm=36*4640/1553 if fixed else shots[tag][3]
  focus=112.5 if fixed else shots[tag][6]
  assert ref['mm']==round(mm,1) and ref['focus']==round(focus,1)
  assert abs(v.camera.data.lens-mm)<.001,(tag,v.camera.data.lens,mm)
  assert abs(v.camera.data.dof.focus_distance-focus)<.001,(tag,v.camera.data.dof.focus_distance,focus)
  assert abs(v.camera.data.dof.aperture_fstop-ref['f'])<.002
  assert len(v.objects)==len(sc.objects)
  assert all(n.scene==v for n in v.compositing_node_group.nodes if n.bl_idname=='CompositorNodeRLayers')
  print('PLATE',tag,ref['w'],ref['h'],v.camera.name)
  details['locations'].append(dict(name=v.name,camera=v.camera.name,at=list(v.camera.location),lens_mm=mm,focus_m=focus,f_stop=v.camera.data.dof.aperture_fstop,files=ref['print']))
else:
 assert len(data.scenes)==1 and sc.render.fps==24 and sc.frame_start==1 and sc.frame_end==1000
 assert not sc.render.use_sequencer and (sc.render.resolution_x,sc.render.resolution_y)==(1920,1080)
 assert len(sc.timeline_markers)==14 and len(sc.sequence_editor.strips)==1
 sound=sc.sequence_editor.strips[0]
 assert sound.duration==1056 and sound.sound.packed_file
 assert hashlib.sha256(sound.sound.packed_file.data).hexdigest()==digest(base/'sound'/'Edinburgh - Film Mix.wav')
 details.update(moving_cars=len([o for o in cars if o.animation_data]),animated_flags=sum(bool(o.get('cloth_cut')and o.data.shape_keys)for o in real))
 for k,t in takes.items():
  a=[]
  for i in [t.first,(t.first+t.last)//2,t.last]:
   sc.frame_set(i)
   eye=sc.camera
   assert eye['Take']==k and abs(sc.view_settings.exposure-.704-t.trim)<.001
   assert abs(eye.data.lens-t.mm)<.001 and eye.data.dof.use_dof
   p,q,mm,gate,focus=t.view((i-t.first)/(t.frames-1))
   drift=math.dist(p,eye.location)
   assert drift<.025,(k,i,drift)
   assert abs(eye.data.dof.focus_distance-focus)<.04,(k,i,focus,eye.data.dof.focus_distance)
   a.append([i,list(eye.location),eye.data.dof.focus_distance])
  details['locations'].append(dict(name=k+' '+t.name,camera=eye.name,marks=a))
  print('POSE',k,t.first,t.last,t.mm,flush=True)
 sc.frame_set(1)
if not pilot:
 (base/'logs'/('verify-'+kind+'.json')).write_text(json.dumps(details,ensure_ascii=False,indent=2),'utf8')
print('OK',path.name,details['SHA256'][:12])
