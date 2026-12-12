"""The north face of the Supreme Courts, as seen around the Mercat Cross.
OSM 9376435 gives the axis of the portico. The position of the eaves and
the two ridges were refined against the 0.5 m NT27SE surface model.
Only the four eastern lights, the sphinx bay and the portico enter this set.
"""
from uppermile_fabric import *
from uppermile_civic import rustication
from flagwave import fabric
from stone import voussoirs
from earthworks import paving,pavement

END=4.124
PORCH=15.276
SPAN=14.358
L=PORCH+SPAN
D=3.369
SILL=91.756
FLOOR=86.816
CORNICE=99.655
CENTRE=(L+PORCH)*.5
COLUMNS=seq(PORCH+.543,L-.543,5)

def frame(m):
 # The advanced colonnade in the surface model is slightly north and west
 # of its mapped line. Keep the surveyed bearing through the whole section.
 g=polygon(-9376435)
 a,b=min(zip(g.exterior.coords,g.exterior.coords[1:]),
         key=lambda x:dist(x[0],(-7.707,385.122))+dist(x[1],(6.341,384.384)))
 f=m.wall(a,b)
 return m.wall((-22.235,388.450),(-22.235+f.ux*L,388.450+f.uy*L))

def foot(f):
 # Finish the small apron at the existing paving boundary. Apart from the
 # rear return, which sits over a sharp fall, the yard is almost level.
 m=f.m
 court=Polygon([(-25.68,374.88),(7.428,374.88),f.at(L,-.52),f.at(0,-.52)])
 def yard(x,y):
  t=min(1,max(0.,(y-374.98)/6.418))
  return (grade(x,375)+.107)*(1-t)+t*86.609
 paving(m,court.difference(pavement),yard,'tar',.982,side='kerb',depth=1.11)
 f.block(.027,L-.031,74.0,FLOOR-.201,-8.245,-.221,'courses',.77,.287)
 # Two steps return the full depth of the projecting portico.
 for a,b,d in [(0,END,.365),(END,PORCH,0),(PORCH,L,D)]:
  f.block(a,b,85.319,FLOOR-.145,-.728,d+.827,'step',.799,.294)
  f.block(a,b,FLOOR-.181,FLOOR,-2.68,d+.316,'step',.85,.24)
 for i in range(2):
  f.block(PORCH-.722+i*.426,PORCH+.113,FLOOR-.409+i*.18,
          FLOOR-.145+i*.144,-.2,D+.812-i*.519,'step',.807,.251)
 # Solid rear volume, soffit and two actual end returns.
 f.block(.033,L-.038,FLOOR-.238,91.183,-8.264,-2.463,'courses',.742,.257)
 f.block(.023,L-.022,91.122,100.204,-8.25,-.698,'courses',.895,.126)
 f.block(.0,L,90.915,91.511,-2.536,-.071,'dressdark',.701,.199)
 f.block(PORCH,L,90.919,91.438,-.084,D-.127,'dressdark',.725,.226)
 for l,r in [(0,.39),(L-.36,L)]:
  f.block(l,r,FLOOR-.213,100.207,-8.256,-.084,'courses',.917,.171)

def inner(f,u,entry):
 # Timber doors and fanlights are on the inside wall of the covered walk.
 low=FLOOR+.018
 top=89.301
 a=1.49
 f.block(u-a/2-.079,u+a/2+.079,low-.092,top,-.113,.035,'blackwood' if entry else 'glass',.753,.199)
 f.windowframe(u,low,a,top-low,.084,-.023,.118,'ink' if entry else 'sash',.746,.184)
 f.block(u-.039,u+.039,low,top,.004,.111,'ink' if entry else 'sash',.825,.108)
 if not entry:
  for y in seq(low,top,4)[1:-1]:f.block(u-.691,u+.691,y-.026,y+.027,-.023,.075,'sash',.863,.126)
 else:
  for x in [u-.33,u+.33]:
   for y in [low+.216,low+1.082]:f.windowframe(x,y,.47,.731 if y<low+.6 else 1.152,.064,.006,.079,'blackwood')
 fan=arc(u,top,.756,12)
 f.extrusion(fan,-.112,.064,'glass',.707,.088)
 f.tube(fan,.089,.079,'dress',6)
 for j in fan[2:-1:2]:f.beam((u,top),j,.06,.127,.047,'ink'if entry else 'sash')

