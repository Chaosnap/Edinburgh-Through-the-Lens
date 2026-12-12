"""Cycles finishes in metric space. Geometry attributes supply mortar/stone variation
and weathering. Box samples use object coordinates. Roof courses and drainage are UV bound.
"""
from pathlib import Path
import math,bpy
root=Path(__file__).resolve().parents[1]
def srgb(x):
 v=bytes.fromhex(x.lstrip('#')) if isinstance(x,str) else None
 return tuple((c/255/12.92 if c/255<=.04045 else ((c/255+.055)/1.055)**2.4) for c in v)+(1.,) if v else tuple(x)
def rgba(x):
 if isinstance(x,str):return srgb(x)
 if type(x) in (float,int):return (x,x,x,1.)
 if isinstance(x,(tuple,list)) and len(x)==3:return (*x,1.)
 return x
def socket(x):return isinstance(x,bpy.types.NodeSocket)
def imagepath(key,slot):
 if key=='pavement':return root/'materials/ground'/('asphalt_'+slot+'.jpg')
 if key.endswith(('.png','.jpg','.exr')):return root/'materials'/key
 return next((root/'materials'/key).glob(slot+'_*'))
class Graph:
 def __init__(self,name,color='58524e',rough=.63,metal=0.,ior=1.5):
  m=bpy.data.materials.new(name);m.use_nodes=True
  self.m=m;self.nt=m.node_tree;self.nt.nodes.clear();self.tc=None;self.point=None;self.object=None
  self.out=self.n('OutputMaterial','Surface')
  self.p=self.n('BsdfPrincipled','Surface response')
  self.put(self.out,0,self.p.outputs[0])
  self.put(self.p,'Base Color',color)
  self.put(self.p,'Metallic',metal);self.put(self.p,'Roughness',rough);self.put(self.p,'IOR',ior)
  m.diffuse_color=rgba(color);m.metallic=metal;m.roughness=rough
 def n(self,kind,label=None):
  node=self.nt.nodes.new('ShaderNode'+kind)
  if label:node.label=label
  return node
 def put(self,node,key,value):
  target=node.inputs[key]
  if socket(value):self.nt.links.new(value,target)
  elif target.type=='RGBA':target.default_value=rgba(value)
  elif value is not None:target.default_value=value
  return node
 def bs(self,key,value):self.put(self.p,key,value)
 def geo(self,what='Position'):
  if not self.point:self.point=self.n('NewGeometry','World position')
  return self.point.outputs[what]
 def coords(self,key='Object'):
  if not self.tc:self.tc=self.n('TexCoord','Local metres')
  return self.tc.outputs[key]
 def attr(self,key):
  n=self.n('Attribute',key);n.attribute_name=key
  return n.outputs['Fac']
 def val(self,x,name):
  n=self.n('Value',name);n.outputs[0].default_value=x;return n.outputs[0]
 def op(self,mode,a,b=None,c=None,label='',clamp=False):
  n=self.n('Math',label);n.operation=mode;n.use_clamp=clamp
  self.put(n,0,a)
  if b is not None:self.put(n,1,b)
  if c is not None:self.put(n,2,c)
  return n.outputs[0]
 def mul(self,a,b,label=''):return self.op('MULTIPLY',a,b,label=label)
 def add(self,a,b,label=''):return self.op('ADD',a,b,label=label)
 def scale(self,a,k,b=0,label='',clamp=False):return self.op('MULTIPLY_ADD',a,k,b,label,clamp)
 def range(self,a,start,end,lo=0.,hi=1.,label=''):
  n=self.n('MapRange',label)
  for j,v in enumerate([a,start,end,lo,hi]):self.put(n,j,v)
  return n.outputs[0]
 def vector(self,mode,x,y,label=''):
  n=self.n('VectorMath',label);n.operation=mode;self.put(n,0,x);self.put(n,1,y)
  return n.outputs[0]
 def mix(self,fac,a,b,mode='MIX',label=''):
  n=self.n('MixRGB',label);n.blend_type=mode
  self.put(n,0,fac);self.put(n,1,a);self.put(n,2,b)
  return n.outputs[0]
 def product(self,a,b,label='',strength=1):return self.mix(strength,a,b,'MULTIPLY',label)
 def combine(self,fac,a,b,label=''):
  n=self.n('MixShader',label)
  self.put(n,0,fac);self.put(n,1,a);self.put(n,2,b);return n.outputs[0]
 def noise(self,scale,detail=4,rough=.64,coord=None,dist=0.,label='',color=False):
  n=self.n('TexNoise',label)
  v=self.coords() if coord is None else coord
  if type(scale) is tuple:v=self.vector('MULTIPLY',v,scale,'Anisotropy');scale=1.
  self.put(n,'Vector',v);self.put(n,'Scale',scale);self.put(n,'Detail',detail);self.put(n,'Roughness',rough);self.put(n,'Distortion',dist)
  return n.outputs['Color' if color else 'Fac']
 def tex(self,key,slot='Diffuse',size=1.,vec=None,box=True,label='',data=None):
  im=bpy.data.images.load(str(imagepath(key,slot)),check_existing=True)
  data=slot!='Diffuse' if data is None else data
  if data and im.colorspace_settings.name!='Non-Color':im.colorspace_settings.name='Non-Color'
  n=self.n('TexImage',label or key.replace('_',' ').title())
  n.image=im
  if box:n.projection='BOX';n.projection_blend=.14
  if vec is None:vec=self.coords('Object' if box else 'UV')
  if size!=1:
   factors=tuple(1/x for x in size)if isinstance(size,tuple)else (1/size,)*3
   vec=self.vector('MULTIPLY',vec,factors,'Metres per scan')
  self.put(n,'Vector',vec)
  return n.outputs[0]
 def bump(self,a,power=.25,height=.012,normal=None,label='',invert=False):
  n=self.n('Bump',label);n.invert=invert
  self.put(n,'Strength',power);self.put(n,'Distance',height);self.put(n,'Height',a)
  if normal is not None:self.put(n,'Normal',normal)
  return n.outputs[0]
 def normal(self,key,size=1,power=1,vec=None):
  m=self.tex(key,'nor_gl',size,vec,False)
  n=self.n('NormalMap','Scanned relief');self.put(n,'Strength',power);self.put(n,'Color',m)
  return n.outputs[0]
 def ao(self,d=.29):
  n=self.n('AmbientOcclusion','Sheltered deposits');n.samples=3;n.only_local=False
  self.put(n,'Distance',d)
  return n.outputs['AO']
 def rand(self,minimum=.35):
  return self.op('MAXIMUM',self.attr('Quarry'),minimum,label='Stone value')
 def emit(self,color,energy=1):
  self.bs('Emission Color',color);self.bs('Emission Strength',energy)
 def finish(self):
  # Topological node layout with enough room for the large texture and noise nodes.
  ranks={}
  def visit(n,i):
   if ranks.get(n,-1)>=i:return
   ranks[n]=i
   for s in n.inputs:
    if s.is_linked:visit(s.links[0].from_node,i+1)
  visit(self.out,0)
  rows={}
  for n,r in ranks.items():
   h={'TEX_IMAGE':343,'BSDF_PRINCIPLED':550,'TEX_NOISE':435,'TEX_COORD':332,'BUMP':265,'MATH':180,'MIX_RGB':208,'MAP_RANGE':320,'VECT_MATH':215,'NEW_GEOMETRY':425,'ATTRIBUTE':205}.get(n.type,234)
   stack=rows.get(r,0)
   n.location=(320-317*r,-stack)
   n.width=255 if n.type in ('TEX_IMAGE','BSDF_PRINCIPLED') else 197
   rows[r]=stack+h
  for n,r in ranks.items():n.location.y+=min(rows[r]*.39,1050)
  return self.m
