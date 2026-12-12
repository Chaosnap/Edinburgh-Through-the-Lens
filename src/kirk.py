"""Generate St Giles' Cathedral, Parliament Square memorials and the Scott Monument."""
from kirk_craft import *
import kirk_crown,kirk_burn,kirk_aisles,kirk_shrine,kirk_annex,kirk_thistle,kirk_scott,kirk_economist,kirk_mercat,kirk_duke,kirk_square,kirk_hay,kirk_landing
def main(out):
 up=out.group('08 / The High Kirk','St Giles’ Cathedral and Parliament Square. The nave, transepts, external wall planes, crossing, arches and furnishings are independent exterior elements.',HES='LB27381',OSM='42407060')
 out.exposure=Exposure('kirk')
 out.exposure.res=14
 kirk_crown.build(out,up)
 kirk_burn.arms(out,up)
 kirk_aisles.aisle_build(out,up)
 kirk_hay.west(out,up);kirk_landing.landing(out,up)
 kirk_annex.transepts(out,up)
 kirk_thistle.chapel(out,up)
 out.exposure.save()
 out.exposure=None
 square=out.group(up+' / Parliament Square','The stone cross, the bronze and stone memorials, benches and castings of the square and High Street.')
 kirk_economist.smith_site(out,square)
 kirk_mercat.mercat(out,square)
 kirk_duke.duke(out,square)
 kirk_square.square(out,square)
 kirk_scott.build(out)
if __name__=='__main__':
 with File('kirk')as out:main(out)
