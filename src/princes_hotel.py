"""Old Waverley Hotel, John Armstrong's corner on South St David Street."""
from princes_lib import *
KEY='waverley'
S='pale'
B='dress'
A='moulding'
G='granite'
LOW=65.476
LOBBY=69.823
FLOORS=[LOBBY,74.276,77.953,81.413,84.721,88.145]

def chamber(f,a,b,d,j):
 c=(a+b)*.5;z=FLOORS[j];h=FLOORS[j+1];w=b-a
 style='whitewood' if j>0 else 'casing'
 with Skin(f,a,b,z,h,S,.891,.208+.04*j,d,.468,[h-.22],[a,b])as wall:
  if j==0:
   # The dining room's high arches have short flanking lights and granite shafts.
   rad=w*.221;s=z+2.799
   wall.light(c,z+.634,s+rad,2*rad,rise=rad,cols=2,rows=2,rim=.063,frame=style,stone=B,casing=.122,warm=.36)
   for t in (-1,1):
    wall.light(c+t*w*.307,z+.637,s-.061,w*.103,rows=2,rim=.047,frame=style,stone=B,casing=.074,warm=.208)
    f.block(c+t*w*.31-w*.066,c+t*w*.31+w*.066,s-.034,s+.073,d-.066,d+.155,B,.899,.153)
   repeat_columns(f,[c-.239*w,c+.239*w],d+.063,z+.577,s+.046,.099,G,0)
   band(f,s+.04,d,B,.523,'string',a+.213,c-rad-.064)
   band(f,s+.04,d,B,.523,'string',c+rad+.064,b-.213)
   f.block(c-.126,c+.126,s+rad-.013,s+rad+.313,d-.019,d+.226,B,.86,.24)
  elif j in (1,3):
   # A projecting stone transom breaks the continuous run of sashes.
   width=w*(.576 if j==1 else .483)
   wall.light(c,z+.527,h-.583,width,cols=2,rows=2,frame=style,stone=B,casing=.144,sill=B,warm=.143)
   for q in [c-.5*width-.189,c+.5*width+.189]:
    f.block(q-.062,q+.062,z+.468,h-.485,d-.077,d+.187,A,.912,.145)
   band(f,h-.436,d+.016,B,.701,'string',c-width*.5-.274,c+width*.5+.274)
   if j==1:
    f.block(c-.086,c+.086,z+.442,h-.528,d-.183,d+.093,B,.923,.134)
    f.block(c-.315,c+.315,h-.587,h-.257,d-.041,d+.182,'dressdark',.933,.224)
  elif j==2:
   for q in [c-w*.174,c+w*.174]:
    wall.light(q,z+.495,h-.417,.284*w,rise=.144*w,rows=2,frame=style,stone=B,casing=.106,rim=.071,sill=B,warm=.135)
   repeat_columns(f,[c-.344*w,c,c+.344*w],d+.022,z+.457,h-.848,.094,G,0)
  else:
   wall.light(c,z+.416,h-1.116,w*.494,cols=2,rows=2,frame=style,stone=B,sill=B,casing=.162,warm=.139)
   segment(f,c,d+.054,h-1.003,w*.676,.377,B)
   for u in [a+.217,b-.217]:
    f.block(u-.13,u+.13,z+.187,h-.466,d-.016,d+.187,B,.977,.256)
 if j==0:
  band(f,z+.378,d,B,.824,'ledge',a,b)
  band(f,h-.429,d,B,.856,'belt',a,b)
 elif j<4:
  band(f,z-.076,d,B,.778,'string',a,b)
  f.block(a+.29,b-.296,z+.177,z+.331,d-.051,d+.071,A,.784,.353)
def dormer(f,c,d,z,edge=False):
 # The ridge of each front passes through the actual slope, independent of direction.
 w=1.498 if edge else 1.197
 h=z+2.162
 profile=arcwindow(c,z-.079,w+.56,h-.485,.791,10)
 opening=arcwindow(c,z+.192,w,h-.485,.5,10)
 f.poly(Polygon(profile).difference(Polygon(opening)),d-1.453,d,B,.912,.269,reveal='dressdark')
 pane(f,c,z+.192,h+.015,w,d,rise=.5,frame='whitewood',rows=2,cols=2,rim=.057,stone=B,casing=.155,sill=B,warm=.113)
 segment(f,c,d+.006,h-.486,w+.303,.685,B)
 f.block(c-.122,c+.122,h+.044,h+.497,d-.15,d+.191,'coping',1.,.201)
 for x in (c-w/2-.223,c+w/2+.223):
  f.block(x-.111,x+.111,z-.116,h-.547,d-.194,d+.114,'dressdark',.931,.268)
  f.block(x-.15,x+.15,h-.71,h-.491,d-.213,d+.168,'coping',.917,.208)
 if edge:
  # Oculi cut into the taller end mansard.
  r=.297
  f.rod((c,d-1.484,h+1.012),(c,d-.623,h+1.012),r+.146,'zinc',12)
  f.rod((c,d-.628,h+1.012),(c,d-.482,h+1.012),r,'glass',12)
  sweep(f,[(r,d-.715),(r,d-.329),(r+.086,d-.306),(r+.131,d-.357),(r+.134,d-.739)],c,h+1.012,r,0,tau,16,'lead')
