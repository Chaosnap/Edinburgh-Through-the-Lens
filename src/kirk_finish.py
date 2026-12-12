"""Historic masonry and decorative finishes for St Giles and Scott Monument."""
from finishes import *
def projection(g):
 # Cycles chooses the projection plane of a box image from the local shading
 # normal. Using local metres here prevents stretched seams on rotated links.
 # A per-object offset breaks repetition between the matching corners.
 v=g.coords('Object')
 r=g.n('ObjectInfo','Distinct mineral samples').outputs['Random']
 q=g.vector('MULTIPLY',r,(6.411,3.779,1.243))
 return g.vector('ADD',v,q)

def burn(key):
 # The same sandstone becomes almost black around the footings. Sheltered
 # faces stay dark. Water washing across the exposed ashlar reveals warmer
 # buff and cool newly dressed areas, sometimes within a single stone.
 wet=key=='kirk_damp'
 door=key in ('kirk_portal','kirk_alb','kirk_shadow')
 island=key=='kirk_steps'
 trim=key=='kirk_wash'
 new=key=='kirk_pale'
 wall=key=='kirk_ashlar'
 palettes={
  'kirk_portal':('bbb197','928776','393735'),
  'kirk_shadow':('564f44','393832','201f1b'),
  'kirk_alb':('c4bdab','a49276','514c42'),
  'kirk_steps':('c4b394','a48e69','594d3b'),
  'kirk_ashlar':('bdb6a6','908670','313330'),
  'kirk_pale':('c9bd9e','a39780','635e53'),
  'kirk_stope':('b0a692','887660','383837'),
  'kirk_damp':('8c816c','595346','1f2422'),
  'kirk_wash':('91806a','64594e','292825')}
 pale,natural,carbon=palettes[key]
 g=Graph('Burn  /  '+key[5:].title(),natural,.669,.018,1.513)
 p=g.geo()
 geo=g.n('SeparateXYZ','Height of pavement')
 g.put(geo,'Vector',p)
 X,Y,Z=geo.outputs[:3]
 q=projection(g)
 grit=g.noise(96.,4,.708,p,.189,'Grains')
 seams=g.noise((3.78,3.78,61.31),4,.687,p,.371,'Bedding')
 flow=g.noise((12.27,12.27,.893),4,.673,p,.421,'Runnels')
 wash=g.noise((2.574,2.574,.592),6,.697,p,.431,'Channels below sills')
 fog=g.noise((.486,.486,.281),6,.678,p,.596,'Shelter')
 stains=g.noise(5.229,5,.692,p,.369,'Salt crystals')
 rock=g.tex('rock_surface',size=(1.791,1.791,1.642),vec=q,label='Porous stone')
 lichen=g.tex('lichen_rock',size=(2.837,2.837,3.71),vec=q,label='Gypsum in the surface')
 cracks=g.tex('sandstone_cracks',size=(2.742,2.742,2.613),vec=q,label='Surface fretting')
 tone=g.rand(.483)
 age=g.attr('Patina')
 deposit=g.add(g.add(g.mul(fog,.583),g.mul(wash,.645)),g.mul(flow,.349))
 mineral=g.add(g.mul(lichen,1.186),g.mul(stains,.449))
 q1=g.range(g.add(fog,g.mul(seams,.379)),.394,.92)
 matrix=g.mix(q1,pale,natural,label='Feldspar and quartz')
 matrix=g.product(matrix,g.range(flow,.219,.714,.831,1.148),'Wash')
 if wall:
  mask=g.tex('Runoff.png',box=False,data=True,label='Per elevation  /  rain, soot and rust')
  sep=g.n('SeparateColor','Ashlar and sills')
  g.put(sep,0,mask)
  soot,mould,rust=sep.outputs[:3]
  occlusion=g.add(g.mul(soot,.868),g.mul(age,1.043))
  dark=g.range(g.add(g.add(g.mul(deposit,.741),g.mul(mineral,.518)),occlusion),.924,1.443)
  # A long downward stain survives below the cill. Finer streaks follow
  # vertical rain channels and are interrupted by the retouched stone.
  efflux=g.range(age,.162,.417)
  channels=g.noise((5.611,5.611,.285),4,.576,p,.123,'Stains through several courses')
  filaments=g.noise((27.54,27.54,1.037),4,.591,p,.186,'Fine drainage paths')
  wetflow=g.add(g.add(g.mul(channels,.879),g.mul(filaments,.391)),g.add(g.mul(flow,.238),g.mul(wash,.367)))
  washmark=g.range(wetflow,.811,1.061,.021,.997)
  dark=g.op('MAXIMUM',dark,g.mul(efflux,washmark))
  dark=g.mul(dark,g.range(age,.016,.073,.231,1.))
  c=g.mix(dark,matrix,carbon,label='Traces of coal and tar on the wall')
  stain=g.range(g.add(g.mul(flow,.619),g.mul(wetflow,.831)),.919,1.212,.037,.891)
  salt=g.range(g.add(g.mul(stains,.641),g.mul(channels,.619)),.577,.754,.798,.0)
  c=g.mix(g.mul(salt,efflux),c,g.product('8b826f',g.scale(rock,6.934,.143)),label='Stains and washed minerals from mortar')
  c=g.mix(g.mul(stain,efflux),c,g.product('242523',g.scale(rock,7.128,.123)),label='Long water streaks trailing from projecting stone')
  c=g.mix(g.mul(mould,.489),c,'465039')
  c=g.mix(g.mul(rust,.681),c,'733d27')
  c=g.product(c,g.range(tone,.733,1.424,.423,1.484),'Course variation')
 elif wet:
  # At the High Street's 1 in 41 gradient the surviving dark courses
  # retain a local belt of wet moss and salts, which follows the pavement.
  rel=g.add(g.add(Z,g.mul(X,-.02413)),g.scale(Y,-.0037,-85.837))
  coast=g.add(rel,g.add(g.scale(stains,.33,-.189),g.scale(flow,.591,-.306)))
  heel=g.range(coast,.811,.109)
  upper=g.range(Z,87.713,88.996)
  shade=g.add(g.mul(upper,.096),g.mul(heel,.097))
  varied=g.add(g.mul(deposit,.776),g.add(g.mul(mineral,.862),g.mul(age,.418)))
  dark=g.range(g.add(varied,shade),.731,1.182,.241,.974)
  c=g.mix(dark,matrix,carbon,label='Dirt line below the string')
  salt=g.range(g.add(g.add(g.scale(stains,.486),g.scale(lichen,1.319)),g.add(g.scale(wash,.293),g.scale(flow,.261))),.513,.814)
  salts=g.range(coast,.102,.433)
  salt=g.mul(salt,g.mul(g.range(age,.398,.171,.261,.969),g.mul(g.range(Z,88.831,87.767,.291,1.),salts)))
  c=g.mix(salt,c,g.product('958f7d',g.scale(cracks,1.48,.351)),label='Salts where pointing has failed')
  crust=g.add(g.add(g.scale(stains,.594),g.scale(wash,.492)),g.add(g.scale(heel,.557),g.scale(mineral,.49)))
  moss=g.range(crust,.895,1.229,.027,.986)
  gold=g.mix(g.range(stains,.327,.662),'383e22','6c7739')
  c=g.mix(moss,c,g.product(gold,g.range(grit,.346,.658,.341,1.341)),label='Moss along damp courses')
  c=g.product(c,g.range(tone,.619,1.381,.552,1.502))
 elif door or island:
  # The doors were cleaned when the western access was rebuilt. The column
  # feet remain coal-black near the steps. Moister stone keeps a green cast.
  tide=g.add(Z,g.add(g.scale(wash,.637,-.327),g.scale(flow,.318,-.178)))
  base=g.range(tide,88.456 if island else 89.887,87.979 if island else 89.084)
  sheltered=g.range(tide,89.711,93.659)
  algae=g.add(g.add(g.mul(deposit,.477),g.mul(mineral,.668)),g.add(g.mul(base,.495),g.mul(age,.431)))
  black=g.range(algae,.839 if island else .701,1.317 if island else 1.194,.0,.821 if island else .976)
  if door:
   black=g.add(black,g.range(g.add(g.mul(sheltered,.28),deposit),.939,1.243,.0,.284))
  c=g.mix(black,matrix,carbon,label='Dark stone below the springing')
  w=g.range(algae,1.179,1.526,.0,.691)
  c=g.mix(w,c,g.product('41432a',g.range(stains,.293,.763,.343,1.272)),label='Algae on the steps')
  c=g.product(c,g.range(tone,.729,1.326,.681,1.394))
 else:
  factor=g.add(g.add(g.mul(deposit,.794),g.mul(mineral,.641)),g.mul(age,.881))
  dark=g.range(factor,.89 if new else .864,1.342 if new else 1.271,.016,.691 if new else .914)
  c=g.mix(dark,matrix,carbon,label='Soot and weathered arrises')
  if new:
   runoff=g.noise((11.26,11.26,.319),4,.719,p,.239,'Run-off in the panelling')
   tide=g.range(g.add(g.mul(age,.816),runoff),.727,.912,.091,.771)
   c=g.mix(tide,c,g.product('51473c',g.scale(rock,7.877,.072)),label='Below the blind tracery')
  c=g.product(c,g.range(tone,.712,1.229,.527,1.472))
 c=g.product(c,g.range(seams,.193,.74,.774,1.193),'Sediment')
 c=g.product(c,g.range(cracks,.192,.624,.626,1.381),'Spalling',.538)
 c=g.product(c,g.scale(rock,8.412,.022),'Loss of grains',.693)
 c=g.product(c,g.range(g.ao(.316),.143,.969,.414,1.),'Carbon in sheltered joints')
 g.bs('Base Color',c)
 g.bs('Roughness',g.range(wash,.292,.713,.371 if wet else .496,.811))
 g.bs('Specular IOR Level',.364)
 relief=g.bump(rock,.496,.027,g.bump(cracks,.358,.022))
 relief=g.bump(lichen,.416,.026,g.bump(seams,.161,.005,relief))
 g.bs('Normal',g.bump(grit,.334,.0032,relief))
 if wet:
  g.bs('Coat Weight',g.range(coast,.013,.921,.32,.016))
  g.bs('Coat Roughness',g.range(flow,.288,.731,.133,.482))
  g.bs('Coat IOR',1.333)
  g.bs('Coat Normal',relief)
 return g.finish()

