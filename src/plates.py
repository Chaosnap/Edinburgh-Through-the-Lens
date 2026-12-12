"""A complete native print and the associated NVIDIA passes. Camera and exposure
are stored in the same units used in the editable project.
"""
import northlight as nl
import lightprint as lp
def create(sc,tree,src,dst):
 d=lp.wet(sc,tree,src,dst)('Calton')
 sc.cycles.adaptive_threshold=.0105 if sc.cycles.samples>=96 else .021
 sc.cycles.adaptive_min_samples=18 if sc.cycles.samples>=80 else 10
 sc.cycles.denoising_prefilter='ACCURATE'
 sc.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'
 sc.cycles.filter_width=1.33
 return d
def focus(cam,f,stop=5.6):
 d=cam.data.dof;d.use_dof=True;d.focus_distance=f
 d.aperture_fstop=stop;d.aperture_blades=9
 d.aperture_rotation=.184
focus(cams['01'],112.5,8.6)
focus(cams['06'],17.14,4.3)
for k,ob in cams.items():
 if ob.get('Focus m'):focus(ob,ob['Focus m'],ob['Aperture'])
nl.stock['Forth']=(.805,.88,.217,1,1)
nl.stock['Silver']=(.588,.699,.191,2,1)
nl.stock['Amber']=(.617,.658,.176,1,2)
def develop_only(seconds=0.):
 import json
 data=[];d=root/args.dir;source=root/'cache'/'guides'/args.tag
 nl.enable()
 try:
  for k in args.views.split(','):
   lens.select(sc,cams[k],args.width)
   stem=args.tag+'-'+k
   source=root/'cache'/'guides'/args.tag
   if (source/k).is_dir():source=source/k
   for s,which in enumerate(passes):
    r=nl.process(sc,source,d/(stem+'-native.png'),d/(stem+'-'+which+'.png'),which,stream=s)
    r.update(camera=k,spp=args.samples,native_time=seconds);data.append(r)
    (d/(args.tag+'-DLSS5.json')).write_text(json.dumps(data,indent=2),'utf8')
 finally:nl.engine.shutdown()
passes=os.environ.get('PLATE_STOCK','Haar,Forth,Silver,Amber').split(',')
if globals().get('redevelop'):develop_only(redevelop)
else:nl.compare(sc,cams,root/args.dir,args.tag,args.views.split(','),args.width,passes,hook=create)
args.views='none'
