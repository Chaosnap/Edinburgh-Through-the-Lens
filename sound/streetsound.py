"""Sound perspective and foley for the moving camera. Time offsets refer
to the 24 fps cut. Nothing here is presented as an Edinburgh field recording.
"""
from strath import *
from scipy.signal import resample_poly
from fractions import Fraction
from math import tau
from mixdesk import comp,band
import hashlib
street=blanks();roof=blanks();pub=blanks()
t=np.arange(N)/R
rng=np.random.default_rng(1742)
@lru_cache
def effect(code):
 f=root/'location'/('%04d.wav'%code)
 doc=json.loads(f.with_suffix('.json').read_text('utf8'))
 assert doc['digest']==hashlib.sha256(f.read_bytes()).hexdigest()and doc['license']=='CC0'
 return read(f)
def sound(bus,num,t0,start,dur,target,pan=0,speed=1.,lp=7000,hp=70,fade=(.26,.58),width=.78,peak=False,back=False,ride=None):
 sr,src=effect(num)
 data=src[round(sr*start):round(sr*(start+dur*speed))]
 if back:data=data[::-1]
 ratio=Fraction(R/(sr*speed)).limit_denominator(700)
 a=resample_poly(data,ratio.numerator,ratio.denominator,axis=0)
 a=filt(filt(a,hp),lp,'low')
 if a.shape[1]==2:a=(.5+width*.5)*a+(.5-width*.5)*a[:,::-1]
 time=np.arange(len(a),dtype='f')/R
 target+=({1290:-5.4,606:-6.2,574:-.8,2886:1.88,1204:-.73}.get(num,0))
 g=taper(time/fade[0])*taper((dur-time)/fade[1])
 norm=np.max(abs(a))if peak else rms(a)
 if isinstance(pan,tuple):
  x,y=pan;p=(x+(y-x)*time/dur+1)*pi/4
  pair=np.stack((np.cos(p),np.sin(p)),1)*sqrt(2.)
 else:pair=panvol(pan)
 if ride:g*=amps(env(time,ride))
 insert(bus,t0,a*pair*(g*amps(target)/norm)[:,None])
def air():
 # Sheltered passages / exposed bridge. The very low windbed continues
 # under the cuts so that the air is never switched on and off.
 for j,(a,b)in enumerate([(37,202),(163,964),(643,3287)]):
  x=band(rng.standard_normal((N,2),dtype='f'),a,b)
  mix=(.69,.38,.28)[j]
  x=x+(x[:,::-1]-x)*mix*.5
  gain=env(t,[(0,-29),(1.5,-31),(4.8,-34),(5.2,-39),(9,-45),(10.67,-42),(12.4,-30.4),(14.22,-42),(18,-49),(21,-49),(23,-57),(25,-63),(27,-61),(28.7,-46),(29.78,-34),(31.69,-39),(34.42,-43),(34.86,-47),(38.5,-49),(39,-34),(40.54,-30),(42,-39),(43.91,-56)])-(j*[3.32,4.33,7.6][j])
  flutter=env(t,list(zip(np.arange(0,45,.16),rng.uniform(-.8,.79,282))))
  street[:]+=x*(amps(gain+flutter)/rms(x))[:,None]
 # Idle engine, lengthening tyre contact with the road and brake release.
 tv=t-5.12
 vel=54.2-6*np.tanh(tv*3.6)+.26*np.sin(11.3*t)
 phase=np.cumsum(vel*tau/R)
 hum=(np.sin(phase)*.73+np.sin(phase*2)*.512+np.sin(phase*3+.9)*.297+np.sin(phase*4+1.5)*.174+np.sin(phase*8.001)*.078)
 level=env(tv,[(-1.06,0),(-.34,.019),(-.19,.464),(.04,.943),(.35,1),(.816,.765),(1.31,.43),(2.36,0.)])
 street[:]+=(level*hum*amps(-26.7))[:,None]*panvol(.41)
 wh=level*band(rng.standard_normal(N,dtype='f'),871,5383)
 wh/=rms(wh)*sqrt(44/2)
 street[:]+=(wh*amps(-36.47))[:,None]*panvol(.49)
