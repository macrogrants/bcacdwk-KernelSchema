from pathlib import Path
import csv,subprocess,json,re,hashlib
D=Path(__file__).resolve().parent;W=D.parents[1]/'gpu_wiki'
PT=W/'profile/nsight-compute/nvidia-sm103/2026.1.1.0'
refs={r['case'] for r in csv.DictReader(next((Path.home()/'gpu_wiki_collect_20261203/h3/CycleScope-project/CycleScope').glob('*/suites/blackwell/full_gpu/reference.tsv')).open(),delimiter='\t')}
out=[];fail=[]
def check(s,cid,q,ok):
    if not ok:fail.append((s,cid,q))
    out.append((s,cid,q,'通过' if ok else '未通过'))
for suite in ['flashmla','deepgemm','triton','flashinfer']:
    raw=[x for x in json.load(open('/tmp/r18a_raw/'+suite+'.json'))['cases'] if x['id'] in refs]
    file=PT/('b300-'+suite+'-active-cycles.md')
    byid={m.group(1):l.split('|')[2] for l in file.read_text().splitlines() if (m:=re.search(r'\[([A-Z0-9_-]+)\]\(https.*?reference.tsv#L\d+\)',l))}
    for x in raw:
        cid=x['id'];t=byid[cid]; sh=x.get('shape',[])
        if suite=='flashmla' and x['kind'] in ('dense_fwd','dense_bwd'):
            b,sq,hq,hkv,d=sh
            for k,v in [('B',b),('SQ',sq),('SK',x['seqlen_k']),('Hq',hq),('Hkv',hkv),('D',d),('causal',str(x.get('params',{}).get('causal',True)).lower())]:
                check(suite,cid,f'{k}={v}',f'{k}={v}'.lower() in t.lower())
        elif suite=='deepgemm' and 'pmqa' in x:
            for k,v in list(zip(['seq_len','seq_len_kv','block_kv'],x['pmqa']))+[('pmqa_api',x['pmqa_api'])]:
                check(suite,cid,f'{k}={v}',f'{k}={v}'.lower() in t.lower())
        elif suite=='triton' and 'autotune_config' in x:
            for kernel,props in x['autotune_config'].items():
                check(suite,cid,kernel,kernel in t)
                for k,v in (props['kwargs']|{k:props[k] for k in ('num_warps','num_stages','num_ctas')}).items():
                    if isinstance(v,bool):v=str(v).lower()
                    check(suite,cid,f'{k}={v}',f'{k}={v}'.lower() in t.lower())
        elif suite=='flashinfer' and cid=='FIF-FMHA-FP16-R02':
            for k,v in x['params'].items():
                v='×'.join(map(str,v)) if isinstance(v,list) else (str(v).lower() if isinstance(v,bool) else str(v))
                check(suite,cid,f'{k}={v}',f'{k}={v}'.lower() in t.lower())
f=W/'programming/cute-cpp/hopper-mma-operands.md'
for r in csv.DictReader((D/'r18_a_selector.tsv').open(),delimiter='\t'):
    s=r['selector']+'_op_selector';v=r['revision'][:8]
    t=next(l for l in f.read_text().splitlines() if '>'+s+' | int32_t | uint8_t × int8_t' in l and v in l)
    check('selector',v+'/'+s,r['major_A']+'/'+r['major_B']+' '+r['static_result'],'| A、B |' in t)
f=W/'programming/cute-cpp/b300-blockscaled-gemm-layout.md';t=f.read_text();ex='examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu'
rev='e8ecfad75b44d1ad56264f5001d877e9e47fe080';src=subprocess.check_output(['git','-C',str(Path.home()/'atrex-kernel-agent/reference-projects/cutlass'),'show',rev+':'+ex],text=True);src2=next((Path.home()/'gpu_wiki_collect_20261203/h3/nvidia/cutlass').glob('59b*/'+ex)).read_text()
for rev,ori,token,formal in [('59b61c60',src2,'Shape<cute::_2, cute::_4, cute::_1>','固定 cluster 2×4×1'),('59b61c60',src2,'_128, cute::_128, Int<768>','128×128×768'),('e8ecfad7',src,'Shape<int, int, cute::_1>','Shape<int,int,_1>'),('e8ecfad7',src,'_128, cute::_256, Int<768>','(128,256,768)'),('e8ecfad7',src,'_256, cute::_256, Int<768>','(256,256,768)')]:
    check('example89',rev,formal,token in ori and formal in t)
f=W/'profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md';text=f.read_text().split('id="other-captures"')[1];s=json.load(next((Path.home()/'gpu_wiki_collect_20261203/h3/junyimei/FlashKDA').glob('*/docs/*decision*')).open());g=s['budget_table']['api_instances']['b300']
for r in g:
    c=r['ctas_per_sm'];check('FlashKDA',r['name'],'API 与寄存器理论分母',r['name'] in text and str(r['registers'])+' regs/thread' in text and str(c)+' CTA/SM' in text and 65536//(r['threads']*r['registers'])==c)
check('FlashKDA','inputs.ncu','B300 六，全部十二，缺原窗',len(s['inputs']['ncu'])==12 and sum('b300' in r['name'] for r in s['inputs']['ncu'])==6 and '六' in text and '12' in text)
with(D/'r18_a_cross.tsv').open('w') as of:
    w=csv.writer(of,delimiter='\t',lineterminator='\n');w.writerow(('family','id','independent_check','result'));w.writerows(out)
print('checks',len(out),'failed',fail[:12],len(fail))
