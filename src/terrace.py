"""Regenerate the Waverley Market exterior. Run with the project Python."""
from terrace_lib import *
import terrace_deck,terrace_doors,terrace_wave,terrace_dock,terrace_iron,terrace_street,terrace_plant
def run():
 with File('terrace')as out:
  out.group(PATH,'Public terrace and approach walls, between Princes Street, the railway and Waverley Steps. Exterior shell with shallow retail thresholds.',OSM='1113940')
  terrace_deck.main(out)
  terrace_doors.main(out)
  terrace_wave.main(out)
  terrace_dock.main(out)
  terrace_iron.main(out)
  terrace_street.main(out)
  terrace_plant.main(out)
if __name__=='__main__':run()
