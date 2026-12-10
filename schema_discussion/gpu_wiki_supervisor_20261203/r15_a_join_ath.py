"""Verify numbered B receipts through public verbs before their editorial facts enter A's publication."""
from collections import defaultdict
from pathlib import Path
import hashlib,json,re,shlex,subprocess
from r15_a_ath import ask,H,short
from r15_a_common import D,out,tab

def batch(name):
    return int(re.search(r'delta(\d*)\.tsv$',name)[1] or 1)
def verify_peer():
    assert subprocess.check_output(['git','-C',Path.home()/'athanor','rev-parse','HEAD'],text=True).strip()==H
    old=set(x['uid'] for x in tab('r14_a_ath_union.tsv.gz'));selfrows={x['uid']:x for x in tab('r15_a_ath_new.tsv')};before=old|set(selfrows)
    all_named=set(before);peer={};new={};queries=[];hits=[];stages=[]
    for p in sorted(D.glob('r15_b_ath_delta*.tsv'),key=lambda p:batch(p.name)):
        n=batch(p.name);digits='' if n==1 else str(n); additions=tab(p.name); selected={x['uid']:x for x in additions}
        assert len(selected)==len(additions),p
        qs=tab('r15_b_ath_queries'+digits+'.tsv');verified=set();start=len(all_named)
        for i,row in enumerate(qs,1):
            args=shlex.split(row['verb']);assert args[0]=='search' and '--kind' in args and '--topic' in args
            ret,sig=ask(*args);assert sig==row['hash'] and len(ret['results'])==int(row['returned'])
            names={h['id'] for h in ret['results']};assert names <= (old|set(selfrows)|set(peer)|set(selected)),(p.name,'actual search has additional IDs',names-all_named-set(selected))
            qnew=[]
            for rank,h in enumerate(ret['results'],1):
                k=h['id'];hits.append((n,i,rank,k,h.get('claim_excerpt',False),short(h.get('claim_window',[])),h.get('sibling_atoms_folded',0)))
                rec=selected.get(k)
                if not rec or rec['exact_search']!=row['verb']:continue
                assert k not in verified and (not rec.get('position') or rank==int(rec['position'])) and (not rec.get('search_sha256') or sig==rec['search_sha256'])
                verified.add(k)
                z,sha=ask('get',k);assert z.get('found') and z['id']==k and sha==rec['get_sha256'] and z['citation']==rec['citation']
                claim=z.get('claim','')
                if z.get('claim_file'):claim=Path(z['claim_file']).read_text()
                st=z.get('source_text',{});raw=claim.partition(' || ')[2] or claim
                try:c=json.loads(raw)
                except ValueError:c={}
                if not isinstance(c,dict):c={}
                prov=z.get('provenance','')
                if isinstance(c.get('provenance'),dict):
                    c['provenance']={a:c['provenance'][a] for a in ('stage','gpu','reps','script') if a in c['provenance']}
                rr=dict(uid=k,native_topic=rec['topic'],kind=rec['kind'],confidence=z['confidence'],value=short(z.get('value')),unit=z.get('unit') or '',selected=short(c),provenance=prov,citation=z['citation'],sha256=sha,search_sha256=sig,rank=rank,query=i,peer_batch=n,source_span=st.get('lines',''),source_excerpt=st.get('excerpt',False),source_chars=st.get('chars',''),shown_chars=len(st.get('text','')),claim_chars=len(claim),claim_sha=hashlib.sha256(claim.encode()).hexdigest(),head=H)
                if k not in all_named:new[k]=rr;qnew.append(k);all_named.add(k)
                if k in selfrows:assert selfrows[k]['sha256']==sha
                if k in peer:assert peer[k]['sha256']==sha
                peer[k]=rr
            queries.append((n,i,row.get('question',row.get('reader_question')),row['verb'],len(ret['results']),ret.get('distinct_groups',''),ret.get('omitted_for_cap',0),ret.get('excerpt_chars',''),len(qnew),len(all_named),6219-len(all_named),sig,H))
        assert set(selected)==verified,(set(selected)-verified)
        stages.append((n,len(qs),sum(q[4] for q in queries if q[0]==n),len(selected),len(selected)-(len(all_named)-start),start,len(all_named),6219-len(all_named)))
    assert set(new).isdisjoint(before)
    out('r15_a_ath_peer_rechecks.tsv','batch request question parameters returned distinct_groups omitted excerpt_chars newly_named running_union unnamed sha256 head',queries)
    out('r15_a_ath_peer_hits.tsv','batch request rank uid excerpt window folded',hits)
    out('r15_a_ath_peer_batches.tsv','batch queries returned_positions reported_delta already_named before_union after_union unnamed',stages)
    if peer:
        keys=list(next(iter(peer.values())))
        out('r15_a_ath_peer_verified.tsv',' '.join(keys),([r[k] for k in keys] for r in peer.values()))
    return new,peer
