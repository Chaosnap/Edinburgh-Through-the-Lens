"""Build the uphill shop row from the Market Street corner."""
from lowerodd import *
from spindle import pressings
from malt import shovel
from vino import enoteca
from bend import stills,plan_corner,inn,outer_angles
from uphill import street_end,bend_terminus
def main(out):
 out.exposure=Exposure('cockburn')
 confection(out);pressings(out);shovel(out);enoteca(out)
 stills(out);plan_corner(out);inn(out);outer_angles(out)
 street_end(out);bend_terminus(out)
 out.exposure.save()
if __name__=='__main__':
 with File('cockburn')as out:main(out)
