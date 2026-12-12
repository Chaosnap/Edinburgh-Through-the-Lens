"""Shared extent for the covered Waverley Steps, following OSM way 577519823.
The south edge overlaps the northern edge of the platforms slightly.
"""
from shapely.geometry import Polygon
steps_cut=Polygon([(-134.754,-30.495),(-131.535,-30.428),(-128.382,-30.366),(-128.456,-26.700),(-128.825,-9.219),(-128.933,-4.198),(-129.295,13.086),(-129.647,29.446),(-129.660,29.990),(-129.674,30.67),(-136.046,30.534),(-136.032,29.861),(-134.872,-24.896)])
# Longitudinal stations in metres along the centreline, from Princes Street.
STEP_TOP=(-131.568,-30.431)
STEP_END=(-132.859,30.602)
STEP_LEVELS=[(0,67.93),(4.78,67.93),(15.18,62.894),(27.86,62.894),(35.64,59.352),(45.06,59.352),(53.71,55.866),(61.05,55.866)]
# The Market side facing east is dressed with oak and blackened trim. Two shopfronts
# on the Balmoral side may sit opposite these landings. Keep overhangs <= .28 below z+2.60m.
# First, from y=-15.24 to -2.57m at z=62.894 opposite Market L-1 entrance (y=-4.20)
# Second, y=5.21 to 14.62m at z=59.352 opposite Market L-2 entrance (y=13.08)
# Waverley Steps west entrances are modeled with shallow reveals in the oak wall.
# Beyond the Market building footprint, in the roof pocket, the two glazed lift shafts
# start on the station footbridge. The roof landing sits close to z=66.93.
LIFT_CUT=Polygon([(-122.77,29.57),(-122.82,32.52),(-117.51,32.60),(-117.45,29.66)])
LIFT_DECK=66.93

# Street-facing fronts south of Platforms 8 and 9, with a second north-facing row on
# the railway side. OSM polygon edges used for extents, y+ is Market Street.
MARKET_BLOCKS={
 70826505:'31, 33 Waverley Bridge / Lothian TravelHub',
 70826503:'31 Market Street / Edinburgh Dungeon',
 70826507:'32–39 Market Street / hostel and Belushi’s',
 70826506:'Fruitmarket / Market Street and adjoining warehouse',
 226874677:'3 Market Street / modern south gate to station footbridge'
}
# Unroofed gap from x -154 to -138 ends at a parapet on y 175.87, following grade.
# Continue the south retaining wall from x -163.94 to x -334.78 at y 162..175.
NORTH_BRIDGE_HOLES=[(-217.671,-190.99,34.36),(-217.671,-190.99,81.45,88.66),(-217.671,-190.99,136.985)]
