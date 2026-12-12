"""Finished grades at the kerbs and route axes. OSM plan / NT27SE levels."""
import numpy as np
from math import *
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.ndimage import gaussian_filter,map_coordinates,distance_transform_edt
from scipy.spatial import cKDTree
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from geography import ways,dt,ds,sample,spot,here
from craft import cache,seq,lerp,ngon
# Centreline control points, in metres from the north bridge viewpoint
def fair(points,step=1.,smooth=True):
 p=np.array(points);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
 d=np.linspace(0,s[-1],round(s[-1]/step)+1)
 return LineString((CubicSpline(s,p,bc_type='natural') if smooth else PchipInterpolator(s,p))(d))
bridge=LineString([(3.5,-36.9),(2.8,-9.1),(1.25,39.3),(.53,72),(.37,108.6),(.15,155.1),(1.5,173),(2.5,181.13)])
cock= fair(list(reversed(ways[1498438113][0]))[:-1]+list(reversed(ways[4235347][0]))+ [(-163.05,327)],.65)
marketE=LineString(ways[4235348][0]+[(-259,187),(-315,191)])
marketW=LineString(ways[3908331][0]+[]);marketW=LineString(list(marketW.coords)[::-1])
market=LineString(list(marketE.coords)[::-1][:-1]+list(marketW.coords))
mile=LineString([(-335,322),(-206.9,320.1),(-163.46,319.32),(-147.8,318.9),(-46.7,316.1),(-39.7,315.7),(-1,313.1),(13,312.8),(46,314.9),(76,317.9),(124,318.8),(185,319.5),(249,334)])
north=LineString([(-202.7,-44),(-204.2,30),(-206.3,199.7),(-206.9,320.1)])
princes=LineString([(-380,-52),(-204,-45),(-80,-38),(3.5,-35),(80,-32),(244,-26)])
flesh=LineString([(-153,184),(-153.4,209),(-153.7,215.2),(-153.3,225.8),(-152.3,253.9),(-151.7,264.8),(-149.1,299.7),(-148.4,310),(-147.8,318.9)])
warr=LineString([(-10.28,216.75),(-8.85,221.5),(-8.8,226.9),(-8.1,262.8),(-7.7,281),(-7.5,291.25),(-12.3,291.5),(-17.4,291.9),(-16.7,303.2),(-15.9,314.2)])
adv=LineString([(-5.7,211.6),(2.5,212.7),(9.6,212.9),(17.5,213.2),(22.1,214.4),(29.6,214.6),(29.2,228.7),(29.7,242.8),(27,294.1),(25.9,313.5)])
NS=[(55.17,198.78),(53.1,213.54),(52.21,219.99),(51.63,221.73),(47.56,228.78),(47.326,230.256),(47.736,239.122),(47.78,240.572),(49.368,240.523),(70.78,239.862)]
news=LineString(NS)
byre=LineString([(38.704,255.963),(46.057,256.123),(48.15,257.92),(47.58,280.82),(47.301,286.49),(46.739,297.309),(46.36,305.288)])
NEWS_LEVELS=list(zip([0.,*np.cumsum([hypot(b[0]-a[0],b[1]-a[1])for a,b in zip(NS,NS[1:])])],[64.423,64.887,66.57,66.728,71.328,71.542,75.516,75.633,75.71,85.646]))
axis={'Waverley':bridge,'Cockburn':cock,'Market':market,'Mile':mile,'Warriston':warr,'Fleshmarket':flesh,'Advocate':adv,'News':news}
def track(g,s,side=0):
 # positive offset to right
 a=g.interpolate(max(0,s-.32)).coords[0];b=g.interpolate(min(s+.32,g.length)).coords[0]
 p=g.interpolate(min(g.length,max(0,s))).coords[0]
 dx=b[0]-a[0];dy=b[1]-a[1];L=max(.0001,hypot(dx,dy))
 return p[0]+side*dy/L,p[1]-side*dx/L
def bearing(g,s):
 x,y=track(g,s-.1);a,b=track(g,s+.1);return atan2(b-y,a-x)
def strip(g,start,end,a,b,step=.6):
 pts=seq(start,end,max(1,ceil((end-start)/step)))
 return Polygon([track(g,s,a(s) if callable(a) else a) for s in pts]+[track(g,s,b(s) if callable(b) else b) for s in pts[::-1]]).buffer(0)
