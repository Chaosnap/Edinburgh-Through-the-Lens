"""Conform 24 fps RGB48 shots, 48 kHz film mix and letterpress end title.
Every exposure has a single screen time. No duplicated frames or speed changes.
"""
import sys,os,math,hashlib,subprocess,time,json
from pathlib import Path
import numpy as np
from itinerary import takes
base=Path(__file__).resolve().parents[1]
reels=base/'cache'/'negatives'
track=base/'sound'/'Edinburgh - Film Mix.wav'
names=''.join(takes)
H=1080;W=1920;framebytes=W*H*6
def finishcmd(dest,num,start,mode='print',mute=False,threads=5):
 final=mode=='print';apple=mode=='master'
 cmd=['ffmpeg','-y','-nostats','-loglevel','error','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb48le','-video_size','1920x1080','-framerate','24','-i','pipe:0']
 if not mute:
  cmd+=['-ss',str((start-1)/24),'-t',str(num/24),'-i',str(track),'-map','0:v:0','-map','1:a:0']
 cmd+=['-filter_threads','3','-threads:v',str(threads)]
 colour='yuv422p10le'if apple else 'yuv420p'
 vf='format=gbrp16le,zscale=matrixin=gbr:rangein=full:primariesin=709:transferin=709:matrix=709:range=limited:primaries=709:transfer=709:dither=error_diffusion,format='+colour+',setsar=1'
 cmd+=['-vf',vf,'-pix_fmt',colour,'-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv','-fps_mode','passthrough']
 if apple:
  cmd+=['-c:v','prores_ks','-profile:v','3','-vendor','apl0','-quant_mat','hq','-bits_per_mb','1060']
 else:
  cmd+=['-c:v','libx264','-preset','slow' if final else 'fast','-profile:v','high','-level:v','4.1','-crf','13.7'if final else '15.5','-tune','film','-x264-params','keyint=96:min-keyint=12:aq-mode=3:aq-strength=0.9:colorprim=bt709:transfer=bt709:colormatrix=bt709']
 if not mute:
  cmd+=['-ar','48000','-ac','2']
  if apple:cmd+=['-c:a','pcm_s24le']
  else:cmd+=['-c:a','aac','-b:a','320k']
 else:cmd+=['-an']
 cmd+=['-metadata','title=The Flowers of Edinburgh','-metadata','album=Edinburgh Through the Lens','-metadata','comment=Waverley Bridge to the Royal Mile. © OpenStreetMap contributors (ODbL), Scottish public sector LiDAR (OGL v3). Full acknowledgements in the project.','-movflags','+faststart','-video_track_timescale','24000',str(dest)]
 return cmd
def run(keys,out,mode='proof',title=False,mute=False,threads=5):
 index=names.index(keys);assert not title or keys[-1]=='N'
 srcs=[];snap=[]
 first=takes[keys[0]].first;end=takes[keys[-1]].last
 for k in keys:
  s=takes[k];r=reels/(k+'.rgb48')
  assert r.stat().st_size==s.frames*framebytes,r
  meta=json.loads(r.with_suffix('.json').read_text('utf8'))
  srcs.append((s,r,meta))
  snap.append(dict(key=k,first=s.first,last=s.last,negative=meta['sha256']))
 length=end-first+1+56*title
 output=base/out;output.parent.mkdir(exist_ok=True,parents=True)
 dest=output.with_suffix('.part'+output.suffix)
 if title:
  import letterpress
  art=letterpress.End()
 cmd=finishcmd(dest,length,first,mode,mute,threads)
 start=time.perf_counter()
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,bufsize=framebytes*2)
 written=0
 try:
  for shot,path,meta in srcs:
   print('CUT',path.stem,shot.first,shot.last,round(time.perf_counter()-start,2),flush=True)
   digest=hashlib.sha256()
   with path.open('rb',buffering=framebytes*2)as f:
    for i in range(shot.first,shot.last+1):
     form=f.read(framebytes);assert len(form)==framebytes
     digest.update(form)
     if title and i>=art.start:form=art.expose(i,np.frombuffer(form,dtype='<u2').reshape(H,W,3))
     proc.stdin.write(form);written+=1
   assert digest.hexdigest()==meta['sha256'],path
  if title:
   for i in range(1001,1057):proc.stdin.write(art.expose(i));written+=1
  proc.stdin.close()
  assert proc.wait()==0
  assert written==length
 except BaseException:
  proc.kill();proc.wait();raise
 dest.replace(output)
 print('READY',output.name,written,round(time.perf_counter()-start,2),flush=True)
 data=dict(file=output.name,format=mode,fps=24,start=first,length=length,endtitle=title,sequence=snap,audio=hashlib.sha256(track.read_bytes()).hexdigest()if not mute else '')
 (base/'logs'/(output.stem+'-'+mode+'.json')).write_text(json.dumps(data,indent=2),'utf8')
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('keys');p.add_argument('path')
 p.add_argument('--mode',choices=['proof','print','master'],default='proof')
 p.add_argument('--title',action='store_true');p.add_argument('--mute',action='store_true')
 p.add_argument('--threads',type=int,default=5)
 args=p.parse_args()
 run(args.keys,args.path,args.mode,args.title,args.mute,args.threads)
