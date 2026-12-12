"""Local, metric heading-aligned coordinates. No camera projections in the asset path."""
from pathlib import Path
import os,sys,math,xml.etree.ElementTree as ET,pickle
import numpy as np,pyproj
from scipy.ndimage import map_coordinates
from shapely.geometry import Polygon,Point,LineString,box
from shapely import contains_xy
from shapely.ops import polygonize,unary_union
here=Path(__file__).resolve().parents[1]
S=here/'survey'
pyproj.datadir.append_data_dir(str(S))
prj=pyproj.Transformer.from_crs(4326,27700,always_xy=True)
lon,lat=-3.19205,55.95248
sx,sy=prj.transform(lon,lat)
u,v=prj.transform(lon,lat+.0001)
br=math.radians(165.35)+math.atan2(u-sx,v-sy)
si,co=math.sin(br),math.cos(br)
def local(e,n):return (e-sx)*co-(n-sy)*si,(e-sx)*si+(n-sy)*co
def bng(x,y):return sx+co*x+si*y,sy-si*x+co*y
def ll(lon,lat):return local(*prj.transform(lon,lat))
ds=np.load(S/'nt27se_50cm_dsm_phase5.npy',mmap_mode='r')
dt=np.load(S/'nt27se_50cm_dtm_phase5.npy',mmap_mode='r')
def coords(x,y):
 e,n=bng(x,y)
 return (674200-n)*2-.5,(e-325400)*2-.5
def sample(x,y,a=ds,order=1):
 r,c=coords(np.array(x),np.array(y))
 if not np.ndim(r):return float(map_coordinates(a,[[r],[c]],order=order,mode='nearest')[0])
 return map_coordinates(a,[r,c],order=order,mode='nearest')
def spot(x,y,a=ds,rad=1.2,p=50):
 i,j=map(round,coords(x,y));r=round(rad*2)
 if not (0<=i<a.shape[0] and 0<=j<a.shape[1]):return sample(x,y,a)
 return float(np.percentile(a[max(0,i-r):i+r+1,max(0,j-r):j+r+1],p))
def points(g,step=.5):
 x,y,r,b=g.bounds
 Y,X=np.mgrid[y:b:step,x:r:step];m=contains_xy(g,X,Y)
 if not np.any(m):return np.array(g.representative_point().coords).T
 return X[m],Y[m]
def levels(g,a=ds,step=.5,q=(1,12,50,88,99,100)):
 return np.round(np.percentile(sample(*points(g,step),a),q),2)
def tags(n):return {t.get('k'):t.get('v') for t in n.iterfind('tag')}
def extract():
 src=S/'town.osm'
 rt=ET.parse(src).getroot()
 nodes=rt.findall('node')
 x,y=ll(*np.array([(float(n.get('lon')),float(n.get('lat'))) for n in nodes]).T)
 xyz={int(n.get('id')):(round(float(i),3),round(float(j),3)) for i,j,n in zip(x,y,nodes)}
 nd={int(n.get('id')):(xyz[int(n.get('id'))],tags(n)) for n in nodes}
 ways={int(n.get('id')):([xyz[int(x.get('ref'))] for x in n.iterfind('nd') if int(x.get('ref')) in xyz],tags(n)) for n in rt.iterfind('way')}
 buildings={}
 for i,(p,t) in ways.items():
  if len(p)>3 and p[0]==p[-1] and 'building' in t and t['building'] not in ('no','roof','bridge'):
   g=Polygon(p)
   if not g.is_valid:g=g.buffer(0)
   if g.geom_type=='Polygon' and g.area>1:buildings[i]=(g,t)
 for rel in rt.iterfind('relation'):
  t=tags(rel)
  if 'building' in t and t.get('type')=='multipolygon':
   cells={role:list(polygonize([ways[i][0] for el in rel.iterfind('member') if el.get('type')=='way' and el.get('role')==role and (i:=int(el.get('ref'))) in ways])) for role in ('outer','inner')}
   for j,g in enumerate(cells['outer']):
    if cells['inner']:g=g.difference(unary_union(cells['inner']))
    if g.geom_type=='Polygon' and g.area>1:buildings[-int(rel.get('id'))-j]=(g,t)
 with open(S/'map.cache','wb') as f:pickle.dump((ways,nd,buildings),f,5)
