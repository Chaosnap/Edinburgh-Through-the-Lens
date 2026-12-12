"""Park stations derived from the local OpenStreetMap survey and two height grids.
Values are editable visual estimates. The widest tree crowns have a deliberate
irregular outline. A station only names a position, not an identified cultivar.
"""
from craft import *
from geography import nd
from garden_trees import tree,Spray,frame,polar,vertical,lamina
from garden_routes import clear_tips,arch
# Habit, seed, remaining leaf fraction, branch detail. Rotated instances share
# the scaffold and the distal sprays but keep independent transforms.
FORMS={
 'honey': ('lime',182,.049,2),
 'glen':  ('cherry',127,.224,3),
 'spare': ('cherry',691,.147,1),
 'rise':  ('lime',916,.048,2),
 'scion': ('lime',342,.063,2),
 'tear':  ('birch',278,.053,1),
 'crook': ('sycamore',351,.074,3),
 'plane': ('plane',728,.021,3),
 'axe':   ('ash',326,.044,1),
 'oak':   ('sycamore',119,.027,2),
 'low':   ('cherry',912,.121,0),
 'bank':  ('beech',56,.195,1),
 'rim':   ('ash',266,.032,0),
 'grey':  ('beech',412,.014,2),
 'elm':   ('sycamore',419,.051,1),
 'side':  ('lime',868,.033,1),
 'line':  ('lime',718,.013,0),
 'bark':  ('lime',892,.037,0)}
# Station ID, form, height, spread and turn. Rotation in radians.
NORTH=[
 (2466426258,'grey',12.32,14.732,1.448),
 ('Return A','honey',12.67,10.38,-1.818),
 ('Return B','axe',8.14,7.11,2.019),
 (13891694677,'rise',13.74,8.61,.35),
 (2466426302,'scion',13.31,8.32,2.16),
 (2466426233,'tear',10.73,9.17,1.57),
 (2466426281,'plane',24.21,20.36,-.51),
 (2466426205,'low',5.31,5.93,.45),
 (2466426199,'low',4.19,4.84,2.63),
 (2466426271,'elm',16.03,13.87,-.817),
 (2466426187,'spare',4.08,5.46,-1.82),
 (2466426184,'low',4.,4.18,-.47),
 (2466426270,'grey',18.59,15.66,1.94),
 (2466426163,'rim',11.46,10.31,1.63),
 (2466426261,'oak',14.131,12.46,.815),
 (2466426134,'tear',13.96,11.31,2.82),
 (2466426256,'honey',14.02,11.86,-1.96),
 (2466426125,'rim',13.97,11.41,.283),
 (2466426293,'side',11.52,7.47,-.438),
 (2466426109,'elm',12.49,10.82,2.761),
 (13891676312,'scion',21.47,14.21,.43),
 (2466426098,'low',4.15,4.32,-1.37),
 (4621165571,'line',9.61,7.08,-2.484),
 (13891671983,'rise',19.54,12.64,-1.611),
 (4621165570,'bark',10.89,6.72,-1.32),
 (2466426266,'side',13.09,8.25,1.74),
 (2466426090,'tear',12.22,9.47,-.09),
 (2466426288,'line',9.62,6.41,.141),
 (2466426263,'honey',11.82,7.75,.808),
 (2466426284,'bark',11.67,7.31,.291),
 (2466426096,'low',10.61,9.82,1.83),
 (2466426076,'rim',14.09,10.88,.981),
 (4621165572,'line',9.63,6.44,.981)]
SOUTH=[
 (5026716387,'glen',6.41,7.04,-.426),
 (5026716386,'spare',6.23,7.19,.28),
 (5026716391,'crook',15.22,14.23,1.212),
 (5955373704,'axe',8.74,6.36,.148),
 (5026716390,'oak',14.62,12.93,-1.47),
 (5955373703,'honey',16.46,12.57,.817),
 (5026716392,'bank',20.25,14.22,1.732),
 (5026716388,'axe',9.01,8.01,1.904),
 (5026716389,'tear',10.23,8.73,-1.836),
 (5026716393,'elm',17.89,14.24,-2.144),
 (5026716394,'scion',17.42,14.56,-1.977),
 (5026716398,'bank',12.89,10.71,-1.251),
 (5026716399,'side',12.29,9.412,-.619),
 (5026716397,'elm',16.89,13.77,.48),
 (5955373706,'axe',17.52,13.221,-2.714),
 (5026716400,'low',7.25,6.88,-.533)]
