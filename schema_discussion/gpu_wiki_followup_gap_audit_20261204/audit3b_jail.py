from pathlib import Path
import re,shlex,subprocess,hashlib,tarfile,csv,posixpath
d=Path(__file__).parent; start='/tmp/gpu-wiki-followup-r3-final-z52vfr3e/start'
items=[
 ('microbench/nvidia/b300','shuffle','dependency-variants','26.0'),
 ('programming/cute-dsl','尾块','predicated-tail','row_is_valid'),
 ('profile/nsight-compute/nvidia-sm103/2025.4.0.0','eligible','scheduler','smsp__issue_active.avg.pct_of_peak_sustained_active'),
 ('programming/cute-dsl','稀疏','sm103-backward-sparse','block_sparse_tensors_bwd'),
 ('programming/cuda-cpp','FP4Tensor','nvfp4-output','-1.0'),
 ('profile/nsight-compute/nvidia-sm103/2026.1','正控','synthetic-mma','4,096')]
def inside(cmd):
    return subprocess.check_output([start,cmd],text=True)
assert inside('test ! -e /home/shaohanyong.shy && test ! -e .git && test -f README.md && echo sealed').strip()=='sealed'
for leaf,word,anchor,answer in items:
    body=inside('cd '+shlex.quote(leaf)+' && rg -F -- '+shlex.quote(word)+' README.md')
    names=re.findall(r'\]\(([^\s)]+)#'+re.escape(anchor)+r'\)',body)
    assert len(set(names))==1,(leaf,word,names)
    path=posixpath.normpath(posixpath.join(leaf,names[0]))
    got=inside('cat '+shlex.quote(path)).partition('<a id="'+anchor+'">')[2].split('<a id=',1)[0]
    assert answer in got,(path,answer)
    print('isolated read',leaf,word,'->',path+'#'+anchor,'1 hop; local evidence:',answer)
expected={r['path']:r['sha256'] for r in csv.DictReader((d/'audit3b_final_tree.tsv').open(),delimiter='\t')}
with tarfile.open(d/'audit3_final_wiki.tar.gz','r:gz') as tf:
    actual={}
    for member in tf:
        if member.isdir(): continue
        assert member.isfile(),member.name
        path=Path(member.name); key=path.relative_to('gpu_wiki').as_posix()
        assert key not in actual
        actual[key]=hashlib.sha256(tf.extractfile(member).read()).hexdigest()
assert expected==actual
print('archive',len(actual),'file bodies equal B own official+release manifest')
