"""The Flowers of Edinburgh · a new arrangement for the Waverley sequence.
Traditional Scottish reel in G, the Oswald / Chambers AABB family.
Entries are written to bars, not a time-stretched playback of a recording.
"""
from strath import Stage
from math import *
import numpy as np, random, json, sys
from library import root
r=random.Random(1708);U=r.uniform
P=Stage(1742)
play=P.play
# Each bar is two half-note pulses, eight quavers. After the fourth repeat
# there is a short tag, bass & fiddle resolving one beat after the first bell.
marks=np.cumsum([0]+[30]*4+[28]*8+[26]*16+[24]*8+[26]*4)/24
assert marks[4]==5.0 and marks[36]==952/24 and marks[-1]==44.
def T(b,i=0):
 return marks[b]+Q(b)*i
def Q(b):return (marks[b+1]-marks[b])/8
def n(b,i,v,p,d,a,late=0,**kw):
 # Note lengths are quavers but the human offset is measured in seconds.
 play(v,T(b,i)+late,p,d*Q(b),a,**kw)
def pickup(b,p1=67,p2=64,v='fiddle',a=.64):
 n(b,6.04,v,p1,.76,a,phase=.562,drift=-22,release=.033)
 n(b,7.12,v,p2,.801,a*.88,phase=.0,release=.037)
def roll(b,i,count,gain,flam=False):
 for j in range(count):
  v=gain*(.173+.827*(j/count)**1.23)*(.641 if j%2 else 1.08)
  t=i+j*.244
  which='hi.*vl2'if v<.27 else 'hi.*vl4'
  n(b,t,'rope',0,1.581,v,U(-.006,.002),which=which,shift=U(-.57,.57))
 if flam:
  n(b,i+count*.245-.17,'rope',0,2.7,gain*.48,which='low.*vl2')
  n(b,i+count*.245,'rope',0,3.4,gain*1.22,which='hi.*vl4')
def flare(b,i=0,a=.17,size=2.0):
 play('surf',T(b,i)+.019,0,1.75,a,which='1.5s' if size<1.6 else '2s',release=.85)
def boom(b,i,a=.58):
 n(b,i,'thunder',0,11,a,which='_v7_'if a>.5 else '_v5_',shift=U(-1.35,-.03),release=.416)
def opening():
 # Forth, then the waking street. The same high G and D reappear at the tail.
 play('bell',.228,55,4.9,.48,which='G#3',pan=-.40,release=1.21)
 play('bell',1.018,62,3.73,.257,which='D4',pan=.248,release=1.26)
 play('thunder',.207,0,2.364,.468,which='_v5_',shift=-2.17)
 for v,p,g,o in [('cello',43,.367,0),('cello',50,.169,.041),('viols',62,.212,.143),('viols',67,.154,.377),('horn',43,.122,.923)]:
  play(v,.163+o,p,4.589-o,g,phase=.646,attack=.762,release=.316,curve=[(0,.39),(.4,.602),(.74,1.),(.981,1.36),(1.04,.47)])
 # Little harp figure, answered by a stopped fifth over bowed D.
 for b,fig in ((0,[(2,55),(3,62),(4,67),(5,71),(6,74)]),(1,[(0,76),(2,74),(3,71),(4,69),(6,62)]),(2,[(0,48),(2,55),(3,60),(4,64),(5,67),(6,71),(7,74)]),(3,[(0,50),(1,57),(2,62),(3,66),(4,69)])):
  for i,p in fig:n(b,i,'clarsach',p,6.2 if i%2==0 else 4.924,(.242 if i%2==0 else .173)*U(.91,1.12),late=U(-.008,.012),pan=.356+U(-.117,.132))
 n(1,.04,'flute',74,2.6,.353,drift=-39,release=.101)
 n(1,2.91,'flute',76,.87,.19,phase=.33)
 n(1,4.07,'flute',74,1.42,.36,phase=.446)
 n(1,5.743,'flute',71,.432,.203,phase=.511)
 n(1,6.206,'flute',69,1.47,.272)
 n(2,.033,'flute',67,3.943,.336,drift=-26)
 for i,p,g in [(0,48,.236),(4,55,.261),(6,48,.198)]:
  n(2,i,'reel',p,2.71,g,detune=-3)
 for i,p,g in [(0,38,.498),(2,45,.327),(3.297,50,.157),(4,50,.477)]:
  n(3,i,'reel',p,2.43,g,detune=3)
 for p in [50,62]:n(3,0,'violshort' if p==62 else 'cello',p,3.718,.268)
 n(2,.037,'pluck',36,6,.44)
 n(3,.04,'pluck',38,6,.537)
 for b,i,g in [(2,0,.329),(2,4,.219),(3,0,.452),(3,3,.147),(3,4,.372)]:
  n(b,i,'frame',0,5.4,g,which='L_Hit_v3',shift=U(-1.5,0))
 roll(3,2,16,.33)
 flare(4,0,.143)
 pickup(3,a=.693)
 n(3,6.147,'cut',67,1,.264,.004)
 n(3,7.16,'cut',64,1,.231)
