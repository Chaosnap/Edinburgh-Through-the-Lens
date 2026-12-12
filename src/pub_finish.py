"""Painted joinery, oak, old brass, bar mirror, leaves, glassware."""
from finishes import *
coats={'ink':'17191c','port':'54151e','sage':'485e4c','aqua':'486971','azure':'11469b','navy':'19222e','rose':'803939','sea':'355356','moss':'253126','oat':'bfa987','ivory':'d2c4aa','green':'103e30','fir':'1c332b','sienna':'853f28','jade':'3e5b50','milk':'532d21','crimson':'8e2024','coal':'27262b','purple':'3f293e','toffee':'955c39','chocolate':'33211c','charcoal':'282d2f','dark':'111413','teal':'0d343a','smoke':'4d4948','golden':'a28252','rust':'7b3422','claret':'471521','stone':'726b63','yellow':'bf8549','dusk':'36384b','cafe':'725644'}
def worn(key,base):
 g=Graph('Historic paint  /  '+key.title(),base,.44)
 peeled=g.tex('weathered_peeling_timber',size=(1.92,1.92,2.75),label='Age in the boards')
 loss=g.noise(4.2,5,.82,dist=.67,label='High spots and flake')
 long=g.noise((174,174,8.7),4,.62,dist=.148,label='Brush grain')
 islands=g.noise((5.7,5.7,1.01),5,.68,dist=.14,label='Run-off and uneven varnish')
 e=g.range(peeled,.03,.57,.0,.49);p=g.range(loss,.542,.81,0,.72)
 v=g.add(g.mul(e,p),g.range(long,.665,.83,0,.307))
 c=g.product(base,g.rand(.74))
 c=g.product(c,g.scale(long,.69,.6))
 c=g.product(c,g.scale(peeled,1.704,.784),'Wood fibre telegraph',.583)
 c=g.product(c,g.scale(islands,1.22,.46),'Rain washed boards',.729)
 c=g.mix(g.scale(v,1.17,.0,clamp=True),c,'956c50',label='Under the paint')
 g.bs('Base Color',c);g.bs('Roughness',g.scale(islands,.49,.161))
 g.bs('Coat Weight',g.range(loss,.34,.73,.414,.038))
 g.bs('Coat Roughness',g.scale(islands,.42,.122))
 g.bs('Normal',g.bump(long,.37,.0013,g.bump(peeled,.51,.0038)))
 return g.finish()