def side(f,side):
 n=6 if side else 8
 pts=seq(.134,f.L-.095,n)
 a,b=pts[0],pts[-1]
 for i,(l,r)in enumerate(pairs(pts)):
  edge=i in (0,n-1)
  d=.214 if (i+(0 if side else 1))%2 or edge else .009
  for j in range(5):chamber(f,l,r,d if j<4 else .021,j)
  dormer(f,(l+r)*.5,-.041,88.281,edge)
  if i%2 or edge:
   for q in (l+.125,r-.125):
    f.block(q-.119,q+.119,LOBBY,84.846,d-.054,d+.061,'dressdark',.949,.263)
    for z,v in pairs(seq(LOBBY+.012,84.718,28)):
     f.block(q-.14,q+.14,z+.016,v-.015,d+.034,d+.153,'dress',.91,.247+.09*sin(z))
 for z,w,k in [(69.499,1.106,'cornice'),(84.51,.962,'belt'),(87.59,1.243,'cornice'),(88.219,.773,'string')]:
  band(f,z,.212,B,w,k,-.317,f.L+.15)
 tooth(f,-.026,f.L,87.463,n*5,B,.367,.323,.178,1)
 f.block(-.042,f.L+.058,88.368,88.47,-.251,.431,'zinc')
 for u in [-.073,f.L-.041]:
  f.block(u-.113,u+.113,LOBBY,88.125,-.273,.275,B,.929,.221)
  p=f.at(u,.336);f.m.cyl(p,LOW-.357,88.157,.062,'zinc',7,.913,.143)
 if not side:
  # Hotel name, lettering mounted just above the shop cornice.
  f.block(1.08,f.L-.571,69.811,70.367,.281,.458,'casing',.917,.137)
  f.sign('O L D    W A V E R L E Y    H O T E L',f.L*.5+.172,.49,70.081,20.263,.409,'whitewood',font='roman',extrude=.037)
def drum(m):
 f=axis(m,KEY);g=axis(m,KEY,12,9)
 p=f.at(.062,-1.504)
 r=1.569
 # The angle runs from the S St David tangent to the Princes tangent.
 t=f.angle+pi
 for z,h,rad,ma in [(64.459,69.639,r,G),(69.604,88.14,r+.012,B),(88.137,91.117,r-.294,'ashlar')]:
  m.cyl(p,z,h,rad,ma,24,.948,.205)
 for z,rad in ((69.522,1.75),(73.901,1.668),(77.863,1.576),(81.33,1.582),(84.512,1.638),(87.637,1.757)):
  m.lathe(p,[(z,rad-.117),(z+.115,rad+.042),(z+.184,rad+.041),(z+.22,rad+.126),(z+.309,rad+.132),(z+.414,rad+.056)],B,24,.923,.209)
 q=m.wall(xyplus(p,t+.188,r+.089),xyplus(p,t+pi*.5-.137,r+.089))
 for j,(z,h)in enumerate(pairs(FLOORS)):
  a=q.L*.5
  q.block(.001,q.L,z+.155,h-.273,-.174,.284,B,.872,.226)
  pane(q,a,z+.545,h-.777,1.216,.507,rise=.586 if j in (0,2) else 0.,cols=2,rows=2,depth=.161,frame='whitewood',stone=B,sill=B)
  for x in (.047,q.L-.047):
   column(q,x,.24,z+.354,h-.458,.093,G,0)
 for angle in seq(t,t+pi*.5,4):
  m.cyl(xyplus(p,angle,1.522),88.314,90.83,.118,B,7,.926,.165,r2=.096)
  m.cyl(xyplus(p,angle,1.522),90.531,90.832,.153,B,7,.912,.196)
 m.cyl(p,88.242,90.91,1.362,'glass',16)
 m.lathe(p,[(88.212,1.721),(88.409,1.714),(88.561,1.567),(88.629,1.522)],B,24,.974,.196)
 m.lathe(p,[(90.759,1.534),(90.87,1.745),(91.021,1.741),(91.083,1.549)],B,24,.952,.189)
 profile=[(91.063,1.531),(91.187,1.573),(91.334,1.482),(91.603,1.389),(91.878,1.233),(92.167,.924),(92.398,.593),(92.48,.288)]
 m.lathe(p,profile,'lead',20,.881,.183)
 for a in seq(t,t+tau,10)[:-1]:
  m.pipe([(*xyplus(p,a,r+.026),z)for z,r in profile],.038,'zinc',5)
 m.lathe(p,[(92.43,.257),(92.56,.353),(92.741,.343),(92.818,.136),(93.155,.107),(93.251,.17),(93.356,.09),(93.938,.017)],'zinc',9)
