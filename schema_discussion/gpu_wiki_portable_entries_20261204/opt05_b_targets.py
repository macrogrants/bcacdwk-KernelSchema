from pathlib import Path
import re,subprocess,tempfile
P=Path.home()/'gpu_wiki_portable_work_20261204/gpu_wiki'
src=(P/'examples/disassembly/blockscaled.ptx').read_text()
print(subprocess.check_output(['ptxas','--version'],text=True).splitlines()[-1])
with tempfile.TemporaryDirectory() as tmp:
    td=Path(tmp)
    for target in ['sm_103','sm_103f','sm_103a']:
        f=td/(target+'.ptx'); obj=f.with_suffix('.cubin')
        f.write_text(src.replace('.target sm_103a','.target '+target))
        result=subprocess.run(['ptxas','-arch='+target,str(f),'-o',str(obj)],capture_output=True,text=True)
        assert (result.returncode==0)==(target!='sm_103')
        if result.returncode:
            print(target,'reject',next(v.split('error   :')[-1] for v in result.stderr.splitlines() if 'error' in v));continue
        sass=subprocess.check_output(['cuobjdump','--dump-sass',str(obj)],text=True)
        pcs=re.findall(r'/\*([a-f0-9]+)\*/\s+(UTCOMMA\.BLOCK16)\b',sass)
        assert len(pcs)==1
        print(target,'accept',pcs)
