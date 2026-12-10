"""Recover explicitly bounded curve arrays and typed negative rows; retain partial group counts."""
from r04_a_catalog import *
from r04_a_supplement import readtab
def go():
    opt=readtab('optimization_routes');neg={r['atom_id'] for r in opt if r['kind']=='deadpath'};more={}
    orders={}
    for a,r in batch([('get',i) for i in neg if i.startswith('d:compute_units_ext/')]).items():
        for label in ('U4_ilp_accumulators','U2_instr','U6_dep_shape','U1_unit'):
            match=re.search(r'\b'+label+r'=([^ )]+)',r['claim'])
            if match:orders[label+'='+match[1]]=a[1]
    for a,r in batch([('dead','--family','compute_units_ext',w) for w in orders]).items():
        for item in r['dead_paths']:
            if item['id'] not in neg:more.setdefault(item['id'],a)
    for a,r in batch([('get',x) for x in more]).items():
        assert r['id']==a[1];s=r.get('source_text',{})
        opt.append({'atom_id':r['id'],'group':r['id'].split('/')[0],'kind':r['kind'],'confidence':r.get('confidence'),'citation':r.get('citation'),'source_page':s.get('page'),'source_span':s.get('lines'),'source_excerpt':s.get('excerpt',False),'get_keys':list(r),'claim_chars':r.get('claim_chars'),'claim_sha256':digest(claim(r)),'discovery_argv':list(more[a[1]])})
    put('optimization_routes',sorted(opt,key=lambda x:x['atom_id']))
    print('negative',sum(r['kind']=='deadpath' for r in opt),flush=True)
    qr=readtab('quantities'); seen={r['atom_id'] for r in qr};new={};old=readtab('quantity_bounds')
    paths={r['atom_id'].split('[')[0] for r in qr if re.search(r'\[\d+\]$',r['atom_id']) and r['atom_id'].startswith(('q:arch/sync_cost.grid_barrier','q:arch/issue_cost.mma.default'))}
    for a,r in batch([('get',p) for p in paths]).items():
        p=a[1];exposed=[i for i in [r.get('id'),*r.get('other_matches',[])] if i and re.fullmatch(re.escape(p)+r'\[(\d+)\]',i)]
        n=r.get('other_match_count',0)+1
        if exposed and len(exposed)==len([r.get('id'),*r.get('other_matches',[])]) and n<=40:
            # Each exact call asks for one element of a documented zero-based array
            # whose actual returned count is known. Failed or inexact get is never evidence.
            for z in range(n):
                i=f'{p}[{z}]'
                if i not in seen:new[i]=a
    terms=['by_n','mma_shape','M64','M128','M256','N64','N128','N256','N=128','N=256','N=64','shape','linear','per-N','per_n','G1','G2','G3','G4','G5','G6','G7','G8','shape curve','tile','nonlinear','issue_slot','tile_n','roundtrip','mma pipe','管线占用','发射槽','N≤128','128x128','64x64','预测']
    for a,r in batch([('search',t,'--kind','quantity','--topic','compute','--limit','100') for t in terms]).items():
        for x in r.get('results',[]):
            i=x['id']
            if i.startswith('q:arch/issue_cost.mma.') and i not in seen:new[i]=a
    # Source group names from previous explicit source replies are searched as separate
    # measurement concepts. A revealed curve's elements can be verified as above.
    fresh=batch([('get',x) for x in new]); morepaths={i.split('[')[0] for _,i in fresh if re.search(r'\[\d+\]$',i)}
    for a,r in batch([('get',p) for p in morepaths-paths]).items():
        p=a[1];reported=r.get('other_match_count',0)+1;supplied=[r.get('id'),*r.get('other_matches',[])]
        if reported<=40 and all(i and re.fullmatch(re.escape(p)+r'\[\d+\]',i) for i in supplied):
            for ii in range(reported):
                i=f'{p}[{ii}]'
                if i not in seen and i not in new:new[i]=a
    for a,r in batch([('get',i) for i in new]).items():
        i=a[1]
        if r.get('id')!=i or not r.get('found'):continue
        src=r.get('source_text',{});ex=r.get('also_measured',[])
        qr.append({'scope':[i.split('/')[1].split('.')[0]],'atom_id':i,'dot_path':r['path'],'confidence':r.get('confidence'),'unit':r.get('unit'),'value_present':'value' in r,'value_type':type(r.get('value')).__name__,'value_sha256':digest(r.get('value')) if 'value' in r else '', 'citation':r.get('citation'),'provenance_key_type':type(r.get('provenance')).__name__,'source_page':src.get('page'),'source_span':src.get('lines'),'source_chars':src.get('chars'),'source_excerpt':src.get('excerpt',False),'also_measured_n':len(ex) if isinstance(ex,list) else int(bool(ex)),'also_measured_shape':list(ex) if isinstance(ex,dict) else list(ex[0]) if ex else [],'read_with_present':'read_with' in r,'counter_evidence_present':'counter_evidence' in r,'scope_present':'scope' in r,'query_argv':list(new[i])})
    put('quantities',sorted(qr,key=lambda r:r['atom_id']))
    for b in old:
        g=b['namespace'];n=sum(g in (json.loads(r['scope']) if isinstance(r['scope'],str) else r['scope']) for r in qr)
        b['confirmed_exact_ids']=n;b['unseen_relative_to_group_return']=int(b['get_match_count_including_first'])-n
    put('quantity_bounds',old)
    print('counts',[(b['namespace'],b['confirmed_exact_ids']) for b in old],flush=True)
    # Literal, cross-namespace name published in the README; q:arch-only search has no such prefix.
    peaks={}
    head=ask('get','tensor_peak_tflops')
    for i in [head['id'],*head.get('other_matches',[])]:peaks[i]=('get','tensor_peak_tflops')
    for a,r in batch([('search','tensor_peak_tflops','--kind','quantity','--topic',t,'--limit','100') for t in ['chip','compute','formats']]+[('derive','peak_tflops','--precision',p,'--operand-form',form) for p in ['fp16','bf16','tf32','fp8','fp4','nvfp4'] for form in ['ss','ts']]).items():
        for i in [x['id'] for x in r.get('results',[])]+[x for x in r.get('atoms_cited',[]) if isinstance(x,str)]:
            if 'tensor_peak_tflops' in i:peaks.setdefault(i,a)
    prefixes={i.split('tensor_peak_tflops')[0]+'tensor_peak_tflops' for i in peaks}
    for a,r in batch([('get',p) for p in prefixes]).items():
        for i in [r.get('id'),*r.get('other_matches',[])]:
            if i and 'tensor_peak_tflops' in i:peaks.setdefault(i,a)
    # Ask for documented precision labels on each already returned architecture family.
    ends={re.split(r'tensor_peak_tflops(?:%2E|\.)',i)[-1] for i in peaks}
    for a,r in batch([('search','tensor_peak_tflops.'+v,'--kind','quantity','--limit','100') for v in ends]).items():
        for x in r.get('results',[]):
            if 'tensor_peak_tflops' in x['id']:peaks.setdefault(x['id'],a)
    pp=[]
    for a,r in batch([('get',i) for i in peaks]).items():
        assert r['id']==a[1];pp.append({'atom_id':r['id'],'path':r['path'],'confidence':r.get('confidence'),'unit':r.get('unit'),'source_record':r.get('citation'),'discovery_argv':list(peaks[a[1]]),'value_sha256':digest(r.get('value'))})
    put('peak_sources',pp)
    print('peak literal',len(pp),head.get('other_match_count',0)+1,flush=True)
    log_file=D/(OUT+'tail_queries.tsv')
    previous={tuple(json.loads(x['argv'])):x for x in readtab('tail_queries')} if log_file.exists() else {}
    previous.update(queries)
    put('tail_queries',(previous[k] for k in sorted(previous)))
if __name__=='__main__':go()
