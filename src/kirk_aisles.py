"""Lower volumes: doubled west aisles, projecting north and south transepts,
the late Victorian side rooms, Albany and Moray Aisles. West and north
wall lines are intentionally non-collinear.
"""
from kirk_burn import *
from turning import Curve,steeple
def elevation(f,g,upper,wins,base=85.523,pipes=(),end=None,crest=False,extra=(),footing=True,dim=1.,ash=AS,bond=.369,basis=None,decor=0):
 # Windows described in the parent wall's own chainage.
 end=upper if end is None else end
 skin=Polygon([(0,base),(f.L,base),(f.L,end),(0,upper)])
 y=foot(f.at(f.L*.5,.268))if basis is None else basis
 holes=[v.poly()for v in wins]+list(extra)
 sills=sorted(set(round(v.z-.104,3)for v in wins))+[upper-.522]
 if footing:sills.insert(0,89.734)
 skin_courses(f,base,max(upper,end),holes,ash,'ashlar',dim,baseZ=y,sills=sills,pipes=pipes,exposure=1.113,rich=int(base<=y+1),skin=skin,bond=bond)
 if footing:foundation(g,0,f.L)
 string(g,-.023,f.L+.027,upper,end,decor,crest,DK)
 for v in wins:v.model(g)
 for u in pipes:
  zz=max(base,foot(g.at(u,.262))+.073)
  castpipe(g,u,zz,upper-.244,.219,.068,'graphite',.124,2)
def aisle_roof(m,corners,z,right=False,level=.427,step=.583):
 p,q,r,s=corners
 slope_roof(m,corners,z,level,step)
 # Side cheek behind the outer cornice and below the lead covering.
 for u,v in zip(corners,corners[1:]+corners[:1]):
  f=wall(m,u,v)
  f.block(.078,f.L-.078,z-.584,z-.006,-.33,-.038,'mass',.718,.267)
def side_glass(x,w=2.987,z=91.88,h=100.354,rich=1,n=3):
 return Window(x,z,w,h,n,'flow',w*.693,z+(h-z)*.357,rich)
def east_west(out,path):
 # Two shallow returns on either side of the choir end.
 with out.begin(path,'Choir  ·  flanking windows and clasped corners')as m,out.begin(path,'Choir  ·  north and south returns')as t:
  for i,(p,q)in enumerate([((-32.623,-4.771),(-32.698,-10.711)),((-32.748,13.393),(-32.718,6.126))]):
   f=wall(m,p,q);a=f.swap(t)
   at0=i==0
   high=104.494;low=102.849
   u=3.038 if at0 else 3.914
   X=Window(u,92.247,3.047 if at0 else 3.226,99.58,3,'choir',2.423,94.862,1)
   elevation(f,a,high if at0 else low,[X],end=low if at0 else high,pipes=[.427] if at0 else [f.L-.36],dim=1.114)
   # Return wall above the lower lead roof.
   end=f.at(f.L if at0 else 0)
   a1=t.wall(end,xyplus(end,a.angle+(pi/4 if at0 else -pi/4),1.))
   b=face(t,end,a.angle-pi/2+(pi/4 if at0 else -pi/4),0,1.154)
   secondary(b,b.L*.5,1.164,1.463,102.294,104.752,94.091,True,85.343)
   k=m.wall(f.at(.091,-.03),f.at(f.L-.082,-.03))
   k.block(0,k.L,101.336,102.217,-.632,-.136,'ashlar',.876,.301)
 with out.begin(path,'West end  ·  five-bay westwork and Albany niche')as m,out.begin(path,'West end  ·  ashlar hoodmoulds and weatherings')as t:
  # Left and right of the great west door. Outer lancets were blinded when
  # Burn regularised the west front. The glazing is confined to inner aisles.
  for j,(a,b,Y,Z,X)in enumerate([
    ((30.011,-13.894),(30.011,-9.748),102.291,102.341,Window(2.531,91.888,1.912,99.448,2,'blind',1.583)),
    ((30.011,-9.748),(30.011,-5.816),102.341,103.867,side_glass(1.996,3.113,91.791,100.192)),
    ((30.003,4.864),(30.003,8.667),103.867,102.341,side_glass(1.837,3.064,91.791,100.192)),
    ((30.003,8.667),(29.995,13.284),102.341,102.274,Window(1.654,91.888,1.912,99.448,2,'blind',1.583))]):
   f=wall(m,a,b);g=f.swap(t)
   elevation(f,g,Y,[X],end=Z,dim=1.139)
   if j in (0,2):
    secondary(g,g.L,1.064,1.133,102.461,106.688,94.503,True,85.861)
   if j in (0,3):
    h=face(t,g.a if j==0 else g.b,g.angle-pi/2+(-pi/4 if j==0 else pi/4),0,1.119)
    secondary(h,.559,1.118,1.527,102.233,105.938,94.892,True,85.812)
  # Lead roof of the western side aisles.
  aisle_roof(m,[(19.041,-13.744),(29.801,-13.744),(29.801,-4.829),(19.041,-4.829)],100.531,level=.561)
  aisle_roof(m,[(29.804,13.131),(4.611,13.131),(4.611,4.661),(29.804,4.661)],101.362,level=.627)
