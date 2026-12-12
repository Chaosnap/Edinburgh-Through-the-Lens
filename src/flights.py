"""Steps, landings and handrails. The centre line is sampled from the map, not the cameras."""
from craft import *
from streets import *
# World endpoints, widths, bays with maps keyed to nosings (s = distance in plan).
# Each of the two oblique ends of a landing is the shared edge of the adjoining step.
def plan(label,p,q,w,w2,division,rail='center',offset=0,sides=2):
 length=dist(p,q);h0=grade(*p)+.137;h1=grade(*q)+.137
 def flights():
  yield 0.,h0
  if isinstance(division,int):
   for j in range(1,division+1):yield length*j/division,h0+(h1-h0)*j/division
   return
  start=0.;a=h0
  for end,b,n in division:
   if end is None:end=length
   if b is None:b=h1
   if n:
    for j in range(1,n+1):yield start+(end-start)*j/n,a+(b-a)*j/n
   else:yield end,b
   a=b;start=end
 return label,p,q,w,w2,list(flights()),rail,offset,sides
def runs():
 return [
  plan('Byres’ Close · north',(48.151,258.234),(47.587,280.814),1.882,1.794,[(1.869,77.527,0),(5.111,78.911,9),(5.925,79.041,0),(9.21,80.388,9),(12.098,80.609,0),(16.319,82.114,10),(17.231,82.216,0),(None,None,9)],'r',0,0),
  plan('Byres’ Close · through',(47.581,280.825),(47.302,286.493),1.718,1.496,[(.821,83.633,0),(4.866,84.936,9),(None,None,0)],'r',0,0),
  plan('Byres’ Close · garden',(47.3,286.496),(46.742,297.301),1.452,1.542,[(2.376,85.358,0),(5.01,86.315,7),(None,None,0)],'r',0,0),
  plan('Byres’ Close · door',(46.739,297.313),(46.36,305.288),1.492,1.462,[(2.331,86.898,0),(5.294,87.969,7),(None,None,0)],'r',0,0),
  plan('The News Steps · 10',NS[1],NS[2],3.094,2.944,[(2.386,65.134,0),(None,None,10)],'r',0,2),
  plan('The News Steps · 25',NS[3],NS[4],2.875,2.817,25,'r',0,2),
  plan('The News Steps · 23',NS[5],NS[6],2.839,2.938,[(4.109,73.802,12),(5.141,73.893,0),(None,None,11)],'r',0,2),
  plan('The News Steps · 57',NS[8],NS[9],2.928,3.033,[(5.677,78.516,16),(6.791,78.627,0),(12.222,81.266,15),(13.45,81.351,0),(17.885,83.762,14),(18.937,83.877,0),(None,None,12)],'r',0,2),
  plan('Warriston’s Close · 98',(-8.80,226.90),(-8.10,262.80),5.675,4.936,[(8.57,68.79,26),(10.48,68.92,0),(25.62,75.694,46),(26.94,75.776,0),(None,None,26)]),
  plan('Warriston’s Close · 22',(-7.9,272.8),(-7.7,281),4.738,4.49,22),
  plan('Roxburgh Court · 18',(-1.52,272.78),(-1.605,278.978),6.481,6.298,18,'l',0,2),
  plan('Roxburgh Court · east', (5.31,272.76),(5.43,278.994),6.27,6.70,18,'r',0,2),
  plan('Craig’s Close · 14',(-65.992,242.122),(-65.624,249.178),3.574,3.206,[(1.034,68.842,0),(6.427,71.412,14),(None,None,0)],'r',0,2),
  plan('Craig’s Close · south',(-66.125,249.19),(-65.636,257.917),2.098,2.161,[(3.72,73.314,11),(4.816,73.372,0),(None,None,10)],'l',0,2),
  plan('Roxburgh Court · 3',(-4.20,280.85),(-5.48,280.92),3.36,3.36,3,None,0,0),
  plan('Writers’ Court · 2',(-7.5,289.93),(-7.5,291.02),3.68,3.63,2,None,0,0),
  plan('Writers’ Court · 7',(-9.8,291.30),(-12.3,291.5),3.81,3.06,7,'r',0,1),
  plan('Advocate’s Close · entry',(1.08,212.446),(9.32,212.89),4.056,3.924,[(2.954,64.238,8),(3.981,64.347,0),(None,None,11)],'r',0,2),
  plan('Advocate’s Close · 23',(29.6,214.60),(29.23,228.7),2.766,2.885,[(4.23,69.083,9),(7.42,69.828,0),(None,None,14)],'l',0,1),
  plan('Advocate’s Close · 76',(29.7,242.8),(27.0,294.08),3.498,2.88,[(3.96,74.57,7),(5.52,74.68,0),(12.03,76.376,10),(14.395,76.581,0),(20.641,78.37,11),(23.57,78.57,0),(31.088,80.960,15),(33.84,81.209,0),(40.798,83.234,13),(42.503,83.408,0),(None,None,20)],'l',0,2),
  plan('Advocate’s Close · High Street',(27.0,294.12),(26.4,303.27),1.887,1.908,[(1.87,86.087,0),(4.83,86.975,6),(6.29,87.021,0),(7.982,87.547,4),(None,None,0)],'r',0,0),
  plan('Roxburgh’s Close · lower',(13.08,285.86),(13.205,293.651),2.311,1.723,[(3.35,84.564,7),(4.673,84.641,0),(None,None,7)],'l',0,1),
  plan('Roxburgh’s Close · upper',(13.205,293.651),(13.699,303.038),1.714,1.705,[(2.179,85.86,0),(5.15,86.965,7),(6.424,87.005,0),(7.563,87.431,3),(None,None,0)],'r',0,0),
  plan('Fleshmarket · 34',(-153.03,191.5),(-153.4,208.9),3.45,3.4,[(5.26,60.551,12),(6.97,60.72,0),(11.46,62.562,10),(12.515,62.655,0),(None,None,12)],'r',0,2),
  plan('Fleshmarket · 5',(-153.4,208.92),(-153.49,211.1),3.36,3.36,5,None),
  plan('Fleshmarket · 38',(-153.46,225.8),(-152.3,253.9),3.38,3.19,[(4.2,68.191,9),(6.8,68.441,0),(10.5,70.24,9),(14.86,70.83,0),(20.49,72.97,11),(24.5,73.26,0),(None,None,9)],'l',0,2),
  plan('Fleshmarket · upper',(-150.94,274.91),(-149.10,299.7),3.13,3.28,[(4.25,76.88,5),(6.36,77.088,0),(14.69,78.825,10),(17.41,79.06,0),(None,None,9)],'l',0,2)]
