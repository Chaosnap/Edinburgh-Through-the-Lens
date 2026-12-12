"""Build a stand-alone edit. Use blender -b --factory-startup --app-template Video_Editing -P src/edit.py"""
import bpy,sys,os
from pathlib import Path
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'src'))
from itinerary import takes
pilot='--pilot' in sys.argv
folder=base/'output'/'edit'
out=base/'studies'/'86-Cut-Pilot.blend' if pilot else folder/'The Flowers of Edinburgh - Edit.blend'
bpy.context.preferences.filepaths.save_version=0
c=bpy.context.scene
c.name='The Flowers of Edinburgh   /   24 fps'
s=c.sequence_editor_create()
c.render.fps=24;c.render.fps_base=1.;c.render.resolution_x=1920;c.render.resolution_y=1080
c.render.resolution_percentage=100;c.render.pixel_aspect_x=c.render.pixel_aspect_y=1.
c.render.use_sequencer=True;c.render.use_compositing=False
c.render.image_settings.media_type='VIDEO';c.render.image_settings.file_format='FFMPEG'
ff=c.render.ffmpeg
ff.format='MPEG4';ff.codec='H264';ff.constant_rate_factor='PERC_LOSSLESS';ff.gopsize=48
ff.audio_codec='AAC';ff.audio_bitrate=320;ff.audio_channels='STEREO';ff.audio_mixrate=48000
c.render.filepath='//Recut.mp4'
c.view_settings.view_transform='Standard';c.view_settings.look='None'
c.sequencer_colorspace_settings.name='sRGB'
c.frame_start=1;c.frame_end=1056;c.frame_step=1
c.sync_mode='AUDIO_SYNC'
c.use_audio=True;c.use_audio_scrub=False
c.audio_volume=1
for i,title in enumerate(('Reel   /   乐队','City   /   街声','Camera   /   镜头','Paper   /   底纹','Thistle   /   蓟花','Title   /   片名','Black   /   落黑'),1):
 s.channels[i].name=title
def tint(strip,num):
 strip.select=False;strip.color_tag='COLOR_%02d'%num
 return strip
for n,(tag,ch,color,label) in enumerate([('Reel',1,2,'The Flowers of Edinburgh   /   Reel'),('Street',2,4,'Rain, wheels, steps, voices   /   Street')]):
 wav=folder/'Sound'/(tag+'.wav')
 sound=tint(s.strips.new_sound(label,str(wav),ch,1),color)
 sound.show_waveform=True;sound.volume=1.
 assert sound.duration==1056
print('AUDIO',c.audio_volume,ff.audio_mixrate)
movies=[]
for k,v in takes.items():
 name=k+' - '+v.name
 path=folder/'Footage'/(name+'.mov')
 if pilot and not path.exists():continue
 assert path.exists(),path
 strip=tint(s.strips.new_movie(name,str(path),3,v.first),5 if k in 'ABC' else 2 if k in 'DEF' else 8 if k in 'GHIJ' else 4 if k in 'KL' else 5)
 assert strip.left_handle==v.first and strip.right_handle==v.last+1 and abs(strip.fps-24)<.00001
 strip.blend_type='REPLACE';strip.blend_alpha=1
 c.timeline_markers.new(k+'   '+v.name,frame=v.first)
 print(k,strip.left_handle,strip.duration,strip.colorspace_settings.name)
 movies.append(strip)
def smooth(i,a,b):
 v=min(1,max(0,(i-a)/float(b-a)))
 return v*v*(3-2*v)
for name,channel,a,b in [('Paper',4,973,1001),('Thistle',5,982,1000),('Edinburgh',6,984,1001),('Black',7,1040,1055)]:
 img=tint(s.strips.new_image(name,str(folder/'Titles'/(name+'.png')),channel,a),3)
 img.duration=1057-a
 img.blend_type='ALPHA_OVER'
 for i in range(a,b+1):
  img.blend_alpha=smooth(i,a,b)
  img.keyframe_insert(data_path='blend_alpha',frame=i,group='End title')
 assert img.right_handle==1057
c.timeline_markers.new('Coda   /   The Flowers of Edinburgh',frame=1001)
s.active_strip=movies[0];movies[0].select=True
c.frame_set(1)
c['Notes']='14 × ProRes 422 HQ, 48 kHz float stereo music & city, adjustable four-layer end title. See readme in Text Editor.'
for a in bpy.context.screen.areas:
 if a.type=='FILE_BROWSER':
  a.type='TEXT_EDITOR'
  v=a.spaces.active
  v.show_line_numbers=False;v.show_word_wrap=True
  v.font_size=13
  v.text=bpy.data.texts.new('The cut   ·   剪辑手记.txt')
  v.text.write('\n'.join(['爱丁堡之花','The Flowers of Edinburgh','','1920 × 1080   /   24 fps   /   44 s','48 kHz stereo   /   BT.709','','空格播放。Home 显示全部。','原始剪辑保存在本目录。','另存时保留相对路径和素材。','','01    乐队    Reel','02    街声    Street','03    运镜    Camera','04    片尾底纹    Paper','05    金色蓟花    Thistle','06    标题    Edinburgh','07    淡出    Black','','关闭音轨可独立试听。','三维机位请在 Camera Reel 中改。','','The adjacent folders contain all','media for this self-contained edit.','Each strip is a graded ProRes shot,','with no extra frames at either end.','Mixed stems sum at unity gain.','','© OpenStreetMap contributors','Scottish public sector LiDAR','Traditional Scottish reel.','Credits in project guide.']))
  v.text.cursor_set(0,character=0)
 elif a.type=='SEQUENCE_EDITOR':
  v=a.spaces.active
  if v.view_type=='PREVIEW':
   v.use_zoom_to_fit=True;v.show_overlays=False
  elif v.view_type=='SEQUENCER':
   # Keep the template's timeline view. The Home command needs an active UI.
   v.use_clamp_view=True
   print('ARRANGE',a.width,a.height)
bpy.ops.wm.save_as_mainfile(filepath=str(out),relative_remap=True,compress=True)
bpy.ops.file.make_paths_relative()
c.render.filepath='//Recut.mp4'
bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)
print('KIT',len(s.strips),out)
