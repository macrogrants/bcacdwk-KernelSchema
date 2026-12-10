"""Validate R5 material against R4 denominators, digests, owners, references and source rows."""
from r05_a_read import *
from collections import Counter,defaultdict
from pathlib import Path
from r04_a_catalog import VER
def audit():
    f=tab('findings');q=tab('quantities');cs=tab('csv_facts');ins=tab('variants');fs=tab('fields');su=tab('support')
    def by(rows,key):return {r[key]:r for r in rows}
    def group(xs,func):return dict(Counter(func(x) for x in xs))
    fi=by(f,'atom_id');vv=by(ins,'atom_id');quantity=by(q,'atom_id');csvs=by(cs,'source_line_key')
    assert len(fi)==len(f)==1468 and {r['atom_id'] for r in readtab('verified_findings')}==set(fi)
    assert all(fi[t['atom_id']]['source']==t['citation'] for t in readtab('verified_findings'))
    assert group(f,lambda r:r['owner'])=={'A':1036,'B':432}
    assert len(vv)==len(ins)==144 and all(json.loads(v['csv_rows']) for v in vv.values())
    for key in ('measured','blocked','correctness_only','pending_review'):
        assert sum(key in json.loads(v['classification']) for v in vv.values())=={'measured':108,'correctness_only':34,'blocked':2,'pending_review':3}[key]
    old={(r['atom_id'],r['container'],r['metric_key']):r for r in readtab('fields')}
    assert len(old)==len(fs)==178 and group(fs,lambda x:x['container'])=={'measured':128,'verdict':50}
    for r in fs:
        x=old[r['atom_id'],r['container'],r['metric']]
        assert digest(r['projected_value_as_returned'])==x['value_sha256'] and r['pointer']==x['get_json_pointer']
    assert len(csvs)==len(cs)==184
    for r in readtab('csv_row_keys'):
        ck=csvs[r['formal_key']]
        assert digest(ck['original_value'])==r['value_sha256'] and ck['original_unit']==r['unit_in_csv']
        assert all(fi[h]['source'] in json.loads(ck['finding_citations']) for h in json.loads(ck['corroborating_finding_ids']))
    assert sorted(int(r['combined_row_count_in_field']) for r in fs if r['combined_row_count_in_field'])==[2,3,4]
    part=tab('partial');assert len(part)==6
    assert {r['origin'] for r in part}=={r['origin'] for r in readtab('csv_boundaries')}
    assert sum(not json.loads(r['matching_source_rows']) for r in fs)==5
    assert len(quantity)==386 and len(tab('also_measured'))==4
    for r in readtab('quantities')+readtab('peak_sources'):
        assert r['atom_id'] in quantity
        if r['value_sha256']:
            assert digest(json.loads(quantity[r['atom_id']]['value']))==r['value_sha256']
    pg=tab('pages'); pp={(r['page_id'],int(r['line'])) for r in pg}
    assert len(pp)==len(pg) and all((r['page_id'],int(r['claim_line'])) in pp for r in readtab('page_sections'))
    ao={r['atom_id'] for r in readtab('instruction_context')+readtab('optimization_routes')+readtab('pending')}
    assert {r['id'] for r in su}==ao and len(su)==len(ao)==471
    assert all(all((r['family'],r['condition_result'],r['proposed_page_anchor'])) and r['main_row']==r['atom_id'] for r in f)
    assert len(tab('quantity_open'))==sum(r['source_curve_axes_incomplete']=='True' for r in q)==30
    assert not any(r['own_source_record_shown']=='True' or json.loads(r['page_ids']) for r in tab('quantity_open'))
    sums={'version':VER,'findings':group(f,lambda r:r['topic']),'finding_owner':group(f,lambda r:r['owner']),'variants':len(ins),'variants_by_primary_group':group(ins,lambda r:json.loads(r['classification'])[0]),'field_containers':group(fs,lambda x:x['container']),'historical_csv':group(cs,lambda r:r['row_state']),'q6groups':len(readtab('quantities')),'peak_source_count':len(readtab('peak_sources')),'q6group_status':group(q[:357],lambda r:r['disposition']),'also_measured_superseded_rows':len(tab('also_measured')),'cross_reference_rows':len(tab('extra_routes')),'supports':group(su,lambda r:r['kind']),'derive_queries':len(tab('derived')),'derive_with_values':sum(r['has_numeric_result']=='True' for r in tab('derived')),'34_pages_nonblank_non_M':len([r for r in pg if r['family'] not in ('INDEX','platform')]),'header_or_navigation_roles_across36':group(pg,lambda r:r['state']),'index_nonblank':sum(r['family']=='INDEX' for r in pg),'platform_nonblank':sum(r['family']=='platform' for r in pg),'pending_attachments':sum(bool(json.loads(r['further_pending'])) for r in ins)}
    (D/'r05_a_counts.json').write_text(json.dumps(sums,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(sums,ensure_ascii=False))
if __name__=='__main__':audit()
