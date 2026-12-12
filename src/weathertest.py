import lightprint as lp
change=lp.stock(sc)
sc.cycles.denoising_use_gpu=True
sc.cycles.denoiser='OPTIX'
if args.samples<32:sc.cycles.adaptive_threshold=.054
keys=args.views.split(',')
args.views='none'
for name in os.environ.get('LIGHTS','Lead,Forth,Gilt,Loch').split(','):
 change(name)
 for k in keys:
  lens.select(sc,cams[k],args.width)
  sc.render.filepath=str(root/args.dir/(args.tag+'-'+name+'-'+k+'.png'))
  print('RAIN',name,k,flush=True)
  bpy.ops.render.render(write_still=True)
