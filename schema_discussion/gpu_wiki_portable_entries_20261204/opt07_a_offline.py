"""Copy the published workspace Wiki, then run its commands with user repositories and network removed."""
import argparse,concurrent.futures,hashlib,json,os,shutil,socket,subprocess,sys,tempfile
from pathlib import Path

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--inside',action='store_true')
parser.add_argument('--wiki',type=Path)
parser.add_argument('--renderer-package',type=Path)
a=parser.parse_args()
if not a.inside:
    d=Path(__file__).resolve().parent
    source=(a.wiki or d.parents[1]/'gpu_wiki').resolve()
    assert source.is_dir()
    with tempfile.TemporaryDirectory(prefix='R07 reader isolated ') as temp:
        scratch=Path(temp); export=scratch/'reader/GPU Wiki'; kit=scratch/'reviewer'
        export.parent.mkdir();kit.mkdir();(scratch/'output').mkdir();(scratch/'build').mkdir()
        shutil.copytree(source,export)
        shutil.copy2(__file__,kit/'run.py')
        shutil.copy2(d/'opt07_a_verify.py',kit/'navigation.py')
        shutil.copy2(d/'opt04_b_portability.py',kit/'reader_controls.py')
        if a.renderer_package:shutil.copytree(a.renderer_package,kit/'markdown')
        command=['unshare','--user','--map-root-user','--net','--mount','--propagation','private','sh','-eu','-c',
                 'mount --bind "$1" /mnt && cd /mnt && mount -t tmpfs -o size=768m tmpfs /tmp && mount -t tmpfs -o size=1m tmpfs /home && exec env -i PATH=/usr/local/cuda/bin:/usr/local/bin:/usr/bin:/bin LANG=C.UTF-8 PYTHONDONTWRITEBYTECODE=1 python -B reviewer/run.py --inside','sh',str(scratch)]
        process=subprocess.run(command,cwd='/',capture_output=True,text=True)
        if process.returncode:
            sys.exit('Isolated reader run failed\n'+process.stdout+process.stderr)
        for src in (scratch/'output').glob('opt07_a_*'):
            dst=d/src.name
            if src.name in ('opt07_a_offline.json','opt07_a_offline_controls.log'):
                shutil.copy2(src,dst)
            else:
                assert src.read_bytes()==dst.read_bytes(),(src.name,'formal/export differ')
        print(process.stdout)
    sys.exit(0)
root=Path('/mnt');wiki=root/'reader/GPU Wiki'; kit=root/'reviewer';out=root/'output';build=root/'build'
assert list(wiki.parent.iterdir())==[wiki]
assert all(not (p/'.git').exists() for p in [wiki,*wiki.parents]) and not list(wiki.rglob('.git'))
assert not list(Path('/home').iterdir()) and not Path('/home/shaohanyong.shy/KernelSchema').exists()
routes=[line for line in Path('/proc/net/route').read_text().splitlines() if line.strip() and not line.startswith('Iface')]
assert not routes and [n for _,n in socket.if_nameindex()]==['lo'],(routes,socket.if_nameindex())
def run(cmd,cwd,expect=(0,),initial=None,env=None):
    proc=subprocess.run(cmd,cwd=cwd,env=env,text=True,capture_output=True,input=initial)
    text=proc.stdout+proc.stderr
    assert proc.returncode in expect,(cmd,cwd,proc.returncode,text[-2200:])
    return {'command':list(map(str,cmd)),'exit':proc.returncode,'output':text.strip()}
def shown(r,words):
    assert all(w in r['output'] for w in words),(r,words)
    return r
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def nav():
    env={**os.environ,'PYTHONPATH':str(kit/'markdown')}
    ret=run([sys.executable,'-B',str(kit/'navigation.py'),str(wiki),str(out)],root,env=env)
    return json.loads(ret['output'])
