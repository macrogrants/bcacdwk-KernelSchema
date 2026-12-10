"""Join static PTX and SASS by the entire mangled kernel name from one nvcc build."""
import collections,csv,hashlib,pathlib,re,subprocess
D=pathlib.Path.home()/'gpu_wiki_collect_20261203/h1/b300-validation/cutlass-example89/r03-b-chain'
OUT=pathlib.Path(__file__).resolve().parent
ptx=next((D/'keep').glob('*.ptx'));cubin=D/'keep'/ptx.with_suffix('.cubin').name
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(cubin)==sha(D/'bin.2.sm_103a.cubin')
assert sha(D/'keep/bin_dlink.cubin')==sha(D/'bin.1.sm_103a.cubin')
pt=collections.defaultdict(list);sass=collections.defaultdict(list)
for n,l in enumerate(ptx.read_text().splitlines(),1):
    m=re.search(r'\.entry\s+([^ (]+)',l)
    if m:fn=m[1]
    m=re.search(r'\b(tcgen05\.mma\.cta_group::[12]\.kind::mxf4nvf4\.block_scale\.block16)\b',l)
    if m:pt[fn].append((n,m[1]))
for l in subprocess.check_output(['cuobjdump','--dump-sass',str(cubin)],text=True).splitlines():
    m=re.search(r'^\s*Function : (\S+)',l)
    if m:fn=m[1]
    m=re.search(r'/\*([\da-f]+)\*/\s+(?:@!?\w+\s+)?(UTCOMMA(?:\.2CTA)?\.BLOCK16)\b',l)
    if m:sass[fn].append(('0x'+m[1],m[2]))
assert set(pt)==set(sass) and len(pt)==2
with (OUT/'r03_b_chain.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['mangled_function_sha256','example_source','inline_wrapper_line','ptx_blob_sha256','ptx_mnemonic','ptx_lines','cubin_sha256','sass_mnemonic','sass_pcs','boundary'])
    for fn in pt:
        names={op for _,op in pt[fn]};sns={op for _,op in sass[fn]}
        assert len(names)==len(sns)==1
        op=names.pop();sm=sns.pop()
        assert ('::2' in op)==('.2CTA' in sm)
        w.writerow([hashlib.sha256(fn.encode()).hexdigest(),'examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu','include/cute/arch/mma_sm100_umma.hpp:'+('2006' if '::2' in op else '1937'),sha(ptx),op,','.join(str(n) for n,_ in pt[fn]),sha(cubin),sm,','.join(n for n,_ in sass[fn]),'same function, same cubin, static sites only; no debug per-PC mapping or dynamic sample'])
