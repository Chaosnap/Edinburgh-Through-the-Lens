"""Cockburn Street, north City Chambers extension, 1901–04, R. Morham.
The three circular lights, sculpture and central order take a common datum in metres.
"""
from carvings import *
from roofscape import *
from roxburgh import dressed_lights
import townhall
def balade(t,l,r,z,h=.861,ma='dressdark',d=.097):
 w=r-l
 if w<.5:return
 t.block(l,r,z,z+h*.103,d-.22,d+.181,ma,.814,.271)
 t.block(l-.023,r+.023,z+h*.881,z+h,d-.224,d+.202,ma,.916,.124)
 q=max(2,round(w/.269))
 for j in range(q):
  v=l+w*(j+.49)/q
  baluster(t.m,t.at(v,d),z+h*.091,h*.802,.094 if h>.72 else .071,ma,8)
def balustrade(f,l,r,z,piers,ma='dressdark',accents=(),h=.89):
 for p in piers:
  f.block(p-.311,p+.311,z-.027,z+h-.044,-.32,.316,ma,.817,.247)
  f.block(p-.388,p+.388,z+h-.108,z+h+.072,-.424,.402,'coping',.821,.225)
  f.block(p-.335,p+.335,z,z+.152,-.365,.337,ma,.811,.205)
  if p in accents:urn(f.m,f.at(p,0),z+h+.066,.884,ma,9)
 for a,b in zip(piers,piers[1:]):
  if b-a<.759:continue
  balade(f,a+.295,b-.295,z,h,ma)
def top_group(t,x,d,z,s=1):
 ma='hall_lichen'
 t.block(x-.764*s,x+.766*s,z-.733*s,z+.014,d-.432,d+.271,ma,.741,.377)
 t.block(x-.85*s,x+.849*s,z-.215,z+.061,d-.466,d+.348,'dressdark',.72,.313)
 effigy(t,x,d+.105,z+.012,1.598*s,ma,1,False,True)
 shield(t,x+.563*s,z+1.209*s,d+.442*s,.811*s,1.167*s,ma)
 for sign in [-1,1]:
  u=x+1.018*s*sign
  t.block(u-.55,u+.55,z-.516*s,z-.098,d-.348,d+.163,ma,.795,.314)
  effigy(t,u,d+.049,z-.119*s,1.25*s,ma,sign,True)
  ivy(t,x+sign*1.504*s,d+.201,z-.584,.601*s,.622*s,ma,sign)
  scroll(t,x+sign*1.857*s,z-.528*s,d+.232,.284*s,ma,sign=sign)
 urn(t.m,t.at(x+1.59*s,d+.113),z+.071,.87*s,ma,9)
 t.m.ball(t.pos(x-1.703*s,d+.143,z+.798*s),.169*s,ma,9,6,rz=.236*s)
