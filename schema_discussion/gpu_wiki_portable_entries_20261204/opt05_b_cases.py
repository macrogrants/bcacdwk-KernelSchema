from pathlib import Path
import csv,json,re,ast,hashlib
D=Path(__file__).resolve().parent
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
src=next(Path('/tmp/r18-fix-b-cycle').glob('*/suites/blackwell/full_gpu'))
runner=src.parent/'runners'
suite_rev=list(csv.DictReader((D.parent/'gpu_wiki_supervisor_20261203/r18_fix_b_suite_originals.tsv').open(),delimiter='\t'))
for r in suite_rev:
    p=src.parents[2]/r['file']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
tree=ast.parse((runner/'cutlass/run.py').read_text())
fs=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in {'_full_mode_args','_set_cli_option','_cpp_equal_options'}];ns={};exec(compile(ast.fix_missing_locations(ast.Module(fs,[])),'cutlass_runner','exec'),ns)
def args(items):
    d={};i=0
    while i<len(items):
        k,eq,v=items[i].removeprefix('--').partition('=');i+=1
        if not eq and i<len(items) and not items[i].startswith('--'):v=items[i];i+=1
        d[k]=v or 'true'
    return d
def vals(names,arr):
    assert len(names)==len(arr),(names,arr)
    return [f'{k}={v}' for k,v in zip(names,arr)]
def shapeproof(s,c):
    a=c.get('shape');p=c.get('params',{});kind=c.get('kind')
    if s=='cublas':
        a0=args(c['args']);assert list(map(int,(a0['m'],a0['n'],a0['k'])))==a
        return ['×'.join(map(str,a))]+[f'{k}={a0[k]}' for k in ('batch','layout','beta','epilogue')]
    if s=='cutlass':
        a0=args(ns['_full_mode_args'](c));return [f'{k}={v}' for k,v in a0.items()]
    if s=='deepgemm':
        dom={'dense':('M','N','K'),'grouped':('groups','每组M','N','K'),'masked':('groups','预期M','N','K'),'kgroup':('groups','M','N','每组K'),'pmqa':('seq_len','seq_len_kv','block_kv'),'mqa':('SQ','SK')}
        if 'einsum_dims' in c:return ['einsum_dims='+'×'.join(map(str,c['einsum_dims']))]
        key=next(k for k in dom if k in c);return vals(dom[key],c[key])
    if s=='triton':return ['×'.join(map(str,a))]
    if s=='flashattention':
        if kind=='mla_bwd' or kind=='mla' and c.get('topk'):a=a[:3]+[128,1]+a[5:]
        return vals(['B','SQ','SK','Hq','Hkv','Dq','Dv'],a)
    if s=='flashmla':
        if kind in ('dense_fwd','dense_bwd'):return vals(('B','SQ','SK','Hq','Hkv','D'),[a[0],a[1],c.get('seqlen_k') or a[1],*a[2:]])
        if kind.startswith('sparse_decode'):return vals(('B','Hq','Dqk','topk','KV长度'),a)
        if kind.startswith('sparse_prefill'):return vals(('SQ','Hq','Dqk','topk','KV长度'),a)
        return vals(('SQ','Hq','Dqk','SK','topk'),a)
    if kind=='classic_jit':
        if p['operation']=='single_prefill':return vals(('SQ','SK','Hq','Hkv','D'),a)
        if p['operation']=='apply_rope':return vals(('B','每请求 token','Hq','Hkv','D'),a)
        if p['operation']=='silu_and_mul':return vals(('rows','两倍 hidden'),a)
        if p['operation']=='top_k_sampling':return vals(('B','词表'),a)
        raise ValueError((kind,p['operation']))
    if kind=='mla_decode':return vals(('实际 B','SQ','SK','H','Dqk'),(p.get('batch',1),1,p['seq_k'],p['heads'],p['latent']+p['rope']))
    dims={'bmm':('batch','M','N','K'),'fmha':('B','S','Hkv','每KV头的Q头数','D'),'fmha_bs':('B','S','Hkv','每KV头的Q头数','D'),'gemm_bs':('L','M','N','K'),'grouped_msk':('groups','M','N','K'),'tgv':('M','N','K'),'bsa':('B','SQ','H','D','块长'),'gqa_dec':('B','Q长','Hq','Hkv','D','登记末轴'),'gqa_dec_paged':('B','Q长','Hq','Hkv','D','登记末轴'),'rmsnorm_q':('rows','hidden')}
    ans=vals(dims[kind],a)
    if kind=='bsa':ans.append(f'SK={p.get("skv_len",512)}')
    if kind.startswith('gqa_dec'):ans.extend([f'SK={p.get("seq_k",512)}','实际 kv_splits=None、reduction=auto'])
    if kind in ('fmha','fmha_bs'):ans+=vals(('SQ','SK'),[p.get('seq_q',a[1]),a[1]])
    return ans
ref={r['case']:r for r in csv.DictReader((src/'reference.tsv').open(),delimiter='\t')}
seen=set()
report=[]
for n,s in enumerate(('cublas','cutlass','deepgemm','flashattention','flashinfer','flashmla','triton'),40010):
    cs={c['id']:c for c in json.loads((src/f'cases_{s}.json').read_text())['cases']}
    pg=next((P/'profile').rglob(f'E{n}-*.md'));txt=pg.read_text().splitlines();group=''
    if s=='flashinfer' and any('manifest shape=' in x and 'CLASSIC-' in x for x in txt):
        for i,l in enumerate(txt):
            m=re.match(r'\| <a [^>]+></a>(FIF-[^ |]+) \|',l)
            if not m:continue
            c=cs[m[1]]
            if c['kind']=='classic_jit':
                txt[i]=re.sub(r'manifest shape=[0-9×]+',', '.join(shapeproof(s,c)),l)
            elif c['kind']=='grouped_msk':txt[i]=re.sub(r'，groups=(\d+)',r'，登记 groups=\1',l)
        pg.write_text('\n'.join(txt)+'\n')
    for l in txt:
        if l.startswith('## '):group=''
        if l.startswith('这一组'):group=l
        m=re.match(r'\| <a id="([^"]+)"></a>([^ |]+) \| (.*?) \| ',l)
        if not m:continue
        k=m[2];assert k in cs and k not in seen and m[1]==k.lower()
        seen.add(k);r=ref[k];v=shapeproof(s,cs[k])
        for field in v:
            assert field in m[3] or field in group,(k,field,m[3],group)
        assert f'{r["launch_ordinal"]} · '+chr(96)+'/'.join(r[x] for x in ('grid','block','cluster'))+chr(96) in l,k
        assert f'{int(r["cycles_median"]):,}（{int(r["cycles_min"]):,}–{int(r["cycles_max"]):,}）' in l and f'{int(r["sm_clock_khz"]):,}' in l,k
        report.append((s,k,' / '.join(v),r['launch_ordinal'],r['cycles_median'],r['sm_clock_khz']))
assert set(ref)==seen and len(seen)==500
with (D/'opt05_b_case_checks.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['suite','case','checked_runtime_axes_or_CLI','ordinal','active_max_median','SM_kHz']);w.writerows(report)
print('verified',len(seen),'public reference windows, coordinate assertions',sum(1+row[2].count(' / ') for row in report),'plus all ordinals/geometries/clocks/three cycle summaries; 7 manifests and 7 runners matched pinned SHA')
