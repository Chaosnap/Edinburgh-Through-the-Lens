"""Reopen the editable timeline, check its media & render sample frames."""
import bpy,sys,os
from pathlib import Path
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'src'))
from itinerary import takes
c=bpy.context.scene;s=c.sequence_editor
pilot='Pilot.blend'in bpy.data.filepath
assert c.frame_start==1 and c.frame_end==1056 and c.render.fps==24
assert c.render.use_sequencer and c.render.resolution_x==1920 and c.render.resolution_y==1080
assert c.render.ffmpeg.audio_mixrate==48000
movies=[]
for a in s.strips:
 path=a.sound.filepath if a.type=='SOUND' else os.path.join(a.directory,a.elements[0].filename) if a.type=='IMAGE'else a.filepath
 assert path.startswith('//') and Path(bpy.path.abspath(path)).is_file(),path
 if a.type=='MOVIE':
  key=a.name[0];t=takes[key]
  assert a.left_handle==t.first and a.right_handle==t.last+1 and abs(a.fps-24)<.0001
  movies.append(key)
 if a.type=='SOUND':assert a.left_handle==1 and a.right_handle==1057 and a.volume==1.0
 print('EDIT',a.type,a.left_handle,a.right_handle,a.name)
assert pilot or (movies==list(takes) and len(s.strips)==20 and len(c.timeline_markers)==15)
checks=base/'cache'/'vse'
checks.mkdir(exist_ok=True,parents=True)
c.render.image_settings.media_type='IMAGE'
c.render.image_settings.file_format='PNG';c.render.image_settings.color_mode='RGB';c.render.image_settings.color_depth='8'
c.render.image_settings.compression=6
for f in ([1,68,487,610,1027,1047] if pilot else [1,120,121,176,177,260,261,344,345,396,397,474,475,552,553,604,605,656,657,708,709,760,761,832,833,928,929,972,987,1000,1027,1047,1056]):
 c.frame_set(f);c.render.filepath=str(checks/('%04d.png'%f))
 bpy.ops.render.render(write_still=True)
print('CHECKED VSE',len(movies),flush=True)
bpy.ops.sound.mixdown(filepath=str(checks/'mix.wav'),check_existing=False,container='WAV',codec='PCM',channels='STEREO',format='F32',mixrate=48000)
print('CHECKED AUDIO',flush=True)
