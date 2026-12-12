"""Serialise independent small renders on a shared GPU, including study cameras."""
import subprocess,sys,os,time
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def run():
 return subprocess.call([os.environ.get('BLENDER','blender'),'-b','--factory-startup','--python-exit-code','5','-P','src/blend.py','--',*sys.argv[1:]],cwd=root)
if __name__=='__main__':
 if os.name!='nt':sys.exit(run())
 import msvcrt
 with open(root/'cache'/'preview.lock','a+b')as f:
  f.seek(0)
  while True:
   try:msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1);break
   except OSError:time.sleep(1.)
  try:sys.exit(run())
  finally:
   f.seek(0)
   msvcrt.locking(f.fileno(),msvcrt.LK_UNLCK,1)
