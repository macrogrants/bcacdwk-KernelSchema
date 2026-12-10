"""Flatten each published model field without turning its coefficients, priors or structural zeros into measurements."""
import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path
from r08_a_cycle_fetch import BASE, ROOT, DISC
from r08_a_build import table

def compact(x):return json.dumps(x,separators=(",",":"),ensure_ascii=False)
def escape(x):return str(x).replace("~","~0").replace("/","~1")
def load(f):return json.loads(f.read_text())
def route(f):
    n=f.name
    if n.startswith(("tensor","blackwell.tmem","blackwell.umma")):return "microbench/nvidia/B300/instructions.md#tcgen05"
    if n.startswith(("memory","storage")):return "microbench/nvidia/B300/memory.md"
    if n.startswith(("synchronization","blackwell.clc")):return "microbench/nvidia/B300/warp-collectives.md"
    return "microbench/nvidia/B300/instructions.md"
def nodes(value,path=(),guards=(),scope=""):
    if isinstance(value,list):
        for i,child in enumerate(value):yield from nodes(child,path+(i,),guards,scope)
    if isinstance(value,dict):
        if 'scope' in value:scope=value['scope']
        if 'guard' in value:guards=guards+(value['guard'],)
        if 'fields' in value:
            for field,data in value['fields'].items():
                yield path+('fields',field),guards,scope,field,data
        for k,v in value.items():
            if k not in ("fields","guard"):yield from nodes(v,path+(k,),guards,scope)
def main():
    base=ROOT/BASE;j=load(base/'sources.json'); rows=[];stats=[];references=Counter()
    for f in sorted([*(base/'leaves').glob('*.json'),*(base/'mechanisms').glob('*.json')]):
        nrows=0;measure_rows=0;byclass=Counter()
        for path,guards,scope,field,d in nodes(load(f)):
            model=d['model']; sources=d.get('sources',[])
            ev=sorted({j.get(s,{}).get('evidence','unregistered') for s in sources})
            stem=str(path[0]);g={s['axis']:s['value'] for s in guards if s.get('operator')=='eq'}
            kind=g.get('umma_kind'); opclass=stem.partition("operation_class=")[2].split("/")[0]
            cls={'f16':'UTCHMMA','tf32':'UTCHMMA','f8f6f4':'UTCQMMA','mxf8f6f4':'UTCQMMA','mxf4':'UTCOMMA','mxf4nvf4':'UTCOMMA'}
            for ref in sources:references[ref]+=1
            axis=model.get('axes',[model['axis']] if 'axis' in model else [])
            pairs=[((),model['value'],'/value')] if 'value' in model else ([(tuple(v[:-1]),v[-1],'/points/'+str(i)) for i,v in enumerate(model['points'])] if 'points' in model else [(model['domain'],{k:model[k] for k in ('slope','intercept')},'')])
            for coord,val,tail in pairs:
                label='published model coordinate; attribution by field only'
                if ev==['placeholder']:label='placeholder'
                elif ev==['structural']:label='structural convention'
                elif 'unregistered' in ev:label='unregistered source'
                elif field in ('enabled','resource','issue_group_resource','queue_class','sharing','collector','has_chain_turn'):label='configuration/classification'
                if f.name.startswith("tensor.") and kind and cls.get(kind)!=opclass:label='unreachable class/kind product'
                if f.name=="tensor.completion.json" and opclass==cls.get(kind) and len(coord)==6:
                    if (str(kind).startswith("mx") and coord[3] in ("sp","ws_sp")) or (kind=='mxf4nvf4' and g['cta_group']==2 and g['a_src']=='smem' and list(coord[:4])==[256,160,96,'normal'] and val==0):
                        label='unmeasured completion / structural fallback'
                if f.name=="tensor.pipe.json" and opclass==cls.get(kind) and len(coord)==6 and kind=='mxf4nvf4' and g['cta_group']==2 and g['a_src']=='smem' and list(coord)==[256,160,96,'normal',0,0]:
                    label='registry states retained beat 80; actual published point differs; unresolved' if val!=80 else 'retained legacy experimental beat; r3 completion gate failed'
                pointer='/'+'/'.join(map(escape,path))+'/model'+tail
                fpath=str(f.relative_to(base))
                primary=hashlib.sha256((fpath+'#'+pointer).encode()).hexdigest()[:16]
                rows.append([primary,fpath,pointer,stem,compact(list(guards)),scope,field,model['kind'],compact(axis),compact(coord),compact(val),'|'.join(sources),'|'.join(ev),label,route(f)])
                byclass[label]+=1;nrows+=1
        stats.append([str(f.relative_to(base)),nrows,compact(dict(byclass)),route(f)])
    assert len(rows)==len({r[0] for r in rows})
    with gzip.open(DISC/'r08_a_cycle_coordinates.tsv.gz','wt') as o:
        w=csv.writer(o,delimiter="\t",lineterminator="\n");w.writerow(['coordinate_id','file_under_blackwell','json_pointer','root_key','parent_guards','scope','quantity','model_type','axis_order','coordinate','published_value','registered_source_ids','registered_evidence_classes','disposition','intended_page']);w.writerows(rows)
    table(DISC/'r08_a_cycle_coverage.tsv',['file_under_blackwell','coordinate_count','disposition_count','destination'],stats)
    table(DISC/'r08_a_cycle_registry.tsv',['source_key','evidence_class','upstream_artifact_locator','source_protocol','number_of_referencing_fields','R8_disposition'],[(k,v['evidence'],v.get('artifact',''),v.get('protocol',''),references[k],"join to source description for hardware, derivation, exceptions; full-sample path may be author-local" if references[k] else "registered source; consult its own description; no active field links") for k,v in j.items()]+[(s,'unregistered','','',n,'orphan source key; coordinate excluded from observation') for s,n in references.items() if s not in j])
if __name__=="__main__":main()
