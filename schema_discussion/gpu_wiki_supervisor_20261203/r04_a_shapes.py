"""Index the JSON fields in exact quantity answers and the named derive endpoints."""
from r04_a_catalog import *
from r04_a_supplement import readtab
def value_fields(obj,prefix):
    if isinstance(obj,dict) and obj:
        for k,v in obj.items():
            yield from value_fields(v,prefix+'/'+pointers(k))
    elif isinstance(obj,list) and obj:
        for idx,v in enumerate(obj):yield from value_fields(v,prefix+'/'+str(idx))
    else:yield prefix,type(obj).__name__
def main():
    q=readtab('quantities');out=[]
    for a,r in batch([('get',x['atom_id']) for x in q]).items():
        assert r['id']==a[1]
        s=r.get('source_text',{})
        out.append({'atom_id':r['id'],'value_json_pointers':dict(value_fields(r['value'],'/value')) if 'value' in r else {},'quantity_unit_supplied':'unit' in r,'confidence':r.get('confidence'),'measured_via_supplied':'measured_via' in r,'null_reason_supplied':'value_is_null_because' in r,'also_measured_item_schema':dict(value_fields(r['also_measured'],'/also_measured')) if 'also_measured' in r else {},'get_keys':list(r),'source_json_keys':list(s),'citation':r['citation']})
    put('quantity_shapes',out)
    choices={x['atom_id'].rsplit('.',1)[-1] for x in readtab('peak_sources') if x['atom_id'].startswith('q:xarch/sm_103/')}
    samples=[('derive','pipeline_stages'),('derive','pipeline_stages','--op','mma'),('derive','pipeline_stages','--latency','334.6','--throughput','64.4'),('derive','occupancy'),('derive','occupancy','--regs','128','--smem','65536','--threads','256'),('derive','ridge_point','--precision','bf16','--level','hbm')]
    samples +=[('derive','peak_tflops','--precision',p,'--operand-form',form) for p in choices for form in ('ss','ts')]
    samples.extend([('derive', '--list'),('derive','peak_tflops')])
    records=[]
    for a,r in batch(samples).items():
        refs=r.get('atoms_cited',[])
        records.append({'argv':list(a),'response_keys':list(r),'quantity':r.get('quantity'),'derivable_field':r.get('derivable'),'inputs':list(r.get('inputs',{})),'formula_supplied':'formula' in r,'derivation_shape':type(r.get('derivation')).__name__,'cited_ids':[i if isinstance(i,str) else i.get('atom') for i in refs],'cap_flags':r.get('reduced_to_fit_cap',{}),'precision_keys':list(r.get('per_precision',{})),'reported_levels':r.get('memory_levels',[])})
    put('derived_routes',records);put('shape_queries',(queries[k] for k in sorted(queries)))
    print('shapes',len(out),'derive',len(records),'precisions',sorted(choices),flush=True)
if __name__=='__main__':main()
