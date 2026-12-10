"""Census additional, named instruction quantity series and their published query bounds."""
from r04_a_catalog import *
from r04_a_supplement import readtab
def quantity_census():
    rows=readtab('variants'); maps=readtab('instruction_context')
    categories=('per_instruction','issue_cost','lane_rate','sync_cost','rates.latency','mma_operand_supply','tensor_peak_tflops')
    # The first query matches the substring in multiple named arch families. The rest
    # use actual dot-path namespaces. The special return on an exact ID may differ.
    boundaries={key:('per_instruction' if key=='per_instruction' else 'q:arch/'+key+'.') for key in categories}
    def matches(i,g):
        return i.startswith('q:arch/') and ('.per_instruction.' in i if g=='per_instruction' else i.startswith('q:arch/'+g+'.'))
    denom={}
    visible={}
    def add(i,args):
        if isinstance(i,str) and i.startswith('q:arch/') and any(matches(i,g) for g in categories):
            visible.setdefault(i,args)
    def addresults(a,r):
        if 'id' in r:add(r['id'],a)
        for i in r.get('other_matches',[]):add(i,a)
        for x in r.get('results',[]):add(x.get('id'),a)
        for i in r.get('atoms_cited',[]):
            if isinstance(i,dict):i=i.get('atom')
            add(i,a)
    for g,call in boundaries.items():
        a=('get',call); r=ask(*a);addresults(a,r)
        denom[g]=r.get('other_match_count',0)+int(r.get('found',False))
    terms=set(categories)|{'dep_latency_cyc','single_warp_issue_cyc_per_warp_instr','peak_op_per_cyc_sm','pct_of_structural_limit','SASS_OPCLASS_LATENCY','bulk_load','tma_load','tma_store','tmem_ld','tmem_st','mbarrier','mma','commit','fence','ldmatrix','mma.sync','SMEM','bandwidth','throughput','completion_latency_cyc','issue_occupancy_cyc','atomic','cp_async','barrier','latency','latency_cyc','ldst','branch','mufu','fp32_alu','fp64_alu','int_alu','cvt_unit','lsu_ref','pipe_occupancy_cyc','queue_credit_depth','tensor','sfu','scheduler','peak_tflops','fp32','fp16','bf16','tf32','mxf4','f64'}
    terms.update(unquote(r['atom_id'].split('/')[-1]) for r in maps if r['group']=='m:instr_opclass')
    terms.update(r['get_claim_family'] for r in rows)
    terms.update(r['ptx_or_probe_label'] for r in rows)
    def search_args(k):
        return ('search',k,'--kind','quantity','--limit','150')
    seeded=batch([search_args(k) for k in terms]+[('derive','pipeline_stages','--op','mma'),('derive','peak_tflops','--precision','bf16','--operand-form','ss'),('derive','peak_tflops','--precision','bf16','--operand-form','ts')])
    for a,r in seeded.items():addresults(a,r)
    # Ask about meaningful named subgroups present in an actual returned path.
    # Exhaustively querying invented numeric indices or synthesizing hidden IDs is avoided.
    slices={}; queried=set(boundaries.values())
    for roundno in range(3):
        branches=set()
        for i in list(visible):
            pieces=i.removeprefix('q:arch/').split('.')
            for n in range(1,len(pieces)):
                parent='.'.join(pieces[:n])
                if '[' not in parent and parent not in categories and (len(pieces[:n])<=4):
                    branches.add('q:arch/'+parent+'.')
            if '[' in i:
                branches.add(i.split('[')[0])
        nb=branches-queried
        if not nb:break
        queried.update(nb)
        for a,r in batch([('get',b) for b in nb]).items():
            addresults(a,r)
            if r.get('found'):slices[a[1]]=r.get('other_match_count',0)+1
        cut={k for k in nb if slices.get(k,0)>6}
        for a,r in batch([search_args(k.removeprefix('q:arch/').rstrip('.')) for k in cut]).items():addresults(a,r)
    got=batch([('get',i) for i in visible])
    facts=[]
    for a,r in got.items():
        i=a[1];assert r.get('found') and r['id']==i
        source=r.get('source_text',{})
        extras=r.get('also_measured',[])
        facts.append({'scope':[g for g in categories if matches(i,g)],'atom_id':i,'dot_path':r['path'],'confidence':r.get('confidence'),'unit':r.get('unit'),'value_present':'value' in r,'value_type':type(r.get('value')).__name__,'value_sha256':digest(r.get('value')) if 'value' in r else '', 'citation':r.get('citation'),'provenance_key_type':type(r.get('provenance')).__name__,'source_page':source.get('page'),'source_span':source.get('lines'),'source_chars':source.get('chars'),'source_excerpt':source.get('excerpt',False),'also_measured_n':len(extras) if isinstance(extras,list) else int(bool(extras)),'also_measured_shape':list(extras) if isinstance(extras,dict) else list(extras[0]) if extras else [],'read_with_present':'read_with' in r,'counter_evidence_present':'counter_evidence' in r,'scope_present':'scope' in r,'query_argv':list(visible[i])})
    put('quantities',facts)
    bounds=[]
    for g,n in denom.items():
        got_n=sum(matches(r['atom_id'],g) for r in facts)
        bounds.append({'namespace':g,'denominator_get':boundaries[g],'get_match_count_including_first':n,'confirmed_exact_ids':got_n,'unseen_relative_to_group_return':n-got_n,'interpretation':'all topics substring match constrained to arch IDs in per_instruction' if g=='per_instruction' else 'literal arch namespace'})
    put('quantity_bounds',bounds)
    put('quantity_queries',(queries[k] for k in sorted(queries)))
    print([(r['namespace'],r['confirmed_exact_ids'],r['get_match_count_including_first']) for r in bounds],flush=True)
if __name__=='__main__':quantity_census()
