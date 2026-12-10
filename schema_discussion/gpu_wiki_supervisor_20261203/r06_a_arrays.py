"""Classify the visible subset of real arrays by matching unfiltered and topic-filtered group counts."""
from r06_a_classify import *
def main():
    seen,nt=gather(); groups={};todo=[]
    for k in sorted(seen):
        if not k.startswith('q:') or not k.endswith('[0]') or len(nt[k])!=1:continue
        root=k[:-3]; peers=sorted(x for x in seen if re.fullmatch(re.escape(root)+r'\[\d+\]',x))
        if all(nt[p] for p in peers):continue
        t=next(iter(nt[k]));groups[k]=(root,t,peers)
        todo.extend([('get',root+'['),('search',root.split('/',1)[-1],'--kind','quantity','--topic',t,'--limit','20')])
    ans=dict(zip(todo,batch(q,todo)));stat=[];keyrows={}
    for k,(root,t,peers)in groups.items():
        req1=('get',root+'[');req2=('search',root.split('/',1)[-1],'--kind','quantity','--topic',t,'--limit','20')
        a,b=ans[req1],ans[req2];ids=[a.get('id')]+a.get('other_matches',[])
        rep=next((v for v in b.get('results',[]) if v['id']==k and not v.get('linked_as')),{});n=a.get('other_match_count',0)+int(a.get('found',False));m=rep.get('sibling_atoms_folded',0)+bool(rep)
        valid=bool(n and m==n and all(re.fullmatch(re.escape(root)+r'\[\d+\]',x) for x in ids))
        for key in ids:
            if key:keyrows.setdefault(key,[key,[],js(req1)])
        for v in b.get('results',[]):
            if not v.get('linked_as'):
                k2=v['id'];row=keyrows.setdefault(k2,[k2,[],js(req2)])
                if t not in row[1]:row[1].append(t)
        if valid:
            for key in set(peers)|set(ids):
                row=keyrows.setdefault(key,[key,[],js(req1)+' + '+js(req2)])
                if t not in row[1]:row[1].append(t)
        stat.append([root,t,js(req1),js(req2),n,int(m),js(ids),len(peers),valid,'同一已披露数组的原生和主题内折叠计数相等，给实际出现的键标主题。未打印的索引不生成。'])
    out('array_groups','array topic global_query scoped_query global_count topic_group_count visible_keys visible_members_before category_proven reason',stat)
    out('array_keys','atom native_topics example_argv',[(k,js(sorted(r[1])),r[2]) for k,r in sorted(keyrows.items())])
if __name__=='__main__':main()
