"""Verify exact ID returns and record factual supplements, never preserve claim files or raw logs."""
from r06_a_discover import *
from r06_a_replay import getids
from r04_a_catalog import digest
from r05_b_cells import INDEXED, GATES, RAWCOND, compact_facts
from collections import Counter
import sys
HEADER={
 'exact':'atom kind citation confidence claim_chars claim_sha256 source_span source_chars shown_chars excerpt value_present value_unit value_sha256 metric_digests declared_fields related_atoms other_observations',
 'page_sections':'atom start end nonempty section_locator evidence_purpose numeric_lines mentioned_units',
 'supp_quantity':'atom citation value_presence factual_value original_unit confidence source_span visible_record_fields scope_signals method_signals',
 'supp_cell':'atom family citation carrier coverage_role conditions methods qualifier_fields null_fields',
 'supp_metrics':'atom field value original_unit_or_field_semantics role',
 'supp_topology':'atom citation subject relationship target canonical_node_or_edge',
 'exact_limits':'request returned notes'
}
def signals(s):
    return list(dict.fromkeys(re.findall(r'(?i)\b(?:sm_\d+[af]?|B300|GB300|L20D|GPU\s?\d+|CC\s*10\.3|CUDA\s*\d+(?:\.\d+)*|NCU|SASS|ptxas|clock64|cudaEvent|globaltimer|NVML|NREP\s*=?\d+|[0-9]+\s*(?:warp|CTA|thread)s?|M\d+N\d+(?:K\d+)?)\b',s)))
def section_purpose(k,title):
    if 'ingest_schema' in k:
        if re.search('CSV|MISS|PTX|SASS|qualifier|g1|dry-run|支|形态',title,re.I):return '模型的指令归并、覆盖与实际用例；与指令/历史行按键对照'
        if re.search('测|latency|精度|误差|距离|interval',title,re.I):return '区别可静态确定、需测量或只能给范围的量'
        return '摄入器的设计、验证或输入约束；程序化合同'
    if 'layer2_components' in k:
        return '组件连边及其端点' if '/link.' in k else '组件资源、行为、测量或模型假设；逐条保留原置信'
    if 'cost_functions' in k:return '组合模型参数、证据等级、固定负载或局限'
    return '源页技术说明、测法、设计或局限；正文逐节据此转写'
