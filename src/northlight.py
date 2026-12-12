"""Production renderer.  BlenDLSS is loaded in an isolated Blender background process.
Use native Cycles guides for each frame. Never use the CPU preview fallback.
"""
from pathlib import Path
import bpy,addon_utils,numpy as np,time,json,hashlib,sys,os,math
base=Path(__file__).resolve().parents[1]
lab=Path(os.environ.get('ED_NGX','.local/dlss5-prep'))
stock={
 'Haar':(.66,.70,.21,1,1),
 'Brass':(.92,.94,.31,1,2),
 'Pearl':(.84,.88,.36,2,1),
 'Coal':(1.,1.,.5,1,2)}
def getsettings(which):
 i,s,t,style,p=stock[which]
 return dict(intensity=i,structure=s,tone=t,style=style,passes=p,skin=-1.,auto_mask=True,preset=1)
def enable():
 global engine,render
 audit=json.loads((lab/'audit/archive-audit.json').read_text('utf8'))
 archive=next(r for r in audit if r['archive']=='BlenDLSS-2.6.1.zip')
 for e in archive['entries']:
  path=lab/'staged'/e['name']
  if hashlib.sha256(path.read_bytes()).hexdigest()!=e['sha256']:raise IOError('Archive hash mismatch: '+str(path))
 sys.path.insert(0,str(lab/'staged'))
 assert addon_utils.enable('dlss5_compositor',default_set=True,persistent=False)
 from dlss5_compositor import prefs,render,engine
 # Use the audited engine directly. Custom passes replace the add-on's batch I/O
 # so that each shot can be resumed with its own history and comparison originals.
 for name,fn in render.HANDLERS:
  handlers=getattr(bpy.app.handlers,name)
  if fn in handlers:handlers.remove(fn)
 p=prefs.get_prefs();p.backend='NVIDIA';p.viewport_live=False;p.keep_originals=True;p.use_guides=True
 b=engine.get_backend()
 print('NR hardware',b.is_nvidia,b.adapter,flush=True)
 assert b.is_nvidia
 return b.adapter
def process(sc,folder,source,output,which,reset=True,stream=0,movie=False,frame=1):
 rgba,floats=render.load_rgba8(str(source))
 # Blender loads 16-bit PNG to its linear float buffer. The add-on already
 # converts this back to display sRGB8. Validate before running the GPU.
 if floats:print('16-bit source decoded in floating point',flush=True)
 h,w=rgba.shape[:2]
 def guide(slot):
  plain=folder/(slot+'.exr')
  path=next((f for f in [plain,folder/(slot+'%04d.exr'%frame),folder/(slot+'_%04d.exr'%frame)] if f.is_file()),None)
  assert path,'Capture missing '+slot+' '+repr(list(folder.glob('*.exr'))[:8])
  a=render._load_exr_float(str(path))
  assert a.shape[:2]==(h,w),(slot,a.shape,rgba.shape)
  return a
 cam=sc.camera.data
 n=max(cam.clip_start,.0001);f=cam.clip_end
 z=guide('Range')[...,0]
 z=np.where(np.isfinite(z),z,f)
 depth=np.clip(f*(z-n)/(np.maximum(z,1e-6)*(f-n)),0.,1.).astype('f')
 assert float(np.ptp(depth))>1e-7,'No depth'
 motion=None
 if movie:
  v=guide('Velocity')
  motion=np.stack([v[...,0],-v[...,1]],axis=-1).astype('f')
  assert np.isfinite(motion).all()
 settings=getsettings(which)
 out,backend,secs=engine.run(rgba,settings,depth=depth,motion=motion,reset=reset,stream=stream)
 assert backend=='NVIDIA DLSS 5' and np.array_equal(out[...,3],rgba[...,3])
 delta=np.abs(out[...,:3].astype('i2')-rgba[...,:3].astype('i2'))
 assert np.any(delta)
 output.parent.mkdir(exist_ok=True,parents=True)
 render.save_rgba8(out,str(output),'PNG')
 record=dict(frame=frame,reset=reset,settings=settings,backend=backend,gpu=engine.get_backend().adapter,
  resolution=[w,h],delta=round(float(delta.mean()),4),depth_extent=[float(depth.min()),float(depth.max())],
  motion_rms=round(float(np.sqrt(np.mean(motion**2))),6)if movie else None,nr_time=round(secs,4),
  file=output.name,digest=hashlib.sha256(output.read_bytes()).hexdigest())
 print('NGX',which,frame,backend,record['resolution'],round(secs,3),'delta',record['delta'],'velocity',record['motion_rms'],flush=True)
 return record
