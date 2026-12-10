"""Recover IDs that R4/R5 actually exposed in earlier navigational responses."""
from r06_a_discover import *
import shlex
from collections import Counter
def atom(s):
    return isinstance(s,str) and re.fullmatch(r'(?:pr|[inqcfpmsdt]):[^\s]+',s) is not None
def getids(obj,field='',linked=False):
    if isinstance(obj,dict):
        linked=linked or bool(obj.get('linked_as'))
        for k,v in obj.items():
            if k in ('claim','claim_head','source_text','source_record','provenance','read_as','query','repro','did_you_mean'):continue
            yield from getids(v,k,linked or k in ('counter_evidence','read_with','overturns','key_constraints','pending_review','discussed_in'))
    elif isinstance(obj,list):
        for v in obj:yield from getids(v,field,linked)
    elif atom(obj) and field in ('atom','id','atom_id','other_matches','atoms_cited','variants_blocked','variants_measured','variants_correctness_only','variants_pending_review','counter_evidence','overturns','read_with','keys','key','pending_id','pinned_atoms'):
        yield obj,linked,field

def main():
    cmds={}
    for glob in ('r04*queries.tsv','r05_a_partial_queries.tsv'):
        for file in sorted(D.glob(glob)):
            for r in read(file.stem):
                if 'argv' in r:a=tuple(json.loads(r['argv']))
                elif 'query' in r:
                    try:a=tuple(shlex.split(r['query']))
                    except ValueError:continue
                else:continue
                if not a or a[0] not in ('search','page','topic','recipe','derive','technique','dead','instr','get'):continue
                if a[0]=='get' and not ('other_matches' in r.get('keys','') or 'other_matches' in r.get('response_fields','')):continue
                if '--root' in a:continue
                cmds.setdefault(a,file.name)
    outrows=[];keys=defaultdict(set);native=defaultdict(set);summ=Counter()
    for (a,src),res in zip(cmds.items(),batch(q,list(cmds))):
        ids=list(getids(res));ret=sorted({k for k,_,_ in ids})
        topic=a[a.index('--topic')+1] if '--topic' in a else a[1] if a[0]=='topic' and len(a)>1 else ''
        if a[0]=='search' and topic:
            for h in res.get('results',[]):
                if not h.get('linked_as') and h.get('id'):native[h['id']].add(topic)
        if a[0]=='topic':
            for h in res.get('atoms',[]):native[h['id']].add(topic)
        for k in ret:keys[k].add(js(a))
        summ[a[0]]+=1
        outrows.append([js(a),src,len(ret),js(ret),js({k:res[k] for k in ('count','total_matches','other_match_count','showing','omitted_for_cap','truncated','_truncated') if k in res}),hashlib.sha256(js(res).encode()).hexdigest()])
    out('replay','argv R4_log unique_IDs returned_keys limits canonical_sha256',outrows)
    out('historical_keys','atom first_replay native_topics number_of_distinct_requests',[[k,sorted(v)[0],js(sorted(native[k])),len(v)] for k,v in sorted(keys.items())])
    print(summ,len(keys))
if __name__=='__main__':main()
