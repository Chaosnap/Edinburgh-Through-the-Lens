"""Vehicle finishes. All textures are in local metres so they travel with the car.
A separate clear coat for rain, aged plastics and low-absorption glazing.
"""
from finishes import Graph
PAINT={'currant':('a71222',.387),'onyx':('13161a',.421),'bordeaux':('46242b',.579),
       'silver':('a0a4a3',.612),'porcelain':('dddcd4',.242),'aqua':('31bec6',.304),
       'saffron':('f37706',.124),'tourblue':('173757',.314),'airgrey':('80888d',.434),
       'strip':('cacac5',.312),'goldline':('d3ad61',.365)}
BASICS={'chrome':('b9babc',.154,.894),'ally':('92999b',.261,.771),
 'steel':('686e70',.317,.661),'black':('202126',.372,.218),'trim':('282b2d',.346,.192),
 'seal':('141618',.506,.051),'liner':('121215',.649,.041),'tyre':('222222',.553,.094),
 'ink':('0e1012',.338,.112),'cloth':('494345',.782,.011),'leather':('242327',.571,.009),
 'bluecloth':('273847',.673,.014),'fibre':('9e9ea1',.511,.083),
 'rail':('dcc550',.363,.26),'step':('475154',.651,.12),'brick':('703734',.519,.119),
 'copper':('4d3733',.362,.417),
 'roofglass':('24303a',.183,.527),'flagred':('b32123',.268,.056),'flaggreen':('226141',.275,.079)}
LIT={'dipped':('dbd5bc','ffeac5',2.184),'hot':('fff8df','fff4db',6.717),
 'brake':('dc4522','ff2c08',7.271),'redlamp':('c61916','ff0601',2.447),'tail':('790c0e','d41b12',.234),
 'darkred':('621212','680808',.12),'indicator':('d7781b','ffa834',.131),
 'reflector':('bfc2c0','fff4e5',.173),'led':('d3cfc3','f7f5ee',.862),
 'route':('d2983d','ffc35e',.948),'white':('e0e0dc','eeeade',.116),
 'yellow':('f1be39','ffd246',.237),'taxi':('dfaf48','ffbc43',.493),
 'fare':('2d5658','65dbb5',.307),'striplight':('b0a490','ffe6b5',.562)}
def attribute(g,key):
 a=g.n('Attribute',key)
 a.attribute_type='OBJECT';a.attribute_name=key
 return a.outputs['Fac']
def stream(g):
 # Mesh-local metres and a shared variation offset for every mesh on this rig.
 return g.vector('ADD',g.coords(),attribute(g,'Road mist'),'Vehicle variation')
def beadfield(g,coord,scale):
 n=g.n('TexVoronoi','Uneven water beads')
 n.voronoi_dimensions='3D';n.feature='F1'
 g.put(n,'Vector',coord);g.put(n,'Scale',scale);g.put(n,'Randomness',.963)
 d=n.outputs['Distance']
 # Only a thin slice of the 3D distribution touches the surface. Integrating
 # a rounded cap into the coat leaves the underlying paint undisturbed.
 return g.op('SQRT',g.range(d,.035,.235,1.,0.,'Surface tension'))
def paint(key):
 base,metal=PAINT[key]
 g=Graph('Traffic  /  '+key.title()+' · wet lacquer',base,.274,metal)
 g.m['FleetFinish']=key
 v=stream(g);sz=g.n('SeparateXYZ','Height above the road');g.put(sz,'Vector',g.coords())
 dust=g.noise((5.86,7.31,11.72),5,.753,v,.183,'Salt and brake dust')
 drip=g.noise((48.119,44.733,6.31),4,.677,v,.463,'Runnels')
 shower=g.noise(181.,2,.634,v,.296,'Residual rain')
 metallic=g.noise(547.,2,.562,v,.376,'Metal flakes')
 grime=g.range(sz.outputs[2],.177,1.099,.817,.006,'Road splash')
 scum=g.range(dust,.366,.771,.042,.412)
 y=sz.outputs[1]
 behind=g.op('ABSOLUTE',y)
 ahead=g.op('ABSOLUTE',g.op('SUBTRACT',y,attribute(g,'Axle span')))
 wheel=g.range(g.op('MINIMUM',behind,ahead),.189,1.38,.164,.0,'Wheel spray')
 flecks=g.range(shower,.593,.696,0.,.337,'Salt speckles')
 dirt=g.mul(grime,g.add(scum,g.mul(wheel,g.add(.32,flecks))))
 col=g.product(base,g.range(drip,.241,.761,.906,1.073))
 col=g.product(col,g.range(metallic,.209,.77,.811,1.179))
 col=g.mix(dirt,col,'574e43')
 g.bs('Base Color',g.product(col,g.rand(.965 if key in ('saffron','aqua')else .852)))
 g.bs('Roughness',g.add(g.range(shower,.214,.716,.216,.317),g.mul(dirt,.267)))
 g.bs('Metallic',g.mix(dirt,metal,.119))
 g.bs('Coat IOR',1.469)
 if key=='saffron':
  # Wrap vinyl has a softer and less reflective binder than the bare paint.
  g.bs('Specular IOR Level',.227)
  g.bs('Roughness',g.range(shower,.21,.69,.32,.434))
  g.bs('Coat Weight',g.range(dirt,.011,.39,.291,.196))
 else:g.bs('Coat Weight',g.range(dirt,.011,.39,.791,.334))
 bead=beadfield(g,v,86.2)
 g.bs('Coat Roughness',g.add(g.range(drip,.323,.716,.067,.163),g.mul(dirt,.162)))
 g.bs('Coat Normal',g.bump(bead,.257,.000729,g.bump(drip,.055,.00142)))
 g.bs('Normal',g.bump(metallic,.053,.000691))
 return g.finish()