def bx(y):return float(np.interp(y,[-40,-10,40,75,110,155,170,181],[3.5,2.8,1.24,.53,.37,.12,1.17,2.5]))
BZ=PchipInterpolator([-40,-33,-25,-10,0,10,20,30,45,60,70,75,90,100,110,122,140,155,160,170,181,192],[66.19,66.11,65.76,64.63,63.83,63.03,62.31,61.76,61.10,60.46,60.16,60.13,60.01,59.89,59.69,59.665,59.71,59.81,59.91,60.28,60.81,61.4])
# Follow the grade of the street. Relief, not the DSM roof samples, sets street level.
CM=PchipInterpolator([0,6,12,20,30,40,50,60,70,80,90,100,110,120,130,140,150,160,170,180,190,200,210,220,230,240,250,260],
 [60.815,61.07,61.39,61.96,62.76,63.60,64.44,65.22,65.98,66.74,67.52,68.32,69.06,69.83,70.61,71.38,72.17,72.96,73.76,74.58,75.49,76.32,77.15,78.01,78.89,79.67,80.02,80.12])
HM=PchipInterpolator([-350,-270,-207,-180,-163,-150,-120,-90,-60,-40,-20,0,20,40,70,120,220,280],[72,74.2,77.94,79.25,80.03,80.68,82.15,83.69,85.1,85.86,86.5,86.97,87.5,87.91,88.43,89.5,91.4,93])
ME=PchipInterpolator(np.arange(0,311,10),[60.81,60.45,59.9,59.27,58.6,58.02,57.41,56.81,56.51,56.55,56.77,56.97,57.18,57.37,57.55,57.81,58.02,58.21,58.4,58.6,58.8,58.99,59.18,59.28,59.35,59.6,59.9,60.1,60.4,60.6,60.8,61])
MW=PchipInterpolator(np.arange(0,241,10),[60.81,61.36,61.99,62.65,63.36,64.16,64.95,65.8,66.67,67.53,68.34,69.21,70.04,70.88,71.73,72.55,73.38,74.25,75.1,75.93,76.7,77.36,77.88,78.32,78.66])
def vals(x,a):
 return np.interp(x,*np.asarray(a).T)