# dashes are extensions. Upper case begins on middle C. F is always sharp.
strains=(
 ('D-DEG-GA','BGBdcBAG','FGFEDEFG','AFdFE-GE','D-DEG-GA','BGBdefge','dcBAGFGA','B-G-G-GE'),
 ('D-DEG-GA','BGBdcBAG','FGFEDEFG','AFdFE-GE','D-DEG-GA','BGBdefge','dcBAGFGA','B-G-G-d-'),
 ('g-gdgbag','f-fdfagf','e-efgfed','B-e-e-ge','dBGBd-d-','edefg-fe','dcBAGFGA','B-G-G-d-'),
 ('g-gdgbag','f-fdfagf','e-efgfed','B-e-e-ge','dBGBd-d-','edefg-fe','dcBAGFGA','B-G-G-DB'))
mapping=dict(zip('CDEFGABcdefgab',[60,62,64,66,67,69,71,72,74,76,78,79,81,83]))
def nextnote(h):
 scale=[v+sh for v in (60,62,64,66,67,69,71)for sh in (-12,0,12,24)]
 return min(v for v in scale if v>h)
def phrase(text):
 m=[]
 for i,char in enumerate(text):
  if char=='-':m[-1][-1]+=1
  else:m.append([i,mapping[char],1])
 return m
def bow(section,j):
 b=4+8*section+j
 q=Q(b)
 fig=phrase(strains[section][j])
 s=section
 gain=[.874,.932,.842,1.024][s]
 # The fiddle, sometimes in thirds with the low strings, plays through.
 # Alternate upbow, lifted downbow and stroked slurs. A few Scots snaps
 # and crushed ornaments keep the repeats different.
 def pos(i):
  lag=([.104,.074,.121,.052][s]if i%2 else 0.)
  if (s,j,i)in [(1,4,3),(2,0,7),(3,2,3),(1,2,1),(0,1,5)]:lag=-.282
  return i+lag
 for ix,(i,h,d) in enumerate(fig):
  down=i%4==0
  dt=pos(i)+U(-.027,.025)
  duration=pos(i+d)-pos(i)
  accent=[1.14,.735,.916,.778,1.035,.771,.96,.817][i]*U(.938,1.05)
  if d>1:accent*=1.036
  if j==7 and i>=6:accent*=.881
  if s==2 and j in (0,1,2,3):accent*=.778
  a=accent*gain
  up=(not down and ((i+2*j+s)%3==1 or (j==7 and i==2)))
  glide=(ix and not down and not up and (i%2 or j==6))
  ph=U(.226,.804)if glide else 0.
  length=(.934 if not up or d>1 else .831)*duration
  n(b,dt,'fiddle',h,length,a*(.61 if up else .84),phase=ph,release=.047 if d>1 else .034,drift=U(-27,-8)if down else U(-6,3),detune=U(-3.6,2.5))
  if not glide:
   n(b,dt,'cut',h,min(1.53,length+.191),a*(.494 if up else .274),U(-.011,.007),detune=U(-4,4),shift=.018)
  # A quiet open or stopped double string on accented bow strokes.
  if (i in (0,4) and j in (0,4,7))or(s in (1,3) and i==0):
   low={0:55,1:57,2:57 if s<2 else 59,3:62,4:55,5:55,6:55,7:62}[j]
   n(b,dt,'cut',low if s<2 else low+12,min(1.941,d*1.177),.221*accent,-.009,pan=-.297,detune=-5)
  if (s,j,i)in {(0,0,4),(0,3,4),(1,0,0),(1,2,4),(1,4,4),(1,5,6),(2,0,0),(2,1,0),(2,2,2),(2,5,4),(3,0,2),(3,2,0),(3,4,6),(3,6,2),(3,7,2)}:
   n(b,dt-.27,'fiddle',nextnote(h),.257,.417,phase=.487,release=.014,attack=.006)
  if (s,j,i)in {(1,0,4),(1,3,4),(2,2,0),(3,5,4)}:
   # Light cut above a held note.
   n(b,dt+.792,'cut',nextnote(h),.381,.358,-.007,release=.024)
  # Wooden pipe takes a few replies in the second strain and the high tune
  # on entry to the bar. Keep a few breaths between pairs of phrases.
  if s==0 and (j in (4,5)or(j==6 and i<4)):
   n(b,dt,'flute',h+12,length,.197*accent,.014,phase=.304 if glide else 0,detune=4.7,release=.043)
  if (s==1 and j in (0,1,4,5,6,7)) or (s==2 and j not in (4,))or(s==3 and j in (0,1,4,5,6,7)):
   if i==7 and j in (3,6)and s in [1,2]:continue
   vol=[0,.289,.427,.291][s]*accent
   high=h+12 if s==1 and not(j==5 and i>=4 or j==6 or j==7 and i==6)else h
   n(b,dt,'pipe',high,max(.421,length-.031),vol,U(.004,.018),which='Sus' if glide or down or d==2 else 'Stac',detune=U(1.1,4.3),release=.036,drift=-17 if down else 0)
  if s==3 and (j in (0,1,2,3)or i%2==0):
   n(b,dt,'violshort',h-12 if h>=67 else h,1.18*length,.29*accent,-.009,detune=-3.4)
  if s==2 and j==4:
   n(b,dt,'flute',h,length,.394*accent,.006,phase=.31 if i==2 else 0)