def simple(key):
 color,rough,metal=BASICS[key]
 cloth=key in ('cloth','leather','bluecloth')
 g=Graph('Traffic  /  '+key.title(),color,rough,metal)
 v=g.coords()
 rain=g.noise((26.,23.6,9.4),4,.74,v,.353,'Exposed edges')
 weave=g.noise(251.1 if cloth else 118.42,3,.73,v,.286,'Grain')
 col=g.product(color,g.range(weave,.296,.677,.73,1.326))
 col=g.product(col,g.range(rain,.273,.673,.711,1.157))
 if key=='tyre':
  dust=g.noise(27.,5,.687,v,.184,'Sidewall')
  col=g.mix(g.range(dust,.427,.688,.0,.38),col,'48413c')
 g.bs('Base Color',g.product(col,g.rand(.641)))
 g.bs('Roughness',g.range(rain,.219,.723,rough+.099,rough-.137))
 g.bs('Normal',g.bump(weave,.221 if cloth else .153,.00174))
 if cloth:
  g.bs('Sheen Weight',.157);g.bs('Sheen Roughness',.698)
 elif key!='liner':
  g.bs('Coat Weight',g.range(rain,.25,.732,.119,.284));g.bs('Coat Roughness',.203)
 return g.finish()
def lamp(key):
 base,glow,power=LIT[key]
 g=Graph('Traffic  /  '+key.title()+' · optical',base,.279,.26)
 v=g.coords();w=g.noise((141.,131.6,12.2),4,.641,v,.173,'Lens fluting')
 small=g.noise(213.,2,.636,v,.401,'Wet cover')
 n=g.bump(w,.186,.0018)
 lit=g.range(w,.268,.718,.701,1.27)
 if key in ('redlamp','brake','darkred','reflector','indicator','tail'):
  coord=g.n('SeparateXYZ','Moulded reflector coordinates')
  g.put(coord,0,v)
  x,y,z=coord.outputs[0],coord.outputs[1],coord.outputs[2]
  ribs=g.op('PINGPONG',g.add(g.mul(x,159.4),g.mul(y,153.1)),1.)
  grooves=g.op('PINGPONG',g.mul(z,245.2),1.)
  prisms=g.mul(ribs,grooves,'Prism facets')
  n=g.bump(prisms,.286,.0023,n)
  lit=g.mul(lit,g.scale(prisms,1.43,.572))
  base=g.product(base,g.scale(grooves,.617,.63))
 g.bs('Normal',g.bump(small,.117,.00087,n))
 g.bs('Base Color',g.product(base,g.range(w,.222,.748,.674,1.313)))
 g.bs('Coat Weight',.541);g.bs('Coat Roughness',.136)
 g.emit(glow,g.mul(power,lit))
 return g.finish()
def window(key):
 g=Graph('Traffic  /  '+key.title()+' · laminated glazing','475860',.077,.956)
 v=stream(g);w=g.noise(2.73,4,.653,v,.127,'Glass irregularity')
 drops=beadfield(g,v,112.7)
 mist=g.noise((46.,49.,8.327),4,.623,v,.611,'Wiped down')
 residue=g.noise(194.,2,.683,v,.196,'Fine rain')
 if key in ('windscreen','backlight','coachscreen'):
  uv=g.coords('UV');s=g.n('SeparateXYZ','Glass coordinates');g.put(s,'Vector',uv)
  x,y=s.outputs[0],s.outputs[1]
  def sweep(cx,rad):
   a=g.scale(x,1/rad,-cx/rad)
   b=g.scale(y,1.063,-.034)
   return g.op('SQRT',g.add(g.mul(a,a),g.mul(b,b)))
  dist=sweep(.581,.52)if key=='backlight'else g.op('MINIMUM',sweep(.216,.42),sweep(.781,.413))
  wash=g.range(dist,.976,.996,.143,1.,'Wiper sweep')
  ring=g.noise(158.9,2,.76,dist,.006,'Circular smears')
  mist=g.add(g.mul(mist,wash),g.mul(.251,ring))
  drops=g.mul(drops,wash)
 n=g.bump(w,.031,.036)
 n=g.bump(drops,.374,.00094,n)
 n=g.bump(mist,.104,.00098,n)
 n=g.bump(g.range(residue,.648,.796),.192,.00048,n)
 g.bs('Base Color',(.862,.883,.891,1))
 g.bs('Normal',n)
 g.bs('Roughness',g.range(mist,.238,.731,.056,.145))
 fr=g.n('Fresnel','Outer and inner reflection')
 g.put(fr,'IOR',1.914 if key=='smoke' else 1.754);g.put(fr,'Normal',n)
 tr=g.n('BsdfTransparent','Athermal tint')
 g.put(tr,'Color',g.product('a8b9bd' if key=='smoke' else 'dde8e7',g.range(drops,.523,.715,1.,.84)))
 fac=g.scale(fr.outputs[0],.814,.051 if key=='smoke'else .019)
 g.put(g.out,0,g.combine(fac,tr.outputs[0],g.p.outputs[0],'Wet automotive glass'))
 return g.finish()
def make(key):
 k=key.removeprefix('traffic_')
 if k in PAINT:return paint(k)
 if k in BASICS:return simple(k)
 if k in LIT:return lamp(k)
 if k in ('clear','smoke','windscreen','backlight','coachscreen'):return window(k)
 raise ValueError(key)
