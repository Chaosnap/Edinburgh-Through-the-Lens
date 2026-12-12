"""Waverley Bridge · cast iron light standards.
Pitched opal shades, hollow rim, crown, weathered rails and pierced leaf bracket.
The local axes of each standard are along the arm and down the roadway.
"""
from craft import *
from earthworks import walk,grade
def lamp_positions():
 # Survey ids WRMxx. On the steeper deck, street-level positions supersede the
 # coarse map centroid. Correct for the sheared, off-centre lamp heads, leaving
 # both the kerb and pedestrian through route clear.
 return [(10,-4.611,59.197,0),(9,10.078,58.766,pi),
         (8,-4.887,89.471,0),(7,8.092,89.183,pi),
         (6,-5.849,134.57,0),(5,8.972,134.63,pi),
         (4,-6.184,163.142,0),(3,8.443,161.975,pi),
         (2,-9.365,174.174,.072),(12,-4.841,16.694,0),(11,11.344,16.11,pi),
         (14,-6.257,-12.883,0),(13,11.806,-12.198,pi)]
def iron(m,p,z,profile,ma='bridge_column',n=18):
 m.lathe(p,[(z+h,r)for h,r in profile],ma,n,phase=pi/n)
def fluted(m,p,z,za,zb,w,a,ma='bridge_column',ridges=12):
 # Segmented concave channels catch diffuse light even in the rain.
 rings=[]
 for top,r in [(za,w),(zb,a)]:
  row=[]
  for i in range(ridges):
   for t,u in [(0,1.),(.177,.995),(.281,.949),(.521,.919),(.756,.943),(.883,.988)]:
    angle=tau*(i+t)/ridges
    row.append((p[0]+r*u*cos(angle),p[1]+r*u*sin(angle),top+z))
  rings.append(row)
 m.shell(rings,ma)
def passband(m,p,z,d,r,ma='bridge_columnridge',n=24):
 iron(m,p,z,[(d-.014,r*.956),(d-.012,r),(d-.005,r*1.045),(d+.005,r*1.045),(d+.012,r),(d+.014,r*.956)],ma,n)
def standard(m,p,z):
 n=12
 iron(m,p,z,[(-.073,.19),(.035,.19),(.059,.179),(.097,.176),(.118,.173),(.123,.157),(.151,.153),(.173,.163),(.192,.164),(.209,.146),(.246,.126),(.283,.118)],'bridge_base',8)
 iron(m,p,z,[(.268,.118),(.281,.131),(.327,.135),(.343,.127),(.371,.127),(.39,.119),(1.582,.118),(1.617,.129),(1.649,.13),(1.67,.12)],'bridge_base',8)
 for k in range(8):
  q=xyplus(p,(k+.5)*pi/4,.113)
  m.cyl(q,z+.34,z+1.664,.011,'bridge_columnridge',7)
 # A single inspection hatch sits above the base, cast with the column.
 t=m.wall(p,xyplus(p,0,1))
 t.block(-.058,.058,z+.42,z+.813,.106,.124,'bridge_pitch')
 t.block(-.052,.052,z+.431,z+.808,.121,.13,'bridge_column')
 for h in [.455,.793]:t.rod((0,.129,z+h),(0,.134,z+h),.007,'bridge_bolt',6)
 for a in [pi/4+i*pi/2 for i in range(4)]:
  q=xyplus(p,a,.162)
  m.cyl(q,z+.062,z+.085,.017,'bridge_bolt',6)
 iron(m,p,z,[(1.643,.131),(1.679,.145),(1.703,.139),(1.732,.134),(1.761,.14),(1.788,.151),(1.823,.151),(1.872,.151),(1.896,.137),(1.933,.129),(1.951,.138),(1.996,.14),(2.022,.132),(2.053,.12),(2.096,.108),(2.162,.101)],'bridge_column',16)
 for h,r in [(1.659,.14),(1.805,.154),(1.875,.15),(1.99,.144),(2.137,.124)]:passband(m,p,z,h,r)
 fluted(m,p,z,2.114,3.117,.109,.101)
 iron(m,p,z,[(3.084,.106),(3.111,.12),(3.134,.127),(3.157,.127),(3.185,.116),(3.211,.119),(3.244,.114),(3.294,.112)],'bridge_columnridge',16)
 fluted(m,p,z,3.252,6.712,.094,.076,'bridge_column',14)
 for a in [i*pi/2 for i in range(4)]:
  q=xyplus(p,a,.112)
  m.ball((*q,z+3.169),.017,'bridge_columnridge',8,5)
  m.cyl(q,z+3.134,z+3.149,.021,'bridge_columnhead',8)
 iron(m,p,z,[(6.683,.081),(6.706,.104),(6.73,.111),(6.754,.124),(6.766,.127),(6.792,.118),(6.822,.105),(6.864,.107),(6.89,.094),(6.973,.086),(7.005,.078),(7.052,.076),(7.081,.083),(7.13,.065),(7.164,.054)],'bridge_columnhead',20)
 for h,r in [(6.768,.1245),(6.819,.109),(6.876,.103),(6.995,.087),(7.062,.081)]:passband(m,p,z,h,r,'bridge_columnhead',22)
 fluted(m,p,z,7.12,7.903,.054,.051,'bridge_columnhead',8)
 for h,r in [(7.235,.065),(7.679,.063),(7.739,.068),(7.89,.061)]:passband(m,p,z,h,r,'bridge_columnhead',18)
 iron(m,p,z,[(7.873,.057),(7.9,.077),(7.916,.079),(7.928,.07),(7.934,.061),(7.963,.058),(7.989,.066),(8.019,.079),(8.059,.078),(8.096,.063),(8.129,.039),(8.153,.029),(8.164,.024),(8.197,.022)],'bridge_columnhead')
 # Cap formed as a small acorn with sepal points.
 for i in range(7):
  angle=tau*i/7
  a=xyplus(p,angle,.065);b=xyplus(p,angle,.078);c=xyplus(p,angle,.046)
  m.pipe([(*a,z+8.031),(*b,z+8.072),(*c,z+8.14)],.01,'bridge_columnridge',6)
 m.ball((*p,z+8.214),.032,'bridge_columnridge',12,7)
 m.lathe(p,[(z+8.215,.028),(z+8.237,.021),(z+8.275,.004)],'bridge_columnhead',10)