# Stones are spectrally different according to quarry and degree of dressing.
STONE={'stone':'a28873','smoke':'887362','pale':'b39983','buff':'b59779','rose':'b67f66','ochre':'af805b','repair':'bda992','dress':'ae9881','dressdark':'8e7865','boss':'95816e','vermiculated':'857462','moulding':'99816d','granite':'827c78','aged':'706257','point':'8d877e','darkjoint':'655f54','kerb':'827d73','coping':'8d8173','step':'736f67','soot':'564b43','mossstone':'756f57','flagstone':'807c77','redstone':'995e48','brown':'836a57','grime':'5c5146','lime':'c4b5a2','gothic':'574942','grey':'928878','stug':'958478','tenement':'977458'}
STONE.update({'dress':'998070','dressdark':'816c5a','repair':'ae9980','ochre':'a77d5b','point':'ad9a84','darkjoint':'837567'})
STONE.update({'wornedge':'969084','lichen':'626732','rainsteps':'736f69'})
def quarried(key):
 g=Graph('Sandstone  /  '+key.title(),STONE[key],.76)
 detailed=key in ('stone','buff','rose','pale','smoke','aged','ochre','repair','boss','grey','stug','redstone','tenement')
 fine=key in ('dress','dressdark','moulding','granite','coping','gothic','lime')
 floor=key in ('step','rainsteps','kerb','flagstone','wornedge','mossstone')
 rough=key=='vermiculated'
 joint=key in ('point','darkjoint')
 tone=g.rand(.86 if fine or joint else .59)
 if detailed:
  tone=g.range(tone,.546,1.439,.534,1.612,'Cut and polished faces')
 t=g.attr('Patina')
 v=g.coords()
 rock=g.tex('rock_surface',size=(1.53,1.53,1.26),vec=v,label='Sedimentary grain')
 a=g.scale(rock,8.15,-.02,'Normalise base value')
 salt=g.tex('sandstone_cracks',size=1.92,label='Old spalling')
 damaged=g.tex('lichen_rock',size=(3.7,3.7,4.6),label='Granular encrustation')
 macro=g.noise(.325,6,.69,dist=.37,label='Rain-washed & sheltered stone')
 worn=g.noise((5.45,5.45,.865),5,.64,dist=.29,label='Traces of run-off')
 coarse=g.noise(11.,6,.72,label='Pitting')
 stain=g.scale(macro,2.1,-.64,'Uneven exposure',True)
 grit=g.scale(damaged,8,-.08,'Dark inclusion',True)
 uneven=g.scale(g.add(stain,g.mul(worn,.8)),.84,-.18,clamp=True)
 chips=g.scale(salt,2.1,.06,'Fretted arrises')
 c=g.product(STONE[key],tone,'Each stone from the yard')
 c=g.product(c,a,'Minute surface variation',.53 if fine else .69)
 c=g.product(c,chips,'Chalky deposits',.27 if fine else .36)
 c=g.product(c,g.scale(uneven,.71,.613),'Variation across several bays')
 c=g.product(c,g.scale(grit,1.15,.61),'Micro-lichen',.34 if fine else .43)
 if fine or detailed:
  foliation=g.noise((3.5,3.5,62),4,.71,dist=.052,label='Sedimentary lamination')
  c=g.product(c,g.range(foliation,.24,.76,.76,1.12),'Mineral traces')
 mask=g.tex('Runoff.png',box=False,data=True,label='Built from ledges and reveals  /  R soot · G algae · B rust') if detailed else None
 if mask:
  sep=g.n('SeparateColor','Height and splash zones');g.put(sep,0,mask)
  carbon,green,oxide=sep.outputs[:3]
  k=g.add(g.mul(carbon,g.scale(worn,.87,.64)),t)
  organic=g.mul(g.scale(g.add(grit,coarse),1.8,-.96,clamp=True),green)
  c=g.mix(g.mul(organic,.86),c,'434426',label='Damp growth')
  c=g.mix(g.mul(oxide,.67),c,'74381b',label='Oxide run')
 else:k=t
 k=g.add(k,g.scale(macro,-.53,.31),'Atmospheric soot')
 if detailed or fine or rough:
  # The face freshly exposed to rain is warm and rich, the remaining crust is
  # nearly black. Damp plinths retain the long mineral streak below each sill.
  crust=g.range(k,.098,1.195,.037,.929,'Sheltered coal dust')
  clear=g.range(k,.057,1.023,.982,.11,'Scoured to the orange bed')
  ochre=g.range(g.add(worn,g.mul(macro,.436)),.441,.96,.081,.879)
  clean=g.product(c,g.mix(ochre,(1.278,1.306,1.392,1),(1.791,1.552,1.511,1)),label='Cream, honey and iron sandstone')
  c=g.mix(clear,c,clean,label='Washed stone')
  c=g.mix(crust,c,g.product(c,(.089,.09,.103,1)),label='Coal deposits retained in recesses')
  c=g.product(c,(1.135,1.129,1.166,1),'Dressed stone gain')
 else:c=g.mix(g.scale(k,.843,0,clamp=True),c,g.product(c,(.149,.142,.139,1)),'MIX','Older black crust')
 if fine or detailed or rough:
  c=g.product(c,g.scale(g.ao(.302),.515,.485),'Carbon gathered below projections')
 if key in ('mossstone','step','rainsteps','grime','lichen'):
  growth=g.scale(g.add(uneven,g.mul(coarse,.36)),3.8,-1.91 if key in ('lichen','mossstone') else -2.81,clamp=True)
  c=g.mix(g.mul(growth,.84),c,g.product('4a5422',grit),label='Growth on damp north-facing stone')
 g.bs('Base Color',c)
 g.bs('Roughness',g.range(coarse,.18,.82,.44 if floor else .55,.835,'Saturated patches'))
 finegrain=g.noise(234.,2,.62,label='Sand grains')
 N=g.bump(finegrain,.36,.0021,label='Micro grain')
 N=g.bump(rock,.48,.029 if not fine else .015,N,'Sandy relief')
 N=g.bump(salt,.36,.008 if fine else .018,N,'Loss of surface')
 if fine or detailed:N=g.bump(foliation,.31,.0043,N,'Laminated bed')
 if rough:
  N=g.bump(g.noise(27,4,.79,dist=.46),.82,.094,N,'Rusticated punch')
 if key=='stug':
  N=g.bump(g.noise((99.,99.,31.),2,.52),.74,.015,N,'Chisel marks')
 if floor:
  g.bs('Coat Weight',g.range(worn,.32,.63,.62,.05));g.bs('Coat Roughness',.225);g.bs('Coat IOR',1.333);g.bs('Coat Normal',N)
 if key=='rainsteps':
  pooling=g.noise((1.27,1.077,2.6),6,.633,dist=.117,label='Rain between courses')
  polish=g.noise((5.56,8.68,2.),4,.671,dist=.197,label='Footfall')
  film=g.range(g.add(pooling,g.mul(polish,.35)),.514,.765,.965,.183,'Water in the hollow')
  g.bs('Base Color',g.product(c,g.scale(film,-.49,.925),'Wet stone'))
  g.bs('Roughness',g.scale(film,-.368,.58))
  g.bs('Coat Weight',g.range(film,.18,.62,.38,1.))
  g.bs('Coat Roughness',g.scale(film,-.197,.245))
  smooth=g.bump(rock,.136,.008,label='Pits in the meniscus')
  g.bs('Coat Normal',g.bump(polish,.094,.011,smooth,'Ripples on the tread'))
 g.bs('Normal',N)
 return g.finish()

