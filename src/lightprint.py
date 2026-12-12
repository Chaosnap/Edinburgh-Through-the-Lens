"""A late winter clearing after rain. Real sky, cold silver in retained shadows,
a broad break over the sandstone. The Mist pass is sampled, unlike non-AA depth.
"""
import bpy
from math import *
import mathutils
from pathlib import Path
# compass of HDRI, scale, visible sky, exposure, sun from, elevation, strength,
# subtended diameter, colour, fog depth multiplier, skylight balance
weathers={
 'White': (132,.847,1.65,.674,230,24,.0,28,(1,.896,.768),.061,(1.127,1.01,.944)),
 'Haar': (110,.749,.754,.768,232,28,.536,24,(1,.849,.679),.135,(.974,1.01,1.032)),
 'Tea': (198,.614,.684,.751,207,24,1.214,16,(1,.761,.512),.176,(.949,1.009,1.05)),
 'Silver': (83,.782,.538,.754,291,31,1.048,21,(1,.872,.736),.116,(1.024,1.008,.997))
}
weathers.update({
 'Calton': (215,.696,.409,.704,228,26,.541,20,(1,.81,.621),.067,(1.081,1.019,.991)),
 'Firth': (215,.695,.404,.658,229,26,.574,20,(1,.795,.583),.057,(1.091,1.007,.956)),
 'Bracken': (216,.674,.46,.643,225,26,.481,23,(1,.769,.551),.062,(1.056,1.005,1.012)),
 'Ash': (189,.706,.315,.674,225,26,.746,22,(1,.791,.570),.064,(1.097,1.018,.933)),
 'Lead': (184,.691,.314,.69,233,22,.948,21,(1,.789,.615),.088,(1.026,1.012,1.099)),
 'Forth': (235,.657,.346,.765,229,27,1.077,19,(1,.867,.726),.097,(1.,1.003,1.118)),
 'Gilt': (211,.737,.415,.739,236,29,.993,17,(1,.765,.583),.102,(1.054,1.025,1.021)),
 'Loch': (133,.66,.343,.678,199,21,1.102,21,(1,.805,.669),.084,(1.055,1.004,1.019))
})
clouds={
 'Calton':('citrus_orchard_road',1.334,1.497,(.899,1.,1.11),.89),
 'Firth':('citrus_orchard_road',1.32,1.436,(.913,1.,1.102),.904),
 'Bracken':('overcast_soil',1.28,1.62,(.93,1.,1.116),.924),
 'Ash':('citrus_orchard_road',1.218,1.213,(.957,1.,1.04),.73),
 'Lead':('overcast_soil',1.42,1.38,(.904,.997,1.146),.92),
 'Forth':('overcast_soil',1.23,1.634,(.89,.997,1.169),.976),
 'Gilt':('citrus_orchard_road',1.30,1.013,(1.014,.998,.992),.799),
 'Loch':('farm_field',1.06,1.016,(.95,.998,1.024),.74)
}
def add(tree,id,location,label=''):
 a=tree.nodes.new(id);a.location=location;a.label=label
 return a