def stair_turret(m,p=(5.801,-10.63)):
 # Octagonal access turret with slate-coloured crocketed stone cap.
 c=xy(*p);a=ANGLE+pi/8
 G=Polygon(ngon(*c,1.698,8,a))
 m.solid(G.buffer(-.046,join_style=2),99.359,109.057,'darkjoint',.756,.223)
 for k,(u,v)in enumerate(zip(G.exterior.coords,G.exterior.coords[1:])):
  f=m.wall(u,v);w=f.L
  R=rng('stair-head',k)
  for i,y in enumerate(seq(99.201,109.149,26)[:-1]):
   split=R.random()<.621
   for l,r in ([(.002,w*.55),(w*.55,w-.003)]if split else [(.002,w-.003)]):
    f.block(l+.003,r-.002,y+.003,y+.38,-.27,R.uniform(.014,.031),AS,R.uniform(.841,1.162),R.uniform(.16,.293))
  if k in (0,4,6):
   g=f.sub(0,w,.048);x=w/2
   g.windowframe(x,103.612,.316,1.494,.073,-.096,.05,DK,.912,.175)
   g.panel(x-.091,x+.089,103.68,105.061,.023,'void')
  string(f,-.043,w+.047,109.344,None,1,False,DK)
 m.lathe(c,[(109.27,1.859),(109.492,1.903),(109.657,1.733),(111.326,.982),(112.974,.112)],SM,8,.924,.358,a)
 for i in range(8):
  b=a+i*tau/8
  q=xyplus(c,b,1.839);r=xyplus(c,b,.069)
  m.rod((*q,109.493),(*r,113.044),.068,DK,6,.884,.296,r2=.034)
  for j,k in enumerate(seq(.03,.864,8)):
   u=lerp(q,r,k)
   bloom(m,(*u,109.579+3.486*k),b,.292-.106*k,SM,.93,.257,0)
 crest_finial(m,c,a,112.966,1.331,SM,.86,1)