BLOCKS={'ashlar':('stone_wall_02',3.14,'987c68',.084),'rubble':('castle_wall_varriation',3.22,'796755',.216),'mass':('old_stone_wall_02',3.6,'887664',.184),'courses':('large_sandstone_blocks',3.65,'978170',.093),'whinstone':('stone_wall_04',3.4,'736353',.15),'render':('grey_plaster_03',3.,'b9ada1',.24),'renderdark':('grey_plaster_03',3.8,'847a73',.24),'slate':('roof_slates_03',2.58,'434245',.157),'tiles':('roof_slates_03',2.61,'494748',.157),'oldtiles':('roof_slates_02',2.67,'433f3d',.24),'shingles':('roof_slates_03',1.9,'303136',.15),'brick':('stone_wall_02',1.6,'894b32',.08),'harled':('grey_plaster_03',2.35,'beac94',.24)}
BLOCKS['silverslate']=('roof_slates_02',2.694,'787574',.224)
def courses(key):
 tex,size,basic,norm=BLOCKS[key];tiled=key in ('tiles','oldtiles','shingles','silverslate')
 g=Graph('Slate  /  '+key.title() if tiled else 'Masonry  /  '+key.title(),basic,.7)
 col=g.tex(tex,size=size,box=not tiled)
 tone=g.rand(.78)
 variation=g.noise((1.0,1.0,.47),6,.71,dist=.13,label='Wind-driven wetting')
 stains=g.noise((5.7,5.7,.64),6,.63,dist=.06,label='Runnels on surface')
 a=g.scale(col,1/norm,0,label='Metered stone')
 layer=g.scale(variation,1.55,.1)
 dirt=g.scale(stains,1.2,.38)
 v=g.product(g.product(basic,a,'Quarried surface'),tone)
 v=g.product(v,layer,'Weather islands')
 v=g.product(v,dirt,'Rain traces')
 v=g.product(v,g.scale(g.attr('Patina'),-.77,1))
 n=None
 if tiled:
  n=g.normal(tex,size,.98)
  g.bs('Specular IOR Level',.134)
  g.bs('Roughness',g.range(variation,.29,.72,.304,.754))
  if key=='silverslate':
   # Rain has collected in a film. Wet slate picks up the bright northern sky.
   g.bs('Specular IOR Level',.288)
   g.bs('Roughness',g.range(stains,.26,.698,.514,.311))
   g.bs('Coat Weight',g.range(variation,.263,.721,.138,.472))
   g.bs('Coat IOR',1.333);g.bs('Coat Roughness',.193)
   g.bs('Coat Normal',n)
   v=g.product(v,(.926,.907,.816,1),'Rain and sky')
  else:v=g.product(v,(.624,.59,.576,1),'Graphite slate')
 else:
  n=g.bump(col,.62,.074,label='Recessed joints')
  if key in ('ashlar','rubble','mass','courses','whinstone'):v=g.product(v,(1.217,1.102,1.071,1),'Iron in the mortar')
 grit=g.tex('rock_surface',size=2.04,label='Fine mineral grain')
 n=g.bump(grit,.38,.012,n,'Exposed grain')
 g.bs('Base Color',g.product(v,g.scale(grit,7.8,.054),'Grain colour',.5))
 g.bs('Normal',n)
 return g.finish()
