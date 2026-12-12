"""East Princes Street Gardens. Distinct woods, bark, lichen and winter litter.
Scales in metres. A cambial UV runs with the grain along each branch.
"""
from finishes import Graph
WOODS={
 'bark':('433c31','837562','211d19'),
 'smooth':('55544a','81796e','342f2b'),
 'plane':('6f6a56','a19a81','3d3a2b'),
 'pale':('b1afa1','dad8ca','2b2927'),
 'cherry':('513935','846355','322620')}
def bark(key):
 lo,hi,edge=WOODS[key]
 g=Graph('Gardens  /  Cambium · '+key.title(),lo,.712)
 p=g.geo();uv=g.coords('UV')
 coarse=g.noise((3.19,3.61,1.898),5,.732,p,.337,'Lichen islands')
 rain=g.noise((17.,21.,2.234),4,.683,p,.276,'Wet windward side')
 flakes=g.noise(132.,3,.653,p,.437,'Loose flakes')
 orientation=(4.18,32.91,1.) if key in ('cherry','pale')else (32.91,4.18,1.)
 ribs=g.noise(orientation,6,.783,uv,.966,'Splits along the grain')
 hairs=g.noise((104.,11.7,1.),4,.68,uv,.872,'Ragged fibres')
 fine=g.noise(253.,2,.711,p,.228,'Pores')
 broken=g.add(g.mul(ribs,.81),g.mul(hairs,.274))
 crack=g.range(broken,.457,.504,.964,.023,'Dark core of fissure')
 wet=g.range(rain,.335,.676,.944,.173)
 age=g.attr('Patina')
 foot=g.range(age,.303,.852)
 bark=g.mix(g.range(coarse,.236,.719),lo,hi)
 if key=='plane':
  loss=g.range(g.add(g.mul(rain,.148),coarse),.574,.59)
  bark=g.mix(loss,bark,'a69d7c',label='Peeled plates')
  bark=g.mix(g.range(coarse,.341,.372,.873,.0),bark,'484c3c')
 elif key in ('pale','cherry'):
  scab=g.range(g.add(g.mul(ribs,.541),g.mul(coarse,.487)),.619,.669)
  bark=g.mix(scab,bark,edge,label='Horizontal lenticels')
 bark=g.mix(crack,bark,edge,label='Furrows')
 bark=g.product(bark,g.range(hairs,.301,.666,.441,1.413))
 bark=g.product(bark,g.range(flakes,.312,.716,.647,1.368))
 lichen=g.add(g.mul(coarse,.63),g.mul(rain,.193))
 lichen=g.add(lichen,g.mul(flakes,.164))
 bloom=g.range(lichen,.566,.629,.021,.866)
 pale=g.mix(g.range(hairs,.319,.673),'74735a','acad8d')
 bark=g.mix(bloom,bark,pale,label='Crustose lichen')
 base=g.mul(foot,g.range(coarse,.347,.628,.432,.929))
 bark=g.mix(base,bark,g.mix(g.range(flakes,.339,.639),'25301c','626038'),label='Moss along the root')
 bark=g.product(bark,g.scale(wet,-.434,.949))
 g.bs('Base Color',g.product(bark,g.rand(.578)))
 depth=.0277 if key in ('plane','bark')else .0092
 n=g.bump(ribs,.671,depth)
 n=g.bump(crack,.619,depth*.696,n,'Broken grain',True)
 n=g.bump(lichen,.286,.0043,n)
 n=g.bump(flakes,.249,.0034,n)
 g.bs('Normal',g.bump(fine,.216,.00131,n))
 g.bs('Roughness',g.range(wet,.289,.923,.854,.489))
 g.bs('Coat Weight',g.range(wet,.25,.953,.056,.287))
 g.bs('Coat IOR',1.333);g.bs('Coat Roughness',.248)
 return g.finish()
def tips(key):
 dry=key=='cut'
 color='997653'if dry else'362a25'
 g=Graph('Gardens  /  '+('Pruning scar' if dry else'New wood'),color,.722)
 p=g.geo()
 shine=g.noise((11.,10.,6.),3,.703,p,.436,'Dark varnished shoots')
 col=g.product(color,g.rand(.584))
 g.bs('Base Color',g.product(col,g.range(shine,.227,.692,.382,1.108)))
 g.bs('Roughness',g.range(shine,.351,.691,.413,.751))
 g.bs('Coat Weight',.159);g.bs('Coat Roughness',.249)
 return g.finish()
LEAVES={
 'lastleaf':('3a2016','763822','a46b34'),
 'ivy':('19241a','2c4124','656036'),
 'olive':('1a2417','41401e','686137'),
 'russet':('351e19','7c3e22','bd7839'),
 'hay':('30281a','624b2a','99783e'),
 'grass':('273117','434c20','6c632e'),
 'bracken':('40231a','6d3720','945a2b'),
 'holly':('101e16','253929','4f5124'),
 'heather':('3d2622','744839','b2835c'),
 'straw':('3a3421','705b33','ae925e')}
