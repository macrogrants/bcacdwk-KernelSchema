"""Freeze the supervisor-approved old CUTLASS/CuTe slice; the A ledger remains the sole owner of historical settlement."""
from r16_a2_core import *
def run():
    output=D/'r16_a2_old_B_handoff.tsv.gz'
    if output.exists():
        rs=list(rows(output.name));print('frozen',len(rs),'intervals',len({r['path'] for r in rs}),'files');return
    accepted=[]
    for r in rows('r16_a2_old_open.tsv.gz'):
        p=r['path'];f=Path(p).name
        take=('/nvidia/common/ref-docs/cutedsl/' in p and (f.startswith(('cutlass-','nvidia-cutedsl-')) or f in ('cutedsl-api-reference-guide.md','cutedsl-programming-model.md','cutedsl-inline-ptx-patterns.md','cutedsl-pipeline-patterns.md','cutedsl-gemm-allreduce-fusion.md'))) or ('/nvidia/blackwell/b200/ref-docs/' in p and ('colfax-blackwell-gemm-part' in f or f=='cutlass-python-blackwell-gemm-peak-performance.md')) or ('/nvidia/blackwell/ref-docs/cutedsl/' in p and f in ('blackwell-cutedsl-sm100.md','blackwell-gemm-tensor-memory.md'))
        if take:accepted.append((r['r13_line'],p,r['blob'],r['first'],r['last'],r['sha256'],r['shape'],r['heading']))
    save(output.name,'r13_line path blob first last sha256 shape heading',accepted);print(len(accepted),'intervals',len({r[1] for r in accepted}),'files')
if __name__=='__main__':run()
