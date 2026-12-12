import lightprint as lp
change=lp.stock(sc)
lights=change('Calton')
sc.cycles.denoising_use_gpu=True
if args.samples<40:
 sc.cycles.denoiser='OPTIX'
 sc.cycles.adaptive_threshold=.058