# half-bar, chord, bass. The low G and D drones give way to Em on the ascent.
harm=[
 ('G G','G C','D D','D D','G G','G C','G D','G D'),
 ('G G','G C','Bm D','D D','Em G','G C','G D','G D'),
 ('G G','D D','Em Em','Em C','G G','C C','G D','G D'),
 ('G G','D D','Em Em','Em C','G G','C C','G D','G D')]
voices={
 'G':(31,[50,55,59,62,67,71]),'D':(38,[50,54,57,62,66,69]),
 'Em':(28,[52,55,59,64,67,71]),'C':(36,[48,55,60,64,67,72]),'Bm':(35,[47,54,59,62,66,71])
}
def floorboards(section,j):
 s=section;b=4+8*s+j;q=Q(b)
 h=harm[s][j].split()
 for half in range(2):
  rootm,notes=voices[h[half]]
  i=4*half
  if j==7 and i==4:i=6
  alt=half and h[0]==h[1]
  bass=({31:38,28:35,36:31,38:33}.get(rootm,rootm)if alt and j%3!=1 else rootm)
  big=(not i and j in [0,4,7]) or s==3
  volume=[.91,1.09,.818,1.26][s]
  if j==7 and i==6:volume*=.63
  if i!=6 or s in [1,2]:
   n(b,i,'pluck',bass,3.782 if i!=6 else 1.875,.601*volume*(1.108 if big else .959),U(-.008,.008),release=.082)
  middle=bass+12
  n(b,i,'reel',middle,2.631,.402*volume,U(-.009,.006),detune=-4.6,pan=.12)
  if i==6:continue
  n(b,i+2.01,'reel',notes[1 if half else 0],1.519,.239*volume,U(.002,.013),detune=1)
  if (s and j%2==0)or s==3:
   n(b,i+3.12,'reel',notes[0 if half else 1],1.17,.184*volume,-.006)
  # The strumstick is narrow and percussive: stagger each string and
  # lift the fingers before the return stroke.
  punch=[.845,1.008,1.153,1.111][s]
  for beat,inds,weight,dur in [(0,[0,1],.95,2.037),(2,[1,2,3,4],1.,1.079),(3.127,[4,3],.431,.796)]:
   for z,o in enumerate(inds):
    n(b,i+beat,'steel',notes[o],dur,punch*weight*U(.158,.197),.004+z*.009+U(-.003,.003),pan=-.417+U(-.08,.07),shift=U(-.046,.042),release=.066)
  if s in (1,3) or (s==0 and j>=4):
   for o in [2,3]:
    n(b,i+2.11,'violshort',notes[o],1.483,.175*volume,U(-.02,.012),release=.053,detune=3)
  if (s in (0,2) or j%2==0):
   for lag,k in [(0,1),(1.15,3),(2.02,4),(3.121,3 if half else 5)]:
    n(b,i+lag,'clarsach',notes[k],4.37 if lag==0 else 2.841,U(.14,.211)*volume,U(.004,.013),pan=.398+U(-.07,.08))
 # Slow contrary motion behind the band, especially as we leave the stair.
 if s==0 and j in (0,2,4,6)or s==1 and j in (0,2,4)or s==2 and j==6:
  loops=[[50,55],[50,57],[50,57],[52,57],[50,55],[48,55],[50,55]]
  for v,p,w in [('cello',loops[j][0],.177),('viols',loops[j][1]+12,.119)]:
   if s==1 and j==4:p=52 if v=='cello' else 67
   if j==6 and v=='viols':p=62
   n(b,0,v,p,13.7 if j!=6 else 7.3,w,phase=.411,attack=.274,release=.483)
 if s==3 or(s==2 and j in (5,6,7)):
  for half in range(2):
   rootm,notes=voices[h[half]]
   if s==3 and j==7 and half:continue
   p=[59,57,55,55,62,60,59,55][j]
   if j==6 and half:p=57
   if j==7 and half:p=54
   gain=.335 if s==3 else .209
   n(b,4*half,'horn',p,4.149,gain,late=.019,release=.159,detune=1.2,phase=.218 if half else .0)
   n(b,4*half,'cello',rootm+12,3.714,gain*.89,late=-.004,phase=.376 if half else 0,release=.154,detune=-.8)
   if s==3:
    n(b,4*half,'viols',notes[3]+12,4.027,.177,late=.006,phase=.692,attack=.093,release=.148)
 if s==1 and j==7:
  n(b,4,'clarsach',67,5,.367)
  n(b,6,'clarsach',74,4,.322)

