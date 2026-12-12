"""Selected microphone positions, expression layers and articulations. CC0."""
from library import *
import re
C1={
 'pipe':('Baroque Alto Recorder/',r'_(Stac|Sus)_.*[34]_'),
 'clarsach':('Folk Harp/',r'.*[1234]_v3_'),
 'steel':('Strumstick/',r'.*[234]_vl[23]_'),
 'bell':('Tubular Bells 1/',r'_(D4|A#3|E4|G#3)_(p|ff)_rr1'),
 'clap':('Claps/',r'Clap_rr'),
 'frame':('Frame Drum/',r'.*'),
 'rope':('Snare Drum, Rope',r'(hi_sn.*vl[245]|low_sn.*vl[234]|stick).*rr[12]'),
 'thunder':('Bass Drum 1/',r'_v[457]_'),
 'ring':('Tambourine 1/',r'.*'),
 'shake':('Shaker, Large/',r'.*'),
 'surf':('Suspended Cymbal 1/',r'cresc|hit_mf_rr1|hit_mp_rr2|bow-2')
}
C2={
 'fiddle':('Solo Violin/Arco',r'.*_[A-G]#?[2345]_f'),
 'cut':('Solo Violin/spic',r'.*_[A-G]#?[2345]_v2'),
 'viols':('Violin Section/susVib',r'_v2'),
 'violshort':('Violin Section/Spic',r'_v2'),
 'pluck':('Solo Contrabass/Pizz',r'.*_v3_'),
 'cello':('Cello Section/susvib',r'.*[123]_v3_'),
 'reel':('Cello Section/spic',r'_v2_'),
 'horn':('F Horn/sus',r'_v2_'),
 'flute':('Flute/susNV',r'_v[23]_')
}
def grouped():
 for k,colors in [('VCSL',C1),('VSCO-2-CE',C2)]:
  db=lib(k)
  for voice,(q,pattern) in colors.items():
   yield voice,k,db,[r for r in db['files']if q in r[0]and r[0].endswith('.wav')and re.search(pattern,Path(r[0]).name)]
if __name__=='__main__':
 with ThreadPoolExecutor(6) as pool:
  for voice,k,db,rows in grouped():
   print(voice,len(rows),round(sum(n for p,n,h in rows)/1e6,1),'MB',flush=True)
   jobs=[pool.submit(acquire,k,db,r)for r in rows]
   for j in as_completed(jobs):
    try:j.result()
    except Exception as e:print('network',e,flush=True)