def post():
 g=Graph('Royal Mile  /  Granite bollards','686663',.472,.021,1.47)
 p=g.geo()
 w=g.attr('Patina')
 grit=g.noise(155.,4,.597,p,.478,'Feldspar and mica')
 chips=g.noise(36.,4,.652,p,.571,'Small spalls')
 veining=g.noise(6.92,4,.661,p,.532,'Stains')
 pits=g.tex('rock_surface',size=1.013,vec=projection(g),label='Open texture')
 clusters=g.range(g.add(g.mul(chips,.573),g.mul(veining,.827)),.408,.971)
 c=g.mix(clusters,'777975','3a4043')
 c=g.product(c,g.range(grit,.316,.726,.263,1.671))
 c=g.product(c,g.range(pits,.068,.188,.647,1.321),'Worn arrises')
 moss=g.range(g.add(g.add(g.mul(w,.664),g.mul(veining,.67)),g.mul(1.,g.range(g.ao(.102),.0,.869,.488,.0))),.57,.904)
 c=g.mix(moss,c,'474839')
 g.bs('Base Color',g.product(c,g.rand(.625)))
 g.bs('Roughness',g.range(veining,.239,.77,.186,.601))
 relief=g.bump(chips,.363,.005,g.bump(pits,.431,.011))
 g.bs('Normal',g.bump(grit,.327,.0026,relief))
 return g.finish()

