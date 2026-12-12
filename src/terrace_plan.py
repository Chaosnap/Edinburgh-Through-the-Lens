"""Survey plan and roof datums, in the Waverley Bridge metric grid.
The covered shopping floors are represented by their outer dry lining. Public
routes, descending wells, the loading tunnel and the platform edges are excavated.
"""
from craft import *
from geography import ways,buildings,nd
from earthworks import walk,paving
from terrace_bounds import *
from station_bounds import LIFT_DECK
from shapely.ops import unary_union
from shapely import set_precision
from math import isnan
PATH='15 / Waverley Market'
def row(k):return ways[k][0]
def isin(x,lo=0.,hi=1.):return min(hi,max(lo,x))
def blend(v):
 t=isin(v)
 return t*t*(3-2*t)
def curve(points,axis=0):
 xx,yy=np.asarray(sorted(points,key=lambda p:p[axis])).T[::1 if axis==0 else -1]
 return lambda x:float(np.interp(x,xx,yy))
north=curve(PRINCES)
bridge=curve(BRIDGE,1)
kerb=curve(PRINCES_KERB)
def street(x):return walk(x,north(x))
def upper(x,y):return 66.281+.017*cos(.117*x+.21*y)
def east_walk(x,y):
 d=y-north(x)
 return LIFT_DECK+blend((24.-d)/23.)*(street(x)-LIFT_DECK)
def roof(x,y):
 # Entrances meet the street set by earthworks. Intermediate landings retain
 # the measured 66.28 datum. The raised route ends flush with the lift.
 d=y-north(x)
 court=upper(x,y)+blend((14.-d)/12.)*(street(x)-66.85)
 return court+blend((-x-105+.143*(y+10))/13.)*(east_walk(x,y)-court)
def roof_deck(x,y):
 d=y-north(x)
 # Outer apron on Princes Street. The planter bank and cut-outs override it.
 knee=1.977*blend((x+67.68)/1.48)*blend((-x-39.58)/1.107)
 low=blend((3.3+knee-d)/2.2)
 if -105.21<x<-65.48:
  low=min(low,blend((1.974-d)/1.764)+max(blend((-103.7-x)/1.51),blend((x+66.249)/.769)))
 return roof(x,y)+low*(street(x)-roof(x,y))
def shoulder(x,y):
 edge=bridge(y);proj=max(0.,edge-x)
 z=walk(edge,y)
 # Keep the kerb joint exact, easing the outer apron into the curved wall.
 v=blend((y-north(x))/2.651)
 edge=(street(x)-z)*blend(proj/.71)
 inner=(street(min(x,-13.5))-z)*blend(proj/5.12)
 return z+((1.-v)*edge+v*inner)*blend((-15.64-y)/8.481)
def union(*g):return unary_union(g).buffer(0)
def cut(p):return Polygon(p).buffer(0)
def outline(f,a,b,l,r):
 return Polygon([f.at(x,d)for x,d in [(a,l),(a,r),(b,r),(b,l)]])
def patch(a,b,c,d):return Polygon([a,b,d,c])
def curvepts(g,n=.47):return list(g.segmentize(n).coords)
def shiftp(points,v):return [(a+v[0],b+v[1])for a,b in points]
# Original rounded front wall, continuing south past the end of the raised lawn.
OSM=buildings[-1113940][0]
ANGLE=[(-28.853,-25.604),(-24.26,-23.01),(-21.92,-22.48),(-19.91,-21.37),
       (-17.52,-19.26),(-15.87,-17.36),(-14.17,-14.83),(-13.52,-13.61),
       (-12.86,-12.17),(-12.14,-10.12),(-11.71,-8.46),(-11.35,-6.36)]
STEP0=(-11.12,-5.04);STEP1=(-17.58,.88)
UP=Wall(None,STEP0,STEP1)
KNEE=(-10.84,-3.39);FAN=(-16.7,1.85);GATE=(-17.11,10.36);TAIL=(-10.49,16.98)
HOUSE=Wall(None,FAN,GATE);RETURN=Wall(None,GATE,TAIL);SPUR=Wall(None,KNEE,FAN)
RAMP_WALL=Wall(None,TAIL,(-10.797,30.481))
RAMP=RAMP_WALL
R0,R1=5.013,12.152
DEPOT=outline(RAMP,R0,R1,-23.,.01)
DEPOT_FADE=outline(RAMP,R0,R1,-23.,2.1)
EDGE=[*ANGLE,STEP0,KNEE,FAN,GATE,TAIL,(-10.797,30.481)]
BASE=cut(PRINCES[:24]+EDGE+STATION[2:]+STEPS[1:])
UP_STAIR=outline(UP,.06,UP.L+.024,-1.248,1.226)
BASE=union(BASE,UP_STAIR)
BRIDGE_WALK=terrace_cut.difference(BASE)
ENTRANCE=cut([KNEE,FAN,GATE,TAIL,(bridge(18.),18.),(bridge(7.),7.),(bridge(1.78),1.78),(-10.46,1.54)])
MOUTH_FLOOR=61.277
# The oval lawn, long station-side strip, and islands. Eroded corners on the
# latter follow the roof planes returned by the Scottish Government DSM.
LAWN=cut(row(71004564))
STRIP=cut([(-17.16,11.34),(-11.48,17.30),(-11.55,28.09),(-66.91,27.91),
          (-80.41,12.65),(-48.55,13.04),(-38.93,13.44),(-22.83,13.89)])