def metal_leaf(t,x,y,r,a,ma='bridge_columnhead'):
 P=[]
 for u,v in [(0,-.037),(.196,-.241),(.489,-.316),(.462,-.172),(.831,-.201),(.696,-.066),(1,.0),(.726,.086),(.821,.203),(.451,.17),(.512,.33),(.172,.24),(0,.057)]:
  P.append((x+r*(u*cos(a)-v*sin(a)),y+r*(u*sin(a)+v*cos(a))))
 t.extrusion(P,-.016,.016,ma)
 for sign in [-1,1]:
  t.rod((x,.017*sign,y),(x+.89*r*cos(a),.017*sign,y+.89*r*sin(a)),.0056,'bridge_columnridge',6)
def whorl(t,x,z,r,a,spin=1,ma='bridge_columnhead',lead=None):
 # Tapered iron C-scroll, rounded on both faces, not a texture.
 points=[]
 for u in seq(0,1,22):
  A=a+spin*1.74*pi*u
  points.append((x+r*(1-.815*u)*cos(A),z+r*(1-.815*u)*sin(A)))
 if lead:points.insert(0,lead)
 t.tube(points,0,.0134,ma,7)
 t.rod((points[-1][0],-.027,points[-1][1]),(points[-1][0],.027,points[-1][1]),.0176,'bridge_columnridge',9)