def leaf(key):
 lo,mid,hi=LEAVES[key]
 g=Graph('Gardens  /  '+key.title()+' · wet foliage',mid,.613,0.,1.4)
 tone=g.rand(.01);age=g.attr('Patina')
 grain=g.noise(183.,3,.743,g.geo(),.616,'Cell walls')
 freckles=g.noise(75.,4,.646,g.geo(),.157,'Mildew')
 col=g.mix(g.range(tone,.041,.51),lo,mid)
 col=g.mix(g.range(tone,.51,.989),col,hi)
 col=g.product(col,g.range(freckles,.271,.685,.584,1.243))
 col=g.product(col,g.scale(age,-.563,1.064))
 col=g.product(col,g.range(grain,.267,.698,.661,1.374))
 g.bs('Base Color',col)
 g.bs('Roughness',g.range(grain,.318,.663,.471,.716))
 g.bs('Normal',g.bump(grain,.227,.00113))
 g.bs('Coat Weight',g.range(age,.186,.711,.27,.523))
 g.bs('Coat IOR',1.333);g.bs('Coat Roughness',.267)
 translucent=g.n('BsdfTranslucent','Light through the lamina')
 g.put(translucent,'Color',col)
 g.put(g.out,0,g.combine(.146 if key!='grass'else .097,g.p.outputs[0],translucent.outputs[0]))
 return g.finish()
def meadow(key):
 soil=key=='loam'
 g=Graph('Gardens  /  '+('Compacted soil'if soil else'Soft turf · winter wear'),'424629',.758,0.,1.43)
 p=g.geo()
 damp=g.noise(.494,5,.713,p,.422,'Water in the low spots')
 dry=g.noise((1.229,1.18,.851),5,.754,p,.602,'Dried straw and moss')
 tuft=g.noise((10.15,9.84,22.87),5,.761,p,.807,'Individual grass clumps')
 blades=g.noise((81.,64.,41.),4,.623,p,.332,'Edges of blades')
 moss=g.noise(20.55,4,.769,p,.234,'Loose peat')
 grit=g.noise(174.52,2,.633,p,.132,'Crumbs')
 shade=g.add(g.mul(damp,.483),g.mul(dry,.489))
 grass=g.mix(g.range(shade,.311,.654),'22331d','54612f')
 grass=g.mix(g.range(dry,.602,.754,.001,.61),grass,'7d713d')
 grass=g.product(grass,g.range(tuft,.288,.669,.39,1.436))
 grass=g.product(grass,g.range(blades,.258,.716,.32,1.593))
 earth=g.mix(g.range(moss,.271,.731),'211d14','53402c')
 earth=g.product(earth,g.range(grit,.286,.732,.52,1.58))
 if soil:
  wear=g.val(.943,'Bare ground')
 else:
  # Vertex interpolation prevents a visible boundary on broad slopes.
  split=g.n('SeparateXYZ','Rings around trunks and path shoulders')
  g.put(split,0,g.coords('UV'))
  shade=g.range(split.outputs[0],.04,.904,.817,.0)
  shoulder=g.mul(split.outputs[1],.407)
  wear=g.add(shade,shoulder)
  wear=g.add(wear,g.range(tuft,.23,.767,.322,-.348))
  wear=g.range(wear,.118,.743,.027,.941)
 wet=g.range(g.add(damp,g.mul(tuft,.316)),.486,.842,.987,.167)
 color=g.mix(wear,grass,earth,label='Exposed roots and trodden margins')
 color=g.product(color,g.scale(wet,-.297,1.107))
 g.bs('Base Color',color)
 g.bs('Roughness',g.range(wet,.021,.998,.937,.638))
 n=g.bump(tuft,.711,.064,label='Surface of turf')
 n=g.bump(blades,.712,.034,n,label='Bent filaments')
 g.bs('Normal',g.bump(grit,.263,.00216,n))
 weight=g.mul(wet,g.add(.027,g.mul(wear,.268)))
 g.bs('Coat Weight',weight);g.bs('Coat IOR',1.333);g.bs('Coat Roughness',.294)
 return g.finish()

def footway():
 g=Graph('Gardens  /  Oil-bound gravel · shower','484744',.629,0.,1.46)
 p=g.geo()
 old=g.noise(.618,4,.676,p,.511,'Weathered patches')
 film=g.noise((1.384,1.716,1.213),5,.731,p,.294,'Depth of water')
 stone=g.noise(114.63,3,.663,p,.347,'Grit exposed through the tar')
 coarse=g.noise(22.39,4,.768,p,.661,'Eroded channels')
 fines=g.noise(264.27,2,.764,p,.238,'Fine aggregate')
 d=g.add(g.mul(film,.706),g.add(g.mul(old,.227),g.mul(coarse,.112)))
 pond=g.range(d,.389,.463,1.,0.,'Shallow puddles')
 wet=g.range(d,.352,.682,.996,.016)
 color=g.mix(g.range(old,.23,.71),'302e2d','57544f')
 color=g.product(color,g.range(stone,.241,.715,.303,1.634))
 color=g.product(color,g.range(coarse,.25,.71,.626,1.298))
 color=g.product(color,g.range(fines,.231,.715,.47,1.617))
 color=g.product(color,g.range(wet,.071,.987,1.136,.403))
 g.bs('Base Color',color)
 g.bs('Roughness',g.range(wet,.074,.912,.865,.49))
 n=g.bump(coarse,.279,.0092)
 n=g.bump(stone,.448,.0068,n)
 g.bs('Normal',g.bump(fines,.216,.0018,n))
 g.bs('Coat Weight',g.add(g.mul(wet,.47),g.mul(pond,.526)))
 g.bs('Coat IOR',1.333)
 g.bs('Coat Roughness',g.range(pond,.03,.97,.294,.093))
 g.bs('Coat Normal',g.bump(coarse,.036,.00381))
 return g.finish()
