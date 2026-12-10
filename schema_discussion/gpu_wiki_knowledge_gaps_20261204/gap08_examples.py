"""Run every shipped Python example and assemble the CUDA/PTX examples without a device."""
from pathlib import Path
import csv,hashlib,os,re,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
root=Path(sys.argv[1]).resolve()
report=Path(sys.argv[2]).resolve()
sdk=Path('/usr/local/cuda/bin')
gcc=Path('/opt/rh/gcc-toolset-13/root/usr/bin/g++')
py=sys.executable
env={**os.environ,'CUDA_VISIBLE_DEVICES':'','PATH':str(gcc.parent)+os.pathsep+os.environ['PATH']}
def execute(cmd,wd,expected=0):
    p=subprocess.run(cmd,cwd=wd,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    assert p.returncode==expected,(cmd,p.returncode,p.stdout[-1500:])
    return p.stdout
def event(label,cmd,wd,mode,expected=0,checks=()):
    out=execute(cmd,wd,expected)
    for s in checks:assert s in out,(label,s,out[:350])
    return (label,mode,expected,hashlib.sha256(out.encode()).hexdigest(),out.strip().replace('\n',' | ')[:280])
def python_run(p):
    args={'sass_offsets':['blockscaled.ptx','probe_excerpt.sass']}.get(p.stem,[])
    signs={'profile_denominators':['0.07610%','2.922176 ms','29.49x','1.424x'],'sass_offsets':['first_relative_pc=0xb0'],'slice_coordinates':['reject','get None'],'tmem_x8':['8851','276','16384']}
    return event(str(p.relative_to(root)),[py,'-I','-B',p.name,*args],p.parent,'Python example',checks=signs.get(p.stem,()))
rows=[]
with ThreadPoolExecutor(4) as ex:
    rows.extend(ex.map(python_run,sorted((root/'examples').rglob('*.py'))))
p=root/'examples/profiling'
for name,argv in [('ncu_action',['--windows','windows.csv']),('ncu_action',['--case','nvfp4_fused_moe','7']),('ncu_action',['--case','mxfp4_gemm','0']),('ncu_classifier',['store_metrics.json'])]:
    rows.append(event(name+' '+' '.join(argv),[py,'-I','-B',name+'.py',*argv],p,'published example input'))
with tempfile.TemporaryDirectory(prefix='gpu-wiki-examples-',dir='/var/tmp') as directory:
    out=Path(directory)
    nvcc=str(sdk/'nvcc');asm=str(sdk/'ptxas');dump=str(sdk/'cuobjdump')
    rows.append(event('nvcc 13.1.115',[nvcc,'--version'],out,'compiler version',checks=['V13.1.115']))
    rows.append(event('ptxas 13.1.115',[asm,'--version'],out,'compiler version',checks=['V13.1.115']))
    tus={'warp_issue':('sm_80','SHFL.BFLY'),'pointer_chase':('sm_80','LDG'),'quack_gpu_pipe_microbench':('sm_103a','CREDUX.MAX.F32')}
    def cu(src):
        arch,signature=tus[src.stem];obj=out/src.stem
        flags=['-gencode','arch=compute_103a,code=sm_103a'] if arch=='sm_103a' else ['-arch='+arch]
        cmd=[nvcc,'-ccbin',str(gcc),'-O3','-std=c++17','-lineinfo',*flags,str(src),'-o',str(obj)]
        result=[event(str(src.relative_to(root)),cmd,out,'CUDA linked '+arch)]
        sass=execute([dump,'--dump-sass',str(obj)],out)
        assert signature in sass
        if src.stem=='quack_gpu_pipe_microbench':assert 'LDS.128' in sass and 'STS.128' in sass
        result.append((src.name,'SASS '+signature,0,hashlib.sha256(sass.encode()).hexdigest(),signature))
        if src.stem=='pointer_chase':
            result.append(event('pointer_chase --self-check',[str(obj),'--self-check','65536','262145'],out,'CPU self-check'))
        return result
    with ThreadPoolExecutor(3) as ex:
        for t in ex.map(cu,sorted((root/'examples').rglob('*.cu'))):rows.extend(t)
    for src in sorted((root/'examples').rglob('*.ptx')):
        arch=re.search(r'^\.target\s+(\S+)',src.read_text(),re.M)[1]
        obj=out/(src.stem+'.cubin');dumpfile=out/(src.stem+'.sass')
        rows.append(event(src.name,[asm,'-arch='+arch,str(src),'-o',str(obj)],out,'PTX assembled '+arch))
        sass=execute([dump,'--dump-sass',str(obj)],out);dumpfile.write_text(sass)
        check={'blockscaled':'UTCOMMA','fp4_pair':'F2FP','multimem':'LDGMC','tmem_x8':'LDTM'}
        if src.stem in check:assert check[src.stem] in sass,(src,check[src.stem])
        rows.append((src.name,'same-cubin SASS',0,hashlib.sha256(sass.encode()).hexdigest(),check.get(src.stem,'assembled')))
        if src.stem=='blockscaled':
            rows.append(event('blockscaled actual pair',[py,'-I','-B',str(src.parent/'sass_offsets.py'),str(src),str(dumpfile)],out,'Python joined to assembled SASS',checks=['first_relative_pc=0xb0']))
        if src.stem=='multimem':
            for other,rc in [('sm_103',0),('sm_80',255)]:
                variant=out/f'multimem_{other}.ptx'
                variant.write_text(src.read_text().replace('.target sm_90','.target '+other))
                rows.append(event(variant.name,[asm,'-arch='+other,str(variant),'-o',str(variant.with_suffix('.cubin'))],out,'alternate architecture',rc,checks=['requires .target sm_90 or higher'] if rc else []))
with report.open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['case','scope','exit_code','stdout_sha256','result_excerpt']);w.writerows(rows)
print(len(rows),'checks;',sum(x[1]=='Python example' for x in rows),'Python programs;',len(list((root/'examples').rglob('*.cu'))),'CUDA sources;',len(list((root/'examples').rglob('*.ptx'))),'PTX sources. No device launch.')