def design():
 air()
 # Slight run-off under the lamps, not a literal downpour.
 sound(street,1290,-.28,17.3,10.3,-38.19,-.53,.887,6270,246,(.31,3.6))
 sound(street,1290,-.42,42.54,9.65,-39.21,.538,.779,4719,188,(.42,2.7))
 sound(street,574,-.61,21.164,5.12,-31.718,(.014,.73),.973,6964,68,(.58,1.047),.482)
 sound(street,574,3.61,5.02,2.855,-33.41,(.211,.709),.822,5172,57,(1.006,.713),.582)
 sound(street,574,4.13,3.01,3.675,-31.1,(.6,.83),.866,8171,115,(.818,.784),.73)
 sound(street,574,5.94,21.374,4.6,-37.3,(.647,-.142),.944,4961,117,(.779,1.406))
 sound(street,1290,7.19,32.,2.56,-43.1,-.48,.871,5402,151,(.312,.56))
 sound(street,574,13.63,1.58,3.311,-39.3,(.765,.332),1.06,4184,123,(.692,1.162))
 sound(street,1290,15.98,28.92,4.64,-40.82,-.518,.93,9261,209,(.793,1.016))
 # Echoing stone under the heel. Keep the steps behind the music.
 sound(roof,606,16.432,.386,2.72,-34.7,(-.39,-.098),.878,5168,84,(.18,.583))
 sound(roof,606,16.494,14.466,2.93,-36.2,(-.371,.135),.967,4530,71,(.96,.54))
 sound(roof,606,19.418,1.412,3.539,-34.2,(.016,-.327),.881,5861,57,(.447,1.24))
 sound(roof,1290,20.19,51.46,4.092,-39.39,.523,.727,8915,366,(.84,.726))
 # Unintelligible, overlapping walla. Warm sound escapes through the open
 # door before the cut, then recedes sharply when we turn down the lane.
 for start,rate,pan in [(41.2,1.001,-.54),(59.77,.926,.229),(70.742,.97,.391),(15.318,1.05,-.237)]:
  sound(pub,480,23.386,start,4.631,-39.77,pan,rate,2139,201,(1.328,.836),.519,ride=[(0,-7),(1.56,-4),(1.972,1.938),(3.789,.77),(4.222,-4)])
 sound(pub,1204,24.108,35.84,1.19,-21.7,.423,.961,8861,104,(.058,.316),peak=True)
 sound(pub,2886,25.354,.889,1.63,-22.04,-.14,.843,7824,348,(.101,.421),peak=True)
 sound(pub,1204,26.178,25.456,.94,-22.8,.171,.936,7864,148,(.135,.282),peak=True)
 sound(roof,1290,26.964,37.115,3.484,-40.96,-.51,.71,6824,287,(.439,.96))
 sound(roof,606,27.013,14.79,2.03,-36.984,(.284,.647),.878,3818,143,(.42,.819))
 # The square opens up. Ring a fourth below the high G, then let the echo
 # stay on the far side of the pend.
 church=Stage(1720)
 church.play('bell',29.532,50,4.8,amps(-34.6))
 church.play('bell',31.731,55,4.433,amps(-35.52),release=1.221)
 chime=filt(church.audio['bell'],4182,'low')
 street[:]+=chime*.62+listen(chime,3.66,28,153)*1.18
 sound(street,480,31.58,52.416,3.505,-40.87,.461,1.02,1112,246,(.734,1.105))
 sound(street,480,31.19,58.224,3.433,-40.6,-.151,.93,762,218,(.57,1.86))
 sound(roof,606,31.61,3.88,2.739,-37.4,-.15,.949,4311,92,(.887,1.05))
 sound(roof,1290,34.46,43.391,4.771,-40.32,.396,.646,7526,217,(.492,1.533))
 sound(street,574,37.937,24.217,4.481,-37.391,(.48,-.41),.724,2929,61,(1.136,1.523))
 sound(street,1290,38.119,57.123,5.8,-40.342,-.26,.8,7139,437,(1.38,2.209))
 mix=street+roof+pub+listen(roof,1.42,23,169)*.381+listen(pub,.796,16,213)*.237
 mix=filt(mix,30)
 mix=comp(mix,-26,2.81,.01,.168,.047)
 mix=comp(mix,-11.,10.,.002,.062,.012,True)
 mix*=taper(t/.181)[:,None]*taper((44-t)/1.35)[:,None]
 stats({'street':street,'close':roof,'bar':pub,'effects':mix})
 write('session/Street',mix);rough('premix',mix)
if __name__=='__main__':design()
