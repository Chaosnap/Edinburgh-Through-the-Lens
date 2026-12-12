"""Check endpoints and midpoints in Cycles with live parallax."""
from itinerary import takes
from folio import optics
import lightprint
lights=lightprint.stock(sc)('Calton')
sc.cycles.denoising_use_gpu=True;sc.cycles.denoiser='OPTIX'
sc.cycles.adaptive_threshold=.058
sc.render.use_persistent_data=True
ev=float(sc.view_settings.exposure)
for ticket in args.views.split(','):
 key=ticket[0];o=takes[key]
 for step in (ticket[1:]or '024'):
  t=int(step)/4
  p,q,mm,gate,focus=o.view(t)
  ca=bpy.data.cameras.new(o.name)
  ob=bpy.data.objects.new(ca.name,ca)
  group('98 / Camera check').objects.link(ob)
  ca.lens=mm;ca.shift_y=gate;ca.sensor_fit='HORIZONTAL';ca.sensor_width=36.;ca.clip_end=2800;ca.clip_start=.071
  ob.location=p;ob.rotation_euler=lens.aim(p,q);optics(ob,focus,o.stop)
  sc.camera=ob;sc.render.resolution_percentage=100;sc.render.resolution_x=args.width;sc.render.resolution_y=int(args.width*9/16)
  sc.view_settings.exposure=ev+o.trim
  sc.render.filepath=str(root/args.dir/(args.tag+'-'+key+step+'.png'))
  bpy.ops.render.render(write_still=True)
  print('GATE',key,step,flush=True)
args.views='none'