def stone(key):
 swatches={
 'kirk_old':('85796a','5e5446','39332b',.916),
 'kirk_soot':('686058','453b35','2e241d',1.12),
 'kirk_quarry':('a79980','756954','484439',.798),
 'kirk_red':('9e6b4b','785239','49341e',1.07),
 'kirk_binny':('806549','5a4336','29221d',1.42),
 'kirk_marble':('e8dfc7','c6c0ac','8e7c66',.326)
 }
 pale,mid,deep,wear=swatches[key]
 g=Graph('Fretted stone  /  '+key.split('_')[-1].title(),mid,.65,0.,1.501)
 # Vary the colour from block to block and across clusters of stones. Position
 # coordinates prevent repetition where crockets are linked on opposite sides.
 x=g.geo();age=g.attr('Patina')
 tex=projection(g)
 rough=g.tex('rock_surface',size=(1.83,1.83,1.55),vec=tex,label='Raked bedding')
 chips=g.tex('sandstone_cracks',size=(2.3,2.3,1.97),vec=tex,label='Flakes and mineral seams')
 crust=g.tex('lichen_rock',size=(3.9,3.9,2.97),vec=tex,label='Black gypsum crust')
 exposure=g.noise(.616,5,.688,x,.544,'Cleaned patches')
 rain=g.noise((9.831,9.831,1.539),4,.682,x,.418,'Black streaks in rain shadow')
 inclusions=g.noise((4.01,4.01,41.),4,.65,x,.496,'Sand beds')
 grit=g.noise(82.,4,.638,x,.119,'Grain')
 v=g.scale(exposure,-2.4,1.541,'Gold to dun',True)
 base=g.mix(v,pale,mid,label='Grain colour')
 base=g.product(base,g.scale(rough,8.61,.023),'Sandstone roughness',.602)
 base=g.product(base,g.scale(chips,1.91,.13),'Loss of matrix',.389)
 t=g.scale(g.add(g.mul(rain,.68),g.mul(crust,3.74)),2.573,-1.296,'Smoke and ferric wash',True)
 t=g.scale(g.add(t,g.mul(age,.69)),wear*.781,-.036,'Fretting and decay',True)
 base=g.mix(t,base,g.product(deep,g.scale(rough,8.421,.022)),label='Soot held in pores')
 base=g.product(base,g.range(inclusions,.29,.722,.796,1.166),'Mica')
 base=g.product(base,g.scale(g.ao(.275),.445,.555),'Sheltered mouldings')
 g.bs('Base Color',g.product(base,g.rand(.735),'Quarry variation'))
 g.bs('Roughness',g.range(rain,.26,.717,.391,.843))
 n=g.bump(rough,.467,.034,g.bump(chips,.361,.024))
 n=g.bump(crust,.402,.033,g.bump(inclusions,.217,.005,n))
 g.bs('Normal',g.bump(grit,.277,.0027,n))
 return g.finish()
def metal(key):
 gold=key in ('kirk_leaf','kirk_gilding')
 old=key=='kirk_gilding'
 basic='b38446' if old else 'e6ac4a'if gold else'aca18d'
 g=Graph('Historic finish  /  '+key.split('_')[-1],basic,.29 if gold else .519,.688 if old else .866 if gold else .19)
 oxide=g.noise(7.16 if gold else 2.9,4,.682,g.geo(),.184,'Oxide film')
 micro=g.noise(89.,4,.634,g.geo(),.185,'Pitting')
 g.bs('Roughness',g.range(oxide,.191,.763,.287 if old else .21 if gold else .391,.566 if old else .462 if gold else .821))
 c=g.mix(g.range(oxide,.525,.814),basic,'655037'if old else '936532'if gold else '655b50')
 g.bs('Base Color',g.product(c,g.rand(.979)))
 g.bs('Normal',g.bump(micro,.219,.0032))
 return g.finish()
def foilglass(key):
 # UV x counts the lights, y is the local height in metres. The outer
 # glazing has a continuous coat. Behind it the lead and grisaille follow
 # the irregular field of small panes, borders and painted roundels.
 g=Graph('High Kirk  /  '+key[5:].title()+' lancets','404950',.227,.348,1.519)
 v=g.coords('UV')
 waves=g.noise((4.731,5.093,1.13),3,.483,v,.151,'Blown glass')
 vitreous=g.noise(2.716,3,.621,v,.507,'Glass thickness')
 distortion=g.vector('MULTIPLY',g.noise(3.861,3,.583,v,.2,'Came edges',True),(.021,.024,.019))
 pv=g.vector('ADD',v,distortion)
 m=g.n('TexVoronoi','Hand-cut glass')
 m.voronoi_dimensions='2D';m.feature='DISTANCE_TO_EDGE'
 g.put(m,'Vector',pv);g.put(m,'Scale',13.81);g.put(m,'Randomness',.894)
 grout=g.range(m.outputs[0],.014,.06,1,0,'Lead cames')
 grain=g.noise(9.741,3,.597,pv,.348,'Small quarries')
 bulk=g.noise(1.463,4,.548,pv,.834,'Pictorial masses')
 dirt=g.noise((13.23,1.842,1.),5,.655,v,.219,'Glazing dirt')
 age=g.attr('Patina')
 tone=g.rand(.684)
 upper=g.range(age,.339,.853)
 shade=g.mix(g.range(grain,.273,.792),'171d24','495763')
 warm=g.mix(g.range(grain,.247,.744),'3a2625','855e3f')
 pane=g.mix(g.range(bulk,.519,.666),shade,warm)
 sep=g.n('SeparateXYZ','Per lancet');g.put(sep,'Vector',v)
 u,y=sep.outputs[:2]
 def frac(q):return g.op('FRACT',q)
 def dist(q,t=.0):return g.op('ABSOLUTE',g.add(q,-t))
 def line(q,t,w):return g.range(dist(q,t),w*.53,w*1.27,1.,.0)
 x=dist(frac(u),.5)
 if key!='kirk_clear':
  # Corners and lobes of a double border. Strong colour is rarely visible
  # from outside and is muted further by the protective glass and dirt.
  iy=g.scale(dist(frac(g.scale(y,.687,.016)),.5),1.42)
  bulge=g.add(x,g.scale(iy,.497,-.093))
  ring=g.op('SQRT',g.add(g.mul(x,x),g.mul(iy,iy)))
  border=g.op('MAXIMUM',line(x,.366,.012),line(x,.327,.015))
  panel=g.op('MAXIMUM',line(ring,.131,.017),line(bulge,.333,.027))
  fine=g.op('MAXIMUM',line(x,.301,.006),line(ring,.109,.009))
  pane=g.mix(g.mul(border,.81),pane,'71664d',label='Silver stain')
  pane=g.mix(g.mul(panel,.745),pane,'394d63',label='Painted canopy')
  pane=g.mix(g.mul(fine,.83),pane,'6d4935',label='Ruby glass')
  # The registration of these quarries follows the supporting saddle bars.
  for sign in [-1,1]:
   q=frac(g.scale(g.add(u,g.mul(y,sign*.712)),4.013,.072))
   grout=g.op('MAXIMUM',grout,line(q,.5,.019))
 bright=g.mix(g.range(vitreous,.31,.732),'48545a','899397')
  # Putty darkens and runs down the outer edge of each panel.
 edges=g.range(x,.289,.473,.0,.851)
 bloom=g.mul(edges,g.range(dirt,.211,.753,.347,.982))
 pane=g.mix(g.mul(upper,.329),pane,bright,label='Open sky above the transom')
 pane=g.product(pane,g.scale(dirt,.85,.471))
 pane=g.product(pane,g.range(tone,.813,1.236,.789,1.279))
 pane=g.mix(bloom,pane,'25231e',label='Frame dirt')
 c=g.mix(grout,pane,'222527')
 g.bs('Base Color',c)
 g.bs('Metallic',g.add(.413,g.mul(grout,.217)))
 rough=g.add(g.range(dirt,.297,.713,.087,.292),g.mul(bloom,.288))
 g.bs('Roughness',g.add(rough,g.mul(grout,.354)))
 g.bs('Coat Weight',g.range(g.op('MAXIMUM',grout,bloom),.0,.93,.952,.367))
 g.bs('Coat Roughness',g.add(g.range(dirt,.23,.763,.031,.114),g.mul(bloom,.097)))
 g.bs('Coat IOR',1.539)
 g.bs('Coat Normal',g.bump(waves,.237,.0078,g.bump(dirt,.115,.0016)))
 normal=g.bump(vitreous,.231,.0081)
 normal=g.bump(waves,.205,.0069,normal)
 normal=g.bump(grout,.511,.0046,normal)
 g.bs('Normal',normal)
 g.emit(c,.135 if key=='kirk_clear' else .294)
 return g.finish()