def arcade(f,n,inset=.0):
 # All openings go right through the front row of the loggia. Clipped
 # bosses stop below the separate radial stones and the impost returns.
 pitch=(f.L-inset*2)/n
 cen=row(f.L-inset*2,n,inset)
 head=89.293
 rad=.892
 cuts=[Polygon(arcwindow(x,FLOOR-.212,rad*2,head,n=13))for x in cen]
 f.poly(box(0,FLOOR-.072,f.L,91.186).difference(unary_union(cuts)),
        -.708,0,'dressdark',.712,.217,reveal='aged')
 rustication(f,FLOOR+.053,90.948,cuts,1.032)
 for x in cen:
  voussoirs(f,arc(x,head,rad,13),arc(x,head,rad+.568,13),'boss',.13,-.684,.938,.054)
 for i in range(n+1):
  a=0 if i==0 else cen[i-1]+rad
  b=f.L if i==n else cen[i]-rad
  f.block(a-.033,b+.033,FLOOR-.033,FLOOR+.219,-.737,.121,'dressdark',.721,.268)
  f.block(a-.043,b+.043,head-.219,head-.064,-.763,.154,'dressdark',.868,.188)
  f.block(a-.011,b+.012,head-.317,head-.261,-.706,.119,'dress',.934,.211)
 f.block(0,f.L,90.851,91.602,-.562,.101,'dressdark',.821,.225)
 mould(f,-.052,f.L+.052,91.026,.944,'dress',.108,'belt',.866,.187)
 f.block(0,f.L,91.514,91.659,-.573,.155,'coping',.708,.28)

def range_wall(f,n,end=False,centre=False):
 holes=[]
 centers=row(f.L,n) if not centre else [(u+v)/2-PORCH for u,v in zip(COLUMNS,COLUMNS[1:])]
 for i,x in enumerate(centers):
  a,b=reveal(f,holes,x,SILL,1.294,2.879,'sash','glass',(3,6),'dressdark',1)
  h=94.831
  mould(f,a-.354,b+.354,h,.708,'dress',.088,'cornice',.854,.145)
  for y in (a-.139,b+.139):
   f.section(y-.092,y+.092,[(-.038,h-.363),(.137,h-.35),(.232,h-.117),(.268,h+.163),(-.054,h+.172)],'dressdark',.942,.232)
  if end:crest(f,x,h+.335,2.027,.373,.273,'dressdark')
  a,b=reveal(f,holes,x,96.448,1.264,1.896,'sash','glass',(3,4),None)
  f.block(a-.094,b+.094,96.291,96.448,-.096,.128,'dressdark',.819,.199)
  f.block(a-.13,b+.13,98.345,98.523,-.087,.033,'dress',.886,.171)
 shell(f,91.412,100.277,holes,'buff',.975,.106,real=True,bond=.428)
 f.block(0,f.L,91.362,SILL,-.321,.062,'dress',.892,.164)
 mould(f,-.065,f.L+.068,91.629,.544,'dressdark',.049,'string',.891,.139)
 mould(f,-.037,f.L+.042,96.092,.815,'dressdark',.04,'string',.884,.19)
 f.block(0,f.L,99.185,99.741,-.369,.081,'dressdark',.848,.192)
 mould(f,-.136,f.L+.138,CORNICE,1.366,'dressdark',.054,'cornice',.779,.238)
 if not centre:
  tooth(f,.037,f.L-.037,CORNICE-.024,round(f.L/.328),'dress',.246,.19,.048)
 for i,x in enumerate(centers):inner(f.sub(0,f.L,-2.431-(.365 if end else 0)),x,centre and i%2==0)

def stone_rail(f,z,xs,d,base=.51,w=.697,high=.977):
 f.block(xs[0]-base,xs[-1]+base,z,z+.173,d-.591,d+.103,'dressdark',.809,.216)
 f.block(xs[0]-base-.047,xs[-1]+base+.047,z+high-.164,z+high,d-.536,d+.103,'coping',.798,.271)
 for i,u in enumerate(xs):
  l=u-(w*.5 if i else base)
  r=u+(w*.5 if i!=len(xs)-1 else base)
  f.block(l,r,z+.116,z+high-.116,d-.492,d+.085,'dressdark',.898,.214)
  if i==len(xs)-1:break
  span=xs[i+1]-w-u
  for j in row(span,round(span/.201),r):
   f.m.lathe(f.at(j,d-.178),[(z+y*high,radius)for y,radius in
                  [(.144,.081),(.269,.088),(.501,.047),(.716,.069),(.871,.059)]],
             'dress',6,.873,.216)

