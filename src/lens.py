"""Cameras in world space. All compositions share the same light and surfaces."""
from math import *
from mathutils import Vector,Matrix
import bpy
def aim(p,q):
 return (Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()
def survey_cameras(sc,c):
 cams={}
 def eye(key,name,p,q,lens=34,aspect=(1800,1200),shift=.105,clip=.06,vertical=False):
  cam=bpy.data.cameras.new(key+'  /  '+name)
  ob=bpy.data.objects.new(cam.name,cam);c.objects.link(ob)
  ob.location=p;ob.rotation_euler=aim(p,q)
  cam.lens=lens;cam.sensor_fit='VERTICAL' if vertical else 'HORIZONTAL'
  cam.sensor_height=cam.sensor_width=36.;cam.clip_start=clip;cam.clip_end=2600.
  cam.shift_y=shift
  cam.display_size=.85;cam.passepartout_alpha=1.
  cam.dof.focus_distance=dist(p,q)
  ob['Plate width']=aspect[0];ob['Plate height']=aspect[1]
  cams[key]=ob
  return ob
 p=(0,0,65.77)
 hero=eye('01','Waverley Bridge   ·   rain on the south road',p,(0,300,p[2]),36*4640/1553,(1244,1553),(1023-776.5)/1553,.25,True)
 hero['Origin']='55.95248 N   3.19205 W  ·  estimate, no lens EXIF'
 hero['Bearing']='165.35 degrees true, verticals corrected with lens shift'
 eye('02','Former parcels office',(-6.9,53,62.5),(-4.5,112,62.5),32,(1800,1200),.087)
 eye('03','Two towers  ·  Market Street',(1,142,61.29),(-.8,201,61.29),48,(1800,1380),.174)
 eye('04','The start of the climb',(-.5,183.7,62.41),(-1.8,213.5,62.41),25,(1560,1800),.265)
 eye('05','Warriston’s Close',(-8.65,216.3,65.05),(-9.2,248,69.75),24,(1440,1800),.265)
 eye('06','The Malt Shovel',(-22,227.14,66.15),(-44,226.8,66.88),34,(1800,1350),.126)
 eye('07','Through Cockburn Street',(-79.05,238.8,71.2),(-132,250.4,73.5),38,(1800,1216),.11)
 eye('08','The last bend',(-136.3,253.8,75.75),(-161.9,272.5,77.45),29,(1800,1440),.178)
 eye('09','Royal Mile',(-161,319.7,81.7),(-14,317.5,85.8),38,(1800,1200),.105)
 eye('10','The high kirk',(-46.9,319.3,87.3),(11.4,333.1,87.3),27,(1800,1530),.252)
 eye('11','Back towards the new town',(-1.4,191.7,62.83),(2.1,23,62.83),40,(1900,1100),.102)
 eye('12','From above the railway',(96,21,169),(-55,220,77),32,(1900,1250),0)
 eye('13','The ridge and the closes',(-18,346,166),(-56,197,72),31,(1900,1250),0)
 eye('14','Waverley roofs',(-109,159,118),(1,211,76),25,(1800,1240),0)
 eye('15','High Street to Cockburn',(-161.9,303.4,81),(-163.4,269.3,79.3),29,(1800,1320),.152)
 eye('16','Scotland’s capitals of stone',(-59.6,231,69.4),(-20.7,231.1,71.1),30,(1800,1380),.126)
 eye('17','The station and the memorial',(-1,107.25,61.48),(33,1,62.58),36,(1800,1230),.12)
 eye('18','Makers and merchants',(-113,242.2,73.52),(-95.6,237,74.17),36,(1800,1300),.091)
 return cams
def select(sc,cam,width=0):
 sc.camera=cam
 x=cam['Plate width'];y=cam['Plate height']
 sc.render.resolution_x=int(width or x)
 sc.render.resolution_y=round(sc.render.resolution_x*y/x)
 sc.render.resolution_percentage=100
def atmosphere(sc):
 world=bpy.data.worlds.new('North Sea  /  overcast window')
 sc.world=world
 world.use_nodes=True
 tree=world.node_tree;tree.nodes.clear()
 n=tree.nodes.new;wire=tree.links.new
 def add(kind,x,y,label=''):
  t=n('ShaderNode'+kind);t.location=(x,y);t.label=label
  return t
 from pathlib import Path
 root=Path(__file__).resolve().parents[1]
 tc=add('TexCoord',-840,0)
 orient=add('Mapping',-610,0,'Sun behind breaking cloud')
 orient.inputs['Rotation'].default_value[2]=radians(132)
 wire(tc.outputs['Generated'],orient.inputs[0])
 env=add('TexEnvironment',-390,0,'Kloofendal  /  Greg Zaal')
 env.image=bpy.data.images.load(str(root/'materials/sky/kloofendal_overcast_puresky_2k.hdr'))
 wire(orient.outputs[0],env.inputs[0])
 temp=add('MixRGB',-136,172,'North Sea daylight  ·  warm camera balance')
 temp.blend_type='MULTIPLY';temp.inputs[0].default_value=1.
 wire(env.outputs[0],temp.inputs[1]);temp.inputs[2].default_value=(1.128,1.01,.944,1)
 bg=add('Background',112,180,'Soft ambient')
 wire(temp.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.847
 sky=add('Background',-45,-105,'Visible overcast')
 wire(env.outputs[0],sky.inputs[0]);sky.inputs[1].default_value=3.38
 lp=add('LightPath',-30,495)
 mix=add('MixShader',369,120)
 wire(lp.outputs['Is Camera Ray'],mix.inputs[0]);wire(bg.outputs[0],mix.inputs[1]);wire(sky.outputs[0],mix.inputs[2])
 target=add('OutputWorld',572,120)
 wire(mix.outputs[0],target.inputs[0])
def set_cycles(sc,n=32):
 sc.render.engine='CYCLES'
 sc.cycles.samples=n
 sc.render.use_persistent_data=True
 sc.cycles.use_denoising=True
 sc.cycles.adaptive_threshold=.04 if n<32 else (.014 if n<128 else .007)
 sc.cycles.max_bounces=6;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=4
 sc.cycles.transparent_max_bounces=8
 sc.cycles.sample_clamp_indirect=9
 sc.cycles.pixel_filter_type='BLACKMAN_HARRIS';sc.cycles.filter_width=1.25
 sc.render.image_settings.file_format='PNG'
 sc.render.image_settings.color_mode='RGB'
 sc.render.image_settings.color_depth='16' if n>=96 else '8'
 sc.render.image_settings.compression=25
 sc.view_settings.view_transform='AgX'
 sc.view_settings.look='AgX - Medium High Contrast'
 sc.view_settings.exposure=.55
 prefs=bpy.context.preferences.addons['cycles'].preferences
 for backend in ['OPTIX','CUDA']:
  try:
   prefs.compute_device_type=backend;prefs.get_devices()
   for d in prefs.devices:d.use=d.type==backend
   if any(d.use for d in prefs.devices):
    sc.cycles.device='GPU';break
  except Exception as e:print(e)
