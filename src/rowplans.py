"""Lot boundaries on Cockburn Street corrected to the divisions seen on the street.
The building surveys are reliable at the perimeter but door tags and party walls
can differ by several metres along the curved urban block.
"""
from shapely.geometry import Polygon
A=(-14.992,210.456)
B=(-18.388,213.387)
C=(-23.423,217.202)
D=(-28.133,219.832)
E=(-35.019,222.55)
F=(-42.772,224.082)
G=(-55.262,225.667)
R0=(-21.45,201.113)
R1=(-28.049,207.233)
R2=(-30.181,208.321)
R3=(-33.469,209.947)
R4=(-38.091,212.228)
R5=(-42.074,213.947)
R6=(-56.542,215.187)
M1=Polygon([A,B,C,R2,R1,R0])
M2=Polygon([C,D,E,R4,R3,R2])
M3=Polygon([E,F,G,R6,(-50.286,214.227),(-46.196,213.887),R5,R4])
S2=(-67.913,227.351)
S3=(-73.983,228.109)
S4=(-75.681,227.992)
S5=(-85.694,230.203)
S6=(-97.129,232.812)
N1=(-67.885,242.45)
N2=(-76.654,244.143)
N3=(-84.743,245.993)
N4=(-97.07,249.042)
gallery_lots=[(G,S2),(S2,S3),(S4,S5),(S5,S6),(N4,N3),(N3,N2),(N2,N1)]
lots=[(A,B),(B,C),(C,D),(D,E),(E,F),(F,G)]+gallery_lots
def foundation(pair,depth=4.702):
 import math
 a,b=pair;L=math.dist(a,b);dx=(b[0]-a[0])/L;dy=(b[1]-a[1])/L
 def offset(u,v):return a[0]+dx*u-dy*v,a[1]+dy*u+dx*v
 return Polygon([offset(.156,.139),offset(L-.148,.139),offset(L-.151,depth),offset(.151,depth)])
