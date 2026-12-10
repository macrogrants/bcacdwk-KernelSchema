"""Commit final selected-entity provenance including cross-module consumers or the locked source-list proof."""
from r16_a2_core import *
def run():
    cross=defaultdict(list)
    for r in rows('r16_a2_entity_cross_module_consumers.tsv.gz'):cross[r['entity_file'],r['entity']].append(r)
    out=[];missing=[]
    for r in rows('r16_a2_entity_229_dispositions.tsv.gz'):
        rp,rv,p,bl,nm=r['repo'],r['revision'],r['path'],r['blob'],r['named_entity'];extra=cross[p,nm];limited=r['limitation'];note='';other='';stat=r['status'];a,b=int(r['first']),int(r['last'])
        if extra:
            other=' | '.join(dict.fromkeys(x['call_url'] for x in extra));limited='';note='已在固定树找到具名导入、类调用/继承钩子与相应消费者。'
        elif limited:
            root=LIVE if rp=='.' else POOL/rp;result=subprocess.run(['git','-C',root,'grep','-n','-w',nm,rv,'--','*.py'],capture_output=True,text=True,check=True)
            rr=result.stdout.splitlines();actual=[]
            for z in rr:
                _,f,line,frag=z.split(':',3);line=int(line);bb,ls=original(rp,rv,f);assert ls[line-1]==frag;assert (f==p and line==a and nm in frag and 'def ' in frag) or frag.lstrip().startswith('#'),(f,line,nm)
                missing.append((rp,rv,p,a,nm,f,bb,line,digest(frag),'函数定义' if line==a and f==p else '注释',ref(rp,rv,f,line)))
            note='固定树 *.py 中对该名字只有定义'+('及注释。' if len(rr)>1 else '。');limited='导出函数的输入、返回与错误可由定义说明；没有在这个固定 Python 树内找到以该拼写真正调用的消费者。'
        out.append((rp,rv,p,bl,a,b,r['source_sha256'],nm,r['H1_overlapping'],stat,r['primary'],r['method'],r['native_consumers'],other,note,limited))
    save('r16_a2_entity_no_call_proof.tsv','repo revision entity_file entity_first entity matched_file blob line sha256 use source_url',missing)
    save('r16_a2_entity_final.tsv.gz','repo revision path blob first last source_sha256 named_entity H1_overlapping status primary method local_consumers additional_consumers name_search_rule limitation',out)
    print(len(out),len(missing),sum(1 for z in out if z[-1]))
if __name__=='__main__':run()
