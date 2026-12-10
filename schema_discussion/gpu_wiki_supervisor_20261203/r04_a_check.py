"""Check handoff joins and generate family work units and precise partial-return records."""
import collections
import csv
import json
from pathlib import Path
from r04_a_catalog import D, OUT, put
from r04_a_supplement import readtab

def unique(rows,key):
    assert len(rows)==len({r[key] for r in rows}),key
def maybe_list(value):return json.loads(value) if isinstance(value,str) and value else value
def main():
    v=readtab('variants'); fs=readtab('fields'); facts=readtab('verified_findings'); pages=readtab('families')
    csvs=readtab('csv_row_keys'); ctx=readtab('instruction_context'); pending=readtab('pending'); attached=readtab('attached_pending')
    qr=readtab('quantities'); qb=readtab('quantity_bounds');opt=readtab('optimization_routes');peak=readtab('peak_sources')
    for rows,key in [(v,'atom_id'),(facts,'atom_id'),(pages,'page_id'),(csvs,'formal_key'),(ctx,'atom_id'),(pending,'atom_id'),(qr,'atom_id'),(opt,'atom_id'),(peak,'atom_id')]:
        unique(rows,key)
    tags={r['atom_id'] for r in v}
    assert len(v)==144 and {r['get_claim_family'] for r in v}<=set(r['family'] for r in facts)
    assert all(r['exact_instr_row_returned']=='True' for r in v)
    assert len({(r['atom_id'],r['container'],r['metric_key']) for r in fs})==len(fs)==178
    assert {r['atom_id'] for r in fs}==tags
    assert collections.Counter(r['container'] for r in fs)=={'measured':128,'verdict':50}
    assert len(facts)==1468 and all(r['page_row_matches_get']=='True' for r in facts)
    assert sum(r['kind']=='mapping' for r in ctx)==184 and sum(r['kind']=='quantity' for r in ctx)==10
    assert len(csvs)==179 and sum(r['notes_reach_next_row_or_end']=='False' for r in csvs)==1
    assert len(pending)==42 and len(attached)==3 and {r['atom_id'] for r in attached}<={r['atom_id'] for r in pending}
    assert all(r['has_repro']==r['has_hw_context']=='True' for r in pending)
    sizes={'instruction_measured.csv':54,'tensorcore.csv':26,'memory_bandwidth.csv':48,'sync_async.csv':56}
    gaps=[]
    for file,count in sizes.items():
        got={int(r['source_line']) for r in csvs if r['source_page'].endswith('/'+file)}
        for n in sorted(set(range(2,count+2))-got):
            carriers=[r for r in v if r['source_page'].endswith('/'+file) and int(r['source_span'].split('-')[0])<=n<=int(r['source_span'].split('-')[1])]
            gaps.append({'origin':'sources/instructions/'+file+':'+str(n),'reason':'row start not present in any returned get(source_text).text; document-reported row denominator','headline_citation':[r['atom_id'] for r in carriers if r['citation'].endswith(':'+str(n))],'related_declared_spans':[(r['atom_id'],r['source_span']) for r in carriers],'next':'use separately exposed merged value with its own units and scope; original row notes unresolved'})
    for r in csvs:
        if r['notes_reach_next_row_or_end']=='False':
            gaps.append({'origin':r['formal_key'],'reason':'metric and unit visible; tail of original notes clipped','headline_citation':[],'related_declared_spans':[r['get_primary']],'next':'keep visible scalar/verdict and hold the unprinted tail'})
    put('csv_boundaries',gaps)
    longfam={r['family'] for r in facts}
    shards=[]
    def table_count(rows,col,val):return sum(r[col]==val for r in rows)
    for fam in sorted(longfam):
        tags_f={r['atom_id'] for r in v if r['get_claim_family']==fam}
        page=next(x for x in pages if x['family']==fam)
        shards.append({'shard':fam,'F_get_rows':table_count(facts,'family',fam),'I_get_rows':len(tags_f),'I_measured_fields':sum(r['atom_id'] in tags_f and r['container']=='measured' for r in fs),'I_verdict_fields':sum(r['atom_id'] in tags_f and r['container']=='verdict' for r in fs),'visible_CSV_rows_by_source_family':table_count(csvs,'source_row_family',fam),'I_with_only_verdict':sum(r['atom_id'] in tags_f and 'correctness_only' in maybe_list(r['variant_groups']) for r in v),'I_blocked':sum(r['atom_id'] in tags_f and 'blocked' in maybe_list(r['variant_groups']) for r in v),'page_id':page['page_id'],'source_topic':page['citation'].split('@')[1].split('/')[1], 'R5_owner':'A findings and instr / B cells with shared source keys','state':'R5 extraction due'})
    assert sum(r['visible_CSV_rows_by_source_family'] for r in shards)==len(csvs)
    assert sum(r['F_get_rows'] for r in shards)==len(facts)
    assert sum(r['I_get_rows'] for r in shards)==len(v)
    put('shards',shards)
    shapes=readtab('quantity_shapes');derived=readtab('derived_routes')
    assert len(qr)==len(shapes)==357 and {r['atom_id'] for r in shapes}=={r['atom_id'] for r in qr}
    assert len(peak)==29 and all(int(b['unseen_relative_to_group_return'])==0 for b in qb)
    assert collections.Counter(r['kind'] for r in opt)=={'deadpath':82,'technique':24,'mapping':129}
    assert sum(r['quantity']=='peak_tflops' and '--operand-form' in r['argv'] and len(maybe_list(r['cited_ids']))>0 for r in derived)==12
    for n in ('queries','supplement_queries','quantity_queries','optimization_queries','tail_queries','shape_queries'):
        rows=readtab(n);assert all(int(r['chars_inc_newline'])<=8001 for r in rows),n
    counts=json.loads((D/'r04_a_counts.json').read_text())
    for n in ['quantities','quantity_bounds','optimization_routes','peak_sources','tail_queries','optimization_queries','quantity_queries','quantity_shapes','derived_routes','shape_queries','csv_boundaries','shards']:
        counts['output_counts'][n]=len(readtab(n))
    counts['optimization_kinds']=dict(collections.Counter(r['kind'] for r in opt))
    counts['supplementary_quantity_groups']=qb
    (D/'r04_a_counts.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2)+'\n')
    print('PASS',len(shards),'shards',len(facts),'findings',len(v),'variants',len(fs),'measured/verdict pointers',len(csvs),'visible CSV starts',len(gaps),'CSV boundaries',len(ctx),'instruction context records',len(pending),'pending',len(qr),'supplementary quantities',counts['optimization_kinds'])
if __name__=='__main__':main()
