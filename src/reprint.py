"""Render a changed shot directly from a saved blend. Isolated, local, non-destructive.
    python src/reprint.py 01
    python src/reprint.py 06 --project "My Prints.blend"
    python src/reprint.py B --frames 127 133 --samples 12
    python src/reprint.py I --project "My Camera Reel.blend"
Runs in two processes. Blender reads the edited file and emits native passes and the
NVIDIA positives. Python applies shutter and stock and writes a clean ProRes replacement.
"""
from pathlib import Path
import sys,os,time,datetime,subprocess,argparse,json,hashlib
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'src'))
from itinerary import takes
def read(p):return json.loads(p.read_text('utf8'))
def write(p,data):p.write_text(json.dumps(data,ensure_ascii=False,indent=2),'utf8')
def do_render(job):
 import bpy, northlight as nl,addon_utils
 sys.stdout.reconfigure(encoding='utf-8')
 d=read(job);folder=job.parent
 film=d['mode']=='film';key=d['id'];start=d['first'];end=d['last']
 if film:
  c=bpy.context.scene
  guides=root/'cache'/'takes'/folder.name/key
  positive=root/'motion'/folder.name/key
 else:
  c=next(s for s in bpy.data.scenes if s.get('Print')==d['key'])
  guides=folder/'Native';positive=folder
  nl.stock['Forth']=(.805,.88,.217,1,1)
 bpy.context.window.scene=c
 guides.mkdir(parents=True,exist_ok=True);positive.mkdir(parents=True,exist_ok=True)
 c.frame_set(start)
 if film:assert c.camera is not None
 prefs=bpy.context.preferences.addons['cycles'].preferences
 prefs.compute_device_type='OPTIX';prefs.get_devices()
 for v in prefs.devices:v.use=v.type=='OPTIX'
 assert any(v.use and v.type=='OPTIX'for v in prefs.devices)
 c.cycles.device='GPU'
 c.render.engine='CYCLES';c.render.use_sequencer=False;c.render.use_compositing=True
 c.render.use_motion_blur=False;c.render.use_persistent_data=True
 c.render.use_border=False;c.render.use_crop_to_border=False
 c.render.image_settings.media_type='IMAGE';c.render.image_settings.file_format='PNG'
 c.render.image_settings.color_mode='RGB';c.render.image_settings.color_depth='8'if film else '16'
 c.render.image_settings.compression=10
 c.render.resolution_percentage=100;c.render.use_file_extension=True;c.render.use_placeholder=False
 if film:
  c.render.resolution_x=1920;c.render.resolution_y=1080;c.render.fps=24;c.render.fps_base=1.
  c.cycles.samples=d['spp'] or c.cycles.samples
 elif d['width']:
  ratio=c.render.resolution_y/c.render.resolution_x
  c.render.resolution_x=d['width'];c.render.resolution_y=2*round(ratio*d['width']/2)
 if d['samples']:
  c.cycles.samples=d['samples'];c.cycles.adaptive_min_samples=min(c.cycles.adaptive_min_samples,d['samples'])
 c.view_layers[0].use_pass_z=True;c.view_layers[0].use_pass_vector=film
 c.view_layers[0].update_render_passes()
 # Keep the user's grade in place. Only add file outputs for the depth and motion guides.
 tree=c.compositing_node_group
 assert tree is not None and c.camera
 for node in tree.nodes:
  if node.bl_idname=='CompositorNodeOutputFile':node.mute=True
 src=next(n for n in tree.nodes if n.bl_idname=='CompositorNodeRLayers'and n.scene in (None,c))
 fo=tree.nodes.new('CompositorNodeOutputFile');fo.directory=str(guides)+os.sep;fo.file_name=''
 fo.format.media_type='IMAGE';fo.format.file_format='OPEN_EXR';fo.format.color_depth='32';fo.format.exr_codec='ZIP'
 fo.file_output_items.clear()
 for i,(name,port)in enumerate([('Range','Depth'),('Velocity','Vector')][:2 if film else 1]):
  fo.file_output_items.new('FLOAT'if i==0 else 'RGBA',name);tree.links.new(src.outputs[port],fo.inputs[i])
 c.frame_start=start;c.frame_end=end;c.frame_step=1
 c.render.filepath=str(guides/'camera_')
 t=time.monotonic();gpu=nl.enable()
 try:
  bpy.ops.render.render(animation=True,scene=c.name)
  info=dict(take=key,start=start,end=end,engine='CYCLES',device=c.cycles.device,denoiser=c.cycles.denoiser,width=c.render.resolution_x,height=c.render.resolution_y,samples=c.cycles.samples,frames=[],native_time=round(time.monotonic()-t,3))
  for n in range(start,end+1):
   f=guides/('camera_%04d.png'%n)
   out=positive/('%04d.png'%n if film else key+' - DLSS5.png')
   r=nl.process(c,guides,f,out,d['stock'],reset=n==start,stream=0,movie=film,frame=n)
   r['native_sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
   info['frames'].append(r)
   write(positive/'DLSS5.json',info)
  print('EXPOSED',len(info['frames']),gpu,positive,flush=True)
 finally:nl.engine.shutdown()
def develop(folder,d):
 from finish import Printer
 from cut import finishcmd
 key=d['id'];first=d['first'];last=d['last'];n=last-first+1
 output=folder/(key+' - '+takes[key].name+'.mov')
 tmp=output.with_suffix('.part.mov')
 printer=Printer(key,folder.name,5,grain=.76)
 proc=subprocess.Popen(finishcmd(tmp,n,first,'master',True,5),stdin=subprocess.PIPE)
 try:
  for i in range(first,last+1):proc.stdin.write(printer.develop(i))
  proc.stdin.close()
  if proc.wait():raise RuntimeError('Exchange movie failed')
 except BaseException:
  proc.kill();proc.wait();raise
 finally:printer.close()
 tmp.replace(output)
 print('CLEAN SHOT',output,flush=True)
def main():
 import msvcrt
 ap=argparse.ArgumentParser(description='Retake a single photograph or moving shot from the saved Blender project.')
 ap.add_argument('target',help='01..14 for prints, A..N for the camera reel')
 ap.add_argument('--project',type=Path,help='Edited .blend, for example a Save As copy')
 ap.add_argument('--frames',nargs=2,type=int,metavar=('FIRST','LAST'),help='Inside one shot, inclusive')
 ap.add_argument('--samples',type=int,help='Cycles sample limit for this pass')
 ap.add_argument('--width',type=int,help='Even pixel width for a still proof')
 opt=ap.parse_args()
 key=opt.target.upper()
 if key.isdigit():key=key.zfill(2)
 film=key in takes
 if opt.samples is not None and opt.samples<1:ap.error('Sample count needs to be positive')
 if film:
  take=takes[key];first,last=opt.frames or [take.first,take.last]
  if not take.first<=first<=last<=take.last:ap.error('Choose frames inside %d–%d'%(take.first,take.last))
  if opt.width:ap.error('Camera reel works at the original 1920 × 1080 only')
  default='The Flowers of Edinburgh - Camera Reel.blend'
  d=dict(mode='film',id=key,first=first,last=last,stock='Haar',spp=32 if key in 'FGHIJ' else 40 if key=='N' else 36)
 else:
  if opt.frames:ap.error('Only film shots have a range')
  if opt.width is not None and not(480<=opt.width<=12288 and opt.width%2==0):ap.error('Use an even width from 480 to 12288')
  ref=next((r for r in read(root/'Edinburgh'/'Manifest.json')if r['id']==key),None)
  if not ref:ap.error('Unknown target')
  default='Waverley Bridge - Prints.blend'
  d=dict(mode='print',id=key,key=ref['key'],first=1,last=1,stock=ref['stock'])
 project=(opt.project or (root/default)).resolve(strict=True)
 if project.suffix.lower()!='.blend':ap.error('A local .blend file is required')
 d.update(project=project.name,samples=opt.samples,width=opt.width)
 folder=root/'retakes'/('Retake-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')+'-'+key)
 folder.mkdir(parents=True)
 job=folder/'request.json';write(job,d)
 lab=root/'cache'/'isolated'
 env=os.environ.copy()
 for name,rel in [('BLENDER_USER_RESOURCES','blender'),('BLENDER_USER_CONFIG','blender/config'),('TEMP','temp'),('TMP','temp'),('LOCALAPPDATA','localappdata')]:
  (lab/rel).mkdir(parents=True,exist_ok=True);env[name]=str(lab/rel)
 env['PYTHONUTF8']='1'
 print('REQUEST',folder,flush=True)
 with (root/'cache'/'preview.lock').open('a+b')as handle:
  handle.seek(0)
  while True:
   try:msvcrt.locking(handle.fileno(),msvcrt.LK_NBLCK,1);break
   except OSError:time.sleep(1)
  try:
   subprocess.run([os.environ.get('BLENDER','blender'),'-b','--factory-startup','--disable-autoexec',str(project),'--python-exit-code','5','-P',str(Path(__file__).resolve()),'--',str(job)],env=env,cwd=root,check=True)
  finally:handle.seek(0);msvcrt.locking(handle.fileno(),msvcrt.LK_UNLCK,1)
 if film:develop(folder,d)
 print('DONE',folder,flush=True)
if __name__=='__main__':
 if 'bpy'in sys.modules:do_render(Path(sys.argv[sys.argv.index('--')+1]))
 else:main()
