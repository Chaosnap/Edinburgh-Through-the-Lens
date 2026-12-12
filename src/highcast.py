"""A descending figure and groups walking clear of the kirkyard trees."""
from math import hypot,atan2,degrees
def stair(phase=.193,k=9):
 # One footfall per tread. The longitudinal phase offset is the same as
 # plant() uses in walkers_pose. Descent is measured along the actual run.
 rise=(83.234-81.209)/13;depth=(40.798-33.84)/13
 h=hypot(2.7,51.28);dx,dy=2.7/h,51.28/h
 y=2*depth*(.297-phase)
 u=33.84+depth*(k+.5)+.067+y
 xx=29.7-dx*u+.087*dy;yy=242.8+dy*u+.087*dx
 z=81.209+rise*(k+1)+rise/depth*y+.0021
 return (xx,yy,degrees(atan2(-dx,-dy)),z),2*depth,-rise/depth
def join(add):
 p,d,slope=stair()
 add(p,1.686,.927,.193,'ink','mac','long',L='tote',R='free',bag='tobacco',hair='espresso',turn=-.14,nod=.275,pitch=.021,pants='black',scarf='merlot',boot='oxblood',sy=slope,sx=0.,stride=d*1.74/1.686)
 add((-26.51,325.28,-87.3),1.773,.996,.255,'peat','shell','beanie',knit='rust',pack='ink',turn=.319,pants='ink')
 add((-25.91,326.26,-86.7),1.644,.929,.836,'fawn','mac','bob',R='pocket',L='tote',bag='slate',hair='brown',turn=-.364,pants='black')
 add((-7.185,324.985,95.5),1.722,.949,.308,'merlot','mac','bun',L='umbrella',canopy='black',radius=.574,hair='copper',pants='slate')
 add((1.877,323.82,132.),1.82,1.068,.124,'ink','padded','cap',pose='still',R='reader',L='reader',turn=.133,nod=.329,pack='peat')
 add((13.359,324.18,-72.4),1.664,.981,.307,'harbour','roll','bob',R='elbow',boot='black',scarf='marl')
 add((12.55,325.558,-72.7),1.768,1.086,.806,'slate','shell','hood',L='pocket',hair='walnut')
 add((39.512,325.96,92.6),1.633,.927,.787,'camel','mac','beanie',knit='rust',turn=-.334,pants='ink')
 add((38.509,325.245,93.8),1.871,1.069,.082,'black','roll','short',pack='navy',scarf='merlot')
 add((-14.217,308.777,-87.),1.765,.962,.439,'navy','mac','bob',L='umbrella',canopy='rosewood',radius=.609,pants='black')
 add((-12.245,307.236,-85.6),1.61,.939,.837,'fir','padded','hood',turn=.316,pants='denim')
 add((-11.461,308.06,-85.1),1.81,1.056,.344,'black','roll','cap',turn=-.377,pants='ink')
 add((13.486,306.397,88.),1.689,.949,.071,'red','mac','bob',L='tote',R='collar',bag='linen',turn=.241,pants='black')
 add((14.16,305.498,89.47),1.823,1.09,.871,'peat','mac','beanie',turn=-.284,knit='navy',hair='silver')
if __name__=='__main__':
 from walkers import File,perform
 with File('highcast') as out:perform(out,True)
