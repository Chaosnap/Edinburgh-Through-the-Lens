"""Select only verified full-size NVIDIA prints and build a portable local catalogue."""
import hashlib,json,shutil,subprocess,sys,os
from pathlib import Path
from folio import shots
root=Path(__file__).resolve().parents[1]
out=root/'Edinburgh'
photos=root/'plates'
# sequence, labels and the stock chosen at the contact sheet
edition=[
 ('01','I-Waverley','Forth','Waverley Bridge','雨停在桥上','桥面最低处的车灯，和远处圣吉尔斯大教堂的镂空王冠。'),
 ('Air','II-Market','Forth','Above the railway','铁路花园上空','向西升高，再斜看市政厅和老旅馆。屋顶之间，Warriston’s Close 的石阶一直伸向坡顶。'),
 ('Towers','II-Market','Forth','Market Street','两座角塔之间','公交车停靠处往前，白色的折线把视线带到街口。'),
 ('Turret','II-Market','Forth','The Cockburn Hotel','一至三号','门楣上方的圆浮雕、层层挑出的石托，还有留在路边的一辆自行车。'),
 ('Slate','II-Market','Forth','The weathervane','风向标','切成鱼鳞形的石板沿着尖塔收紧。隔壁的瓦片是方的。'),
 ('Malt','III-Closes','Forth','The Malt Shovel','灯亮了','沿 Cockburn Street 转弯上坡。酒馆的黄铜字先亮起来，街道还留着一点天光。'),
 ('Rise','III-Closes','Forth','Warriston’s Close','向上的路','沿扶手望去，石阶尽头又露出了桥上能看见的那面阶梯山墙。'),
 ('Wynd','III-Closes','Haar','Advocate’s Close','转过露台','顺着铜色的灯影下行，旧墙和新屋檐在窄巷里相遇。'),
 ('Advocate','III-Closes','Haar','The Devil’s Advocate','走到酒馆门前','旧泵房的木门敞开着。从街上能看到拱窗里面的灯。'),
 ('Amber','III-Closes','Haar','The old pump house','一杯琥珀色','从石阶旁经过吧台。杯口接住了整条酒架的光。'),
 ('Giles','IV-HighStreet','Forth','St Giles’ Cathedral','王冠的脚下','两个人走过石窗下。再往前，高街沿着教堂北墙继续向西。'),
 ('Arch','IV-HighStreet','Haar','Under the pend','拱廊里面','在苏格兰，穿过楼下的这种通道叫作 pend。灯光正好照到石券的接缝。'),
 ('Scott','IV-HighStreet','Forth','The Scott Monument','回望新城','巷口的灯只有几步远。越过天窗和车站山谷，是三百米外的司各特纪念碑。'),
 ('Return','V-Princes','Forth','North to Princes Street','桥的另一头','转过身沿白色栏杆往回看，铁艺路灯、两辆巴士和王子街花园依次排开。'),
]
def title(i,row):
 from PIL import Image
 key,tag,which,caption,label,story=row
 src=photos/(tag+'-'+key+'-'+which+'.png')
 manifest=json.loads((photos/(tag+'-DLSS5.json')).read_text('utf8'))
 record=next(e for e in manifest if e['file']==src.name)
 assert record['backend']=='NVIDIA DLSS 5' and record['delta']>0.01 and record['digest']==hashlib.sha256(src.read_bytes()).hexdigest()
 with Image.open(src)as im:
  w,h=im.size
  assert list(im.size)==record['resolution']
  im.verify()
 if key=='01':mm,stop,focus=36*4640/1553,8.6,112.5
 else:
  detail,p,q,mm,frame,rise,focus,stop,ev=shots[key]
  assert (w,h)==frame
 name='%02d - %s.png'%(i,caption.replace('’',"'"))
 full=out/'Plates'/name
 short=out/'Thumbnails'/('%02d.jpg'%i)
 if not full.exists()or record['digest']!=hashlib.sha256(full.read_bytes()).hexdigest():
  shutil.copy2(src,full)
  subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(src),'-frames:v','1','-vf','scale=720:720:force_original_aspect_ratio=decrease:flags=lanczos','-pix_fmt','yuvj444p','-q:v','2',str(short)],check=True)
 return dict(id=f'{i:02}',key=key,print=full.relative_to(out).as_posix(),thumb=short.relative_to(out).as_posix(),title=caption,cn=label,story=story,w=w,h=h,mm=round(mm,1),f=stop,focus=round(focus,1),stock=which,spp=record['spp'],hash=record['digest'],plate=src.name)
def build(draft=False):
 for group in ('Plates','Thumbnails','Fonts'):(out/group).mkdir(parents=True,exist_ok=True)
 for name in ['Roman','Italic','Light']:
  for ext in ['.ttf','-OFL.txt']:shutil.copy2(root/'materials/type'/(name+ext),out/'Fonts'/(name+ext))
 items=[]
 for row in edition:
  if draft and not (photos/('-'.join((row[1],row[0],row[2]))+'.png')).is_file():continue
  items.append(title(len(items)+1,row))
 data=json.dumps(items,ensure_ascii=False,indent=1)
 page=Path(__file__).with_name('book.html').read_text('utf8').replace('/*PLATES*/[]',data)
 (out/'index.html').write_text(page,'utf8')
 (out/'Manifest.json').write_text(data,'utf8')
 print(len(items),'prints',sum(r['w']*r['h'] for r in items)/1e6,'megapixels')
if __name__=='__main__':build('--draft' in sys.argv)
