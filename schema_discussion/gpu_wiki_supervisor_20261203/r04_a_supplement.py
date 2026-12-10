"""Verify finding keys and cover staged records with the documented read-only verbs."""
from r04_a_catalog import *
def readtab(name):
    with (D/f'{OUT}{name}.tsv').open() as f:return list(csv.DictReader(f,delimiter='\t'))
def discover_pending():
    p=ask('topic','pending','--atoms-only','--limit','42')
    evidence={r['id']:('topic','pending','--atoms-only','--limit','42') for r in p['atoms']}
    names={r['family'] for r in readtab('families')}|{r['id'].split('/')[0][3:] for r in p['atoms']}
    def search_pending(terms):
        calls=[('search',t,'--kind','pending','--topic','pending','--limit','42') for t in terms]
        for a,r in batch(calls).items():
            for x in r.get('results',[]):
                if x['id'].startswith('pr:'):evidence.setdefault(x['id'],a)
    for a,r in batch([('dead','--family',f) for f in names]).items():
        for x in r.get('pending_review',[]): evidence.setdefault(x['id'],a)
    search_pending(names|{'bandwidth','latency','throughput','store','softmax','prefetch','warp specialization','GEMM','correctness','register','attention','pipeline','barrier','FP4','reduction','epilogue','persistent','tensor','issue','accumulator','operand','occupancy','transpose','CTA','NVFP4','quantization','dequantize','SASS','NCU'})
    # Follow explicit cross references supplied by get rather than constructing queue IDs.
    seen={}; todo=set(evidence)
    while todo:
        for a,r in batch([('get',i) for i in todo]).items():
            assert r['found'] and r['id']==a[1]
            seen[a[1]]=r
            for i in re.findall(r'pr:[a-zA-Z0-9_-]+/PR[0-9]+',j(r.get('read_with',{}))+j(r.get('pending_review',{}))):
                evidence.setdefault(i,a)
        todo=set(evidence)-set(seen)
    pending=[]
    for i,r in sorted(seen.items()):
        info=r['pending_review']
        pending.append({'atom_id':i,'family':r.get('family'),'kind':info.get('record_kind'),'confidence':r.get('confidence'),'source_record':info.get('staged_in'),'citation':r['citation'],'unit_if_scalar':r.get('unit'),'scalar_present':'value' in r,'has_repro':bool(info.get('repro')),'has_hw_context':bool(info.get('hw_context')),'get_keys':list(r),'pending_keys':list(info),'source_chars':r.get('source_text',{}).get('chars'),'source_excerpt':r.get('source_text',{}).get('excerpt',False),'discovery_argv':list(evidence[i])})
    put('pending',pending)
    print('pending',len(pending),'/',p['total'],flush=True)
def verify_findings():
    rows=readtab('finding_markers')
    if len(rows)!=1468:
        # The indexed format page has six marked (checked) IDs besides two undecorated IDs.
        pg=ask('get','p:data/idioms/fp4_operand_layout.md'); tx=claim(pg); base=pg['citation'].rsplit(':',1)[0]
        fam='fp4_operand_layout';rows=[r for r in rows if r['family']!=fam]
        for n,line in enumerate(tx.splitlines(),1):
            m=re.match(r'^- \[(M[0-9]+)(?:✔(?: closed)?)?\]',line)
            if m:
                rows.append({'family':fam,'marker':m[1],'candidate_atom':'f:'+fam+'/'+m[1],'page_id':pg['id'],'page_citation':base+':'+str(n),'claim_line':n,'method_on_page':''})
        put('finding_markers',rows)
        families=readtab('families')
        for f in families:
            if f['family']==fam:f['marker_lines']='8'
        put('families',families)
    results=batch([('get',r['candidate_atom']) for r in rows])
    verified=[]
    for row in rows:
        r=results['get',row['candidate_atom']]
        assert r.get('found') and r['kind']=='finding' and r['id']==row['candidate_atom'],row
        cites=r['citation'].split('@')[-1]; pc=row['page_citation'].split('@')[-1]
        verified.append({'atom_id':r['id'],'family':r['family'],'marker':row['marker'],'page_id':row['page_id'],'page_claim_line':row['claim_line'],'citation':r['citation'],'page_row_matches_get':pc==cites,'confidence':r.get('confidence'),'method':r.get('measured_via'),'claim_chars':r.get('claim_chars'),'claim_sha256':digest(claim(r)),'source_record':r.get('provenance'),'source_text_lines':r.get('source_text',{}).get('lines'),'source_text_excerpt':r.get('source_text',{}).get('excerpt',False),'counter_evidence_ids':re.findall(r'[fictpq]:[A-Za-z0-9_.%/:-]+',j(r.get('counter_evidence',{}))),'has_scope':'scope' in r,'has_read_with':'read_with' in r,'has_overturns':'overturns' in r})
    put('verified_findings',verified)
    print('verified',len(verified),'coordinates agreed',sum(r['page_row_matches_get'] for r in verified),flush=True)
def extra_maps():
    records=readtab('instruction_context')
    seen={r['atom_id'] for r in records}
    for word in ('MEMBAR','zero'):
        args=qargs(word,'mapping'); out=ask(*args)
        for row in out['results']:
            if row['id'] in seen:continue
            r=ask('get',row['id']);assert r['found']
            records.append({'atom_id':r['id'],'kind':r['kind'],'group':r['id'].split('/')[0],'value_type':type(r.get('value')).__name__,'value_sha256':digest(r.get('value')),'confidence':r.get('confidence'),'citation':r['citation'],'source_record_key':r['path'],'discovery_argv':list(args)})
            seen.add(row['id'])
    put('instruction_context',sorted(records,key=lambda x:x['atom_id']))
def main2():
    extra_maps();discover_pending();verify_findings()
    put('supplement_queries',(queries[k] for k in sorted(queries)))
    p=D/(OUT+'counts.json');cts=json.loads(p.read_text());mp=readtab('instruction_context')
    cts['mapping_groups']=dict(collections.Counter(r['group'] for r in mp if r['kind']=='mapping'))
    for name in ('families','finding_markers','instruction_context','pending','verified_findings','supplement_queries'):
        cts['output_counts'][name]=len(readtab(name))
    p.write_text(json.dumps(cts,indent=2,ensure_ascii=False)+'\n')
if __name__=='__main__':main2()
