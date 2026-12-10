"""Correlate metric IDs only against the source disassembly of their own action."""
from pathlib import Path
import re,subprocess,csv,sys
from concurrent.futures import ThreadPoolExecutor
sdk=Path('/opt/nvidia/nsight-compute/2025.4.1')
sys.path.append(str(sdk/'extras/python'))
import ncu_report
s=next((Path.home()/'gpu_wiki_collect_20261203/h3/Antoniomv7').rglob('study-20261021T202311Z'))
files=sorted(s.rglob('*.ncu-rep'))
def dump(f):
    txt=subprocess.check_output([str(sdk/'ncu'),'--import',str(f),'--page','source','--print-source','sass'],text=True)
    return set(int(k,16) for k in re.findall(r'^\s*(0x[0-9A-Fa-f]+)\s+(?:@!?\w+\s+)?[A-Z][A-Z0-9_.]*\b',txt,re.M))
with ThreadPoolExecutor(max_workers=3) as pool:
    captures=dict(zip(files,pool.map(dump,files)))
keys=corr=0
for f,static in captures.items():
    a=ncu_report.load_report(str(f)).range_by_idx(0).action_by_idx(0)
    names=a.metric_names();keys+=len(names);ids=set()
    for k in names:
        v=a[k]
        if not v.has_correlation_ids():continue
        corr+=1; corrids=v.correlation_ids()
        ids.update(corrids.as_uint64(i) for i in range(corrids.num_instances()))
    assert static and not (static&ids) and not any('pcsamp' in k for k in names)
    if 'campaign-1' in str(f) and f.name=='00_ldgsts_s2_bif16.ncu-rep':
        rr=a['launch__registers_per_thread'];assert rr.correlation_ids().value(0)==0 and rr.value(0)==32
        assert 'LDGSTS.E.BYPASS.128' in a.sass_by_pc(0x100055df970) and 0x100055df970 in static
        for k in ['gpu__time_duration.sum','dram__bytes_read.sum','dram__bytes_write.sum']:assert not a[k].has_correlation_ids()
        print('LDGSTS actual static absolute PC 0x100055df970; register metric (ID,value)=(0,32); duration,read,write no IDs')
assert (len(files),keys,corr)==(34,9209,2324)
print('34 real actions, 9209 metric/action entries, 2324 have IDs, 0 intersects own static absolute PCs, 0 pcsamp metrics')
