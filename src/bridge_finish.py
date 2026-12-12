"""Weathering for Waverley Bridge fittings. Specular lobe broadens where paint is abraded.
World coordinates avoid repeating the same chips across linked castings and panels.
"""
from finishes import Graph, rgba
# exposed colour, paint roughness, metallic fraction, amount of loss on convex edges
IRON={
 'pitch':('1e2326',.417,.236,.675),
 'base':('2a2b2b',.437,.212,.775),
 'column':('414448',.381,.345,.71),
 'columnhead':('464747',.334,.319,.61),
 'columnridge':('505154',.412,.342,.715),
 'shade':('747578',.346,.499,.654),
 'inner':('d2cdc2',.379,.268,.258),
 'olive':('413e34',.527,.296,.85),
 'copper':('627269',.548,.486,.993),
 'bolt':('82745c',.351,.557,.893),
 'dingy':('777b79',.439,.527,.954),
 'chrome':('989c9a',.251,.796,.483),
 'white':('dfd8c8',.372,.13,.272),
 'zebra':('e1ddce',.317,.147,.222),
 'charcoal':('202220',.426,.236,.496),
 'under':('292e33',.494,.517,1.129),
 'underlite':('4d5453',.461,.335,.952),
 'underpost':('264337',.432,.231,.802),
 'undertrim':('a69b83',.444,.245,.776),
 'iron':('232725',.471,.449,.81),
 'gardens':('1a302c',.459,.318,.912),
 'lead':('64635c',.473,.549,.785),
 'paint':('e2dac0',.514,.157,.516),
 'darkgreen':('173e35',.456,.253,.511),
 'blue':('122839',.401,.222,.247),
 'edge':('30363a',.367,.376,.719),
 'gum':('282522',.604,.051,.741),
 'cobalt':('133c60',.395,.172,.328),
 'grit':('794730',.512,.213,.673),
 'maroon':('682d28',.447,.187,.713),
 'bin':('24232a',.416,.183,.567),
 'fleetblue':('1e3870',.298,.232,.271),
 'cycle':('222824',.342,.213,.468),
 'aluminium':('abb1b1',.372,.647,.396),
 'poppy':('912626',.393,.203,.623),
 'claret':('71191c',.457,.231,.761),
 'plaque':('252e45',.378,.246,.678),
 'cream':('dbd7bf',.351,.172,.408)
}
LIGHT={
 'opal':('a29f93','fff4e2',.107,.231),
 'lamp':('e5d8ab','fee5ad',1.439,.352),
 'amber':('e99323','ff7805',2.03,.292),
 'yellow':('e9a128','ff8207',1.49,.346),
 'island':('d2c391','ffcc78',.353,.367),
 'underlight':('d3cab3','ffdca6',1.22,.401),
 'menu':('faf1d7','fff3d8',.401,.437),
 'flyer':('68b9bb','68dadd',.216,.366),
 'redlight':('a90909','ff0501',2.02,.235),
 'go':('155a41','03ff98',1.911,.247),
 'trafficwhite':('c9c5b3','fff1e0',3.704,.253),
 'wait':('aa6318','ffb424',2.598,.261)
}
def cast(key):
 color,rough,metal,wear=IRON[key]
 g=Graph('Waverley  /  '+key.title()+' · painted metal',color,rough,metal)
 coord=g.geo()
 rain=g.noise((8.4,8.4,1.37),5,.731,coord,.781,'Rain and runnels')
 masonry=g.noise(.92,5,.684,coord,.324,'Shelter')
 speck=g.noise(103.,3,.626,coord,.17,'Iron sand')
 bumps=g.noise(27.,6,.695,coord,.417,'Old paint')
 pits=g.noise(249.,2,.644,coord,.523,'Micro chips')
 geo=g.n('NewGeometry','Exposed edges')
 edges=g.range(geo.outputs['Pointiness'],.539,.711,.0,.653)
 threshold=g.add(g.scale(bumps,.728,.0),g.mul(speck,.291))
 threshold=g.add(threshold,g.mul(edges,.153 if key in ('bin','chrome','white','edge','pitch') else .26))
 threshold=g.add(threshold,g.mul(g.attr('Patina'),.121))
 raw=g.range(threshold,.709,.746,0,wear*.763)
 metalwear=g.range(threshold,.74,.807)
 dirt=g.add(g.scale(rain,.48,.0),g.mul(masonry,.46))
 body=g.product(color,g.range(dirt,.192,.698,.617,1.174),'Exposed broad areas')
 body=g.product(body,g.range(speck,.269,.743,.758,1.197),'Cast texture')
 body=g.product(body,g.rand(.72),'Local casting')
 exposed=g.mix(g.range(rain,.39,.61),'4c3529','754934',label='Orange oxides')
 exposed=g.mix(metalwear,exposed,'938776',label='Bare metal')
 body=g.mix(raw,body,exposed,label='Minute losses')
 dark=g.scale(g.ao(.096),.593,.407)
 g.bs('Base Color',g.product(body,dark,'Contact shadow'))
 g.bs('Roughness',g.add(g.range(rain,.277,.684,rough+.083,rough-.095),g.mul(raw,.094)))
 g.bs('Metallic',g.mix(raw,metal,.44))
 roughness=g.bump(bumps,.143,.0054)
 n=g.bump(speck,.137,.0034,roughness)
 n=g.bump(raw,.318,.00218,n,'Paint edge',True)
 g.bs('Normal',g.bump(pits,.104,.00108,n))
 g.bs('Coat Weight',g.range(dirt,.25,.68,.146,.386))
 g.bs('Coat Roughness',g.range(rain,.242,.731,.287,.118))
 return g.finish()