# Adjustments inside the verge clear the metal boundary and open gate leaves.
# Leaf-on returns distinguish the broad crown leaning over the bridge and
# two smaller ones farther north than the only mapped tree along this run.
MOVE={2466426258:(13.19,46.63),5026716387:(14.232,157.947),5026716386:(15.691,168.579),
      'Return A':(14.114,28.316),'Return B':(13.782,20.956),
      13891676312:(113.509,2.434),13891671983:(120.079,2.779),5026716392:(40.882,179.241),
      2466426266:(129.078,3.324),2466426263:(137.679,3.54),5955373706:(93.237,179.122),
      2466426270:(65.264,18.786)}
def locations():
 for i,form,h,w,a in NORTH+SOUTH:
  p=MOVE[i]if i in MOVE else nd[i][0]
  yield i,p,form,h,w,a
def last_bough(m,carver):
 # A few shorter laterals on the long old branch over the pavement. At the
 # principal viewpoint these catch the white sky. Their attachments are
 # selected from the real three-dimensional internodes of this crown.
 tips=[carver.place(p)for b in carver.axes if b.level in (3,4) for p in b.p[1:]]
 R=rng('Winter beech above Waverley Bridge')
 def stem(start,d,span,n,width):
  pts=[start]
  for i in range(n):
   d=norm(shift(d,polar(R.uniform(0.,tau),R.uniform(.186,.405),R.uniform(-.177,.147))))
   pts.append(shift(pts[-1],d,span/n*R.uniform(.793,1.216)))
  for j,(p,q)in enumerate(zip(pts,pts[1:])):
   r=width*(1.-.842*j/n)
   m.rod(p,q,r,'garden_twig',6,.733,.174,width*(1.-.84*(j+1)/n),cap=False)
  return pts
 chosen=[]
 for target,a,e,length in [
   ((-7.19,1.94,9.84),2.917,.804,.647),
   ((-7.19,2.63,10.91),-.738,.511,.411),
   ((-6.75,1.56,10.43),1.926,.107,.669),
   ((-6.88,.011,9.84),2.196,-.119,.537),
   ((-6.51,.878,9.35),2.779,.067,.779)]:
  q=shift(carver.pos,target)
  p=min(tips,key=lambda t:dist(q,t))
  if p in chosen:continue
  chosen.append(p)
  axis=stem(p,vertical(a,e),length,8,.0084)
  for j,u in enumerate(axis[2:]):
   sign=1 if j%2 else -1
   b=a+R.uniform(.461,1.617)*sign
   d=vertical(b,e+R.uniform(-.693,.729))
   sprig=stem(u,d,R.uniform(.121,.268),4,.0048)
   if R.random()<.671:stem(sprig[2],vertical(b+.733*sign,e+R.uniform(-.74,.711)),R.uniform(.089,.181),3,.0032)
   if R.random()<.581:
    # Curled brown leaves sheltering around a dormant bud.
    v=vertical(b,R.uniform(-1.138,-.172))
    h,normal=frame(v)
    size=R.uniform(.029,.086)
    lamina(m,sprig[2],v,h,normal,size,size*.28,R.uniform(-.377,.329),R.uniform(.17,.817))
def orchard(out,root,land):
 lib={}
 N=out.group(root+' / North canopy','Upper and lower terraces, including the lime rows and the mature crown above the eastern steps.')
 S=out.group(root+' / South canopy','The trees behind the Princes Street Gardens gate between the station cutting and Market Street.')
 shoots=Spray(out,out.group(root+' / Outer buds','Linked sprays of finer wood spreading away from the main crotches.'),clear_tips())
 for i,(x,y),form,h,w,a in locations():
  path=N if y<110 else S
  p=(x,y,land(x,y)-.027)
  kind,seed,leaves,detail=FORMS[form]
  name=kind.title()+'  ·  '+str(i)
  if form in lib:
   token,high,breadth,angle,sites=lib[form]
   out.repeat(path,name,token,p,a-angle,(w/breadth,w/breadth,h/high))
  else:
   sites=[]
   clearance=arch if i in (2466426258,2466426261,5026716387)else None
   detailer=last_bough if i==2466426258 else None
   token=tree(out,path,name,p,h,w,kind,seed,a,leaves,detail,stations=sites,clearance=clearance,detailer=detailer,Station=str(i))
   high,breadth,angle=h,w,a
   lib[form]=(token,h,w,a,sites)
  n=6 if w<5.8 else 11 if w<7.7 else 16
  if x<36.:n=23 if w<11. else 34
  if i in (2466426258,2466426281,2466426270,5026716391):n=46
  if i==5026716387:n=28
  shoots.graft(name,sites,n,p,a-angle,(w/breadth,w/breadth,h/high))
