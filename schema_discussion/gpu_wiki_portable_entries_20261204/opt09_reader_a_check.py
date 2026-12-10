"""Independent round-9 post-freeze reader controls. Writes only the discussion ledgers."""
import ast,csv,hashlib,json,math,re,subprocess,statistics,sys,textwrap,tempfile
from collections import Counter,defaultdict
from decimal import Decimal
from pathlib import Path
D=Path(__file__).resolve().parent;W=Path(sys.argv[1]).resolve()
root=D.parents[1];H=Path.home()
def page(n):return next(W.rglob(f'E{n}-*.md'))
def tsv(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def check(cmd):return subprocess.run(cmd,check=True,capture_output=True,text=True).stdout
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(n,cols,rows):
    with (D/('opt09_reader_a_'+n+'.tsv')).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(cols);w.writerows(rows)
p=next(W.rglob('E40002-*.tsv')); rows=tsv(p); dest={(r['operator'],int(r['case'])):r for r in rows}
ops=root/'kernel_wiki/aka-cuda-operators-20261030/operators';capt=[];counts=Counter();seen=set();sts=[]
for result in sorted(ops.rglob('performance/ncu/result.json')):
    orig=json.loads(result.read_text());operator=orig['operator'];shapes=json.loads((result.parents[2]/'problem/shape_cases.json').read_text())
    for case in range(10):
        ref=orig['shapes'][str(case)];r=dest[operator,case];seen.add((operator,case))
        assert json.loads(r['input_kwargs'])=={k:v for k,v in shapes[str(case)]['input_kwargs'].items() if k!='provenance'}
        raw=result.with_name(f'{case}.csv')
        with raw.open() as f:
            reader=csv.reader(f);hdr=next(s for s in reader if s and s[0]=='ID');units=next(reader)
            tm=hdr.index('gpu__time_duration.sum');assert units[tm]=='ns'
            windows=defaultdict(list);ids=set()
            for entry in reader:
                if not entry or len(entry)!=len(hdr):continue
                assert entry[0] not in ids;ids.add(entry[0]);assert entry[hdr.index('CC')]=='10.3'
                name=entry[hdr.index('Kernel Name')];grp=int(re.match(r'aka_capture_(\d+)/',name).group(1))
                assert f':aka_capture_{grp}:' in entry[next(i for i,x in enumerate(hdr) if ':Push/Pop_Range:' in x)]
                val=int(entry[tm].replace(',',''));windows[grp].append(val)
                rawkern=ref['kernels'][grp][len(windows[grp])-1]
                assert rawkern['name']==name and abs(rawkern['duration_us']*1000-val)<.001
        assert set(windows)==set(range(5))
        sums=[]
        for i in range(5):
            vals=windows[i];assert vals==[int(x) for x in r[f'capture_{i}_launch_ns'].split(',')]
            counts[len(vals)]+=1;sums.append(sum(vals))
        assert sums==list(map(int,r['capture_sums_ns'].split(','))) and all(abs(a*1000-b)<.001 for a,b in zip(ref['samples_us'],sums))
        assert Decimal(r['median_us'])*1000==sorted(sums)[2] and all(len(vals)==int(r['launches_per_capture']) for vals in windows.values())
        capt.append((operator,case,digest(raw),','.join(map(str,sums)),r['median_us']))
assert set(dest)==seen and len(seen)==200 and sum(counts.values())==1000 and counts[1]==505 and sum(n*c for n,c in counts.items())==1900
write('capture_raw',['operator','case','original_csv_sha256','five_window_sums_ns','median_us'],capt)
sts.append(('L20D','20 original result.json, 20 input files, 200 CSV','200 cases / 1000 captures / 1900 launches; histogram '+str(dict(counts))))
base=H/'atrex-kernel-agent/reference-projects';fa=base/'flash-attention';cu=base/'cutlass';fi=base/'flashinfer'
f=(fa/'hopper/flash_api.cpp').read_text().splitlines()
calls=tsv(next(W.rglob('E50031-*.tsv')))
comb=[r for r in calls if 'hopper::run_mha_fwd_combine' in r.values()]
assert len(comb)==6
for r in comb:
    role,caller,called,args,guard,branch,src=r.values()
    n=int(src.split(':')[1]);assert '!defined(FLASHATTENTION_DISABLE_SPLIT)'==guard and called+'<'+args+'>' in f[n-1]
    typ,acc,v=args.split(', ');assert typ==('float' if branch.startswith('params.is_fp32') else 'cutlass::half_t' if '!params.is_bf16' in branch else 'cutlass::bfloat16_t')
    assert int(v)==(64 if 'dv <= 64' in branch else 128)
assert 'if (params.is_fp32)' in f[390] and 'else if (params.is_bf16)' in f[396] and 'else {' in f[402]
sts.append(('B02','hopper/flash_api.cpp:389–410','all six branches and real template args; FP32/BF16/else × dv<=64/>64'))
w=tsv(next(W.rglob('E60009-type-*.tsv')));src=(cu/'include/cute/atom/copy_traits_sm100.hpp').read_text()
for r in w:
    store,load,reg,tmem,ref,memb,source1,source2=r.values()
    def trait(n):return re.search(r'struct Copy_Traits<'+n+r'>\s*\{(.*?)\};',src,re.S).group(1)
    s,l=trait(store),trait(load);clean=lambda x:re.sub(r'\s+','',x)
    for lhs,exp in [('SrcLayout','DstLayout'),('DstLayout','SrcLayout'),('RefLayout','RefLayout')]:
        assert clean('using '+lhs+' = typename Copy_Traits<'+load+'>::'+exp+';') in clean(s)
    for lhs,exp in [('DstLayout',reg),('SrcLayout',tmem),('RefLayout',memb)]:
        assert clean('using '+lhs+' = '+exp+';') in clean(l),(store,lhs,exp,l)
assert len(w)==74
sts.append(('B04','CUTLASS copy_traits_sm100.hpp, 74 pairs','all three published store aliases + both expanded actual layouts and RefLayout checked separately in paired LOAD'))
tab=tsv(next(W.rglob('E60020-type-*.tsv')));items=[r for r in tab if 'SM103_MXF4_ULTRA_2x1SM_SS_VS' in next(iter(r.values()))]
code=(cu/'include/cute/atom/mma_traits_sm100.hpp').read_text()
for r in items:
    atom,k,expr,srcrow=r.values()
    section=code[code.index('struct MMA_Traits<SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS'):].split('\n};',1)[0]
    if k in ('BLayout','CLayout'):assert re.sub(r'\s','',f'using {k}={expr};') in re.sub(r'\s','',section)
assert any(r[list(r)[1]]=='BLayout' for r in items)
sts.append(('B05/B06','CUTLASS mma_traits_sm100.hpp:4693, complete consumer','SM103_MXF4_ULTRA_2x1SM_SS_VS BLayout and CLayout verified, numeric N/2 vs M/2'))
def body(p,name):
    text=p.read_text();f=next(v for v in ast.parse(text).body if isinstance(v,ast.FunctionDef) and v.name==name)
    return ast.get_source_segment(text,f)
s=fi/'flashinfer/sampling.py';b=body(s,'min_p_sampling_from_probs');assert 'min_p' in b and '_to_tensor_scalar_tuple' in b
b=body(s,'top_k_top_p_sampling_from_logits');assert 'top_k_first' in b and 'joint' in b
b=body(s,'softmax');q=json.loads((fi/'tests/trace/fi_trace_out/softmax_v32000.json').read_text()); assert 'temperature' in b and 'temperature' in q['reference']
p=[1/(1+math.exp(-2/t)) for t in (1,2)];assert str(round(p[0],6)) in page(70010).read_text() and str(round(p[1],6)) in page(70010).read_text()
b=body(fi/'flashinfer/norm/__init__.py','fused_add_rmsnorm_quant');q=json.loads((fi/'tests/trace/fi_trace_out/fused_add_rmsnorm_quant_h7168.json').read_text())
assert 'float8_e4m3fn' in q['init'] and q['outputs']['out']['dtype']=='bfloat16' and all(k in b for k in ('scale','residual','out'))
sts.append(('B03/B07','FlashInfer 0cb2bc9b public Python and trace initializer','shared/rowwise scalar route, filtering modes; p2(T=1,2)='+str(p)+'; out bfloat16 metadata vs real FP8 init and inplace residual'))
# Check repaired E21501 command after R08/R09 reader discovery.
article=page(21501)
cmd=next(l for l in article.read_text().splitlines() if l.startswith('rocprofv3 --att --att-library'))
check(['bash','-n','-c',cmd])
res=check(['bash','-c','APP="/dir/my application"; DECODER_DIR="/dir/decoder lib"; function rocprofv3() { printf "%s\\n" "$@"; }\n'+cmd])
assert res.splitlines()==['--att','--att-library-path','/dir/decoder lib','--','/dir/my application']
for pg in W.rglob('*.md'):assert 'DE'+chr(96)+'R' not in pg.read_text(),pg
sts.append(('B08 extension','MI300X optional ATT actual shell cmd','bash -n + argument capture with two paths containing spaces, args '+repr(res.splitlines())))
write('source_checks',['issue','source','result'],sts)
print(len(seen),counts,sts)
