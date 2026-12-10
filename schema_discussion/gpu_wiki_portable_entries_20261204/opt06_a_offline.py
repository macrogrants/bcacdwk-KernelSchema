"""Export only gpu_wiki, render it, and run its three A-owned examples in disposable directories."""
import concurrent.futures,hashlib,json,os,shutil,subprocess,sys,tempfile
from pathlib import Path
from opt06_a_install import D,P

def run(args,cwd):
    r=subprocess.run(args,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    return {'returncode':r.returncode,'stdout':r.stdout}
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory(prefix='wiki-r06-independent-') as scratch:
    root=Path(scratch);export=root/'GPU Wiki'
    shutil.copytree(P,export)
    checks=run([sys.executable,'-B',str(D/'opt06_a_verify.py'),str(export)],root)
    assert checks['returncode']==0,checks
    results={'standalone':json.loads(checks['stdout'])}
    def run_assets(name,cuda,cmd):
        origin=export/'examples'/name
        with tempfile.TemporaryDirectory(dir=root) as temp:
            q=Path(temp);file=q/cuda
            shutil.copy2(origin/cuda,file)
            build=run(['nvcc','-O3','-std=c++17','-arch=sm_103','-lineinfo',str(file),'-o','probe'],q)
            assert build['returncode']==0,build
            sass=run(['cuobjdump','--dump-sass','probe'],q)
            assert sass['returncode']==0 and ('SHFL.BFLY' if name=='instructions' else 'LDG.E') in sass['stdout']
            output={'source_sha256':sha(file),'compile':build['returncode'],'sass_checked':'SHFL.BFLY' if name=='instructions' else 'LDG.E'}
            if name=='memory':
                cpu=run(['./probe','--self-check','65536','262145'],q)
                assert cpu['returncode']==0 and 'CPU single cycle OK: entries=65536 bytes=262144 steps=262145 last=40917' in cpu['stdout'],cpu
                output['self_check']=cpu
            gpu=run(['./probe',*cmd],q);assert gpu['returncode'] in (0,77),gpu
            output['device']=gpu
            return name,output
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
        futures=[ex.submit(run_assets,'memory','pointer_chase.cu',['65536','262145']),ex.submit(run_assets,'instructions','warp_issue.cu',[])]
        address=run([sys.executable,'warp_addresses.py'],export/'examples/memory')
        assert address['returncode']==0
        lines=[' '.join(l.split()) for l in address['stdout'].splitlines()]
        for expr in ('K_same_half 16 8 8','K_split_half 16 16 8','affine17'):
            assert any(expr in line for line in lines),expr
        results['warp_addresses']={'source_sha256':sha(export/'examples/memory/warp_addresses.py'),'run':address}
        for fut in futures:
            key,out=fut.result();results[key]=out
    results['nvcc']=run(['nvcc','--version'],root)['stdout'].strip().splitlines()[-2]
(D/'opt06_a_offline.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print(results['nvcc'],results['memory']['self_check'],[results[k]['device']['returncode'] for k in ('memory','instructions')])
