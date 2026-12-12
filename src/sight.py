"""Offline sight-line survey using only the local metric mesh caches.
Reports part name, point, depth and materials, or the coverage of a view.
No rendering or photo access. The Blender scene is authoritative for text,
armatures, local traffic transforms, final bevels and concave polygon caps.
"""
from pathlib import Path
import pickle,sys,math
import numpy as np
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'.tools/bvh'))
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
wallset='closes,civic,bronze,cross,west,devil,mile,kirk,cockburn'
def records(part):
 with open(root/'cache'/(part+'.bin'),'rb')as f:
  while True:
   try:yield pickle.load(f)
   except EOFError:break
def fan(indices,counts):
 # For most masonry this is an exact split of triangles and quads. A few
 # decorative caps are concave and can only give conservative intersection.
 fs=[];source=[];offset=np.cumsum(counts)-counts
 for k in range(2,int(counts.max())):
  j=np.nonzero(counts>k)[0];o=offset[j]
  fs.append(np.stack((indices[o],indices[o+k-1],indices[o+k]),axis=1))
  source.append(j)
 return np.ascontiguousarray(np.concatenate(fs),dtype='i'),np.concatenate(source)
class Probe:
 def __init__(self,parts=wallset,copies=True):
  self.s=EmbreeScene();self.lookup=[];self.faces=[];self.refs=[]
  prototypes={}
  for part in parts.split(','):
   if part in ('walkers','traffic'):continue
   for r in records(part):
    if r['kind']=='MESH':
     if not len(r['counts']):continue
     v=np.ascontiguousarray(r['verts'],dtype='f')
     f,source=fan(r['loops'],r['counts'])
     mat=np.asarray(r['indices'],dtype='i')[source]
     slots=r['slots']
     if copies and 'prototype'in r['props']:
      org=r['origin']if r['origin']is not None else [*v[:,:2].mean(axis=0,dtype='d'),v[:,2].min()]
      prototypes[r['props']['prototype']]=(v-np.array(org,'f'),f,slots,mat)
    elif r['kind']=='COPY' and copies and r['source']in prototypes:
     vv,f,slots,mat=prototypes[r['source']]
     c=math.cos(r['angle']);s=math.sin(r['angle'])
     v=np.ascontiguousarray((vv*r['scale'])@np.array([[c,s,0],[-s,c,0],[0,0,1.]])+r['at'],dtype='f')
    else:continue
    self.refs.append(TriangleMesh(self.s,v,f))
    self.lookup.append((part,r['path'],r['name'],slots));self.faces.append(mat)
 def cast(self,origins,directions):
  directions=np.array(directions,'f').reshape((-1,3)).copy()
  origins=np.broadcast_to(np.array(origins,'f'),directions.shape).copy()
  return self.s.run(origins,directions,output=1)
 def hero(self,pts):
  uv=np.array(pts,'f').reshape((-1,2))
  rays=np.column_stack(((uv[:,0]-622)/4640,np.ones(len(uv)),(1023-uv[:,1])/4640))
  hits=self.cast((0,0,65.77),rays)
  xyz=rays*hits['tfar'][:,None]+[0.,0.,65.77]
  for (u,v),p,idx,tri in zip(uv,xyz,hits['geomID'],hits['primID']):
   if idx<0:print('%4d %4d  sky'%(u,v));continue
   part,path,name,slots=self.lookup[idx]
   print('%4d %4d  %6.2f %6.2f %6.2f  %-8s %s  %s'%(u,v,*p,part,name[:38],slots[self.faces[idx][tri]]))
 def view(self,p,q,mm,aspect=1.7,shift=.1,width=432):
  f=np.array(q)-np.array(p);f=f/np.linalg.norm(f)
  rt=np.array([f[1],-f[0],0]);rt/=np.linalg.norm(rt)
  up=np.cross(rt,f)
  h=round(width/aspect)
  y,x=np.mgrid[:h,:width]
  xy=((x+.5)/width-.5)[:,:,None]*rt+((.5-(y+.5)/h)/aspect+shift)[:,:,None]*up
  rays=(xy*36./mm+f).reshape(-1,3)
  hit=self.cast(p,rays)
  return hit['geomID'].reshape(h,width),hit['tfar'].reshape(h,width),rays.reshape(h,width,3)
if __name__=='__main__':
 import argparse
 a=argparse.ArgumentParser();a.add_argument('points',nargs='*',type=float);a.add_argument('--parts',default=wallset)
 opt=a.parse_args();Probe(opt.parts).hero(opt.points)
