"""Measured terrain studies, independent of the render camera."""
from craft import *
from streets import *
from geography import buildings,select,levels,points
DOWNTOWN=(-305,-127,225,428)
specials={5208866,-240040,-1113940,225997712,377738789,42407060,445172991,288924186,69907225,288813516,69907228,69907224,-1013995,70870588,-14213049}
def properties(uid,g,t):
 x,y=g.representative_point().coords[0]
 mask=g.buffer(-.6)
 if mask.is_empty:mask=g
 vals=levels(mask,q=[4,20,50,80,96,99.75])
 baseH=levels(g,dt,q=[1,20,98])
 eave=float(max(vals[1],vals[2]-1.7))
 if eave<baseH[0]+4:eave=float(max(vals[4]-1.8,baseH[1]+4.2))
 return list(map(float,(baseH[0],eave,max(eave+1,min(vals[4],eave+6)),vals[5])))
def approx(out):
 area=select(DOWNTOWN,14)
 path='02 / Survey volumes'
 with out.begin(path,'Surrounding street wall') as m:
  for i,(g,t) in area.items():
   if i in specials:continue
   z,h,tall,_=properties(i,g,t)
   m.solid(g,z-2,h,'ashlar',rng(i).uniform(.65,1.27))
   m.solid(g,h,tall,'slate')
 with out.begin(path,'Bearing check  ·  topography and special forms') as m:
  m.solid(buildings[5208866][0],54.4,57.8,'slate')
  for i,h in [(-1113940,66.7),(-14213049,91.8),(377738789,64.62),(288924186,74.2),(69907225,76),(288813516,76.7),(69907224,110.2),(-1013995,101.3),(70870588,70.2),(69907228,87.3),(42407060,103)]:
   m.solid(buildings[i][0],50,h,'ashlar')
  m.solid(box(-25,197,-11,208),72,80,'slate')
  m.cyl((-10.38,196.57),61,79.5,3.05,'ashlar',16)
  m.cyl((-13.7,195.8),73.2,79.9,1.54,'ashlar',20)
  m.cyl((-13.7,195.8),79.9,82.8,1.8,'slate',20,r2=.01)
  m.cyl((12.75,197.07),61,76.5,2.84,'ashlar',8)
  m.cyl((12.75,197.07),76.5,85.98,2.81,'slate',8,r2=.04)
  m.solid(box(6.35,201.7,19,210.35),74,81.45,'ashlar')
  m.solid(box(-5.8,242.7,15.22,270.5),76.0,93.6,'ashlar')
  m.solid(box(3.4,241.7,10,270.5),88,96.5,'zinc')
  m.solid(box(-16.3,244,-11,247),100.8,107.2,'ashlar')
  m.solid(Polygon(ways[1576188742][0]),100,119.2,'ashlar')
  for a in [-1,1]:
   for b in [-1,1]:m.rod((13.91+4.8*a,337.35+4.9*b,119.15),(13.91,337.35,127.9),.77,'soot')
  m.cyl((13.91,337.35),126,136.5,1.4,'soot',8,r2=.05)
  m.cyl((76.2,-6.4),65.1,125.7,9.1,'soot',8,r2=.05)
  for sign in [-1,1]:
   for y in [16,38,58.8,73,89.5,106,134.6,163.1]:
    x=(-4.8 if y<61 else -4.9) if sign<0 else (10.8 if y<110 else 10.2)
    z=grade(x,y)
    m.cyl((x,y),z,z+7.3,.095,'soot')
if __name__=='__main__':
 with File('massing') as out:approx(out)
