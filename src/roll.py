"""Render contiguous takes to native 1080p and run NVIDIA temporal finishing.
Every take begins with cold history. On resumption, surviving guide frames
seed the history in sequence before any missing frames are written.
"""
import northlight as nl,lightprint as lp
import choreography as co
from itinerary import takes
import os,time,hashlib,json
from pathlib import Path
def digest(r):
 return hashlib.sha256(r.read_bytes()).hexdigest()
def runfilm():
 labels=args.views.split(',')
 keys=''.join(dict.fromkeys(label[0]for label in labels))
 print('KEYS',keys,flush=True)
 lensset=co.shoot(sc,group,keys)
 caproot=root/'cache'/'takes'/args.tag
 output=root/args.dir/args.tag
 sc.frame_step=1
 gpu=nl.enable()
 try:
  tree,src,dst=nl.setup(sc,caproot,True)
  d=lp.wet(sc,tree,src,dst)('Calton')
  ev=float(sc.view_settings.exposure)
  comb=next(o for o in tree.nodes if o.bl_idname=='CompositorNodeOutputFile')
  sc.render.resolution_x=args.width;sc.render.resolution_y=round(args.width*9/16)
  sc.render.use_file_extension=True;sc.render.use_overwrite=True
  sc.render.use_placeholder=False
  sc.render.image_settings.compression=10
  sc.cycles.adaptive_min_samples=6 if args.samples>=20 else 4
  sc.cycles.filter_width=1.446
  if os.environ.get('ED_DENOISE','oidn')=='oidn':
   sc.cycles.denoiser='OPENIMAGEDENOISE'
   sc.cycles.denoising_prefilter='FAST'
   sc.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'
  if os.environ.get('ED_ADVANCED')=='yes':
   sc.cycles.diffuse_bounces=2;sc.cycles.max_bounces=5
   sc.cycles.adaptive_threshold=.038
   sc.cycles.denoising_prefilter='ACCURATE'
  print('FINISH',gpu,sc.cycles.denoiser,sc.cycles.samples,'spp',flush=True)
  def plate(frame):return cap/('camera_%04d.png'%frame)
  def ready(frame):
   if not plate(frame).is_file():return False
   for n in ['Velocity','Range']:
    if not any((cap/(k+'%04d.exr'%frame)).is_file()for k in[n,n+'_']):return False
   return True
  for ix,label in enumerate(labels):
   k=label[0];shot=takes[k];sc.camera=lensset[k]
   first=shot.first;last=shot.last
   if len(label)>1:
    lo,_,hi=label[1:].partition('-')
    first=int(lo);last=int(hi or lo)
    assert shot.first<=first<=last<=shot.last
   sc.view_settings.exposure=ev+shot.trim
   cap=caproot/k
   cap.mkdir(exist_ok=True,parents=True)
   out=output/k;out.mkdir(exist_ok=True,parents=True)
   comb.directory=str(cap)+os.sep
   sc.render.filepath=str(cap/'camera_')
   recordpath=out/'DLSS5.json'
   summary={'take':k,'name':shot.name,'start':first,'end':last,'samples':args.samples,'engine':'CYCLES','device':sc.cycles.device,'denoiser':sc.cycles.denoiser,'width':args.width,'ev':sc.view_settings.exposure,'frames':[]}
   print('TAKE',label,first,last,sc.camera.name,flush=True)
   todo=[i for i in range(first,last+1)if not ready(i)]
   t0=time.monotonic()
   if todo:
    sc.frame_start=todo[0];sc.frame_end=todo[-1]
    sc.frame_set(todo[0])
    tprev=[t0]
    def callback(scene,*more):
     now=time.monotonic()
     print('EXPOSED',k,scene.frame_current,round(now-tprev[0],3),flush=True)
     tprev[0]=now
    bpy.app.handlers.render_write.append(callback)
    try:bpy.ops.render.render(animation=True)
    finally:bpy.app.handlers.render_write.remove(callback)
   print('GATES',sorted(x.name for x in cap.iterdir())[:5],flush=True)
   summary['native_time']=round(time.monotonic()-t0,3)
   which=os.environ.get('ED_STOCK','Haar')
   history=0
   for i in range(first,last+1):
    assert ready(i),(i,cap,sorted(os.listdir(cap))[:8])
    t=time.monotonic()
    rec=nl.process(sc,cap,plate(i),out/('%04d.png'%i),which,reset=i==first,stream=0,movie=True,frame=i)
    rec['native_sha256']=digest(plate(i));rec['elapsed']=round(time.monotonic()-t,4)
    summary['frames'].append(rec)
    history=max(history,rec['motion_rms'])
    temp=recordpath.with_suffix('.part');temp.write_text(json.dumps(summary,indent=1),'utf8');temp.replace(recordpath)
   assert history>.0001,'Missing camera velocity: '+k
   print('ROLL TIME',k,round(time.monotonic()-t0,3),'max vector',history,flush=True)
 finally:nl.engine.shutdown()
runfilm()
args.views='none'
