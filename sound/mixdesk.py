"""Re-recording desk for The Flowers of Edinburgh. 48 kHz floating-point stems.
Write 'Music', 'Street' and a separate print master. Changes to balance never
require re-sampling instrumental takes.
"""
from strath import *
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from scipy.signal import peak_prominences,resample_poly,lfilter
from scipy.io import wavfile
import sys
time=np.arange(N,dtype='f')/R
def gaincurve(v,points):
 return v*amps(env(time,points))[:,None]
def comp(x,knee=-16,ratio=2.5,atk=.011,rel=.172,win=.036,limit=False):
 # Feed-forward linked stereo compressor using a short peak-hold and
 # slow gain recovery. Smooth the logarithmic gain before it touches audio.
 if limit:
  e=np.max(abs(x),axis=1)
  e=maximum_filter1d(e,int(win*R))
 else:
  e=np.sqrt(np.maximum(1.e-12,uniform_filter1d(np.mean(x**2,axis=1),int(win*R))))
  e=maximum_filter1d(e,max(1,int(rel*R*.36)))
 excess=20*np.log10(e+1.e-7)-knee
 soft=.4 if limit else 3.
 g=np.where(excess>soft,excess,np.maximum(0,excess+soft)**2/(4*soft))
 g*=1-1/ratio
 tail=np.exp(-1/(rel*R))
 delayed=lfilter([1-tail],[1,-tail],g)
 g=np.maximum(g,delayed).astype('f')
 g=uniform_filter1d(g,round(R*atk))
 return x*amps(-g)[:,None]
def cut(x,f,slope=2):return filt(x,f,'low',slope)
def band(x,lo,hi):return filt(x,(lo,hi),'bandpass',1)
def balance(v,x):
 if v=='fiddle':
  x-=.218*band(x,2400,5350)
  x+=.098*band(x,361,1135)
  x=comp(x,-3.,2.13,.009,.073,.042)
 if v=='pipe':
  x-=.147*band(x,2010,4190)
  x=comp(x,-11.,1.88,.008,.051,.036)
 if v=='steel':x-=.137*band(x,1260,3810)
 if v=='bell':x+=.125*cut(x,930)
 if v in ('thunder','frame'):x+=.133*band(x,63,103)
 if v=='horn':x+=.203*band(x,520,1770)
 if v=='reel':x+=.127*band(x,140,294)
 return x
trim={'bell':-4.3,'fiddle':-2.03,'pipe':-1.7,'frame':-1.43,'cut':-.98,'steel':.35,'reel':1.1,'pluck':1.45,
'clarsach':.66,'thunder':1.32,'cello':.5,'flute':-.39,'viols':.72,'horn':-.42,'rope':.63,
'ring':-.46,'clap':.82,'shake':-.96,'surf':-.8,'violshort':-.23}
def stem(dest):
 sr,a=wavfile.read(root/(dest+'.wav'))
 assert sr==R and a.shape==(N,2)
 return a