def column(f,u,d,z,top,r=.408):
 # Smooth tapered stone drums and paired Ionic scrolls.
 p=f.at(u,d)
 f.block(u-.518,u+.518,z-.064,z+.151,d-.527,d+.527,'dressdark',.818,.232)
 f.m.lathe(p,[(z+y,k*r)for y,k in [(.097,1.23),(.181,1.294),(.258,1.261),(.294,1.108),(.361,1.151),(.416,.997)]],
           'aged',16,.903,.241)
 ys=seq(z+.387,top-.541,12)
 for i,(a,b) in enumerate(zip(ys,ys[1:])):
  f.m.cyl(p,a,b,r*(1-i*.012),'dress',14,.839+.045*sin(i*5.124+u),.151+.065*max(0,1-i*.28),r2=r*(.986-i*.012))
 f.m.lathe(p,[(top+y,k*r)for y,k in [(-.563,.922),(-.489,.893),(-.449,1.007),(-.351,.994),(-.239,1.13),(-.093,1.18)]],
           'dressdark',14,.927,.167)
 f.block(u-.51,u+.51,top-.195,top+.046,d-.463,d+.463,'dress',.903,.188)
 for s in (-1,1):
  x=u+s*.428
  f.rod((x,d-.414,top-.288),(x,d+.414,top-.288),.153,'dressdark',10)
  f.rod((x,d+.404,top-.288),(x,d+.483,top-.288),.076,'dress',8)

def pediment(f):
 p=PORCH
 a=p-.145;b=L+.145;z=99.387
 f.block(p,L,z,z+.996,-.212,D+.054,'dressdark',.92,.177)
 f.block(p,L,100.248,100.648,-.13,D+.22,'dressdark',.794,.228)
 # A short return on the eastern end, and a coffer above every arch.
 for s,u in [(1,p),(-1,L)]:
  wall=f.sub(u,u,0,D) if s>0 else f.sub(u,u,D,0)
  mould(wall,-.137,D+.217,100.223,1.007,'dressdark',.011,'cornice',.792,.19)
  mould(wall,-.047,D+.084,z,.83,'dress',.015,'string',.807,.206)
  column(f,u+s*.495,.354,92.215,z,.392)
 for x in COLUMNS:
  column(f,x,D-.423,92.215,z)
  f.block(x-.184,x+.184,z-.112,z+.056,-.024,D-.318,'dressdark',.808,.156)
 mould(f,p-.077,L+.077,z,.824,'dress',D+.032,'string',.835,.174)
 mould(f,p-.302,L+.302,100.223,1.03,'dressdark',D+.014,'cornice',.82,.195)
 f.sign('THE SUPREME COURTS',CENTRE,D+.065,99.916,5.328,.394,'brass',tracking=1.09)
 peak=102.762
 f.extrusion([(a,100.644),(b,100.644),(CENTRE,peak)],-3.852,D+.094,'dress',.819,.228)
 f.block(a-.185,b+.185,100.644,100.827,-.166,D+.448,'dressdark',.812,.198)
 for i in (a,b):
  f.beam((i,100.683),(CENTRE,peak-.055),D-.056,D+.392,.263,'dressdark')
  f.beam((i,100.782),(CENTRE,peak+.079),-3.943,D+.479,.084,'lead')
  f.beam((i,100.673),(CENTRE,peak-.17),D+.052,D+.221,.127,'dress')

def sphinx(f):
 # The silhouette at the extreme left of the frame, facing the portico.
 z=100.427
 x=END/2
 f.block(-.064,END+.064,z-.078,z+1.545,-1.207,.197,'dressdark',.874,.16)
 f.windowframe(x,z+.279,END-.359,.863,.111,.133,.263,'dress',.808,.219)
 for u in row(3.176,3,x-1.588):
  f.tube([(u+i*.505,z+.865-.271*(1-i*i))for i in seq(-1,1,6)],.251,.079,'aged',6)
 mould(f,-.234,END+.217,z+1.241,.835,'dressdark',.143,'cornice',.768,.227)
 f.block(.559,END-.571,z+1.693,z+1.991,-.972,.172,'dressdark',.794,.246)
 f.block(.812,END-.842,z+1.991,z+2.238,-.936,.071,'aged',.836,.225)
 y=z+2.233
 f.rod((x-.848,-.374,y+.241),(x+.527,-.374,y+.35),.302,'aged',9,r2=.411)
 f.m.ball(f.pos(x-.591,-.366,y+.293),.434,'aged',10,6,.877,.282,rz=.347)
 for k in (-.588,-.149):
  f.rod((x+.384,k,y+.117),(x+1.128,k,y+.114),.134,'aged',7,r2=.094)
  f.m.ball(f.pos(x+1.119,k,y+.105),.116,'aged',7,4)
 f.rod((x+.471,-.361,y+.445),(x+.648,-.361,y+1.162),.322,'aged',10,r2=.181)
 f.m.ball(f.pos(x+.646,-.36,y+1.225),.265,'aged',10,6,.891,.203,rz=.332)
 f.m.ball(f.pos(x+.499,-.36,y+1.354),.303,'aged',9,5,.853,.267,rz=.293)

