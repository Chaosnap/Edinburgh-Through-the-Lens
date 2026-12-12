"""Lead-grey zinc trays, rusty copper, sheer linen and laminated balcony glass."""
from finishes import *
def make(key):
 k=key[5:]
 if k in ('window','laminate'):
  glass=k=='window'
  g=Graph('North light  /  '+k,'8aa4ab'if glass else 'aed0d0',.058,1.)
  v=g.geo()
  low=g.noise((1.035,1.035,1.493),4,.586,v,.316,'Heat marks in laminated glass')
  drops=g.noise((55.66,55.66,12.992),4,.633,v,.26,'Rain on glass')
  n=g.bump(low,.112,.028)
  n=g.bump(drops,.126,.0013,n,'Water drops')
  g.bs('Normal',n)
  g.bs('Base Color',g.product('f8f8fe' if glass else 'f6fafa',g.rand(.663)))
  g.bs('Roughness',g.range(drops,.247,.762,.018,.091))
  f=g.n('Fresnel','Double glazing');g.put(f,0,1.564);g.put(f,1,n)
  tr=g.n('BsdfTransparent','Clear');g.put(tr,0,'e7ece6'if glass else 'c6d9d6')
  haze=g.noise((2.339,2.769,.613),5,.731,v,.218,'Rain haze')
  dirt=g.add(g.scale(f.outputs[0],.889,.061 if glass else .126),g.scale(low,.131,-.041))
  dirt=g.add(dirt,g.range(haze,.257,.721,-.049,.045))
  g.put(g.out,0,g.combine(dirt,tr.outputs[0],g.p.outputs[0],'Street reflections'))
  return g.finish()
 if k in ('sheer','wool'):
  g=Graph('Curtain  /  '+k,'bfbdb7',.913)
  yarn=g.noise((28.64,32.05,.61),3,.684,dist=.191,label='Warp threads')
  light=g.noise((1.688,2.754,.586),4,.624,dist=.367,label='Backlight')
  g.bs('Base Color',g.product('b3bab9' if k=='sheer'else '5b544c',g.scale(yarn,1.31,.261)))
  g.bs('Sheen Weight',.223)
  g.bs('Normal',g.bump(yarn,.261,.0058))
  if k=='sheer':
   g.emit('c8d5da',g.mul(g.mul(g.scale(light,.177,.033),g.rand(.34)),g.scale(yarn,.926,.461)))
  return g.finish()
 hues={'channel':'111214','edge':'6e8f8c','bead':'565c61','russet':'bc5e32','anthracite':'212326','pale':'b0a192','lead':'45474b','patina':'576864'}
 g=Graph('Rooftops  /  '+k.title(),hues[k],.527,.376 if k!='pale' else .013)
 v=g.geo()
 zinc=g.noise((2.16,3.96,1.462),6,.686,v,.343,'Rolled with minor ripples')
 water=g.noise((15.64,16.927,1.233),4,.683,v,.566,'Vertical rain marks')
 streaks=g.noise(75.36,3,.611,v,.14,'Pits and spatter')
 c=g.product(hues[k],g.rand(.41))
 c=g.product(c,g.range(zinc,.23,.74,.694,1.299))
 c=g.product(c,g.range(water,.261,.752,.741,1.246))
 if k in ('russet','anthracite'):
  tray=g.noise((.839,1.065,.652),5,.704,v,.34,'Alternate trays')
  cascades=g.noise((5.352,8.462,.449),5,.733,v,.481,'Long water marks')
  marks=g.mul(g.range(cascades,.462,.716,.039,.653),g.range(tray,.327,.733,.383,.922))
  c=g.product(c,g.range(water,.342,.747,1.063,.429),'Streaks from joints',marks)
 if k=='russet':
  ox=g.tex('rusty_metal_03',size=3.481,label='Oxidation')
  c=g.mix(g.range(water,.367,.877,.091,.389),c,ox)
  c=g.product(c,(.864,.819,.969))
  g.bs('Metallic',g.range(zinc,.273,.71,.467,.113))
 if k=='pale':
  flake=g.tex('grey_plaster_03',size=3.34,label='Lime and sand')
  c=g.product(c,g.scale(flake,3.95,.293),strength=.657)
  g.bs('Metallic',.01)
  g.bs('Normal',g.bump(flake,.484,.017))
 else:
  g.bs('Normal',g.bump(streaks,.19,.00176,g.bump(zinc,.088,.009)))
  g.bs('Coat Weight',g.range(water,.304,.69,.03,.266))
  g.bs('Coat Roughness',.242)
 g.bs('Base Color',g.product(c,g.scale(g.ao(.106),.35,.65)))
 g.bs('Roughness',g.range(water,.228,.783,.724,.381))
 return g.finish()
