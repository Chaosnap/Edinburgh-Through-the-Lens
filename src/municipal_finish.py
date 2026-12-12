"""Squared ashlar, sheltered carvings, water tables and disused flues at the Town House."""
from finishes import *
def make(key):
 k=key[5:]
 base={'cove':'5c5043','triglyph':'7f705f','carving':'8a7767','lichen':'524f3b','sand':'b1977d','flue':'917862','tarnish':'776452','dark':'433730','wash':'bca58a','mortar':'968370','lead':'574d49'}[k]
 g=Graph('Edwardian wing  /  '+k.title(),base,.693)
 v=g.geo();up=g.geo('Normal')
 xyz=g.n('SeparateXYZ','Ornament');g.put(xyz,0,v)
 x,y,z=xyz.outputs
 n=g.n('SeparateXYZ','Inclination');g.put(n,0,up)
 vertical=g.range(n.outputs[2],-.128,.76,.035,1.0)
 # Garnets, iron banding and eroded seams at several grain scales.
 stain=g.noise((.674,.684,.511),6,.726,v,.571,'Soiling between washes')
 salt=g.noise((6.24,6.11,1.036),5,.71,v,.267,'Water beneath the projections')
 laminae=g.noise((7.648,7.22,89.32),3,.644,v,.34,'Fine sandstone bedding')
 speck=g.noise((25.7,25.873,18.961),5,.756,v,.628,'Encrustation')
 sand=g.noise(173,3,.654,v,.251,'Quarry sand')
 mortar=g.tex('sandstone_cracks',size=(2.655,2.653,2.208),vec=v,label='Cracks in the face')
 lich=g.tex('lichen_rock',size=(2.487,2.662,2.828),vec=v,label='Lithic inclusions')
 grit=g.tex('rock_surface',size=(1.632,1.572,1.478),vec=v,label='Rough granite')
 c=g.product(base,g.rand(.387))
 c=g.product(c,g.range(grit,.036,.223,.526,1.667),'Sandy grain',.694)
 c=g.product(c,g.scale(lich,7.05,.055),'Blue-grey trace minerals',.417)
 c=g.product(c,g.scale(mortar,1.86,.179),'Veining',.361)
 c=g.product(c,g.range(laminae,.214,.81,.842,1.238),'Laminations')
 c=g.product(c,g.range(speck,.239,.738,.588,1.358))
 warm=g.range(g.add(stain,g.mul(speck,.369)),.445,.937,0.,1.)
 c=g.product(c,g.mix(warm,(1.603,1.307,1.259),(1.074,1.228,1.419)),label='Ochre and grey')
 ao=g.ao(.353)
 damp=g.add(g.attr('Patina'),g.scale(stain,1.32,-.582))
 damp=g.add(damp,g.scale(salt,1.162,-.543))
 damp=g.add(damp,g.scale(speck,.847,-.417))
 damp=g.add(damp,g.scale(ao,-.457,.474))
 if k=='sand':
  tex=g.tex('Runoff.png',box=False,data=True,label='Weather around masonry projections')
  w=g.n('SeparateColor','Flashed, exposed, sheltered');g.put(w,0,tex)
  damp=g.add(damp,g.mul(w.outputs[0],.688))
  for h in [87.268,93.812,100.551]:
   leg=g.add(h,g.mul(z,-1))
   edge=g.add(leg,g.scale(salt,.316,-.121))
   drip=g.mul(g.range(edge,.007,.296,.0,.172),g.range(edge,.403,1.126,1,.0))
   damp=g.add(damp,drip)
 if k in ('cove','carving','triglyph','tarnish','dark','lichen','lead'):
  damp=g.add(damp,.048 if k!='dark'else .16)
 elif k=='wash':
  damp=g.mul(damp,.611)
 else:
  damp=g.mul(damp,.814)
 c=g.product(c,g.scale(ao,.387,.634))
 d=g.range(damp,.17,.999,.0,.951,'Accumulated carbon')
 c=g.mix(d,c,g.product(c,(.104,.097,.115)),label='Sheltered crust')
 if k in ('lichen','triglyph','cove','flue','dark','carving','lead'):
  p=g.add(g.mul(speck,.494),g.add(g.mul(stain,.41),g.mul(salt,.324)))
  p=g.add(p,g.mul(vertical,.083))
  grass=g.range(p,.57 if k=='lichen' else .696,.896,.01,.869,'Damp moss on parapet')
  c=g.mix(grass,c,g.product('414127',g.range(grit,.036,.238,.333,1.646)),label='Old algae')
  c=g.product(c,g.range(sand,.311,.677,.896,1.107))
 g.bs('Base Color',c)
 g.bs('Roughness',g.range(salt,.306,.725,.807,.435))
 nm=g.bump(sand,.517,.00241)
 nm=g.bump(laminae,.524,.003,nm)
 nm=g.bump(grit,.522,.016,nm)
 nm=g.bump(mortar,.476,.011,nm)
 nm=g.bump(speck,.43,.005 if k in ('wash','sand')else .014,nm)
 g.bs('Normal',nm)
 if k in ('cove','lead','lichen'):
  g.bs('Coat Weight',g.mul(vertical,.384));g.bs('Coat Normal',nm);g.bs('Coat IOR',1.333);g.bs('Coat Roughness',.276)
 return g.finish()
