"""Exercise the proposed reader filenames in a new temporary tree without VCS metadata."""
import csv
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

D=Path(__file__).resolve().parent

def main():
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)/'wiki export'
        entries=list(csv.DictReader((D/'opt02_b_example_sources.tsv').open(),delimiter='\t'))
        for r in entries:
            target=root/r['target'];target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(D/r['source_discussion_file'],target)
        for r in entries:
            target=root/r['target']
            if target.suffix=='.py' and target.name!='sass_offsets.py':
                run=subprocess.run([sys.executable,'-I',target.name],cwd=target.parent,capture_output=True,check=True,text=True)
                print(f"{target.name}: {len(run.stdout.splitlines())} output lines")
        dis=root/'examples/disassembly'
        ptxas=shutil.which('ptxas') or '/usr/local/cuda/bin/ptxas'
        dump=shutil.which('cuobjdump') or '/usr/local/cuda/bin/cuobjdump'
        if Path(ptxas).is_file() and Path(dump).is_file():
            subprocess.run([ptxas,'-arch=sm_103a','blockscaled.ptx','-o','probe.cubin'],cwd=dis,check=True)
            with (dis/'probe.sass').open('w') as o:
                subprocess.run([dump,'--dump-sass','probe.cubin'],cwd=dis,stdout=o,check=True)
            check=subprocess.run([sys.executable,'-I','sass_offsets.py','blockscaled.ptx','probe.sass'],cwd=dis,text=True,capture_output=True,check=True)
            print("static CUDA:",check.stdout.strip())
            assert 'group=1 PTX=1 SASS=1' in check.stdout
        else:
            print('Static CUDA not checked: ptxas/cuobjdump unavailable')
if __name__=='__main__':
    main()
