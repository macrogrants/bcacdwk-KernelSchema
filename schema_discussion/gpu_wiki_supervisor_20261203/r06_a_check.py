"""Read-only audit of full H2 coverage, source incidence and merge anchors."""
from collections import Counter
from r06_a_classify import *
def main():
    router={r['atom']:r for r in read('r06_a_routes')};exact={r['atom']:r for r in read('r06_a_exact')}
    now,scope=gather()
    assert now==set(router)==set(exact); assert all(len(v)==1 for k,v in scope.items() if k in now and not k.startswith('c:'))
    assert len(router)==len(read('r06_a_routes'))
    topics=read('r06_a_topic_coverage')
    assert sum(int(r['native'])for r in topics)==6219 and sum(int(r['certified_native'])for r in topics)==len(router)
    for r in topics: assert sum((x['kind'],x['native_topic'])==(r['kind'],r['topic'])for x in router.values())==int(r['certified_native'])
    # Check every main and self locator refers to a real physical TSV data line and each alias terminates.
    files={}
    for r in router.values():
        for field in ('main_evidence','own_evidence'):
            path,n=r[field].rsplit(':',1); assert (D/path).is_file()
            if path not in files:files[path]=(D/path).read_text().count('\n')
            assert 1<int(n)<=files[path]
        assert r['main_atom'] in router and router[r['main_atom']]['main_atom']==r['main_atom'] and re.fullmatch(r'[a-zA-Z0-9/_.-]+\.md#[a-z0-9-]+',r['target_page_anchor'])
    for x in read('r04_a_verified_findings'):assert exact[x['atom_id']]['claim_sha256']==x['claim_sha256'] and exact[x['atom_id']]['citation']==x['citation']
    for x in read('r04_a_quantities')+read('r04_a_peak_sources'):
        r=exact[x['atom_id']];assert r['value_sha256']==x['value_sha256'] or (not x['value_sha256'] and r['value_present']=='False')
    for x in read('r04_a_fields'):
        h=json.loads(exact[x['atom_id']]['metric_digests']);assert h[x['container']][x['metric_key']]==x['value_sha256']
    assert len(read('r06_a_instruction_families'))==32 and sum(int(v['distinct_i'])>0 for v in read('r06_a_instruction_families'))==31
    assert {r['atom_id'] for r in read('r04_a_variants')}=={k for k in now if k.startswith('i:')}
    assert {r['atom_id'] for r in read('r04_a_verified_findings')}=={k for k in now if k.startswith('f:')}
    assert {r['id'] for r in read('r05_a_support')}=={k for k in now if k.startswith(('m:','t:','d:','pr:')) or router[k]['kind']=='quantity' and router[k]['native_topic']=='instructions'}
    assert len(read('r06_a_cell_families'))==32 and sum(int(r['native']) for r in read('r06_a_cell_families'))==2206
    assert len([v for v in read('r06_a_routes') if v['native_topic']=='memory'])==1116
    assert all(r['atom'] in now for r in read('r06_a_supp_quantity')+read('r06_a_supp_cell'))
    assert len(read('r06_a_csv_replay'))==184 and Counter(r['state']for r in read('r06_a_csv_replay'))==Counter(r['row_state']for r in read('r05_a_csv_facts'))
    assert len(read('r06_a_partial_axes'))==len(read('r06_b_curves'))==30
    assert len(read('r06_a_curve_points'))==26 and len({r['atom'] for r in read('r06_a_curve_points')}-{r['id']for r in read('r05_b_quantities')})==8
    assert sum(k.startswith('q:')and r['native_topic']=='memory'for k,r in router.items())==285
    assert {r['atom']for r in read('r06_a_quantity_notes')}=={r['atom']for r in read('r06_a_supp_quantity') if 'text_chars' in r['factual_value']}
    assert len(read('r06_a_also'))==5 and len(read('r06_a_r7'))==14 and len(read('r06_a_open'))==139
    print('H2 counts:',dict(Counter(x['kind']for x in router.values())))
    print('Unique IDs:',len(router),'Total:',sum(int(x['native'])for x in topics),'confirmed aliases:',sum(k!=r['main_atom']for k,r in router.items()))
    print('Field/route references:',len(read('r06_a_observations')),'CSV states:',dict(Counter(r['state']for r in read('r06_a_csv_replay'))))
if __name__=='__main__':main()
