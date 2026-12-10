"""Probe fixed Debian packages in a disposable area, without loading a GPU or installing globally."""
import csv, io, hashlib, os, re, shutil, subprocess, tempfile, urllib.request
from pathlib import Path

d = Path(__file__).resolve().parent
src = {r['key']: r for r in csv.DictReader((d/'gap07_a_sources.tsv').open(), delimiter='\t')}
w = Path('/var/tmp/gpu-wiki-gap08-release.ExJWR1cf/gpu_wiki')
known = {r['metric'] for r in csv.DictReader(next(w.rglob('E40017-gb110-metrics.tsv')).open(),delimiter='\t')}
bases = ','.join(sorted(x.split('.')[0] for x in {k.split('.')[0] for k in known}))
env = {**os.environ,'NV_COMPUTE_PROFILER_DISABLE_STOCK_FILE_DEPLOYMENT':'1'}
with (d/'gap09_b_sdk.tsv').open('w') as out:
 print('package\tpackage_sha256\tversion\tnames\tquery_sha256\trequests_query_rows\tcc103_chart_occurrences\ttc_rule_arch_pairs', file=out)
 for key,ver,build in [('ncu610.deb','2026.1.0','37166530'),('ncu611.deb','2026.1.1','37634170')]:
  with tempfile.TemporaryDirectory(dir=Path.home()/'gpu_wiki_gap_collect_20261204') as temp:
   td=Path(temp); package=td/'download.deb'
   subprocess.run(['curl','-fsSL','--retry','2','--max-time','150',src[key]['resolved_url'],'-o',package],check=True)
   sha=hashlib.file_digest(package.open('rb'),'sha256').hexdigest();assert sha==src[key]['sha256']
   member=next(x for x in subprocess.check_output(['ar','t',package],text=True).splitlines() if x.startswith('data.tar'))
   root=td/'opt/nvidia/nsight-compute'/ver
   with subprocess.Popen(['ar','p',package,member],stdout=subprocess.PIPE) as producer:
    subprocess.run(['tar','-x','--file','-','--directory',td,('--xz' if member.endswith('xz') else '--gzip')],stdin=producer.stdout,check=True)
    assert producer.wait()==0
   assert f'{ver}.0 (build {build})' in subprocess.check_output([root/'ncu','--version'],text=True)
   def query(names):
    return subprocess.check_output([root/'ncu','--chips','gb110','--query-metrics-mode','suffix','--metrics',names,'--csv'],env=env)
   data=query(bases); names={r['Metric name'] for r in csv.DictReader(io.StringIO(data.decode()))}
   req=['smsp__sass_inst_executed_op_shared_ld','smsp__sass_inst_executed_op_shared_st','smsp__inst_executed_op_ldsm']
   requests={r['Metric name'] for r in csv.DictReader(io.StringIO(query(','.join(req)).decode()))}
   assert known <= names and len(names)==484 and {k+'.sum' for k in req} <= requests
   ch=(root/'sections/ComputeWorkloadAnalysis.section').read_text(); cc103=len(re.findall(r'Label: "TC".*?CC_103',ch,re.S))
   rule=(root/'sections/HighPipeUtilization.py').read_text(); pairs=re.findall(r'Pipeline\("TC",\s*(\d+),\s*(\d+),',rule)
   print(key,sha,ver+'.0 '+build,len(names),hashlib.sha256(data).hexdigest(),len(requests),cc103,pairs,sep='\t',file=out,flush=True)
