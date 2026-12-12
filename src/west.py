"""Stair district from Cockburn Street to the High Street."""
from advocates import *
from weather import Exposure
def main(out):
 out.exposure=Exposure('market')
 path=out.group('05 / Advocate’s Close / W. Chambers · 1882','Pressed against the stepped ground east of the public close, leading into the redeveloped courts.',OSM='289421059 · 69907228',HES='LB30085')
 course(out,path);lower(out,path);narrow(out,path);upper(out,path)
 out.exposure.save()
if __name__=='__main__':
 with File('west') as out:main(out)