def leadroof():
 g=Graph('High Kirk  /  Lead rolls','717275',.439,.472)
 bloom=g.noise((2.3,2.3,1.8),6,.712,g.geo(),.345,'White carbonate bloom')
 scratches=g.noise((10.,10.,6.),4,.643,g.geo(),.639,'Mottling')
 creasing=g.noise(41.,4,.576,g.geo(),.307,'Hammering')
 c=g.mix(g.range(bloom,.221,.761),'454a50','a4a8a7')
 c=g.product(c,g.scale(scratches,.756,.587))
 c=g.product(c,g.rand(.896))
 g.bs('Base Color',c)
 g.bs('Roughness',g.range(bloom,.23,.72,.206,.58))
 g.bs('Normal',g.bump(creasing,.162,.0028,g.bump(scratches,.195,.0071)))
 return g.finish()
def door(key):
 # Long oak vessels and tight rays under worn varnish. Different boards vary
 # in value, offset and amount of remaining finish, using per-board attributes.
 dark=key=='kirk_fumed'
 g=Graph('Kirk  /  '+('Fumed' if dark else 'Varnished')+' oak','674a32',.462,.028,1.489)
 p=g.geo()
 p=g.vector('ADD',p,g.vector('MULTIPLY',g.noise(1.46,3,.426,p,.854,'Small displacements',True),(.011,.011,.036)))
 tone=g.rand(.677)
 stain=g.attr('Patina')
 q=g.vector('ADD',p,g.vector('MULTIPLY',g.mix(tone,'0b1426','754234'),(.348,.419,1.87)))
 oak=g.noise((26.,26.,1.782),4,.582,q,.643,'Medullary rays')
 vessels=g.noise((177.,177.,8.272),3,.593,q,.322,'Open vessels')
 rays=g.noise((52.,52.,84.),4,.612,q,.048,'Flecks')
 fade=g.noise((4.,4.,2.14),5,.744,p,.514,'Glazing loss')
 raw=g.tex('weathered_peeling_timber',size=(1.23,1.23,2.67),vec=q,label='Worn surface')
 shade=g.mix(g.range(oak,.294,.663),'2d1f15'if dark else'583419','68432a'if dark else'a46831')
 shade=g.product(shade,g.range(vessels,.206,.718,.523,1.188))
 shade=g.product(shade,g.scale(rays,.434,.768))
 wear=g.range(g.add(fade,stain),.524,.916,.036,.33)
 shade=g.mix(wear,shade,g.product(raw,(.289,.159,.079)if dark else(.492,.238,.101)))
 shade=g.product(shade,g.range(g.ao(.244),.21,.853,.418,1.))
 g.bs('Base Color',g.product(shade,tone))
 g.bs('Roughness',g.range(g.add(fade,wear),.266,.949,.164,.609))
 relief=g.bump(oak,.295,.0034,g.bump(wear,.37,.0141))
 n=g.bump(vessels,.438,.0019,relief)
 g.bs('Normal',g.bump(rays,.17,.0007,n))
 return g.finish()
