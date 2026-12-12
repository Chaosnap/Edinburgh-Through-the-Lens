"""High Street opposite St Giles' Cathedral."""
from pends import *
import bothwell,weavers
def main(out):
 out.exposure=Exposure('mile')
 path=out.group('07 / High Street / 343–363 · Advocates and Roxburgh','Two pend entrances and the tenement over them. Gables and pot clusters face the bridge.',HES='LB29050',OSM='288813518')
 mile_front(out,path);north(out,path);returns(out,path)
 for row in THROATS:bore(out,path,row)
 bothwell.main(out)
 weavers.main(out)
 out.exposure.save()
if __name__=='__main__':
 with File('mile')as out:main(out)