def lit(key):
 color,glow,power,rough=LIGHT[key]
 g=Graph('Waverley  /  '+key.title()+' · lens',color,rough,.068)
 grime=g.noise((28.,28.,8.),5,.66,g.geo(),.215,'Rain on glass')
 g.bs('Coat Weight',.841);g.bs('Coat Roughness',.129)
 g.bs('Normal',g.bump(grime,.17,.002))
 g.emit(glow,g.mul(g.range(grime,.42,.68,1.117,.931),power))
 return g.finish()
def panel():
 g=Graph('Waverley  /  Buff cladding · streaked parapet','c2bba9',.54,.018)
 v=g.geo();age=g.attr('Patina')
 weather=g.noise((2.3,2.77,1.31),5,.677,v,.342,'Large areas of repainted cream')
 runs=g.noise((26.171,22.679,2.13),5,.701,v,.62,'Vertical drainage')
 traces=g.noise((84.4,88.9,5.31),4,.674,v,.371,'Fine rivulets')
 flecks=g.noise(76.,4,.691,v,.21,'Small chips')
 scale=g.noise(217.,3,.669,v,.184,'Coarse fillers')
 tone=g.noise((.62,.51,.964),6,.644,v,.214,'Sheltered ochre or chalked topcoat')
 ao=g.ao(.187)
 shade=g.scale(ao,.673,.327)
 field=g.range(weather,.291,.719,.677,1.176)
 ivory=g.mix(g.range(tone,.276,.631),'a39880','d3cdbf',label='Aged glass-fibre casing')
 col=g.product(ivory,g.product(field,g.rand(.721)))
 col=g.product(col,g.range(runs,.312,.694,.614,1.173),strength=.813)
 col=g.product(col,g.range(traces,.339,.71,.797,1.098))
 # Each panel has an actual measured sill height. Deposits collect beside
 # the posts and under the overhanging ledges instead of straight world Z.
 coord=g.n('SeparateXYZ','Bay count and deck datum')
 g.put(coord,0,g.coords('UV'))
 panel,height=coord.outputs[0],coord.outputs[1]
 has_uv=g.range(height,.18,.51)
 heel=g.add(height,g.scale(weather,.39,-.195))
 heel=g.add(heel,g.scale(runs,.31,-.155))
 heel=g.add(heel,g.scale(flecks,.115,-.057))
 foot=g.mul(has_uv,g.range(heel,.994,1.294,1.,0.,'Splash zone'))
 joint=g.op('PINGPONG',panel,.5,label='Nearest post')
 damp=g.mul(has_uv,g.range(joint,.052,.156,.529,.0))
 def below(z,d):
  setback=g.add(height,-1.-z)
  return g.mul(g.range(setback,-d,-.007),g.range(setback,-.007,.018,1.,0.))
 ledge=g.add(below(1.298,.134),below(.436,.091))
 bars=g.add(below(.164,.065),below(1.102,.079))
 drain=g.add(g.mul(runs,.58),g.mul(traces,.42))
 stain=g.range(drain,.418,.657,.048,.985)
 strength=g.add(g.mul(foot,.852),g.mul(ledge,.563))
 strength=g.add(strength,g.mul(bars,.433))
 strength=g.add(strength,damp)
 strength=g.add(strength,g.range(age,.184,.352,.018,.134))
 strength=g.mul(strength,stain,'Limescale and rain residue')
 soot=g.mix(g.range(weather,.393,.678),'4e493d','807059')
 algae=g.mix(g.range(flecks,.342,.604),'504b32','4f5744')
 soot=g.mix(g.mul(foot,.521),soot,algae)
 col=g.mix(strength,col,soot,label='Dust trapped in mouldings')
 dirt=g.add(g.mul(flecks,.53),g.mul(runs,.33))
 dirt=g.add(dirt,g.mul(age,.214))
 dirt=g.add(dirt,g.mul(strength,.149))
 chips=g.range(dirt,.625,.73)
 col=g.mix(chips,col,'504535',label='Chipped finish')
 col=g.product(col,shade,'Soft shade')
 g.bs('Base Color',col)
 g.bs('Roughness',g.range(runs,.29,.718,.67,.37))
 iron=g.bump(flecks,.197,.0027)
 iron=g.bump(scale,.176,.0017,iron)
 g.bs('Normal',g.bump(chips,.332,.0039,iron,'Detached flakes',True))
 moisture=g.add(g.range(runs,.307,.711,.37,.18),g.mul(strength,.183))
 g.bs('Coat Weight',moisture);g.bs('Coat IOR',1.333)
 g.bs('Coat Roughness',g.range(traces,.26,.73,.367,.197))
 return g.finish()
