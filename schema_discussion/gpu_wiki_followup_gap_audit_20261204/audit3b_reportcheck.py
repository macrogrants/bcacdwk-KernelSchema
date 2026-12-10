from pathlib import Path
from collections import Counter
import ast,csv,hashlib,json,math,sys
sys.path.insert(0,'/opt/nvidia/nsight-compute/2025.4.1/extras/python')
import ncu_report as n
root=Path('/tmp/gpu-wiki-followup-r2-02wskdt3/gpu_wiki')
src=Path.home()/'gpu_wiki_collect_20261203/h3/Antoniomv7/gb300-microbench/b6d72b970142dbed778212e25b1e73cb0abf3a38'
leaf=root/'profile/nsight-compute/nvidia-sm103/2025.4.0.0'
rows=list(csv.DictReader((leaf/'E40006-campaign-actions.tsv').open(),delimiter='\t'))
bykey={(r['campaign'],r['report']):r for r in rows}
assert len(bykey)==len(rows)==24
counts=Counter(); seen=set()
sched=['smsp__warps_eligible.avg.per_cycle_active','smsp__issue_active.avg.pct_of_peak_sustained_active']
for p in sorted(src.glob('runs/**/*.ncu-rep')):
    c=n.load_report(str(p))
    assert c.num_ranges()==1 and c.range_by_idx(0).num_actions()==1
    a=c.range_by_idx(0).action_by_idx(0); keys=set(a.metric_names())
    counts['reports']+=1
    for k in sched: counts[k]+=k in keys
    match=(p.parent.parent.name,p.name)
    if match not in bykey:
        counts['G-reports']+=1
        if p.name.startswith(('00_','04_')):
            metadata=json.loads(p.with_suffix('.worker.json').read_text())
            for key in ['first_launch','after_profiled_launch']:
                assert metadata['validation'][key]=='PASS'
            reads,writes,ns=(a.metric_by_name(k).value() for k in ['dram__bytes_read.sum','dram__bytes_write.sum','gpu__time_duration.sum'])
            if p.name.startswith('00_'):assert (reads,writes,ns)==(43549696,67417088,84864)
            print('G',p.name,metadata['validation'],reads,writes,ns,'GB/s',(reads+writes)/ns)
        continue
    r=bykey[match]; seen.add(match)
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'] and a.name()==r['kernel'] and r['range']==r['action']=='0'
    reg=a.metric_by_name('launch__registers_per_thread')
    ids=reg.correlation_ids()
    assert [(ids.value(j),reg.value(j)) for j in range(reg.num_instances())]==ast.literal_eval(r['reg_instance_id_value'])
    for k in list(r)[8:]:
        expected=r[k]
        if expected=='NA':
            assert k not in keys,(r['key'],k,'unexpectedly present')
            counts['absent cells']+=1
            continue
        assert k in keys
        got=a.metric_by_name(k).value()
        assert math.isclose(got,float(expected),rel_tol=2e-12,abs_tol=1e-9),(r['key'],k,got,expected)
        counts['numeric cells']+=1
    if r['key'] in ('C1-copy03','C2-copy03','C3-copy01','C3-umma01','C2-umma00'):
        print(r['key'],p.name,a.name(),r['gpu__time_duration.sum'],r['dram__bytes_read.sum'],r['dram__bytes_write.sum'],r['sm__cycles_elapsed.avg.per_second'])
assert len(seen)==24 and counts['reports']==34
assert all(counts[k]==0 for k in sched)
print('stats',counts)