def shops(m):
 f=axis(m,KEY);g=axis(m,KEY,12,9)
 for a,b,name,ma,t,n in [
  (-.05,5.821,'BALMORAL COUNTRYWEAR','bottle','ivory',3),
  (5.821,9.666,'BALMORAL GIFTS','claret','ivory',2),
  (9.666,14.514,'PRIDE OF EDINBURGH','navy','gold',2),
  (14.514,18.15,'THE OLD WAVERLEY','blackwood','gold',2),
  (18.15,f.L,'WAVERLEY TWEEDS','bottle','gold',3)]:
  display(f,a,b,LOW,69.684,.104,name,ma,t,n,n//2,font='roman')
  for q in [a+.043,b-.097]:
   f.block(q-.117,q+.117,64.854,69.61,-.414,.251,'granite',.933,.213)
 f.block(14.277,18.376,68.764,68.899,-.187,1.11,'blackwood')
 f.block(14.254,18.396,68.873,68.986,.927,1.166,'brass')
 for a,b in [(14.517,15.763),(16.832,18.167)]:
  f.block(a,b,68.688,68.772,.263,.966,'linenroom')
 for x in [14.544,18.165]:
  f.rod((x,.219,69.581),(x,1.014,68.851),.027,'brass',6)
 f.block(16.078,16.653,69.997,70.614,.315,.487,'casing')
 for a,b in pairs(seq(0,g.L,4)):
  display(g,a,b,walk(*g.at((a+b)*.5)),69.661,.014,'','greenwood','gold',2,-1)
  g.block(a-.114,a+.117,64.123,69.623,-.448,.207,G,.921,.18)
def roof(m):
 f=axis(m,KEY);g=axis(m,KEY,12,9)
 body(m,KEY,63.815,88.076,[f,g],'renderdark',.985,.207,.374)
 caproof(f,-.332,f.L,.135,-17.003,88.07,91.688,1.013)
 for a,b in [(-.508,3.526),(f.L-3.678,f.L-.096)]:
  caproof(f,a,b,.197,-6.144,88.104,92.746,1.274)
 caproof(g,.03,g.L-.154,.055,-5.787,88.064,91.518,1.016)
 caproof(g,.116,4.156,.11,-5.435,88.081,92.236,1.127)
 f.block(6.288,14.545,91.194,94.082,-12.673,-2.82,'renderdark',.916,.243)
 f.block(6.122,14.639,94.056,94.345,-12.783,-2.679,'ridge')
 for u in seq(6.342,14.423,12):
  f.block(u-.034,u+.035,91.694,94.058,-2.862,-2.719,'zinc')
 f.block(6.177,14.746,94.242,94.364,-2.997,-2.618,'lead')
 for u in seq(6.774,14.051,5):
  f.block(u-.244,u+.244,92.154,93.754,-2.89,-2.783,'anodised')
  for z in seq(92.204,93.665,7):f.block(u-.251,u+.249,z,z+.065,-2.821,-2.737,'lead')
 for u,v,h,n in [(3.92,-7.424,92.162,3),(17.39,-10.376,92.048,4),(22.193,-13.01,92.554,3),(.975,-16.049,92.581,3)]:
  chimney(f,u,v,90.996,h,1.356,.662,n,'smoke')
def main(out):
 path=zone(out,KEY,'42–46  ·  Old Waverley Hotel','Eight bays, six returns, a corner drum with tempietto, arched dormers and the mansard over the dining room.')
 with out.begin(path,'Mansard  ·  pavilion roofs, vents and stacks')as m:roof(m)
 with out.begin(path,'Shopfronts and hotel entrance',.006)as m:shops(m)
 with out.begin(path,'Old Waverley  ·  Princes Street elevation',.006)as m:side(axis(m,KEY),False)
 with out.begin(path,'Old Waverley  ·  South St David Street',.006)as m:side(axis(m,KEY,12,9),True)
 with out.begin(path,'Corner drum and tempietto',.005)as m:drum(m)
