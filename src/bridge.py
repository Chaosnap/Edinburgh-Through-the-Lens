"""Historic Waverley Bridge, 1894–96 fabric, contemporary kerbs and carriageway."""
from craft import File
import bridge_lamps,bridge_structure,bridge_rail,bridge_table,bridge_marks,bridge_junction
import bridge_furniture,bridge_bikes,bridge_transit,bridge_boxes,bridge_gardens,bridge_signals,bridge_litter
def build(out):
 path=out.group('02 / Waverley Bridge','Blyth & Westland. Seven spans between Princes Street and Market Street. Historic bridge with pre-restriction traffic arrangement.',OSM='377738788',HES='LB30270')
 bridge_lamps.main(out,path)
 bridge_structure.main(out,path)
 bridge_rail.main(out,path)
 bridge_table.main(out,path)
 bridge_marks.main(out,path)
 bridge_junction.main(out,path)
 bridge_furniture.main(out,path)
 bridge_bikes.main(out,path)
 bridge_transit.main(out,path)
 bridge_boxes.main(out,path)
 bridge_gardens.main(out,path)
 bridge_signals.main(out,path)
 bridge_litter.main(out,path)
if __name__=='__main__':
 with File('bridge') as out:build(out)