WARR=[(216.75,63.4),(221.5,64),(226.9,64.77),(234.1,67.57),(240.9,70.1),(248.2,73.65),(255.4,76.64),(262.7,79.28),(268,79.67),(272.8,80.26),(281,83.38),(290,84.78),(291.25,85.11),(291.9,86.10),(304,86.45),(312,86.6)]
FLESH=[(184,57.92),(191.5,58.27),(209,64.72),(211.1,65.55),(225.8,66.36),(253.9,74.76),(264.8,75.40),(274.9,76.05),(299.7,80.52),(311,80.68),(319,80.7)]
def generate():
 # Bilinear local height field. Blend as distance increases from the surveyed axes.
 step=.25
 Y,X=np.mgrid[-110:441:step,-335:261:step].astype('f')
 H=gaussian_filter(sample(X,Y,dt),2)
 def set_grade(g,width,fade,fn,crown,level=0.0):
  xx,yy,xx2,yy2=g.bounds;w=width+fade+1
  r=np.s_[max(0,int((yy-w+110)*4)):int((yy2+w+110)*4),max(0,int((xx-w+335)*4)):int((xx2+w+335)*4)]
  x=X[r];y=Y[r];h=H[r]
  xy=np.asarray(g.coords);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xy,axis=0),axis=1))]
  S=np.linspace(0,d[-1],int(d[-1]*12)+1);xx=np.interp(S,d,xy[:,0]);yy=np.interp(S,d,xy[:,1])
  # Closest point on short line segments, with continuous chainage
  limits=np.full_like(h,1e5)
  for i in range(len(xy)-1):
   x1,y1=xy[i];x2,y2=xy[i+1];xlo=max(0,int((min(x1,x2)-w-x[0,0])*4));xhi=max(0,int((max(x1,x2)+w-x[0,0])*4))
   ylo=max(0,int((min(y1,y2)-w-y[0,0])*4));yhi=max(0,int((max(y1,y2)+w-y[0,0])*4))
   if i==0:chain=np.zeros_like(h)
   sl=np.s_[ylo:yhi,xlo:xhi]
   U=x[sl]-x1;V=y[sl]-y1;u=x2-x1;v=y2-y1
   k=np.clip((U*u+V*v)/(u*u+v*v),0,1)
   sep=(U-k*u)**2+(V-k*v)**2
   mask=sep<limits[sl]
   chain[sl][mask]=d[i]+k[mask]*(d[i+1]-d[i]);limits[sl][mask]=sep[mask]
  s=np.sqrt(limits);a=np.clip((width+fade-s)/fade,0,1);a=a*a*(3-2*a)
  if g is bridge:a*=np.clip((182-y)/9,0,1)*np.clip((y+38)/9,0,1)
  if g is cock:a*=np.clip((y-181)/8,0,1)*np.clip((316-y)/9,0,1)
  if g is mile:a*=np.clip(np.maximum((y-304.)/10,(np.abs(x+164)-7.)/6.),0,1)
  if g is flesh:a*=np.clip((np.abs(y-264.7)-5.)/5.,0,1)*np.clip((y-189.)/3,0,1)
  if g is adv:a*=np.clip((306-y)/13,0,1)*np.clip((chain-5)/2,0,1)
  z=fn(chain,x,y)-crown*np.minimum(s,4.8)+level
  h[:]=h*(1-a)+z*a
 # remove the two overpasses from the railway level
 mask=(Y>28)&(Y<159)&(((X>-25)&(X<12))|((X<-187)&(X>-218)))
 H[mask]=50.5-(X[mask]+145)*.006
 set_grade(princes,12,5,lambda s,x,y:66.12-.013*x,.009)
 set_grade(marketE,7.6,5,lambda s,x,y:ME(s),.014)
 set_grade(marketW,7.2,4,lambda s,x,y:MW(s),.014)
 set_grade(cock,6.8,3,lambda s,x,y:CM(s),.014)
 set_grade(bridge,11.4,1.5,lambda s,x,y:BZ(np.clip(y,-37,181)),.012)
 set_grade(flesh,1,1.2,lambda s,x,y:vals(y,FLESH),0)
 set_grade(adv,1.0,1.6,lambda s,x,y:vals(s,[(0,62.87),(8.2,63.73),(15.4,66.23),(35.5,67.2),(49.5,72.38),(63.6,73.3),(115,85.8),(134,87.57)]),0)
 set_grade(warr,2.2,1.25,lambda s,x,y:vals(y,WARR),0)
 set_grade(mile,10,4,lambda s,x,y:HM(x),.009)
 # A shallow saddle links the four arms, with no discontinuity at the roundabout.
 def patch(x0,x1,y0,y1,fade,target):
  i=np.s_[int((y0-fade+110)*4):int((y1+fade+110)*4),int((x0-fade+335)*4):int((x1+fade+335)*4)]
  x=X[i];y=Y[i];f=np.clip(1-np.maximum.reduce([x0-x,x-x1,y0-y,y-y1])/fade,0,1)
  f=f*f*(3-2*f)
  h=H[i];h[:]=h*(1-f)+target(x,y)*f
 patch(-9,13,172,190,7,lambda x,y:60.79+.042*(y-181)+.036*(x-2.5)-.00028*(x-2.5)**2)
 patch(-13,-5,220,225,2,lambda x,y:63.36+.128*(y-216.75)-.047*(x+10.28))
 # Below the northern municipal terrace the grade belongs to Cockburn Street.
 # A retaining wall takes the abrupt jump in the surveyed ground level.
 patch(-65.1,-22.545,230.8,244.3,1.23,lambda x,y:65.136-.0762*(x+25.)+.028*(y-234))
 patch(-25.,-12.171,232.1,235.07,1.72,lambda x,y:65.118-.0412*(x+21)+.029*(y-234))
 patch(-170,-157,312,324,6,lambda x,y:HM(x)+.015*(y-319))
 patch(-20,-12.2,291,304,2.9,lambda x,y:86.11+(y-292)*.032)
 # Roxburgh Court is terraced. A continuous DTM ramp here would bury the
 # restaurants, so lock the lower landing before climbing a second flight.
 patch(-5.43,13.85,268,286.8,1.21,lambda x,y:np.interp(y,[267,270,272.8,278.97,281,285.8,288],[79.72,79.96,80.106,82.854,82.891,83.115,83.801])+.005*x)
 patch(-5.78,-5.449,279.6,282.56,1.244,lambda x,y:83.33+.153*(y-280.81))
 patch(-16.64,-9.57,282,289.31,1.68,lambda x,y:83.51+.181*(y-280.53)-.07*(x+8))
 patch(-19,-12.27,290,304,1.41,lambda x,y:86.121+.0332*(y-292.04))
 patch(26.61,27.43,293,303,1.,lambda x,y:85.723+.172*(y-293.))
 patch(-65,-26,265,300,4,lambda x,y:85.94+.012*(y-290)+.025*(x+38))
 # The eastern footway runs along Waverley Market's vertical upstand.
 # Keep the steep LiDAR jump to the mall roof behind the load-bearing wall.
 patch(-10.894,-7.522,-27.761,31.42,1.33,lambda x,y:BZ(y)-.012*4.80)
 patch(-11,16,-38,-29,6,lambda x,y:66.10-(y+36)*.02-x*.01)
 # Remove the stone base at the Scott Monument from the public DTM.
 patch(63.,89.,-18.,5.,3.7,lambda x,y:64.86-.0015*(x-76)-.001*(y+7))
 set_grade(cock,3.7,3.45,lambda s,x,y:CM(s),.014)
 patch(-9.105,-7.072,193.18,195.298,2.088,lambda x,y:60.856+.061*(x+8.12)+.0487*(y-194.12))
 # Fill the DTM shadow of No.1 from door threshold to outer radius.
 # Keep the lower step flat and feather into both street crossfalls.
 patch(-8.897,-4.417,192.928,196.759,1.61,lambda x,y:60.849+.0921*(x+8.196)+.077*(y-194.44)+.073*np.maximum(y-195.249,0.))
 # The News Steps zig-zag up round the printing works to St Giles Street.
 set_grade(news,1.722,1.427,lambda s,x,y:vals(s,NEWS_LEVELS),0)
 # The bar terrace and service yard lie on opposite sides of a retaining wall.
 patch(27.397,37.10,228.219,242.56,1.152,lambda x,y:72.454+.05898*(y-228.7)+.0061*(x-29.7))
 patch(33.041,44.985,243.875,253.978,.926,lambda x,y:76.118+.0176*(y-249.36)-.0127*(x-33.))
 patch(31.327,33.183,244.,253.928,.831,lambda x,y:76.067+.028*(y-249.45))
 patch(30.261,46.061,253.998,257.276,.578,lambda x,y:76.515+.121*(y-255.61)+.019*(x-34.))
 patch(30.773,33.348,242.448,243.783,.663,lambda x,y:73.286+.019*(y-243))
 patch(30.517,31.381,243.517,250.981,.396,lambda x,y:73.386+.241*(y-243.146))
 set_grade(byre,.928,.587,lambda s,x,y:vals(y,[(255.96,76.736),(258.,77.124),(260.,77.371),(267.4,80.129),(272.6,81.369),(281.,83.443),(286.5,84.891),(297.31,86.58),(305.29,87.941)]),0)
 patch(45.676,47.109,257.468,261.753,.247,lambda x,y:77.012+.149*(y-257.356))
 # Level the foot of the east stair cheek against the drum of the municipal rooms.
 patch(-15.616,-11.454,227.109,235.319,.809,lambda x,y:64.511+.0472*(y-228.)-.018*(x+12))
 # The low landing at the Cockburn corner: the DTM interpolates the
 # two sheer cheek walls into a single ramp, spilling across the footway.
 patch(.093,1.51,210.17,214.713,.811,lambda x,y:62.706+.047*(y-212.378)+.013*(x-1.2))
 patch(1.55,10.802,211.009,214.614,.286,lambda x,y:np.interp(x,[1.05,4.0,5.02,9.325,11.21],[62.676,64.087,64.204,66.156,66.261]))
 patch(1.182,4.721,207.31,210.944,.495,lambda x,y:62.546+.059*(y-210.06)-.009*(x-1.16))
 patch(-.53,1.649,214.48,216.926,.583,lambda x,y:62.792+.067*(y-214.48)-.020*(x-.36))
 assert np.isfinite(H).all()
 import os
 temp=cache/('tmp-levels-'+str(os.getpid())+'.npy')
 np.save(temp,H.astype('f'))
 temp.replace(levels_path)
levels_path=cache/'levels-metre.npy'
if not levels_path.is_file() or levels_path.stat().st_mtime<__import__('os').path.getmtime(__file__):generate()
H=np.load(levels_path)
def grade(x,y):
 i=min(H.shape[0]-2,max(0.,(y+110)*4));j=min(H.shape[1]-2,max(0.,(x+335)*4))
 a=int(i);b=int(j);v=i-a;u=j-b
 return (1-v)*((1-u)*float(H[a,b])+u*float(H[a,b+1]))+v*((1-u)*float(H[a+1,b])+u*float(H[a+1,b+1]))
def grades(x,y):return map_coordinates(H,[(y+110)*4,(x+335)*4],order=1,mode='nearest')
if __name__=='__main__':
 for name,g in axis.items():
  print(name,round(g.length,1),' '.join('%.1f'%grade(*track(g,i)) for i in range(0,int(g.length),10)))
