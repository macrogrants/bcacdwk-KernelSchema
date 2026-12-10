"""CPU binary16 RN-even vs exact sums; publish expected discriminators only."""
import struct
from r08_a_build import table,DISC
def half(x):
    return struct.unpack('<e',struct.pack('<e',x))[0]
def refs(tiles):
    every_product=every_issue=wide=0.
    for products in tiles:
        for term in products:every_product=half(every_product+term)
        every_issue=half(every_issue+sum(products))
        wide+=sum(products)
    return every_product,every_issue,half(wide),wide
cases=[
 ("one-nonzero-per-following-issue",[[8*8]*32]+[[1]+[0]*31 for n in range(32)],(2048.,2048.,2080.,2080.)),
 ("one-dense-following-issue",[[8*8]*32,[1]*32],(2048.,2080.,2080.,2080.)),
 ("all-products-exact-control",[[1]*32 for i in range(2)],(64.,64.,64.,64.))]
rows=[]
for name,tiles,expected in cases:
    x=refs(tiles);assert x==expected
    rows.append([name,len(tiles)*32,len(tiles),*x,"E4M3 operands 8×8, 1×1 and 0×0 exactly representable; group1 M128 N128 K32; first issue clears input-D; each further issue reads prior D; test fresh D=F16 then D=F32."])
table(DISC/'r08_a_rounding.tsv',['pattern','logical_K','MMA_issues','if_binary16_round_each_product_add','if_binary16_round_at_each_MMA','if_final_binary16_cast_only','exact_math_F32','conditions'],rows)