def margin(a,b,wa,wb,extra=0.):
 f=Wall(None,a,b)
 return Polygon([f.at(0,-wa*.5-extra),f.at(0,wa*.5+extra),f.at(f.L,wb*.5+extra),f.at(f.L,-wb*.5-extra)])
def cutouts():return unary_union([margin(a,b,wa,wb,-.032)for l,a,b,wa,wb,*_ in runs()])
def well(f,wa,wb,bays,hand,offset,sides,name):
 R=rng(name)
 def span(s):return wa+(wb-wa)*s/f.L
 def right(s):return span(s)*.5
 def left(s):return -span(s)*.5
 wear=.015 if wa>3.91 else .011
 for k,((s,z),(u,h)) in enumerate(zip(bays,bays[1:])):
  land=u-s>.98
  n=max(1,round((u-s)/.57)) if land else 1
  for i in range(n):
   a=s+(u-s)*i/n;b=s+(u-s)*(i+1)/n
   dz=(h-z)/n
   lo=z+dz*i if land else h;hi=z+dz*(i+1) if land else h
   N=R.choice([2,3]) if wa>4.1 else R.choice([1,2,2])
   peaks=[0]+[(v+R.uniform(-.22,.22))/N for v in range(1,N)]+[1]
   # A slightly hollowed nosing, almost polished where generations walk.
   for l,r in zip(peaks,peaks[1:]):
    gap=R.uniform(.001,.003);sa=span(a);sb=span(b)
    x=left(a)+sa*l+gap;y=left(a)+sa*r-gap
    w=left(b)+sb*l+gap;v=left(b)+sb*r-gap
    j=R.uniform(-.002,.002);P=R.uniform(.73,1.028)
    top=lo+j
    profile=[(a-.005,lo-(.29 if land else max(.20,h-z+.138))), (b-.002,hi-(.29 if land else max(.20,h-z+.138))), (b-.002,hi+j-.002),(a+.034,top),(a+.002,top-.006),(a-.009,top-.017),(a-.012,top-.043),(a-.005,top-.051)]
    rings=[]
    for d0,d1 in [(x,w),(y,v)]:
     rings.append([f.pos(u,d0+(d1-d0)*(u-a)/(b-a),z) for u,z in profile])
    exposed='High Street' not in name and '· upper' not in name
    f.m.shell(rings,'rainsteps' if exposed else 'step',P,.13,reverse=False)
    if not land and exposed and r-l>.26:
     # A few wet sycamore keys collect against the cheek wall. Do not
     # consume the RNG that establishes the stone sizes.
     wind=rng('lee',name,a,x)
     if (l==0 or r==1) and wind.random()<.47:
      side=wind.choice((-1,1)) if r-l>.99 else (-1 if l==0 else 1)
      for _ in range(1+int(4*wind.random()**3)):
       d=side*(right(a)-wind.uniform(.179,.442))
       q=wind.uniform(a+.083,b-.062)
       az=wind.random()*tau;W=wind.uniform(.012,.038)
       leafpoint=f.at(q,d);lift=top+.0036
       tt=wind.uniform(.158,.881)
       for j0 in range(9):
        def curl(jj):
         t=jj*tau/9
         return (*xyplus(leafpoint,az+t,W*(1+.613*cos(t*2))),lift+W*(.12+.19*cos(t*4)))
        f.m.face([(*leafpoint,lift),curl(j0),curl(j0+1)],'bridge_leaf',tt,.27)
    if not land:
     # Narrow light-catching line along the worn edge and a deep black lime joint.
     f.m.face([f.pos(a+.001,x,top-.0055),f.pos(a+.001,y,top-.0055),f.pos(a+.044,y,top+.0003),f.pos(a+.044,x,top+.0003)],'wornedge',P,.061)
     f.m.face([f.pos(a-.003,x,z-.04),f.pos(a-.003,y,z-.04),f.pos(a-.003,y,top-.023),f.pos(a-.003,x,top-.023)],'darkjoint',.62,.27)
  f.m.solid(margin(f.at(s),f.at(u),span(s),span(u)),z-1.1,z-.089,'darkjoint',.67,.14,top=False,bottom=False)
 # Moulded stone cheek walls and their coping courses. The change of
 # gradient at each landing is picked up in the rails as well.
 path=[bays[0]]
 for j in range(1,len(bays)-1):
  s,z=bays[j];a,h=bays[j-1];b,t=bays[j+1]
  if abs((z-h)/(s-a)-(t-z)/(b-s))>.01:path.append((s,z))
 path.append(bays[-1])
 for side in ([-1,1] if sides==2 else ([1] if hand=='r' else [-1]) if sides else []):
  for (a,h),(b,t) in zip(path,path[1:]):
   N=max(1,int((b-a)/1.37))
   for j in range(N):
    i=j/N;k=(j+1)/N
    rings=[]
    for u in [i,k]:
     q=a+(b-a)*u;z=h+(t-h)*u;d=right(q)
     rings.append([f.pos(q,side*(d+o),z+y)for o,y in [(-.141,-.644),(.122,-.644),(.122,.313),(.084,.386),(-.142,.351),(-.173,.331),(-.173,.293),(-.141,.28)]])
    f.m.shell(rings,'mossstone' if R.random()<.51 else 'grime',R.uniform(.64,1),.24,reverse=(side==1))
    f.m.rod(f.pos(a+(b-a)*i,(right(a+(b-a)*i)-.123)*side,h+(t-h)*i+.35),f.pos(a+(b-a)*k,(right(a+(b-a)*k)-.123)*side,h+(t-h)*k+.35),.023,'lichen',7,R.uniform(.5,1.22))
 if not hand:return
 def post(s):return offset+(0 if hand=='center' else (1 if hand=='r' else -1)*(right(s)-.24))
 rail=[];th=.047 if hand=='center' else .032
 for i,((a,z),(b,h)) in enumerate(zip(path,path[1:])):
  count=max(1,round((b-a)/2.66))
  for j in range(count+int(i==len(path)-2)):
   s=a+(b-a)*j/count;u=z+(h-z)*j/count
   s=max(.228,min(f.L-.186,s))
   d=post(s)
   f.m.lathe(f.at(s,d),[(u+v,th*r)for v,r in [(-.17,1.12),(.174,1.43),(.209,1.4),(.246,.826),(.291,.806),(.709,.755),(.736,.958),(.756,1.087),(.82,.838),(.966,.765)]],'rail',12)
   f.m.ball(f.pos(s,d,u+.965),th*1.71,'iron',10,6)
   rail.append(f.pos(s,d,u+.965))
   if hand=='center' and (j==0 or j==count):
    f.m.rod(f.pos(s,d,u+.32),f.pos(s,d,u+.352),th*1.15,'brass',10)
 f.m.pipe(rail,th,'rail',10)
 for a,b in zip(rail,rail[1:]):
  f.m.rod(shift(a,(0,0,1),th*.83),shift(b,(0,0,1),th*.83),th*.235,'pewter',6,.57)
