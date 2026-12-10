"""Content scan over each fixed native tree. Parse UTF-8 bodies once per blob, shared across locks."""
from pathlib import Path
import subprocess, re, csv, collections as C, hashlib, os
D=Path(__file__).resolve().parent
mounts=list(csv.DictReader((D/'gap01_a_mounts.tsv').open(),delimiter='\t'))
types=set('md rst txt log csv tsv json jsonl yaml yml toml conf ini cfg cu cuh cpp cxx cc c h hpp py ptx sass hip ll mlir inc rs sh cmake cmakelists html htm svg ipynb hg js xml'.split())
patterns=[re.compile(p,re.I) for p in [
 rb'\b(?:H100|H200|H800|A100|A6000|M40|K40|V100|P100|B300|B200|L20|H20Z?|T4|RTX.?[A0-9]+|MI[0-9]+X?)\b',
 rb'\d(?:\.\d+)?\s*(?:[GT]FLOPS?|GB/s|TB/s|TOPS|microseconds?|nanoseconds?|MHz|\bus\b|\bms\b|cycles?/|KiB|GiB)',
 rb'(?:do_bench|\.elapsed_time\(|cudaEventElapsedTime|return_avg_individual_run|\.ncu-rep\b|clock64\(|nvtxRange|bench_kineto|warpSize\b)',
 rb'(?:FALLBACK_SPEEDUPS|__dlpack__\(|beta_ptr_array\s*==|tmem_warp_shape_mn|compute_epilogue_tile_shape\(|mbarrier_init\(|tile too small|cudaOccupancy[A-Z])',
 rb'(?:fig(?:ure)?\s+[0-9]+|table\s+[0-9]+|<svg\b|\.plot\(|plt\.bar\()',
 rb'(?:torch\.allclose\(|can_implement\(|static_assert\(|cudaGetDeviceProperties\(|cudaFuncGetAttributes\()'
]]
source_headers=['named_sku','quantity_with_unit','measuring_or_report_API','exact_API_conditions','plot_or_table','concrete_test_or_attributes']
cache={};allcounts=[];proof=[];perpin={};pub={}
def classify(data):
 if b'\0' in data[:4096]:return ('含 NUL',0,None)
 flags=sum(1<<i for i,p in enumerate(patterns) if p.search(data))
 example=''
 if flags&3==3:
  # Tight co-occurrence in physical text, as opposed to file-level flags.
  for sku in patterns[0].finditer(data):
   a=max(0,sku.start()-220);b=sku.end()+220;q=patterns[1].search(data,a,b)
   if q:
    start=q.start()
    while start and (data[start-1:start].isdigit() or data[start-1:start]==b'.'):start-=1
    val=' '.join(data[start:q.end()].decode('utf8','replace').split());dev=' '.join(sku[0].decode('utf8','replace').split());example=dev+' / '+val
    break
 return ('正文解码筛查',flags,example)
for v in mounts:
 m,pin=v['mount'],v['pin'];repo=Path(v['read_from']).expanduser()
 if pin not in perpin:
  storage=C.defaultdict(list);pending={}
  for raw in subprocess.check_output(['git','--no-optional-locks','-C',str(repo),'ls-tree','-rzl',pin]).split(b'\0'):
   if not raw:continue
   md,p=raw.split(b'\t',1);_,kind,oid,size=md.split()
   if kind!=b'blob':continue
   p=p.decode();oid=oid.decode();size=int(size);top=p.partition('/')[0] if '/' in p else '.'
   name=p.rsplit('/',1)[-1];ext=name.rsplit('.',1)[-1].lower();typ='纳入'
   if ext not in types and name.lower() not in ('makefile','readme','changelog','license','notice','dockerfile','cmakelists.txt'):
    typ='非选定正文载体'
   elif size>3*1024*1024:typ='超过3MiB的正文载体'
   if typ=='纳入' and oid not in cache:pending[oid]=size
   storage[top].append((p,oid,typ))
  proc=subprocess.Popen(['git','--no-optional-locks','-C',str(repo),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
  for oid,size in pending.items():
   proc.stdin.write((oid+'\n').encode());proc.stdin.flush();hdr=proc.stdout.readline().split()
   assert hdr==[oid.encode(),b'blob',str(size).encode()]
   data=proc.stdout.read(size);assert proc.stdout.read(1)==b'\n' and len(data)==size
   cache[oid]=classify(data)
  proc.stdin.close();assert proc.wait()==0
  perpin[pin]=storage
 for t,items in perpin[pin].items():
  c=C.Counter();candidates=[]
  for p,oid,typ in items:
   st,flags,close=cache[oid] if typ=='纳入' else (typ,0,'')
   c[st]+=1
   for i,label in enumerate(source_headers):
    if flags>>i&1:c[label]+=1
   if close:
    c['tight']+=1
    if len(candidates)<3:candidates.append(p+'@'+oid[:12]+' '+close)
  allcounts.append([m,pin,t,len(items),c['正文解码筛查'],c['含 NUL'],c['超过3MiB的正文载体'],c['非选定正文载体'],*[c[k]for k in source_headers],c['tight'],' | '.join(candidates)])
with (D/'gap06_a_body_scan.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['mount','pin','native_top','native_blob_positions','text_bodies_screened','embedded_NUL','oversize','other_container',*source_headers,'sku_near_unit_positions','examples_as_leads']);w.writerows(allcounts)
print('physical',sum(x[3]for x in allcounts),'text',sum(x[4]for x in allcounts),'unique_objects_read',len(cache),'3MiB_limit',sum(x[6]for x in allcounts),'nontext',sum(x[7]for x in allcounts),'NUL',sum(x[5]for x in allcounts))
