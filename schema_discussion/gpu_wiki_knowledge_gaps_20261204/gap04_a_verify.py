"""R04A 离线验收。读取固定对象、SDK 报告与工作树，不修改 Wiki 或其他轮次的凭据。"""
from pathlib import Path
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import ast
import csv
import hashlib
import json
import re
import struct
import subprocess
import sys

D = Path(__file__).resolve().parent
W = D.parents[1] / 'gpu_wiki'
C = Path.home() / 'gpu_wiki_gap_collect_20261204'
SDK = Path('/opt/nvidia/nsight-compute/2025.4.1')
sys.path.insert(0, '/tmp/gpu-wiki-r06-cmarkgfm')
sys.path.insert(0, str(SDK / 'extras/python'))
import cmarkgfm
import ncu_report
from cmarkgfm.cmark import Options

def read(p):
    with p.open() as f:
        return list(csv.reader(f, delimiter='\t'))

def sha(content):
    return hashlib.sha256(content).hexdigest()

def fixed(repo, name):
    r = mounts[repo]
    return subprocess.check_output(['git','--no-optional-locks','-C',str(Path(r['read_from']).expanduser()),'show',r['pin']+':'+name])

def raw_pixels(path):
    w,h = struct.unpack('>II',path.read_bytes()[16:24])
    raw = subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(path),'-f','rawvideo','-pix_fmt','rgb24','pipe:1'])
    assert len(raw)==w*h*3
    return w,raw

class Rendered(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.ids = []
        self.links = []
        self.tables = 0
        self.feed(cmarkgfm.github_flavored_markdown_to_html(source, options=Options.CMARK_OPT_UNSAFE))
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs: self.ids.append(attrs['id'])
        if 'href' in attrs: self.links.append(attrs['href'])
        if tag=='table': self.tables+=1

mounts = {r['mount']:r for r in csv.DictReader((D/'gap01_a_mounts.tsv').open(),delimiter='\t')}
ep = {p.name.split('-')[0]:p for p in W.rglob('E*.md')}
works = [r for r in read(D/'gap03_a_actions.tsv')[1:] if r[1]=='R04A']
assert len(works)==16
cross=ep['E21701'].parent
layouts=read(cross/'E21701-layout-ratios.tsv')[1:]
releases=read(cross/'E21701-release-baselines.tsv')[1:]
windows=read(cross/'E21702-attention-windows.tsv')[1:]
papers=read(cross/'E21702-report-conditions.tsv')[1:]
w4=read(cross/'E21703-paired-tflops.tsv')[1:]
assert Counter(r[0] for r in layouts)=={'3.0':80,'2.8':80,'2.2':72}
assert len(layouts)==len({tuple(r[:5]) for r in layouts})==232 and sum(not r[7] for r in layouts)==19
assert len(releases)==152 and sum(not r[7] for r in releases)==3
assert Counter(r[2] for r in w4)=={'16':18,'1':18}
assert len(windows)==34 and len(papers)==40
assert sorted(layouts)==sorted(read(D/'gap02_a_gemm_graph.tsv')[1:])
assert releases==read(D/'gap03_a_release_graphs.tsv')[1:]
# Three figures, independent 11 SGEMM NT pixel readings in the archived previews.
plots=[('3.0','gap01_a_cutlass30_preview.png',['A100','A40','H100','L40'],[387,397,408,418],655,116),
       ('2.8','gap01_a_cutlass-2.8-gemm-performance_preview.png',['A100','A2','Titan V','GeForce RTX 2080 Ti'],[149,159,169,179],545,103),
       ('2.2','gap01_a_cutlass-performance-plot_preview.png',['GeForce RTX 2080 Ti','A100','Titan V'],[483,493,504],525,73)]
pixel_results=[]
for ver,file,devices,centers,base,top in plots:
    width,pixels=raw_pixels(C/file)
    for card,x in zip(devices,centers):
        def rgb(y):return pixels[(width*y+x)*3:(width*y+x)*3+3]
        sample=rgb((base+top)//2+8)
        y=next(y for y in range(top-12,base-2) if all(sum(abs(a-b) for a,b in zip(rgb(y+i),sample))<22 for i in range(3)))
        value=100*(base-y)/(base-top)
        expected=int(next(r[7] for r in layouts if r[0]==ver and r[2]==card and r[3].startswith('SGEMM') and r[4]=='NT'))
        assert abs(expected-value)<1.4,(ver,card,value,expected)
        pixel_results.append([ver,card,round(value,1),expected])
# Identical bar coordinates in retitled legacy figures verified on all 15 slots.
bars=[]
for prefix in ('4cbc','3e60'):
    w,raw=raw_pixels(next((C/'gap02_a').glob(prefix+'*.png')))
    heights=[]
    for x0,color in [(117,(76,120,168)),(148,(245,145,39)),(178,(225,87,89))]:
        for i in range(5):
            x=x0+115*i
            heights.append(next(y for y in range(45,390) if sum(abs(a-b) for a,b in zip(raw[(w*y+x)*3:(w*y+x)*3+3],color))<45))
    bars.append(heights)
assert bars[0]==bars[1] and len(bars[0])==15
# Original PDF cells for each N=K and both algorithms on all six tables.
pdf_info={r[3][:8]:r for r in read(D/'gap03_a_new_sources.tsv')[1:]}
raw_pdf={}
for prefix,r in pdf_info.items():
    raw_pdf[prefix]=fixed(r[0],r[2]);assert sha(raw_pdf[prefix])==r[4]
pdf_text=subprocess.check_output(['pdftotext','-layout','-','-'],input=raw_pdf['9786bfe9']).decode()
source=re.findall(r'(?m)^\s*(512|1024|2048|4096|8192|16384)\s+\1\s+([\d.]+)\s+([\d.]+)\s*$',pdf_text)
assert [(r[3],r[5],r[6]) for r in w4]==source and len(source)==36
assert len({tuple(r[:5]) for r in w4})==36
# Same inputs and output units as the original graph script, without running its code.
mod='gpu-wiki/3rdparty/modern-gpu-programming-for-mlsys'
tree=ast.parse(fixed(mod,'img/scripts/gen_gemm_perf.py'))
times=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='times' for t in n.targets))
assert times==[53.642159,0.493814,0.226613,0.103529,0.094139,0.094139]
assert all(str(t) in ep['E21008'].read_text() for t in times)
# The independent L20 timing table and the program that defines its denominator.
leet='reference-projects/LeetCUDA'
prefix='kernels/openai-triton/merge-attn-states/'
source=fixed(leet,prefix+'README.md').decode()
mrows=[line.strip('|').split('|') for line in source.splitlines() if line.startswith('| ') and '| NVIDIA L20 |' in line]
assert len(mrows)==30
for r in mrows:
    t,c,ratio=[float(v.strip().replace('ms','').replace('x','')) for v in r[-3:]]
    assert abs(t/c-ratio)<0.002
