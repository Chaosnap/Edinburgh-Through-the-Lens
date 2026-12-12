"""Select individual public-domain instrument notes, at a pinned upstream commit."""
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor,as_completed
import hashlib,time,random,json,sys
root=Path(__file__).resolve().parent
samples=root/'samples'
samples.mkdir(exist_ok=True)
def net(url):
 for n in range(5):
  try:
   with urlopen(Request(url,headers={'User-Agent':'Edinburgh-Spire/1.0'}),timeout=22)as connection:return connection.read()
  except Exception as e:
   if n==4:raise
   time.sleep(n+1)
def lib(k):
 dest=samples/(k+'.json')
 if not dest.exists():
  data=json.loads(net('https://api.github.com/repos/sgossner/'+k+'/git/trees/master?recursive=1'))
  assert not data['truncated']
  dest.write_text(json.dumps(dict(source=data['url'],files=[(i['path'],i['size'],i['sha'])for i in data['tree']if i['type']=='blob']),ensure_ascii=False),'utf8')
 return json.loads(dest.read_text('utf8'))
def acquire(k,db,item):
 path,size,digest=item
 filename=samples/k/path
 if filename.exists()and filename.stat().st_size==size:return filename
 filename.parent.mkdir(parents=True,exist_ok=True)
 sha=db['source'].split('/')[-1]
 stream=net('https://raw.githubusercontent.com/sgossner/'+k+'/'+sha+'/'+quote(path))
 assert hashlib.sha1(b'blob '+str(len(stream)).encode()+b'\0'+stream).hexdigest()==digest,path
 filename.write_bytes(stream)
 return filename
if __name__=='__main__':
 for k in ['VCSL','VSCO-2-CE']:
  db=lib(k)
  from collections import Counter
  print(k,db['source'],len(db['files']))
  print(' '.join(str(i)+' '+str(j)for i,j in Counter('/'.join(p.split('/')[:2])for p,n,h in db['files'] if p.lower().endswith(('.wav','.flac','.ogg'))).items()))
