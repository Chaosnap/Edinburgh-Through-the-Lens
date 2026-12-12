"""Build the northern context of the Waverley Bridge and Scott Monument reverse views."""
from princes_lib import *
import princes_forsyth,princes_modern,princes_hotel,princes_jenners,princes_ends,princes_street,princes_distance
def build():
 with File('princes')as out:
  out.group(PATH,'The New Town end of the bridge. Survey-based exteriors and the first two street junctions. No shop interiors.')
  princes_forsyth.main(out)
  princes_modern.main(out)
  princes_hotel.main(out)
  princes_jenners.main(out)
  princes_ends.main(out)
  princes_street.main(out)
  princes_distance.distant(out)
if __name__=='__main__':build()
