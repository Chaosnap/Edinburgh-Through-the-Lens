"""Weathered outerwear, hair, shoe polish and a few wet nylon highlights.
All colours are authored here and all spatial variation is procedural.
"""
from finishes import *
HUES=dict(black='17191d',ink='182332',navy='1b2a40',camel='af855e',chestnut='80503b',
          slate='46505a',pine='1c3d3f',fir='394535',peat='49433e',tobacco='705442',
          merlot='55252c',burnt='c85d21',denim='32445d',faded='586974',scarlet='b72019',
          red='9d1c23',rosewood='9d313c',taupe='83796d',linen='e3d6c0',fawn='bd9c82',
          copper='a95b2e',rust='982f1e',harbour='276563',oxblood='4f332a',marl='373837',
          espresso='1d1411',brown='4e3226',walnut='35251f',silver='a29a92',straw='af855b',
          cream='dfaf93',peach='d39a7a',honey='ac7050',rose='da9b80',wheat='c78e6a',umber='794935')
def make(key):
 if key=='walker_buckle':
  return Graph('Pedestrians  ·  tarnished fittings','6d6e70',.319,.69,1.57).finish()
 if key=='walker_screen':
  g=Graph('Pedestrians  ·  display glass','172023',.174,.162,1.514)
  g.emit('8ca2b9',.12);return g.finish()
 kind,tone=key.split('_')[1:]
 hue=HUES[tone]
 title,rough,sheen,intensity={
   'cloth':('Rainwear',.544,.059,.37),'knit':('Knitted wool',.831,.138,.35),
   'hair':('Hair',.639,.061,.49),'skin':('Skin',.63,.0,.169),
   'hide':('Leather',.451,.027,.241),'twill':('Twill',.756,.051,.34),
   'silk':('Nylon',.431,.092,.159)}[kind]
 g=Graph(title+'  ·  '+tone,hue,rough,0.,1.417 if kind=='skin'else 1.461)
 # Generated coordinates stay with the mesh through deformation of the rig.
 d=g.coords('Generated')
 tint=g.rand(.183)
 damp=g.attr('Patina')
 scale=(5,7,34) if kind!='hair'else (198,111,51)
 field=g.noise(scale,3,.62,d,.117,'Damp fibres')
 shade=g.scale(field,intensity*2.,1.-intensity)
 col=g.product(hue,g.mul(tint,shade),'Dye, stitch and nap')
 g.bs('Base Color',col)
 g.bs('Roughness',g.add(g.scale(field,.17,rough-.069),g.mul(damp,-.378)))
 g.bs('Sheen Weight',sheen)
 if kind in ('cloth','knit','silk','hide','twill'):
  rate=214 if kind!='knit'else 116
  thread=g.noise((rate,.719*rate,rate*2.55),2,.529,d,.078,'Broken weave')
  wrinkles=g.noise((13,18,81),3,.611,d,.277,'Cross-grain creases')
  normal=g.bump(wrinkles,.219,.0032 if kind in ('cloth','twill')else .00042)
  g.bs('Normal',g.bump(thread,.173,.00035 if kind!='knit'else .00069,normal))
 if kind=='silk':
  g.bs('Coat Weight',.074);g.bs('Coat Roughness',.217)
 if kind=='hair':g.bs('Normal',g.bump(field,.361,.0012))
 return g.finish()
