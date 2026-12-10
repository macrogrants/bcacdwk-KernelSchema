"""Editorial check. Compare every host CuTe offset to the scalar portable example."""
from pathlib import Path
import argparse
import runpy
import subprocess
import tempfile

p=argparse.ArgumentParser()
p.add_argument('include', type=Path)
p.add_argument('examples', type=Path)
opts=p.parse_args()
offset=runpy.run_path(str(opts.examples/'layout/scale_layout.py'))['scale_offset']
cu='''#include <cute/tensor.hpp>
#include <cutlass/detail/sm103_blockscaled_layout.hpp>
#include <cutlass/float8.h>
#include <cstdio>
int main() {
  using Config = cutlass::detail::Sm103BlockScaledConfig<16>;
  auto shape = cute::make_shape(128,256,64,1);
  auto a = Config::tile_atom_to_shape_SFA(shape);
  auto b = Config::tile_atom_to_shape_SFB(shape);
  for(int r=0; r<128; ++r) for(int k=0; k<64; ++k) std::printf("%d ",int(a(r,k,0)));
  for(int r=0; r<256; ++r) for(int k=0; k<64; ++k) std::printf("%d ",int(b(r,k,0)));
  std::printf("\\n%d %d\\n",int(cute::cosize(a)),int(cute::cosize(b)));
  for(float scale : {0x1p-9f,0x1p-12f,0x1p9f}) std::printf("%.9g ",float(cutlass::float_ue4m3_t(scale)));
}'''
with tempfile.TemporaryDirectory(prefix='actual scale layout ') as td:
    w=Path(td)
    (w/'oracle.cu').write_text(cu)
    subprocess.run(['nvcc','-std=c++17','-I'+str(opts.include.resolve()),'oracle.cu','-o','oracle'],cwd=w,check=True)
    result=subprocess.check_output([str(w/'oracle')],cwd=w,text=True)
points,capacity,converted=result.splitlines()
expected=[offset(r,k) for rows in (128,256) for r in range(rows) for k in range(64)]
assert list(map(int,points.split()))==expected
assert capacity=='512 1024' and list(map(float,converted.split()))==[2**-9,0,448]
print('CuTe host coordinates matched',len(expected),'physical UE4M3 cosizes',capacity)
print('float UE4M3 round trip for 2^-9, 2^-12, 2^9:',converted)
