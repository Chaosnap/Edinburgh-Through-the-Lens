"""Make an independent conform kit. Each source is a clean handle-free graded shot.
This script runs with system Python, never inside Blender.
"""
from cut import base,track,run,names,takes,reels
import hashlib,json,subprocess,sys
import numpy as np
from pathlib import Path
dest=base/'output'/'edit'
footage=dest/'Footage'
def tag(k):return k+' - '+takes[k].name
def movie(k):
 p=footage/(tag(k)+'.mov')
 index=base/'logs'/(p.stem+'-master.json')
 v=json.loads((reels/(k+'.json')).read_text('utf8'))
 if p.exists() and index.exists():
  previous=json.loads(index.read_text('utf8'))
  if not previous['audio'] and previous['sequence'][0]['negative']==v['sha256']:
   digest=hashlib.sha256(p.read_bytes()).hexdigest()
   if digest==previous.get('prores'):
    print('EXISTING',k);return
 run(k,p,'master',False,True,3)
 previous=json.loads(index.read_text('utf8'))
 previous['prores']=hashlib.sha256(p.read_bytes()).hexdigest()
 index.write_text(json.dumps(previous,indent=2),'utf8')
def audio():
 from scipy.io import wavfile as wav
 sound=dest/'Sound'
 sound.mkdir(exist_ok=True,parents=True)
 def channel(fname):
  rate,data=wav.read(base/'sound'/'session'/(fname+'.wav'))
  assert rate==48000 and data.shape==(2112000,2)and data.dtype==np.float32
  return data.astype('d')
 music=channel('Music')*10**(3.58/20);street=channel('Street')*10**(-.48/20)
 dry=music+street;ref=channel('Master')
 # Recover the linked stereo bus gain once, preserve the printed mix at unity.
 factor=np.sum(ref*dry,axis=1,keepdims=True)/np.maximum(1.e-18,np.sum(dry*dry,axis=1,keepdims=True))
 assert np.min(factor)>=-1.e-3 and np.max(factor)<1.002
 out=np.zeros_like(ref)
 for key,v in [('Reel',music),('Street',street)]:
  stem=(v*factor).astype('f')
  wav.write(sound/(key+'.wav'),48000,stem)
  out+=stem
  print('STEM',key,float(abs(stem).max()))
 rate,j=wav.read(track)
 assert rate==48000 and j.dtype==np.int32
 err=out-j.astype('d')/(2**31)
 result=dict(residual_dBFS=float(20*np.log10(np.sqrt(np.mean(err**2)))),peak_diff=float(abs(err).max()),samples=len(err),sample_rate=rate,channels=2)
 print('SUM',result)
 assert result['residual_dBFS']<-120
 (base/'logs'/'sum.json').write_text(json.dumps(result,indent=2),'utf8')
 subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(sound/'Reel.wav'),'-ar','48000','-c:a','flac','-compression_level','9','-sample_fmt','s32','-bits_per_raw_sample','24','-metadata','title=The Flowers of Edinburgh','-metadata','album=Edinburgh Through the Lens','-metadata','composer=Traditional Scottish reel','-metadata','comment=Instrumental arrangement for the Waverley Bridge film','-metadata','genre=Soundtrack',str(dest.parent/'The Flowers of Edinburgh - Music.flac')],check=True)
def titles():
 from letterpress import End
 from PIL import Image
 folder=dest/'Titles'
 folder.mkdir(exist_ok=True,parents=True)
 e=End()
 def write(name,a):
  Image.fromarray(np.clip(a+.5,0,255).astype('B')).save(folder/(name+'.png'))
 write('Paper',e.paper+np.random.default_rng(1893).standard_normal((1080,1920,1),dtype='f')*.665)
 write('Black',np.zeros_like(e.paper))
 for name,rgb,alpha in [('Thistle',e.gold,e.small),('Edinburgh',e.ivory,e.big)]:
  page=np.zeros((1080,1920,4),'f')
  page[e.region]=np.dstack((rgb,255.*alpha))
  write(name,page)
if __name__=='__main__':
 if '--kit'in sys.argv:audio();titles()
 if len(sys.argv)>1 and not sys.argv[1].startswith('-'):
  for k in sys.argv[1]:movie(k)
