"""A small, deterministic ensemble sampler for the Edinburgh cut. 48 kHz.
Articulations, measured delay & tuning are in the local player's notebook.
Positioning uses real mic pairs narrowed across the stage and two room returns.
"""
from catalog import chart,root,samples,read,sustain,short
from pathlib import Path
from functools import lru_cache
from math import sin,cos,pi,sqrt,exp,log2,ceil
from scipy.signal import butter, sosfilt, oaconvolve, fftconvolve
from scipy.io import wavfile
import numpy as np, json, re, random, os
from collections import defaultdict
R=48000
N=44*R
def blanks():return np.zeros((N,2),'f')
def filt(x,f=55,t='high',n=2):
 return sosfilt(butter(n,f,t,fs=R,output='sos'),x,axis=0).astype('f')
def db(a):return float(20*np.log10(max(1e-7,a)))
def rms(a):return float(np.mean(a**2)**.5)
def amps(db):return 10**(db/20)
def panvol(p):
 a=(p+1)*pi/4
 return np.array([cos(a),sin(a)],'f')*sqrt(2)
def insert(b,t,s):
 i=round(t*R)
 start=max(0,-i);end=min(len(s),len(b)-i)
 if end>start:b[i+start:i+end]+=s[start:end]
def env(t,knots):
 a,b=zip(*knots)
 return np.interp(t,a,b).astype('f')
def taper(x):
 return np.sin(np.clip(x,0.,1.)*1.57079633)**2
def write(name,x):
 dst=root/(name+'.wav')
 dst.parent.mkdir(exist_ok=True,parents=True)
 wavfile.write(dst,R,x.astype('f'))
def rough(name,x):
 print(name,'peak',round(db(np.max(abs(x))),2),'RMS',round(db(rms(x)),2),'corr',round(float(np.corrcoef(x[::6].T)[0,1]),3),flush=True)
def stats(tr):
 for k,x in tr.items():
  print('%-12s'%k,*['%3d'%round(db(rms(x[i*R:(i+4)*R]))) for i in range(0,44,4)],'peak %2.1f'%db(np.max(abs(x))))
@lru_cache(145)
def voice(file):
 r,s=read(samples/file)
 return r,s
# pan, HP, LP, stereo base, room return, gallery return
players={
 'fiddle':  (-.153,165,13900,.37,.27,.10),
 'cut':     (-.135,168,12700,.39,.30,.11),
 'viols':   (-.342,125,13900,.74,.15,.32),
 'violshort':(-.379,127,13500,.58,.189,.22),
 'pluck':   (-.037,29,6300,.27,.116,.047),
 'cello':   (.227,58,9500,.65,.223,.22),
 'reel':    (.227,63,10200,.57,.292,.11),
 'flute':   (.191,250,13300,.486,.23,.262),
 'pipe':    (.165,273,9800,.33,.269,.193),
 'horn':    (.316,64,7400,.58,.19,.36),
 'clarsach':(.399,95,14500,.482,.172,.253),
 'steel':   (-.431,154,14200,.33,.207,.085),
 'bell':    (-.32,80,5660,.68,.146,.65),
 'frame':   (.07,42,10700,.36,.212,.106),
 'rope':    (-.194,114,12000,.47,.246,.117),
 'thunder': (.006,26,4920,.52,.11,.22),
 'clap':    (.021,205,10500,.49,.348,.224),
 'shake':   (-.512,553,16000,.35,.284,.115),
 'ring':    (.458,441,14600,.36,.271,.126),
 'surf':    (.218,120,15300,.78,.179,.289)}
