"""Independent deep shopfronts. Each tenancy has a working sill, reveal, recessed
doorway, cornice, plinth, display window box and optional lamps and proscenium.
All fixtures are returned in depth including the narrow steel side lights.
"""
from publican import *
from dataclasses import dataclass
@dataclass
class Store:
 title:str
 paint:str
 goods:str
 number:str=''
 font:str='roman'
 text:str='pub_ticket'
 position:float=.5
 leaves:int=1
 panes:int=1
 dentils:bool=False
 drop:float=.664
 lights:int=0
 transom:float=.478
 fascia:str=''
 scale:float=1.
 depth:float=.638
 canopy:bool=False
 roomdepth:float=0.
 width_factor:float=1.
def architrave(f,l,r,z,h,ma,board=None,d=.133,detail=True):
 W=r-l
 fascia=board or ma
 f.block(l,r,z,h,-.283,d,fascia)
 for sign,y in [(1,h),(-1,z)]:
  f.block(l-.014,r+.014,y-.042,y+.038,d-.082,d+.039,ma)
  f.rod((l,d+.041,y-sign*.046),(r,d+.041,y-sign*.046),.012,ma,7)
 f.section(l-.03,r+.025,[(d-.107,h-.017),(d+.039,h-.016),(d+.063,h+.052),(d+.134,h+.077),(d+.141,h+.095),(d+.217,h+.117),(d+.224,h+.153),(d+.218,h+.173),(d-.112,h+.174)],ma)
 f.section(l-.053,r+.045,[(d-.241,h+.152),(d+.268,h+.132),(d+.268,h+.153),(d-.241,h+.205)],'zinc')
 if detail:
  n=max(6,round(W/.134))
  for u in seq(l+.077,r-.077,n):f.block(u-.038,u+.037,h-.027,h+.062,d-.019,d+.091,ma)
def pilaster(f,x,z,h,w,ma,d=.116,rich=1):
 l=x-w*.5;r=x+w*.5
 f.block(l,r,z-.541,h,-.348,d,ma)
 f.block(l-.034,r+.034,z-.431,z+.236,-.265,d+.064,ma)
 f.block(l-.021,r+.022,z+.236,z+.291,-.077,d+.049,ma)
 f.block(l-.014,r+.016,h-.173,h-.109,-.056,d+.046,ma)
 f.block(l-.034,r+.036,h-.104,h-.008,-.136,d+.086,ma)
 if rich:
  f.windowframe(x,z+.419,w*.748,h-z-.731,.024,d-.009,d+.021,ma)
  for u in [l+.026,r-.026]:f.rod((u,d+.016,z+.294),(u,d+.016,h-.158),.017,ma,7)
  f.block(l-.026,r+.029,h+.033,h+.392,-.142,d+.167,ma)
  carved_roundel(f,x,d+.167,h+.214,min(.144,w*.393),ma,9)
  f.block(l-.037,r+.033,h+.418,h+.483,-.126,d+.182,ma)