def pierced(m,p,z):
 t=m.wall(p,xyplus(p,0,1))
 ma='bridge_columnhead'
 t.block(0,.921,z+7.68,z+7.75,-.046,.046,ma)
 t.block(.038,.861,z+7.746,z+7.759,-.053,.053,'bridge_columnridge')
 t.block(.024,.872,z+7.672,z+7.69,-.051,.051,'bridge_columnridge')
 t.block(.038,.064,z+7.191,z+7.712,-.036,.036,ma)
 t.block(.803,.898,z+7.629,z+7.71,-.042,.042,ma)
 # Curvilinear, pierced cast-iron fin, reinterpreted from the Victorian photograph.
 t.tube([(.038,z+7.111),(.054,z+7.249),(.091,z+7.33),(.141,z+7.397),(.207,z+7.465),(.313,z+7.546),(.462,z+7.625),(.603,z+7.659),(.737,z+7.688)],0,.014,ma,8)
 whorl(t,.169,z+7.547,.112,1.598,1,ma,(.281,z+7.677))
 whorl(t,.288,z+7.477,.112,-1.844,1,ma,(.141,z+7.348))
 whorl(t,.396,z+7.531,.085,-2.736,1,ma,(.309,z+7.417))
 whorl(t,.105,z+7.363,.063,.542,1,ma,(.17,z+7.281))
 whorl(t,.339,z+7.644,.061,-1.937,1,ma,(.168,z+7.655))
 whorl(t,.244,z+7.575,.053,2.095,-1,ma,(.146,z+7.657))
 whorl(t,.454,z+7.63,.036,-.96,1,ma,(.442,z+7.625))
 whorl(t,.114,z+7.233,.041,1.24,-1,ma,(.093,z+7.331))
 metal_leaf(t,.208,z+7.621,.071,-.792)
 metal_leaf(t,.121,z+7.449,.082,-.324)
 t.tube([(.052,z+7.572),(.093,z+7.659),(.175,z+7.655),(.245,z+7.632),(.288,z+7.559)],0,.009,'bridge_columnridge',6)
 metal_leaf(t,.296,z+7.496,.189,-.753)
 metal_leaf(t,.205,z+7.372,.139,-1.089)
 metal_leaf(t,.422,z+7.563,.14,-.446)
 metal_leaf(t,.568,z+7.693,.124,-1.17)
 metal_leaf(t,.058,z+7.29,.173,-1.087)
 for x,h,r in [(.046,7.722,.029),(.083,7.688,.0175),(.841,7.709,.023),(.057,7.264,.018),(.108,7.652,.019),(.816,7.64,.018)]:
  t.rod((x,-.059,z+h),(x,.059,z+h),r,'bridge_columnridge',10)
def bowl(m,p,z):
 p=(p[0]+.886,p[1]);ma='bridge_columnhead'
 iron(m,p,z,[(7.391,.075),(7.416,.073),(7.447,.068),(7.481,.081),(7.502,.093),(7.539,.074),(7.571,.059),(7.676,.057),(7.718,.075),(7.75,.072),(7.778,.052),(7.797,.048),(7.806,.055),(7.823,.051),(7.853,.041),(7.883,.028),(7.923,.008)],ma)
 for x,h,r in [(0,7.531,.081),(0,7.708,.082),(0,7.747,.078)]:passband(m,p,z,h,r,'bridge_columnridge',20)
 # Bell cap in two materials, separate rolled lip and visible underside.
 iron(m,p,z,[(7.136,.335),(7.148,.319),(7.168,.26),(7.205,.218),(7.293,.171),(7.333,.155),(7.359,.157),(7.379,.137),(7.392,.087),(7.428,.084)],ma,34)
 iron(m,p,z,[(6.984,.414),(7.009,.406),(7.027,.388),(7.101,.3),(7.116,.296),(7.143,.304),(7.16,.292),(7.162,.234)],'bridge_shade',34)
 passband(m,p,z,7.126,.308,'bridge_columnhead',34)
 passband(m,p,z,6.984,.407,'bridge_inner',34)
 iron(m,p,z,[(6.97,.279),(6.973,.406),(6.982,.417)],'bridge_inner',34)
 iron(m,p,z,[(6.941,.234),(6.957,.247),(6.973,.252)],'bridge_shade',32)
 # Slightly flattened opaline lower hemisphere.
 profile=[(6.958-.192*cos(a),.239*sin(a))for a in seq(.0003,pi*.5,9)]
 iron(m,p,z,profile,'bridge_opal',32)
 m.cyl(p,z+6.764,z+6.773,.034,'bridge_shade',12)
 for i in range(4):
  q=xyplus(p,pi*.25+pi*.5*i,.295)
  m.ball((*q,z+7.097),.022,'bridge_columnhead',7,5)
def main(out,path):
 h=out.group(path+' / The standards','Fluted iron standards and bracketed pendant lights. Centres adjusted from OSM WRM references to match the carriageway and original photograph.')
 first=True
 for idx,x,y,a in lamp_positions():
  z=walk(x,y)
  name=f'WRM {idx:02d}'
  for title,f in [('Fluted iron standard',standard),('Leaf scroll bracket',pierced),('Enamel and opal lamp',bowl)]:
   token='WRM '+title
   if first:
    with out.begin(h,name+' · '+title,origin=(x,y,z),prototype=token) as m:f(m,(x,y),z)
   else:out.repeat(h,name+' · '+title,token,(x,y,z),a)
  first=False
