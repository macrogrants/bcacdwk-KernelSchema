from r16_b_common import *
from r16_b_release import READ,ROLE,UNK,OPEN,allids
from r15_b_validate import P
import mistune
def main():
    fs=[W/'README.md',*W.glob('programming/**/*.md'),*W.glob('profile/**/*.md')]
    qual=allids();prior={r['path']:r['sha256'] for r in records('r16_b_publication.tsv')};assert len(fs)==len(prior) and all(hashlib.sha256(p.read_bytes()).hexdigest()==prior[str(p.relative_to(W))] for p in fs)
    sample=[];ids={}
    for f in fs:
        p=P();p.feed(mistune.create_markdown(escape=False,plugins=['table'])(f.read_text()));ids[f.relative_to(W).as_posix()]=set(p.ids)
    def check(r):
        for t in r.split('|'):
            t=t.strip();p,sep,a=t.partition('#')
            if not p or not sep:return False
            if a not in ids.get(p,qual.get(p,set())):return False
        return True
    for name,key in [('r15_b_release_ath.tsv','primary'),('r15_b_release_builds.tsv','primary'),('r15_b_release_report_fields.tsv.gz','primary'),('r15_b_release_operators.tsv','primary'),('r16_b_members_delta.tsv.gz','primary'),('r16_b_old_dispositions.tsv.gz','primary'),('r16_b_programming_projection.tsv.gz','primary'),('r16_b_profile_review.tsv','primary')]:
        checked=0
        for r in records(name):
            d=r[key]
            if not d:continue
            assert check(d),(name,d);checked+=1
        sample.append([name,checked,'正式位置与被引用输出的显式锚均存在'])
    h1={r['member']:r for r in records('r16_b_members_delta.tsv.gz')};queue=list(records('r15_b_release_write_queue.tsv'))
    assert len([r for r in queue if r['axis']=='H1'])==145
    for r in queue:
        if r['axis']=='H1':assert h1[r['native_id']]['status']==READ
    old={r['r13_line']:r for r in records('r16_b_old_dispositions.tsv.gz')};prev={r['r13_line'] for r in records('r15_b_release_old_projection.tsv.gz') if r['status']==OPEN}
    assert len(prev)==13 and all(old[i]['status']==READ for i in prev)
    par={(r['history_id'],r['original_field']):r for r in records('r16_b_payload_dispositions.tsv.gz')};oldf=[(r['history_id'],r['field']) for r in records('r15_b_release_payload_fields.tsv.gz') if r['status']==OPEN]
    assert len(oldf)==2 and all(par[i]['status']==READ for i in oldf)
    expected=Counter({k:v for k,v in [('H1',805644),('历史区间',23198),('375记录字段',1658)]})
    for r in records('r16_b_balance.tsv'):assert expected[r['axis']]==int(r['total'])==sum(int(r[k]) for k in ('reader','source_role','scoped','known_writable','undecided'))
    assert not list(records('r16_b_link_issues.tsv'))
    for r in records('r15_b_release_ath.tsv'):
        p,a=r['primary'].split('#');s=(W/p).read_text();assert '`'+r['uid']+'`' in s and a in ids[p]
    sample.extend([['R15 H1 明确可写',145,'逐个 native_id 到正式答案'],['R15 旧段明确可写',13,'逐个 r13_line'],['R15 JSON 字段明确可写',2,'记录号与字段'],['ATH 实名自述',417,'稳定 UID 及其正式事实行能在相同页面原文回查']])
    dump('r16_b_crosschecks.tsv','source_axis checked proof',sample)
if __name__=='__main__':main()
