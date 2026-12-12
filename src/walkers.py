"""Build the independent pedestrian ensemble."""
from craft import File
from walkers_model import Actor
from walkers_layout import people
from walkers_face import head
from walkers_props import outfit
from walkers_tailor import dress
import json

def perform(out,upper=False):
 group=out.group('14 / Passing through','Supporting figures, posed on the two footways and on Cockburn Street.')
 for x,y,z,h,cfg in people(upper):
  tag='W%02d'%cfg['key']
  label=cfg['coat'].capitalize()+' '+cfg['shell']+' · '+cfg['pose']
  path=out.group(group+' / '+tag+'  ·  '+label,'Locally authored metric figure + props.',
     WalkerRig=tag,X=x,Y=y,Z=z,Heading=h,Size=cfg['scale'],Body=json.dumps(cfg,separators=(',',':')))
  with out.begin(path,tag+'  ·  '+label,origin=(0,0,0))as m:
   a=Actor(m,cfg)
   dress(a);head(a);outfit(a);a.end()

if __name__=='__main__':
 with File('walkers')as out:
  perform(out)
