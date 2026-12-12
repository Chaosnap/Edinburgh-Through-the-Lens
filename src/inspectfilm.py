"""Checks of the native and NGX records, timings, 48-bit intermediate and exchange media.
Run in parts during the shoot. No protected source files or private paths in the report.
"""
from cut import base,takes,names,reels,track,framebytes,W,H
from pathlib import Path
import numpy as np,hashlib,subprocess,json,sys,math,re
import cv2
cv2.setNumThreads(2)
lab=base/'cache'/'checks'
lab.mkdir(exist_ok=True,parents=True)
edit=base/'output'/'edit'
label='The Flowers of Edinburgh'
film=base/(label+'.mp4')
master=base/'output'/(label+' - ProRes HQ.mov')
def sha(path):
 with path.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_text('utf8'))
def write(path,info):path.write_text(json.dumps(info,ensure_ascii=False,indent=2),'utf8')
def probe(path):
 x=subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_name,profile,width,height,pix_fmt,color_range,color_primaries,color_transfer,color_space,nb_frames,r_frame_rate,avg_frame_rate,time_base,duration,channels,sample_rate,bits_per_raw_sample,start_time','-of','json',str(path)])
 return json.loads(x)
def inspect_stream(path,n,apple=False,audio=True):
 z=probe(path);stream=z['streams'];v=stream[0]
 assert len(stream)==1+audio and int(v['nb_frames'])==n
 assert v['width']==W and v['height']==H and v['avg_frame_rate']==v['r_frame_rate']=='24/1'
 assert v['color_primaries']==v['color_transfer']==v['color_space']=='bt709'and v.get('color_range','tv' if apple else None)=='tv'
 assert v['codec_name']==('prores' if apple else 'h264')
 assert v['pix_fmt']==('yuv422p10le' if apple else 'yuv420p')
 assert abs(float(v['duration'])-n/24)<1.e-4 and float(v['start_time'])==0.
 if apple:assert v['profile']=='HQ'
 if audio:
  a=stream[1];assert int(a['sample_rate'])==48000 and a['channels']==2 and abs(float(a['duration'])-n/24)<.001
  assert a['codec_name']==('pcm_s24le' if apple else 'aac')
  assert float(a['start_time'])==0.
 return z
def verify_plates():
 items=read(base/'Edinburgh'/'Manifest.json')
 assert len(items)==14
 from PIL import Image
 for row in items:
  positive=base/'plates'/row['plate'];copy=base/'Edinburgh'/row['print']
  path=base/'plates'/('-'.join(positive.name.split('-')[:2])+'-DLSS5.json')
  r=next(x for x in read(path) if x['file']==positive.name)
  assert sha(positive)==sha(copy)==r['digest']==row['hash']
  assert r['backend']=='NVIDIA DLSS 5' and r['delta']>0.01 and '5070 Ti' in r['gpu']
  assert r['camera']==row['key'] and r['resolution']==[row['w'],row['h']]
  with Image.open(copy)as im:
   assert im.size==(row['w'],row['h'])
   im.verify()
  row.update(backend=r['backend'],gpu=r['gpu'],delta=r['delta'])
 sky=np.array(Image.open(base/'Edinburgh'/items[0]['print']).convert('RGB'))
 sky=sky[:int(len(sky)*.16)]
 sky=sky[np.min(sky,2)>165]
 white_count=int(np.all(sky==255,axis=1).sum())
 print('PLATES',len(items),sum(r['w']*r['h'] for r in items),len(sky),white_count)
 return dict(plates=items,bridge_highlights=dict(region='First 16% of image, all RGB channels > 165',count=len(sky),pure_white=white_count,RGB_5_50_95=np.percentile(sky,[5,50,95],axis=0).tolist()))
def audit(k):
 t=takes[k]
 d=base/'motion'/'Reel'/k
 native=base/'cache'/'takes'/'Reel'/k
 info=read(d/'DLSS5.json');log=read(reels/(k+'.json'))
 assert info['take']==k and info['start']==t.first and info['end']==t.last
 assert info['device']=='GPU'and info['engine']=='CYCLES'
 assert log['records']==sha(d/'DLSS5.json') and log['shutter']==sha(base/'src'/'shutter.c')
 rows=info['frames']
 assert [r['frame']for r in rows]==[r[0]for r in log['frames']]==list(range(t.first,t.last+1))
 for r in rows:
  i=r['frame']
  assert r['backend']=='NVIDIA DLSS 5' and r['gpu']=='NVIDIA GeForce RTX 5070 Ti'
  assert r['reset']==(i==t.first)and r['delta']>0 and r['resolution']==[1920,1080]and r['motion_rms']>0
  assert r['depth_extent'][0]<r['depth_extent'][1]
  assert sha(native/('camera_%04d.png'%i))==r['native_sha256']
  assert sha(d/r['file'])==r['digest'] and r['digest']!=r['native_sha256']
  assert all((native/('%s%04d.exr'%(name,i))).stat().st_size>1000 for name in ['Range','Velocity'])
 # All pixels are hashed in the printing step too. A small lossless reference
 # per frame makes the two independent downstream edit comparisons tractable.
 arr=np.empty((t.frames,180,320,3),'uint8')
 h=hashlib.sha256()
 with (reels/(k+'.rgb48')).open('rb',buffering=2*framebytes)as f:
  for j in range(t.frames):
   form=f.read(framebytes);h.update(form)
   mat=np.frombuffer(form,'<u2').reshape(H,W,3)
   small=cv2.resize(mat,(320,180),interpolation=cv2.INTER_AREA)
   arr[j]=np.rint(small/257).astype('B')
 assert h.hexdigest()==log['sha256']
 np.save(lab/(k+'.npy'),arr)
 clip=edit/'Footage'/(k+' - '+t.name+'.mov')
 media=inspect_stream(clip,t.frames,True,False)
 receipt=read(base/'logs'/(clip.stem+'-master.json'))
 assert receipt['prores']==sha(clip)and receipt['sequence'][0]['negative']==log['sha256']
 def extrema(val):
  x=[r[val]for r in rows]
  return [min(x),round(float(np.mean(x)),5),max(x)]
 z=np.array(log['frames'])[:,1:-1]
 def limits(x):return [float(x.min()),float(x.max())]
 assert min(z[:,1])>6 and min(z[1:,2])>.007
 s=dict(shot=k,name=t.name,first=t.first,last=t.last,frames=t.frames,lens_mm=t.mm,focus_m=t.focus,fstop=t.stop,shutter_degrees=log['gate'],samples=info['samples'],backend=rows[0]['backend'],gpu=rows[0]['gpu'],mean_luma_range=limits(z[:,0]),frame_change_range=limits(z[1:,2]),largest_frame_change=int(np.argmax(z[:,2]))+t.first,motion_rms_min_mean_max=extrema('motion_rms'),mean_RGB_effect_min_mean_max=extrema('delta'),native_seconds=info['native_time'],DLSS5_record_SHA256=log['records'],intermediate_SHA256=log['sha256'],clip_SHA256=receipt['prores'])
 write(lab/(k+'.json'),s)
 print('VERIFIED',k,t.frames,s['mean_luma_range'],s['frame_change_range'],'peak',s['largest_frame_change'],flush=True)
if __name__=='__main__' and len(sys.argv)>1:
 if sys.argv[1]=='--prints':write(lab/'prints.json',verify_plates())
 elif not sys.argv[1].startswith('--'):
  for k in sys.argv[1]:audit(k)
