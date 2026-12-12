"""Westward view along the High Street. Rebuild with python src/uppermile.py."""
from uppermile_fabric import *
import uppermile_corner,uppermile_civic,uppermile_rows,uppermile_hub,uppermile_grade,uppermile_terminal

ROOT='07 / High Street / Lawnmarket'

class MileFile(File):
 def push(self,**r):
  # Quantising the stepped gable outlines to Blender's single-precision
  # coordinates can collapse a few return triangles onto an existing edge.
  if r.get('kind')=='MESH':
   starts=np.cumsum(np.r_[0,r['counts'][:-1]])
   a,b,c=[r['verts'][r['loops'][starts+k]]for k in range(3)]
   good=(r['counts']!=3)|(np.linalg.norm(np.cross(b-a,c-a),axis=1)>1.e-10)
   if not good.all():
    keep=np.repeat(good,r['counts'])
    for key in ['counts','indices','tone','age','smoothing']:
     if r[key] is not None:r[key]=r[key][good]
    r['loops']=r['loops'][keep]
    if r['uvs'] is not None:r['uvs']=r['uvs'][keep]
    self.f-=int(np.count_nonzero(~good))
  super().push(**r)
def main(out):
 path=out.group(ROOT,'High Street at the St Giles Street junction and the climb west over the ridge.')
 uppermile_corner.main(out,path)
 uppermile_civic.high_court(out,path)
 uppermile_civic.french_institute(out,path)
 uppermile_rows.main(out,path)
 uppermile_hub.main(out,path)
 uppermile_grade.here(out,path)
 uppermile_terminal.main(out,path)
if __name__=='__main__':
 with MileFile('uppermile') as out:main(out)
