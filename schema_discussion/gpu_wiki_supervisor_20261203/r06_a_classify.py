"""Ask a targeted topic membership question about each already disclosed, named branch."""
from r06_a_discover import *
from collections import Counter
from r06_a_replay import getids
def gather():
    seeds,nat=seedsets(); kp=defaultdict(set); seen=set(seeds)
    for k,t in nat.items():kp[k].add(t)
    for f,field in [('r06_a_discovery','native_topic_proof'),('r06_a_historical_keys','native_topics'),('r06_a_category_additions','native_topics'),('r06_a_public_followup','native_topics'),('r06_a_array_keys','native_topics'),('r06_a_native_keys','native_topics')]:
        if not (D/(f+'.tsv')).exists():continue
        for r in read(f):seen.add(r['atom']);kp[r['atom']].update(json.loads(r[field]))
    if (D/'r06_a_graph_keys.tsv').exists():seen.update(r['atom'] for r in read('r06_a_graph_keys'))
    if (D/'r06_b_routes.tsv').exists():seen.update(next(iter(r.values())) for r in read('r06_b_routes'))
    for r in read('r05_a_findings'):kp[r['platform_page']].add(r['topic'])
    for r in read('r05_b_page_routes'):
        if '/memory/' in r['id']:kp[r['id']].add('memory')
    if (D/'r06_a_exact.tsv').exists():seen.update(r['atom'] for r in read('r06_a_exact'))
    return seen,kp
def group(k):
    raw=k.split(':',1)[1]
    if k.startswith('q:'):
        if '[' in raw:return raw.rsplit('[',1)[0]
        if '/' in raw and raw.startswith('l2/'):return raw.rsplit('.',1)[0]
        if 'per_instruction.' in raw:return raw.rsplit('.',1)[0]
        if '.' in raw:return raw.rsplit('.',1)[0]
    if k.startswith('n:'):return raw.split('~')[0]
    return raw
def default(k):
    f=k.lower()
    if k.startswith('p:data/arch/layer2_components/') or k.startswith('p:docs/'):return 'chip'
    if any(x in f for x in ('thermal','power_','tdp','dvfs','temperature')):return 'thermal'
    if any(x in f for x in ('peak_tflops','clocks','chip_scale','xarch','device_properties','hardware','pci_bus','cuda_cap')):return 'chip'
    if any(x in f for x in ('grid_sched','sched_issue','async_occupancy','mbarrier','barrier','sync_cost','cluster_launch','fence','schedule','dispatch','commit','dealloc','relinquish')):return 'sync'
    if any(x in f for x in ('capacity','smem','tmem','tlb','cache','bandwidth','hbm','memory','nvlink','ldst','atomic','tma','coalesc')):return 'memory'
    if any(x in f for x in ('format','precision','block_scale','capabilit','e2m1','e4m3','e5m2')):return 'formats'
    return 'compute'
def main():
    seen,kp=gather(); prev={}
    path=D/'r06_a_classification_queries.tsv'
    if path.exists():
        prev={r['argv']:list(r.values()) for r in read('r06_a_classification_queries')}
    hit=defaultdict(set);ways=defaultdict(set)
    if (D/'r06_a_category_additions.tsv').exists():
        for r in read('r06_a_category_additions'):hit[r['atom']].update(json.loads(r['native_topics']));ways[r['atom']].add(r['example_argv'])
    scores=defaultdict(Counter)
    for k in seen:
        for t in kp[k]:scores[group(k)][t]+=1
    jobs={}
    for k in sorted(seen):
        if not k.startswith(('q:','n:','p:')) or kp[k]:continue
        g=group(k);kind={'q':'quantity','n':'component','p':'page'}[k[0]]
        topic=scores[g].most_common(1)[0][0] if scores[g] else default(k)
        term=g.split('/',1)[-1] if k.startswith('q:') else g
        a=('search',term,'--topic',topic,'--kind',kind,'--limit','20')
        if js(a) not in prev:jobs[a]=g
    for (a,g),d in zip(jobs.items(),batch(q,list(jobs))):
        t=a[3];ids=[]
        for v in d.get('results',[]):
            if not v.get('linked_as'):
                k=v['id'];ids.append(k);hit[k].add(t);ways[k].add(js(a))
                if v.get('sibling_atoms_folded'):
                    base=re.sub(r'\[\d+\]$','',k)
                    arr=sorted(x for x in seen if re.fullmatch(re.escape(base)+r'\[\d+\]',x))
                    if len(arr)==v['sibling_atoms_folded']+1 and len(arr)>1:
                        for kid in arr:hit[kid].add(t);ways[kid].add(js(a)+' ; complete public sibling group')
        prev[js(a)]=[js(a),g,t,d.get('total_matches'),d.get('count'),js(ids),d.get('omitted_for_cap','')]
    out('classification_queries','argv disclosed_path_group topic total_matches shown exact_returned_ids omitted_for_cap',prev.values())
    out('category_additions','atom native_topics example_argv',[[k,js(sorted(v)),sorted(ways[k])[0]] for k,v in sorted(hit.items())])
    print('named paths asked',len(jobs),'visible records',len(hit),flush=True)
if __name__=='__main__':main()
