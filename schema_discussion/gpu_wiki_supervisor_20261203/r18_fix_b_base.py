from r18_fix_b_data import *
import tarfile
PROGRAM=['programming/cute-cpp/b300-blockscaled-gemm-layout.md','programming/cute-cpp/hopper-mma-operands.md']
PROF='profile/nsight-compute/nvidia-sm103/'
BF=PROF+'2025.4.0.0/b300-bf16-gemm.md';DEVICE='microbench/nvidia/B300/device-query.md'
PAGES=PROGRAM+[BF,DEVICE]+[PROF+'2026.1.1.0/b300-'+su+'-active-cycles.md' for su in SUITES]
ARCH=D/'r18_fix_b_before.tar.gz'
def archive():
 r17={r['path']:r['sha256'] for r in entries(D/'r17_final_path_sha256.tsv')}
 if not ARCH.exists():
  assert all(sha((W/p).read_bytes())==r17[p] for p in PAGES)
  with tarfile.open(ARCH,'w:gz') as f:
   for p in PAGES:f.add(W/p,arcname=p)
 with tarfile.open(ARCH) as f:return {p:f.extractfile(p).read().decode() for p in PAGES}
if __name__=='__main__':print(len(archive()))