def north_aisles(out,path):
 with out.begin(path,'Royal Mile  ·  north choir aisle and Albany Aisle')as m,out.begin(path,'Royal Mile  ·  end returns, cresting and pinnacles')as t:
  # From the Mercat Cross to the corner of the cathedral shop.
  f=wall(m,(-32.698,-10.711),(-9.628,-10.706));g=f.swap(t)
  W=[Window(4.412,92.241,3.048,99.553,3,'choir',2.442,94.859,1),Window(10.512,92.241,2.972,99.553,3,'choir',2.442,94.859,1),
     Window(15.263,92.559,2.743,99.682,3,'choir',2.363,95.059,1),Window(20.098,92.559,2.743,99.682,3,'choir',2.363,95.059,1)]
  elevation(f,g,102.819,W,pipes=[7.176,13.862],dim=1.081)
  for u in (8.11,13.103,17.791):
   secondary(g,u,1.296,1.279,102.414,104.981,94.257,True,85.192)
  # Projecting sleeves of the north transept.
  for s in (-1,1):
   p,q=((-9.774,-15.979),(-4.938,-15.983))if s<0 else ((5.167,-15.983),(9.977,-15.974))
   f=wall(m,p,q);g=f.swap(t)
   u=f.L*.478 if s>0 else f.L*.569
   W=[side_glass(u,2.64,91.242,100.133)]
   y1=102.126 if s<0 else 103.723;y2=103.723 if s<0 else 102.126
   elevation(f,g,y1,W,end=y2,dim=1.124)
   a=f.a if s<0 else f.b
   secondary(g,.644 if s<0 else f.L-.669,1.312,.893,102.331,105.861,94.648,True,85.769)
   target=(-9.763,-10.712)if s<0 else (9.971,-9.077)
   b=m.wall(xy(*target),a)if s<0 else m.wall(a,xy(*target))
   elevation(b,b.swap(t),102.175,[side_glass(b.L*.513,2.311,93.527,100.072,1,2)],base=91.78,footing=False,pipes=[.278 if s<0 else b.L-.313],dim=1.021)
   for k in [0,1]:b.block(b.L*k-.18,b.L*k+.18,91.972,102.094,-.389,.159,AS,.876,.206)
  f=wall(m,(9.881,-9.079),(19.194,-9.174));g=f.swap(t)
  elevation(f,g,102.283,[side_glass(2.801,2.826,94.012,100.492),side_glass(7.014,2.751,94.012,100.492)],base=92.241,footing=False,pipes=[4.718],dim=1.046)
  f=wall(m,(19.185,-9.171),(19.193,-13.894));g=f.swap(t)
  elevation(f,g,102.294,[side_glass(2.248,2.256,94.026,100.393,1,2)],base=91.843,footing=False,dim=1.11)
  f=wall(m,(19.19,-13.889),(30.011,-13.894));g=f.swap(t)
  elevation(f,g,102.256,[side_glass(2.163,2.705,92.03,99.643),side_glass(7.382,3.072,92.03,99.643)],pipes=[5.119],dim=1.145)
  secondary(g,4.299,1.221,1.191,102.146,105.971,94.247,True,85.814)
  a=face(t,f.a,g.angle-pi*.75,0,1.128)
  secondary(a,.563,1.129,1.638,102.132,106.124,94.832,True,86.149)
  aisle_roof(m,[(-32.563,-10.574),(-4.746,-10.574),(-4.746,-4.627),(-32.563,-4.627)],101.496,level=.517)
  aisle_roof(m,[(-9.614,-15.841),(-4.52,-15.841),(-4.52,-10.532),(-9.611,-10.532)],100.824,level=.264)
  aisle_roof(m,[(4.551,-15.812),(9.814,-15.812),(9.814,-8.918),(4.551,-8.918)],100.788,level=.313)
  aisle_roof(m,[(4.41,-9.013),(19.28,-9.013),(19.28,-4.649),(4.41,-4.649)],100.531,level=.492)
 with out.begin(path,'Turnpike  ·  octagonal stair turret and slipped cap')as m:stair_turret(m)