def main(out):
 path=out.group('08 / The High Kirk / Parliament Square / Supreme Courts',
                'North elevation. Eastern bays and the projecting central colonnade only.',
                HES='LB27699',OSM='relation 9376435')
 with out.begin(path,'The close  ·  steps, entrance and return') as m:
  f=frame(m)
  foot(f)
 with out.begin(path,'Round-arched loggia  ·  rusticated piers',.006) as m:
  f=frame(m)
  arcade(f.sub(0,END,.365),1)
  arcade(f.sub(END,PORCH),4)
  arcade(f.sub(PORCH,L,D),5,.543)
  arcade(f.sub(PORCH,PORCH,0,D),1)
  arcade(f.sub(L,L,D,0),1)
  f.block(END-.404,END-.004,FLOOR,100.257,-.278,.339,'dressdark')
  # The line of piers continues in the shade behind the portico.
  for x in COLUMNS[1:-1]:
   f.block(x-.37,x+.37,FLOOR,90.998,-.633,.127,'aged',.809,.269)
   f.block(x-.445,x+.445,89.102,89.308,-.709,.208,'dressdark',.823,.2)
 with out.begin(path,'Reid  ·  eastern windows, sashes and arcade doors',.004) as m:
  f=frame(m)
  range_wall(f.sub(0,END,.365),1,end=True)
  range_wall(f.sub(END,PORCH),4)
  range_wall(f.sub(PORCH,L),5,centre=True)
  for u in (END+.182,PORCH-.203):pipe(f,u,91.691,99.789)
 with out.begin(path,'The Supreme Courts  ·  six Ionic columns and gable',.007) as m:
  f=frame(m)
  stone_rail(f,91.561,COLUMNS,D,.544,.864,.667)
  for u in (PORCH,L):
   side=f.sub(u,u,0,D) if u==PORCH else f.sub(u,u,D,0)
   stone_rail(side,91.568,[.472,D-.472],.011,.471,.732,.648)
  pediment(f)
 with out.begin(path,'Balustrade, sphinx and roof ridges') as m:
  f=frame(m)
  stone_rail(f,100.387,seq(END+.114,PORCH-.114,4),.175,.117,.399,1.318)
  sphinx(f.sub(0,END,.365))
  f.block(0,L,100.14,100.461,-8.247,-.143,'lead')
  f.block(0,L,99.872,100.29,-.812,-.086,'dressdark')
  roof=Polygon([f.at(u,d) for u,d in [(0,-.642),(L,-.642),(L,-8.11),(0,-8.11)]])
  pitched(m,roof,100.429,1.712,f.a,f.b,1.189,overhang=0)
  for u,d in [(12.039,-4.462),(15.092,-6.702)]:
   f.block(u-.514,u+.514,100.298,102.563,d-1.014,d+1.014,'smoke',.931,.215)
   f.block(u-.581,u+.581,102.55,102.724,d-1.098,d+1.098,'coping',.813,.19)
  # A return from the mast is visible above the pediment in the survey.
  # Use the cloth of the City Chambers, so both flags take the same wind.
  m.cyl((.219,386.932),102.207,112.419,.072,'whitewood',12,r2=.053)
  m.ball((.219,386.932,112.473),.086,'brass',8,5)
  m.cyl((.219,386.932),102.574,103.438,.138,'lead',10,r2=.089)
 fabric(out,path,'Courts  ·  Saltire',(.167,386.919,112.237),2.149,1.204,
        'saltire',-2.873,-.296,1.277)

if __name__=='__main__':
 with File('parliament') as out:main(out)
