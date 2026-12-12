"""Regenerate the station sector geometry with desktop Python, outside Blender."""
from station_lib import *
import station_tavern,station_ramps,station_roof,station_foundry,station_track
import station_cutting,station_platforms,station_train,station_hub,station_market
import station_access,station_envelope
def main(out):
 out.group(PATH,'Edinburgh Waverley. A railway in a valley, rebuilt 1892–1900. The ramps, booking hall, platform district, roof and former parcels office are connected in three dimensions.',HES='LB30270',OSM='5208866')
 station_tavern.main(out)
 station_ramps.main(out)
 station_roof.main(out)
 station_foundry.main(out)
 station_track.main(out)
 station_cutting.main(out)
 station_platforms.main(out)
 station_train.main(out)
 station_hub.main(out)
 station_market.main(out)
 station_access.main(out)
 station_envelope.main(out)
if __name__=='__main__':
 with File('station')as out:main(out)
