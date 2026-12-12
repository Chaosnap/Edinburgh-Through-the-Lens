"""The near approaches to the junction along Market Street."""
from craft import File
from ends_market import lower
from ends_rise import rise
from ends_mound import north
from ends_span import abutment
def build(out):
 root=out.group('13 / Market Street approaches','Side streets visible from the junction and the return across Waverley. The sections outside these views are abbreviated.')
 lower(out,root)
 rise(out,root)
 north(out,root)
 abutment(out,root)
if __name__=='__main__':
 with File('ends')as out:build(out)
