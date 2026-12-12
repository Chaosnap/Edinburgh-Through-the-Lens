"""The two sides of East Princes Street Gardens, above the rail cutting."""
from craft import File
from garden_ground import ground,lawn
from garden_plan import orchard
from garden_stairs import terrace
from garden_metal import metal
from garden_hill import monument
from garden_planting import planting
def build(out):
 root=out.group('12 / East Princes Street Gardens','The two steep banks below the Scott Monument and Market Street, with late-season tree crowns.',OSM='5585005')
 turf,tar=ground(out,root)
 terrace(out,root)
 metal(out,root)
 monument(out,root)
 orchard(out,root,lawn)
 planting(out,root,turf,tar)
if __name__=='__main__':
 with File('garden')as out:build(out)