def main():
    seeds,_=seedsets(); candidates=set(seeds)
    for f in ('r06_a_discovery','r06_a_historical_keys','r06_a_category_additions','r06_a_public_followup','r06_a_graph_keys','r06_a_array_keys','r06_a_native_keys'):
        if (D/(f+'.tsv')).exists():candidates.update(x['atom'] for x in read(f))
    if (D/'r06_b_routes.tsv').exists():candidates.update(next(iter(r.values())) for r in read('r06_b_routes'))
    r5q={r['atom_id'] for r in read('r05_a_quantities')}|{r['id'] for r in read('r05_b_quantities')}|{r['id'] for r in read('r05_a_support') if r['kind']=='quantity'}
    r5c={r['id'] for r in read('r05_b_cell_context')}
    r5p={r['page_id'] for r in read('r05_a_pages')}|{r['id'] for r in read('r05_b_page_routes')}
    known=set(); bad=set(); rows={key:[] for key in HEADER}
    for name in HEADER:
        if (D/('r06_a_'+name+'.tsv')).exists():
            prior=read('r06_a_'+name);rows[name]=[list(r.values()) for r in prior]
            if name=='exact':known={r['atom'] for r in prior};candidates.update(k for r in prior for k in json.loads(r['related_atoms']))
            if name=='exact_limits':bad={r['request'] for r in prior}
    def fetch(k):
        expected=Path.home()/'athanor/.b300kb'/(re.sub('[^a-zA-Z0-9_.-]','_',k)+'.txt');pre=expected.exists()
        d=q(['get',k])
        if not d.get('found') or d.get('id')!=k:return (k,d,None)
        if 'claim' in d:return (k,d,d['claim'])
        f=Path(d['claim_file']);assert f==expected
        try: c=f.read_text();assert len(c)==d['claim_chars'];return (k,d,c)
        finally:
            if not pre:f.unlink(missing_ok=True)
    while True:
        todo=sorted(candidates-known-bad)
        if not todo:break
        print('get',len(todo),flush=True)
        # Checkpoints contain only the projected fields. They are also the final ledgers.
        for off in range(0,len(todo),200):
            for k,d,c in batch(fetch,todo[off:off+200]):
                if c is None:
                    bad.add(k);rows['exact_limits'].append([k,d.get('id',''),'该字符串未回显同一正式原子；只作导航']);continue
                known.add(k);kind=d['kind'];s=d.get('source_text',{});cit=d['citation'];conf=d.get('confidence','')
                refs=set()
                for name in ('read_with','counter_evidence','overturns','pending_review'):
                    for a,linked,field in getids(d.get(name,{}),name):
                        if a!=k:refs.add(a)
                candidates.update(refs)
                fieldhash={container:{name:digest(value) for name,value in d.get(container,{}).items()} for container in ('measured','verdict') if isinstance(d.get(container),dict)}
                al=d.get('also_measured',{});al=al.get('superseded',[]) if isinstance(al,dict) else []
                obs=[[v.get('citation'),trimfacts(v.get('value')),v.get('unit')] for v in al]
                rows['exact'].append([k,kind,cit,conf,len(c),digest(c),s.get('lines',''),s.get('chars',''),len(s.get('text','')) if s else '',s.get('excerpt',False),'value' in d,d.get('unit',''),digest(d['value']) if 'value' in d else '',js(fieldhash),js(list(d)),js(sorted(refs)),js(obs)])
                if kind=='quantity' and k not in r5q:
                    txt=s.get('text','');pr=d.get('provenance','');m=d.get('measured_via','')
                    fields=list(dict.fromkeys(re.findall(r'(?<![\w.])([a-zA-Z_][\w.-]{1,50}):\s',txt)))
                    rows['supp_quantity'].append([k,cit,'present' if 'value' in d else 'absent',js(trimfacts(d.get('value'))) if 'value' in d else '',d.get('unit',''),conf,s.get('lines',''),js(fields),js(signals(str(pr)+' '+txt)),js(signals(str(m)+' '+str(pr)))])
                if kind=='cell' and k not in r5c:
                    d['claim']=c;fam=k[2:].split('/')[0];o,carrier=extract(d);role=status_for(fam,o,d)
                    cond={a:trimfacts(b) for a,b in o.items() if re.match(r'^[DUGSA]\d',a) or a in RAWCOND|{'axis','E','load','tensor_duty','n_waves','occ_cta_per_sm','resident_slots','dyn_smem_b','work_iters_ffma','block','n_barriers','n_launches','victim_kind','n_on_issuer_sched','nrep','contained','contaminated','cfg','verdict','event','clean'}}
                    null=[p for p,v in leaves(o) if v is None];rolefields=trimfacts(compact_facts(o,fam,d))
                    rows['supp_cell'].append([k,fam,cit,carrier,role,js(cond),js(trimfacts(select_env(o))),js(rolefields),js(null)])
                    for field,val in o.items():
                        eligible=(re.match(r'm(?:\d+[a-z]?)?_',field) or field in INDEXED.get(fam,set()) or (fam=='grid_sched_raw' and field not in RAWCOND|{'_argv'} and isinstance(val,(int,float))))
                        if eligible and fam not in GATES and field not in ('m8_sass','m8_correctness','m7_note','m2_note','m7_regime'):
                            for p,v in leaves(val,'/'+field):
                                if isinstance(v,(float,int)) and not isinstance(v,bool):rows['supp_metrics'].append([k,p,v,unit(field,p),role])
                if kind=='page' and k not in r5p:
                    lines=c.splitlines(); starts=[(i,l) for i,l in enumerate(lines,1) if re.match(r'^#{1,6} +',l)]
                    if not starts or starts[0][0]>1:starts.insert(0,(1,'document front matter'))
                    for ix,(n,title) in enumerate(starts):
                        end=starts[ix+1][0]-1 if ix+1<len(starts) else len(lines);seg=lines[n-1:end]
                        num=[i for i,l in enumerate(seg,n) if re.search(r'\d+(?:\.\d+)?\s*(?:cyc|GB|KB|TB|MB|SM|CTA|B/cyc|warp|%|TFLOPS|GFLOPS|GHz|MHz|ns|µs)',l,re.I)]
                        units=sorted(set(re.findall(r'(?i)(?:B/cyc(?:/SM)?|cycles?|cyc(?:/op)?|GB/s|TB/s|KB|KiB|MB|MHz|GHz|TFLOPS|FLOP/byte|µs|\bns\b)', ' '.join(seg))))
                        rows['page_sections'].append([k,n,end,sum(bool(x.strip()) for x in seg),title.lstrip('# ')[:100],section_purpose(k,title),js(num),js(units)])
                if kind=='component':
                    base=re.sub(r'#\d+$','',k);parts=base[2:].split('~')
                    rows['supp_topology'].append([k,cit,parts[0],parts[1] if len(parts)>=3 else 'node',parts[2] if len(parts)>=3 else '',base])
            for name,h in HEADER.items():out(name,h,rows[name])
    print('unique',len(known),'unresolved labels',len(bad),flush=True)
if __name__=='__main__':main()