def tradedoor(f,x,z,w,h,ma,leaves=1,number='',font='roman',threshold=True,plaque=True):
 a=x-w/2;b=x+w/2;H=min(z+2.174,h-.074)
 if threshold:
  f.block(a-.041,b+.045,z-.586,z,-.315,.231,'step',.804,.11)
  f.block(a,b,z-.006,z+.016,-.163,.146,'pub_brass')
 f.windowframe(x,z,w,h-z,.076,-.164,-.013,ma)
 if H<h-.131:
  f.block(a,b,H-.04,H+.084,-.138,.064,ma)
  f.panel(a+.033,b-.032,H+.023,h-.04,-.081,'shopglass')
  if number:f.sign(number,x,.075,(H+h)/2,w*.403,min(.167,(h-H)*.486),'pub_ticket',font=font)
 for k in range(leaves):
  l=a+.073+(w-.146)*k/leaves;r=a+.073+(w-.146)*(k+1)/leaves
  c=(l+r)*.5
  f.windowframe(c,z+.018,r-l-.007,H-z-.026,.084,-.219,-.043,ma)
  f.block(l,r,z+.009,z+.532,-.213,-.068,ma)
  f.windowframe(c,z+.116,r-l-.203,.328,.029,-.085,-.031,ma)
  f.block(l,r,z+.494,z+.574,-.17,-.024,ma)
  f.windowframe(c,z+.558,r-l-.138,H-z-.629,.032,-.107,-.023,ma)
  f.panel(l+.069,r-.07,z+.477,H-.051,-.109,'shopglass')
  f.block(l+.031,r-.034,z+.033,z+.113,-.067,-.038,'pub_brass')
  u=r-.093 if k==0 else l+.102
  f.rod((u,.051,z+.778),(u,.051,z+1.277),.016,'pub_brass',8)
  for v in [z+.781,z+1.271]:
   f.rod((u,-.068,v),(u,.051,v),.015,'pub_brass',8)
   f.rod((u,-.047,v),(u,-.005,v),.03,'brass',8)
  if k>0 or not plaque:continue
  f.rod((c,.012,z+1.791),(c,.023,z+1.791),.016,'brass',6)
  for side in [-1,1]:f.rod((c,.022,z+1.793),(c+.159*side,.019,z+1.612),.004,'rail',4)
  f.block(c-.175,c+.175,z+1.462,z+1.606,-.003,.016,'pub_blackboard')
  f.windowframe(c,z+1.471,.331,.129,.009,.01,.018,'pub_ticket')
  f.sign('OPEN',c,.023,z+1.538,.207,.068,'ivory',font='roman',extrude=.002)
def display(f,l,r,z,h,ma,n=1,transom=.519,sill=.448,rich=1):
 if r-l<.142:return
 w=r-l;v=z+sill
 f.block(l,r,z-.865,z+.086,-.413,.124,'granite')
 f.block(l,r,z+.078,v,-.298,.072,ma,.907,.143)
 f.block(l-.016,r+.016,v-.076,v,-.311,.118,ma)
 f.block(l-.009,r+.011,v-.004,v+.008,-.063,.136,'zinc')
 if sill>.286:
  for i in range(max(1,round(w/1.32))):
   W=w/max(1,round(w/1.32));c=l+W*(i+.5)
   f.windowframe(c,z+.137,max(.096,W-.111),sill-.229,.024,.066,.092,ma)
   if rich and W>.634:
    f.block(c-.151,c+.151,z+.196,z+.287,.074,.089,'iron')
    for u in range(5):f.block(c-.147,c+.147,z+.203+.018*u,z+.21+.018*u,.087,.094,'graphite')
 framed_glass(f,l,r,v,h,n,ma,'shopglass',-.044,False,[h-transom]if transom>.0 else None)
 f.windowframe((l+r)/2,v,w,h-v,.044,-.067,.083,ma)
 for u in seq(l,r,n):
  f.block(u-.022,u+.023,v,h,-.063,.067,ma)
  f.rod((u,.069,v),(u,.069,h),.018,ma,7)
 if transom>0:
  f.block(l,r,h-transom-.034,h-transom+.051,-.116,.068,ma)
  f.rod((l,.076,h-transom+.013),(r,.076,h-transom+.013),.015,ma,6)
  if rich:
   for u in seq(l,r,max(1,round(w/.443)))[1:-1]:f.block(u-.016,u+.016,h-transom+.043,h-.016,-.068,.024,ma)
def shell(f,l,r,z,h,D,ma='pub_tavern',floor='pub_butcher',ceil='canvas'):
 # Rendered from either side of a projecting door casing.
 f.block(l-.058,r+.046,z-.54,z,-D,.063,floor)
 f.block(l-.026,r+.037,h-.019,h+.184,-D,.035,ceil)
 f.block(l-.035,r+.035,z-.112,h+.06,-D-.081,-D,ma)
 for a in [l,r]:f.block(a-.039,a+.038,z-.113,h+.088,-D,-.025,ma)
def lettering(f,title,x,z,w,h,ink,font='roman',d=.154):
 if not title:return
 f.sign(title,x,d,z,w,h,ink,font=font,extrude=.014,tracking=1.089)
