from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit,unquote
from html.parser import HTMLParser
from tempfile import TemporaryDirectory
import csv,io,json,os,runpy,subprocess,sys,tarfile
sys.path.insert(0,'/tmp/gpu-wiki-r06-cmarkgfm')
from cmarkgfm import github_flavored_markdown_to_html
from cmarkgfm.cmark import Options

D=Path(__file__).resolve().parent
shell=Path('/tmp/gpu-wiki-followup-r3-final-z52vfr3e/start')
W=shell.parent/'gpu_wiki'
S=W/'microbench/nvidia/b300'
sha=lambda b:sha256(b).hexdigest()
rels=sorted(p.relative_to(W).as_posix() for p in W.rglob('*') if p.is_file())
assert len(rels)==385 and all(not p.is_symlink() and p.name!='.git' for p in W.rglob('*'))
rows=[(r,sha((W/r).read_bytes())) for r in rels]; files=dict(rows)
tsv=('path\tsha256\n'+''.join(f'{r}\t{v}\n' for r,v in rows)).encode();gnu=''.join(f'{v}  {r}\n' for r,v in rows).encode()
assert tsv==(D/'audit3_final_path_sha256.tsv').read_bytes()
assert sha(tsv)=='f4f40cfb580975de960c0520e746f7e12181bcdbeef8eb56f61b5352d5a07a3c'
(D/'audit3a_release_tree.sha256').write_bytes(gnu)
print('385-file TSV',sha(tsv),'GNU',sha(gnu))
arc=D/'audit3_final_wiki.tar.gz';assert sha(arc.read_bytes())=='dd924f5d717558f82578b6f67e8567129e6c93db1f23f2095f0ec0eb36f050d3'
with tarfile.open(arc,'r:gz') as t:
    tarfiles={m.name.removeprefix('gpu_wiki/'):sha(t.extractfile(m).read()) for m in t if m.isfile()}
assert tarfiles==files
iso=subprocess.check_output([shell,"test ! -w /gpu_wiki/README.md && test ! -e /home && ! command -v git && find . -type f | sort | while read -r file; do sha256sum \"${file#./}\"; done"],text=True)
assert iso.encode()==gnu;print('chroot GNU equals host+archive; /home absent, Git absent, root README not writable')
class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.ids=set();self.tables=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='table':self.tables+=1
        if 'id' in a:self.ids.add(a['id'])
        if tag=='a' and 'href' in a:self.links.append(a['href'])
html={}
for rel in rels:
    if rel.endswith('.md'):
        p=Links();p.feed(github_flavored_markdown_to_html((W/rel).read_text(),options=Options.CMARK_OPT_UNSAFE));html[rel]=p
nfrag=local=external=0
for rel,p in html.items():
    for u in p.links:
        u=urlsplit(u)
        if u.scheme or u.netloc:external+=1;continue
        tgt=((W/rel).parent/unquote(u.path)).resolve() if u.path else W/rel
        assert tgt.exists(),(rel,u)
        local+=1
        if u.fragment:
            frag=unquote(u.fragment);assert frag in html[tgt.relative_to(W).as_posix()].ids,(rel,tgt,frag);nfrag+=1
print('all rendered Markdown',len(html),'local links',local,'explicit anchors',nfrag,'external links',external,'tables',sum(v.tables for v in html.values()))
root=html[(S/'README.md').relative_to(W).as_posix()]; target_frags=['global-ld-conditions','warp-sector-coverage','local-and-remote','nvlink-p2p-conditions','moved-bytes-and-time','bulk-tile-windows','dependency-variants','l2-policy-comparisons']
for frag in target_frags:assert any(u.endswith('#'+frag) for u in root.links),frag
sched=html[(S/'scheduling/README.md').relative_to(W).as_posix()];assert any(u.endswith('#participants-and-bytes') for u in sched.links)
assert any('E20036' in u for u in root.links) and any('E20024' in u for u in root.links)
print('8 direct section links plus 2 E-page links and a scheduling anchor rendered')
q=D.parents[2]/'athanor/b300kb/tools/query.sh'
def get(k):
    b=subprocess.check_output(['bash',q,'get',k]);o=json.loads(b);print('source',k,sha(b)[:14]); return o
def cell(k):return json.loads(get('c:'+k)['claim'])
for k,items in [('global_ld/1c19a791',(536870912,.08723,6154.52)),('global_ld/814c76c6',(268435456,.06387,4202.71)),('global_ld/34bb3059',(134217728,.04630,2898.62)),('cp_async/ad2088c8',(310378496,.05072,6119.45)),('cp_async/25652efd',(310378496,.05021,6181.85))]:
    d=cell(k);bs,ms,r=items;log=d['provenance']['clean_raw'];assert d['m2_bw_gbps']==r and f'moved={bs}' in log and f'ms={ms:.5f}' in log;print('B/ms published/rounded recomputed',bs,ms,r,round(bs/(ms*1e6),2))
for k,v in [('dsmem/5e6c0f4f',38.01),('dsmem/a5652521',201.01)]:assert cell(k)['m5_latency_cyc']==v
peer=cell('nvlink_p2p/a7903131');assert peer['D1_pair']=='peerDRAM->SMEM' and (peer['m2_bw_gbps'],peer['provenance']['per_call_ns'])==(30.24,2167.5)
assert 'deprecated: true' in get('q:arch/rates.latency.mbarrier_cyc')['source_text']['text']
assert '混口径别名' in get('q:code/facts._build_b300.mbarrier_latency_cyc')['claim']
for k,term in [('commit_latency_cycles','commit-and-o'),('mbar_arrive_wait_roundtrip_cycles','try_wait.parity')]:
    o=get('q:l2/gpu.gpc.tpc.sm.mbarrier_hw.'+k);assert o['value']==56 and term in o['provenance']
assert get('q:arch/handshake.mbarrier.round_trip_cyc')['value']==487
cover=runpy.run_path(str(W/'examples/memory/warp_addresses.py'))['covered']
assert [cover((offset+4*i*s for i in range(32)),4,32) for offset,s in [(0,1),(0,2),(4,1)]]==[4,8,5]
sh=get('f:warp_reduction/M030');assert all(x in sh['claim'] for x in ('=71','single=53','tree=161 (10 instrs)'))
old=get('q:l2/gpu.gpc.tpc.sm.subpartition.shfl_sync%2Ebfly_dep_chain_latency_cycles');assert old['value']==26 and '2026-07-10' in old['provenance']
values=[]
for k,n in [('cache_control/2a3db2f5',10480.45),('cache_control/c68e5518',11492.44),('global_ld/027b0d8d',18693.28)]:
    d=cell(k);assert d['m2_bw_gbps']==n;values.append(d)
assert values[0]['D4_shape']==values[1]['D4_shape'];assert values[0]['D4_shape']['K_passes']==8 and values[2]['D4_shape']['reuse_K']==32;print('matched L2 ratio',round(10480.45/11492.44,6))
for k,v in [('copy_engine/b424b747','10.080'),('copy_engine/e5b658ab','13.056')]:
    d=cell(k);assert d['D4_shape']['bytes']==4096 and d['provenance']['host_mem']=='pinned' and ('us='+v) in d['provenance']['clean_raw']
print('PASS')
