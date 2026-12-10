from r05_a_facts import *
from r05_a_quantity import flow
from collections import Counter
def spec(s):
    vals=[];f=''
    for token in s.split():
        if '=' in token:f,token=token.split('=')
        if token=='-':vals.append([]);continue
        vals.append(['f:'+f+'/M'+n.zfill(3) for n in token.split('+')])
    return vals
MAP={
'instruction_measured':spec('activation_math=19 27 23 20 21 22 18+24 25 26 cvt_quant=9 2 11 14 23+25 17+18 15 26 dequant_bitops=26+27 26+10 26+19 26+7 26+8 26 26 26 31 packed_half_math=22 22 34 3+22 warp_reduction=30+31 30+32 6 30 30 30+33 atomics=23 33+35 3+22 21 9 11 special_registers=7+18 7+33 7 2+7 5 35 setmaxnreg=21 21  persistent_sched=19 9 13'),
'memory_bandwidth':spec('vectorized_ldst=11 11 11+12 13 15 16 29 29 29 20 22 25 24 tcgen05_ld=56 44 45 46+50 tcgen05_st=29 30+25 tcgen05_cp=44+45 38 40 43 cp_async_bulk_tensor=23 44 33 42 30 cp_async_legacy=22 12 23 20 tma_gather_scatter=28 29 16 14 20 cluster_dsmem=25 42 atomics=7 cache_control=17+19 11 27 16'),
'sync_async':spec('mbarrier=50 50+16 19+21+51 27 28 56 55 36+37 53 named_barrier=25 24 22 7+10 31 5 fence=35 35 35 35+36 40 24 18 elect_sync=21 5+8 20 24+29 cluster_dsmem=40 15+41 21+24 51 tcgen05_alloc=52+53 29+30 55 19 tcgen05_dealloc=21+48 44 24 tcgen05_relinquish=10+11 29+30 13 tcgen05_commit=42 43+44 15+19 32+34 tcgen05_wait=18+19 19 25+27 12 tcgen05_fence=9+10 18 23 tcgen05_shift=37 7+9+10 34 tcgen05_cp=38 persistent_sched=7'),
'tensorcore':spec('tcgen05_mma=131 131 122+131 128+131 131 131 131+135 6 123 132 132 133 129 130 113+115 137 19+67 mma_sync_ldmatrix=29 7 4+9 13 31 19 22 23 30')}
def actual_anchor(f):
    g=f.replace('_','-')
    if f in {'warp_reduction','elect_sync','named_barrier','cluster_dsmem'}:return 'microbench/nvidia/B300/warp-collectives.md#'+g
    if f in {'atomics','cache_control','vectorized_ldst','tma_gather_scatter','tcgen05_cp','tcgen05_ld','tcgen05_st','tcgen05_shift','cp_async_legacy','cp_async_bulk_tensor'}:return 'microbench/nvidia/B300/memory.md#'+g
    return 'microbench/nvidia/B300/instructions.md#'+g
