"""Architectural runoff maps. All channels are generated from openings and geometry.
Red: soot in the rain shadow, green: damp ledges, blue: oxidised metal and re-dressing.
There are no photographic inputs in this module.
"""
from pathlib import Path
import os,sys,math
import cv2,numpy as np
from craft import stable,cache,base
from scipy.ndimage import gaussian_filter
# Atlas extents for different construction packages. UV metre density only affects
# large masks. Fine relief is sampled from 3D texture coordinates in the material.
zones={
 'cross':(8,8,3350,3080,29),
 'closes':(3356,8,5850,3070,24),
 'civic':(5858,8,8186,3080,18),
 'cockburn':(8,3088,4920,5930,25),
 'market':(4928,3088,8186,5928,22),
 'mile':(8,5938,5110,8184,19),
 'station':(5120,5938,6800,8184,24),
 'kirk':(6810,5938,8184,8184,20)}
def noise(gen,h,w,sy,sx=None):
 if sx is None:sx=sy
 a=gen.normal(0,1,(max(2,round(h/sy)),max(2,round(w/sx)))).astype('f')
 return cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)
def runoff(w,h,pixels,features,ledges,pipes,baseZ,seed,strength):
 """A stained surface comes from local water sources and a damped gravity pass."""
 gen=np.random.default_rng(seed);p=pixels
 def rand(a=0,b=1):return gen.uniform(a,b)
 Y,X=np.ogrid[:h,:w];Z=(h-1-Y).astype('f')/p;X=X.astype('f')/p
 large=noise(gen,h,w,p*2.2,p*2.1)
 broken=noise(gen,h,w,.33*p,.44*p)
 pores=noise(gen,h,w,2,2)
 grit=noise(gen,h,w,.128*p,.12*p)
 drip=noise(gen,h,w,p*1.1,1.3)
 streak=noise(gen,h,w,2.25*p,p*.128)
 soft=large*.052+broken*.059+grit*.071+pores*.044
 head=(h-1)/p
 black=.146+soft+.059*streak+.029*drip
 organic=.02+np.zeros_like(black)
 ferric=grit*.018+pores*.012+broken*.023
 water=np.zeros_like(black)
 trace=np.zeros_like(black)
 shelter=np.exp(-np.maximum(0,head-Z)*rand(.45,1.55))*(.33+.07*streak)
 black+=shelter
 def deposits(k,z,qty,breadth=.08,red=0):
  xx=round(k*p);row=h-round(z*p)-1
  if not 0<=xx<w or not 0<=row<h:return
  r=max(1,round(p*breadth))
  water[row,xx]+=qty
  for j in range(-r,r+1):
   if 0<=xx+j<w:
    water[row,xx+j]+=qty*rand(.1,.8)/(1+.45*abs(j))
    trace[row,xx+j]+=red*rand(.5,1.3)/(1+.55*abs(j))
 def ledge(a,b,z,amt):
  row=h-round(z*p)-1
  if not 0<=row<h:return
  lo=max(int(a*p),0);hi=min(int(b*p)+1,w)
  if lo>=hi:return
  height=max(2,int(p*rand(.85,1.9)));r=min(row+height,h)
  d=np.arange(r-row,dtype='f')[:,None]/p
  black[row:r,lo:hi]+=amt*1.133*np.exp(-d*rand(2.78,5.18))
  organic[row:r,lo:hi]+=.11*amt*np.exp(-d*8)
  for j in range(int((hi-lo)/p*1.35)):deposits(rand(a,b),z,rand(.08,.6)*amt,rand(.02,.09))
 for z in ledges:ledge(0,w/p,z,rand(.36,.8))
 for l,z,r,top in features:
  ledge(l-.13,r+.13,z,rand(.35,.83))
  for x in [l-.08,r+.08]:
   deposits(x,z,rand(.27,.88),rand(.025,.105),rand(.0,.09))
   deposits(x,top,rand(.08,.46),.06,rand(.0,.035))
   edge=np.exp(-np.abs(X-x)*4)*np.exp(-np.maximum(0,np.maximum(z-Z,Z-top))*2)
   black+=rand(.04,.26)*edge
   organic+=rand(.02,.10)*edge
 for x in pipes:
  black+=np.exp(-np.abs(X-x)*4.7)*(.34+.10*broken)
  for k in np.arange(baseZ+.17,head-.1,rand(2.35,3.6)):deposits(x,k,rand(.44,1.37),.2,rand(.2,.74))
  organic+=np.exp(-np.abs(X-x)*2)*.55
 for j in range(int(w/p*1.5)):deposits(rand(0,w/p),head-.08,rand(.25,1.1),rand(.02,.19),rand(.01,.13))
 # Flow is slowly scattered, most stays in the vertical stream.
 loss=np.exp(-1/(rand(.85,1.72)*p))
 for i in range(1,h):
  for u,k in [(water,loss),(trace,loss*.988)]:
   row=u[i-1]
   u[i]+=row*(k-.035)
   u[i,1:]+=row[:-1]*.0175
   u[i,:-1]+=row[1:]*.0175
 moisture=cv2.GaussianBlur(water,(0,0),max(1,p*.058))
 mineral=cv2.GaussianBlur(trace,(0,0),max(1,p*.044))
 black+=(water*.273+moisture*.408)*(.91+drip*.38)
 black-=.21*np.maximum(0,water-.41)
 ferric+=mineral*(.85+.18*drip)
 foot=np.exp(-np.maximum(0,Z-baseZ-.1)*1.68)
 organic+=foot*(.4+.22*broken+.21*large+.095*grit)+moisture*.24
 black+=foot*(.14+.14*large)
 organic+=.07*broken+.044*pores
 black=np.clip((black+.07)*strength,0,.98)
 return np.clip(np.stack([ferric,organic,black],axis=2)*255,0,255).astype('uint8')