def pierlight(f,x,z,d=.597,ma='iron',lit=True):
 f.rod((x,.112,z),(x,.188,z),.063,ma,11)
 f.m.pipe([f.pos(x,y,z+v)for y,v in [(.141,0),(.236,.055),(.325,.167),(.433,.207),(d-.083,.183),(d-.015,.137),(d,.013)]],.018,ma,7)
 f.m.lathe(f.at(x,d),[(z+v,w)for v,w in [(-.093,.132),(-.064,.121),(-.046,.069),(0,.054),(.052,.026)]],ma,13)
 f.m.cyl(f.at(x,d),z-.098,z-.092,.124,'lampglow'if lit else 'pewter',13)
 if lit:f.m.out.light(f.m.path,'Fascia wash',f.pos(x,d,z-.147),[1,.644,.33],8,.073)
def haberdasher(f,l,r,z,h,cloth=False):
 R=rng('tartan',f.a,l,z)
 n=max(1,round((r-l)/.729))
 for k in range(4):
  y=z+.327*k
  f.block(l,r,y-.054,y,.021,.476,'pub_elm')
  for x in range(n):
   c=l+(r-l)*(x+.5)/n
   for i in range(R.randint(2,4)):
    a=y+.071*i;w=R.uniform(.162,.256)
    col=R.choice(['pub_rose','claret','forest','navy','pub_jade','pub_ivory','pub_azure','pub_sienna','pub_oat','blackroom','pub_dusk'])
    f.block(c-w,c+w,a,a+.065,.11,.403,col)
    f.rod((c-w,.403,a+.032),(c+w,.403,a+.032),.033,col,6)
    f.block(c-w*.45,c-w*.15,a,a+.067,.391,.438,'ivory')
 if h<z+2.241:return
 y=h-.191
 f.rod((l,.19,y),(r,.19,y),.022,'pub_brass',9)
 for x in seq(l+.123,r-.125,max(1,round((r-l-.248)/.263))):
  a=z+R.uniform(1.167,1.593);k=R.uniform(.121,.227)
  col=R.choice(['pub_rose','claret','forest','navy','pub_ink','pub_cream','pub_azure','pub_toffee','pub_smoke'])
  border=R.choice(['pub_ticket','pub_sage','ivory','pub_cream','pub_ink'])
  f.block(x-k*.5,x+k*.5,a,y,.181,.248,col)
  f.rod((x-k*.5,.211,y),(x+k*.5,.211,y),.038,col,8)
  for u in [-.373,.377]:
   f.block(x+u*k-.008,x+u*k+.008,a,y,.246,.251,border)
  for v in [a+.043,a+.063,a+.168,y-.251]:f.block(x-k*.5,x+k*.5,v,v+.009,.247,.252,border)

def trinkets(f,l,r,z,h,theme='gifts',seed=0):
 R=rng('display',f.a,l,seed)
 w=r-l
 n=max(1,round(w/.488))
 for i in range(n):
  x=l+w*(i+.5)/n;W=w/n
  if W<.154:return
  if theme in ('jewels','cigar'):
   for side in [1,-1]:
    y=z+.09*(side+1)
    f.block(x-W*.472,x+W*.472,y,y+.057,.044+.115*side,.317+.134*side,'pub_stain')
    f.block(x-W*.457,x+W*.457,y+.048,y+.066,.051+.12*side,.312+.123*side,'pub_cream')
    for k in range(6):
     u=x-W*.408+W*k*.154
     if theme=='cigar':
      f.rod((u,.08+.12*side,y+.092),(u,.304+.12*side,y+.092),.022,'pub_porter',7)
      f.rod((u,.104+.12*side,y+.092),(u,.125+.12*side,y+.092),.024,'pub_ticket',7)
     else:
      f.m.pipe([f.pos(u+.027*cos(a),.099+.146*side+.043*sin(a),y+.071)for a in seq(0,tau,8)[:-1]],.004,'pub_gilt',4,True)
      f.m.ball(f.pos(u+.021,.141+.146*side,y+.084),.014,'chrome',7,4)
  elif theme in ('cafe','bakery','food'):
   p=f.at(x,.131)
   f.m.cyl(p,z,z+.021,.417*W,'ivory',11)
   for k in range(4):f.m.ball((*xyplus(p,k*pi/2,W*.238),z+.071),.143*W,'ochrewood',9,5,rz=.103*W)
  else:
   for k in range(2):
    u=x+(-.121 if not k else .119)*min(1,W/.453)
    v=R.uniform(.121,.292)
    a=R.choice(['pub_green','claret','navy','pub_cream','pub_jade','pub_crimson','pub_coal','pub_cafe'])
    f.block(u-.095,u+.095,z,z+v,.062,.289,a)
    f.block(u-.052,u+.052,z+v*.138,z+v*.792,.289,.295,R.choice(['paper','pub_ticket','pub_cream']))
    f.block(u-.065,u+.065,z+v*.422,z+v*.463,.294,.299,a)
   if i%3==1:f.m.ball(f.pos(x,.16,z+.333),.091,'skyglass',10,6,rz=.095)
  f.block(x-.044,x+.044,z-.027,z+.021,.376,.394,'paper')
