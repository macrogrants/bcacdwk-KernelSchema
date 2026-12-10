"""Inventory the read-only technique and negative-result routes; record overlaps by citation."""
from r04_a_catalog import *
from r04_a_supplement import readtab
def go():
    techs=ask('technique')['techniques'];troutes={x['id']:('technique',) for x in techs};neg={}
    def search(t,kind,topic,limit):return ('search',t,'--kind',kind,'--topic',topic,'--limit',limit)
    def take(routes,a,r,prefix):
        for k in ('results','atoms','dead_paths'):
            for i in r.get(k,[]):
                if i['id'].startswith(prefix):routes.setdefault(i['id'],a)
    seed={'wf','lever','capacity','symptom','track','metric','calibration','probe','signal','kernel','solve','contract','technology','schedule','transform','input','output'}
    seed.update(x['id'][2:] for x in techs)
    calls=[search(x,'mapping','techniques','129') for x in seed]+[('topic','techniques','--atoms-only','--limit','153')]
    for a,r in batch(calls).items():take(troutes,a,r,'m:')
    mw={i.split('/')[0][2:] for i in troutes if i.startswith('m:')}
    for a,r in batch([search(w,'mapping','techniques','129') for w in mw]).items():take(troutes,a,r,'m:')
    for a,r in batch([('technique',i['id'][2:]) for i in techs]).items():assert r.get('found')
    allmet={r['get_claim_family'] for r in readtab('variants')}|{r['family'] for r in readtab('pending')}|{'compute_units_ext','formats','memory','dead_paths'}
    calls=[('dead','--family',f) for f in allmet]+[('topic','dead_paths','--atoms-only','--limit','82'),search('dead','deadpath','dead_paths','82')]
    for a,r in batch(calls).items():take(neg,a,r,'d:')
    seeds={'compute_units_ext','reference','blocked','smem','overlap','atomic','ILP','TMEM','SS','ptxas','wait','optimization','probe','zero','SASS','uniform','predicate','global','warp','shared','barrier','residency','coalescing','cluster','precision','pipeline','all-independent','int32','fp64','fp32','fp16','bf16','throughput','bank','texture','tensor','latency'}
    # An exact negative question for each explicitly returned instruction, while keeping
    # row windows separate. get will return the complete record for a returned ID.
    seeds.update(r['ptx_or_probe_label'] for r in readtab('variants'))
    seeds.update(unquote(r['atom_id'].split('/')[-1]) for r in readtab('instruction_context') if r['group']=='m:instr_opclass')
    for a,r in batch([search(x,'deadpath','dead_paths','82') for x in seeds]).items():take(neg,a,r,'d:')
    # Use only measured U2_instr labels from the formal record, never hand-create a d: hash.
    candidates=set()
    for a,r in batch([('get',i) for i in neg if i.startswith('d:compute_units_ext/')]).items():
        try:cfg=json.loads(r.get('source_text',{}).get('text',''))
        except (ValueError,TypeError):continue
        if cfg.get('U2_instr'): candidates.add(cfg['U2_instr'])
        if cfg.get('U1_unit'): candidates.add(cfg['U1_unit'])
    for a,r in batch([('dead','--family','compute_units_ext',str(t)) for t in candidates]).items():take(neg,a,r,'d:')
    allrecords={**neg,**troutes}
    out=[]
    for a,r in batch([('get',i) for i in allrecords]).items():
        assert r.get('found') and r['id']==a[1]
        s=r.get('source_text',{})
        out.append({'atom_id':r['id'],'group':r['id'].split('/')[0],'kind':r['kind'],'confidence':r.get('confidence'),'citation':r.get('citation'),'source_page':s.get('page'),'source_span':s.get('lines'),'source_excerpt':s.get('excerpt',False),'get_keys':list(r),'claim_chars':r.get('claim_chars'),'claim_sha256':digest(claim(r)),'discovery_argv':list(allrecords[a[1]])})
    put('optimization_routes',out)
    put('optimization_queries',(queries[k] for k in sorted(queries)))
    print(collections.Counter(r['kind'] for r in out),collections.Counter(r['group'] for r in out if r['kind']=='mapping'),flush=True)
if __name__=='__main__':go()
