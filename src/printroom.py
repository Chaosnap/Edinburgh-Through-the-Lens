"""The plate edition, with one linked camera scene per printed gate.
Called by blend.py with --cameras albumcam.py. All objects and materials are shared.
"""
from editions import edition
import lightprint
import folio, json
selection=json.loads((root/'manifests'/'selection.json').read_text('utf8'))
picks={item['id']:rank for rank,item in enumerate(selection,1)}
def printroom():
 change=lightprint.stock(sc)
 d=change('Calton')
 sc.cycles.denoising_use_gpu=True;sc.cycles.denoiser='OPENIMAGEDENOISE'
 sc.cycles.adaptive_threshold=.0105;sc.cycles.adaptive_min_samples=18
 sc.cycles.denoising_prefilter='ACCURATE'
 sc.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'
 sc.cycles.filter_width=1.33;sc.render.fps=24
 sc.render.image_settings.color_depth='16'
 sc.render.use_motion_blur=False
 sc.render.image_settings.compression=17
 sc['World']='Calton. Overcast Soil + Citrus Orchard Road. Sky break at 26 degrees.'
 sc['Edition']='Print cameras share the same collection tree. Choose a scene by plate number.'
 sc['Finishing']='Cycles + depth in Blender. NVIDIA DLSS 5 applied separately after render, see guide.'
 sc['Revision']='2026-12-12   /   After the rain'
 for w in bpy.context.screen.areas:
  if w.type=='VIEW_3D':w.spaces.active.use_local_camera=False
 notes=['爱丁堡之花    /    THE FLOWERS OF EDINBURGH','',
 '右上角场景选择器切换组照。所有摄影机使用同一份实际街区几何。','在三维视图里按数字键盘 0 退出或返回相机。Home 会将全区放入视图。','F12 输出当前相机的 Cycles 原片。正式照片另经本机 DLSS 5 处理，详见外部文档。','相机和现实中的地标可在大纲视图中按名字搜索。单位为米，垂直轴为海拔。','旧城位于站房以南，桥上正前方向为真方位 165.35°。','',
 'Choose a scene by number for each linked print view.','Camera gate, focus, framing and exposure have been retained.', 'All locations share one collection hierarchy. No reference photograph in the scene.', 'All cameras and materials can be edited. Keep a copy before changing the shared set.','',
 '© OpenStreetMap contributors, ODbL. Scottish public sector LiDAR, OGL v3.0.', 'Materials and sky from Poly Haven (CC0) and original work. See guide for credits.','']
 ev=float(sc.view_settings.exposure)
 objcount=len(bpy.data.objects)
 for i,(key,tag,look,name,label,story)in enumerate(edition,1):
  view=sc if i==1 else sc.copy()
  if len(bpy.data.objects)!=objcount:raise RuntimeError('Unexpected duplicate geometry')
  if view!=sc and view.compositing_node_group==sc.compositing_node_group:
   view.compositing_node_group=sc.compositing_node_group.copy()
  tree=view.compositing_node_group
  tree.name='Calton  /  print %02d'%i
  for n in tree.nodes:
   if n.bl_idname=='CompositorNodeRLayers':n.scene=view
  view.name='%02d   ·   %s'%(i,name)
  cam=cams[key]
  # sc.copy() also copies plate 01's custom properties.
  if 'Selection' in view:del view['Selection']
  if f'{i:02}' in picks:
   view['Selection']=cam['Selection']=picks[f'{i:02}']
   view.name+='  ★'
  lens.select(view,cam)
  if key=='01':view.render.resolution_x=2488;view.render.resolution_y=3106
  view.cycles.samples={'01':156}.get(key,{'II-Market':128,'III-Closes':136,'IV-HighStreet':144}.get(tag,128))
  view.view_settings.exposure=ev+float(cam.get('EV offset',0.))
  view['Print']=key;view['Stock']=look;view['Title']=label
  view['Negative']=tag+'-'+key+'-native.png'
  view.render.filepath='//plates/Print%02d_'%i
  notes.append(view.name+'   /   '+label+'    '+str(round(cam.data.lens,1))+' mm')
  print('PRINT',view.name,view.render.resolution_x,view.render.resolution_y,view.render.resolution_percentage,view.view_settings.exposure,flush=True)
 msg=bpy.data.texts.new('Read me   ·   导览.txt')
 msg.write(chr(10).join(notes))
 # The initial single-view camera is native 2488 x 3106, not a render border.
 sc.render.resolution_percentage=100;sc.render.resolution_x=2488;sc.render.resolution_y=3106
 sc.frame_set(1)
 sc.camera=cams['01']
 bpy.context.view_layer.objects.active=sc.camera
printroom()
