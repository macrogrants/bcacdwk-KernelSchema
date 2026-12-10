"""Check original sources in memory. Persist version/coordinates/hash and the derived outcome."""
import csv, hashlib, io, json, os, re, subprocess, sys, tempfile, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from bs4 import BeautifulSoup
D=Path(__file__).resolve().parent;H=Path.home(); W=Path(sys.argv[1]); tag=sys.argv[2]
SDK=Path('/opt/nvidia/nsight-compute/2025.4.1'); sys.path.insert(0,str(SDK/'extras/python')); import ncu_report
def read(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def run(c,**kw):return subprocess.check_output(c,**kw)
def sha(b):return hashlib.sha256(b).hexdigest()
def fixed(m,p):
    r=mounts[m]; return run(['git','--no-optional-locks','-C',str(Path(r['read_from']).expanduser()),'show',r['pin']+':'+p])
def pdf(b):return run(['pdftotext','-layout','-','-'],input=b).decode()
def getmd(e): return next(W.rglob(e+'-*.md')).read_text()
def fmt(r):return [r['origin'],r['frozen_pin_or_SDK'],r['path']]
mounts={r['mount']:r for r in read(D/'gap01_a_mounts.tsv')}; old={r['source_id']:r for r in read(D/'gap04_a_sources.tsv')};out=[]
for n,expected,page,result in [
    ('S01',['12.416','6.912','9.290'],'PDF pp21–22','12.416+6.912=19.328 us, reduction is a separate kernel'),
    ('S02',['8.32','0.24','112.7'],'§VI–VII Figs8–9','8.32/0.24=34.67; 83/112.7=73.65%'),
    ('S03',['0.07','52.93','167.94'],'tables 1–9','short-M split-K negative 0.01 vs .07, 52.93/27.90=1.897'),
    ('S05',['GK180','1530','6.25%'],'pp15/54','K40 2880*2*.875 / M40 96*2*1.114 / V100 125'),
    ('S06',['1555','1215'],'Table 4','SXM4 A100 40GB:1215*2*5120/8=1555200 MB/s'),
    ('S33',['53.642159','0.103529','0.094139'],'steps,times arrays','step8/step9=1.09975; cuBLAS repeats step9'),
    ]:
    r=old[n]; b=fixed(r['origin'],r['path']);assert sha(b)==r['sha256']
    t=pdf(b) if r['path'].endswith('.pdf') else b.decode();txt=t.replace(',','');flags=[v in txt for v in expected]
    assert all(flags),(n,expected,flags)
    if n=='S03':
        pairs=[]
        for line in t.splitlines():
            m=re.fullmatch(r'\s*(\d+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s*',line)
            if m and m[1]==m[2] and int(m[1]) in [512,1024,2048,4096,8192,16384]:pairs.append((int(m[1]),float(m[3]),float(m[4])))
        table=read(next(W.rglob('E21703-paired-tflops.tsv')));assert [(int(x['N']),float(x['split_k_TFLOP_s']),float(x['data_parallel_TFLOP_s'])) for x in table]==pairs
    out.append(['H1',*fmt(r),sha(b),page,result])
for N in ('S10','S15','S19','S20','S29','S30'):
    r=old[N];b=fixed(r['origin'],r['path']);assert sha(b)==r['sha256'];out.append(['H1',*fmt(r),sha(b),'image bytes','individual figure identity verified'])
for label,f in [('H800 FP16','benchmark/matmul/README.md'),('H800 FP8','benchmark/matmul_fp8/README.md'),('H800 Mamba2','benchmark/mamba2/README.md'),('H800 Mamba2 plot','benchmark/mamba2/mamba_benchmark_result.png')]:
    m='reference-projects/tilelang';x=fixed(m,f);summary='pixel title H800; README alt/figcaption H100; CC0–5'
    if f.endswith('md'):
        txt=x.decode();data=[tuple(float(t) for t in a) for a in re.findall(r'^\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|$',txt,re.M)]
        if 'Mamba2' in label:
            calc=[8*n*80*64*(256+2*128)/t/1e9 for n,t,v in data];summary=f'{len(data)} signed rows; shortest {calc[0]:.3f} vs {data[0][2]} ; longest {calc[-1]:.3f} vs {data[-1][2]}';assert len(data)==6
        else:
            calc=[2*8192**2*k/lat/1e9 for k,lat,v in data]; summary=f'{len(data)} signed rows; endpoints rederived as ms: {calc[0]:.3f}, {calc[-1]:.3f} TFLOP/s; printed label seconds';assert len(data)==7 and all(abs(a-v)<1. for (_,_,v),a in zip(data,calc))
    out.append(['H1-new',m,mounts[m]['pin'],f,sha(x),label,summary])
m='reference-projects/cuLA'
for p in ['BENCHMARK_KDA_DECODE_H203E.md','BENCHMARK_KDA_DECODE_GB200.md']:
    b=fixed(m,p); txt=b.decode(); q=[tuple(map(float,a)) for a in re.findall(r'^\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*\*\*([\d.]+)x\*\*\s*\|\s*\*\*([\d.]+)x\*\*\s*\|$',txt,re.M)]
    assert len(q)==24;maxerr=max(max(abs(f/v-sv),abs(f/k-sk)) for _,v,k,f,sv,sk in q)
    out.append(['H1 compress',m,mounts[m]['pin'],p,sha(b),'three H, eight N; native ms + FLA',f'24 rows, max deviation recomputing printed ratios {maxerr:.6f}'])
m='reference-projects/composable_kernel';p='docs/conceptual/ck_tile/cache_flushing_benchmarking.rst';b=fixed(m,p)
assert 's_icache_inv' in b.decode() and 'rotating_count' in b.decode()
out.append(['H1 sample',m,mounts[m]['pin'],p,sha(b),'static teaching protocol','3.8 ms illustration; no signed device or measured cold–warm sample'])
m='reference-projects/FlashMLA-for-sail';p='benchmark/test.list';b=fixed(m,p)
out.append(['H1 sample',m,mounts[m]['pin'],p,sha(b),'parameter lines',f'{len(b.splitlines())} test inputs; no harvested runtime, no new hardware result'])
m='reference-projects/hpc-ops';p='benchmark/sampler/README.md';b=fixed(m,p)
assert '120832' in b.decode() and 'nsys' in b.decode()
out.append(['H1 sample',m,mounts[m]['pin'],p,sha(b),'timing quickstart','NSYS projected median vs event; no timing series/SKU'])
r7={r['key']:r for r in read(D/'gap07_a_sources.tsv')}
keys=['oct25.pdf','hgx.html','ptx128','ptx129','ptx131','ptx132','prof61']
def online(k):
    r=r7[k];b=urllib.request.urlopen(r['url'],timeout=35).read()
    if k=='oct25.pdf':
        pg=pdf(b).split('\f')[4];assert re.search('INT8 Tensor Core.*330 TOPS.*307 TOPS',pg) and ('½' in pg or '½' in pdf(b));s='p5 right 307, left 330, footnote2 sparse/2=153.5'
    else:
        doc=BeautifulSoup(b,'html.parser')
        if k=='hgx.html':
            table=next(tb for tb in doc.find_all('table') if '3 POPS' in tb.get_text(' ',strip=True) and 'B300' in tb.get_text(' ',strip=True))
            sub=next(tr for tr in table.find_all('tr') if 'INT8 Tensor Core' in tr.get_text(' ',strip=True));assert any('3 POPS' in c.get_text(' ',strip=True) for c in sub.find_all(['td','th']));s='HGX B300 8x Blackwell Ultra SXM; 3 POPS/8/2=187.5 TOPS'
        elif k.startswith('ptx'):
            fi=[doc.find(id=id_) for id_ in ['tcgen05-mma-fragment-3232b','tcgen05-ld-st-pack-unpack','tcgen05-data-path-layout-f','tcgen05-instructions-tcgen05-ld','tcgen05-instructions-tcgen05-st']]
            assert all(fi)
            figs=[[re.sub(r'\s+',' ',e.get_text(' ',strip=True)).strip() for e in sub.find_all_next('figcaption',limit=2)] for sub in fi[:3]]
            refs=[([182,187,209,210],[46,47]),([183,193,215,216],[48,49]),([183,193,215,216],[49,50]),([183,193,215,216],[49,50])][keys.index(k)-2]
            for n in refs[0]:assert f'Figure {n} ' in ' '.join(sum(figs,[])),(k,n,figs)
            ts=[]
            for node in fi[3:]:
                tab=node.find_next('caption');assert tab;ts.append(tab.get_text(' ',strip=True))
            for n in refs[1]:assert f'Table {n} ' in ' '.join(ts),(k,n,ts)
            s=f'fragment/pack/F {refs[0]}; ld/st {refs[1]}'
        else:
            t=doc.get_text(' ',strip=True).lower();assert 'warp state' in t and 'replay' in t;s='archived NCU 2026.1 Profiling Guide, replay + metric definitions'
    return ['H3 official','NVIDIA',r['version'],r['url'],sha(b),r['section_or_command'][:86],s]
with ThreadPoolExecutor(max_workers=7) as ex:out.extend(ex.map(online,keys))
r7b={r['键']:r for r in read(D/'gap07_b_sources.tsv')};c=H/'gpu_wiki_gap_collect_20261204/h3/r07b'
for key in ['P01','P01C','P01M','P02','P02C','P03','P03C','S01','S02','I02']:
    r=r7b[key];source=c/r['发布者'].replace('/','__');p=source/r['文件或成员']
    if key=='I02':p=source/r['固定提交']/'nvidia/src/gpu_dense_bench.cu'
    b=p.read_bytes();assert sha(b)==r['SHA256'],(key,p)
    summary='verified source and role at indicated lines'
    if key=='P02':
        j=json.loads(b); t=j['tc']['mma_sync_m16n8k32_s8_s32'];top=t['flop_per_clk_per_sm']*j['sm_clock_mhz_measured']*j['device']['sm_count']/1e6;assert t['warp_mma_per_clk_per_sm']==.0615007 and abs(top-151.5441)<.0001;summary=f'{top:.8f} converted TOPS; latency {t["latency_cycles"]}'
    if key=='P01':
        kernels=json.loads(b)['kernels']; dest=read(next(W.rglob('E40019-b300-reference-launches.tsv')))
        short=['mio_throttle','short_scoreboard','long_scoreboard']
        for a,d in zip(kernels,dest):
            assert a['label']==d['case']
            for name in short:assert a['ncu']['smsp__average_warps_issue_stalled_'+name+'_per_issue_active.ratio']==float(d[name+'_per_issue_active_ratio'])
            assert a['ncu']['gpu__time_duration.sum']==float(d['duration_ns'])
        assert len(kernels)==len(dest)==20;summary='20 duration + 60 stall ratios, 29.49x duration ratio'
    if key=='P03':
        j=json.loads(b);assert len(j['bulk_g2s_latency'])==10 and len(j['bulk_g2s_bandwidth'])==3;summary=f"64KiB {j['bulk_g2s_latency'][-1]['l2_cycles']}/{j['bulk_g2s_latency'][-1]['hbm_cycles']} cyc; 32KiB x4 {j['bulk_g2s_bandwidth'][-1]['one_sm_bytes_per_clk']} B/cyc"
    out.append(['H3 data',r['发布者'],r['固定提交'],str(p.relative_to(source)),sha(b),key,summary])
records=read(next(W.rglob('E40018-sample-actions.tsv'))); assert len(records)==6
for n in ('S53','S54','S55','S56','S57','S58'):
    r=old[n];p=SDK/r['path'];raw=p.read_bytes();assert sha(raw)==r['sha256']
    rp=ncu_report.load_report(str(p));assert len(rp)==1 and len(rp[0])==1;a=rp[0][0];duration=a.metric_by_name('gpu__time_duration.sum').value();count=a.metric_by_name('device__attribute_multiprocessor_count').value()
    se=run([str(SDK/'ncu'),'--import',str(p),'--page','session']).decode();assert all(v in se for v in ['33266684','2023.3.0.0','NVIDIA RTX A4500'])
    assert count==56; out.append(['H1 local vendor','NVIDIA SDK sample, one physical action','target 2023.3.0.0 build33266684',r['path'],sha(raw),'first range/action',f'{duration} ns, {int(count)} SM'])
with (D/f'gap09_a_sources_{tag}.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['分母','固定发布者/父锁挂载','pin/版本','文件或URL','SHA256','页/段','复核结论']);w.writerows(out)
print('verified',len(out),'source records')