def facade(f,t,iron,j,roof,fig):
 L=f.L;x=L/2
 xs=[x-3.834,x,x+3.834];piers=[1.109,x-2.53,x+2.53,L-1.096]
 holes=[];basement=64.419
 fx='dress';ma='dressdark'
 # Heavy vermiculated plinth, three broad arched lights with cable mouldings.
 for i,u in enumerate(xs):
  p=Light(u,68.785,1.916,2.997,3,1,'sash','gibbs',.726,fx)
  holes.append(p.poly())
  sash(j,p,1)
  arch_trim(t,u,68.81,1.956,2.244,.732,'dress',.373)
  for v in range(7):
   a=u-.849+.283*v
   iron.block(a-.012,a+.012,68.836,70.312,.067,.112,'iron')
  for z in [68.94,69.483,70.265]:
   iron.block(u-.97,u+.97,z,z+.041,.061,.105,'iron')
  for v in [u-.736,u+.736]:console(t,v,.067,68.162,.371,.526,ma,0)
  mould(t,u-1.42,u+1.38,68.572,1.14,fx,kind='string')
  if not i==1:
   p=Light(u,66.457,1.48,1.154,2,1,'iron','slim',trim=ma)
   holes.append(p.poly());sash(j,p,1)
 # A pronounced quoin surround, sill consoles and rows of deeply set timber sashes.
 for k,(z,h) in enumerate([(73.209,2.053),(76.731,2.311),(80.276,2.311),(84.032,2.189),(88.212,2.043)]):
  for i,u in enumerate(xs):
   w=1.283 if k<4 else 1.156
   paint='whiting'if k>2 else 'sash'
   p=Light(u,z,w,h,2 if k>2 else 3 if k>0 else 2,1,paint,'gibbs' if k<1 else 'tab' if k in (1,2,4) else 'slab',trim='hall_wash' if k>2 else fx,shade=.977,lit=.0 if k>2 else .042)
   if k==4:
    for a in (u-w*.5,u+w*.5):
     t.block(a-.053,a+.052,z,z+h,-.146,.009,'whiting',.896)
    j.block(u-.529,u+.529,z+(1.144 if i else .457),z+h,-.327,-.314,'netting',.923)
    j.rod((u-.529,-.301,z+(1.144 if i else .457)),(u+.529,-.301,z+(1.144 if i else .457)),.019,'whiting',7)
   if k==3:
    for v in [u-.788,u+.788]:
     for y in [z-.093,z+.963,z+1.946]:
      t.block(v-.184,v+.164,y,y+.268,.019,.071,'hall_sand',1.083,.091)
   holes.append(p.poly());margins(t,p,1);sash(j,p,1,False)
   if k==3:
    # The deep-banded storey has oversize voussoirs.
    for n in [-1,0,1]:
     a=u+n*.263
     t.extrusion([(a-.093,z+h),(a+.093,z+h),(a+.147+n*.039,z+h+.689),(a-.147+n*.039,z+h+.689)],-.054,.165 if n else .238,'dress',.88,.145)
   if k in (1,2):
    for q in [u-.497,u+.497]:console(t,q,.08,z-.631,.247,.502,ma,0)
 # Bull's-eyes with carved spandrel pendants.
 for u in xs:
  h=92.133;radius=.591
  holes.append(Polygon(ngon(u,h,radius,32)))
  oculus(j,u,h,radius,'hall_carving','whitewood','window',True,bars=())
  j.rod((u,-.821,h),(u,-.807,h),radius,'netting',36,.523)
  townhall.sootline(t,u,radius)
  for sign in [-1,1]:
   scroll(t,u+sign*.767,h+.633,.183,.231,ma,1,sign)
   ivy(t,u+sign*.804,.137,h-.374,.325,.912,ma,sign)
  console(t,u,.034,90.777,.353,.507,ma,1)
  t.block(u-.637,u+.637,h-.901,h-.758,-.132,.142,ma,.878,.259)
  t.extrusion([(u-.172,h+.616),(u+.172,h+.616),(u+.296,h+1.071),(u-.296,h+1.071)],.006,.226,ma)
 # Principal reception room with central tripartite, arched centre and two fluted side lights.
 z=94.362;ht=2.743
 for i,u in enumerate(xs):
  if i!=1:
   p=Light(u,z,1.267,ht,2,1,'whiting','classic',trim='hall_carving',lit=.0)
   townhall.replace_panel(t,u,97.926)
   j.block(u-.574,u+.575,z+.063,z+ht-.03,-.378,-.363,'netting',.547 if i else .684)
   holes.append(p.poly());sash(j,p,1)
   for v in [z+.686,z+2.04]:j.block(u-.573,u+.573,v-.012,v+.014,-.187,-.112,'sash')
   mould(t,u-.952,u+.952,z+ht+.369,.777,ma,.083)
   t.windowframe(u,97.961,1.241,1.065,.111,-.14,.105,ma,.923,.213)
   t.block(u-.493,u+.493,98.068,98.913,-.043,.044,'dress',.838,.176)
   mould(t,u-.817,u+.817,99.167,.869,ma,.021)
   continue
  for side in (-1,1):
   v=x+side*1.466
   p=Light(v,z,.751,ht,1,1,'whiting','slim',trim=ma,lit=.0)
   holes.append(p.poly());sash(j,p,1)
   for yy in [z+.701,z+2.022]:j.block(v-.361,v+.361,yy-.014,yy+.014,-.17,-.107,'sash')
   order(t,x+side*.951,94.332,3.423,.261,.188,ma,'corinthian',True,0)
  p=Light(x,z,1.498,3.819,2,1,'whiting','roll',.801,ma,lit=.0)
  townhall.panels(t,x,z,ht+.166)
  j.block(x-.672,x+.672,z+.017,z+ht+.21,-.401,-.387,'netting',.514)
  for y in (z+.754,z+2.172):j.block(x-.671,x+.671,y-.013,y+.012,-.144,-.107,'whitewood')
  holes.append(p.poly());sash(j,p,1)
  arch_trim(t,x,z,p.w,3.018,.804,ma,.239)
  mould(t,x-2.236,x+2.236,97.398,.688,ma,.077)
  # Carved group over central window.
  shield(fig,x,99.071,.265,.769,.91,ma)
  for sign in [-1,1]:
   u=x+sign*.997
   fig.extrusion([(u-.822*sign,99.28),(u-.117*sign,98.243),(u+.86*sign,98.03),(u+.92*sign,99.226)],-.051,.182,'hall_tarnish',.87,.211)
   effigy(fig,u,.298,98.288,.692,'hall_carving',sign,True)
   effigy(fig,x+sign*1.541,.279,98.051,.548,'hall_carving',-sign,False)
   scroll(fig,x+sign*1.766,99.123,.211,.215,'hall_carving',sign=sign)
   ivy(fig,x+sign*1.498,.338,98.364,.427,.663,'hall_triglyph',sign)
   for q in (.237,.417,.594):
    ivy(fig,x+sign*q,.337,99.073,.216,.482-.209*q,'hall_triglyph',sign)
   fig.block(u-.836,u+.832,99.464,99.553,.034,.261,'hall_triglyph',.997,.202)
 for i,u in enumerate(piers):
  order(t,u,93.985,5.988,.651,.344,'hall_carving','corinthian',False)
  console(t,u,.168,93.025,.69,.729,ma)
  t.block(u-.482,u+.482,93.721,94.335,-.038,.708,ma,.809,.173)
 # The masonry and cill bands are laid once, after the openings.
 coursing(f,basement,72.246,holes,'boss','boss',1.107,baseZ=65.081,sills=[68.617,72.121],pipes=[.341,L-.376],exposure=.981,rich=1)
 coursing(f,72.246,83.348,holes,'stone','ashlar',.94,baseZ=65.11,sills=[76.183,79.953,83.17],exposure=1.087,rich=0)
 dressed_band(f,83.348,87.172,holes,'dressdark',.483,tone=1.09,rich=0)
 coursing(f,87.172,100.653,holes,'hall_sand','ashlar',1.053,baseZ=71.18,sills=[90.477,93.911,97.557,99.779],exposure=1.056,rich=2,dye=townhall.ash,mortar='hall_mortar')
 # Corners: banded projecting blocks beneath the giant order.
 for sign in [-1,1]:
  a=0 if sign<0 else L-.985
  for start,end,step in [(72.23,83.389,.51),(83.389,87.194,.49),(87.194,93.609,.505),(93.609,100.031,.492)]:
   n=round((end-start)/step)
   for v in range(n):
    b=a if v%2==0 else a+.095*sign
    t.block(b-.024,b+.988,start+(end-start)*v/n+.012,start+(end-start)*(v+1)/n-.014,-.065,.164 if v%2 else .201,ma,.918,.177)
  u=.438 if sign<0 else L-.438
  console(t,u,.156,98.032,.704,1.096,ma)
  carved_roundel(t,u,.528,98.52,.246,ma)
  castpipe(iron,.142 if sign<0 else L-.142,65.034,92.844,.205,.057)
 for h,s,kind in [(67.431,.71,'belt'),(72.119,1.08,'cornice'),(72.942,1.079,'string'),(76.15,.754,'string'),(79.832,.801,'string'),(83.187,.975,'belt'),(87.092,1.106,'belt'),(88.011,.892,'string'),(93.472,1.172,'cornice'),(94.203,.803,'string'),(99.882,1.31,'belt'),(100.457,1.477,'cornice')]:
  mould(t,-.169,L+.154,h,s,ma,.101,kind)
 mould(t,-.207,L+.176,87.637,1.344,'hall_cove',.139,'string',.773,.263)
 mould(t,-.123,L+.106,93.796,.884,'hall_tarnish',.325,'string',.822,.263)
 mould(t,-.17,L+.154,94.137,.965,'hall_cove',.194,'string',.904,.264)
 t.block(-.181,L+.179,100.647,101.402,-.477,.318,ma,.79,.239)
 t.block(-.312,L+.328,101.289,101.523,-.577,.558,'coping',.841,.173)
 tooth(t,-.149,L+.155,100.531,46,ma,.326,.238,.178,1)
 for u in piers:
  t.block(u-.451,u+.451,99.921,100.634,-.04,.72,ma,.814,.236)
  mould(t,u-.596,u+.596,100.515,1.305,ma,.509,'cornice')
  t.block(u-.54,u+.54,101.137,101.429,.001,.863,ma,.779,.265)
 # Open stone balustrades, triangular aedicule, crest and rear chimney blocks.
 balustrade(t,0,L,101.461,[.298,1.116,3.75,x,9.017,L-1.084,L-.321],'hall_cove',[],.802)
 townhall.dais(roof,t,x,piers)
 tympanum(t,x-2.941,x+2.941,101.368,102.916,ma,.335,.739,detail=1)
 oculus(t.sub(0,L,.808),x,101.989,.174,ma,ma,'soot',False)
 top_group(fig,x,.417,103.53,1.042)
 for sign in [-1,1]:
  u=x+sign*5.713
  urn(t.m,t.at(u,.023),102.354,1.116,'gothic',12)
  scroll(t,u,102.353,.189,.387,'gothic',sign=sign)
 grille=t.sub(0,L,.301)
 shield(grille,x,66.945,.117,.78,1.03,ma)
 t.block(x-.815,x+.815,65.752,66.341,-.036,.076,'copper')
 for i,txt in enumerate(['EDINBURGH','MUNICIPAL  BUILDINGS','1901  ·  1904']):
  t.sign(txt,x,.089,66.186-.146*i,[.801,1.297,.681][i],.086,'gold',font='carved',extrude=.003)