def patch():
    fs=tab('findings');find={r['atom_id']:r for r in fs};rcsv=tab('csv_facts');cnt=Counter()
    for r in fs:
        if r['owner']=='B':r['condition_result']='详见 r05_b_findings.tsv 同键的 engineering_result、measured_via、条件及反证字段。'
        mk=priorfind[r['atom_id']]['method']
        r['reported_method_or_test_id']=mk if mk and len(mk)<=110 and not re.search(r'(?:/home/|&&|[;]|\$\()',mk) else ('回原子 /measured_via' if mk else '原记录未给')
        sm=flags(mk,METHOD)
        r['evidence_method']=sm if sm!='未明示' or not mk else '方法类别见本行报告方法/试验名'
        r['proposed_page_anchor']=actual_anchor(r['family'])
    write('findings',fs)
    for r in rcsv:
        if not r['atom_id']:continue
        table=Path(r['source_line_key'].split(':')[0]).stem
        hits=MAP[table][cnt[table]];cnt[table]+=1
        r['corroborating_finding_ids']=hits;r['finding_citations']=[find[h]['source'] for h in hits]
        r['family_reported_methods']=[read['method'] for h in hits for read in [priorfind[h]] if read['method'] and len(read['method'])<=85 and not re.search(r'(?:/home/|;|&&|\$\()',read['method'])]
        r['platform_ref']='get p:data/arch/gb300_csv/README.md /claim 第3行'
        r['primary_anchor']=actual_anchor(r['row_family'])
    assert cnt==Counter({k:len(v) for k,v in MAP.items()}),cnt
    write('csv_facts',rcsv)
    alt={'instruction_measured.csv:29':('i:fma.rn.f16x2/merged','throughput (TElem/s)',['f:packed_half_math/M021'],'原子 citation 指到此行；另证整卡约37 TElem/s，ILP8/16同意。另一 CSV 行的128 fp16-elem/cyc/SM另计。'),
    'memory_bandwidth.csv:41':('i:cp.async.bulk.tensor.multicast::cluster/merged','correctness',['f:cp_async_bulk_tensor/M028','f:cp_async_bulk_tensor/M029','f:cluster_dsmem/M031'],'跨度端点含该行，不能证实原行所属；独立族页给 mask 及接收正确性。'),
    'memory_bandwidth.csv:42':('i:red.global.add.f32/merged','contention',['f:atomics/M024','f:atomics/M026'],'42/43 原行、排序及各自对应关系均未知。另证满争用与无争用约1595倍、改变作用域对照1.00倍。'),
    'memory_bandwidth.csv:43':('i:red.global.add.f32/merged','scope-effect',['f:atomics/M026','f:atomics/M024'],'42/43 与两个投影之间没有可见逐行配对。此处只提供同一候选集合的独立入口。'),
    'memory_bandwidth.csv:49':('i:ld.global/merged','latency-L1hit',['f:cache_control/M023'],'原子头条引用行49，投影206 cyc；独立指针追逐L1/L2约206/296 cyc。另套小单warp链为38 cyc/load，条件不同。'),
    'tensorcore.csv:18':('i:tcgen05.mma/merged','accumulator',['f:tcgen05_mma/M019','f:tcgen05_mma/M067'],'值及 F32-only 判词已见，缺 f16-kind c_format 后的注释；两处独立证据明确仅 F32 累加。')}
    partial=[]; cross={};search_log=[]
    for b in readtab('csv_boundaries'):
        k=b['origin'];end=k.split('/')[-1];i,m,aka,txt=alt[end]
        r=exact(i);container='measured' if m in r.get('measured',{}) else 'verdict';v=r[container][m]
        search=ask('search',end,'--limit','5');sargs=['search',end,'--limit','5']
        for it in search.get('results',[]):cross[it['id']]=sargs
        search_log.append({'argv':sargs,'returned':len(search.get('results',[])),'matches':search.get('total_matches'),'id_set':[x['id'] for x in search.get('results',[])],'full_row_returned':False})
        partial.append({'origin':k,'raw_original_row':'metric/unit 可见；仅尾注缺' if end=='tensorcore.csv:18' else '行首未返回','origin_attribution':'候选，未确认历史行号' if end in ('memory_bandwidth.csv:41','memory_bandwidth.csv:42','memory_bandwidth.csv:43') else '含本行的原子/原始跨度','related_atom':i,'pointer':'/'+container+'/'+m.replace('/','~1'),'separate_projected_value':v,'independent_citations':[find[h]['source'] for h in aka],'scope_of_alternative':txt,'needed_for_original':'R6 回核上述正式入口；仍需原注/行号逐配时由维护方提供只读行查询。'})
    write('partial',partial);write('partial_queries',search_log)
    for z in tab('derived'):
        for aid in json.loads(z['input_atom_ids']):
            if isinstance(aid,str) and aid.startswith(('q:','t:','f:')):cross.setdefault(aid,json.loads(z['argv']))
        for ptr,v in json.loads(z['result_and_input_pointers']).items():
            if isinstance(v,str) and v.startswith(('q:','t:','f:')):cross.setdefault(v,json.loads(z['argv']))
    covered=set(find)|{r['atom_id'] for r in tab('quantities')}|{r['id'] for r in tab('support')};rows=[]
    for q in pool(exact,list(cross)):
        i=q['id'];c=q['citation'];isextra=i not in covered
        if 'claim_file' in q:
            path=Path(q['claim_file']).resolve()
            assert path.parent==(ATH/'.b300kb').resolve()
            path.unlink(missing_ok=True)
        rows.append({'id':i,'first_visible_query':cross[i],'kind':q['kind'],'citation':c,'confidence':q.get('confidence'),'value':q.get('value') if not isinstance(q.get('value'),str) or len(q.get('value'))<70 else '描述/公式见正式键','unit':q.get('unit'),'role':'数值输入或派生引用，按其来源解释；页引用只作导航。' if isextra else '已归入本轮相同主键，只作交叉引用','owner':'R6 A 对账；卡资源/访存与 B 的支持表同键合并'})
    write('extra_routes',rows)
    for r in (variants:=tab('variants')): r['scope']=actual_anchor(r['family'])
    write('variants',variants)
    for r in (fields:=tab('fields')):
        r['anchor']=actual_anchor(r['family'])
        if not json.loads(r['matching_source_rows']):
            altrow=next((x for x in partial if x['related_atom']==r['atom_id'] and x['pointer']==r['pointer']),None)
            if altrow:r['conditions']=[altrow['scope_of_alternative']];r['alternative_finding_citations']=altrow['independent_citations'];v=r['projected_value_as_returned'];r['unit_in_atom_projection']=v.split(' ',1)[1] if re.match(r'^\d+\s',v) else '判词'
    write('fields',fields)
    for r in (qr:=tab('quantities')):
        if 'hardware/nvidia/sm_' in r['anchor']:r['anchor']='hardware/nvidia/B300_hardware_datasheet.md#cross-architecture-peaks'
        if r['source_curve_axes_incomplete']!='True' or '.scaling.curve[' not in r['path']:continue
        base='q:arch/'+r['path'].split('.scaling.curve[')[0];q=exact(base);entry=flow(q['source_text']['text']);ix=int(r['path'].split('[')[-1][:-1]);m=[x for x in entry if 'threads' in x and 'value' in x][ix]
        assert m['value']==json.loads(r['value']) and q['citation'].split('@')[1].split(':')[0]==r['citation'].split('@')[1].split(':')[0]
        r['source_curve_axes_incomplete']=False;r['structured_conditions_from_source']=[m];r['matched_curve_parent']=q['citation'];r['disposition']='实取；按来源置信解释'
    write('quantities',qr)
    for r in (pp:=tab('pages')):
        if r['family'] in ('INDEX','platform'):continue
        if r['family']=='cross-arch-mma-selection':r['proposed_anchor']='programming/ptx/b300-blockscaled-mma.md#architecture-selection'
        else:r['proposed_anchor']=actual_anchor(r['family'])
    write('pages',pp)
if __name__=='__main__':
    priorfind={r['atom_id']:r for r in readtab('verified_findings')}
    patch()