def north_balaustrade(out,path,a,b,wa,wb,bays):
 # From Cockburn Street the forecourt stops against the retaining wall.
 # The first flight runs up an open balustrade, then slots into the lane.
 from stone import coursing,baluster
 with out.begin(path,'Open limestone balustrade · retaining cheek',.005)as m:
  u=m.wall(a,b)
  def outer(s):return u.at(s,-(wa+(wb-wa)*s/u.L)*.5-.143)
  f=m.wall(outer(8.815),outer(.017));L=f.L
  def crest(x):return 64.919+(68.79-64.919)*(L-x)/8.57
  skin=Polygon([(0,62.721),(L,62.721),(L,crest(L)-.082),(0,crest(0)-.082)])
  coursing(f,62.721,crest(0),[],'grime','rustic',.875,baseZ=64.637,rich=1,skin=skin,front=.015)
  for band in [[(-.287,-.238),(.042,-.238),(.081,-.177),(.087,-.11),(.075,-.098),(.052,-.046),(.046,.012),(-.294,.011)],
               [(-.284,.117),(.047,.119),(.074,.15),(.082,.171),(.115,.209),(.125,.241),(.124,.312),(.071,.344),(-.223,.361),(-.282,.312)]]:
   for k in range(8):
    ts=[k*L/8,(k+1)*L/8-.007]
    m.shell([[f.pos(x,d,crest(x)+delta)for d,delta in band]for x in ts],'mossstone',.913-.131*cos(k*2.7),.224)
  for x in seq(.852,L-.932,24):
   z=crest(x);baluster(m,f.at(x,.025),z-.219,.441,.117,'grime',8)
  for x in [.482,L*.46,L-.396]:
   y=crest(x)
   f.block(x-.156,x+.156,y-.298,y+.383,-.265,.12,'dressdark',.829,.201)
   f.block(x-.187,x+.188,y+.364,y+.431,-.28,.151,'mossstone')
   m.lathe(f.at(x,-.057),[(y+h,r)for h,r in [(.41,.044),(.481,.061),(.512,.046),(.552,.04),(.623,.007)]],'rail',8)
def main(out):
 for l,a,b,wa,wb,bays,rail,off,side in runs():
  path='01 / Closes and stairs / '+l.split(' · ')[0]
  with out.begin(path,l,Rise_m=round(bays[-1][1]-bays[0][1],3),Start_m=round(bays[0][1],2),End_m=round(bays[-1][1],2)) as m:
   well(m.wall(a,b),wa,wb,bays,rail,off,side,l)
  if l.endswith('98'):north_balaustrade(out,path,a,b,wa,wb,bays)
  if l.endswith('entry'):
   from stone import coursing
   with out.begin(path,'Cockburn retaining jamb · sandstone ramp',.004)as m:
    u=m.wall(a,b)
    s=m.wall(u.at(0,wa/2+.09),u.at(3.15,wa/2+.086))
    mask=Polygon([(0,62.18),(s.L,62.18),(s.L,64.076),(2.952,64.013),(0,62.63)])
    coursing(s,62.18,64.076,[],'grime','rustic',.853,rich=1,skin=mask,front=.018)
if __name__=='__main__':
 with File('flights') as out:main(out)
