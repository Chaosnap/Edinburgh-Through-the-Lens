"""Local skinned geometry for the bridge pedestrians.

Each swept ring shares vertices and carries 1 or 2 weights. The .bin is plain
geometry in the chosen rest pose, with ranges rather than a weight per corner.
"""
from math import sin,cos,pi,tau
import json
from craft import cross,rng,ngon,seq
from walkers_pose import V,D,F,dot,unit,blend,perp,skeleton

def coord(o,x,y,z):
 def at(a=0,b=0,h=0):
  return V(o,V(F(x,a),V(F(y,b),F(z,h))))
 return at
def frame(p,q,guide=(1,0,0)):
 z=unit(D(q,p))
 if abs(dot(z,guide))>.99:guide=(0,1,0)
 x=unit(perp(guide,z));y=cross(z,x)
 return coord(p,x,y,z)
def rounded(a,b,size=0.02,n=3):
 return [(sx*(a-size)+size*cos(t),sy*(b-size)+size*sin(t))
         for k,(sx,sy)in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)])
         for t in seq(k*pi/2,(k+1)*pi/2,n)]

class Actor:
 def __init__(self,m,cfg):
  self.m=m;self.cfg=cfg;self.b=skeleton(cfg)
  self.fit=[];self.start=0;self.r=rng(cfg['key'],4602);self.w=cfg['width'];self.size=cfg['scale']
  self.tint=cfg['tint'];self.coat='walker_cloth_'+cfg['coat'];self.lining='walker_cloth_'+cfg['lining']
  self.pants='walker_twill_'+cfg['pants'];self.boot='walker_hide_'+cfg['boot']
  self.hair='walker_hair_'+cfg['hair'];self.skin='walker_skin_'+cfg['skin'];self.knit='walker_knit_'+cfg['knit']
 def bone(self,b):
  return self.b[b][1:]
 def weight(self,bone,until=None):
  j=len(self.m.v)if until is None else until
  if j==self.start:return
  if isinstance(bone,str):bone=(bone,'',.0)
  assert self.start<j and bone[0] in self.b and (not bone[1]or bone[1]in self.b),bone
  k=(bone[0],bone[1],round(bone[2],4))
  if self.fit and k==self.fit[-1][2:]:
   self.fit[-1]=(self.fit[-1][0],j,*k)
  else:self.fit.append((self.start,j,*k))
  self.start=j
 def end(self):
  assert self.start==len(self.m.v),(self.start,len(self.m.v))
  self.m.props['Fit']=json.dumps(self.fit,separators=(',',':'))
 def loft(self,rings,ma,bones,t=1.,w=.07,cap=True,close=True,reverse=False,smooth=True,smoothends=False):
  j=len(self.m.v);k=len(self.m.f);n=len(rings[0])
  assert j==self.start,(j,self.start)
  self.m.shell(rings,ma,t,w,cap,close,reverse)
  pad=int(cap and not smoothends)
  if smooth:self.m.round.append((k+pad,len(self.m.f)-pad))
  if not isinstance(bones,list):
   self.weight(bones);return
  assert len(bones)==len(rings)
  for h,bone in enumerate(bones):
   if isinstance(bone,list):
    assert len(bone)==n
    for idx,b in enumerate(bone):self.weight(b,j+n*h+idx+1)
   else:self.weight(bone,j+n*(h+1))
 def profile(self,at,levels,ma,bone,n=12,t=1,w=.05,phase=0,smooth=True):
  rings=[ [at(x+a*ct,y+b*st,z)for ct,st in ngon(0,0,1,n,phase)]for x,y,z,a,b in levels]
  self.loft(rings,ma,bone,t,w,smooth=smooth)
 def ell(self,at,o,a,b,h,ma,bone,n=9,m=5,t=1,w=.05):
  x,y,z=o
  levels=[(x,y,z+h*sin(v),max(.00019,a*cos(v)),max(.00019,b*cos(v)))for v in seq(-pi/2,pi/2,m)]
  self.profile(at,levels,ma,bone,n,t,w)
 def casket(self,at,x,y,z,a,b,h,r,ma,bone,t=1,w=.05,n=2):
  rings=[ [at(x+u,y+v,z+wz)for u,v in rounded(a-j,b-j,r-j,n)]
         for wz,j in [(-h,.32*r),(-h+.42*r,0),(h-.42*r,0),(h,.32*r)] ]
  self.loft(rings,ma,bone,t,w)
 def tube(self,sections,ma,bones,n,t,w=.08,fold=0,orient=(1,0,0)):
  # Dynamic cross section normal to a bent limb, with a small amount of
  # angular and axial irregularity in the clothing, never the skin.
  rings=[]
  for k,section in enumerate(sections):
   mid,rx,ry=section[:3]
   power=section[3] if len(section)>3 else 1.
   before=sections[max(0,k-1)][0];after=sections[min(len(sections)-1,k+1)][0]
   axis=unit(V(unit(D(mid,before)),unit(D(after,mid))))
   u=unit(perp(orient,axis));v=cross(axis,u)
   at=coord(mid,u,v,axis);ring=[]
   for j in range(n):
    a=tau*j/n
    d1=sin(3*a+.638*k)+.67*sin(6*a-1.23*k)
    d2=cos(a-.703*k)+.5*sin(3*a-.607*k)
    var=1+fold*power*d1
    ring.append(at(rx*var*cos(a),ry*var*sin(a),fold*power*rx*d2))
   rings.append(ring)
  self.loft(rings,ma,bones,t,w)
  return rings
 def sweep(self,p,q,profiles,ma,bone,n=10,t=1,w=.07,fold=0,orient=(1,0,0)):
  return self.tube([(blend(p,q,h),a,b,s)for h,a,b,s in profiles],ma,bone,n,t,w,fold,orient)
 def pipe(self,pts,r,ma,bone,n=5,t=1,w=.06,closed=False):
  self.m.pipe(pts,r,ma,n,t,w,closed)
  if isinstance(bone,list):
   assert len(bone)==len(pts)
   for k in bone+([bone[0]] if closed else []):self.weight(k,self.start+n)
  else:self.weight(bone)
 def rod(self,p,q,r,ma,bone,n=6,t=1,w=.06,r2=None,square=False):
  self.m.rod(p,q,r,ma,n,t,w,r2,square=square);self.weight(bone)
 def ball(self,p,r,ma,bone,n=8,m=5,t=1,rz=None):
  self.m.ball(p,r,ma,n,m,t,rz=rz);self.weight(bone)
