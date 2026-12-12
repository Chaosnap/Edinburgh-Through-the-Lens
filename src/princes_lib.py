"""Exterior architecture along the north side of Princes Street.

Wall axes follow the plan from W to E. The offset of every light, cornice, drum
and dormer is measured on the facade normal, independent of the observer.
"""
from craft import *
from geography import buildings,ways,nd
from earthworks import grade,walk,paving,princes,pavement,run
from shapely.ops import unary_union
from stone import coursing,mould,tooth,voussoirs
from station_lib import sweep,fillet
from math import tan
PATH='16 / Princes Street'
PLAN={
 'indigo': (289077682,6,9),
 'east': (289203052,8,5),
 'corner': (289545761,0,9),
 'forsyth': (289545757,7,4),
 'forty': (81357301,10,8),
 'waverley': (289545756,6,0),
 'jenners': (188190500,0,25),
 'mount': (313576422,6,14),
 'sixty': (313235082,11,13)}
def lot(key):return buildings[PLAN[key][0] if isinstance(key,str)else key][0]
def axis(m,key,u=None,v=None):
 if key in PLAN:
  key,a,b=PLAN[key];u=a if u is None else u;v=b if v is None else v
 pts=lot(key).exterior.coords
 return Wall(m,pts[u],pts[v])
def zone(out,key,name,description):
 return out.group(PATH+' / '+name,description,OSM=str(PLAN[key][0]if key in PLAN else key))
def rect_plan(f,a,b,d,e):
 return Polygon([f.at(a,d),f.at(b,d),f.at(b,e),f.at(a,e)])
def pairs(a):return list(zip(a,a[1:]))
def centres(a,b,n):return [a+(b-a)*(i+.5)/n for i in range(n)]
def corner(m,f,g,z,h,b=.55,d=.0,ma='dress',t=.95,w=.15):
 p=Polygon([f.at(f.L-b,d),f.at(f.L,d),g.at(0,d),g.at(b,d),g.at(b,-b-.05),f.at(f.L-b,-b-.05)]).buffer(0)
 if p.area>.003:m.solid(p,z,h,ma,t,w)
def body(m,key,z,h,fronts=(),ma='ashlar',t=1,w=.15,d=.555,g=None):
 # Carve back the measured parcel, leaving true reveal depth for the separate skins.
 if g is None:g=lot(key)
 cuts=[rect_plan(f,-.06,f.L+.06,.37,-d)for f in fronts]
 if cuts:g=g.difference(unary_union(cuts))
 m.solid(g,z,h,ma,t,w,top='zinc')
def proto(f,label,p,token=None):
 out=f.m.out;key='Princes / '+(token or label)
 if not hasattr(out,'princes'):out.princes={}
 if key in out.princes:
  out.repeat(f.m.path,label,key,p,angle=f.angle-out.princes[key]);return None
 out.princes[key]=f.angle
 return out.begin(f.m.path,label,.003,origin=p,prototype=key)
def weathered(tone,age,levels=(),columns=()):
 # Interrupt vertical runoff where an old or replaced course projects.
 def dye(x,y,ma,t,a,R):
  shadow=max([0.]+[max(0.,1-(h-y)*.71)*.19 for h in levels if y<=h])
  runnel=max([0.]+[max(0.,1-abs(c-x)*.92)*.18 for c in columns])
  r=.056*sin(x*1.071+y*.09)+.082*cos(.577*x+.02*y)+.054*sin(x*1.89-y*.27)
  return ma,t*tone,max(.012,a+age+shadow+runnel+r)
 return dye
class Skin:
 def __init__(self,f,l,r,z,h,ma='pale',t=1.,w=.15,d=0.,courses=.0,bands=(),piers=()):
  self.f=f;self.l=l;self.r=r;self.z=z;self.h=h;self.ma=ma;self.t=t;self.w=w;self.d=d
  self.courses=courses;self.bands=bands;self.piers=piers;self.holes=[]
 def __enter__(self):return self
 def __exit__(self,k,e,tb):
  if e:return
  shape=box(self.l,self.z,self.r,self.h)
  if self.courses>0:
   coursing(self.f,self.z,self.h,self.holes,self.ma,'ashlar',baseZ=66.,rich=0,front=self.d,
            skin=shape,bond=self.courses,dye=weathered(self.t,self.w,self.bands,self.piers))
  else:self.f.poly(shape.difference(unary_union(self.holes)),self.d-.505,self.d,self.ma,self.t,self.w,reveal='dressdark')
 def light(self,x,z,h,width,**kw):
  profile=pane(self.f,x,z,h,width,self.d,**kw)
  self.holes.append(profile)
  return profile