def feet(s,j):
 b=4+8*s+j
 energy=[.821,1.034,.883,1.112][s]*(.914+(.14 if j in (0,4,6)else 0.))
 accents=[(0,1.04),(1.11,.211),(2,.496),(3.115,.291),(4,.879),(5.12,.294),(6,.462),(7.1,.347)]
 if j in (1,5):accents=[(0,.982),(1.108,.189),(2.08,.508),(3.033,.671),(4,.192),(5.12,.591),(6.015,.553),(7.09,.287)]
 if s in [1,3]and j in (2,6):accents=[(0,1.124),(1.518,.212),(2,.348),(3,.789),(4,.313),(5.017,.317),(6.114,.854),(7.095,.318)]
 if j==7:accents=[(0,.995),(2.019,.949),(4,1.158)]
 for i,g in accents:
  side=('S'if g<.376 or (i in(2,6)) else 'L')
  how=('HitMuted'if g<.731 else 'Hit')+('_v3'if g>=.31 else '_v2')
  n(b,i,'frame',0,2.858 if g<.5 else 4.13,energy*g*.686,U(-.008,.005),which=side+'_'+how,shift=U(-1.62,-.32) if side=='L' else U(-.4,.72),release=.043)
  if s in(1,2,3) and g>.936:
   n(b,i,'frame',0,2.935,energy*g*.273,U(.011,.025),which='S_Hit_v3',shift=U(.52,1.5))
 # The two and four are thrown from side to side on the rope snare.
 for i in ([2]if j==7 else [2,6]):
  if s==2 and j in (0,1,2,3):mode='sidestick'
  else:mode='low.*vl3' if s==0 and j<4 or s==2 else 'hi.*vl4'
  z=(.233 if i==2 else .282)*energy
  if j in [3,6]and i==6:
   n(b,i-.207,'rope',0,1.684,z*.503,which='hi.*vl2')
  n(b,i+.045,'rope',0,3.13,z,U(-.006,.006),which=mode,shift=U(-.83,.38))
  if s>=2 or s==1 and j>=4:
   for k in range(3 if s==2 else 2):
    n(b,i,'clap',0,2.6,(.107 if s==2 else .083)*energy*U(.67,1.19),late=U(-.016,.036),pan=[-.526,.36,.037][k],shift=U(-1.43,1.1))
  if s and j!=7:
   n(b,i+U(-.063,.014),'ring',0,4.285,.073*energy,U(-.009,.004),which='Hit_v2',shift=U(-1.167,.417))
 if j not in [0,7] and s!=2:
  for i in ([1.29,3.053,5.221,7.045]if j%2 else[3.12,5.211,5.579,7.146]):
   n(b,i,'rope',0,1.684,.064*energy*U(.69,1.20),which='hi.*vl2' if s>=1 else 'stick',shift=U(-1.,1.))
 if s or j>=2:
  for i in range(8 if j!=7 else 4):
   g=(.044 if i%2 else .088)*energy
   if s==2 and j<2:g*=.67
   n(b,i+(.071 if i%2 else 0),'shake',0,2.172,g*U(.7,1.1),which='1U' if i%2 else '1D',shift=U(-.77,1.21),release=.05)
 if (j==0 or (j==4 and s not in (2,))) or (s==3 and j in [2,6,7]):
  boom(b,0,.804*energy if j in(0,7) else .594*energy)
 if j==7:
  if s in [0,2]:roll(b,4,15,.342 if not s else .439)
  if s==1:
   n(b,4,'ring',0,4,.154,which='Roll_v2',release=.16)
  if s==3:
   for i in(0,2,4):
    n(b,i,'rope',0,2.56,.337,which='hi.*vl4')
    n(b,i,'ring',0,4.3,.118,which='Hit_v2')
 if s==3 and j==6:roll(b,6,8,.23)
 if s==1 and j==3:roll(b,6.5,6,.271)
 if (s,j) in [(1,0),(2,0),(2,6),(3,0),(3,3)]:flare(b,0,.191 if s==3 else .114,2 if s in(1,2)else 1.5)
