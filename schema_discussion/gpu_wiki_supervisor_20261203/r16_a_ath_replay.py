"""Replay the authorized questions; preserve the status of every named response."""
import shlex,csv,hashlib,json
from r15_a_ath import ask,H
from r16_a_measurements import rows,out,D
def main():
    import subprocess
    from pathlib import Path
    checkout=Path.home()/'athanor'
    assert subprocess.check_output(['git','-C',checkout,'rev-parse','HEAD'],text=True).strip()==H
    v,fp=ask('verify','--group','anchors')
    original=json.loads((D/'r15_a_ath_verify.json').read_text());exp=original['response'] if 'response' in original else next(x for x in original.values() if isinstance(x,dict) and 'n_pass' in x)
    assert v==exp and v['n_pass']==v['n_checks']==3
    (D/'r16_a_ath_verify.json').write_text(json.dumps({'version':H,'argv':['verify','--group','anchors'],'stdout_sha256':fp,'actual':v},ensure_ascii=False,indent=2)+'\n')
    uu={r['uid']:r for r in rows('r15_a_ath_union.tsv.gz')}
    hits={};res=[]
    for z in rows('r15_a_ath_hits.tsv'):hits.setdefault(z['q'],[]).append(z)
    for r in rows('r15_a_ath_queries.tsv'):
        v,dig=ask(*shlex.split(r['params']));assert dig==r['sha256'] and len(v['results'])==int(r['returned'])
        prev=hits[r['q']]
        assert [h['id'] for h in v['results']]==[h['uid'] for h in prev]
        for h in prev:
            u=uu[h['uid']];res.append((r['q'],r['question'],r['params'],dig,h['rank'],u['uid'],u['A_route'] or u['B_route'] or u['reason_if_no_body']))
    out('r16_a_ath_question_routes.tsv.gz','query question verb stdout_sha256 rank uid primary_or_reason',res)
    print('replayed',len(hits),'questions',len(res),'positions;',len(uu),'UID')
if __name__=='__main__':main()