def scott_climate(g):
 # Common editable mask across the linked quadrants. White joints and the
 # south-side panel tests are visible on only part of the real monument.
 # Use world metres so that they cross different stones without seams.
 title='Scott Monument  /  Washing trials and moisture'
 nt=bpy.data.node_groups.get(title)
 if not nt:
  nt=bpy.data.node_groups.new(title,'ShaderNodeTree')
  for name in ('Conservation tests','Damp ledges','Near ground','Under shelter'):
   nt.interface.new_socket(name=name,in_out='OUTPUT',socket_type='NodeSocketFloat')
  j=Graph.__new__(Graph)
  j.nt=nt;j.m=nt;j.tc=None;j.point=None;j.object=None
  j.out=nt.nodes.new('NodeGroupOutput')
  p=j.geo()
  xyz=j.n('SeparateXYZ','World metres');j.put(xyz,'Vector',p)
  x,y,z=xyz.outputs[:3]
  f=j.n('SeparateXYZ','Slope');j.put(f,'Vector',j.geo('True Normal'))
  exposed=j.range(f.outputs[2],.139,.78)
  dark=j.range(f.outputs[2],.137,-.534)
  # Local west and south offsets, measured from the statue.
  a=j.add(x,-76.207);b=j.add(y,6.431)
  X=j.add(j.mul(a,.9994186),j.mul(b,.0340934))
  Y=j.add(j.mul(b,.9994186),j.mul(a,-.0340934))
  def diff(u,v):return j.op('ABSOLUTE',j.add(u,-v))
  def zone(u,v,w,edge=.021):
   return j.range(diff(u,(v+w)*.5),(w-v)*.5+edge*.5,(w-v)*.5-edge*.5)
  def peak(*args):
   a=args[0]
   for q in args[1:]:a=j.op('MAXIMUM',a,q)
   return a
  A=diff(X,0.)
  extent=j.mul(zone(A,-1.,9.63),zone(Y,-9.664,9.685))
  # The protected test squares above the ticket pavilion expose different
  # shades of Binny stone. Retain strips of the unwashed black skin.
  rag=j.scale(j.noise(19.6,4,.647,p,.361,'Fretted edges'),.063,-.0315)
  u=j.add(A,rag)
  h=j.add(z,rag)
  v=j.add(Y,rag)
  corner1=peak(j.mul(zone(u,4.734,6.307),.739),zone(u,6.651,7.202))
  corner2=peak(j.mul(zone(u,4.614,5.426),.538),zone(u,5.724,6.531),j.mul(zone(u,6.835,7.228),.436))
  corner=peak(j.mul(corner1,j.range(X,0.,3.)),j.mul(corner2,j.range(X,0.,-3.)))
  corner=j.mul(zone(v,6.548,8.878),j.mul(zone(h,68.689,70.58),corner))
  foot=j.mul(zone(v,3.893,4.844),j.mul(zone(u,2.307,3.63),zone(h,68.715,70.124)))
  strip=j.mul(zone(Y,-4.389,-2.091),j.mul(zone(X,3.716,4.649),zone(h,69.408,69.841)))
  mask=peak(corner,j.mul(foot,.812),strip)
  j.put(j.out,0,mask)
  # Rain stays in the horizontal mouldings and spreads down from the four
  # distinct viewing platforms. Their narrow bands are broken up by run-off.
  wash=j.noise((5.466,5.466,.766),4,.682,p,.489,'Rainwater')
  h=j.add(h,j.scale(wash,.635,-.32))
  foot=j.mul(extent,j.range(h,68.221,65.153))
  mould=peak(*[zone(h,z0-.46,z0+.17,.362)for z0 in (68.173,71.189,74.951,78.46,83.217,84.223,90.596,94.721,95.541,105.564,106.351,116.533,117.261)])
  coping=j.add(j.mul(exposed,.436),j.mul(mould,.483))
  damp=j.add(j.mul(coping,.852),j.add(j.mul(foot,.529),j.mul(wash,.419)))
  j.put(j.out,1,j.mul(damp,extent))
  j.put(j.out,2,foot)
  j.put(j.out,3,j.mul(dark,extent))
  j.finish()
 node=g.n('Group','Conservation and rain')
 node.node_tree=nt
 return tuple(node.outputs[:4])

def binny(key):
 # Exposure pulls calcareous blond-grey sandstone through a blue-black
 # carbon crust. Observe the fine lamination below the coarser inclusions.
 palettes={
  'kirk_binny':('b99d78','786952','262627',.829),
  'kirk_seam':('a7865f','685746','1d2021',.974),
  'kirk_amber':('c6a269','96754f','37312c',.712),
  'kirk_rusk':('bd885c','925f42','48332a',.677),
  'kirk_scrub':('c7b596','948160','53504a',.476),
  'kirk_black':('89745b','544b3b','191b1e',1.066),
  'kirk_moss':('998464','685d46','292c29',.932)}
 light,raw,deep,w=palettes[key]
 g=Graph('Binny sandstone  /  '+key[5:].title(),raw,.563,.017,1.526)
 P=g.geo()
 clean,damp,foot,shelter=scott_climate(g)
 wash=g.noise((.711,.711,.239),5,.561,P,.61,'Exposure')
 seeps=g.noise((15.,15.,1.414),4,.686,P,.59,'Rain streaks')
 spots=g.noise(5.282,5,.669,P,.318,'Incrustations')
 age=g.attr('Patina')
 tex=projection(g)
 crust=g.tex('lichen_rock',size=(3.71,3.71,2.886),vec=tex,label='Gypsum crust')
 flakes=g.tex('rock_surface',size=(2.594,2.594,2.713),vec=tex,label='Granular decay')
 colour=g.mix(g.range(spots,.235,.734),light,raw)
 colour=g.product(colour,g.scale(flakes,7.85,.053),'Fretting',.619)
 black=g.scale(wash,1.221,-.467)
 black=g.add(black,g.add(g.mul(seeps,.241),g.mul(crust,2.311)))
 black=g.add(black,g.mul(shelter,.219))
 black=g.scale(g.add(black,g.mul(age,.785)),1.458*w,-.131,'Smoke trapped under crust',True)
 c=g.mix(black,colour,g.product(deep,g.scale(flakes,8.863,.064)),label='Aged surface')
 pale=g.mix(g.range(spots,.238,.713),'d1ba91','b39775')
 c=g.mix(clean,c,g.product(pale,g.scale(flakes,7.787,.084)),label='Variable cleaning of the trial panels')
 beds=g.noise((3.,3.,53.),4,.61,P,.859,'Lamination')
 c=g.product(c,g.range(beds,.236,.729,.735,1.163))
 # Algal staining along copings and the front of the terraced podium.
 bloom=g.add(g.mul(seeps,.318),g.add(g.mul(damp,.769),g.mul(spots,.589)))
 wet=g.range(g.add(bloom,g.mul(age,.433)),.859,1.248)
 if key=='kirk_moss':
  wet=g.op('MAXIMUM',wet,g.range(g.add(spots,g.mul(seeps,.661)),.725,.996))
 green=g.mix(g.range(seeps,.282,.736),'364126','8d8c39')
 growth=g.product(green,g.scale(crust,3.188,.436))
 c=g.mix(g.mul(wet,.926),c,growth,label='Algae and lichen beneath projecting cornices')
 salts=g.range(g.add(g.mul(crust,2.031),g.add(g.mul(seeps,.491),g.mul(spots,.679))),.926,1.201)
 c=g.mix(g.mul(salts,.725),c,g.product('a99e8b',g.scale(flakes,7.76,.124)),label='Mineral variations')
 ao=g.ao(.294)
 c=g.product(c,g.scale(ao,.513,.487))
 c=g.product(c,g.rand(.614))
 g.bs('Base Color',c)
 g.bs('Roughness',g.range(seeps,.271,.733,.316,.827))
 grit=g.noise(109.,3,.637,P,.146,'Coarse mineral grains')
 m=g.bump(flakes,.476,.029)
 m=g.bump(crust,.375,.026,m)
 m=g.bump(beds,.18,.0044,m)
 g.bs('Normal',g.bump(grit,.256,.00217,m))
 g.bs('Coat Weight',g.range(g.add(foot,damp),.154,1.434,.012,.246))
 g.bs('Coat Roughness',g.range(seeps,.274,.722,.137,.46))
 g.bs('Coat IOR',1.333)
 g.bs('Coat Normal',m)
 return g.finish()

