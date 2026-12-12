"""Blender 5.2 builder. All geometry is camera independent, no imports from the previous scene."""
from pathlib import Path
import bpy,sys,pickle,os,argparse,time
from math import *
from mathutils import Vector,Matrix
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'src'))
import lens
parser=argparse.ArgumentParser()
for key,default in [('parts','street,massing'),('views','01'),('save',''),('dir','iterations'),('tag','a'),('preset','study'),('extra',''),('cameras','')]:
 parser.add_argument('--'+key,default=default)
parser.add_argument('--width',type=int,default=880)
parser.add_argument('--samples',type=int,default=12)
parser.add_argument('--pack',action='store_true')
parser.add_argument('--bevel',action='store_true')
args=parser.parse_args(sys.argv[sys.argv.index('--')+1:])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
sc=bpy.context.scene
sc.name='Edinburgh  ·  From bridge to ridge'
sc.unit_settings.system='METRIC'
sc.unit_settings.length_unit='METERS'
sc['Geodesy']='1 unit = 1 m. OSGB36, local 325661.591 E, 673914.507 N. Z in metres OD. +Y = 165.35° true.'
sc['Setting']='Edinburgh, from Princes Street Gardens across Waverley to Cockburn Street and the Royal Mile.'
sc['Plan']='© OpenStreetMap contributors, ODbL 1.0. Surface levels from Scottish Public Sector LiDAR, OGL v3.0.'
lens.set_cycles(sc,args.samples)
lens.atmosphere(sc)
collections={'':sc.collection};materials={};prototypes={};fonts={};lettering=[]
def group(key):
 if key not in collections:
  token=key.split(' / ')[-1];parent=group(' / '.join(key.split(' / ')[:-1]))
  c=bpy.data.collections.new(token)
  parent.children.link(c);collections[key]=c
 return collections[key]
def attrs(o,props):
 for name,x in props.items():
  if type(x) in (str,float,int,bool):o[name]=x
def mat(key):
 if key not in materials:
  if args.preset!='study':
   import finishes
   materials[key]=finishes.make(key)
  else:
   m=bpy.data.materials.new('Study  ·  '+key)
   c={'tar':(.065,.072,.079),'setts':(.102,.095,.09),'kerb':(.155,.146,.141),'slate':(.095,.088,.081),'zinc':(.065,.059,.066),'soot':(.054,.048,.044),'earth':(.076,.084,.049),'glass':(.035,.049,.059),'flags':(.2,.175,.154),'ballast':(.1,.09,.073),'courtyard':(.15,.126,.116),'ashlar':(.35,.268,.219)}.get(key,(.3,.245,.201))
   if 'glass' in key or 'iron' in key:c=(.035,.036,.037)
   m.diffuse_color=(*c,1);m.use_nodes=True
   shader=m.node_tree.nodes.get('Principled BSDF')
   shader.inputs['Base Color'].default_value=(*c,1)
   shader.inputs['Roughness'].default_value=.18 if key in ('tar','setts') else .7
   materials[key]=m
 return materials[key]