SANDSTONE={
 'ashlar':('423a30','8a7764','251f1b',.961),
 'cap':('382f29','6f6151','1c1919',.716),
 'hollow':('2f2a24','5c523e','191716',.981),
 'step':('524b40','8d8471','332c2a',.822),
 'border':('625d54','9b9487','36322c',.879),
 'tablet':('64674c','96947a','373922',.937)}
def dressed(key):
 lo,hi,core,polish=SANDSTONE[key]
 g=Graph('Gardens  /  Weathered stone · '+key.title(),lo,.628)
 p=g.geo()
 body=g.noise((2.987,2.517,4.781),5,.72,p,.437,'Uneven buff and burnt stone')
 bed=g.noise((1.81,1.426,27.6),5,.694,p,1.08,'Laminae in the exposed bed')
 coarse=g.noise(18.772,5,.691,p,.432,'Delamination')
 grit=g.noise(118.,3,.668,p,.47,'Broken grains')
 fines=g.noise(286.,2,.642,p,.261,'Intergranular pores')
 tide=g.noise((13.818,12.641,1.142),5,.762,p,.604,'Rain trails')
 joint=g.noise((34.,39.,2.194),4,.658,p,.558,'Runnels')
 patch=g.noise((1.236,1.163,1.509),4,.724,p,.673,'Biological growth')
 age=g.attr('Patina')
 tint=g.rand(.31)
 color=g.mix(g.range(body,.293,.717),lo,hi)
 color=g.product(color,g.range(bed,.273,.678,.629,1.386))
 color=g.product(color,g.range(coarse,.281,.719,.58,1.428))
 rain=g.add(g.mul(tide,.714),g.mul(joint,.286))
 streak=g.range(rain,.307,.446,.931,.016,'Soot trapped in vertical stains')
 trap=g.add(g.mul(age,.536),g.mul(streak,.477))
 color=g.mix(trap,color,core)
 flake=g.range(g.add(g.mul(coarse,.672),g.mul(grit,.353)),.576,.692,.023,.749)
 pock=g.range(g.add(body,g.mul(grit,.302)),.389,.476,.813,.011)
 color=g.mix(pock,color,core)
 bloom=g.add(g.mul(patch,.46),g.add(g.mul(coarse,.291),g.mul(age,.244)))
 moss=g.mix(g.range(flake,.098,.687),'3e4822','899060')
 if key=='tablet':
  damp=g.range(g.add(g.mul(rain,.429),g.mul(patch,.551)),.354,.619,.91,.42)
  moss=g.mix(g.range(grit,.288,.735),'43471c','879046')
 else:
  damp=g.range(bloom,.497,.625,.026,.86)
 color=g.mix(damp,color,moss,label='Green algae around the scuppers')
 color=g.product(color,g.range(grit,.253,.71,.572,1.439))
 color=g.product(color,g.range(fines,.298,.729,.728,1.318))
 color=g.product(color,tint)
 film=g.range(g.add(g.mul(rain,.53),g.mul(body,.47)),.337,.648,.96,.173)
 color=g.product(color,g.range(film,.08,.91,1.061,.644))
 if key in ('cap','hollow'):color=g.product(color,.708)
 g.bs('Base Color',color)
 g.bs('Roughness',g.mul(g.range(film,.156,.964,.862,.522),polish))
 size=.019 if key in ('ashlar','hollow','tablet')else .012
 n=g.bump(bed,.319,size*.428)
 n=g.bump(flake,.473,size,n,invert=True)
 n=g.bump(pock,.394,size,n,invert=True)
 n=g.bump(grit,.479,size*.347,n)
 g.bs('Normal',g.bump(fines,.234,.00167,n))
 wet=.589 if key=='cap'else .462 if key in ('step','border')else .214
 g.bs('Coat Weight',g.scale(film,wet,.058));g.bs('Coat IOR',1.333)
 g.bs('Coat Roughness',g.range(film,.146,.926,.369,.177))
 g.bs('Coat Normal',g.bump(coarse,.164,.0043))
 return g.finish()
def make(key):
 k=key.removeprefix('garden_')
 if k in WOODS:return bark(k)
 if k in ('twig','cut'):return tips(k)
 if k in LEAVES:return leaf(k)
 if k in SANDSTONE:return dressed(k)
 if k in ('turf','loam'):return meadow(k)
 if k=='tar':return footway()
 raise ValueError('Unknown garden finish '+k)
