"""Exercise real commit/path lookups without creating or changing any Git state."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'schema_template'))
from tools.rules import values

ref='8d6cf9bf66f76dd45dfa20a05550e67f7d04c3af'
past={
    'Hardware':'gpu_wiki/hardware/nvidia/B300_hardware_datasheet.md',
    'Programming.Language':'gpu_wiki/programming/cuda-cpp',
    'Programming.Template':'gpu_wiki/programming/cute-cpp',
    'Programming.Virtual_ISA':'gpu_wiki/programming/ptx',
    'Programming.Machine_ISA':'gpu_wiki/programming/sass',
    'Microbench':'gpu_wiki/microbench/nvidia/B300',
    'Profile':'gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md',
    'Sota.Kernel':'kernel_wiki/CATALOG.md',
    'Sota.Schema':'schema_wiki/README.md',
}
publication=past | {
    'Hardware':'gpu_wiki/hardware/nvidia/E10001-b300-hardware-specifications.md',
    'Microbench':'gpu_wiki/microbench/nvidia/b300',
    'Profile':'gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md',
}

def diagnostic(paths, revision):
    wiki={}
    for key,p in paths.items():
        locator=f'KernelSchema@{revision}:{p}'
        syntax=[]
        values.wiki(locator,key,syntax)
        assert not syntax,(key,syntax)
        dest=wiki
        for part in key.split('.')[:-1]:dest=dest.setdefault(part,{})
        dest[key.split('.')[-1]]=locator
    plan={'CONTRACT':{'Hardware_specification':{'Wiki':wiki}}}
    files={'root':root/'schema_template/tools/tests/fixtures/minimal/root.yaml'}
    return values.local_repository_errors(files,{'root':SimpleNamespace(value=plan)})
def summary(paths,revision):
    results=[]
    for k,p in paths.items():
        typ=subprocess.check_output(['git','--no-optional-locks','-C',root,'cat-file','-t',f'{revision}:{p}'],
                                    text=True).strip()
        assert typ in {'tree','blob'} and (k!='Hardware' or typ=='blob')
        results.append(dict(field=k,locator=f'KernelSchema@{revision}:{p}',type=typ))
    assert not diagnostic(paths,revision)
    return results
def negatives(revision):
    values=[]
    for k,p in [('Hardware','gpu_wiki/hardware/nvidia'),('Profile','gpu_wiki/no-such-offline-article.md')]:
        errors=diagnostic({k:p},revision)
        assert len(errors)==1 and errors[0].path.endswith('.Wiki.'+k),errors
        values.append(dict(field=k,path=p,diagnostic=errors[0].message))
    return values

if __name__=='__main__':
    result=dict(committed=summary(past,ref),rejections=negatives(ref))
    assert diagnostic({'Hardware':publication['Hardware']},ref), 'old revision unexpectedly contains new card'
    worktree=[]
    for k,p in publication.items():
        q=root/p
        assert q.is_file() if k=='Hardware' else q.exists()
        entry=q/'README.md' if q.is_dir() else q
        assert entry.is_file(),p
        worktree.append(dict(field=k,path=p,type='tree' if q.is_dir() else 'file',
                             entry_sha256=sha256(entry.read_bytes()).hexdigest()))
    result['installed']=worktree
    if len(sys.argv)>1:
        result['published']=summary(publication,sys.argv[1])
        result['published_rejections']=negatives(sys.argv[1])
    print(json.dumps(result,ensure_ascii=False,indent=2))
