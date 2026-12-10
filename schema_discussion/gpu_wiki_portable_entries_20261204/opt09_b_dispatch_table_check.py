"""Match the published dispatch predicates against the observations produced by the pinned C++ bodies."""
import re,collections,csv
from opt09_b_trace_sources import W,D
rows=list(csv.DictReader((W/'programming/cuda-cpp/E50031-flashattention-specializations.tsv').open(),delimiter='\t'))
raw=list(csv.DictReader((D/'opt09_b_dispatch_tests.tsv').open(),delimiter='\t'))
def selected(r,disabled,env):
    s='('+r['preprocessor_guard']+') && ('+r['selection']+')'
    s=re.sub(r'defined\(FLASHATTENTION_DISABLE_(\w+)\)',lambda m:str(m[1] in disabled),s)
    s=s.replace('first_enabled_ge(params.d)','q').replace('params.','').replace('&&',' and ').replace('||',' or ')
    s=re.sub(r'!(?!=)',' not ',s)
    return eval(s.strip(),{'__builtins__':{}},env)
def dt(value):
    return 'b' if value=='cutlass::bfloat16_t' else 'h' if value=='cutlass::half_t' else 'e' if value=='cutlass::float_e4m3_t' else 'f' if value=='float' else (_ for _ in ()).throw(ValueError(value))
lookup={'F':'hopper::run_mha_fwd_constexpr','B':'hopper::run_mha_bwd_constexpr','C':'hopper::run_mha_fwd_combine','L':'csrc/flash_attn::run_mha_fwd'}
counts=collections.Counter();touched=set()
for r in raw:
    k=r['entry'];i=r['inputs'].split();disabled=set(r['build_macros'].split(','));env={};c=[]
    if k=='F':
        a,t,d,v=i;d,v,a=map(int,(d,v,a));env.update(d=d,dv=v,Arch=a,is_e4m3=t=='e',is_bf16=t=='b',q=next(h for h in (64,96,128,192,256) if h>=d and 'HDIM'+str(h) not in disabled))
    if k=='B':env.update(is_bf16=i[0]=='1',d_rounded=int(i[1]))
    if k=='C':env.update(is_bf16=i[1]=='1',is_fp32=i[0]=='1',dv=int(i[2]))
    if k=='L':env.update(num_splits=int(i[0]),force_split_kernel=i[1]=='1')
    for j,z in enumerate(rows,2):
        if z['caller']==lookup[k] and selected(z,disabled,env):c.append(z);touched.add(j)
    if c:
        assert len(c)==1,(r,c);z=c[0];ops=z['template_operands_in_order'].split(', ')
        if k=='F':expected=' '.join((dt(ops[1]),str(a) if ops[0]=='Arch' else ops[0],ops[2],ops[3]))
        if k=='B':expected=dt(ops[1])+' '+ops[2]
        if k=='C':expected=dt(ops[0])+' '+ops[2]
        if k=='L':expected='G' if z['entry']=='run_mha_fwd_' else 'S'
    else:assert k=='B';expected='? -1'
    assert expected==r['observed'],(r,c,expected)
    counts[k]+=1
print(len(raw),dict(counts),len(touched),'published branches reached')
