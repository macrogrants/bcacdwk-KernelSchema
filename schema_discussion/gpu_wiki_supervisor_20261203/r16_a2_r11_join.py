from r16_a2_core import *
def run():
    sources=['r16_a2_R11_json.tsv.gz','r16_a2_R11_direct_native.tsv.gz','r16_a2_R11_syntax.tsv.gz','r16_a2_R11_exceptions.tsv.gz','r16_a2_R11_project_tail.tsv.gz','r16_b2_client_A_R11.tsv.gz','r16_a2_R11_macro_exceptions.tsv.gz','r16_b2_docs_A_R11.tsv.gz'];merged={};witness=[]
    for s in sources:
        if not (D/s).exists():continue
        for r in rows(s):
            key=(r['table'],r['physical']);v=(r['status'],r['primary'],r['reason'],s)
            if key not in merged or merged[key][0]!='read' and v[0]=='read':merged[key]=v
            witness.append((*key,s,*v[:3]))
    save('r16_a2_R11_direct.tsv.gz','table physical status primary reason',[(*k,*v[:3]) for k,v in sorted(merged.items())])
    save('r16_a2_R11_direct_provenance.tsv.gz','table physical evidence_file status primary reason',witness)
    print(len(merged),Counter(v[0] for v in merged.values()))
if __name__=='__main__':run()
