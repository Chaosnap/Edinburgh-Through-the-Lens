"""Local sample map. Measure the attack, tuning & reference level of each note.
No pitch analysis of bells or percussion; tubular bells use the maker's notation.
"""
from pathlib import Path
import re, warnings, json, hashlib, math
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
from colours import grouped
from library import samples,root
from functools import lru_cache
warnings.simplefilter('ignore',wavfile.WavFileWarning)
chart=root/'players.json'
sustain={'fiddle','viols','cello','horn','flute','pipe'}
short={'cut','violshort','reel'}
def read(p):
 r,s=wavfile.read(p)
 f=float(2**(8*s.itemsize-1)) if s.dtype.kind=='i' else 1.
 s=s.astype('f')/f
 if s.ndim==1:s=s[:,None]
 if s.shape[1]>2:s=s[:,:2]
 return r,s
def analyse(s,r,v,nn):
 # Each sample has a different amount of room and pre-roll.
 q=s[:r*(4 if v in sustain else 3)].astype('d')
 q=sosfilt(butter(2,26,'highpass',fs=r,output='sos'),q,axis=0)
 n=round(r*.0035)
 P=np.reshape(q[:len(q)//n*n],(len(q)//n,-1))
 line=np.sqrt((P**2).mean(axis=1))
 H=np.max(line);idx=int(np.argmax(line));stop=idx+1
 start=float(np.argmax(line[:stop]>=H*(.041 if v in sustain else .048)))*n/r
 body=float(np.argmax(line[:stop]>=H*(.455 if v in sustain else .27)))*n/r
 knee=float(np.argmax(line[:stop]>=H*.70))*n/r
 peak=idx*n/r
 a=max(0,int((body-.008)*r))
 b=int(r*(body+(.278 if v in sustain else .123)))
 rms=float(np.mean(q[a:b]**2)**.5)
 if v=='surf':rms=H*.74
 cents=0.
 if nn and v!='bell':
  # Harmonic comb with the weight capped per partial, to cope with a
  # missing fundamental and upper partials of bowed strings.
  f=440*2**((nn-69)/12)
  cut=v in short or (v=='pipe' and len(s)<r)
  a=int((body+(.009 if cut else .021))*r)
  b=int((body+(.139 if cut else .31 if v in sustain else .485))*r)
  z=q[a:b].mean(1)
  spec=np.abs(np.fft.rfft(np.hanning(len(z))*z,n=65536))
  t=np.arange(-66,67)
  score=np.zeros_like(t,dtype='d')
  for k in range(1,9):
   c=k*f*2**(t/1200)
   val=np.interp(c*65536/r,np.arange(len(spec)),spec)
   score+=val**.81*k**-.25
  if np.max(score)>1e-8:
   w=np.maximum(0,score/score.max()-.57)**1.45
   cents=float(np.dot(t,w)/w.sum())
 return [round(x,6) for x in (start,body,knee,peak,rms,cents)]
def build():
 result={}
 for v,k,db,rows in grouped():
  players=[]
  for p,n,h in rows:
   file=samples/k/p
   assert file.stat().st_size==n
   assert hashlib.sha1(b'blob '+str(n).encode()+b'\0'+file.read_bytes()).hexdigest()==h
   r,s=read(file)
   match=re.search(r'_([A-G])(#?)([0-6])_',file.stem)
   nn=0 if not match else (12 if v=='fiddle' else 24)+12*int(match[3])+'C D EF G A B'.index(match[1])+len(match[2])
   start,body,knee,peak,rms,cents=analyse(s,r,v,nn)
   players.append(dict(name=file.stem,rel=file.relative_to(samples).as_posix(),note=nn,cents=cents,start=start,body=body,knee=knee,peak=peak,rms=rms,seconds=round(len(s)/r,5)))
  result[v]=players
  print(v,len(players),','.join('%d%+d/%d'%(u['note'],round(u['cents']),round(1000*u['body']))for u in players)if nn else ','.join(str(round(1000*u['peak']))for u in players),flush=True)
 chart.write_text(json.dumps(result,indent=1),'utf8')
if __name__=='__main__':build()