class Stage:
 def __init__(self,seed=1742):
  self.r=random.Random(seed)
  self.audio=defaultdict(blanks)
  self.players=json.loads(chart.read_text('utf8'))
  self.rr=defaultdict(int)
  self.log=[]
 def play(self,v,t,note=0,d=.54,a=.5,*,pan=None,which='',drift=0,detune=0,attack=None,release=None,curve=None,phase=0,shift=0,tight=.5,room=None,spare=False):
  if a<=.0001:return
  r=self.r
  stock=self.players[v]
  if v=='pipe' and not which:which='Stac' if d<.153 else 'Sus'
  if v=='steel' and not which:which='vl3' if a>.244 else 'vl2'
  if which:stock=[x for x in stock if re.search(which,x['name'],re.I)]
  if not stock:raise ValueError((v,note,which))
  pitch=note+r.uniform(-.416,.416) if note else 0
  near=min(stock,key=lambda x:abs(x['note']-pitch))['note']
  stock=[x for x in stock if x['note']==near]
  key=(v,which,near)
  self.rr[key]+=1
  x=stock[self.rr[key]%len(stock)]
  sr,wav=voice(x['rel'])
  sustained=v in sustain and 'Stac'not in x['name']
  # A real partial bow change uses a later stretch of the original bow,
  # with only a few ms shaping the onset. Keep the sample's own vibrato.
  correction=x['cents']*(.78 if note else 0)
  rate=2**((note-near+shift+(detune-correction)/100)/12)
  if phase:
   hit=phase;lead=min(.025,phase/rate)
  elif v=='surf':hit=x['peak'];lead=hit/rate
  elif v in sustain or v in short:
   hit=x['body']*(.68+.32*tight)+x['start']*(.32-.32*tight)
   lead=min(.255 if v=='viols' else .111,(hit-x['start']+.024)/rate)
  elif v in ('ring','shake'):hit=min(x['peak']*.77,x['body']+.059);lead=hit/rate
  else:hit=min(.027,x['body']*.81);lead=hit/rate
  offset=max(0,hit-rate*lead)
  if attack is None:
   attack=(.032 if v=='viols' else .013)if phase or offset>.013 else .0024 if v in sustain or v in short else .00044
  if release is None:
   release=(.113 if d>.33 else min(.056,d*.41)) if sustained else .04 if v in short else min(.18,d*.55)
  lead=max(0,(hit-offset)/rate)
  length=min((len(wav)/sr-offset)/rate,d+lead+release)
  count=int(length*R)
  if count<1:raise RuntimeError((v,note,offset,length))
  z=np.arange(count,dtype='f')/R
  elapsed=z-lead
  pos=z.astype('d')
  if drift:
   # a tiny scoop from the stopped finger, measured in cents
   pos+=drift/1731.23*.044*(1-np.exp(-pos/.044))
  pos=sr*(offset+rate*pos)
  i=np.minimum(pos.astype(int),len(wav)-2)
  frac=np.clip(pos-i,0,1).astype('f')[:,None]
  sound=wav[i]*(1-frac)+wav[i+1]*frac
  gate=taper(z/attack)*taper((length-z)/min(length*.51,release))
  if curve:gate*=env(elapsed/d,curve)
  ref=x['rms']
  if sustained or phase:
   left=max(0,int(lead*R))
   energy=rms(sound[left:left+int(max(.065,min(.69,d))*R)])
   ref=.22*ref+.78*max(.32*ref,energy)
  if v=='surf':
   gate*=taper(z/max(.25,lead*.41))
  if v in ('ring','shake','rope','thunder','frame','clap','surf'):ref=max(ref,.048*np.max(abs(sound)))
  gain=a/max(1.e-7,ref)
  p,_,_,wd,*_=players[v]
  if pan is not None:p=pan
  sound*=gate[:,None]*gain
  if sound.shape[1]>1:sound=sound*(.5+.5*wd)+sound[:,::-1]*(.5-.5*wd)
  insert(self.audio[v],t-lead,sound*panvol(p)[None,:])
  self.log.append([v,round(t,6),round(float(note),2),round(d,5),round(a,5),round(p,4),x['name'],round(rate,6),round(offset,5)])
 def stems(self):
  for v,a in self.audio.items():
   p,hi,lo,wd,sm,lg=players[v]
   a=filt(filt(a,hi),lo,'low')
   write('session/'+v,a)
  (root/'session/events.json').write_text(json.dumps(self.log,indent=0),'utf8')
  print(len(self.log),'events',len(self.audio),'tracks',flush=True)
def room(length,n,seed):
 # A small live stone room and a longer, diffused chapel return. The
 # early reflections share their arrivals between ears, not their angles.
 rg=np.random.default_rng(seed)
 ir=np.zeros((round(R*length*1.22),2),'f')
 for i in range(n):
  t=rg.uniform(.009,.068)*(.94 if length<1 else 1.7)
  p=rg.uniform(-.97,.97)
  coeff=panvol(p)*rg.choice([-1,1])*np.exp(-2.6*t/length)
  for a in (0,1):ir[round((t+.00044*p*(1-a*2))*R),a]+=coeff[a]
 ir/=np.linalg.norm(ir)*1.414
 t=np.arange(len(ir))[:,None]/R
 q=rg.normal(size=ir.shape).astype('f')
 diffuse=np.zeros_like(ir)
 for noise,t60,g in [(filt(q,660,'low'),1.133,.62),(filt(q,(660,3900),'bandpass'),.95,.664),(filt(q,3900),.62,.131)]:
  s=noise*(taper((t-.016)/.036)*np.exp(-6.91*t/(t60*length))).astype('f')
  diffuse+=s*(g/np.linalg.norm(s))
 return filt(filt((ir*.844+diffuse*.99)*2.27,140),8940,'low')
def listen(x,tau,n,seed):
 ir=room(tau,n,seed)
 y=blanks()
 for ch in range(2):
  q=(x[:,ch]*.72+x[:,1-ch]*.28)
  y[:,ch]=oaconvolve(q,ir[:,ch],mode='full')[:len(q)]
 return y
