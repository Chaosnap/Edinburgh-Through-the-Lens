"""Camera negative. All motion, focus, exposure, cloth and musicians' timing
live in the packed .blend. Requires no render add-on to explore or play."""
from itinerary import takes
import choreography,lightprint
def timeline():
 lightprint.stock(sc)('Calton')
 sc.cycles.denoising_use_gpu=True;sc.cycles.denoiser='OPENIMAGEDENOISE'
 sc.cycles.denoising_prefilter='ACCURATE'
 sc.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'
 sc.cycles.adaptive_min_samples=6;sc.cycles.adaptive_threshold=.038
 sc.cycles.use_animated_seed=False
 sc.cycles.filter_width=1.446;sc.cycles.glossy_bounces=3
 sc.cycles.diffuse_bounces=2;sc.cycles.max_bounces=5
 sc.render.use_motion_blur=False
 sc.render.image_settings.color_depth='8';sc.render.image_settings.compression=10
 sc.name='Edinburgh    /    Camera reel'
 cameras=choreography.shoot(sc,group,''.join(takes),markers=True)
 sc.frame_start=1;sc.frame_end=1000;sc.frame_step=1;sc.render.fps=24
 sc.sync_mode='AUDIO_SYNC'
 editor=sc.sequence_editor_create()
 snd=editor.strips.new_sound('The Flowers of Edinburgh    /    48 kHz',str(root/'sound'/'Edinburgh - Film Mix.wav'),channel=1,frame_start=1)
 snd.sound.pack()
 print('SOUND',snd.frame_duration,snd.sound.packed_file is not None,flush=True)
 # Blender should render the cameras with F12, even if a new movie strip
 # is added for comparison in the sequence editor later.
 sc.render.use_sequencer=False
 sc['Revision']='12 Dec 2026   /   The Flowers of Edinburgh'
 sc['Edition']='14 shots in one continuous 3D street set. Frame 1–1000 at 24 fps. Sound runs through the final title (1056).'
 sc['World']='Calton. Rain clearing, after the last shower.'
 sc['Finishing']='The full temporal NVIDIA pass, shutter, title and mix are made externally. See guide.'
 for w in bpy.context.screen.areas:
  if w.type=='VIEW_3D':w.spaces.active.use_local_camera=False
 notes=['爱丁堡之花    /    THE FLOWERS OF EDINBURGH','',
 '三维运镜工程，1 到 1000 帧。时间轴标记切换相机，空格播放。','数字键盘 0 离开或回到取景框。摄像机、焦距、跟焦与曝光都可以修改。','所有楼房、屋顶和路面都存在于同一米制坐标系。桥头向旧城为本地 Y 轴正向。','F12 渲染当前 Cycles 原片。短片的 NVIDIA DLSS 5、快门和片尾由外部脚本完成。','配乐与音效已打包，最后 56 帧的片名留在剪辑里。','',
 '14 physical camera moves in a shared set. Use timeline markers to navigate.','The delivered film has additional temporal processing, grading, end title and sound.', 'The reference photograph is not an input to any material or camera.','',
 '© OpenStreetMap contributors, ODbL. Scottish public sector LiDAR, OGL v3.0.', 'Poly Haven, VCSL, VSCO 2 CE and BigSoundBank. Credits in guide.','']
 for key,v in takes.items():
  sc.frame_set(v.first);assert sc.camera==cameras[key],(key,sc.camera)
  assert abs(sc.view_settings.exposure-.704-v.trim)<.001,(key,sc.view_settings.exposure)
  msg=f'{key}    {v.first:04d}–{v.last:04d}    {v.mm:5.2f} mm     {v.name}'
  notes.append(msg)
  print('GATE',msg,flush=True)
 sc.frame_set(1);sc.camera=cameras['A']
 bpy.context.view_layer.objects.active=sc.camera
 msg=bpy.data.texts.new('Read me   ·   拍摄手记.txt')
 msg.write('\n'.join(notes))
timeline()