def stair_return(f,t,iron,j):
 L=f.L
 xs=[2.951,6.368,10.063,13.914,17.744]
 holes=[]
 for i,u in enumerate(xs):
  low=grade(*f.at(u,.59))
  for k,(z,h) in enumerate([(68.791,2.988),(73.218,2.081),(76.731,2.31),(80.276,2.311),(84.032,2.189),(88.212,2.043),(91.254,1.817),(94.362,2.904),(98.347,1.119)]):
   if z<low+.713 or (k==0 and i<2):continue
   p=Light(u,z,1.232 if k>0 else 1.818,h,3 if k not in [6,8] else 2,1,'sash','gibbs' if k==1 or k==0 else 'tab' if k in (2,3,5) else 'classic' if k==7 else 'slab',.658 if k==0 else 0,'dress' if k<6 else 'dressdark')
   if k==6 and i in (0,1):
    holes.append(Polygon(ngon(u,92.136,.595,28)))
    oculus(j,u,92.136,.592,'dressdark',detail=True)
   else:
    holes.append(p.poly());sash(j,p,1 if i<4 else 0)
  if i<3:
   for sign in [-1,1]:
    u1=u+sign*1.254
    order(t,u1,93.996,6.218,.535,.276,'dressdark','corinthian',True,1 if i==0 else 0)
 pipes=[.911,8.213,L-1.023]
 for p in pipes:castpipe(iron,p,grade(*f.at(p,.331))+.106,100.83,.197,.071,detail=2)
 coursing(f,66.284,72.242,holes,'boss','boss',1.052,baseZ=68.56,pipes=pipes,sills=[72.13],exposure=1.144,rich=2)
 coursing(f,72.242,83.351,holes,'smoke','ashlar',1.141,baseZ=71.43,pipes=pipes,sills=[72.973,76.064,79.922,83.117],exposure=1.183,rich=1)
 dressed_band(f,83.351,87.17,holes,'dressdark',.48,rich=0)
 coursing(f,87.17,101.23,holes,'stone','ashlar',1.034,baseZ=73.28,pipes=pipes,sills=[90.463,93.834,99.953],exposure=1.147,rich=0)
 for h,s,kind in [(67.431,.71,'belt'),(72.119,1.08,'cornice'),(72.942,1.079,'string'),(76.15,.754,'string'),(79.832,.801,'string'),(83.187,.975,'belt'),(87.092,1.106,'belt'),(88.011,.892,'string'),(93.472,1.172,'cornice'),(94.203,.803,'string'),(99.882,1.31,'belt'),(100.457,1.477,'cornice')]:
  mould(t,-.156,L+.165,h,s,'dressdark',.101,kind)
 t.band(101.067,.333,.31,'dressdark',-.115,L+.151)
 t.band(101.307,.19,.452,'coping',-.214,L+.211)
 tooth(t,0,L,100.532,round(L/.31),'dressdark',.351,.243,.138,1)
 balustrade(t,0,L,101.461,seq(.304,L-.326,5),h=.803)
 for yy in seq(72.686,99.622,53):
  if 83.29<yy<87.416:continue
  t.block(-.034,1.012,yy,yy+.492,-.221,.169,'dressdark',.928,.148)
 for x in [5.347,16.111]:
  h=grade(*f.at(x,.7))
  lamp(iron,x,h+3.191,.8,scale=.845,lit=x>8,power=21 if x>8 else 0)