def merchandise(f,fronts,w,z,h,D,opt,detail=1):
 kind=opt.goods;R=rng(kind,f.a)
 if kind=='none':return
 h1=h-.21
 a=f.sub(0,w,-D+.16)
 if kind=='books' or kind=='off':
  drinks(a,.183,w-.218,z+.124,min(2.42,h1-z-.143),6,.42,'books' if kind=='books'else 'bar',12 if kind=='books'else 6,0)
 elif kind in ('gifts','cloth','bag','garment','tour'):
  haberdasher(a,.234,w-.219,z+.13,h1)
 elif kind in ('cafe','bakery','food','dining','bar','jewels','cigar'):
  h0=z+.892
  f.block(.173,w-.207,z,h0,-D+1.071,-D+1.612,'pub_tavern')
  f.block(.089,w-.128,h0-.014,h0+.097,-D+.949,-D+1.715,'pub_elm')
  f.block(.123,w-.166,h0-.206,h0-.168,-D+1.629,-D+1.661,'pub_brass')
  if kind in ('bar','dining'):
   drinks(a,.29,w-.247,z+.811,min(h1-z-.7,1.889),4,.43,'bar',6,0)
  else:
   for k in range(3):
    y=z+1.122+.459*k
    a.block(.249,w-.243,y-.059,y,.026,.38,'pub_tavern')
    a.block(.284,w-.281,y-.062,y-.044,.082,.29,'pearl')
    trinkets(a,.345,w-.347,y,y+.416,kind,k)
  for k in range(max(2,round(w/1.361))):
   u=(k+.5)*w/max(2,round(w/1.361))
   if kind in ('bar','dining','cafe'):lantern(f.m,f.at(u,-D+1.357),h0+.117,.244)
 else:
  a.block(.267,w-.271,z+.223,h1,.154,.181,'pub_blackboard')
  a.sign(opt.title,w*.5,.196,z+1.68,w*.62,.183,'pub_ticket',font=opt.font)
 for k,(l,r)in enumerate(fronts):
  x=(l+r)*.5
  if r-l<.475:continue
  if kind=='supper':
   if r-l>1.01:pendant(f.m,f.at(x,-1.046),h-.737,h+.031,.167,'pub_copper','amber',11)
   continue
  if kind in ('dining','cafe','bar'):
   if r-l>.926:
    table(f,x,-1.16,z,.297,.748,'pub_butcher')
    for u in [-1,1]:seat(f,x+u*.441,-1.174,z,u*pi*.467,'pub_elm','pub_coal','iron')
    lantern(f.m,f.at(x,-1.16),z+.748,.213,'iron','amber',1.5)
  else:
   y=z+.625
   f.block(l+.048,r-.051,z-.04,y,-.713,-.15,opt.paint)
   f.block(l+.018,r-.022,y-.013,y+.038,-.788,-.11,'pub_tavern')
   c=f.sub(0,w,-.564)
   if kind=='cloth':haberdasher(c,l+.07,r-.079,y+.041,z+2.383)
   elif kind=='books':drinks(c,l+.083,r-.082,y+.038,1.129,3,.387,'books',11,0)
   else:trinkets(c,l+.067,r-.074,y+.052,h1,kind)
   if kind in ('jewels','cigar','gifts','tour'):
    c.block(l+.014,r-.009,z+1.144,z+1.175,-.06,.339,'pub_brass')
    trinkets(c,l+.067,r-.07,z+1.174,h1,kind,19)
    for u in [l+.056,r-.062]:f.m.cyl(f.at(u,-.579),y,h1,.013,'pub_brass',7)
  if detail:
   pendant(f.m,f.at(x,-.815),h-.461,h+.028,.126,'pub_brass',R.choice(['amber','pearl']),R.randint(5,19))
 if detail:
  f.m.out.light(f.m.path,'Trade windows',f.pos(w*.51,-D*.519,h-.348),[1,.536,.279],min(76,12*w),.295,f.pos(w*.475,-D+.203,z+1.39),(min(2.777,w*.587),.482))
