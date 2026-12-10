"""Rebuild the H2 R4 instruction inventory through the approved query.sh interface.

Persist structural facts, evidence locators, response hashes and counts.
The helper's documented get spill is read only at its returned pathname.
No raw result, claim text or imported source file is archived here.
"""
import collections
import concurrent.futures
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

D = Path(__file__).resolve().parent
ATH = Path.home() / 'athanor'
CLI = ATH / 'b300kb/tools/query.sh'
VER = '4b36474c3b9525e96d13427d5a241792c306bb60'
OUT = 'r04_a_'
queries = {}
output_files = {}
def digest(value):
    if not isinstance(value,str):
        value=json.dumps(value,ensure_ascii=False,sort_keys=True)
    return hashlib.sha256(value.encode()).hexdigest()
def j(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def put(name,rows,columns=None):
    rows=list(rows)
    keys=columns or list(dict.fromkeys(k for row in rows for k in row))
    p=D/f'{OUT}{name}.tsv'
    with p.open('w') as f:
        w=csv.DictWriter(f,keys,delimiter='\t',lineterminator='\n',extrasaction='ignore')
        w.writeheader()
        for row in rows:
            w.writerow({k:j(v) if isinstance(v,(dict,list,tuple,set)) else v for k,v in row.items()})
    output_files[name]=len(rows)
def ask(*args):
    assert args[0] in {'page','get','instr','search','topic','verify','derive','recipe','dead','technique'}
    # Use the existing full Python installation with PyYAML. No direct KB module access.
    cmd=['bash',str(CLI),*args]
    proc=subprocess.run(cmd,capture_output=True,env={**os.environ,'PATH':'/opt/venv/python3.13.12/bin:/usr/bin:/bin','PYTHONDONTWRITEBYTECODE':'1'},timeout=100)
    if proc.returncode: raise ValueError((args,proc.stderr.decode()[:300],proc.returncode))
    raw=proc.stdout.decode()
    result=json.loads(raw)
    extra={k:result[k] for k in ('truncated','omitted_for_cap','reduced_to_fit_cap','_truncated','excerpt_chars','showing') if k in result}
    returned={k:len(v) for k,v in result.items() if isinstance(v,list)}
    queries[args]={'argv':list(args),'chars_inc_newline':len(raw),'response_sha256':digest(raw),'keys':list(result),'reported_count':result.get('count'),'total_matches_or_topic':result.get('total_matches',result.get('total','')),'actual_lists':returned,'cap_markers':extra,'claim_chars':result.get('claim_chars'),'claim_delivery':'get/claim_file' if 'claim_file' in result else 'get/claim' if 'claim' in result else ''}
    return result
def batch(calls):
    calls=sorted(set(tuple(v) for v in calls))
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        return dict(zip(calls,pool.map(lambda a:ask(*a),calls)))
def claim(record):
    if 'claim' in record:return record['claim']
    assert record['found'] and 'claim_file' in record
    path=Path(record['claim_file']).resolve()
    assert path.parent==(ATH/'.b300kb').resolve()
    txt=path.read_text()
    # Some tool versions can add a final newline to the emitted file.
    assert len(txt) in {record['claim_chars'],record['claim_chars']+1},(record['id'],len(txt),record['claim_chars'])
    return txt
def qargs(q,kind):
    return ('search',q,'--kind',kind,'--topic','instructions','--limit','184')
def ids_from_instr(res):
    found={x['id'] for x in res.get('results',[]) if x.get('id')}
    for col in ('variants_measured','variants_correctness_only','variants_blocked','variants_pending_review'):
        found.update(res.get(col,[]))
    return found
def pointers(key):
    return key.replace('~','~0').replace('/','~1')
def main():
    assert subprocess.check_output(['git','-C',str(ATH),'rev-parse','HEAD'],text=True).strip()==VER
    index=ask('get','p:data/idioms/INDEX.md'); ix=claim(index)
    structure=ask('get','p:docs/ingest_schema.md'); claim(structure)
    readme=ask('get','p:data/arch/gb300_csv/README.md')
    topic=ask('topic'); instats=topic['topics']['instructions']['by_kind']
    anchors=ask('verify','--group','anchors')
    assert anchors['ok']
    put('anchor',[{'topic':t,'total':info['total'],'by_kind':info['by_kind'],'source_record':'topic /topics/'+t} for t,info in topic['topics'].items()])
    sec=ix.split('## 完整助记符')[1].split('## 纯 CUDA')[0]
    ixroute={op:[x.strip() for x in fam.split('/')] for op,fam in re.findall(r'^\| `([^`]+)` \| ([^|]+?) \|$',sec,re.M)}
    docrows=re.findall(r'^\| .+? \| ([A-Za-z0-9_-]+)\.md \|',ix.split('## PTX 指令')[1].split('## 覆盖')[0],re.M)
    fs=set(docrows)
    page_names=fs|{'fp4_operand_layout','cross-arch-mma-selection','latency'}
    catalog_rows=[]; finding_rows=[]; sections=[]
    outlines=batch([('page',fam,'--outline') for fam in page_names]); pgmap={}
    for (verb,fam,flag),res in outlines.items():
        for pp in res.get('pages',[]):
            if pp['id'].split('/')[-1].lower()==fam+'.md':
                pgmap[fam]=pp['id']
    assert len(pgmap)==len(page_names),page_names-pgmap.keys()
    pages=batch([('get',pid) for pid in pgmap.values()])
    # Only IDs appearing with an actual finding marker on a family page are enumerated.
    for fam,pid in sorted(pgmap.items()):
        rec=pages[('get',pid)]; full=claim(rec); lines=full.splitlines()
        cited=rec['citation'].rsplit(':',1)[0]; base_line=int(rec['citation'].rsplit(':',1)[1])
        found={}
        for n,line in enumerate(lines,base_line):
            m=re.match(r'^\s*(?:[-*+]\s*)?(?:\*\*)?\[(M[0-9]+)(?:✔(?: closed)?)?\]',line)
            if m:
                found[m[1]]={'family':fam,'marker':m[1],'candidate_atom':'f:'+fam+'/'+m[1],'page_id':pid,'page_citation':cited+':'+str(n),'claim_line':n-base_line+1,'method_on_page':(re.search(r'\bmethod=([^|\n]+)',line).group(1).strip() if re.search(r'\bmethod=([^|\n]+)',line) else '')[:180]}
            if re.match(r'^#{1,5}\s',line):
                sections.append({'family':fam,'page_id':pid,'claim_line':n-base_line+1,'source_page_anchor':cited+':'+str(n),'heading_sha256':digest(line),'heading_level':len(line)-len(line.lstrip('#'))})
        finding_rows.extend(found.values())
        catalog_rows.append({'family':fam,'page_id':pid,'citation':rec['citation'],'claim_chars':rec['claim_chars'],'claim_sha256':digest(full),'claim_lines':len(lines),'marker_lines':len(found),'author_index31':fam in fs,'indexed_opcodes':sum(fam in vv for vv in ixroute.values()),'claim_delivery':'get/claim_file' if 'claim_file' in rec else 'get/claim'})
    put('families',catalog_rows);put('finding_markers',finding_rows);put('page_sections',sections)
    print('families',len(catalog_rows),'markers',len(finding_rows),flush=True)
    # Search the named families to supplement the older, 131-entry routing table.
    # Distinct semantic questions; search text is never used to stitch a claim.
    routes=collections.defaultdict(set)
    queries1=[('instr',op) for op in ixroute]
    base_tokens={x.split('.')[0] for x in ixroute}
    queries1.extend(('instr',base) for base in base_tokens)
    queries1 += [qargs(fam,'instr') for fam in page_names]
    family_queries=batch(queries1)
    for args,r in family_queries.items():
        ids=ids_from_instr(r) if args[0]=='instr' else {x['id'] for x in r.get('results',[]) if x['id'].startswith('i:')}
        for i in ids: routes[i].add(args)
    print('discovered',len(routes),'known',instats['instr'],flush=True)
    # Search source-row topic labels rather than synthesizing unseen IDs.
    if len(routes)<instats['instr']:
        more=batch([qargs(x,'instr') for x in ['correctness','speedup','latency','availability','semantics','throughput','bandwidth','skew','register','value']])
        for a,r in more.items():
            for row in r.get('results',[]):
                if row['id'].startswith('i:'):routes[row['id']].add(a)
    variants=batch([('get',i) for i in routes])
    assert all(r['kind']=='instr' and r['found'] and r['id']==a[1] for a,r in variants.items())
    if len(routes)!=instats['instr']:print('partial',len(routes),'/',instats['instr'],flush=True)
    exact_lookups=batch([('instr',r['path'].removesuffix('/merged')) for r in variants.values()])
    variants_rows=[];field_rows=[];pending_rows=[];csv_fragments=[]
    examples=[('topic','instructions','--atoms-only','--limit','422'),('instr','tcgen05'),('instr','tcgen05.mma','--metric','latency'),('instr','tcgen05.mma','--metric','throughput'),('instr','add.f32x2'),('search','SASS','--kind','instr','--topic','instructions','--limit','144')]
    examples+= [('page',name,'--outline') for name in ['instruction_measured.csv','tensorcore.csv','sync_async.csv','memory_bandwidth.csv','instructions','idioms']]
    batch(examples)
    for a,r in sorted(variants.items()):
        iid=r['id']; op=r['path'].removesuffix('/merged')
        direct=exact_lookups['instr',op]
        own=next((row for row in direct.get('results',[]) if row['id']==iid),{})
        assert iid in ids_from_instr(direct)
        text0=r.get('source_text',{})
        rec_fam=re.match(re.escape(op)+r' \[([^\]]+)\]',r['claim']); fam=rec_fam[1] if rec_fam else ''
        document_route=ixroute.get(op,[])
        groups=[suffix for suffix in ('measured','correctness_only','blocked','pending_review') if iid in direct.get('variants_'+suffix,[])]
        meta={'atom_id':iid,'ptx_or_probe_label':op,'get_claim_family':fam,'index_routes':document_route,'variant_groups':groups,'confidence':r.get('confidence'),'sass_returned':own.get('sass'),'operand_kind_returned':own.get('kind_operand'),'measured_via_returned':r.get('measured_via'),'citation':r['citation'],'provenance':r.get('provenance'),'source_page':text0.get('page'),'source_span':text0.get('lines'),'source_chars':text0.get('chars'),'source_text_excerpt_flag':text0.get('excerpt',False),'source_text_ends_ellipsis':text0.get('text','').endswith(' ...'),'measured_keys':list(r.get('measured',{})),'verdict_keys':list(r.get('verdict',{})),'pending_ids':[row['atom'] for row in own.get('pending_review',[])],'has_read_with':bool(r.get('read_with')),'discovery_argv':list(sorted(routes[iid],key=lambda x:(len(x),x))[0]),'exact_instr_row_returned':bool(own),'exact_instr_nmatched':direct.get('count'),'exact_instr_results_returned':len(direct.get('results',[]))}
        variants_rows.append(meta)
        for grp in ['measured','verdict']:
            for mk,vl in r.get(grp,{}).items():
                value_string=str(vl); unit=''; match=re.match(r'[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?\s+(.+?)(?: \[\d+ rows?, .*?\])?$',value_string)
                if grp=='measured' and match:unit=match[1]
                hinted=re.search(r'\[(\d+) rows?, (.*?)\]',value_string)
                field_rows.append({'atom_id':iid,'ptx_or_probe_label':op,'family':fam,'band':'probe-harness','container':grp,'metric_key':mk,'get_json_pointer':'/'+grp+'/'+pointers(mk),'unit_in_projection':unit,'explicit_group_size':int(hinted[1]) if hinted else '', 'value_sha256':digest(value_string),'citation':r['citation'],'source_span':text0.get('lines'),'source_text_excerpt':text0.get('excerpt',False),'method_key_if_present':'/measured_via' if r.get('measured_via') else ''})
        for k,row in enumerate(own.get('pending_review',[])):
            pending_rows.append({'variant':iid,'atom_id':row['atom'],'metric':row['metric'],'instr_json_pointer':'/results/<id>/pending_review/'+str(k),'keys':list(row),'contains_hw_context':bool(row.get('hw_context')),'contains_repro':bool(row.get('repro'))})
        if text0:csv_fragments.append((iid,text0))
    put('variants',variants_rows);put('fields',field_rows);put('attached_pending',pending_rows)
    # Reconcile each visible CSV row START and the stable columns that precede its notes.
    # Do not infer hidden rows from a source-span endpoint. The tokenizer uses positively
    # identified opcodes on both sides of a row boundary, and validates the row-number span.
    allptx={x['ptx_or_probe_label'] for x in variants_rows}
    regex=re.compile(r'(?<!\S)([a-zA-Z][\w-]*),('+'|'.join(re.escape(i) for i in sorted(allptx,key=len,reverse=True))+r'),')
    seen=collections.defaultdict(list);problems=[]
    for iid,span in csv_fragments:
        s=span['text'];start,end=map(int,span['lines'].split('-'));matches=list(regex.finditer(s))
        cropped=s.endswith(' ...')
        if not matches or matches[0].start()!=0 or (not cropped and len(matches)!=end-start+1):
            problems.append({'atom_id':iid,'start':start,'end':end,'vis_starts':len(matches),'cropped':cropped,'reason':'unverified row boundaries'});continue
        for idx,m in enumerate(matches):
            line=start+idx
            rawrow=s[m.start():matches[idx+1].start() if idx+1<len(matches) else len(s)].strip()
            if line>end:raise AssertionError((iid,span['lines'],line))
            table=span['page'].rsplit('/',1)[-1]
            metric_col={'instruction_measured.csv':3,'tensorcore.csv':4,'sync_async.csv':2,'memory_bandwidth.csv':2}[table]
            cells=next(csv.reader([rawrow]))
            if len(cells)<=metric_col+2:
                problems.append({'atom_id':iid,'start':line,'end':line,'vis_starts':1,'cropped':cropped,'reason':'metric/unit not fully visible'});continue
            # A truncated note may still expose a full metric and unit. Retain that boundary.
            visible_ending=not (cropped and idx==len(matches)-1)
            datum={'source_page':span['page'],'source_line':line,'formal_key':span['page']+':'+str(line),'source_row_family':cells[0],'ptx_or_probe_label':cells[1],'metric_in_csv':cells[metric_col],'unit_in_csv':cells[metric_col+2],'operand_kind_in_csv':cells[2] if table=='tensorcore.csv' else '', 'sass_in_csv':cells[3 if table=='tensorcore.csv' else 2] if table in {'instruction_measured.csv','tensorcore.csv'} else '','value_sha256':digest(cells[metric_col+1]),'notes_reach_next_row_or_end':visible_ending}
            seen[datum['formal_key']].append((iid,datum))
    merged=[]
    for key,views in sorted(seen.items(),key=lambda item:(item[0].split(':')[0],int(item[0].split(':')[-1]))):
        one=dict(views[0][1]); frozen={k for k in one if k!='notes_reach_next_row_or_end'}
        assert all(all(row[k]==one[k] for k in frozen) for _,row in views),(key,views)
        one['notes_reach_next_row_or_end']=any(row['notes_reach_next_row_or_end'] for _,row in views)
        one['get_ids_which_expose_line']=[idx for idx,_ in views]
        one['get_primary']=next((idx for idx,row in views if row['notes_reach_next_row_or_end'] and idx in {x['atom_id'] for x in variants_rows if x['ptx_or_probe_label']==one['ptx_or_probe_label']}),next((idx for idx,row in views if row['notes_reach_next_row_or_end']),views[0][0]))
        merged.append(one)
    put('csv_row_keys',merged);put('csv_parse_limits',problems,['atom_id','start','end','vis_starts','cropped','reason'])
    print('instr',len(variants_rows),'fields',len(field_rows),'CSV',len(merged),'pending',len(pending_rows),flush=True)
    # Remaining instruction-topic structures. Partition by formally returned class and
    # prefix labels; do not manufacture adjacent atom IDs or search for padding tokens.
    dtypes=['sass','family','instr','control','instr_kernel_level','instr_operand_form','instr_opclass','instr_kind_impl','instr_kind_family','instr_family_chain','instr_dtype_preserving']
    qty=ask(*qargs('sass','quantity'));classes=[r['id'].split('%2E')[-1] for r in qty['results']]
    rs=batch([qargs(t,'mapping') for t in dtypes+classes])
    mappings={}
    def harvest(runs):
        for a,v in runs.items():
            for row in v['results']:
                if row['id'].startswith('m:'):
                    mappings.setdefault(row['id'],a)
    harvest(rs)
    # Distinct opcode questions recover operand classifications for the exact SASS
    # mnemonics already visible in the opclass table or the merged/provenance output.
    opnames={unquote(i.split('/')[-1]) for i in mappings if i.startswith('m:instr_opclass/')}
    opnames.update(i['sass_returned'] for i in variants_rows if i['sass_returned'])
    opnames.update(i['sass_in_csv'] for i in merged if i['sass_in_csv'])
    harvest(batch([qargs(n,'mapping') for n in opnames if n and n.lower()!='none']))
    mapget=batch([('get',i) for i in mappings]+[('get',r['id']) for r in qty['results']])
    other=[]
    for a,r in mapget.items():
        if not r.get('found'):raise AssertionError(a)
        other.append({'atom_id':r['id'],'kind':r['kind'],'group':r['id'].split('/')[0],'value_type':type(r.get('value')).__name__,'value_sha256':digest(r.get('value')),'confidence':r.get('confidence'),'citation':r['citation'],'source_record_key':r.get('path'),'discovery_argv':list(mappings.get(r['id'],qargs('sass','quantity')))})
    put('instruction_context',other)
    print('maps',len(mappings),'/',instats['mapping'],'qty',len(qty['results']),'/',instats['quantity'],flush=True)
    put('queries',(queries[k] for k in sorted(queries)))
    (D/(OUT+'counts.json')).write_text(json.dumps({'commit':VER,'tags':instats,'anchor':anchors['checks'][0]['stats'],'output_counts':output_files,'index_opcodes':len(ixroute),'index_source':'get p:data/idioms/INDEX.md','finding_groups':len({x['family'] for x in finding_rows}), 'mapping_groups':dict(collections.Counter(i.split('/')[0] for i in mappings))},indent=2,ensure_ascii=False)+'\n')
if __name__=='__main__':
    main()