impl=fixed(leet,prefix+'test_merge_attn_states.py').decode()
assert all(key in impl for key in ['warmup_times = 2','repeat_times = 20','start.elapsed_time(end)','avg_time_triton_kernel / avg_time_cuda_kernel'])
# Import six physical report files through the installed SDK, independently of R02.
samples=read(D/'gap02_b_sdk_samples.tsv')
observed={}
for r in samples[1:]:
    f=SDK/'extras/samples'/r[0]
    assert sha(f.read_bytes())==r[1]
    report=ncu_report.load_report(str(f));assert len(report)==1 and len(report[0])==1
    act=report[0][0]
    for key,expected in zip(samples[0][3:],r[3:]):
        assert act.metric_by_name(key).value()==float(expected)
    for key,n in [('l2_cache_size',5242880),('global_memory_bus_width',320),('max_shared_memory_per_block_optin',101376),('multiprocessor_count',56)]:
        assert act.metric_by_name('device__attribute_'+key).value()==n
    session=subprocess.check_output([str(SDK/'ncu'),'--import',str(f),'--page','session'],text=True)
    assert all(x in session for x in ['33266684','2023.3.0.0','20937506816','NVIDIA RTX A4500'])
    observed[r[0]]=r[8]
# Render all Markdown so cross-file explicit fragment checks use the renderer output.
rendered={p:Rendered(p.read_text()) for p in W.rglob('*.md')}
files={W/r[3].split('#')[0] for r in works}|{ep[f'E{n}'] for n in [10001,10002,10003,10004,10005,10006,10007,10008,10009,10010,10014]}
files.update(W/f for f in ['README.md','hardware/README.md','hardware/nvidia/README.md','microbench/README.md','microbench/nvidia/README.md','microbench/nvidia/cross-card/README.md','microbench/nvidia/b200/README.md'])
internal=[]; external=[]
for f in sorted(files):
    dom=rendered[f];assert len(dom.ids)==len(set(dom.ids)),f
    for href in dom.links:
        u=urlsplit(href)
        if u.scheme:
            external.append(href);continue
        target=(f.parent/unquote(u.path)).resolve() if u.path else f
        assert target.is_relative_to(W) and target.is_file(),(f,href)
        if u.fragment:assert u.fragment in rendered[target].ids,(f,href)
        internal.append([str(f.relative_to(W)),str(target.relative_to(W)),u.fragment])
for r in works:
    name,anchor=r[3].split('#')
    assert anchor in rendered[W/name].ids
for n in range(10022,10031):assert ep[f'E{n}'].name in (W/'hardware/nvidia/README.md').read_text()
assert set(p.name for p in cross.glob('*.tsv'))<={q[1].rsplit('/',1)[-1] for q in internal if q[0].endswith('cross-card/README.md')}
result={'work_orders':len(works),'reviewed_md':len(files),'rendered_local_links':len(internal),'existing_external_references':len(external),'required_fragments':16,'figure_counts':[len(layouts),len(releases),len(windows),len(papers)],'sgemm_nt_pixel_percent_and_published':pixel_results,'retitled_figures_15_pixel_tops':bars[0],'W4A16_exact_PDF_rows':len(w4),'fixed_pdf_digests':len(raw_pdf),'L20_merge_source_rows':len(mrows),'B200_original_ms':times,'SDK_six_action_duration_ns':observed}
print(json.dumps(result,ensure_ascii=False,indent=2))