ISLE=cut(row(71004577))
EAST_GARDEN=cut(row(71234091))
LAST_GARDEN=cut(row(458824575))
PLANTERS=[cut(row(i))for i in (71234097,71234087,71234086,71234098,71004568)]
# Market roof pavilions. Top of each parapet is 68.07 OD. Two edges form
# the backs of the recessed north entrances.
C1=(-61.49,-18.63);C2=(-46.00,-17.97)
V1=(-117.78,-14.43);V2=(-107.95,-21.236)
WEST_SHOP=Wall(None,C1,C2);EAST_SHOP=Wall(None,V1,V2)
COSTA=cut([C1,C2,(-21.314,8.921),(-54.52,7.401),(-70.51,-10.171)])
TIC=cut([V1,V2,(-92.783,-3.687),(-110.38,13.113),(-118.32,20.08)])
HIGH=cut([(-110.42,27.711),(-87.45,6.58),(-84.812,6.671),(-65.425,27.994)])
MID=cut([(-69.51,13.879),(-53.12,14.213),(-48.55,19.115),(-64.66,18.863)])
NEAR=cut([(-80.09,2.647),(-68.474,3.175),(-65.578,6.562),(-76.923,6.032)])
PAVS=[COSTA,TIC,HIGH,MID,NEAR]
# Four flights serve the western well. Consecutive points give the top left,
# top right, bottom left, bottom right of the stone stair in plan.
C_WELL=cut([C1,(-63.43,-19.75),(-60.06,-22.45),(-46.29,-21.67),(-43.26,-19.87),C2])
C_FLIGHTS=[
 [(-65.987,-23.976),(-62.958,-26.675),(-63.43,-19.75),(-60.06,-22.45)],
 [(-59.986,north(-59.986)),(-55.217,north(-55.217)),(-60.06,-22.45),(-55.248,-22.178)],
 [(-50.278,north(-50.278)),(-46.318,north(-46.318)),(-50.309,-21.898),(-46.29,-21.67)],
 [(-43.135,-26.071),(-40.819,-23.745),(-46.29,-21.67),(-43.26,-19.87)]]
C_BACK=65.366
# Eastern sunken door, not on the raised path to the Waverley Steps lifts.
V_R1=[(-120.977,-26.453),(-119.452,-26.396),(-121.132,-16.297),(-119.72,-16.235)]
V_R2=[(-119.54,-16.225),(-117.78,-16.189),(-119.21,-22.031),(-117.77,-22.004)]
V_FLIGHT=[(-117.615,north(-117.615)),(-107.299,north(-107.299)),(-117.77,-22.004),(-107.637,-21.59)]
V_WELL=cut([V1,(-117.77,-22.004),(-107.637,-21.59),V2])
V_FLAT=cut([(-121.132,-16.297),(-119.72,-16.235),(-119.54,-16.225),(-117.78,-16.189),
            (-117.78,-14.43),(-121.206,-14.563)])
V_BACK=65.435
# Planters rise from a continuous bank of four steps. The flight aligns on
# the street side, following the surveyed kerb profile through each short bay.
P0,P1=-103.7,-66.249
def bank(x,d):return x,north(x)+d
def stepbank(a,b):
 pts=[p[0]for p in PRINCES if P0<=p[0]<=P1]
 return cut([bank(x,a)for x in pts]+[bank(x,b)for x in pts[::-1]])
BANK=stepbank(.0,1.986)
WELLS=union(C_WELL,V_WELL,V_FLAT,BANK,*[patch(*p)for p in [*C_FLIGHTS,V_FLIGHT,V_R1,V_R2]])
SHOP_REVEALS=union(*[outline(f,.154,f.L-.155,-.765,.19)for f in [WEST_SHOP,EAST_SHOP]])
GROUND=BASE.difference(union(UP_STAIR,WELLS,SHOP_REVEALS))
LAMPS=[(-27.88,-24.54),(-20.34,-21.68),(-15.79,-17.26),(-12.75,-11.95),(-11.48,-6.71)]
LIFT=Wall(None,STATION[4],STATION[2])
LIFT_FRONT=outline(LIFT,-.146,5.46,-.04,1.128)
BROW=Wall(None,STATION[1],STATION[2])