def music():
 hall,room,bandmix=blanks(),blanks(),blanks()
 for v,p in players.items():
  audio=balance(v,stem('session/'+v))*amps(trim.get(v,0))
  # First pass across the bridge led by fiddle, answer on whistle,
  # a smaller ensemble in the bar, then a full sound in the square.
  rides={
   'fiddle':[(5,0),(11.11,0),(11.52,-1.2),(13,0),(14.2,-.38),(14.37,-4.1),(16.49,-3.6),(16.59,0),(18.63,0),(18.70,-4.2),(22.49,-2.21),(22.9,-1.86),(23.22,-2.26),(25.55,-.21),(27.66,1.5),(30,.1),(32,-.32),(36,-1.6),(38,-.32)],
   'pipe':[(14,2.49),(18.7,1.8),(21.5,1.3),(22.82,1.21),(23,2.37),(25.1,1.67),(27.2,-1.49),(31.49,1.26),(31.7,.48),(33,.1),(36,1.16)],
   'clarsach':[(0,2.1),(3.15,1.67),(5,1.12),(18,.87),(22.6,.52),(23.14,3.22),(27.14,2.87),(27.5,.12),(38,0),(40,2.72)],
   'horn':[(0,1.72),(3,1.86),(5,0),(28,.55),(31.4,1.03),(32.12,1.233),(41,1.42)],
   'cello':[(0,-3),(2,0),(5,0),(31,0),(32,.76)],
   'viols':[(0,-3),(3,-1),(4,.8),(6,0),(30,.5),(31.4,3.14),(35,2.21),(38,2.96)],
   'steel':[(0,1.86),(14,2.35),(21,1.9),(25,3.21),(28,1.33),(32,.49)],
   'rope':[(0,-.42),(11,0),(14,1.7),(20,2.16),(23,.27),(27,1.68),(31,1.12),(36,1.81)],
   'ring':[(5,0),(14,1.21),(22,1.6),(28,0),(31,1.14)],
   'clap':[(16,2),(22,3),(24,4.27),(27,3.22),(29,2.14)],
   'frame':[(0,-.97),(12,-.41),(14.29,1.32),(22.2,.8),(22.93,-5.57),(26.9,-3.21),(27.36,.86),(32,1.1)],
   'thunder':[(0,-.12),(5,-.7),(14,1.25),(22,-.35),(22.96,-5.4),(28,-.84),(30.5,0),(31.65,2.12),(34,1.42)],
   'pluck':[(10,.7),(18,1.46),(22.9,-.29),(23.34,-4.6),(26.6,-3.67),(27.03,.71)],
   'reel':[(0,.9),(14,.31),(22.8,-1.3),(23.1,-5.33),(26.9,-3.21),(27.36,.4),(33,.82)]}
  if v in rides:audio=gaincurve(audio,rides[v])
  bandmix+=audio
  room+=audio*p[-2];hall+=audio*p[-1]
 early=listen(room,.761,13,1894);chapel=listen(hall,2.528,22,1879)
 rough('dry',bandmix);rough('short',early);rough('long',chapel)
 early=gaincurve(early,[(0,-1.04),(4,-2.67),(5,-6.41),(14,-6.4),(17,-7.14),(22,-6.17),(23,-8.25),(27,-7.81),(30,-6.14),(32,-4.63),(38,-4.29),(39.68,-3.42),(40.6,-.143)])
 chapel=gaincurve(chapel,[(0,.08),(3,-1.86),(5,-6.19),(13,-5.7),(14,-7.11),(22,-6.51),(23,-9.87),(27,-9.92),(28,-6.73),(31,-4.43),(32,-3.37),(37,-3.49),(39,-2.57),(40,.09)])
 wet=bandmix+early+chapel
 wet=filt(wet,27)
 wet+=.063*cut(wet,141)+.047*(wet-cut(wet,6281))
 wet=gaincurve(wet,[(0,-20.47),(2.6,-20.3),(4.1,-19.2),(4.95,-19.85),(14.1,-19.85),(14.3,-20.08),(22.77,-20.09),(23.22,-19.58),(29.89,-19.48),(30.77,-20.47),(38.99,-20.28),(39.85,-20.91),(40.1,-20.6),(42,-17.9),(44,-17.6)])
 wet=gaincurve(wet,[(0,-3.72),(2.53,-2.64),(4,-.14),(5,0),(14,.86),(14.472,.49),(22,.19),(22.965,-.85),(24.9,-1.2),(27.1,.237),(30,.412),(31.7,1.16),(35,1.08),(39,1.24),(40.21,-.33),(42,-1.41)])
 wet=comp(wet,-17.97,1.476,.016,.181,.061)
 wet*=taper(time/.058)[:,None]*taper((44-time)/.818)[:,None]
 write('session/Music',wet);rough('music',wet)
 return wet
def final(m,fx=None,level=3.58):
 x=m*amps(level)
 if fx is not None:x+=fx*amps(-.48)
 x=comp(x,-12.65,1.84,.015,.116,.029)
 x=comp(x,-1.48,64,.002,.096,.011,True)
 rough('mix',x)
 assert np.isfinite(x).all()and np.max(abs(x))<.997
 write('session/Master',x)
 return x
if __name__=='__main__':
 desk=stem('session/Music') if '--recall'in sys.argv else music()
 final(desk,None if '--street'not in sys.argv else stem('session/Street'))
