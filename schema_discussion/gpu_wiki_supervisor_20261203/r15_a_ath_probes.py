"""Record the preliminary cap choices and the unfiltered verb-interface diagnostic separately."""
import shlex
from r15_a_ath import ask,read,write,H
sets={r['uid'] for r in read('r14_a_ath_union.tsv.gz')}|{r['uid'] for r in read('r15_a_ath_new.tsv')}
rr=[]
for reason,args in [
('先以 10 格检查双精度非连续 warp 问题的正式返回形状，随后同题按 15 取正文', ['search','DFMA predication half warp dependency chain','--topic','compute','--kind','cell','--limit','10']),
('先以 6 行核对 occupancy 的折叠字段；正文查询另取 wave/launch 实际负载', ['search','grid wave boundary occupancy','--topic','sync','--kind','quantity','--limit','6']),
('接口试读 --help；正式 search 将其解释为文本检索，不作测量证据', ['search','--help'])]:
    res,sha=ask(*args);uids=[x['id'] for x in res['results']]
    assert set(uids)<=sets,(set(uids)-sets)
    rr.append(dict(question=reason,parameters=shlex.join(args),returned=len(uids),ids=' | '.join(uids),omitted=res.get('omitted_for_cap',0),sha256=sha,head=H))
write('r15_a_ath_preflight.tsv',rr,' '.join(rr[0]))