def groups():
    r=run([sys.executable,'-B',str(kit/'reader_controls.py'),str(wiki)],root)
    assert r['output'].count('PASS ')==27 and 'stored 13.1.115 excerpt equals current Toolkit output: True' in r['output']
    (out/'opt07_a_offline_controls.log').write_text(r['output']+'\n')
    return {'passed_controls':27,'public_parsed_or_compiled_object':'probe_block16 group=1 PTX=1 SASS=1 first_relative_pc=0xb0','reassembled_excerpt_matches':True}
def cuda(name,source,argv,op):
    work=build/name;work.mkdir();shutil.copy2(wiki/'examples'/name/source,work/source)
    cmd=['nvcc','-O3','-std=c++17','-lineinfo','-arch=sm_103']
    result={'source':source,'source_sha256':hashfile(work/source),'compile':run([*cmd,source,'-o','probe'],work),'cubin':run([*cmd,'--cubin',source,'-o','probe.cubin'],work)}
    for tool,args in [('nvdisasm',['probe.cubin']),('cuobjdump',['--dump-sass','probe'])]:
        txt=shown(run([tool,*args],work),(op,))['output']
        result[tool]={'opcode':op,'occurrences':txt.count(op),'sass_sha256':hashlib.sha256(txt.encode()).hexdigest()}
    if name=='memory':
        result['self_check']=shown(run(['./probe','--self-check','65536','262145'],work),('CPU single cycle OK: entries=65536 bytes=262144 steps=262145 last=40917',))
    outcomes=[]
    for arg in argv:
        r=run(['./probe',*arg],work,expect=(0,77))
        if r['exit']==77:assert 'CUDA' in r['output'],r
        outcomes.append(r)
    result['device_runs']=outcomes
    return result
def address():
    r=run([sys.executable,'-I','-S','-B','warp_addresses.py'],wiki/'examples/memory')
    normalized='\n'.join(' '.join(s.split()) for s in r['output'].splitlines())
    assert all(x in normalized for x in ('K_same_half 16 8 8','K_split_half 16 16 8','affine17 64/16 96/64 128/128','column_pitch32 1 32 32')),normalized
    return r
def sdk():
    ncu=Path('/opt/nvidia/nsight-compute/2025.4.1')
    report=ncu/'extras/samples/instructionMix/sobelFloat.ncu-rep'
    env={**os.environ,'PYTHONPATH':str(ncu/'extras/python')}
    return shown(run([sys.executable,'-S','-B','ncu_action.py',str(report),'--range-index','0','--action-index','0','--pc','0x7ff17525d470'],wiki/'examples/profiling',env=env),
                 ('kernel=Sobel','long-scoreboard samples=372, nonzero PCs=5','samples=274 share_of_this_reason=73.7%','abs_pc=0x7ff17525d470 SASS='))
jobs={'navigation':nav,'cpu_cli_and_ptxas':groups,'cuda_memory':lambda:cuda('memory','pointer_chase.cu',[['65536','262145'],['65536','524289']],'LDG.E'),'cuda_instructions':lambda:cuda('instructions','warp_issue.cu',[[]],'SHFL.BFLY'),'address_enumeration':address,'public_ncu_sdk_report':sdk}
result={'isolation':{'export_only_reader_path':str(wiki),'reader_parent_inventory':[p.name for p in wiki.parent.iterdir()],'user_home_mount':'empty private tmpfs','tmp_mount':'empty private tmpfs at startup','network_interfaces':[n for _,n in socket.if_nameindex()],'ipv4_routes':0,'git_metadata_in_reader':False,'source_checkout_available':False},'tools':{'python':sys.version,'nvcc':run(['nvcc','--version'],build)['output'],'NCU':run(['ncu','--version'],build)['output']}}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
    jobs={k:pool.submit(f) for k,f in jobs.items()}
    for k,f in jobs.items():result[k]=f.result()
(out/'opt07_a_offline.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(result['navigation']['r07_sha256_manifest'],result['cpu_cli_and_ptxas'],[r['exit'] for k in ('cuda_memory','cuda_instructions') for r in result[k]['device_runs']])
