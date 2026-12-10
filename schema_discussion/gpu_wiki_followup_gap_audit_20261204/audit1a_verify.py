"""Read only the pinned sources. The CUTLASS check compiles in a temporary directory."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
from bs4 import BeautifulSoup

directory = Path(__file__).resolve().parent
shy = directory.parents[2]
aka = shy / 'atrex-kernel-agent'
aka_pin = 'e09aea9a1c888171d188559398e9d9ebe5b9eadf'
hggc = shy/'gpu_wiki_collect_20261203/h1/aka'/aka_pin/'reference-projects/hggc-samples'
cutlass = aka/'reference-projects/cutlass'
cycles = shy/'gpu_wiki_collect_20261203/h3/CycleScope-project/CycleScope/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/configs/mechanism_tree/blackwell'
ath = shy/'athanor'
papers = shy/'gpu_wiki_collect_20261203/h1/arxiv'
def cmd(*args):
    return subprocess.check_output(args)
def git(repo,*args):
    return cmd('git','-C',repo,*args)
def digest(data):
    return hashlib.sha256(data).hexdigest()
def extracted(paper, table):
    file = papers/paper/(paper+'.html')
    element = BeautifulSoup(file.read_bytes(),'html.parser').find(id=table)
    return [[(' '.join(cell.stripped_strings)) for cell in tr.find_all(['td','th'])] for tr in element.find_all('tr')]

parents = {name:git(aka,'rev-parse',aka_pin+':'+name).decode().strip() for name in
           ['reference-projects/hggc-samples','reference-projects/actlize','reference-projects/cutlass','gpu-wiki/3rdparty/KernelWiki']}
assert parents['reference-projects/hggc-samples']=='ff1a055950ba70c308bf27357acf9bd4f7b61719'
assert parents['reference-projects/actlize']=='129651181ed29ec3d3e61df786f610926b739a9b'
assert parents['reference-projects/cutlass']=='e8ecfad75b44d1ad56264f5001d877e9e47fe080'
assert parents['gpu-wiki/3rdparty/KernelWiki']=='2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1'
print('AKA parents',parents)
for path in ['Samples/5_Performance/aiu_throughput/README.md','Samples/5_Performance/aiu_throughput/aiu_throughput.hg','Samples/5_Performance/smem_bank_conflict/smem_bank_conflict.hg']:
    data=git(hggc,'show',parents['reference-projects/hggc-samples']+':'+path)
    print('HGGC fixed blob SHA256',path,digest(data))
print('PPU001 interior case',{'rows':64,'warp':64//16,'threads':64//16*32,'single_payload_bytes':64*64*2,'bank_probe_bytes':256*256*4})
res=json.loads(cmd('bash',ath/'b300kb/tools/query.sh','get','q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Eglobal_curve_gatomics_per_s_by_contention'))
assert res['value']==dict(C1=912,C2=853,C4=735,C8=601,C16=574,C32=517,C64=461,C128=256,C256=140,C512=69,C1024=35,C4096=14,Call=1.48)
print('ATH',git(ath,'rev-parse','HEAD').decode().strip(),res['citation'],res['confidence'],res['value'])
models=json.loads((cycles/'leaves/synchronization.cta.release.json').read_bytes())
fields=models['synchronization.cta.release.root']['fields']
assert [(k,fields[k]['model']['value']) for k in ('service_interval_cycles','defer_stop_distance_cycles')]==[('service_interval_cycles',2),('defer_stop_distance_cycles',5)]
assert fields['cycles']['model']['points']==[[1,14],[4,14],[8,14],[16,14],[32,14]]
desc=json.loads((cycles/'sources.json').read_bytes())['cta_barrier_release.b300.v1']['description']
for evidence in ['53.20/59.19/67.18/84.19/118.25','3.99 wait + 8.99 barrier + 1.00 selected','6.81 barrier','16.31 barrier + 3.02 not_selected','13.06','ceil(server_start + 14.0)']:
    assert evidence in desc
print('CycleScope 5 knots and direct median/counter components verified; no GPU rerun')
tab=extracted('2507.10789v2','S7.T7')
assert [row[-2:] for row in tab[1:]]==[['0.887','0.233'],['0.554','0.191'],['0.674','0.192'],['0.759','0.217'],['0.239','0.134']]
print('Table VII raw numeric pairs', [r[-2:] for r in tab[1:]],'8192 cube using 4.710ms TFLOP/s',2*8192**3/(4.710e-3*1e12))
tab=extracted('2512.02189v3','S7.T14')
assert [r[-1] for r in tab[1:]]==['39.32','201.44','71.93']
print('Table XIV matrix, sparsity, GFLOPS, estimate and ms',tab[1:])
inc=['include/cutlass/epilogue/collective/builders/sm90_common.inl','include/cutlass/epilogue/collective/builders/sm90_builder.inl','include/cutlass/detail/layout.hpp']
for item in inc:
    assert (cutlass/item).read_bytes()==git(cutlass,'show',parents['reference-projects/cutlass']+':'+item)
with tempfile.TemporaryDirectory(prefix='audit-sm90-') as loc:
    build=cmd('/usr/local/cuda/bin/nvcc','-std=c++17','-arch=sm_90a','-I',cutlass/'include','-c',directory/'audit1a_sm90.cu','-o',Path(loc)/'typed.o')
print('NVCC static assertions passed: Auto == NoSmem, f16 Align 8/8 true, 8/4 false, void C + f16 D8 true (no device run)')