PAINT={'ivory':'e1d5b8','sash':'cdc8b9','blackwood':'181817','ink':'131419','door':'292923','oxblood':'481816','navy':'182433','bottle':'152a20','sage':'525943','teal':'194749','azure':'0c5081','forest':'0f2d24','blue':'243b61','olive':'4a4f30','ochrewood':'92602f','whitewood':'dedacb','umber':'40362c','oak':'785032','mahogany':'4e2e21','tan':'856249','casing':'423b31','leaf':'493220','iron':'22201d','brass':'b78a47','gold':'e2be69','rust':'763a23','rail':'272828','graphite':'303335','zinc':'373637','lead':'777879','copper':'5b776c','chrome':'a6a6a2','milk':'6b4030','bluegrey':'47535d','pewter':'716f6b','greenwood':'22392e','black':'111217','terracotta':'8a472e','pots':'714434','silver':'9fa2a1'}
PAINT.update({'ridge':'585451','patent':'26282a','slateblue':'37434d','flue':'574c45','courtmetal':'4f5050','claret':'662c28','palewood':'97866d','anodised':'343b3a','roughcast':'917865','railblack':'141514'})
PAINT.update({'clay':'9a4b31','whiting':'fff8e5','putty':'f4e7c9'})
def paint(key):
 basic=PAINT[key]
 metal=key in ('iron','brass','gold','rust','rail','graphite','zinc','lead','copper','chrome','pewter','silver')
 shiny=key in ('brass','gold','chrome','silver')
 g=Graph(('Metal  /  ' if metal else 'Pigment  /  ')+key.title(),basic,.31 if shiny else .46,.8 if metal else 0.)
 shade=g.rand(.91)
 fleck=g.noise(64 if metal else (93,93,24),3,.58,label='Broken varnish')
 fade=g.noise(4.2,4,.76,label='Exposed edges')
 c=g.product(basic,g.product(shade,g.scale(fade,.78,.61)))
 if key in ('iron','rail','rust','lead','zinc','copper'):
  corrosion=g.tex('rusty_metal_03',size=1.85)
  c=g.mix(g.range(fade,.55 if key=='rust' else .69,.81,.0,.84),c,corrosion,label='Oxidation')
 elif not metal and key not in ('gold','ivory','ink'):
  erosion=g.tex('weathered_peeling_timber',size=1.71)
  c=g.mix(g.range(fleck,.7,.865,0,.56),c,erosion,label='Old paint')
 g.bs('Base Color',c)
 g.bs('Roughness',g.range(fade,.18,.83,.152 if shiny else .255,.43 if shiny else .596))
 g.bs('Normal',g.bump(fleck,.23,.00184))
 if key in ('whiting','putty'):
  g.bs('Base Color',g.product(c,(1.61,1.655,1.673),'Fresh putty'))
  g.bs('Roughness',.571)
 return g.finish()