def annex(f,t,iron,j,side):
 L=f.L;holes=[]
 if side==1:
  # Narrow return in shadow
  f.block(0,L,65.18,101.293,-.336,.041,'mass',.94,.139)
  for u in [72.186,83.433,87.157,93.607,100.522]:mould(t,0,L,u,1.078,'dressdark',kind='cornice')
  return
 if side==2:
  xs=[1.594,L-1.594]
  x=L/2;z=grade(*f.at(x,.379))+.463;w=1.821
  holes.append(Polygon(arcwindow(x,z-.066,w,z+2.788)))
  arch_trim(t,x,z,w,2.788,w/2,'dress',.493)
  door(j,x,z,w,2.788,'forest',2,0,None,.154)
  j.face(arcwindow(x,z+2.766,w,z+2.79),-.192,'glass')
  for y in seq(.146,pi-.146,8):j.rod((x,-.133,z+2.764),(x+w/2*cos(y),-.133,z+2.785+w/2*sin(y)),.019,'iron',7)
  for sign in [-1,1]:
   u=x+sign*1.604
   lamp(iron,u,z+2.592,.862,'iron',.86,power=25)
   t.block(u-.261,u+.259,z+1.121,z+1.573,.058,.134,'brass')
   for k,txt in enumerate(['EDINBURGH','CITY ARCHIVES']):
    t.sign(txt,u,.14,z+1.431-.131*k,.449,.054,'black',font='sans',extrude=.002)
  t.sign('14',x,.141,z+3.742,.231,.153,'brass',font='carved')
 else:xs=seq(1.507,L-1.54,max(1,round(L/3)-1))
 for i,u in enumerate(xs):
  for k,(z,h) in enumerate([(70.261,1.851),(73.259,2.11),(76.731,2.311),(80.276,2.311),(84.032,2.189),(88.212,2.043),(91.228,1.799),(94.357,2.588),(98.36,1.134)]):
   if z<grade(*f.at(u,.512))+.77:continue
   if k==8 and side==2:continue
   style='gibbs' if k==1 else 'bare' if k>=4 and side==2 else 'slab' if k>=3 else 'tab'
   p=Light(u,z,1.086,h,2 if k in [2,3,4,5,7] else 1,1,'whiting'if side==2 else 'sash',style,trim='dressdark',lit=0. if k>4 else .024)
   holes.append(p.poly());sash(j,p,1 if k<4 or side==2 else 0)
   if k in (5,7)and side==2:
    j.block(u-.469,u+.469,z+.043,z+h-.006,-.357,-.327,'netting',.619 if k==5 else .796)
    j.block(u-.623,u+.621,z-.14,z,-.134,.144,'whitewood',1.059)
 if side==2:
  t.band(100.927,1.59,.296,'hall_cove',-.117,L+.081,-.647,.743)
  t.band(102.436,.167,.392,'hall_lichen',-.163,L+.102,-.744,.863)
  t.band(93.995,.244,.436,'hall_cove',-.063,L+.121,-.316,.931)
  t.band(87.661,.219,.449,'hall_cove',-.083,L+.166,-.318,.886)
  tooth(t,.0,L,100.696,round(L/.31),'hall_carving',.181,.192,.414)
  for j0 in range(7):
   t.block(L-1.152,L+.068,94.129+j0*.816,94.918+j0*.816,-.163,.074,'hall_tarnish',1.091,.133)
 coursing(f,64.120,72.246,holes,'boss','boss',1.05,baseZ=66.11,sills=[72.132],exposure=1.211,rich=1)
 coursing(f,72.246,101.21,holes,'buff','ashlar',1.019,baseZ=65.17,sills=[72.314,76.037,83.485,87.45,93.623,100.58],exposure=.997,rich=0)
 for h,s,kind in [(72.119,1.08,'cornice'),(72.942,.88,'string'),(76.165,.693,'string'),(83.187,.937,'belt'),(87.105,.913,'belt'),(93.476,1.136,'cornice'),(100.457,1.477,'cornice')]:
  mould(t,-.112,L+.117,h,s,'dressdark',.092,kind)
 t.band(101.192,.218,.436,'coping')
 castpipe(iron,.34,grade(*f.at(.34,.273))+.099,100.972,.153,.073)