def pane(f,x,z,h,width,d=0.,rise=.0,cols=1,rows=2,frame='sash',rim=.068,stone=None,
         sill=False,casing=.134,cross=None,depth=.189,warm=.065,glass=None,detail=True):
 """Routed light with actual masonry returns, wood or stone bars and recessed glass."""
 a=x-width*.5;b=x+width*.5;top=h-rise
 nr=11 if width>2.14 else 9
 outline=arcwindow(x,z,width,top,rise,nr)if rise else rect(a,z,b,h)
 t=rng('princes',f.a,x,z)
 g=d-depth
 if glass is None:
  glass='warmglass'if t.random()<warm*.68 else t.choices(['glass','stationglass','glazing'],[.728,.159,.113])[0]
 tint=t.uniform(.76,1.103)
 clear=detail and glass=='glass' and t.random()<.566
 if glass=='warmglass':
  f.extrusion(outline,g-.211,g-.166,'warmroom' if t.random()<.572 else 'linenroom')
  for side in (a,b):
   q=(1 if side==a else -1)*width*t.uniform(.051,.247)
   f.block(min(side,side+q),max(side,side+q),z,top,g-.114,g-.092,t.choice(['muslin','blindroom','shade','linen']))
  f.block(a,b,top-.087,top,g-.139,g-.072,'lamplit')
  f.extrusion(outline,g-.018,g,'window',tint,.069)
 elif clear:
  f.extrusion(outline,g-.23,g-.19,t.choice(['room','blackroom','shadowblue','dark','navy','muslin','shade']))
  if t.random()<.691:
   if t.random()<.375:
    # Roller blind at a different height from the next room.
    f.block(a,b,top-(h-z)*t.uniform(.14,.75),top,g-.148,g-.115,t.choice(['muslin','shade','canvas','umbercloth']),.69)
   else:
    for side in (a,b):
     q=(1 if side==a else -1)*width*t.uniform(.05,.219)
     f.block(min(side,side+q),max(side,side+q),z,top,g-.114,g-.082,t.choice(['muslin','blindroom','umbercloth','shade']))
  f.extrusion(outline,g-.019,g,'window',tint,.073)
 else:f.extrusion(outline,g-.056,g,glass,tint,.073)
 if frame:
  if rise:
   f.block(a,a+rim,z,top,g-.046,g+.054,frame)
   f.block(b-rim,b,z,top,g-.046,g+.054,frame)
   f.block(a,b,z,z+rim,g-.04,g+.063,frame)
   if detail:
    f.tube(arc(x,top,width*.5,nr,rz=rise),g+.025,rim*.73,frame,4)
    f.block(a,b,top-rim*.55,top+rim*.42,g-.046,g+.046,frame)
  else:f.windowframe(x,z,width,h-z,rim,g-.038,g+.047,frame)
 if cols>1:
  for c in seq(a,b,cols)[1:-1]:
   end=top+rise*sqrt(max(0,1-((c-x)*2/width)**2))
   f.block(c-rim*.472,c+rim*.472,z,end,g-.039,g+.059,frame or 'ink')
 if rows>1:
  for i,u in enumerate(seq(z,top,rows)[1:-1]):
   u=cross if i==0 and cross!=None else u
   f.block(a,b,u-rim*.431,u+rim*.431,g-.039,g+.054,frame or 'ink')
 if stone:
  w=casing
  for u in [a-w,b]:f.block(u,u+w,z-.045,top+.01,d-.114,d+.087,stone,t.uniform(.86,1.046),.17)
  if rise:
   sweep(f,[(width/2,d-.055),(width/2,d+.112),(width/2+w,d+.123),(width/2+w,d-.055)],x,top,rise,n=nr,ma=stone,w=.18)
  else:f.block(a-w,b+w,h,h+w,d-.07,d+.114,stone,.98,.26)
 if sill:f.block(a-casing-.059,b+casing+.059,z-.15,z,d-.112,d+.222,sill if isinstance(sill,str)else stone or 'dress',.88,.24)
 return Polygon(outline)
def pediment(f,x,d,z,w,rise,ma='dress',dentil=False):
 a=x-w*.5;b=x+w*.5
 f.extrusion([(a,z),(b,z),(x,z+rise)],d-.051,d+.145,ma,.867,.24)
 mould(f,a-.08,b+.08,z-.133,.66,ma,d,'string',.92,.19)
 for q in (a,b):
  f.beam((q,z),(x,z+rise),d-.031,d+.249,.133,ma,.94,.14)
  if dentil:f.beam((q,z+.12),(x,z+rise+.12),d-.036,d+.304,.082,ma,1.013,.18)
