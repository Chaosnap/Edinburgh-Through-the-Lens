"""Excavations inside through-glazed frontages. These are in plan coordinates.
They do not alter the street grade, and are never used as view blockers.
"""
from shapely.geometry import Polygon
from shapely.ops import unary_union
def dig():
 cuts=[]
 def inside(corners,inset=.209):cuts.append(Polygon(corners).buffer(-inset,join_style=2))
 inside([(3.365,210.813),(9.187,200.801),(9.971,198.717),(10.127,196.489),(11.813,195.023),(14.041,195.179),(22.09,195.721),(22.43,211.495)])
 inside([(22.09,195.721),(32.295,196.116),(32.166,202.419),(22.239,202.127)])
 inside([(33.091,235.656),(41.438,235.87),(40.892,251.54),(32.60,251.248)])
 inside([(31.218,243.354),(33.55,243.419),(33.331,251.915),(30.674,251.884)],.042)
 inside([(14.541,303.051),(25.249,303.256),(25.449,298.117),(14.492,297.934)],.183)
 inside([(27.631,303.309),(33.921,303.426),(34.05,298.114),(27.968,298.115)],.184)
 inside([(34.087,303.433),(45.558,305.144),(45.832,299.671),(34.32,297.925)],.212)
 inside([(47.506,305.442),(60.996,307.509),(60.863,302.19),(47.821,300.005)],.152)
 inside([(36.83,257.234),(45.323,257.444),(45.521,262.134),(36.822,262.226)],-.036)
 from rowplans import lots,foundation
 cuts.extend(foundation(pair) for pair in lots)
 return unary_union(cuts)
excavation=dig()