def coda():
 # A final G in multiple octaves, short bow, then the unhurried release
 # of the hall, tubular bells and the little harp response.
 b=36
 boom(b,0,1.047)
 flare(b,.03,.214,1.5)
 n(b,0,'frame',0,6,.719,which='L_Hit_v3')
 n(b,0,'rope',0,3.9,.356,which='hi.*vl4')
 n(b,0,'ring',0,7.1,.141,which='Hit_v2')
 n(b,.032,'pluck',31,9,.857)
 for v,h,g,s in [('cello',43,.446,1.236),('cello',50,.297,1.04),('viols',67,.268,1.07),('viols',74,.253,1.116),('horn',55,.461,1.177),('horn',59,.246,.944),('fiddle',79,.642,.823),('flute',79,.409,.88),('pipe',67,.278,.87)]:
  play(v,T(b)+U(-.02,.025),h,s,g,release=.31,phase=.332 if v=='viols' else .0,drift=-16 if v=='fiddle' else 0,curve=[(0,1.),(.27,.83),(.674,.568),(.89,.25),(1.17,0.)])
 for v,h in [('reel',43),('reel',50),('violshort',59),('violshort',62),('cut',67),('cut',79)]:
  n(b,.014,v,h,3.1,.41 if h<=50 else .284,U(-.021,.008))
 for k,h in enumerate([50,55,59,62,67,71]):
  n(b,0,'steel',h,8.8,.237,.012*k)
 play('bell',T(b)+.045,55,3.621,.495,which='G#3',release=1.3)
 play('bell',T(b)+.667,74,3.217,.146,which='D4',release=1.33,pan=.297)
 for k,(h,vel) in enumerate([(55,.209),(62,.178),(67,.26),(71,.221),(74,.199),(79,.218)]):
  play('clarsach',T(b)+.714+.141*k+.009*k*k,h,2.366,vel,pan=.376-.088*k,release=.81)
def perform():
 opening()
 for s in range(4):
  for j in range(8):
   bow(s,j);floorboards(s,j);feet(s,j)
  print('strain',s,len(P.log),flush=True)
 coda()
 P.stems()
 (root/'session/bars.json').write_text(json.dumps([dict(bar=i,frame=round(t*24)+1,time=round(float(t),6),name=['Entrance','Fiddle','Close','Amber','Kirk','Toll'][0 if i<4 else min(5,1+(i-4)//8)])for i,t in enumerate(marks[:-1])],indent=1),'utf8')
if __name__=='__main__':perform()
