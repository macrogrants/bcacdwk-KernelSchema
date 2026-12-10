"""Editor-only offline verification of the SDK report adapter against real archives."""
from collections import Counter
import argparse
import contextlib
from io import StringIO
from pathlib import Path
import runpy
import ncu_report

p=argparse.ArgumentParser()
p.add_argument('examples',type=Path)
p.add_argument('study',type=Path)
p.add_argument('sdk_sample',type=Path)
args=p.parse_args()
action=runpy.run_path(str(args.examples / "profiling/ncu_action.py"))
classifier=runpy.run_path(str(args.examples / "profiling/ncu_classifier.py"))
seen_metrics=set()
hist=Counter()
paths=sorted(args.study.rglob('*.ncu-rep'))
for path in paths:
    report=ncu_report.load_report(str(path))
    assert report.num_ranges()==1 and report.range_by_idx(0).num_actions()==1
    a=report.range_by_idx(0).action_by_idx(0)
    relevant=set(a.metric_names()) & set(classifier['METRICS'].values())
    seen_metrics.update(relevant)
    hits=classifier['diagnose']({name:a[name].value() for name in relevant})
    hist[tuple(hits)]+=1
assert hist=={(('A','high'),):6,(('K','medium'),):3,():25} and len(seen_metrics)==5
print("single-kernel reports",len(paths),hist,"inputs",sorted(seen_metrics))

cases=[
    (args.study/'campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep',0x100055df970,('3113.710 GB/s','LDGSTS.E.BYPASS.128','cp.async.cg.shared.global','ldgsts.cu:20','samples unavailable')),
    (args.study/'gemm-profile-hot/00_4096x4096x4096_persistent_2cta.ncu-rep',None,('1307.584 GB/s','samples unavailable')),
    (args.sdk_sample,None,('samples=','abs_pc=','share_of_this_reason='))]
for path,pc,expected in cases:
    buf=StringIO()
    with contextlib.redirect_stdout(buf):
        action['show_report'](path,0,0,pc)
    out=buf.getvalue()
    print(path.name,out,sep='\n')
    assert all(s in out for s in expected),(expected,out)
    if path==args.sdk_sample:
        r=ncu_report.load_report(str(path))
        a=r.range_by_idx(0).action_by_idx(0)
        sample=a[action['STALL']]
        raw=[sample.value(i) for i in range(sample.num_instances())]
        ids=sample.correlation_ids()
        pcs=[ids.value(i) for i in range(ids.num_instances())]
        assert len(raw)==len(pcs)
        total=sum(raw)
        assert f"samples={total}," in out
        print('SDK sample instances',len(raw),'raw sum',total,'positive count',sum(n>0 for n in raw))
