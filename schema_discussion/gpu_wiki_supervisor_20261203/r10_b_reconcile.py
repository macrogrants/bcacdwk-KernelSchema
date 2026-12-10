"""逐主键核所有讨论分片，保留同源身份及后续责任。"""
from collections import defaultdict,Counter
from r10_b_common import *

def main():
    records=defaultdict(list);by_input=defaultdict(list);allr=[]
    for f in sorted({r['shard'] for r in rows('r10_b_inventory')}):
        for r in rows(f):
            records[r['key']].append(r);by_input[r['input_record']].append(r);allr.append(r)
    owners={(r['native_topic'],r['kind'],r['proposed_anchor'],r['R6_state']):r['H4_owner'] for r in rows('r09_b_h2_work')}
    coverage=[];families=[]
    for r in rows('r06_a_routes'):
        a=r['atom'];matched=records[a];owner=owners[r['native_topic'],r['kind'],r['target_page_anchor'],r['state']]
        anchors=join(*[x['anchor'] for x in matched])
        coverage.append(dict(atom=a,kind=r['kind'],native_topic=r['native_topic'],R9_owner=owner,canonical=r['main_atom'],
                             B_view_rows=len(matched),views=join(*[x['view'] for x in matched]),R10_anchors=anchors,
                             source=r['citation'],R6_evidence=r['own_evidence'],R6_anchor=r['target_page_anchor'],
                             action='依据 B 正文候选和具体字段' if matched else '按 R9 分工归卡/编程主段；B 保留定位'))
    table('r10_b_h2_coverage.tsv.gz',list(coverage[0]),coverage)
    for r in rows('r06_a_instruction_families'):
        f=r['family'];keys=[x for x in allr if x['view']=='variant' and x['family']==f]
        counts=Counter(x['view'] for x in allr if x['family']==f)
        assert counts['variant']==int(r['distinct_i']) and counts['finding']==int(r['distinct_findings'])
        families.append(dict(domain='H2 instruction/finding',family=f,native_denominator=r['distinct_i'],known=len(keys),unseen=0,
                             measures=counts['projection'],null_fields='',qualitative=counts['finding'],shard='r10_b_instruction.tsv.gz + r10_b_finding.tsv.gz',anchor=r['proposed_anchor']))
    for r in rows('r06_a_cell_families'):
        f=r['family'];keys=[x for x in allr if x['view']=='case' and x['family']==f]
        counts=Counter(x['view'] for x in allr if x['family']==f)
        assert len(keys)==int(r['r6_seen'])
        families.append(dict(domain='H2 cell',family=f,native_denominator=r['native'],known=len(keys),unseen=r['unseen'],
                             measures=counts['measurement']+counts['measurement_r6']+counts['additional_measure'],null_fields=counts['explicit_null'],qualitative='',
                             shard='r10_b_cases.tsv.gz + r10_b_cell_fields.tsv.gz',anchor=join(*[x['anchor'] for x in keys])))
    table('r10_b_families.tsv',list(families[0]),families)
    cases={x['key']:x for x in allr if x['view']=='case'}
    spans=[]
    for r in rows('r09_a_memory'):
        x=cases[r['H2_key']];measure=[m for m in records[x['key']] if m['view'] in {'measurement','additional_measure'}]
        spans.append(dict(id=x['key'],family=x['family'],original_operation=x['operation'],readouts=join(*[m['metric']+'='+m['value']+' '+m['unit'] for m in measure]),
                          geometry=x['geometry'],working_set=x['working_set'],access=x['access'],clock=x['clock_window'],evidence=x['evidence'],
                          R10_case=x['ref'],R9_peer_or_limit=r['ref'],source=x['physical_source'],anchor=x['anchor']))
    table('r10_b_transfer.tsv',list(spans[0]),spans)
    variants=[]
    for r in rows('r09_a_variants'):
        a=r['ATH_key'];xs=records[a];variant=next(x for x in xs if x['view']=='variant');projection=[x for x in xs if x['view']=='projection']
        readings=[x for x in xs if x['view']=='historical_csv']
        variants.append(dict(family=r['family'],key=a,raw_name=variant['operation'],raw_sass=variant['sass'],evidence=variant['evidence'],
                             per_field_readouts=join(*[x['metric']+'='+x['value']+' [单位 '+(x['unit'] or '未单列')+']' for x in projection]),
                             distinct_source_rows=join(*[x['physical_source'] for x in readings]),
                             reading=variant['conditions'],windows_from_source_or_independent_findings=join(*[x['clock_window'] for x in readings]),
                             distinct_external_context=r['independent_observation_and_qualification_if_verdict'],source=r['original_citation'],
                             primary_variant=variant['ref'],anchor=variant['anchor']))
    table('r10_b_variants.tsv',list(variants[0]),variants)
    h1=[]
    cardrows=by('r10_a_secondary','source_row')
    for r in rows('r09_b_h1_knowledge.tsv.gz'):
        if not ('R10B' in r['H4_owner']):continue
        matches=by_input[r['evidence']]
        if not matches:
            assert r['evidence'].startswith('r03_a_supplement.tsv:')
        ar=cardrows.get(r['evidence'],{})
        h1.append(dict(R10A_hardware_or_model=join(ar.get('main_id'),ar.get('main_anchor'),ar.get('ref')),R3_record=r['evidence'],R9_owner=r['H4_owner'],subject=r['original_subject'],R10_rows=len(matches),
            destination=join(*[x['anchor'] for x in matches]) or join(ar.get('main_anchor'),ar.get('main_id'),ar.get('ref')) or 'R10A 既有卡档/软件参数；核 '+r['evidence'],
            use=join(*[x['disposition'] for x in matches]) or r['recorded_disposition']))
    table('r10_b_h1_coverage.tsv',list(h1[0]),h1)
    pending=[]
    for r in rows('r06_a_open'):
        pending.append(dict(source=r['ref'],identity_or_group=r['identity'],status=r['gap_type'],available=r['current_evidence'],
                            missing=r['missing_or_needed'],owner=r['responsible'],next_use=r['next_action'],destination=r['proposed_route']))
    for r in rows('r09_a_gaps'):
        pending.append(dict(source=r['ref'],identity_or_group=r['group'],status=r['priority'],available=r['what_is_already_known'],
                           missing=r['material_gap'],owner=r['responsible_and_authorized_boundary'],next_use=r['minimum_evidence_to_close'],destination='r09_a_matrix.tsv 对应问题组'))
    table('r10_b_pending.tsv',list(pending[0]),pending)
if __name__=='__main__':main()
