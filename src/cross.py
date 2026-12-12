from cockburn_hotel import *
import royal,printing
def main(out):
 out.exposure=Exposure('cross')
 path=out.group('04 / The junction / 1 · former Cockburn Hotel','Peddie and Kinnear, 1859–61. Circular entrance, squared cap-house, corbelled tourelle and bracketed balcony.',OSM='288924186 · north',HES='LB28569')
 drum(out,path)
 cap(out,path)
 tourelle(out,path)
 long_elevations(out,path)
 path=out.group('04 / The junction / 2–4 · Old Town Royal','The Scots Baronial corner, late nineteenth century additions and former printing works.',OSM='69907225 · east',HES='LB30085')
 royal.apex(out,path);royal.heel(out,path);royal.angled(out,path);royal.ankle(out,path)
 royal.market(out,path);royal.lounge(out,path)
 printing.printworks(out)
 out.exposure.save()
if __name__=='__main__':
 with File('cross') as out:main(out)