GLASS={'glass':'181a1d','warmglass':'996539','window':'182126','shopglass':'151a1d','canopy':'293336','rainpane':'26333c','glazing':'364049','bottleglass':'193021','stationglass':'363e45'}
GLASS.update({'skyglass':'617078'})
def glass(key):
 basic=GLASS[key];g=Graph('Glass  /  '+key.title(),basic,.094,0,1.49)
 rain=g.noise((46,46,14),3,.73,label='Water rivulets')
 waver=g.noise(3.24,3.,.56,label='Uneven cylinder glass')
 n=g.bump(waver,.186,.029)
 n=g.bump(rain,.21,.0007,n)
 g.bs('Normal',n)
 g.bs('Roughness',g.range(rain,.37,.69,.046,.159))
 if key in ('window','shopglass','canopy','rainpane','bottleglass'):
  # Thin real glazing. A fraction of diffuse opacity represents surface dirt.
  tr=g.n('BsdfTransparent','Clear view into window box')
  tint={'window':'e6e9e7','shopglass':'c4d1cd','bottleglass':'547345','canopy':'c5cdd2'}.get(key,'d4dde0')
  g.put(tr,'Color',tint)
  g.bs('Metallic',.98);g.bs('Base Color',(.86,.91,.97,1))
  fr=g.n('Fresnel','Two interfaces');g.put(fr,'IOR',1.68 if key=='shopglass' else 1.72);g.put(fr,'Normal',n)
  k=g.scale(fr.outputs[0],.847,.089 if key=='shopglass' else .025)
  if key=='shopglass':
   soil=g.noise((11.47,11.47,5.1),4,.691,dist=.371,label='Fine dirt on plate glass')
   k=g.add(k,g.range(soil,.37,.712,-.033,.041))
   g.bs('Roughness',g.range(soil,.32,.702,.014,.131))
  g.put(g.out,0,g.combine(k,tr.outputs[0],g.p.outputs[0],'Reflections of opposite buildings'))
 else:
  if key in ('glass','warmglass'):
   # Wavy glass and the darker room behind it at secondary distances.
   edge=g.noise((.692,.692,.427),3,.53,dist=.144,label='Room shadows')
   linen=g.noise((32.,32.,.336),3,.625,dist=.241,label='Pleats and dirt')
   pattern=g.mul(g.range(edge,.236,.724,.21,1.626),g.scale(linen,.82,.583))
   c=g.product(basic,g.mul(g.rand(.57),pattern))
   g.bs('Base Color',c)
   g.bs('Specular IOR Level',g.range(edge,.215,.727,.062,.426))
   if key=='warmglass':
    g.bs('Emission Color','f6af75')
    g.bs('Emission Strength',g.mul(pattern,.108))
  else:
   g.bs('Base Color',g.product(basic,g.rand(.72)));g.bs('Specular IOR Level',.562)
 return g.finish()
