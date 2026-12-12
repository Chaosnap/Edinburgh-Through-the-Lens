"""Each entry is an actual photographic gate in the survey space.
Terminal values: vertical shift, focal plane in metres, f-number and EV trim.
"""
shots={
 'Return':('North to Princes Street',(-1.36,191.27,62.794),(23.193,21.78,62.84),40.2,(2752,1872),.111,67.43,5.02,.013),
 'Giles':('St Giles’ Cathedral  ·  the High Kirk',(-46.581,317.606,87.622),(11.005,336.617,96.719),27.46,(2816,2184),.122,41.54,6.5,-.004),
 'Scott':('A lamp above the steps  ·  Scott Monument',(26.432,295.32,86.958),(32.072,266.74,86.994),55.7,(2160,2880),-.058,16.5,8.1,.163),
 'Arch':('In the pend  ·  Advocate’s Close',(26.806,297.354,87.395),(31.635,268.12,86.531),52,(2024,2824),-.063,12.6,6.6,.223),
 'Towers':('Market Street  ·  the roundabout',(1.0,142.991,61.798),(-.934,201,62.15),40,(2368,2336),.178,38.,6.3,-.011),
 'Slate':('The weathervane  ·  Motel One',(5.404,185.356,79.256),(12.106,197.811,79.685),36,(2240,2544),.048,10.75,4.1,.105),
 'Turret':('The old Cockburn Hotel',(-1.616,185.166,62.563),(-11.236,194.409,67.139),22.4,(2184,2456),.099,10.3,5.7,.12),
 'Air':('Looking east across the railway gardens',(36.994,27.583,84.559),(.473,201,85.14),81.4,(2712,2240),.029,172.,6.3,-.105),
 'Malt':('The Malt Shovel  ·  Cockburn Street',(-24.904,228.091,66.581),(-42.021,226.158,67.046),35.5,(2720,2016),.105,13.16,4.5,.31),
 'Rise':('Warriston’s Close',(-10.77,225.426,66.102),(-8.713,240.132,71.884),22,(2056,2608),.09,10.57,5.2,.19),
 'Wynd':('A turn above the old pump house',(29.04,252.82,77.697),(31.157,239.681,75.065),23,(2096,2464),.152,8.3,4.8,.26),
 'Advocate':('The Devil’s Advocate  ·  rain on the threshold',(29.025,236.05,74.64),(33.14,241.053,74.999),20.5,(2296,2464),.161,5.36,3.6,.24),
 'Amber':('Glasses in the old pump house',(33.693,238.112,75.376),(39.142,240.778,75.54),30.75,(2640,1744),.025,4.69,2.65,-.501)
}
def add(cams,group):
 import bpy,lens
 c=group('00 / Cameras / Prints')
 for key,(detail,p,q,mm,frame,rise,focus,stop,trim)in shots.items():
  cam=bpy.data.cameras.new('Print  ·  '+detail);ob=bpy.data.objects.new(cam.name,cam);c.objects.link(ob)
  cam.lens=mm;cam.sensor_fit='HORIZONTAL';cam.sensor_width=36.;cam.clip_start=.06;cam.clip_end=2200.;cam.shift_y=rise
  cam.display_size=.47;cam.passepartout_alpha=1.
  ob.location=p;ob.rotation_euler=lens.aim(p,q)
  ob['Plate width'],ob['Plate height']=frame
  ob['Focus m']=focus;ob['Aperture']=stop;ob['EV offset']=trim;ob['Key']=key
  cams[key]=ob
def optics(cam,f,stop=5.6):
 d=cam.data.dof;d.use_dof=True;d.focus_distance=f
 d.aperture_fstop=stop;d.aperture_blades=9;d.aperture_rotation=.184
def calibrate(cams):
 optics(cams['01'],112.5,8.6)
 optics(cams['06'],17.14,4.3)
 for ob in cams.values():
  if ob.get('Focus m'):optics(ob,ob['Focus m'],ob['Aperture'])
