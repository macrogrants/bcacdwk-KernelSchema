"""Attach independent factual notes to verified full finding claims; keep references and method."""
from r05_b_cells import *
from r05_b_quantities import pterms
import hashlib
def idrefs(obj):
    if isinstance(obj,dict):return [obj['id']] if 'id'in obj else [s for s in idrefs(obj.get('atoms',[]))]
    if isinstance(obj,list):return [s for i in obj for s in idrefs(i)]
    return [obj] if isinstance(obj,str) and re.match(r'^[a-z]+:',obj) else []
def main():
    fam=None;notes={}
    for l in (D/'r05_b_finding_notes.txt').read_text().splitlines():
        if m:=re.fullmatch(r'\[(\w+)\]',l):fam=m[1];i=0;continue
        if l:
            i+=1;notes[f'f:{fam}/M{i:03d}']=l
    rows=[x for x in read('r04_a_verified_findings.tsv') if '@sources/memory/' in x['citation']]
    assert {x['atom_id'] for x in rows}==set(notes) and len(notes)==432
    with ThreadPoolExecutor(8) as ex:
        facts=[]
        for row,d in zip(rows,ex.map(get,[x['atom_id'] for x in rows])):
            k=d['id'];claim=d['claim'];assert hashlib.sha256(claim.encode()).hexdigest()==row['claim_sha256']
            method=d.get('measured_via') or row['method']
            role=('编译与编码' if re.search(r'ptxas|SASS|cuobjdump|compile',method,re.I) else '方法见 measured_via')
            if re.search(r'clock|cudaEvent|ncu|tim',method,re.I):role='计时/计数器，定义见改写'
            if re.search(r'负对照|correct|random|ref|runtime|run_|sweep',method,re.I):role='变体正确性/实验对照，定义见改写'
            if k=='f:tcgen05_st/M002':role='重引同族 M001'
            if not method:role='计时方法来自 claim；原记录未单列 measured_via'
            notes0=pterms(claim[:]);scope=d.get('scope')
            targets=sorted(set(re.findall(r'sm_\d{2,3}a?|compute_\d{2,3}a?|B300',claim,re.I)))
            hw='；'.join(targets) if targets else 'B300KB 族页范围；该 finding 未单列设备号/target'
            facts.append([k,d['family'],d['citation'],'/claim',row['source_text_lines'],d.get('confidence'),method,notes[k],js(notes0),role,js(idrefs(d.get('read_with'))),js(idrefs(d.get('counter_evidence'))),js(idrefs(d.get('overturns'))),bool(scope or d.get('read_with',{}).get('scope') if isinstance(d.get('read_with',{}),dict) else scope),d.get('source_text',{}).get('excerpt',False),'memory#'+d['family'].replace('_','-'),hw])
    emit('findings',['id','family','citation','field','source_span','confidence','measured_via','engineering_result','condition_tokens_in_claim','role','related_ids','counter_evidence','overturns','scope_notice','source_excerpt','target_anchor','hardware_scope_or_explicit_targets'],facts)
if __name__=='__main__':main()