def setup(sc,folder,movie=False):
 sc.render.use_motion_blur=False;sc.render.use_persistent_data=True
 sc.render.fps=24;sc.render.fps_base=1.
 sc.render.image_settings.file_format='PNG'
 sc.render.image_settings.color_mode='RGB'
 sc.render.image_settings.compression=17
 sc.render.image_settings.color_depth='8' if movie else '16'
 sc.view_settings.look='AgX - High Contrast'
 sc.view_settings.exposure=.702
 sc.cycles.denoiser='OPTIX' if movie else 'OPENIMAGEDENOISE'
 sc.cycles.denoising_use_gpu=True
 if movie:
  sc.cycles.adaptive_threshold=.06 if sc.cycles.samples<32 else .035
  sc.cycles.use_animated_seed=False
  sc.cycles.glossy_bounces=3;sc.cycles.diffuse_bounces=1
  sc.cycles.max_bounces=4
 sc.render.compositor_device='CPU'
 sc.view_layers[0].use_pass_z=True
 sc.view_layers[0].use_pass_vector=movie
 tree=bpy.data.node_groups.new('Silver gelatin   /   Edinburgh','CompositorNodeTree')
 sc.compositing_node_group=tree
 tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
 src=tree.nodes.new('CompositorNodeRLayers');src.location=(-660,140)
 dst=tree.nodes.new('NodeGroupOutput');dst.location=(1100,140)
 wire=tree.links.new
 wire(src.outputs['Image'],dst.inputs[0])
 folder.mkdir(exist_ok=True,parents=True)
 fo=tree.nodes.new('CompositorNodeOutputFile');fo.directory=str(folder)+os.sep;fo.file_name=''
 fo.label='Depth and motion   ·   DLSS 5';fo.location=(-325,-355)
 fo.format.media_type='IMAGE';fo.format.file_format='OPEN_EXR';fo.format.color_depth='32';fo.format.exr_codec='ZIP'
 fo.file_output_items.clear()
 for i,(name,port) in enumerate([('Range','Depth'),('Velocity','Vector')][:2 if movie else 1]):
  fo.file_output_items.new('FLOAT' if i==0 else 'RGBA',name)
  wire(src.outputs[port],fo.inputs[i])
 return tree,src,dst
def compare(sc,cams,render_dir,tag,keys,width,variants,wide=False,n=1,hook=None):
 import lens
 data=[];report=render_dir/(tag+'-DLSS5.json')
 cap=base/'cache'/'guides'/tag
 enable()
 try:
  tree,src,dst=setup(sc,cap,wide)
  if hook:hook(sc,tree,src,dst)
  ev=float(sc.view_settings.exposure)
  for key in keys:
   ob=cams[key];lens.select(sc,ob,width)
   sc.view_settings.exposure=ev+float(ob.get('EV offset',0.))
   if not wide and n==1:
    cap=base/'cache'/'guides'/tag/key
    cap.mkdir(exist_ok=True,parents=True)
    next(node for node in tree.nodes if node.bl_idname=='CompositorNodeOutputFile').directory=str(cap)+os.sep
   if wide:sc.render.resolution_y=round(sc.render.resolution_x*9/16)
   for i in range(n):
    sc.frame_set(i+1)
    t0=time.monotonic()
    stem=tag+'-'+key+('-%02d'%(i+1)if n>1 else '')
    source=render_dir/(stem+'-native.png')
    sc.render.filepath=str(source)
    bpy.ops.render.render(write_still=True)
    seconds=time.monotonic()-t0
    print('Cycles',key,i,round(seconds,3),flush=True)
    for s,k in enumerate(variants):
     record=process(sc,cap,source,render_dir/(stem+'-'+k+'.png'),k,reset=i==0,stream=s,movie=wide,frame=i+1)
     record.update(camera=key,spp=sc.cycles.samples,exposure=sc.view_settings.exposure,native_time=round(seconds,3),elapsed=round(time.monotonic()-t0,3))
     data.append(record);report.write_text(json.dumps(data,indent=2),'utf8')
 finally:engine.shutdown()