def segment(f,x,d,z,width,h,ma='dress',openend=False):
 r=width*.5
 begin,end=(0,.36*pi) if openend else (0,pi)
 profile=[(r,d-.077),(r,d+.117),(r+.063,d+.149),(r+.07,d+.213),(r+.196,d+.233),(r+.209,d-.064)]
 sweep(f,profile,x,z,h,begin,end,7 if openend else 12,ma,w=.153)
 if openend:sweep(f,profile,x,z,h,pi-end,pi,7,ma,w=.153)
def column(f,x,d,z,h,r,ma='dress',detail=1):
 m=f.m;pt=f.at(x,d)
 cap=min(r*2.2,(h-z)*.21)
 f.block(x-r*1.37,x+r*1.37,z,z+cap*.271,d-r*1.37,d+r*1.37,ma,.95,.23)
 f.block(x-r*1.354,x+r*1.354,h-cap*.263,h,d-r*1.354,d+r*1.354,ma,1.,.14)
 m.lathe(pt,[(z+cap*.25,r*1.245),(z+cap*.59,r*1.245),(z+cap*.81,r),(h-cap,r*.832),(h-cap*.836,r),
             (h-cap*.65,r*.912),(h-cap*.273,r*1.22)],ma,10 if detail else 6,.965,.15)
 if detail:
  for s in (-1,1):
   f.rod((x+s*r*.859,d+r*.336,h-cap*.526),(x+s*r*.859,d+r*1.153,h-cap*.526),r*.501,ma,8,1,.13)
   f.rod((x+s*r*.859,d+r*1.137,h-cap*.526),(x+s*r*.859,d+r*1.238,h-cap*.526),r*.257,'dressdark',6,.896,.21)
  for dz,rad in ((.435,1.392),(.71,1.249),(.88,1.161)):
   m.cyl(pt,z+cap*dz,z+cap*(dz+.125),r*rad,ma,10,1.05,.183)
def repeat_columns(f,locations,d,z,h,r,ma='dress',detail=1):
 for x in locations:
  name='Column  ·  '+ma
  m=proto(f,name,f.pos(x,d,z),str((ma,round(h-z,2),r,detail)))
  if m:
   with m:column(f.swap(m),x,d,z,h,r,ma,detail)
def pedestals(f,l,r,d,z,h,n=7,ma='dress',piers=0):
 f.block(l,r,z,z+.12,d-.137,d+.142,ma,.89,.17)
 f.block(l-.03,r+.03,h-.135,h,d-.158,d+.156,ma,1.,.16)
 for u in centres(l+.05,r-.05,n):
  m=proto(f,'Spindle  ·  '+ma,f.pos(u,d,z),'rail'+str((ma,round(h-z,2))))
  if m:
   with m:
    m.lathe(f.at(u,d),[(z+.094,.105),(z+.22,.104),(z+.284,.064),(z+(h-z)*.46,.114),
                        (h-.237,.052),(h-.169,.098),(h-.116,.098)],ma,6,.91,.223)
 if piers:
  for u in seq(l+.164,r-.164,piers):
   f.block(u-.18,u+.18,z-.023,h+.02,d-.217,d+.207,ma,.98,.138)
   f.block(u-.245,u+.245,h-.019,h+.104,d-.24,d+.246,ma,.91,.212)
def urn(f,x,d,z,scale=1,ma='dress'):
 p=f.at(x,d)
 m=proto(f,'Vase  ·  '+ma,(*p,z),'urn'+str((scale,ma)))
 if not m:return
 with m:
  m.lathe(p,[(z+h*scale,k*scale)for h,k in [(0,.26),(.136,.26),(.214,.177),(.296,.116),(.379,.204),(.464,.293),(.571,.34),(.686,.317),(.806,.227),(.941,.164),(.978,.234),(1.057,.234),(1.096,.139),(1.198,.067)]],ma,9,.934,.21)
  m.ball((*p,z+1.211*scale),.111*scale,ma,7,4,.941,.22)
def chimney(f,x,d,z,h,width=1.18,depth=.694,n=3,ma='ashlar'):
 a=x-.5*width;b=x+.5*width;u=d-depth*.5;v=d+depth*.5
 f.block(a,b,z,h,u,v,ma,.91,.324)
 for m,w,k,t in [('coping',.04,-.52,.14),('grime',.062,-.17,.182),('coping',.095,-.028,.118)]:
  f.block(a-w,b+w,h+k,h+k+t,u-w,v+w,m,.852,.343)
 R=rng('pot',f.a,x,d)
 for q in centres(a,b,n):
  z=h+R.choice([.52,.525,.53,.685,.748])
  p=f.at(q,d);f.m.cyl(p,h+.07,z,.151,R.choice(['pots','clay','stone','soot']),7,.87,.253,r2=.107)
  f.m.cyl(p,z-.091,z+.068,.143,'soot',7,.911,.323)
