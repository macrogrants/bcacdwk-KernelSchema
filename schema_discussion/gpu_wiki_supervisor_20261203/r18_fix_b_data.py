from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv,gzip,hashlib,json,re,urllib.request,subprocess,base64
D=Path(__file__).resolve().parent;W=D.parent.parent/'gpu_wiki'
HOME=Path.home();REV='8cc965b1593e5e050b178bb62fbbdc9be0d184e8';FRONT='suites/blackwell/full_gpu/'
SUITES=['cublas','cutlass','deepgemm','flashattention','flashinfer','flashmla','triton']
ROOT=HOME/'gpu_wiki_collect_20261203/h3/CycleScope-project/CycleScope'/REV
TMP=Path('/tmp/r18-fix-b-cycle')/REV
BASE='https://github.com/CycleScope-project/CycleScope/blob/'+REV+'/'
def sha(b):return hashlib.sha256(b).hexdigest()
def write(n,cols,rows):
 f=D/('r18_fix_b_'+n)
 with (gzip.open(f,'wt') if f.suffix=='.gz' else f.open('w')) as fp:
  w=csv.writer(fp,delimiter='\t',lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
def entries(f):
 with (gzip.open(f,'rt') if f.suffix=='.gz' else f.open()) as fp:yield from csv.DictReader(fp,delimiter='\t')
def read(path):
 p=TMP/path
 if not p.exists():
  local=ROOT/path
  if local.exists():data=local.read_bytes()
  else:
   raw='https://raw.githubusercontent.com/CycleScope-project/CycleScope/'+REV+'/'+path
   try:data=urllib.request.urlopen(raw,timeout=22).read()
   except Exception:
    meta=json.loads(subprocess.check_output(['curl','-fsSL','--retry','2','https://api.github.com/repos/CycleScope-project/CycleScope/contents/'+path+'?ref='+REV]));obj=meta.get('content') or json.loads(urllib.request.urlopen(meta['git_url']).read())['content'];data=base64.b64decode(obj)
  p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 return p.read_bytes()
def main():
 fixed={r['pinned_url'].split('/')[-1]:r for r in entries(D/'r09_a_reference_sources.tsv')}
 targets=[FRONT+'cases_'+su+'.json' for su in SUITES]+['suites/blackwell/runners/'+su+'/'+('cublaslt_case.cpp' if su=='cublas' else 'official/run.py' if su=='triton' else 'run.py') for su in SUITES]
 with ThreadPoolExecutor(max_workers=7) as ex:
  jobs={f:ex.submit(read,f) for f in targets}
  for f,j in jobs.items():
   try:b=j.result()
   except Exception as e:print(f,type(e).__name__,str(e)[:100]);continue
   if f.endswith('.json'):assert sha(b)==fixed[f.split('/')[-1]]['sha256']
   print(f,len(b),sha(b)[:12],flush=True)
if __name__=='__main__':main()