def south_aisles(out,path):
 with out.begin(path,'Parliament Square  ·  Preston, Holy Blood and Moray')as m,out.begin(path,'South side  ·  buttresses and spouts')as t:
  f=wall(m,(-19.361,13.162),(-32.748,13.393));g=f.swap(t)
  elevation(f,g,103.172,[side_glass(2.366,2.919,93.778,100.664),side_glass(6.681,2.817,93.778,100.664),side_glass(10.802,2.553,90.852,100.361,1,2)],pipes=[8.77],dim=1.058)
  f=wall(m,(-19.547,20.653),(-19.417,13.074));g=f.swap(t)
  elevation(f,g,103.245,[side_glass(3.511,2.681,94.068,100.644)],base=92.116,footing=False,dim=1.09)
  f=wall(m,(-8.91,20.657),(-19.557,20.654));g=f.swap(t)
  elevation(f,g,103.618,[side_glass(2.414,3.018,94.066,100.819),side_glass(7.619,3.104,94.066,100.819)],base=92.526,footing=False,pipes=[5.408],dim=1.081)
  for s in (-1,1):
   p,q=((8.894,24.302),(4.651,24.333))if s>0 else ((-4.96,24.409),(-8.934,24.43))
   f=wall(m,p,q);g=f.swap(t)
   W=[side_glass(f.L*(.457 if s<0 else .548),2.434,91.087,100.489,1,2)]
   Y=102.774 if s>0 else 104.037;Z=104.037 if s>0 else 102.774
   elevation(f,g,Y,W,end=Z,dim=1.078)
   k=f.b if s<0 else f.a
   a=face(t,k,f.angle-pi/2+(pi/4 if s<0 else -pi/4),0,1.123)
   secondary(a,.562,1.125,1.466,102.778,106.144,95.174,True,85.213)
   target=(8.89,20.056)if s>0 else (-8.924,20.632)
   b=m.wall(xy(*target),k)if s>0 else m.wall(k,xy(*target))
   elevation(b,b.swap(t),102.78,[],base=91.308,footing=False,pipes=[.34 if s>0 else b.L-.347],dim=1.143)
  # The Moray aisle was curtailed at its west end in Burn's restoration.
  f=wall(m,(19.726,20.019),(8.789,20.163));g=f.swap(t)
  elevation(f,g,103.048,[side_glass(2.214,2.92,93.195,100.68),side_glass(7.499,3.16,93.195,100.68)],base=91.106,footing=False,pipes=[5.29],dim=1.167)
  f=wall(m,(19.738,13.278),(19.726,20.018));g=f.swap(t)
  # Ogee entrance under a lantern oriel on the western return.
  c=f.L*.464
  door=head(c,88.396,2.158,92.288,1.064)
  elevation(f,g,103.036,[],extra=[door],footing=False,pipes=[.32],dim=1.081)
  foundation(g,0,c-1.216);foundation(g,c+1.216,f.L)
  secondary(g,1.161,1.084,1.043,102.791,105.721,94.879,False,85.381)
  a=face(t,g.b,g.angle-pi/4,0,1.191)
  secondary(a,.593,1.185,1.539,102.799,106.417,95.081,True,85.348)
  f=wall(m,(29.995,13.284),(19.738,13.278));g=f.swap(t)
  elevation(f,g,102.794,[side_glass(3.481,3.166,91.441,100.343),side_glass(8.141,2.336,91.441,99.998,1,2)],pipes=[5.886],dim=1.085)
  secondary(g,6.426,1.132,1.019,102.571,105.982,94.798,True,85.394)
  # Lower roof planes turn inward at the transept.
  aisle_roof(m,[(-4.45,13.134),(-32.592,13.177),(-32.568,4.909),(-4.454,4.803)],101.584,level=.467)
  aisle_roof(m,[(-4.443,20.599),(-19.406,20.507),(-19.409,12.978),(-4.615,12.979)],102.046,level=.537)
  aisle_roof(m,[(-4.52,24.267),(-8.758,24.267),(-8.746,20.491),(-4.517,20.512)],101.851,level=.327)
  aisle_roof(m,[(19.621,19.922),(4.451,19.999),(4.452,13.081),(19.646,13.082)],101.839,level=.522)
  aisle_roof(m,[(8.742,24.197),(4.41,24.201),(4.406,19.932),(8.739,19.91)],101.924,level=.348)
def aisle_build(out,parent):
 path=out.group(parent+' / Chapels and aisles','The late-Gothic outer skin steps around a group of chapels and aisle extensions, with a pair of blind niches towards Parliament Square.')
 east_west(out,path)
 north_aisles(out,path)
 south_aisles(out,path)