FLAT={'room':'312a25','blackroom':'1b1715','shadowblue':'252831','blindroom':'574c41','muslin':'827768','shade':'645846','canvas':'a39884','void':'09090a','dark':'131312','charcoal':'302d2c','paper':'cdc3a6','linen':'b9ab9b','card':'cfbf9b','sand':'af9275','umbercloth':'553922','red':'ae2621','signwhite':'f0eedb','orange':'dc6b17','skyblue':'3c878f'}
GLOW={'amber':('ffac58',6.),'pearl':('ffe7aa',2.),'warmroom':('ffb274',.48),'linenroom':('ffd8ac',.39),'lamplit':('f6974c',1.03),'curtainlit':('ffb765',.46),'neon':('ffdd9d',3.8),'lantern':('ffaf5f',14),'bulb':('ffbd7c',31.),'downlight':('ffcf99',6.)}
GLOW.update({'lampglow':('ffca82',1.6),'gaslit':('ffe7a4',1.04),'wynd_frost':('ffe8bc',.693),'pendlamp':('ffebbb',.92)})
GLOW.update({'warmroom':('ffb274',.199),'linenroom':('ffd8ac',.14),'lamplit':('ffbd78',.537),'curtainlit':('ffb765',.146)})
FLAT.update({'naval':'124b81','crimson':'631b31'})
def plain(key):
 if key in GLOW:
  basic,amt=GLOW[key];g=Graph('Light  /  '+key.title(),basic,.34)
  g.emit(basic,g.mul(g.rand(.96),amt))
 else:
  if key not in FLAT:print('MISSING SURFACE',key,flush=True)
  basic=FLAT.get(key,'cb007f')
  g=Graph('Misc  /  '+key.title(),basic)
  g.bs('Base Color',g.product(basic,g.rand(.76)))
 return g.finish()
