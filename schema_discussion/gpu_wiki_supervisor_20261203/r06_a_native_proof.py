"""Check ambiguous native membership of already published IDs, using their actual paths."""
from r06_a_classify import *
from urllib.parse import unquote
def main():
    seen,nt=gather()
    try: data=read('r06_a_native_keys')
    except FileNotFoundError:data=[]
    existing={r['atom']:set(json.loads(r['native_topics'])) for r in data};incl={r['atom']:r['example_argv'] for r in data}
    for k,v in existing.items():nt[k].update(v);seen.add(k)
    try: logs={r['argv']:list(r.values())for r in read('r06_a_native_queries')}
    except FileNotFoundError:logs={}
    atoms=[k for k in sorted(seen) if not nt[k] and k.startswith(('n:','q:'))]
    # Closed native topics cannot contain additional atoms. The remaining native topics are
    # tested only for attribution of the named ID. Request top one, no sweep of result windows.
    for topic in ('compute','sync','chip','formats'):
        todo={}
        for k in atoms:
            if nt[k] or k.startswith('n:') and topic in ('formats','chip'):continue
            term=unquote(k.split('/',1)[1] if k.startswith('q:') else k[2:])
            a=('search',term,'--kind','component' if k.startswith('n:') else 'quantity','--topic',topic,'--limit','1')
            if js(a) not in logs:todo[a]=k
        for (a,k),d in zip(todo.items(),batch(q,list(todo))):
            ids=[i['id'] for i in d.get('results',[]) if not i.get('linked_as')]
            for kid in ids:
                nt[kid].add(topic);existing.setdefault(kid,set()).add(topic);incl.setdefault(kid,js(a))
            logs[js(a)]=[js(a),k,topic,js(ids),k in ids,d.get('total_matches'),d.get('omitted_for_cap','')]
    out('native_queries','argv named_atom native_topic actual_first_return matched total_matches omitted_for_cap',logs.values())
    out('native_keys','atom native_topics example_argv',[(k,js(sorted(v)),incl[k])for k,v in sorted(existing.items())])
if __name__=='__main__':main()