SIGNS={
 'railred':('c22023',.09),'railwhite':('ebe9e0',.182),'railblue':('133044',.062),
 'railaqua':('2596af',.134),'railyellow':('fed86b',.136),'railink':('121918',0),
 'signwhite':('e1e1dc',.134),'red':('b62127',.134),'signblue':('125689',.081),
 'bus':('203842',.064),'airlink':('45a4ad',.09),'airblue':('21527c',.078),
 'patchwhite':('f6f5ed',.041),'patchgrey':('bfbdb4',.0),'gold':('ddb855',.116),
 'signblack':('111519',0),'signyellow':('f2bd3c',.142),
 'sky':('539acf',.047),'rose':('d7565b',.058),'ochre':('e89129',.057),
 'grass':('84a45d',.052),'cherry':('b81f2a',.051),
 'darkred':('300d0d',0.),'darkgreenlens':('0c2926',0.),'darkamber':('322214',0.)
}
def printed(key):
 color,light=SIGNS[key]
 g=Graph('Waverley  /  '+key.title()+' · enamelled graphics',color,.364,.159)
 v=g.geo()
 traces=g.noise((27.,29.,5.1),6,.724,v,.341,'Rain on vitreous enamel')
 dust=g.noise(163.,3,.673,v,.324,'Vitreous grain')
 face=g.product(color,g.range(traces,.271,.754,.829,1.167))
 g.bs('Base Color',g.product(face,g.range(dust,.326,.746,.842,1.181)))
 g.bs('Roughness',g.range(traces,.269,.746,.417,.26))
 g.bs('Coat Weight',.277)
 g.bs('Coat Roughness',g.range(traces,.362,.721,.279,.139))
 g.bs('Normal',g.bump(dust,.161,.00079))
 if light:g.emit(color,g.mul(g.rand(.684),light))
 return g.finish()
