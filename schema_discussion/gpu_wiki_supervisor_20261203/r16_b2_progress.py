from r16_b2_core import *
BASE={'r16_b2_scope_members.tsv.gz','r16_b2_collective_members.tsv.gz','r16_b2_native_test_members.tsv.gz'}
def tables():
    files=sorted(D.glob('r16_b2_*members.tsv.gz'));return [p.name for p in files if p.name not in ('r16_b2_all_members.tsv.gz','r16_b2_unresolved_members.tsv.gz')]
def settled():
    out={}
    for name in tables():
        for r in records(name):
            i=int(r['member'])
            if i not in out or out[i][0]!=READ and r['status']==READ:out[i]=r['status'],r['primary'],r.get('reason'),name
    return out
def run():
    c=sql();covered=settled();cc=Counter();cat=Counter();ext=Counter();path=Counter();base=Counter()
    for r in c.execute('select i,repo,path,kind,topic from corpus'):
        if r['i'] in covered:base[covered[r['i']][3]]+=1;continue
        cl='CCCL' if r['repo'].endswith('/cccl') else 'CUTLASS';p=r['path'];cc[cl]+=1;cat[r['kind']]+=1;path['/'.join(p.split('/')[:4])]+=1;ext[Path(p).suffix]+=1
    print('settled',sum(base.values()),base,'open',cc,cat.most_common(21),'paths',path.most_common(15),'ext',ext.most_common(10))
if __name__=='__main__':run()
