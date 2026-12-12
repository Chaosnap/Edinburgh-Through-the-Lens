# Study cameras are omitted from the master file.
def check(k,p,q,l=34,a=(1500,1120),rise=.13,side=0.):
 cam=bpy.data.cameras.new('Proof '+k);ob=bpy.data.objects.new(cam.name,cam)
 group('98 / Proofs').objects.link(ob)
 cam.lens=l;cam.sensor_fit='HORIZONTAL';cam.sensor_width=36;cam.clip_start=.04;cam.clip_end=2200;cam.shift_y=rise;cam.shift_x=side
 ob.location=p;ob.rotation_euler=lens.aim(p,q)
 ob['Plate width']=a[0];ob['Plate height']=a[1]
 cams[k]=ob

# Matched rays from the frame of shot 10, over the rise to the Lawnmarket.
check('uzoom',(-46.9,319.3,87.3),(11.4,333.1,87.3),27*1118/185,(185,272),(757.-645)/185,(810.-559)/185)
check('ulane',(37.5,316.5,89.39),(153.3,319.3,89.39),44,(1650,1050),.174)
check('ubow',(79.2,316.2,90.19),(65.719,305.325,90.19),22,(1328,1518),.476)
check('ucourt',(89.74,327.22,90.28),(98.492,306.257,90.28),20,(1650,1100),.189)
check('ufrench',(75.491,317.069,90.181),(97.024,333.979,90.181),26,(1650,1350),.176)
check('ubank',(109.8,318.4,91.291),(178.25,319.926,91.291),34,(1650,1090),.157)
check('uglad',(166.56,323.8,92.27),(193.04,311.416,92.27),24.5,(1460,1090),.236)
check('uhub',(164.227,318.953,92.238),(265.511,341.388,92.238),49,(1170,1590),.488)
check('uwing',(103.617,242.732,158.),(109.337,311.028,95.057),21,(1480,1260),.082)