def make(key):
 k=key[4:]
 if k in coats:return worn(k,coats[k])
 if k in ('elm','tavern','stain','whiskey','ash','butcher'):
  a,b={'elm':('572b10','bb7740'),'tavern':('301810','734026'),'stain':('241212','844e2b'),'whiskey':('331c0a','ad591a'),'ash':('695038','ba9762'),'butcher':('382219','945836')}[k]
  g=Graph('Joinery  /  '+k.title(),b,.42)
  vert=k not in ('butcher','tavern')
  grain=g.noise((74,64,3.57) if vert else (4.63,4.63,56),5,.58,dist=.423,label='Long grain')
  ray=g.noise((151,151,7.1)if vert else (2.86,2.86,131),3,.53,dist=.26,label='Medullary ray')
  c=g.mix(g.range(grain,.206,.805),a,b)
  g.bs('Base Color',g.product(c,g.mul(g.rand(.76),g.scale(ray,1.03,.52))))
  g.bs('Roughness',g.scale(grain,.431,.162))
  g.bs('Coat Weight',.316);g.bs('Coat Roughness',.218)
  g.bs('Normal',g.bump(ray,.459,.0017,g.bump(grain,.407,.0029)))
 elif k in ('brass','gilt','copper','pewter','ticket'):
  base={'brass':'b89356','gilt':'edd393','copper':'cc7948','pewter':'a79278','ticket':'cbac70'}[k]
  g=Graph('Metalwork  /  '+k,base,.277,.71)
  x=g.noise(39.33,5,.667,dist=.18,label='Hammered and spotted')
  y=g.noise((23,23,6.5),4,.676,label='Verdigris')
  c=g.product(base,g.scale(x,.861,.579))
  c=g.mix(g.range(g.add(x,y),1.11,1.51,0,.32 if k=='gilt'else .93),c,'4e533e')
  if k=='ticket':g.emit(c,.202)
  g.bs('Base Color',c);g.bs('Metallic',g.range(x,.3,.72,.976,.498))
  g.bs('Roughness',g.range(y,.187,.781,.167,.537));g.bs('Normal',g.bump(x,.236,.0019))
 elif k in ('porter','lager','gin','merlot'):
  color={'porter':'431f13','lager':'935226','gin':'70877b','merlot':'391519'}[k]
  g=Graph('Bottle  /  '+k,color,.089,.221,1.54)
  g.bs('Base Color',g.product(color,g.rand(.668)))
  g.bs('Coat Weight',.736);g.bs('Coat Roughness',.064)
  g.bs('Transmission Weight',.17)
 elif k in ('blackboard','linen','awning','guinness','dove','cream','sail'):
  base={'blackboard':'252522','linen':'a08c7b','awning':'1b1c1e','dove':'46413e','cream':'c8b290','sail':'454f47','guinness':'241315'}[k]
  g=Graph('Canvas  /  '+k,base,.711)
  n=g.noise(82,4,.72,label='Nap');water=g.noise(6,5,.711)
  g.bs('Base Color',g.product(g.product(base,g.scale(n,.818,.661)),g.scale(water,.87,.587)))
  g.bs('Normal',g.bump(n,.314,.0029))
  if k!='blackboard':g.bs('Sheen Weight',.16)
 elif k in ('leaf','holly','laurel','ivy','bracken'):
  base={'leaf':'51632a','holly':'2a411c','laurel':'384626','ivy':'445224','bracken':'534628'}[k]
  g=Graph('Foliage  /  '+k,base,.397)
  x=g.noise(17.,4,.66)
  c=g.product(base,g.mul(g.rand(.426),g.scale(x,1.27,.526)))
  g.bs('Base Color',c);g.bs('Coat Weight',.275);g.bs('Coat Roughness',.272)
  tr=g.n('BsdfTranslucent','Transmitted leaf light');g.put(tr,0,c)
  g.put(g.out,0,g.combine(.251,g.p.outputs[0],tr.outputs[0]))
 elif k in ('oxide','carbon','ochreboard'):
  basic={'oxide':'7c281e','carbon':'29231c','ochreboard':'b7a482'}[k]
  g=Graph('Shop fascia  /  '+k,basic,.683)
  drift=g.noise((4.44,4.44,2.713),6,.796,g.geo(),.237,'Shadows of earlier coats')
  wear=g.noise((27,27,23),5,.673,g.geo(),.217,'Blown-off lettering')
  flecks=g.noise(136.,3,.68,g.geo(),.069,'Pin pricks')
  pat=g.add(g.mul(drift,.75),g.mul(wear,.46))
  if k=='ochreboard':
   chips=g.range(pat,.568,.785,0,.968)
   wet=g.noise((7,7,1.24),6,.77,g.geo(),.47,'Green tide marks')
   c=g.mix(chips,basic,'625347')
   c=g.mix(g.range(wet,.605,.755,0,.66),c,'594e24')
   c=g.product(c,g.scale(flecks,1.041,.577))
   g.bs('Base Color',c)
   g.bs('Normal',g.bump(g.add(wear,g.mul(flecks,.366)),.367,.011))
  else:
   c=g.mix(g.range(pat,.501,.909,.0,.751),basic,'8b795f')
   g.bs('Base Color',g.product(c,g.scale(flecks,1.203,.516)))
   g.bs('Normal',g.bump(wear,.36,.0018))
   missing=g.range(g.add(g.mul(pat,.888),g.mul(flecks,.372)),.868,.943)
   g.put(g.out,0,g.combine(missing,g.p.outputs[0],g.n('BsdfTransparent','Missing pigment').outputs[0]))
 elif k=='mirror':
  g=Graph('Bar mirror','806f60',.149,.94);n=g.noise(17,4,.6)
  g.bs('Roughness',g.range(n,.272,.702,.101,.329));g.bs('Normal',g.bump(n,.22,.0007))
 else:raise KeyError(key)
 return g.finish()