def morham(out):
 p=out.group('07 / City Chambers / 14 · municipal buildings','Edwardian Baroque wing by Robert Morham, 1901–1904. Carvings based on the PMSA descriptions of William Birnie Rhind’s sculpture.',HES='LB17597',OSM='−1013995')
 a=(-24.51,234.911);b=(-11.716,234.03);c=(-10.973,253.307);d=(-29.78,254.52);e=(-30.44,239.49);g=(-24.261,239.097)
 shape=Polygon([a,b,c,d,e,g])
 with out.begin(p,'Morham  ·  rustication and ashlar')as m,out.begin(p,'Morham  ·  stone orders and spandrels',.004)as t,out.begin(p,'Morham  ·  broken pediment and allegories')as fig,out.begin(p,'Morham  ·  timber and bull’s-eye windows',.004)as j,out.begin(p,'Morham  ·  lanterns and rainware')as iron,out.begin(p,'Morham  ·  slate and chimney heads')as roof:
  facade(m.wall(a,b),t.wall(a,b),iron.wall(a,b),j.wall(a,b),roof.wall(a,b),fig.wall(a,b))
  stair_return(m.wall(b,c),t.wall(b,c),iron.wall(b,c),j.wall(b,c))
  for i,(u,v)in enumerate([(g,a),(e,g),(d,e)],1):annex(m.wall(u,v),t.wall(u,v),iron.wall(u,v),j.wall(u,v),i)
  m.wall(c,d).block(0,dist(c,d),70.941,101.018,-.449,0,'ashlar')
  m.solid(shape.buffer(-.428,join_style=2),100.463,101.012,'soot')
  m.solid(shape.buffer(-.428,join_style=2),64.23,65.514,'mass')
  scots(roof,shape,100.843,3.358,.613,overhang=-.159)
  f=roof.wall(a,b)
  # Squared stacks rise behind the balustrade on the higher roof to the rear.
  townhall.parapet(f,balade)
