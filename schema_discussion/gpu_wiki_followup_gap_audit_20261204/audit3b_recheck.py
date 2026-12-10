from pathlib import Path
from urllib.parse import urlsplit,unquote
import hashlib,re,sys,posixpath
from datetime import datetime,timezone
d=Path(__file__).parent
release,official=map(Path,sys.argv[1:3])
p=lambda s:release/s
assert release.resolve()!=official.resolve()
assert not list(release.rglob('.git'))
checks=[('microbench/nvidia/b300','SHFL.BFLY','dependency-variants',['53','161','26.0','shfl.sync.bfly.b32']),
 ('microbench/nvidia/b300/arithmetic','shuffle','dependency-variants',['53','161','SHFL.BFLY']),
 ('programming/cute-dsl','尾块','predicated-tail',['frgPred','row_is_valid','128,4']),
 ('profile/nsight-compute/nvidia-sm103/2025.4.0.0','eligible','scheduler',['smsp__warps_eligible.avg.per_cycle_active','smsp__issue_active.avg.pct_of_peak_sustained_active','--query-metrics','34']),
 ('programming/cute-dsl','稀疏','sm103-backward-sparse',['block_sparse_tensors_bwd','block_sparse_tensors','dq_write_order']),
 ('profile/nsight-compute/nvidia-sm103/2026.1','正控','synthetic-mma',['128','warp','4,096','20,000']),
 ('programming/cuda-cpp','FP4Tensor','nvfp4-output',['o_sf_scale','-1.0','0.0'])]
def link_for(src,needle,anchor):
    for row in src.read_text().splitlines():
        if needle not in row: continue
        for match in re.finditer(r'\[[^\n\]]*\]\(([^\s)]+)\)',row):
            u=urlsplit(match[1])
            if u.fragment==anchor:
                return (src.parent/unquote(u.path)).resolve()
    raise AssertionError((needle,anchor,src))
for leaf,needle,aid,have in checks:
    readme=p(leaf+'/README.md'); target=link_for(readme,needle,aid); whole=target.read_text()
    assert len(re.findall('<a id="'+aid+'">',whole))==1
    section=whole.partition('<a id="'+aid+'">')[2].split('<a id=',1)[0]
    for token in have: assert token.lower() in section.lower(),(target,token,section[:250])
    print(f'{leaf}/ {needle} -> {target.name}#{aid} (1 hop), tokens {",".join(have)}')
def manifest(tree):
    return ''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.relative_to(tree).as_posix()+'\n' for f in sorted((x for x in tree.rglob('*') if x.is_file()),key=lambda f:f.relative_to(tree).as_posix())).encode()
first=manifest(release); second=manifest(official)
assert first==second
(d/'audit3b_final_tree.sha256').write_bytes(first)
lines=(row.split('  ',1) for row in first.decode().splitlines())
table=('path\tsha256\n'+''.join(path+'\t'+digest+'\n' for digest,path in lines)).encode()
(d/'audit3b_final_tree.tsv').write_bytes(table)
print('path/sha256 TSV',hashlib.sha256(table).hexdigest())
print(datetime.now(timezone.utc).isoformat(),len(first.splitlines()),'files (release == formal)',hashlib.sha256(first).hexdigest(),release,official)