if not (S/'map.cache').exists() or (S/'map.cache').stat().st_mtime < (S/'town.osm').stat().st_mtime:extract()
with open(S/'map.cache','rb') as f:ways,nd,buildings=pickle.load(f)
def roads():
 for i,(p,t) in ways.items():
  if t.get('highway') and len(p)>1:yield i,LineString(p),t
def select(bounds,area=10):
 g=box(*bounds)
 return {i:(p,t) for i,(p,t) in buildings.items() if p.intersects(g) and p.area>area}
def fmt(p,n=1):return ' '.join((','.join('%.*f'%(n,coord) for coord in xy)) for xy in p)
def survey_view(bounds,name,scale=6,label=True,allways=False,heights=True):
 from PIL import Image,ImageDraw,ImageFont
 x0,y0,x1,y1=bounds
 W,H=int((x1-x0)*scale),int((y1-y0)*scale)
 y,x=np.mgrid[0:H,0:W]
 h=sample(x/scale+x0,y1-y/scale)
 dy,dx=np.gradient(h)
 sh=((1.3+scale*(.5*dx-.6*dy))/(1+scale**2*(dx**2+dy**2))**.5)
 vals=(79+(h-58)*1.72+42*sh)
 im=Image.fromarray(np.clip(np.stack((vals*.96,vals,vals*.96+14),axis=-1),0,255).astype('uint8'))
 d=ImageDraw.Draw(im,'RGBA')
 f=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',12)
 def at(p):return (round((p[0]-x0)*scale),round((y1-p[1])*scale))
 for x in range(math.ceil(x0/10)*10,math.ceil(x1),10):
  d.line((at((x,y0)),at((x,y1))),(176,235,255,60))
  for y in [y1-2,y0+2]+list(range(math.ceil(y0/100)*100,math.ceil(y1),100)):
   d.text(at((x,y)),str(x),font=f,fill='#ffffd5',anchor='mm',stroke_width=1,stroke_fill='#55504a')
 for y in range(math.ceil(y0/10)*10,math.ceil(y1),10):
  d.line((at((x0,y)),at((x1,y))),(176,235,255,60))
  for x in [x0+3,x1-3]+list(range(math.ceil(x0/100)*100,math.ceil(x1),100)):
   d.text(at((x,y)),str(y),font=f,fill='#ffffd5',anchor='mm',stroke_width=1,stroke_fill='#55504a')
 for i,g,t in roads():
  road=t['highway'] not in ['footway','service','path','steps','cycleway','platform','corridor','pedestrian']
  if not road and not allways:continue
  if not g.intersects(box(*bounds)):continue
  col='#ffc45f' if road else '#94e9fb' if t['highway']!='steps' else '#b0ff82'
  d.line([at(v) for v in g.coords],col,2 if road else 1)
  if road and heights:
   for l in np.arange(0,g.length,14):
    pt=g.interpolate(l)
    if not pt.within(box(*bounds)):continue
    p=pt.coords[0]
    a,b=at(p);d.ellipse((a-2,b-2,a+2,b+2),fill=col)
    d.text((a,b+4),'%.1f'%spot(*p),font=f,fill='#ffe3c3',anchor='mt',stroke_width=1,stroke_fill='#754131')
 for i,(g,t) in select(bounds,5).items():
  d.line([at(c) for c in g.exterior.coords],'#5b3833',2)
  for hole in g.interiors:d.line([at(c) for c in hole.coords],'#724f49',1)
  if label and g.area>40:
   pt=g.representative_point().coords[0];txt=str(i)
   if heights:txt+='\n%.1f'%levels(g,q=[94])[0]
   d.text(at(pt),txt,font=f,anchor='mm',align='center',fill='#fff9ee',stroke_fill='#31242a',stroke_width=2)
 im.save(S/(name+'.png'))
if __name__=='__main__':
 print(sx,sy,math.degrees(br),len(ways),len(buildings))
 for i,g,t in roads():
  if t.get('name') in ('Cockburn Street','Waverley Bridge','Market Street','Warriston’s Close','Advocate’s Close',"Warriston's Close","Advocate's Close") and g.intersects(box(-230,-45,150,380)):
   print(i,t['name'],t.get('highway'),t.get('surface'),fmt(g.simplify(.4).coords))
 survey_view((-110,120,90,300),'junction',8,True,True)
 survey_view((-250,188,-60,350),'bend',8,True,True)
 survey_view((-155,265,65,385),'ridge',7,True,True)
 survey_view((-115,-72,125,150),'bridge',6,True,True)
 survey_view((-295,-95,190,420),'district',3,False,False,False)