def wet(sc,tree,src,dst):
 v=sc.view_layers[0];v.use_pass_mist=True;v.update_render_passes()
 mist=sc.world.mist_settings
 mist.start=9.3;mist.depth=474.;mist.falloff='LINEAR'
 wire=tree.links.new
 fac=add(tree,'ShaderNodeMath',(-459,399),'Silver air   ·   9–483 m')
 fac.operation='MULTIPLY';fac.inputs[1].default_value=.096
 wire(src.outputs['Mist'],fac.inputs[0])
 m=add(tree,'ShaderNodeMix',(-201,218),'Aerosol scatter')
 m.data_type='RGBA';m.blend_type='MIX'
 wire(fac.outputs[0],m.inputs[0]);wire(src.outputs['Image'],m.inputs[6]);m.inputs[7].default_value=(.061,.071,.087,1)
 a=add(tree,'CompositorNodeColorBalance',(34,236),'Cool daylight / warm practicals')
 wire(m.outputs[2],a.inputs[0])
 a.inputs[4].default_value=(1.002,1.006,1.012,1)
 a.inputs[6].default_value=(1.012,1.003,1.012,1)
 a.inputs[8].default_value=(1.,1.,.984,1)
 g=add(tree,'CompositorNodeGlare',(375,242),'Diffusion   /   tungsten & brass')
 wire(a.outputs[0],g.inputs['Image'])
 for name,value in {'Type':'Bloom','Quality':'Medium','Threshold':1.348,'Smoothness':.57,'Strength':.152,'Size':.559,'Saturation':.922}.items():g.inputs[name].default_value=value
 wire(g.outputs['Image'],dst.inputs[0])
 sun=bpy.data.lights.new('Solstice   ·   clearing over the Forth','SUN')
 ob=bpy.data.objects.new('Break in the cloud',sun);sc.collection.objects.link(ob);ob.location=(0,107,173)
 world=sc.world.node_tree
 get=lambda s:next(n for n in world.nodes if n.label.startswith(s))
 orient=get('Sun behind');t=get('North Sea');bg=get('Soft ambient');sky=get('Visible overcast')
 # Compress direct view of the cirrus without darkening reflections.
 env=get('Kloofendal')
 op=add(world,'ShaderNodeGamma',(-315,-352),'Low stratus   /   silver lining')
 world.links.new(env.outputs[0],op.inputs[0]);op.inputs[1].default_value=1.388
 cast=add(world,'ShaderNodeMixRGB',(-106,-415),'Rain light')
 cast.blend_type='MULTIPLY';cast.inputs[0].default_value=1
 world.links.new(op.outputs[0],cast.inputs[1]);cast.inputs[2].default_value=(1.009,1.001,1.044,1)
 sky.location=(129,-222)
 world.links.new(cast.outputs[0],sky.inputs[0])
 hue=add(world,'ShaderNodeHueSaturation',(-489,-336),'Cloud shadows')
 world.links.new(env.outputs[0],hue.inputs['Color'])
 world.links.new(hue.outputs[0],op.inputs[0])
 initial=env.image
 veil=add(world,'ShaderNodeTexEnvironment',(-632,-619),'Ocean front • Overcast Soil   /   Poly Haven')
 rotate=add(world,'ShaderNodeMapping',(-856,-527),'Cloud front')
 world.links.new(orient.outputs[0],rotate.inputs[0])
 world.links.new(rotate.outputs[0],veil.inputs[0])
 low=add(world,'ShaderNodeMixRGB',(-374,-155),'Cumulus below the sun')
 low.inputs[0].default_value=0.
 world.links.new(env.outputs[0],low.inputs[1]);world.links.new(veil.outputs[0],low.inputs[2])
 world.links.new(low.outputs[0],hue.inputs['Color'])
 world.links.new(low.outputs[0],t.inputs[1])
 def change(k):
  if k in clouds:
   name,scale,power,light,sat=clouds[k]
   srcp=Path(__file__).resolve().parents[1]/'materials/sky'
   p=next((x for res in [8,4,2,1]if (x:=srcp/(name+'_puresky_'+str(res)+'k.hdr')).exists()))
   env.image=bpy.data.images.load(str(p),check_existing=True)
   env.label=name.replace('_',' ').title()+'   /   Poly Haven'
   orient.inputs['Scale'].default_value[2]=scale
   op.inputs[1].default_value=power
   cast.inputs[2].default_value=(*light,1)
   hue.inputs['Saturation'].default_value=sat
   g.inputs['Strength'].default_value=.092
   low.inputs[0].default_value={'Firth':.479,'Ash':.264,'Calton':.634}.get(k,.0)
   if k in ['Firth','Ash','Calton']:
    veil.image=bpy.data.images.load(str(next(x for res in [8,4] if(x:=srcp/('overcast_soil_puresky_'+str(res)+'k.hdr')).exists())),check_existing=True)
    rotate.inputs['Rotation'].default_value[2]=radians({'Firth':-16,'Ash':16,'Calton':-9.5}[k])
   elif not veil.image:veil.image=env.image
   if k in ('Firth','Ash','Bracken','Calton'):
    m.inputs[7].default_value=(.053,.057,.064,1)
    g.inputs['Threshold'].default_value=1.516
    a_bal=next(o for o in tree.nodes if o.label.startswith('Cool daylight'))
    a_bal.inputs[4].default_value=(1.001,1.003,1.007,1)
    a_bal.inputs[6].default_value=(1.014,1.004,1.004,1)
    a_bal.inputs[8].default_value=(1.011,1.,.971,1)
  else:env.image=initial
  rotation,gain,visible,exposure,angle,height,energy,diam,color,balance,tint=weathers[k]
  a=radians(angle);e=radians(height)
  src=mathutils.Vector((cos(a)*cos(e),sin(a)*cos(e),sin(e)))
  ob.rotation_euler=(-src).to_track_quat('-Z','Y').to_euler()
  sun.energy=energy;sun.angle=radians(diam);sun.color=color
  fac.inputs[1].default_value=balance
  orient.inputs['Rotation'].default_value[2]=radians(rotation)
  t.inputs[2].default_value=(*tint,1.)
  bg.inputs[1].default_value=gain
  sky.inputs[1].default_value=visible
  sc.view_settings.exposure=exposure
  return dict(sky=sky,sun=sun,fog=fac,bloom=g,color=next(o for o in tree.nodes if o.label.startswith('Cool daylight')),orient=orient,clouds=low)
 return change
def stock(sc):
 sc.view_settings.look='AgX - High Contrast'
 sc.render.compositor_device='CPU'
 tree=bpy.data.node_groups.new('North light   /   evening rain','CompositorNodeTree')
 sc.compositing_node_group=tree
 tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
 src=add(tree,'CompositorNodeRLayers',(-750,140));dst=add(tree,'NodeGroupOutput',(850,175))
 return wet(sc,tree,src,dst)