class Exposure:
 def __init__(self,key):
  self.key=key;self.x0,self.y0,x1,y1,self.res=zones[key]
  self.buf=np.zeros((y1-self.y0,x1-self.x0,3),np.uint8)
  self.rows=[];self.count=0;self.over=0
 def add(self,bounds,holes,sills,pipes,baseZ,seed,strength):
  x0,z0,x1,z1=bounds
  w=round((x1-x0)*self.res)+1;h=round((z1-z0)*self.res)+1
  if w<2 or h<2:return None
  best=None
  for i,(x,y,cap) in enumerate(self.rows):
   if x+w+6<self.buf.shape[1] and h+6<=cap and (best is None or cap<self.rows[best][2]):best=i
  if best is None:
   y=sum(k[2] for k in self.rows)
   if y+h+6>=self.buf.shape[0] or w+6>=self.buf.shape[1]:
    self.over+=1;return None
   best=len(self.rows);self.rows.append((0,y,h+6))
  x,y,cap=self.rows[best]
  self.rows[best]=(x+w+6,y,cap);self.count+=1
  features=[(a-x0,b-z0,c-x0,d-z0)for a,b,c,d in holes]
  a=runoff(w,h,self.res,features,[v-z0 for v in sills],[v-x0 for v in pipes],baseZ-z0,seed,strength)
  self.buf[y:y+h+6,x:x+w+6]=cv2.copyMakeBorder(a,3,3,3,3,cv2.BORDER_REPLICATE)
  return lambda u,z:((self.x0+x+3.5+(u-x0)*self.res)/8192,1.-(self.y0+y+3.5+h-1-(z-z0)*self.res)/8192)
 def save(self):
  print(self.key,'elevations',self.count,'spare rows',self.buf.shape[0]-sum(k[2] for k in self.rows),'overflow',self.over,flush=True)
  cv2.imwrite(str(cache/(self.key+'-weather.png')),self.buf,[cv2.IMWRITE_PNG_COMPRESSION,2])
def merge():
 P=np.zeros((8192,8192,3),np.uint8)
 for k,(x,y,u,v,r) in zones.items():
  src=cache/(k+'-weather.png')
  if src.exists():
   block=cv2.imread(str(src))
   if block.shape[:2]!=(v-y,u-x):raise ValueError('Rebuild '+k)
   P[y:v,x:u]=block
 dest=base/'materials'/'Runoff.png'
 tmp=dest.with_name('Building-Runoff.png')
 if not cv2.imwrite(str(tmp),P,[cv2.IMWRITE_PNG_COMPRESSION,2]):raise IOError(str(tmp))
 for retry in range(51):
  try:tmp.replace(dest);break
  except PermissionError:
   if retry==50:raise
   __import__('time').sleep(.3)
if __name__=='__main__':merge()
