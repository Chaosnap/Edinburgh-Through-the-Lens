"""Final title negative. Original line drawing and locally licensed foundry type.
All time is in film frames. The thistle is also used on the printed edition.
"""
from pathlib import Path
import math, sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
base=Path(__file__).resolve().parents[1]
def sigil(path,area,dot):
 # A thistle bloom with an engraved lozenge calyx and paired lobed leaves.
 # The three callbacks make it equally useful for the printed and film titles.
 for sign in [-1,1]:
  def mirror(pts):return [(x*sign,y)for x,y in pts]
  def s(pts,w=1.):path(mirror(pts),w)
  def f(pts):area(mirror(pts))
  def c(p,a,b,q,w=1.):
   ts=np.linspace(0.,1.,21)[:,None]
   arc=(1-ts)**3*p+3*(1-ts)**2*ts*a+3*(1-ts)*ts**2*b+ts**3*q
   s(arc,w)
  # Three bracts and the outline of the flower head
  c([0,1],[12,-1],[18,-14],[11,-20],1.62)
  c([0,1],[6,-1],[9,-9],[12,-19],.81)
  c([0,2],[11,1],[18,-2],[21,-14],1.04)
  f([(21,-14),(15,-7),(16,-5)])
  c([1,2],[7,5],[11,5],[15,3],.97)
  c([0,-21],[7,-22],[13,-20],[18,-16],1.29)
  for i in range(4):
   u=i*2.86
   c([2+u,-20+.29*u],[1+u,-25],[4+1.18*u,-29],[3+1.39*u,-36+.497*u+(i%2)*2],.81+.094*i)
   f([(2+u,-20+.29*u),(1.25+u,-27+.4*u),(3.46+1.32*u,-34+.63*u),(3.02+u,-25)])
  for i in (0,1,2):
   x=i*4.8
   s([(x,-4-x*.67),(x-3.54,-8.3-x*.67),(x-6.32,-12.67-x*.67)],.69)
   s([(x-3.54,-8.3-x*.67),(x+.27,-12.24-x*.67),(x+1.99,-16.61-x*.32)],.75)
  # Cupped, prickly leaves around the stem
  c([0,30],[17,6],[27,28],[45,5],1.36)
  c([4,25],[16,4],[28,21],[46,1],.96)
  f([(6.6,21),(8,7),(12,14),(18,10),(22,12),(23,6),(29,9),(32,5),(39,5),(47,-1),(40,8),(30,12),(16,14),(12,16)])
  f([(7,24),(14,20),(25,19),(39,12),(34,17),(33,21),(29,20),(26,24),(18,25),(18,29),(15,28),(11,24)])
  c([4,27],[12,24],[20,30],[26,28],.94)
  c([1,31],[4,27],[9,30],[13,36],1.15)
  dot(14*sign,36,1.37)
  s([(2,14),(4,10)],.96)
  s([(7,-25),(11,-37)],.74)
  s([(12.5,-20),(21,-25)],.86)
  s([(1,-21),(0,-40)],1.)
  f([(0,40),(1.8,32),(0,5)])
 path([(0,-.7),(0,35)],1.75)
 dot(0,-42.,1.23)
def mark(d,center,scale=1.0,hue=255):
 x0,y0=center
 def point(x,y):return (round(x0+scale*x),round(y0+scale*y))
 def path(ps,w):d.line([point(x,y)for x,y in ps],fill=hue,width=max(1,round(w*scale)),joint='curve')
 def area(ps):d.polygon([point(x,y)for x,y in ps],fill=hue)
 def dot(x,y,r):d.ellipse([point(x-r,y-r),point(x+r,y+r)],fill=hue)
 sigil(path,area,dot)
def letters(variant=1):
 # Sufficient safe area for a television as well as a projected screen.
 w,h=1200,420;scale=4
 raw=Image.new('L',(w*scale,h*scale))
 name=Image.new('L',raw.size)
 def heading(img,y,content,font,size,space=0):
  draw=ImageDraw.Draw(img);face=ImageFont.truetype(str(base/'materials/type'/(font+'.ttf')),size*scale)
  if not space:
   draw.text((w*scale*.5,y*scale),content,fill=255,font=face,anchor='ms',stroke_width=0)
   return
  lens=[face.getlength(c)for c in content];sp=space*scale
  x=(w*scale-sum(lens)-sp*(len(lens)-1))*.5
  for c,length in zip(content,lens):
   draw.text((round(x),round(y*scale)),c,font=face,fill=255,anchor='ls')
   x+=length+sp
 heading(raw,196,'The Flowers of','Italic',56 if variant==0 else 54)
 heading(name,318,'EDINBURGH','Roman' if variant!=1 else 'Carved',121 if variant!=1 else 115,18.34 if variant!=2 else 12.9)
 d=ImageDraw.Draw(raw)
 mark(d,(600*scale,87*scale),scale*.934)
 for j in [-1,1]:
  def pin(x,y):return (round((600+j*x)*scale),round(y*scale))
  d.polygon([pin(193,181),pin(372,181.73),pin(193,182.34)],fill=218)
  d.polygon([pin(180,181.21),pin(186,179.67),pin(191,181.21),pin(186,182.75)],fill=240)
 return [np.asarray(a.resize((w,h),Image.Resampling.LANCZOS),dtype='f')[:,:,None]/255 for a in (raw,name)]
def smooth(n,a,b):
 x=max(0.,min(1.,(n-a)/(b-a)))
 return x*x*(3-2*x)
class End:
 start=973
 def __init__(self,variant=1):
  self.small,self.big=letters(variant)
  rng=np.random.default_rng(1893)
  y,x=np.ogrid[-540:540,-960:960]
  a=np.exp(-((x/728)**2+(y/439)**2)).astype('f')
  self.paper=(np.array([6.73,9.11,11.62],'f')+a[:,:,None]*np.array([7.13,7.35,6.49],'f'))
  # Slightly uneven leaf, mostly in the copper linework.
  patina=np.clip(1+.047*rng.standard_normal((420,1200,1)),.81,1.079).astype('f')
  self.gold=patina*np.array([205.1,168.6,113.1],'f')
  self.ivory=(1+.15*(patina-1))*np.array([236.,229.3,211.6],'f')
  self.region=np.s_[354:774,360:1560,:]
 def expose(self,i,frame=None):
  amount=smooth(i,self.start,1001)
  gold=smooth(i,982,1000)
  name=smooth(i,984,1001)
  tail=1-smooth(i,1040,1055)
  if frame is not None:image=(frame.astype('f')/257.)*(1-amount)+self.paper*amount
  else:image=self.paper.copy()
  r=image[self.region]
  r+=(self.gold-r)*(gold*self.small)
  r+=(self.ivory-r)*(name*self.big)
  tex=np.random.default_rng(i+4738).standard_normal((1080,1920),dtype='f')
  image+=tex[:,:,None]*(amount*.665)
  return np.clip(image*(257.*tail)+.5,0,65535).astype('<u2')
if __name__=='__main__':
 for k in range(3):
  a=End(k)
  rgb=(a.expose(1019)>>8).astype('B')
  Image.fromarray(rgb).save(base/'iterations'/('85-title-%d.png'%k))
