"""Digital intermediate for the Edinburgh negative. One 48-bit display RGB frame
per actual camera exposure. Retains full-resolution TIFF/PNG proofs on request.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import ctypes as ct, os, sys, json, math, hashlib, time, argparse
import numpy as np, cv2
from itinerary import takes
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'.tools/exr'))
import OpenEXR as ex
if hasattr(ex,'set_global_thread_count'):ex.set_global_thread_count(3)
cv2.setNumThreads(2)
W,H=1920,1080
master=base/'cache'/'negatives'
master.mkdir(exist_ok=True,parents=True)
# Shutter angles in degrees. The arc past the low bus has a short gate,
# the distant spires a longer one. Aperture & circle of confusion are in Cycles.
angles=dict(zip('ABCDEFGHIJKLMN',[165,141,148,142,136,140,142,143,148,146,156,145,164,165]))
film=ct.CDLL(str(base/'cache'/os.getenv('ED_PROCESS','shutter.dll')))
pt=ct.c_void_p;num=ct.c_int;flo=ct.c_float
film.steady.argtypes=[num]*4+[pt]*8+[flo];film.steady.restype=None
film.expose.argtypes=[num]*5+[pt]*4+[flo]*3;film.expose.restype=None
def sha(a):return hashlib.sha256(a).hexdigest()
def vec(a):
 if a is None:return None
 assert a.flags.c_contiguous
 return a.ctypes.data
class Printer:
 def __init__(self,key,tag='Reel',threads=5,angle=None,strength=1.,grain=.8,couple=None):
  self.pool=ThreadPoolExecutor(threads);self.key=key;self.g=takes[key]
  self.tag=tag;self.path=base/'motion'/tag/key
  self.guide=base/'cache'/'takes'/tag/key
  self.texture=self.path/'DLSS5.json'
  rec=json.loads(self.texture.read_text('utf8'))
  self.log={row['frame']:row for row in rec['frames']}
  self.strict=tag=='Reel'
  self.bursts=round(threads*5)
  self.ranges=[(H*i//self.bursts,H*(i+1)//self.bursts)for i in range(self.bursts)]
  self.angle=angles[key] if angle is None else angle
  self.strength=strength;self.grain=grain
  self.couple=(.784 if key in 'HIJ'else .571) if couple is None else couple
  if self.strict:
   assert list(self.log)==list(range(self.g.first,self.g.last+1))
   assert all(row['backend']=='NVIDIA DLSS 5'and row['motion_rms']>0 and row['depth_extent'][0]<row['depth_extent'][1]for row in rec['frames'])
   assert [i for i,row in self.log.items() if row['reset']]==[self.g.first]
 def layer(self,gate,i):
  f=ex.File(str(self.guide/('%s%04d.exr'%(gate,i))))
  a=f.channels()['RGBA'].pixels
  assert a.shape==(H,W,4)and a.dtype==np.float32
  if gate=='Range':a=a[:,:,0].copy()
  assert np.isfinite(a).all()
  return a
 @lru_cache(4)
 def frame(self,i):
  path=self.path/('%04d.png'%i)
  if i<self.g.first or i>self.g.last or (not self.strict and not path.exists()):return None,None
  content=path.read_bytes()
  if i in self.log:assert self.log[i]['digest']==sha(content),i
  a=cv2.imdecode(np.frombuffer(content,np.uint8),cv2.IMREAD_COLOR)
  assert a.shape==(H,W,3)
  return a,self.layer('Range',i)
 def band(self,fn,*args):
  def task(ab):fn(W,H,*ab,*args)
  list(self.pool.map(task,self.ranges))
 def develop(self,i):
  a,za=self.frame(i-1);b,zb=self.frame(i);c,zc=self.frame(i+1)
  assert b is not None,i
  v=self.layer('Velocity',i)
  dur=np.empty((H,W,4),np.float32)
  amin=cv2.erode(zb,np.ones((17,17),np.uint8))
  final=np.empty((H,W,3),np.uint16)
  self.band(film.steady,*map(vec,(a,b,c,za,zb,zc,v,dur)),self.couple)
  self.band(film.expose,i,*map(vec,(dur,v,amin,final)),self.angle/360,self.grain,self.strength)
  return final
 def record(self):
  dest=master/(self.key+'.rgb48')
  part=dest.with_suffix('.part')
  g=self.g;t0=time.perf_counter()
  dp=hashlib.sha256()
  log=dict(shot=self.key,gate=self.angle,temporal=self.couple,strength=self.strength,grain=self.grain,
           records=sha(self.texture.read_bytes()),shutter=sha((base/'src'/'shutter.c').read_bytes()),frames=[])
  last=None
  with part.open('wb')as out:
   for i in range(g.first,g.last+1):
    t=time.perf_counter()
    developed=self.develop(i)
    dp.update(developed)
    out.write(developed)
    th=cv2.resize(developed,(320,180),interpolation=cv2.INTER_AREA).astype('f')/257
    lum=cv2.cvtColor(th,cv2.COLOR_RGB2GRAY)
    diff=float(np.mean(abs(th-last))) if last is not None else 0.
    if last is not None:assert diff>.007,'repeated frame '+str(i)
    last=th
    assert lum.max()>13 and lum.std()>6
    entry=[i,round(float(lum.mean()),4),round(float(lum.std()),4),round(diff,4),round(time.perf_counter()-t,4)]
    log['frames'].append(entry)
    if (i-g.first)%8==0:print('EXPOSE',self.key,*entry,flush=True)
  assert part.stat().st_size==W*H*6*g.frames
  log['sha256']=dp.hexdigest()
  part.replace(dest)
  dest.with_suffix('.json').write_text(json.dumps(log,indent=1),'utf8')
  print('READY',self.key,round(time.perf_counter()-t0,3),log['sha256'][:12],flush=True)
 def close(self):
  self.frame.cache_clear();self.pool.shutdown()
def proof(photo,f,path):
 t=time.perf_counter()
 frame=photo.develop(f)
 print('STRIP',photo.key,f,photo.angle,round(time.perf_counter()-t,3),frame.shape,flush=True)
 dest=base/'iterations'/(path+'-%s%04d.png'%(photo.key,f))
 cv2.imwrite(str(dest),(frame[:,:,::-1]>>8).astype('B'),[cv2.IMWRITE_PNG_COMPRESSION,2])
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('parts');p.add_argument('--tag',default='Reel');p.add_argument('--label',default='84-gate')
 p.add_argument('--angle',type=float);p.add_argument('--threads',type=int,default=5)
 p.add_argument('--mix',type=float);p.add_argument('--grain',type=float,default=.76);p.add_argument('--grade',type=float,default=1)
 opt=p.parse_args()
 for name in opt.parts.split(','):
  key=name[0];pic=Printer(key,opt.tag,opt.threads,opt.angle,opt.grade,opt.grain,opt.mix)
  if name[1:]:proof(pic,int(name[1:]),opt.label)
  else:pic.record()
  pic.close()