def granitic(key):
 # Light, sawn granite inserts between the two taxi ranks.
 # Micro-aggregate and water occupy different roughness and normal scales.
 base={'apron':'574c42','sill':'605a54','channel':'413b35','cone':'4a4440','joint':'34302d','drip':'433e39'}[key]
 cone=key=='cone';bed=key=='joint';edging=key in ('sill','channel','drip')
 g=Graph('Waverley  /  '+key.title()+' · wet granite',base,.58,.017,1.48)
 v=g.geo()
 blocks=g.noise((3.75,2.99,6.92),5,.779,v,.438,'Quarried granite')
 spots=g.noise(161.,4,.757,v,.187,'Hornblende')
 fine=g.noise(384.,3,.666,v,.319,'Mica')
 drag=g.noise((3.61,.448,1.86),6,.654,v,.172,'Wear in traffic')
 damp=g.noise(.613,6,.704,v,.219,'Drainage')
 big=g.noise((1.173,1.874,.576),5,.749,v,.261,'Sheltered deposits')
 runs=g.noise((21.67,25.43,3.786),4,.693,v,.342,'Traffic spray')
 col=g.product(base,g.rand(.65))
 col=g.product(col,g.range(blocks,.294,.731,.752,1.31))
 col=g.product(col,g.range(drag,.225,.777,.76,1.194))
 col=g.product(col,g.range(spots,.379,.679,.286,1.714),'Mineral colour')
 col=g.product(col,g.range(fine,.259,.753,.417,1.736))
 dampness=g.add(g.scale(damp,.633,0),g.scale(big,.251,0))
 dampness=g.add(dampness,g.mul(drag,.116))
 if key=='apron':
  # The roadway crown and four tyre channels do not run parallel to XY, and
  # remnants of winter salt are still visible near the edge course.
  separate=g.n('SeparateXYZ','Wheel paths in local survey coordinates')
  g.put(separate,'Vector',v)
  along=separate.outputs[1];across=separate.outputs[0]
  centre=g.scale(along,-.0082,1.179)
  centre=g.add(centre,g.scale(drag,.353,-.179))
  wheel=g.op('ABSOLUTE',g.add(across,g.mul(centre,-1.)))
  track=g.op('ABSOLUTE',g.add(g.op('ABSOLUTE',g.add(wheel,-1.746)),-.794))
  rut=g.range(track,.16,.44,1.,0.)
  scuff=g.noise((14.,.736,1.283),5,.646,v,.288,'Tread and silt')
  col=g.product(col,g.scale(rut,-.398,1.041),'Salt and rubber')
  col=g.product(col,g.range(scuff,.282,.666,.764,1.189))
  dampness=g.add(dampness,g.scale(rut,.037,-.021))
  dampness=g.add(dampness,g.scale(scuff,.071,-.034))
 wet=g.range(dampness,.412,.587,.052,.972)
 flood=g.range(dampness,.528,.563,.009,.966)
 if cone:
  col=g.product(col,g.scale(g.ao(.178),.592,.408))
  age=g.add(g.scale(runs,.774,.0),g.scale(big,.324,.0))
  col=g.product(col,g.range(age,.338,.705,.695,1.186),'Moisture')
  col=g.product(col,g.scale(g.attr('Patina'),-.63,1.))
 if edging:col=g.product(col,g.scale(g.attr('Patina'),-.42,1.))
 col=g.product(col,g.scale(wet,-.463,1.041))
 g.bs('Base Color',col)
 g.bs('Roughness',g.mix(wet,.857,g.range(runs,.256,.677,.513,.366)))
 g.bs('Specular IOR Level',.127 if not cone else .122)
 g.bs('Specular Tint','e6cbb2' if not cone else 'dbd2c9')
 n=g.bump(blocks,.278,.0075)
 n=g.bump(spots,.494,.00293,n)
 g.bs('Normal',g.bump(fine,.267,.00072,n))
 g.bs('Coat Weight',g.scale(wet,.319 if cone else .729,.016))
 g.bs('Coat Tint','f3d9c5' if not cone else 'dfd6c7')
 g.bs('Coat IOR',1.333)
 g.bs('Coat Roughness',g.mix(flood,g.range(wet,.18,.884,.49,.179),.041 if not cone else .218))
 wave=g.noise((8.57,5.365,7.31),4,.743,v,.238,'Surface tension')
 quiver=g.bump(wave,.082,.0075)
 reflection=g.bump(fine,.123,.00074,g.bump(spots,.157,.00213,quiver))
 g.bs('Coat Normal',g.mix(flood,reflection,quiver))
 return g.finish()
def thermoplastic(key):
 color='c7ad50' if key=='stripe' else 'dad4c8'
 g=Graph('Waverley  /  '+('Ochre' if key=='stripe'else 'White')+' · worn road lettering',color,.582,.029,1.48)
 v=g.geo()
 film=g.noise((.883,.563,1.386),6,.721,v,.181,'Old repairs')
 erosion=g.noise((7.617,6.434,4.32),5,.742,v,.376,'Traffic wear')
 aggregate=g.noise(86.,4,.676,v,.257,'Loose paint')
 white=g.noise(290.,3,.689,v,.173,'Retroreflective beads')
 fade=g.add(g.scale(film,.359,.0),g.scale(erosion,.372,.0))
 fade=g.add(fade,g.scale(aggregate,.249,.0))
 fade=g.add(fade,g.scale(g.attr('Patina'),.156,.0))
 dry=g.range(film,.284,.628,.131,.844)
 body=g.product(color,g.rand(.761))
 body=g.product(body,g.range(film,.37,.684,.542,1.119))
 body=g.product(body,g.range(aggregate,.278,.711,.493,1.489))
 g.bs('Base Color',body)
 g.bs('Roughness',g.range(dry,.207,.799,.294,.617))
 g.bs('Coat Weight',g.scale(dry,-.647,.889))
 g.bs('Coat IOR',1.334)
 g.bs('Coat Roughness',g.range(dry,.16,.879,.092,.388))
 n=g.bump(white,.382,.00094)
 n=g.bump(aggregate,.373,.00324,n)
 g.bs('Normal',g.bump(erosion,.194,.004,n))
 g.bs('Coat Normal',g.bump(aggregate,.156,.00119))
 # Small scattered losses show the physical asphalt in the gaps.
 tr=g.n('BsdfTransparent','Worn through to tarmac')
 opaque=g.range(fade,.569,.637,.927,.009)
 g.put(g.out,0,g.combine(opaque,tr.outputs[0],g.p.outputs[0],'Abraded waterborne paint'))
 return g.finish()
