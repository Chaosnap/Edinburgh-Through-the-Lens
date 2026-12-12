"""The small set of CC0 sound effects used to suggest wet streets.
Save the public download link, SHA-256 and licensing page for every take.
"""
from library import *
import re
from html import unescape
def pull(name):
 address='https://bigsoundbank.com/'+name+'.html'
 num=name[-4:]
 page=net(address).decode('utf8')
 if 'CC0' not in page or not('public domain' in page.lower() or 'domaine public' in page.lower()):
  raise RuntimeError('License unavailable '+name)
 title=' '.join(unescape(re.sub(r'<[^>]+>',' ',re.search('<h1[^>]*>(.+?)</h1>',page,re.DOTALL)[1])).split())
 links=re.findall(r'https://bigsoundbank.com/UPLOAD/[\w-]+/'+num+r'\.wav',page)
 assert links,(address,'No public WAV link')
 dl=links[0]
 dest=root/'location';dest.mkdir(exist_ok=True)
 out=dest/(num+'.wav')
 if not out.is_file():
  stream=net(dl)
  assert stream[:4]==b'RIFF' and stream[8:12]==b'WAVE'
  out.write_bytes(stream)
 size=out.stat().st_size;sha=hashlib.sha256(out.read_bytes()).hexdigest()
 info=dict(title=title,site='BigSoundBank',address=address,license='CC0',source=dl,size=size,digest=sha)
 (dest/(num+'.json')).write_text(json.dumps(info,indent=2,ensure_ascii=False),'utf8')
 print(name,size,sha[:10],flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(2)as pool:
  for j in as_completed([pool.submit(pull,name)for name in sys.argv[1:]]):
   try:j.result()
   except Exception as e:print(e,flush=True)