def bloom():
 g=Graph('Bronze  /  West Parliament Square','47685f',.436,.529,1.491)
 p=g.geo()
 wash=g.noise((7.3,7.3,2.1),6,.721,p,.819,'Rain streaks')
 a=g.noise((2.96,2.96,1.96),5,.638,p,.238,'Oxidised bronze')
 b=g.noise(17.5,5,.68,p,.448,'Individual tufts')
 speck=g.noise(94.,4,.727,p,.171,'Copper salts')
 worn=g.range(g.add(g.mul(a,.818),g.add(g.mul(b,.497),g.mul(wash,.372))),.644,.94)
 c=g.mix(worn,'302e26','5a826f')
 c=g.product(c,g.scale(g.ao(.141),.871,.129))
 g.bs('Base Color',g.product(c,g.rand(.729)))
 g.bs('Roughness',g.range(worn,.077,.868,.253,.538))
 g.bs('Metallic',g.range(worn,.098,.707,.798,.311))
 g.bs('Normal',g.bump(speck,.32,.0035,g.bump(b,.221,.007)))
 return g.finish()

def anderson():
 g=Graph('Anderson  /  Weathered plinth','605642',.574,.024,1.51)
 p=g.geo()
 grain=g.noise(99.,4,.646,p,.217,'Weathered bed')
 rain=g.noise((12.22,12.22,1.466),5,.732,p,.487,'Green run-off')
 tex=projection(g)
 crust=g.tex('lichen_rock',size=(2.19,2.19,2.547),vec=tex,label='Black staining')
 rock=g.tex('rock_surface',size=(2.01,2.01,1.761),vec=tex,label='Granular weathering')
 acid=g.noise((.941,.941,.43),6,.659,p,.518,'Discoloured sandstone')
 q=g.range(g.add(g.mul(acid,.747),g.mul(rain,.522)),.43,.871)
 c=g.mix(q,'806748','504637')
 c=g.product(c,g.scale(rock,7.649,.139),'Erosion',.674)
 oxide=g.range(g.add(g.add(g.mul(crust,3.827),g.mul(acid,.773)),g.mul(rain,.494)),.701,1.169)
 c=g.mix(oxide,c,g.product('292722',g.scale(rock,8.214,.142)),label='Soot in recesses')
 moss=g.range(g.add(g.mul(acid,.724),g.add(g.mul(rain,.428),g.mul(g.attr('Patina'),1.086))),.847,1.209)
 c=g.mix(moss,c,g.product('636134',g.scale(rock,7.818,.184)))
 g.bs('Base Color',g.product(c,g.rand(.618)))
 g.bs('Roughness',g.range(rain,.286,.776,.231,.737))
 relief=g.bump(rock,.417,.0179,g.bump(crust,.462,.0193))
 g.bs('Normal',g.bump(grain,.294,.0027,relief))
 return g.finish()

def lime():
 g=Graph('Parliament Square  /  repointed lime','b7a682',.761,.008,1.464)
 p=g.geo()
 stains=g.noise((12.,12.,8.),4,.655,p,.416,'Fretted joints')
 pinholes=g.noise(151.,3,.628,p,.231,'Aggregate')
 c=g.mix(g.range(stains,.281,.728),'938571','d5c3a1')
 c=g.product(c,g.range(pinholes,.193,.783,.587,1.126))
 g.bs('Base Color',g.product(c,g.rand(.703)))
 g.bs('Normal',g.bump(pinholes,.558,.0031,g.bump(stains,.471,.004)))
 return g.finish()

def hermand():
 g=Graph('Hermand  /  Mitchell sandstone','857862',.671,.011,1.506)
 p=g.geo();w=g.attr('Patina')
 tex=projection(g)
 b=g.tex('sandstone_cracks',size=2.25,vec=tex,label='Small fissures')
 n=g.tex('rock_surface',size=1.96,vec=tex,label='Pitted crust')
 rain=g.noise((16.,16.,1.24),6,.691,p,.529,'Discoloured by rainwater')
 bed=g.noise((4.,4.,39.5),5,.739,p,.711,'Grains')
 q=g.noise((2.03,2.03,1.52),5,.629,p,.527,'Ferrous seams')
 iron=g.noise((1.41,1.41,8.11),4,.651,p,.496,'Limonite bands')
 patches=g.noise((5.71,5.71,.677),5,.628,p,.343,'Surface moisture')
 micro=g.noise(161.,3,.557,p,.212,'Aggregate')
 k=g.n('SeparateXYZ','Coping height')
 g.put(k,'Vector',p)
 z=k.outputs[2]
 # The platform begins 3.70 m above the foot. Green follows the cap and
 # two raised mouldings. The higher shaft is intermittently lichen covered.
 level=g.add(z,g.add(g.scale(rain,.248,-.124),g.scale(patches,.53,-.265)))
 ledge=g.range(level,89.671,90.264)
 cap=g.range(level,90.812,91.184)
 lip=g.range(g.op('ABSOLUTE',g.add(level,-90.057)),.016,.193)
 foot=g.range(level,87.319,86.427)
 border=g.add(g.mul(ledge,.162),g.add(g.mul(foot,.264),g.mul(lip,.159)))
 border=g.add(border,g.mul(cap,.114))
 damp=g.add(g.mul(q,.551),g.mul(patches,.336))
 moss=g.range(g.add(g.add(damp,g.mul(rain,.178)),g.add(border,g.mul(w,.439))),.757,1.066)
 c=g.mix(g.range(q,.318,.763),'735f49','9d896e')
 c=g.mix(g.range(iron,.572,.74,.0,.741),c,'866343',label='Ferruginous sandstone')
 c=g.product(c,g.range(bed,.271,.727,.676,1.263))
 c=g.product(c,g.range(n,.025,.235,.643,1.218),'Fretting',.478)
 c=g.product(c,g.range(b,.012,.59,.638,1.231),'Flaking',.291)
 green=g.mix(g.range(rain,.334,.683),'393829','5d6635')
 growth=g.product(green,g.range(q,.296,.729,.587,1.293))
 c=g.mix(moss,c,growth,label='Algae held around sheltered mouldings')
 crust=g.tex('lichen_rock',size=(1.53,1.53,1.973),vec=tex,label='Smoke in rain shadow')
 k=g.range(g.add(g.add(g.mul(crust,4.19),g.mul(w,.777)),g.mul(rain,.656)),.813,1.163)
 c=g.mix(g.mul(k,.669),c,g.product('3a332a',g.scale(n,8.674,.063)),label='Black residual deposits')
 vapor=g.add(g.mul(b,.421),g.add(g.mul(q,.537),g.mul(iron,.522)))
 c=g.mix(g.range(vapor,.674,.854,.0,.654),c,g.product('938e82',g.range(micro,.31,.721,.311,1.363)),label='Fine salts')
 c=g.product(c,g.range(g.ao(.224),.113,.941,.578,1.),'Sheltering')
 g.bs('Base Color',g.product(c,g.rand(.619)))
 g.bs('Roughness',g.range(rain,.31,.747,.35,.792))
 bump=g.bump(n,.435,.0178,g.bump(b,.341,.018))
 bump=g.bump(crust,.317,.0165,bump)
 bump=g.bump(bed,.243,.0041,bump)
 g.bs('Normal',g.bump(micro,.299,.0018,bump))
 g.bs('Coat Weight',g.range(g.add(foot,lip),.251,1.141,.014,.284))
 g.bs('Coat Roughness',g.range(rain,.278,.697,.111,.423))
 g.bs('Coat IOR',1.333)
 g.bs('Coat Normal',bump)
 return g.finish()

