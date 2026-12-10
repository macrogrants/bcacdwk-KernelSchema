"""Re-acquire fixed release packages into the disposable source collection, verifying their R07 signatures by digest."""
import csv,hashlib,os,pathlib,subprocess,urllib.request,io,re
d=pathlib.Path(__file__).resolve().parent;c=pathlib.Path.home()/'gpu_wiki_gap_collect_20261204/gap09_fix_b';c.mkdir(parents=True,exist_ok=True);s={r['key']:r for r in csv.DictReader((d/'gap07_a_sources.tsv').open(),delimiter='\t')};env={**os.environ,'NV_COMPUTE_PROFILER_DISABLE_STOCK_FILE_DEPLOYMENT':'1'}
for key,ver in [('ncu610.deb','2026.1.0'),('ncu611.deb','2026.1.1')]:
 p=c/key
 subprocess.run(['curl','-fsSL','--retry','2','--max-time','150',s[key]['resolved_url'],'-o',p],check=True)
 with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==s[key]['sha256']
 with subprocess.Popen(['ar','p',p,'data.tar.xz'],stdout=subprocess.PIPE) as proc:
  subprocess.run(['tar','-xJf','-','-C',c,'--wildcards','*/target/linux-desktop-glibc_2_11_3-x64/*','*/sections/*','*/ncu'],stdin=proc.stdout,check=True);assert proc.wait()==0
 sdk=c/'opt/nvidia/nsight-compute'/ver
 names=['smsp__issue_active','smsp__inst_issued']
 for sname in ['mio_throttle','short_scoreboard','long_scoreboard']:
  names += ['smsp__average_warps_issue_stalled_'+sname+'_per_issue_active','smsp__warps_issue_stalled_'+sname]
 names+=['smsp__sass_inst_executed_op_shared_ld','smsp__sass_inst_executed_op_shared_st','smsp__inst_executed_op_ldsm']
 b=subprocess.check_output([sdk/'ncu','--chips','gb110','--query-metrics-mode','suffix','--metrics',','.join(names),'--csv'],env=env)
 (c/('metrics-'+ver+'.csv')).write_bytes(b)
 print(ver,len(b),hashlib.sha256(b).hexdigest(),flush=True)
 p.unlink()
