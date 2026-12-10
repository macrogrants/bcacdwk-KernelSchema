"""Verify connector counts, public calculation and protected H100 field presence. Rebuild reading shards by actual question."""
import csv,gzip,hashlib,io,re
from collections import Counter,defaultdict
from pathlib import Path
from r09_b_common import D,rows,dump
from r11_b_reports import fixed_module,import_page,DIR
from r11_b_cross import BF,AS,MX,CY

READ='r11_b_读报告.md'; Q='r11_b_选指标.md'; TO='r11_b_已有工具.md'
where={
'launch':(READ,'launch',MX+'#launch'),
'read':(READ,'read',BF+'#one-launch'),
'window':(TO,'window',BF+'#replay-controls'),
'traffic':(READ,'traffic',BF+'#gemm-hot'),
'hotspots':(READ,'hotspots',AS+'#traffic-window'),
'sol':(Q,'sol',BF+'#metrics'),
'scheduler':(Q,'scheduler',BF+'#scheduler'),
'resources':(Q,'resources',BF+'#occupancy'),
'decision':(Q,'decision',BF+'#classifier'),
'naming':(Q,'kernel-name-decoding',MX+'#kernel-name-decoding'),
'cycles':(Q,'kernel-name-decoding',CY+'#active-cycles'),
'history':(TO,'history','profile/nsight-compute/reading-existing-reports.md#historical-sources'),
'old-amd':(TO,'old-amd','profile/rocprofiler/amd-existing-material.md#dispatch-and-counters'),
'old-h100':(TO,'old-h100','profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md#same-launch'),
'other-h100':(TO,'other-h100','profile/nsight-compute/reading-existing-reports.md#h100-sxm-author-report'),
'old-sm120':(TO,'old-sm120','profile/nsight-compute/reading-existing-reports.md#sm120'),
'old-timeline':(TO,'old-timeline','profile/nsight-systems/reading-existing-timelines.md#timing-window'),
'missing':(READ,'missing-metrics',MX+'#missing-metrics')
}
def ranges(ns):
    runs=[]
    for n in ns:
        if runs and n==runs[-1][-1]+1:runs[-1][1]=n
        else:runs.append([n,n])
    return ','.join(str(a) if a==b else f'{a}-{b}' for a,b in runs)
def audit_tables():
    counts={}; shard=[]
    for name in 'private private_contracts reports pc rules history_records history_sections tools h2 h3'.split():
        tab=next(D.glob('r11_b_'+name+'.tsv*')).name;rr=list(rows(tab));counts[name]=len(rr);buckets=defaultdict(list)
        for i,r in rr:
            key=r.get('main_question');anchor=None
            if name=='private':key='launch' if r['operator']=='mxfp4_gemm' else 'missing'
            if name=='private_contracts':key='missing'
            if name=='reports':
                key='read' if r['family']=='BF16 GEMM' else 'hotspots'
                anchor=(BF+'#tma-byte-calibration' if r['family']=='TMA calibration' else None)
            if name=='pc':key='hotspots'
            if name=='h2':key='naming' if r['atom'].startswith('p:') else 'hotspots';anchor=r['main_anchor']
            if name=='h3':
                anchor=r['proposed_anchor']
                key=('cycles' if CY in anchor else 'missing' if MX in anchor else 'resources' if 'hardware/' in anchor else 'hotspots' if AS in anchor else 'traffic' if any(s in anchor for s in ('gemm-hot','calibration')) else 'read')
            doc,fragment,default=where[key];buckets[(doc,fragment,anchor or default)].append(i)
        assert sum(map(len,buckets.values()))==len(rr)
        for (doc,f,a),ns in buckets.items():
            assert f'id="{f}"' in (D/doc).read_text()
            shard.append([tab,len(ns),ranges(ns),doc+'#'+f,a])
    assert counts==dict(private=200,private_contracts=44,reports=34,pc=66,rules=18,history_records=851,history_sections=666,tools=518,h2=941,h3=773),counts
    dump('r11_b_shards.tsv','ledger records physical_data_lines read_draft primary_page_or_existing_owner',shard)
    return counts,len(shard)
def parser_h100():
    p=Path.home()/'atrex-kernel-agent/reference-projects/cutex/txl_fa_profile.ncu-rep'
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='6f28aa71689562a696090665fa568a660088ee8c894ed5bcaf5f6fab7051a50a'
    sess={x[0]:x[1] for x in csv.reader(io.StringIO(import_page(p,'--page','session','--csv'))) if len(x)==2}
    assert sess['display_name']=='NVIDIA H100 PCIe' and sess['Nsight Compute Target'].startswith('2025.1.1.0')
    h,unit,v=list(csv.reader(io.StringIO(import_page(p,'--page','raw','--csv','--print-units','base','--print-kernel-base','function'))))
    for k,n,u in [('gpu__compute_memory_throughput.avg.pct_of_peak_sustained_elapsed',236,'%'),('gpu__dram_throughput.avg.pct_of_peak_sustained_elapsed',240,'%'),('gpu__time_duration.sum',247,'ns'),('profiler__replayer_passes',466,'pass'),('sm__throughput.avg.pct_of_peak_sustained_elapsed',1262,'%')]:
        assert h[n-1]==k and unit[n-1]==u
    assert not set(['dram__bytes.sum','dram__bytes_read.sum','dram__bytes_write.sum','sm__warps_active.avg.pct_of_peak_sustained_active']).intersection(h)
    funcs=fixed_module('src/aka/evaluation/ncu_profile.py')
    kernels=funcs['kernels']
    pub=(DIR/'gemm-profile-hot/00_4096x4096x4096_persistent_2cta.csv').read_text()
    k,=kernels(pub)
    assert abs(k['traffic']['achieved_dram_gbps']-1307.583710)<1e-6
    limits=funcs['public_result']({'kernel_count':1,'kernels':[k]})
    assert limits['kernels'][0]['metrics_omitted']>0
    test='ID,Process ID,Kernel Name,Metric Name,Metric Unit,Metric Value\n0,8,k,gpu__time_duration.sum,ns,1000\n0,8,k,dram__bytes_read.sum,byte,3000\n0,8,k,dram__bytes_write.sum,byte,0\n'
    assert kernels(test)[0]['traffic']['achieved_dram_gbps']==3
    assert 'achieved_dram_gbps' not in kernels(test.replace('byte,0','byte,NaN'))[0]['traffic']
    assert 'dram_bytes' not in kernels(test.replace('byte,0','byte/s,0'))[0]['traffic']
    assert 'duration_us' not in kernels(test.replace('ns,1000','cycles,1000'))[0]
def main():
    counts,shards=audit_tables();parser_h100()
    for doc in [READ,Q,TO,'r11_b.md']:
        if not (D/doc).is_file():continue
        for url in re.findall(r'\]\(([^)]+)\)',(D/doc).read_text()):
            if not url.startswith(('http:','https:','#')):
                path,_,fragment=url.partition('#');assert (D/path).is_file(),(doc,url)
                if fragment and path.startswith('r11_b') and path.endswith('.md'):
                    assert f'id="{fragment}"' in (D/path).read_text(),(doc,url)
    print(counts,shards,'H100 in-memory fields; public + synthetic generator/parser checks passed')
if __name__=='__main__':main()
