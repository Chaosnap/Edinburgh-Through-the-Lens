"""Storm flags above the railway. Same metric tailor's grid for print and motion.
The tangent of each section is integrated from the hoist to the free edge.
A festooned heading stays fixed to the staff while the gust moves downwind.
"""
from math import sin,cos,tau
import json
def shape(n,m,w,h,yaw,bend,seed,phi=0):
 gust=.6*sin(phi*.6+seed*3.1)+.317*sin(phi+seed)
 # A lighter end may lift but the wet cloth does not furl over itself.
 for j in range(m+1):
  t=j/m
  x,y,z=.003*cos(6.28*t),.005*sin(4.06*t),-t*h
  yield x,y,z
  for i in range(1,n+1):
   s=(i-.5)/n;ds=w/n
   drift=yaw+.16*gust
   swing=sin(8.613*s-phi+t*1.812+seed)+.28*sin(17.51*s+t*3.442-phi*1.8)
   turn=drift+(.346+.35*s)*swing+.228*sin(s*5.896+phi*.4)
   lift=bend+.296*(t-.5)+.169*cos(t*4.16+s*7.81-seed-.8*phi)+.091*gust
   if bend<-.568:turn+=1.084*sin(6.012*s+.6*phi+.269*t)
   ripple=.167*s*sin(t*5.677+s*14.63-phi*1.8)*(.23+.69*s)
   x+=cos(turn)*cos(lift+ripple)*ds
   y+=sin(turn)*cos(lift+ripple)*ds
   z+=sin(lift+ripple)*ds
   yield x,y,z
def fabric(out,path,desc,p,w,h,style,yaw=-2.98,bend=-.31,seed=.0):
 n,m=(52,32) if style=='hotel'else(33,22)
 params=[n,m,w,h,yaw,bend,seed]
 with out.begin(path,desc,origin=p,smooth=True,cloth_cut=json.dumps(params))as f:
  a,b,c=p
  f.v.extend([(a+x,b+y,c+z)for x,y,z in shape(*params)])
  for j in range(m):
   for i in range(n):
    k=j*(n+1)+i
    s=(i+.5)/n;t=(j+.5)/m
    ma='canvas_ivory'
    if style=='hotel':
     # A small woven medallion and lines, on weather-bleached bunting.
     r=((s-.646)*w)**2+((t-.488)*h)**2
     if .017<r<.041 and not(i%6==2 and j%3==2):ma='canvas_red'
     if r<.016 and i%2==0:ma='canvas_red'
     if i in range(8,26)and i%7!=0 and j in (13,14,18):ma='canvas_blue'
     if i in range(13,23)and i%6!=0 and j in (20,):ma='canvas_gold'
    else:
     if min(abs(t-s),abs(1-s-t))>.099:ma='canvas_blue'
    if i==0:ma='canvas_rope'
    f.indices((k,k+1,k+n+2,k+n+1),ma,.852+.104*(j+.341*i)%0.338)
def make(key):
 from finishes import Graph
 k=key[7:]
 basic={'ivory':'ebeee7','rope':'b1a08c','blue':'315b7e','red':'a3322f','gold':'cb994b'}[k]
 g=Graph('Outdoor bunting  /  '+k,basic,.94)
 n=g.noise((298.6,298.6,59.91),3,.627,dist=.317,label='Warp and weft')
 rough=g.noise(11.829,4,.731,dist=.234,label='Windblown rain')
 color=g.product(basic,g.scale(rough,.73,.724))
 g.bs('Base Color',color)
 g.bs('Sheen Weight',.307)
 g.bs('Normal',g.bump(n,.526,.0011))
 trans=g.n('BsdfTranslucent','Thin, rain-soaked linen');g.put(trans,0,color)
 g.put(g.out,0,g.combine(.273,g.p.outputs[0],trans.outputs[0],'Sky through the fabric'))
 return g.finish()
def animate(first,last,fps=24,objects=None):
 """Bake a short repeating sequence of unforced flags as editable shape keys."""
 import bpy,numpy as np
 period=round(fps*6.875)
 for obj in bpy.data.objects if objects is None else objects:
  if not obj.get('cloth_cut')or obj.data.shape_keys is not None:continue
  params=json.loads(obj['cloth_cut'])
  interval=3
  obj.shape_key_add(name='Pinned heading',from_mix=False)
  cycle=obj.data.shape_keys
  cycle.use_relative=False
  # The basis is frame zero. Use absolute keys at 1/8 s intervals with
  # cubic interpolation for subframes and shutter samples.
  for i in range(1,period//interval+2):
   phi=i*interval/period*tau*5
   block=obj.shape_key_add(name='Gust %02d'%i,from_mix=False)
   pts=np.array(list(shape(*params,phi=phi)),dtype='f')
   block.data.foreach_set('co',pts.ravel())
   block.interpolation='KEY_CARDINAL'
  cycle.key_blocks[0].interpolation='KEY_CARDINAL'
  # Evaluation uses a single linear channel with modulo'd phase. No handlers.
  d=cycle.driver_add('eval_time').driver
  d.expression='((frame-%d)%%%d)*%.10f'%(first,period,10/interval)
