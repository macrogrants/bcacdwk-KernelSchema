import csv,io,json,os,re,statistics,subprocess,tempfile
from pathlib import Path
root=Path('/tmp/gpu-wiki-followup-r2-02wskdt3/gpu_wiki'); ev=Path.home()/'gpu_wiki_collect_20261203/h3'
moral=next((ev/'Antoniomv7/gb300-microbench').glob('b6d72*/runs/study-*'))
# Paired campaign medians and a smaller N/depth shape that wasn't in the questions
for n,d in [(256,256),(64,16)]:
 for method in ['umma_1sm','umma_2sm']:
    medians=[]
    for f in sorted(moral.glob('campaign-*/raw/umma_throughput.csv')):
        take=[r for r in csv.DictReader(f.open()) if r['method']==method and int(r['n'])==n and int(r['depth'])==d]
        assert len(take)==30 and all(r['correctness']=='OK' for r in take)
        medians.append(statistics.median(float(r['cycles_per_umma']) for r in take))
        assert all(abs(int(r['elapsed_cycles'])/(int(r['iterations'])*d)-float(r['cycles_per_umma']))<6e-7 for r in take)
    print(n,d,method,medians,round(statistics.mean(medians),6),'cycles/UMMA')
    if n==256:
        expect={'umma_1sm':129.484203,'umma_2sm':130.547387}
        assert abs(statistics.mean(medians)-expect[method])<1e-6
p=next((ev/'gpu004').rglob('b300.measured.json')); j=json.loads(p.read_text()); series=j['samples_ms']['hbm_latency_ns']
print(p.name,j['captured_at'],'samples:',len(series), min(series),statistics.median(series),max(series))
assert statistics.median(series)==j['hbm_latency_ns']
l=next((ev/'CycleScope-project').rglob('memory.l2.service.json'))
x=json.loads(l.read_text())
assert '320.726562' in l.read_text()
print(l.name,'historical JSON 320.726562',x.keys())
def bank(words):
    banks=[set() for _ in range(32)]
    for w in words:banks[w%32].add(w)
    return sum(bool(b) for b in banks),max(map(len,banks))
for stride in [0,1,2,3,6,16,32,33]:
    active,cycles=bank([i*stride for i in range(32)])
    print('word stride',stride,'used banks',active,'max distinct words/bank',cycles)
d=Path(__file__).parent
with tempfile.TemporaryDirectory(dir=d) as sd:
    scratch=Path(sd); source=root/'examples/instructions/warp_issue.cu'; obj=scratch/'warp'
    subprocess.run(['nvcc','-arch=sm_103a','-O3','-std=c++17','-lineinfo',str(source),'-o',str(obj)],check=True)
    code=subprocess.check_output(['cuobjdump','-sass',str(obj)],text=True)
    shfl=[r for r in code.splitlines() if re.search(r'\bSHFL\.BFLY\b',r)]
    print('SHFL.BFLY static count all functions',len(shfl),'run return',subprocess.run([str(obj)],capture_output=True).returncode)
    assert shfl
    ptr=scratch/'ptr'; subprocess.run(['nvcc','-arch=sm_103a','-O3','-std=c++17',str(root/'examples/memory/pointer_chase.cu'),'-o',str(ptr)],check=True)
    print(subprocess.check_output([str(ptr),'--self-check','262147','524295'],text=True).strip())
