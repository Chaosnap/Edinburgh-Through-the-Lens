"""Waverley Market. Footway interface, not an interior excavation.

Princes Street top edge follows OSM relation 1113940 between the central
planters and the old Tourist Information offices, crossing the two recessed
corners at street level. The east edge is shared with station_bounds.steps_cut.
"""
from shapely.geometry import Polygon
PRINCES=[(-128.407,-29.157),(-114.650,-28.628),(-103.700,-28.177),(-98.841,-28.009),(-97.223,-28.017),
         (-95.539,-28.020),(-90.686,-27.851),(-89.139,-27.737),(-87.622,-27.639),(-82.763,-27.471),
         (-80.861,-27.381),(-79.022,-27.310),(-74.169,-27.140),(-72.601,-27.044),(-71.102,-26.964),
         (-66.249,-26.794),(-64.635,-26.744),(-58.717,-26.554),(-54.155,-26.412),(-47.844,-26.221),
         (-42.437,-26.058),(-36.450,-25.874),(-32.823,-25.752),(-31.525,-25.700),(-28.853,-25.604),
         (-21.822,-24.180),(-10.297,-24.200)]
# Adjacent to existing bridge pavement. The short passages at Y 5.9 (public)
# and Y 25.5 (goods lift and service access) are real recesses in the west side.
BRIDGE=[PRINCES[-1],(-9.391,7.0),(-9.551,31.0)]
STATION=[BRIDGE[-1],(-10.797,30.481),(-117.454,29.665),(-119.952,29.616),(-122.766,29.569),(-129.647,29.446)]
STEPS=[STATION[-1],(-129.295,13.086),(-128.933,-4.198),(-128.825,-9.219),(-128.456,-26.700),PRINCES[0]]
terrace_cut=Polygon(PRINCES+BRIDGE[1:]+STATION[1:]+STEPS[1:])

# At the mall and the Balmoral. For mounting the tram standards and PP/PQ.
# Surveyed from earthworks.run as built, listed east to west. Imported by
# earthworks, so do not import earthworks or ground helpers here.
PRINCES_KERB=[(-292.000,-40.124),(-204.376,-36.638),(-80.464,-29.643),(-8.751,-27.065),
              (-8.150,-26.986),(-7.575,-26.795),(-7.046,-26.499),(-6.583,-26.109),
              (-6.201,-25.639),(-5.915,-25.104),(-5.735,-24.526),(-5.666,-23.924)]
PRINCES_JOINT=PRINCES
# Stop code, extent along X, setting back the shelter centre line from the kerb (m)
PRINCES_STOPS=[('PP',-115.01,-106.62,.911),('PQ',-88.69,-81.07,.823)]
# DSM high points for reference only. These may be wire fittings or flags.
PRINCES_HIGHS=[(-14.95,-31.05,78.30),(-71.31,-30.19,70.91),(-101.40,-25.00,78.27),(-115.85,-27.15,77.85)]
