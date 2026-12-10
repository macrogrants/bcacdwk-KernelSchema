"""Compile only. Extract these public, fixed headers into a temporary directory."""
import hashlib
import io
import re
import subprocess
import tarfile
import tempfile
from pathlib import Path
from r16_scope_max1_select import D, POOL, locks, CCCL, dump

CUTLASS = 'reference-projects/cutlass'
LEGACY = 'reference-projects/LeetCUDA/HGEMM/third-party/cutlass'
MASK = r"""
#include <cuda/warp>
#include <cuda/std/type_traits>
using Mask = cuda::device::lane_mask;
static_assert(!cuda::std::is_convertible_v<unsigned, Mask>);
__global__ void choose(unsigned *out) {
  unsigned lane = threadIdx.x & 31;
  if (lane >= 21) return;
#ifdef BAD
  Mask implicit = 7u;
  out[lane] = implicit.value();
#else
  auto active = Mask::all_active();
  auto lower = Mask::all_less();
  out[lane] = (active & lower).value();
#endif
}
"""
RETAG = r"""
#include <thrust/iterator/retag.h>
#include <thrust/execution_policy.h>
#include <thrust/device_ptr.h>
#include <type_traits>
#include <utility>
struct Region : thrust::device_execution_policy<Region> {};
struct Other {};
using Ptr = thrust::device_ptr<int>;
using Tagged = decltype(thrust::retag<Region>(std::declval<Ptr>()));
static_assert(std::is_same_v<thrust::iterator_system_t<Tagged>, Region>);
#ifdef BAD
using Unrelated = decltype(thrust::retag<Other>(std::declval<Ptr>()));
#endif
"""
SCALE = r"""
#include "cute/tensor.hpp"
#include "cutlass/gemm/collective/collective_builder.hpp"
using namespace cute;
using namespace cutlass;
using namespace cutlass::gemm;
using T = cutlass::float_e4m3_t;
using ReviewTile = Shape<_128,_128,_128>;
using Cluster = Shape<_1,_2,_1>;
#ifdef OLD
using LayoutA = layout::RowMajor;
using LayoutB = layout::ColumnMajor;
using Schedule = KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum<0,1>;
#else
#include "cutlass/detail/blockwise_scale_layout.hpp"
using ScaleA = cutlass::detail::Sm90BlockwiseScaleConfig<128,1,128>;
#ifdef BAD
using ScaleB = cutlass::detail::Sm90BlockwiseScaleConfig<128,1,64>;
#else
using ScaleB = ScaleA;
#endif
using LayoutA = cute::tuple<layout::RowMajor,decltype(ScaleA::deduce_layoutSFA())>;
using LayoutB = cute::tuple<layout::ColumnMajor,decltype(ScaleB::deduce_layoutSFB())>;
using Schedule = KernelTmaWarpSpecializedCooperativeFP8Blockwise;
#endif
#ifdef FIXED_STAGES
using Stages = collective::StageCount<3>;
#else
using Stages = collective::StageCountAutoCarveout<0>;
#endif
using Builder = collective::CollectiveBuilder<
   arch::Sm90, arch::OpClassTensorOp, T, LayoutA, 16, T, LayoutB, 16,
   float, ReviewTile, Cluster, Stages, Schedule>;
static_assert(Builder::ScaleGranularityM == 128 && Builder::ScaleGranularityN == 1);
#ifndef OLD
static_assert(Builder::ScaleGranularityK == 128);
#endif
"""

def extract(root,repo,paths):
    data=subprocess.check_output(['git','-C',str(POOL/repo),'archive',locks[repo],*paths])
    with tarfile.open(fileobj=io.BytesIO(data)) as t:t.extractall(root,filter='data')


def main():
    version=subprocess.check_output(['nvcc','--version'],text=True).splitlines()[-1].strip()
    results=[]
    with tempfile.TemporaryDirectory() as tmp:
        base=Path(tmp)
        for repo in (CCCL, CUTLASS, LEGACY):
            root=base/repo.replace('/','_')
            root.mkdir()
            subs=['libcudacxx/include','thrust/thrust','cub/cub'] if repo==CCCL else ['include']
            extract(root,repo,subs)
            if repo==CCCL:
                tests=[('lane-positive',MASK,[],0,'activemask.b32','lanemask_lt'),('lane-implicit',MASK,['-DBAD'],1,'no suitable constructor',''),
                       ('related-tag',RETAG,[],0,'',''),('unrelated-tag',RETAG,['-DBAD'],1,'retag','')]
                includes=['libcudacxx/include','thrust','cub']; arch='sm_80'
            elif repo==CUTLASS:
                tests=[('layout-scale-positive',SCALE,[],0,'',''),('explicit-3-stages',SCALE,['-DFIXED_STAGES'],1,'compute_stage_count_with_blockwise_scale',''),('unequal-SF-K',SCALE,['-DBAD'],1,'SFA and SFB must have equivalent SF vector sizes along K','')]
                includes=['include'];arch='sm_90a'
            else:
                tests=[('schedule-zero-M',SCALE,['-DOLD'],0,'','')]
                includes=['include'];arch='sm_90a'
            for name,src,defs,expected,pattern,more in tests:
                srcfile=root/(name+'.cu');out=root/(name+'.ptx')
                srcfile.write_text(src)
                cmd=['nvcc','-std=c++17','--expt-relaxed-constexpr','-arch='+arch]+['-I'+str(root/d) for d in includes]+defs+['-ptx',str(srcfile),'-o',str(out)]
                proc=subprocess.run(cmd,capture_output=True,text=True)
                output=(proc.stderr+'\n'+proc.stdout) if proc.returncode else out.read_text()
                success=((proc.returncode==0)==(expected==0)) and all(p in output for p in (pattern,more) if p)
                lines=[t.strip().replace(str(root),'$LOCK') for t in output.splitlines()
                       if ('error' in t.lower() and ('(' in t or ':' in t)) or (pattern and pattern in t) or (more and more in t)]
                results.append((repo,locks[repo],name,version,arch,','.join(defs),hashlib.sha256(src.encode()).hexdigest(),proc.returncode,int(success),' | '.join(lines[:3])[:520]))
                print(name,proc.returncode,success,' | '.join(lines[:2])[:260],flush=True)
    dump('probe.tsv','repo fixed_commit control compiler target defines snippet_sha256 actual_exit expected_outcome_verified diagnostic_or_static_PTX',results)
    assert all(r[-2] for r in results)
if __name__=='__main__':main()
