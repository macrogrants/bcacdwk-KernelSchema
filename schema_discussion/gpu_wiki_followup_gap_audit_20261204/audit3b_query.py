from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
from subprocess import run,Popen,PIPE
import hashlib,csv,io
dest=Path(__file__).parent
metric=['l1tex__data_bank_conflicts_pipe_lsu_mem_shared'+s for s in ('','_op_ld','_op_st')]+['l1tex__data_pipe_lsu_wavefronts_mem_shared'+s for s in ('','_op_ld','_op_st')]+['sm__cycles_active','sm__cycles_elapsed','sm__pipe_tensor_cycles_active','sm__pipe_tc_cycles_active','sm__pipe_tensor_subpipe_imma_cycles_active']
extra=['smsp__warps_eligible','smsp__issue_active']
def query(bin,names):
    result=run([str(bin),'--query-metrics-mode','suffix','--chips','gb110','--metrics',','.join(names),'--csv'],capture_output=True,check=True).stdout
    return result
def exact(args):
    ver,pin,build,package_sha=args
    with TemporaryDirectory(dir=dest) as td:
        o=Path(td); pkg=o/'ncu.deb'
        link=f'https://developer.download.nvidia.cn/compute/cuda/repos/ubuntu2204/x86_64/nsight-compute-{ver}_{pin}_amd64.deb'
        run(['curl','-fLsS','--retry','2','--max-time','100',link,'-o',str(pkg)],check=True)
        assert hashlib.file_digest(pkg.open('rb'),'sha256').hexdigest()==package_sha
        member=next(m for m in run(['ar','t',str(pkg)],capture_output=True,check=True,text=True).stdout.splitlines() if m.startswith('data.tar'))
        source=Popen(['ar','p',str(pkg),member],stdout=PIPE)
        p=f'./opt/nvidia/nsight-compute/{ver}'
        run(['tar','--wildcards','-C',str(o),*({'.xz':['-J'],'.zst':['--zstd'],'.gz':['-z']}.get(Path(member).suffix,[])),'-xf','-',p+'/ncu',p+'/target/linux-desktop-glibc_2_11_3-x64/*',p+'/sections/*'],stdin=source.stdout,check=True)
        assert source.wait()==0
        exe=o/p/'ncu'; version=run([str(exe),'--version'],capture_output=True,check=True,text=True).stdout
        assert build in version
        std=query(exe,metric); sched=query(exe,extra)
        return ver,pin,build,package_sha,std,sched
versions=[('2026.1.0','2026.1.0.9-1','37166530','2ee12bd03fa137cb44e894743feaa92256b925d91394756a29f3a3f80992dfa4'),
          ('2026.1.1','2026.1.1.2-1','37634170','f1ead828efaf27835dd6fbbc2d9f2f058f99490ba034e1f4a037a3ed0188be00')]
with ThreadPoolExecutor(2) as workers: pair=list(workers.map(exact,versions))
for ver,pin,build,digest,data,sched in pair:
    rows=[x for x in csv.reader(io.StringIO(data.decode())) if x and len(x)>=3 and x[1]=='Counter']; assert len(rows)==484
    erows=[x for x in csv.reader(io.StringIO(sched.decode())) if x and len(x)>=3 and x[1]=='Counter']
    print(ver,pin,build,digest,'rows',len(rows),'dictionary sha256',hashlib.sha256(data).hexdigest(),'additional scheduler keys',len(erows))
    for r in erows:
        if r[0] in ['smsp__warps_eligible.avg.per_cycle_active','smsp__issue_active.avg.pct_of_peak_sustained_active']:print(r[:3])
assert pair[0][4:]==pair[1][4:]
print('full dictionary byte matches = True; additional scheduler dictionary byte matches = True')