def casting(key):
 # The recent bronze on the High Street is still dark, and its worn edges
 # carry a brown metallic sheen below the first traces of copper salts.
 pedestal=key=='kirk_die'
 g=Graph('Parliament Square  /  '+key[5:].title(),'827461'if pedestal else '2a2b2a',.62 if pedestal else .39,.0 if pedestal else .618,1.482)
 p=g.geo()
 grain=g.noise(98.,4,.615,p,.326,'Foundry sand')
 flow=g.noise((22.,22.,3.5),4,.658,p,.433,'Rainwash')
 speck=g.noise(17.2,4,.627,p,.628,'Granules')
 macro=g.noise((1.48,1.48,1.22),6,.624,p,.489,'Age')
 n=g.range(g.add(g.mul(speck,.468),g.add(g.mul(macro,.832),g.mul(flow,.326))),.641,1.011)
 if pedestal:
  c=g.mix(n,'746644','b29d7b')
  t=g.tex('rock_surface',size=(1.53,1.53,1.637),vec=projection(g),label='Run-off texture')
  x=g.tex('sandstone_cracks',size=2.031,vec=projection(g),label='Capillary weathering')
  w=g.attr('Patina')
  separate=g.n('SeparateXYZ','Raised edges of the die')
  g.put(separate,'Vector',p)
  h=g.add(separate.outputs['Z'],-85.695)
  normal=g.n('SeparateXYZ','Grain on the exposed east side')
  g.put(normal,'Vector',g.geo('True Normal'))
  east=g.range(normal.outputs['X'],-.387,-.901)
  drips=g.noise((6.932,6.932,.51),5,.61,p,.317,'Damp below the ironwork')
  stains=g.noise((17.15,17.15,.979),5,.642,p,.188,'Vertical staining')
  creeper=g.add(h,g.add(g.scale(flow,.271,-.135),g.scale(drips,.467,-.236)))
  lower=g.range(creeper,1.472,.091)
  cap=g.range(creeper,2.57,2.822)
  rim=0.
  for z in [.311,.87,1.296,2.847]:
   dist=g.op('ABSOLUTE',g.add(creeper,-z))
   rim=g.op('MAXIMUM',rim,g.range(dist,.009,.166))
  # Soft dark runs extend beyond the individual blocks. Increased
  # encrustation on the exposed face is punctuated by bleached repairs.
  ledge=g.add(g.mul(rim,.125),g.mul(cap,.167))
  field=g.add(g.mul(drips,.784),g.mul(macro,.712))
  field=g.add(field,g.add(g.mul(stains,.34),g.mul(speck,.347)))
  crust=g.add(g.mul(lower,.206),g.mul(w,.421))
  crust=g.add(crust,g.add(g.mul(east,.211),ledge))
  wet=g.add(field,crust)
  aged=g.range(wet,1.286,1.632)
  dark=g.mix(g.range(stains,.289,.721),'1b2119','363531')
  c=g.mix(aged,c,dark,label='Moisture under each block')
  velvet=g.add(g.mul(wet,.704),g.add(g.mul(speck,.419),g.mul(flow,.4)))
  moss=g.range(g.add(velvet,g.scale(drips,.883,-.441)),1.469,1.781,.0,.834)
  gloss=g.mix(g.range(macro,.312,.68),'29301c','5f6c2d')
  growth=g.product(gloss,g.range(grain,.333,.721,.357,1.336))
  c=g.mix(moss,c,growth,label='Damp growth on the steps')
  dirt=g.range(g.add(g.mul(stains,.484),g.add(g.mul(lower,.369),g.mul(drips,.853))),.731,1.037)
  c=g.mix(g.mul(dirt,.667),c,g.product('161d19',g.scale(t,8.132,.053)),label='Run-off and soot')
  c=g.product(c,g.scale(t,7.986,.087),'Fretting',.594)
  c=g.product(c,g.range(x,.237,.584,.728,1.229),'Pitting',.49)
  salts=g.range(g.add(g.mul(speck,.792),g.mul(stains,.731)),.947,1.131,.0,.693)
  c=g.mix(g.mul(salts,aged),c,g.product('938372',g.scale(t,7.714,.074)),label='Calcite')
  c=g.product(c,g.range(g.ao(.239),.229,.889,.446,1.))
  g.bs('Base Color',g.product(c,g.rand(.719)))
  g.bs('Roughness',g.range(speck,.367,.739,.438,.788))
  bump=g.bump(grain,.416,.0028,g.bump(t,.358,.014,g.bump(x,.237,.0181)))
  g.bs('Normal',bump)
  g.bs('Coat Weight',g.range(g.add(rim,lower),.21,1.42,.018,.367))
  g.bs('Coat Roughness',g.range(flow,.229,.771,.108,.361))
  g.bs('Coat IOR',1.333)
  g.bs('Coat Normal',bump)
 else:
  black=key=='kirk_imprint'
  c=g.mix(n,'29251e'if black else '211e1c','3c4335'if black else '485b56')
  c=g.mix(g.range(n,.796,.966,.0,.461),c,'373928'if black else '4d6f62',label='Oxide runs')
  g.bs('Base Color',g.product(c,g.scale(g.ao(.201),.735,.265)))
  g.bs('Metallic',g.range(n,.152,.912,.857,.287))
  g.bs('Roughness',g.range(g.add(g.mul(n,.507),g.mul(speck,.594)),.273,.814,.246,.539))
  g.bs('Normal',g.bump(grain,.185,.0021,g.bump(speck,.239,.008)))
 return g.finish()

