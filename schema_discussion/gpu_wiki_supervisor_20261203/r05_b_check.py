"""Check all rows offline and independently replay examples through the allowed single-atom interface."""
from r05_b_cells import *
from collections import Counter,defaultdict
def pointer(o,p):
    for token in p.split('/')[1:]:
        if isinstance(o,list):o=o[int(token)]
        else:o=o[token.replace('~1','/').replace('~0','~')]
    return o
def main():
    c=read('r05_b_cell_context.tsv');ctx={x['id']:x for x in c};m=read('r05_b_measurements.tsv')
    f=read('r05_b_findings.tsv');q=read('r05_b_quantities.tsv');qc={x['id']:x for x in q};new=read('r05_b_new_cells.tsv');coverage=read('r05_b_family_coverage.tsv')
    assert len(c)==len(ctx)==1098 and len(new)==41 and {x['id']for x in new}.isdisjoint(x['id']for x in read('r04_b_cell_fields.tsv'))
    assert sum(int(i['native_count']) for i in coverage)==2206 and sum(int(i['without_visible_id'])for i in coverage)==1108
    assert Counter(x['family']for x in c)==Counter({i['family']:int(i['reviewed'])for i in coverage})
    assert len({(x['id'],x['field'])for x in m})==len(m)
    for x in m:assert x['citation']==ctx[x['id']]['citation'] and x['carrier']==ctx[x['id']]['carrier'] and x['original_unit_or_field_semantics']
    assert {x['id'] for x in f}=={x['atom_id'] for x in read('r04_a_verified_findings.tsv') if '@sources/memory/' in x['citation']} and len(f)==432
    assert all(x['engineering_result'] and re.search(r'@sources/memory/[^:]+:\d+$',x['citation'])for x in f)
    transfer=read('r05_b_transfer.tsv');assert len(transfer)==367 and len({x['id'] for x in transfer})==367 and sum(ctx[x['id']]['topic']=='memory' for x in transfer)==349
    sourceq={x['resolved_id'] for x in read('r04_b_support.tsv') if x['kind']=='quantity'}
    assert sourceq<=set(qc) and len(sourceq)==245 and len(qc)==312 and sum(i['topic_check']=='verified memory' for i in qc.values())==276
    assert len(read('r05_b_components.tsv'))==36 and len(read('r05_b_derived.tsv'))==14 and len(read('r05_b_schemas.tsv'))==3
    assert all(i['independent_source'].startswith('b300kb://') for i in read('r05_b_quantity_also_measured.tsv'))
    assert len(read('r05_b_occupancy_sweep.tsv'))==64 and sum(int(x['number_of_points'])for x in read('r05_b_occupancy_sweep.tsv'))==1408
    assert len(read('r05_b_page_routes.tsv'))==1538 and len(read('r05_b_page_sections.tsv'))==151
    assert sum(json.loads(i['check_status'])['ok'] for i in read('r05_b_recipes.tsv'))==51
    assert sum(len(json.loads(i['documented_commands'])) for i in read('r05_b_recipes.tsv'))==62
    by=defaultdict(list)
    for row in m:by[row['id']].append(row)
    # One observation from each numeric family plus the three partially displayed spans and special metrics.
    targets={next((r['id'] for r in c if r['family']==fam and r['id'] in by),None) for fam in set(v['family']for v in c)}
    targets.discard(None);targets|={r['id']for r in c if r['source_excerpt']=='True'}
    targets|={'c:latency/0427abf3','c:cluster_bulk/0e0b8ab3','c:atomic/245d5f2d','c:nvlink_p2p/1f82b46f','c:tcgen05_ldst/f8101696'}
    verified=[]
    for k in sorted(targets):
        d=get(k);o,carrier=extract(d);assert carrier==ctx[k]['carrier'] and d['citation']==ctx[k]['citation']
        for r in by[k]:assert float(r['value'])==pointer(o,r['field']),r
        verified.append([k,d['citation'],carrier,len(by[k]),'每个保留数值字段与本次 get 一致'])
    emit('replay',['id','citation','carrier','numeric_fields_checked','result'],verified)
    print('cells',len(c),'numeric fields',len(m),'findings',len(f),'quantities',len(qc),'direct replay',len(verified),sum(v[3]for v in verified))
if __name__=='__main__':main()
