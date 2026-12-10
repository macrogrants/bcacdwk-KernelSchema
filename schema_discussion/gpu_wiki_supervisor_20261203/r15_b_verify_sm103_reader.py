from r15_b_publish_core import D,POOL,sh,dump
from pathlib import Path
import io,subprocess,tarfile,tempfile
rev='e8ecfad75b44d1ad56264f5001d877e9e47fe080'
src=D/'r15_b_sm103_reader_check.cu'
with tempfile.TemporaryDirectory() as td:
    base=Path(td)
    data=subprocess.check_output(['git','-C',str(POOL/'reference-projects/cutlass'),'archive',rev,'include'])
    with tarfile.open(fileobj=io.BytesIO(data)) as tree:tree.extractall(base,filter='data')
    cmd=['nvcc','--std=c++17','-gencode','arch=compute_103a,code=sm_103a','--expt-relaxed-constexpr','-I'+str(base/'include'),str(src),'-o',str(base/'probe')]
    checks=[]
    for label,opts in [('static-VS32',[]),('dynamic-VS16',['-DDYNAMIC_PAYLOAD','-DUSE_VS16']),('dynamic-VS32',['-DDYNAMIC_PAYLOAD'])]:
        build=subprocess.run(cmd+opts,text=True,capture_output=True)
        if label=='dynamic-VS32':
            assert build.returncode and '2x mode only supports float_e2m1_t' in build.stderr
            out='refused by SM103_MXF4_ULTRA_SS_VS atom for type_erased_dynamic_float4_t'
        else:
            assert not build.returncode,build.stderr[:2300]
            out=subprocess.check_output([base/'probe'],text=True)
        print(label,out)
        checks.extend((rev,sh(src.read_text()),'nvcc 13.1.115 / compute_103a,sm_103a / '+label,item) for item in out.splitlines())
    dump('r15_b_release_sm103_reader_probe.tsv','cutlass code_sha256 build outcome',checks)