def fascia(f,l,r,z,h,d,name,ma='blackwood',paint='ivory',font='sans'):
 f.block(l,r,z,h,d-.275,d,ma,.97,.124)
 f.block(l-.03,r+.03,h-.064,h+.027,d-.259,d+.127,ma,1.,.21)
 f.block(l,r,z-.022,z+.048,d-.233,d+.087,ma,1.,.223)
 if name:f.sign(name,(l+r)*.5,d+.022,(h+z)*.5,min((r-l)*.86,(h-z)*.549*len(name)),(h-z)*.51,paint,font=font,extrude=.01)
def display(f,l,r,z,h,d,name='',ma='blackwood',paint='ivory',n=3,door=1,light=False,sign=True,font='sans'):
 # Shallow, glazed shop windows with a lit head, plinth, and independently recessed doors.
 cap=h-.745 if sign else h
 if sign:fascia(f,l,r,cap,h,d+.163,name,ma,paint,font)
 R=rng('shelf',l,r,z,f.a)
 for i,(a,b)in enumerate(pairs(seq(l,r,n))):
  k=d-(.273 if i==door else .064)
  f.block(a,b,z-.66,cap+.035,d-.72,d-.604,R.choice(['room','blackroom','dark','umbercloth']))
  if i!=door:
   shine=light or R.random()<.486
   f.block(a+.024,b-.041,z+.25,cap-.034,d-.319,d-.299,R.choice(['warmroom','linenroom']) if shine else R.choice(['muslin','shade','umbercloth','anodised']))
   for u,v in pairs(seq(a+.066,b-.066,max(2,round((b-a)*1.72)))):
    panel=R.choice(['muslin','shadowblue','umbercloth','room','shade','charcoal','linenroom']if shine else ['ink','mahogany','grey','casing','slateblue'])
    f.block(u+.019,v-.021,z+.361,cap-R.uniform(.374,1.243),d-.294,d-.272,panel)
   for q in centres(a+.192,b-.192,3):
    f.block(q-.096,q+.102,cap-.419,cap-.348,d-.248,d-.19,'station_fluor' if shine else 'lampglow')
   f.block(a+.073,b-.075,z+.486,z+.514,d-.244,d-.167,'station_signlit')
  floor=z-.35 if i==door else z+.227
  f.block(a,b,z-.683,floor,d-.64,k+.099,ma)
  if i!=door:
   for c in centres(a+.21,b-.21,R.randint(2,4)):
    q=R.uniform(.14,.309);top=z+R.uniform(.5,1.946)
    f.block(c-q,c+q,floor,top,d-.233,d-.147,R.choice(['casing','navy','sage','teal','canvas','linen','oxblood','black']))
    f.block(c-q-.01,c+q+.01,top-.13,top,d-.163,d-.131,'paper')
   f.block(a,b,floor,cap,k-.019,k,'window')
  else:
   f.block(a,b,floor,cap,k-.021,k,'shopglass')
   f.block((a+b)*.5-.045,(a+b)*.5+.045,floor,cap,k-.046,k+.059,ma)
   f.block(a,b,z+2.23,z+2.354,k-.046,k+.051,ma)
  f.block(a,a+.142,z-.711,cap,d-.639,d+.026,ma)
  f.block(b-.092,b,z-.709,cap,d-.626,d+.045,ma)
  f.block(a,b,cap-.162,cap,d-.579,d-.171,'station_signlit' if light or R.random()<.41 else 'warmroom')
  f.block(a,b,cap-.072,cap,d-.519,d+.031,ma)
  f.block(a,b,cap-.871,cap-.792,k-.062,k+.078,ma)
def iron(f,l,r,d,z,h,ma='rail',sx=.157):
 for q in [z+.153,h-.091,h]:f.block(l,r,q,q+.046,d-.031,d+.031,ma)
 for x in seq(l,r,max(2,round((r-l)/sx))):
  f.block(x-.021,x+.021,z-.031,h+.01,d-.021,d+.021,ma)
def band(f,z,d=.0,ma='dress',s=1.,kind='string',l=0,r=None,age=.177):
 mould(f,l,f.L if r is None else r,z,s,ma,d,kind,.976,age)
def caproof(f,a,b,d,v,z,eave,setback=1.255,ma='slate'):
 # Four true falls from the hip and a raised ridge. Positive d faces the road.
 top=(min((b-a)*.448,setback),min((d-v)*.445,setback))
 def ring(x,y,h):return [f.pos(u,vv,h)for u,vv in [(a+x,d-y),(b-x,d-y),(b-x,v+y),(a+x,v+y)]]
 f.m.shell([ring(0,0,z),ring(*top,eave)],ma,.998,.18)
 f.block(a+top[0]-.075,b-top[0]+.075,eave-.08,eave+.046,v+top[1]-.075,d-top[1]+.075,'ridge')