def tenancy(f,l,r,z,h,opt,inside=None,detail=1):
 # Installed in a real opening. Will not seal a passage behind neighbouring units.
 f=f.sub(l,r)
 w=f.L;ha=h-opt.drop;D=opt.roomdepth or (4.46 if detail else 2.969)
 b=f.swap(inside)if inside else f
 wood=opt.paint;R=rng(opt.title,f.a)
 pier=.281 if w>=4.176 else .211 if w<3.474 else .239
 rich=int(detail>0)
 x=min(w-pier-.513,max(pier+.512,w*opt.position))
 door_width=min(1.527 if opt.leaves==2 else 1.124,(w-pier*2)*.588)
 left=max(pier-.007,x-door_width/2);right=min(w-pier+.007,x+door_width/2)
 if left-pier<.469:left=pier
 if w-right-pier<.469:right=w-pier
 if right-left<.728:right=min(w-pier,left+.764)
 x=(left+right)*.5
 shell(b,.035,w-.035,z,ha,D,'pub_tavern' if opt.goods not in ('tour','gifts','cafe')else 'pub_toffee')
 architrave(f,.034,w-.037,ha,h,wood,opt.fascia or wood,.134,opt.dentils)
 for u in [pier*.482,w-pier*.482]:pilaster(f,u,z,ha,pier,wood,.139,rich)
 # Projecting or recessed door, with glazed or timber splays.
 q=opt.depth
 a=left+.049;c=right-.049
 f.block(left-.018,right+.018,z-.317,z+.016,-q-.067,.024,'step')
 f.block(left-.056,right+.055,z-.704,z-.086,-.136,.238,'granite')
 f.block(left-.025,right+.025,z+.016,z+.026,-q-.072,.067,'graphite')
 trades=f.sub(0,w,-q)
 tradedoor(trades,x,z+.019,c-a,ha+.012,wood,opt.leaves,opt.number,opt.font,False)
 for u in [left,right]:
  f.block(u-.048,u+.048,z-.117,ha,-q-.114,.109,wood)
  f.rod((u,.104,z+.111),(u,.104,ha-.052),.024,wood,8)
 f.block(left-.028,right+.028,ha-.014,ha+.035,-q-.167,.024,wood)
 fronts=[]
 for m,n in [(pier-.02,left-.03),(right+.03,w-pier+.02)]:
  if n<m+.188:continue
  fronts.append((m,n))
  display(f,m,n,z,ha,wood,opt.panes if n-m>1.26 else 1,opt.transom,.47,rich)
 gap=pier+.139 if rich else .154
 lettering(f,opt.title,w*.5,ha+opt.drop*.498,(w-gap*2)*opt.width_factor,max(.068,opt.scale*min(.314,opt.drop*.509)),opt.text,opt.font)
 if opt.number and w>5.64:
  for u in [.459,w-.464]:f.sign(opt.number,u,.159,ha+opt.drop*.516,.319,.169,opt.text,font=opt.font)
 if opt.lights>0:
  for u in seq(.525,w-.526,opt.lights+1)[1:-1]:pierlight(f,u,h+.071,.622,'rail',True)
 if opt.canopy:
  awning(f,.131,w-.147,ha-.033,1.419,.337,wood,.243)
  f.sign(opt.title,w*.5,1.442,ha-.487,w*.637,.152,opt.text,font=opt.font)
 if opt.goods!='none':merchandise(b,fronts,w,z,ha,D,opt,detail)