def build(r):
 kind=r['kind'];c=group(r['path'])
 if kind=='GROUP':
  attrs(c,r['props'])
  if r.get('desc'):c['History']=r['desc']
  return
 name=r['name']
 if kind=='MESH':
  v=r['verts'];indices=r['loops'];counts=r['counts']
  if not np.isfinite(v).all():raise RuntimeError('Invalid geometry '+name)
  origin=np.asarray(r['origin'] if r['origin'] is not None else [*v[:,:2].mean(axis=0,dtype='d'),v[:,2].min()],dtype='f')
  v-=origin
  mesh=bpy.data.meshes.new(name)
  for k in r['slots']:mesh.materials.append(mat(k))
  mesh.vertices.add(len(v));mesh.vertices.foreach_set('co',v.ravel())
  mesh.loops.add(len(indices));mesh.loops.foreach_set('vertex_index',indices)
  mesh.polygons.add(len(counts));mesh.polygons.foreach_set('loop_start',np.cumsum(counts,dtype='i')-counts)
  mesh.polygons.foreach_set('material_index',r['indices'])
  # Blender mesh additions default to smooth in 5.2. Preserve smoothness only
  # on deliberate curved surfaces or on the triangulated road and landscape.
  smooth=r.get('smooth',False) or r['path']=='01 / Street levels'
  mesh.polygons.foreach_set('use_smooth',r['smoothing'] if r.get('smoothing') is not None else np.full(len(counts),smooth,'?'))
  mesh.update(calc_edges=True)
  if r['uvs'] is not None:
   uv=mesh.uv_layers.new(name='Meters')
   uv.uv.foreach_set('vector',r['uvs'].ravel())
  for key,x in [('Quarry',r['tone']),('Patina',r['age'])]:
   if x is not None:
    att=mesh.attributes.new(key,'FLOAT','FACE');att.data.foreach_set('value',x)
  ob=bpy.data.objects.new(name,mesh);c.objects.link(ob);ob.location=origin
  attrs(ob,r['props'])
  if r.get('bevel',0)>0 and args.bevel:
   mod=ob.modifiers.new('Dressed edges','BEVEL');mod.width=r['bevel'];mod.segments=2;mod.limit_method='ANGLE';mod.angle_limit=.55;mod.harden_normals=True
  if 'prototype' in r['props']:prototypes[r['props']['prototype']]=ob
 elif kind=='COPY':
  source=prototypes[r['source']]
  ob=bpy.data.objects.new(name,source.data)
  c.objects.link(ob);ob.location=r['at'];ob.scale=r['scale'];ob.rotation_euler[2]=r['angle']
 elif kind=='TEXT':
  cv=bpy.data.curves.new(name,'FONT');cv.body=r['s'];font=r['font'].title()
  if font not in fonts:fonts[font]=bpy.data.fonts.load(str(root/'materials/type'/(font+'.ttf')))
  cv.font=fonts[font];cv.align_x='CENTER';cv.align_y='CENTER'
  cv.space_character=r['tracking'];cv.resolution_u=4;cv.fill_mode='BOTH';cv.size=1
  cv.materials.append(mat(r['ma']));ob=bpy.data.objects.new(name,cv);c.objects.link(ob)
  ob.location=r['at'];u,v=r['dir'];ob.rotation_euler=(pi/2,0,atan2(v,u))
  lettering.append((ob,r))
 elif kind=='LIGHT':
  light=bpy.data.lights.new(name,'AREA' if r['size'] else 'POINT');light.energy=r['watts'];light.color=r['color']
  if r['size']:
   light.shape='RECTANGLE';light.size=r['size'][0];light.size_y=r['size'][1]
  else:light.shadow_soft_size=r['radius']
  ob=bpy.data.objects.new(name,light);c.objects.link(ob)
  ob.location=r['at']
  if r['target']:ob.rotation_euler=lens.aim(r['at'],r['target'])
def assemble():
 for part in args.parts.split(','):
  if not part:continue
  t=time.monotonic()
  with (root/'cache'/(part+'.bin')).open('rb') as f:
   while True:
    try:r=pickle.load(f)
    except EOFError:break
    build(r)
  print('ASSEMBLED',part,len(sc.objects),round(time.monotonic()-t,2),flush=True)
 if lettering:
  bpy.context.view_layer.update()
  for ob,r in lettering:
   corners=np.array(ob.bound_box);x,y,z=np.ptp(corners,axis=0)
   xx=r['width']/max(.01,x);yy=r['height']/max(.01,y)
   ob.scale=(min(xx,yy*1.18),min(yy,xx*1.4),1)
   ob.data.extrude=r['extrude']
   if r.get('tilt'):
    from mathutils import Quaternion
    ob.rotation_euler=(ob.rotation_euler.to_quaternion() @ Quaternion((0,0,1),r['tilt'])).to_euler()
def setup_view():
 for area in bpy.context.screen.areas:
  if area.type=='VIEW_3D':
   sp=area.spaces.active;rv=sp.region_3d;rv.view_perspective='CAMERA';rv.view_camera_zoom=5
   sp.clip_start=.04;sp.clip_end=2900;sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
   sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD';sp.shading.curvature_ridge_factor=1.18
   rv.view_distance=38.;rv.view_location=(0,168,71)
def render():
 for key in args.views.split(','):
  if not key or key=='none':continue
  lens.select(sc,cams[key],args.width)
  sc.render.filepath=str(root/args.dir/(args.tag+'-'+key+'.png'))
  print('PLATE',sc.render.filepath,flush=True)
  bpy.ops.render.render(write_still=True)
assemble()
if 'traffic' in args.parts.split(','):
 import traffic_bind
 traffic_bind.bind(collections)
if {'walkers','highcast'}.intersection(args.parts.split(',')):
 import walkers_bind
 walkers_bind.bind()
cams=lens.survey_cameras(sc,group('00 / Cameras'))
if args.cameras:exec((root/'src'/args.cameras).read_text('utf8'))
lens.select(sc,cams['01'])
if args.extra:exec((root/'src'/args.extra).read_text('utf8'))
setup_view()
if args.save:
 savepath=root/(args.save+'.blend')
 savepath.parent.mkdir(exist_ok=True,parents=True)
 sc.render.filepath='//'+Path(os.path.relpath(root/'plates',savepath.parent)).as_posix()+'/Edinburgh_'
 if args.pack:bpy.ops.file.pack_all()
 bpy.ops.wm.save_as_mainfile(filepath=str(savepath),compress=True,relative_remap=True)
render()
print('TOTAL objects',len(sc.objects),'meshes',len(bpy.data.meshes),'polygons',sum(len(m.polygons)for m in bpy.data.meshes),'shaders',len(materials),flush=True)
