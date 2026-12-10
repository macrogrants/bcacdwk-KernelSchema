"""Classify text filters and each remaining physical position by source role, preserving live object ids."""
from pathlib import Path
import csv,subprocess,collections,re
d=Path(__file__).parent
def read(name):
 with (d/name).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def write(name,keys,rows):
 with (d/name).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(keys);w.writerows(rows)
src=read('gap02_b_shards.tsv')
mounts=read('gap01_a_mounts.tsv')
bykey={(r['mount'],r['native_top']):r for r in src}; stats={}
over=[]
suffix=set('c cc cpp cu cuh h hh hpp inl ipp ptx sass py sh bash md rst txt csv tsv json yaml yml ipynb hip hiph def ll inc mlir'.split())
for m in mounts:
 repo=str(Path(m['read_from']).expanduser());rev=m['pin']
 if rev not in stats:
  stats[rev]={}
  for raw in subprocess.check_output(['git','--no-optional-locks','-C',repo,'ls-tree','-rlz',rev]).split(b'\0'):
   if not raw:continue
   meta,p=raw.split(b'\t',1);mode,ty,oid,sz=meta.split()
   if ty!=b'blob':continue
   p=p.decode();top=p.split('/')[0] if '/' in p else '.';ext=p.rsplit('.',1)[-1].lower()
   st=stats[rev].setdefault(top,{'counts':collections.Counter(),'large':[]})
   n=int(sz);istext=ext in suffix or Path(p).name.lower() in ['readme','makefile','license']
   if istext:
    if n>1048576:st['large'].append((p,oid.decode(),n))
    continue
   if ext in ('htm','html') and (re.search(r'(8(h|hpp|cu)|-(members|source))\.html$',p) or re.search(r'/(class|struct|namespace|union|group__|dir_|search/|[A-Za-z0-9_]+_source\.html)',p)):kind='generated_html'
   elif ext in ('htm','html'):kind='other_html'
   elif ext in ('png','gif','jpg','jpeg','svg','webp','pdf','ipynb'):kind='image_pdf'
   elif ext in ('so','dll','a','o','bc','cubin','bin','ncu-rep'):kind='binary_artifact'
   else:kind='other_format'
   st['counts'][kind]+=1
 for top,st in stats[rev].items():
  r=bykey[(m['mount'],top)];cc=st['counts']; assert sum(cc.values())==int(r['other_ext'])
  for k in ['generated_html','other_html','image_pdf','binary_artifact','other_format']:r[k]=cc[k]
  over.extend([m['mount'],rev,top,*x] for x in st['large'])
jobs={
 ('.','src'):'Q01,Q02,Q04',
 ('.','gpu-wiki'):'Q11；旧章节/现数据独立对照',
 ('reference-projects/cutlass','include'):'P01,P02,P03,P09',
 ('reference-projects/cutlass','examples'):'P01,P04,P09,P10',
 ('reference-projects/cutlass','test'):'P03,P12',
 ('reference-projects/cutlass','tools'):'P10',
 ('reference-projects/cutlass','python'):'P06,P07',
 ('reference-projects/quack','quack'):'P05',
 ('reference-projects/quack','tests'):'P05',
 ('reference-projects/flashinfer','csrc'):'P08',
 ('reference-projects/flashinfer/3rdparty/cccl','cub'):'P11',
 ('reference-projects/flashinfer/3rdparty/nccl','src'):'P08',
 ('reference-projects/DeepGEMM','scripts'):'Q04',
 ('reference-projects/cutex','.'):'Q03',
}
for r in src:
 m,t=r['mount'],r['native_top'];r['deep_read_question']=jobs.get((m,t),'')
 if m.endswith('/dlpack') and t=='include':r['deep_read_question']='P06，重复父挂载可共用 pin'
 if m.endswith('/cutlass') and t in ('examples','include','python') and not r['deep_read_question']:r['deep_read_question']='同名版本校准，见 cutlass_versions，未逐个编译'
 if r['deep_read_question']:s='有定向题及证据定位'
 elif int(r['text_blobs_scanned'])==0:s='非文本/未由主筛读取；按格式与 A 侧分片交叉'
 elif not any(int(r[k]) for k in ('SM103','NCU','ABI','layout_shape','test_oracle','numerator')):s='合格正文已筛，所列六组维度词无命中；非通读结论'
 else:s='合格正文有维度命中，未独立核成新增题；保留原分片复读'
 r['B_triage']=s
write('gap02_b_shards.tsv',list(src[0]),([r[k] for k in src[0]] for r in src))
write('gap02_b_oversize.tsv',['mount','pin','native_top','path','oid','bytes'],over)
print(collections.Counter(x['B_triage'] for x in src))
print({k:sum(int(r[k]) for r in src) for k in ['generated_html','other_html','image_pdf','binary_artifact','other_format']})
