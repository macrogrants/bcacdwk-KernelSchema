from opt05_a_scan import *
import tempfile, shutil, subprocess, json
with tempfile.TemporaryDirectory(prefix='r05a-cuda-') as wd:
 w=Path(wd); rec={}
 def run(argv,ok=(0,)):
    p=subprocess.run(argv,cwd=w,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    assert p.returncode in ok, (argv,p.stdout);return p.returncode,p.stdout.strip()
 for nm,sub in [('pointer_chase','memory'),('warp_issue','instructions')]:
    file=nm+'.cu';shutil.copyfile(P/'examples'/sub/file,w/file)
    forarch={}
    for sm in ('80','90','103'):
        arch='sm_'+sm
        run(['nvcc','-O3','-lineinfo','-std=c++17','--cubin','-arch='+arch,file,'-o',nm+'.cubin'])
        _,asm=run(['nvdisasm',nm+'.cubin'])
        if nm=='warp_issue':
            pairs=re.findall(r'SHFL\.BFLY PT, (R\d+), (R\d+)',asm)
            assert len(pairs)==5 and all(a==b for a,b in pairs) and asm.count('BAR.RED.POPC')==2
            assert len(set(a for a,b in pairs))>=4 and asm.count('SR_CLOCKLO')==4
        else:
            a=re.search(r'IMAD\.WIDE\.U32 R\d+, (R\d+),',asm);b=re.search(r'LDG\.E\S* (R\d+),',asm)
            assert a and b and a[1]==b[1] and asm.count('SR_CLOCKLO')==2
            assert re.search(r'LDG.E.*ISETP.GE.U32.*@P0 EXIT.*SR_CLOCKLO',asm,re.S)
        forarch[arch]=sha((w/(nm+'.cubin')).read_bytes())
    run(['nvcc','-O3','-lineinfo','-std=c++17','-arch=sm_80',file,'-o',nm])
    runs={}
    cases=[(['--self-check','257','1031'],(0,)),(['--self-check','1','9'],(0,)),(['--self-check','65536','262145'],(0,)),(['--self-check','0','3'],(2,)),(['8','-1'],(2,)),(['65536','262145'],(0,77))] if nm=='pointer_chase' else [([],(0,77))]
    for args,ret in cases:runs[' '.join(args)]=run(['./'+nm,*args],ret)
    rec[nm]={'source_sha256':sha((w/file).read_bytes()),'cubin':forarch,'runs':runs}
 rec['nvcc']=run(['nvcc','--version'])[1].splitlines()[-2]
 rec['warp_windows']=[[n,warps,chains,n//chains,warps*n] for n in (4100,8196) for warps,chains in ((1,1),(8,1),(8,4))]
 rec['pointer_slope_steps']=524289-262145
 (D/'opt05_a_example_results.json').write_text(json.dumps(rec,indent=2,ensure_ascii=False)+'\n')
 print('two source files, six machine-code checks')