def bronze(key):
 g=Graph('Sculpture  /  '+key,'2f5351',.47,.45)
 macro=g.noise((2.1,2.1,1.5),6,.754,dist=.334,label='Rain-washed bronze')
 speck=g.noise(17.,6,.68,dist=.1,label='Fretted surface')
 flow=g.noise((22.,22.,2.7),4,.725,dist=.071,label='Oxide flow')
 a=g.scale(g.add(g.mul(macro,.85),g.mul(speck,.65)),4.28,-2.616,clamp=True)
 b=g.add(g.mul(a,.76),g.range(flow,.29,.73,0,.246))
 col=g.mix(b,'252924','577f73',label='Copper patina')
 col=g.product(col,g.scale(g.ao(.151),.781,.219),'Sheltered metal')
 if key!='patinated':col=g.product(col,(.53,.47,.41))
 g.bs('Base Color',col)
 g.bs('Metallic',g.range(a,.18,.851,.841,.16));g.bs('Roughness',g.range(flow,.25,.75,.269,.67))
 g.bs('Normal',g.bump(speck,.451,.016,g.bump(g.noise(105.,3,.67),.411,.003)))
 return g.finish()
def make(key):
 if key.startswith('room_'):return __import__('market_finish').sash(key)
 if key=='woodcord':return paint('umber')
 if key.startswith('set_'):return __import__('market_finish').make(key)
 if key.startswith('hall_'):return __import__('municipal_finish').make(key)
 if key.startswith('canvas_'):return __import__('flagwave').make(key)
 if key.startswith('harl_'):return __import__('heritage_finish').harling(key[5:])
 if key in ('honey','ashpit','pinning','smoked','coal','netting'):return __import__('heritage_finish').make(key)
 if key.startswith('terrace_'):return __import__('terrace_finish').make(key)
 if key.startswith('walker_'):return __import__('walkers_finish').make(key)
 if key.startswith('traffic_'):return __import__('traffic_finish').make(key)
 for prefix,module in [('kirk_','kirk_finish'),('station_','station_finish'),('bridge_','bridge_finish'),('garden_','garden_finish'),('clad_','clad_finish'),('fleet_','fleet_finish'),('street_','street_finish'),('pub_','pub_finish')]:
  if key.startswith(prefix):return __import__(module).make(key)
 if key in ('patinated','bronzebase','bronzeletter'):return bronze(key)
 if key in STONE:return quarried(key)
 if key in BLOCKS:return courses(key)
 if key in PAINT:return paint(key)
 if key in GLASS:return glass(key)
 if key in ('tar','setts','flags','earth','ballast','courtyard','roadpaint','tarmac','granitesett','linestone','doubleyellow','stoneflags','patch'):return road(key)
 return plain(key)
def road(key):
 from roadsurface import road as build
 return build(key)