def rubber():
 g=Graph('Waverley  /  Rubber · tread and grips','1d1d1e',.681,.016)
 v=g.geo()
 flex=g.noise(13.,5,.673,v,.282,'Weathered rubber')
 dust=g.noise((85.,88.,67.),4,.716,v,.381,'Grime')
 pits=g.noise(407.,2,.676,v,.187,'Moulded grain')
 col=g.mix(g.range(dust,.521,.769),'1a191a','3b352e')
 g.bs('Base Color',g.product(col,g.range(flex,.281,.691,.663,1.323)))
 g.bs('Roughness',g.range(flex,.349,.587,.638,.396))
 g.bs('Normal',g.bump(pits,.357,.00172,g.bump(dust,.287,.00193)))
 g.bs('Coat Weight',g.range(flex,.292,.652,.116,.482))
 g.bs('Coat Roughness',.237)
 return g.finish()
def slats():
 g=Graph('Waverley  /  Oiled slats · weather checked','623a23',.52)
 p=g.geo()
 grain=g.noise((172.,5.94,174.),5,.736,p,.436,'Raising along the fibres')
 grain2=g.noise((45.,2.77,57.),5,.651,p,.32,'Moisture')
 scratches=g.noise((282.,47.,291.),3,.682,p,.183,'Abrasion')
 pooled=g.noise((3.39,1.347,2.517),7,.748,p,.618,'Worn areas')
 col=g.mix(g.range(grain,.21,.697),'331e16','865535')
 col=g.product(col,g.range(grain2,.298,.743,.528,1.594))
 col=g.product(col,g.rand(.714))
 scuff=g.range(g.add(g.mul(scratches,.477),g.mul(pooled,.533)),.598,.711)
 col=g.mix(scuff,col,'92785b')
 g.bs('Base Color',g.product(col,g.range(pooled,.27,.646,.784,1.181)))
 g.bs('Roughness',g.range(pooled,.347,.736,.333,.689))
 g.bs('Normal',g.bump(grain,.294,.00181,g.bump(scuff,.336,.0024)))
 g.bs('Coat Weight',g.range(pooled,.317,.694,.583,.159));g.bs('Coat Roughness',.247)
 return g.finish()
def leaf():
 g=Graph('Waverley  /  Wet leaves · autumn litter','544328',.517)
 p=g.geo()
 tone=g.rand(.026);age=g.attr('Patina')
 freckle=g.noise(271.,4,.739,p,.437,'Brown spot')
 veins=g.noise(104.,4,.655,p,.496,'Vascular tissue')
 hue=g.mix(g.range(tone,.081,.711),'42311b','804520')
 hue=g.mix(g.range(tone,.657,.979),hue,'a9822d')
 hue=g.mix(g.range(age,.625,.976),hue,'525231')
 hue=g.product(hue,g.range(freckle,.299,.638,.427,1.369))
 hue=g.product(hue,g.range(veins,.28,.68,.572,1.42))
 g.bs('Base Color',hue)
 g.bs('Roughness',g.range(freckle,.283,.723,.541,.274))
 g.bs('Normal',g.bump(freckle,.271,.00169,g.bump(veins,.257,.00121)))
 g.bs('Coat Weight',g.range(age,.167,.787,.297,.733));g.bs('Coat Roughness',.207)
 return g.finish()
def make(key):
 key=key.removeprefix('bridge_')
 if key in IRON:return cast(key)
 if key=='tread':return rubber()
 if key=='leaf':return leaf()
 if key=='slats':return slats()
 if key=='panel':return panel()
 if key in LIGHT:return lit(key)
 if key in SIGNS:return printed(key)
 if key in ('apron','sill','channel','cone','joint','drip'):return granitic(key)
 if key in ('mark','stripe'):return thermoplastic(key)
 raise ValueError('Unrecognised Waverley finish '+key)