def coat(key):
 # Painted heraldic details at a very small scale.
 palette={'kirk_ultra':'104f86','kirk_tudor':'a61917','kirk_gold':'f2b73b','kirk_enamel':'dce0d6','kirk_ivy':'245735','kirk_pearl':'c1cbc4','kirk_ebony':'211d19'}
 basic=palette[key]
 gilt=key=='kirk_gold'
 g=Graph('Proclamation  /  '+key[5:].title(),basic,.272 if gilt else .428,.617 if gilt else .072,1.478)
 p=g.geo()
 gloss=g.noise(29.,4,.589,p,.513,'Raised grain')
 stain=g.noise((11.,11.,3.),4,.72,p,.349,'Wash')
 c=g.product(basic,g.range(stain,.27,.731,.593,1.166))
 g.bs('Base Color',g.product(c,g.rand(.893)))
 g.bs('Roughness',g.range(gloss,.276,.676,.169 if gilt else .227,.451 if gilt else .671))
 g.bs('Normal',g.bump(gloss,.243,.0021))
 return g.finish()

def sett(key):
 # Granite and basalt insert at the old Tolbooth. The same patch of fallen
 # water continues across the coloured border, dark setts and lighter cross.
 colours={'kirk_sett_salt':('675f5e','504e4d'),'kirk_sett_slate':('504d4d','393736'),'kirk_sett_russet':('976346','6d5040'),'kirk_sett_silver':('bdb5a6','888989'),'kirk_sett_grout':('51483e','403632')}
 a,b=colours[key]
 g=Graph('Tolbooth  /  '+key[10:].title(),a,.475,.016,1.483)
 p=g.geo()
 grit=g.noise(231.,3,.57,p,.313,'Salt and pepper')
 pits=g.noise(44.,5,.677,p,.237,'Stone grain')
 c=g.noise(4.41,5,.717,p,.327,'Natural colour')
 macro=g.noise(.71,6,.692,p,.612,'Dry islands')
 wet=g.range(g.add(g.mul(macro,.914),g.mul(c,.217)),.367,.694,.12,.987)
 film=g.range(wet,.67,.917)
 base=g.mix(g.range(c,.232,.73),a,b)
 base=g.product(base,g.range(grit,.264,.69,.356,1.473))
 base=g.product(base,g.range(pits,.268,.731,.694,1.196))
 base=g.product(base,g.scale(wet,-.447,1.061),'Darken saturated areas')
 g.bs('Base Color',g.product(base,g.rand(.523)))
 g.bs('Roughness',g.range(wet,.154,.837,.509,.217))
 g.bs('Specular IOR Level',.274)
 g.bs('Normal',g.bump(grit,.26,.0016,g.bump(pits,.34,.0047)))
 g.bs('Coat IOR',1.333)
 g.bs('Coat Weight',g.scale(wet,.719,.205))
 g.bs('Coat Roughness',g.range(film,.0,1.,.261,.044))
 ripple=g.noise((11.93,7.46,1.),4,.61,p,.261,'Broken reflections')
 still=g.bump(ripple,.134,.006)
 rough=g.bump(grit,.071,.002,g.bump(pits,.196,.0051,still))
 g.bs('Coat Normal',g.mix(film,rough,still))
 return g.finish()

def make(key):
 if key=='kirk_guard':return post()
 if key in ('kirk_pale','kirk_damp','kirk_stope','kirk_ashlar','kirk_wash','kirk_portal','kirk_steps','kirk_shadow','kirk_alb'):return burn(key)
 if key.startswith('kirk_sett_'):return sett(key)
 if key=='kirk_montagu':return anderson()
 if key=='kirk_bloom':return bloom()
 if key=='kirk_cross':return hermand()
 if key=='kirk_lime':return lime()
 if key in ('kirk_orb','kirk_die','kirk_imprint'):return casting(key)
 if key in ('kirk_ultra','kirk_tudor','kirk_gold','kirk_enamel','kirk_ivy','kirk_pearl','kirk_ebony'):return coat(key)
 if key in ('kirk_binny','kirk_seam','kirk_amber','kirk_rusk','kirk_scrub','kirk_black','kirk_moss'):return binny(key)
 if key in ('kirk_oak','kirk_fumed'):return door(key)
 if key=='kirk_opal':return opal()
 if key in ['kirk_stained','kirk_clear']:return foilglass(key)
 if key=='kirk_roof':return leadroof()

 if key in ['kirk_leaf','kirk_gilding','kirk_louvre']:return metal(key)
 return stone(key)

def opal():
 g=Graph('High Kirk  /  Rolled glass','747064',.429,.045,1.483)
 lead=g.noise(101.,3,.543,g.geo(),.176,'Stippling')
 rain=g.noise((39.,39.,6.),4,.655,g.geo(),.311,'Pale bloom')
 c=g.mix(g.range(rain,.216,.814),'674a2e','c3b492')
 g.bs('Base Color',g.product(c,g.scale(lead,.743,.574)))
 g.bs('Normal',g.bump(lead,.266,.0045))
 g.bs('Roughness',g.range(lead,.26,.704,.249,.514))
 g.emit(c,.562)

 return g.finish()
