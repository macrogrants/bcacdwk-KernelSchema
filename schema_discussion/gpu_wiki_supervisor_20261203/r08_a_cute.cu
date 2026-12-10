// Compile-only entry points. A host caller would have to supply valid SMEM/TMEM descriptors,
// arrange a live CTA pair where required and wait for the asynchronous work before releasing memory.
#include <cute/arch/mma_sm100_umma.hpp>
#include <cutlass/numeric_types.h>

using Data = cutlass::float_e2m1_t;
using S8 = cutlass::float_ue8m0_t;
using S4 = cutlass::float_ue4m3_t;
constexpr auto K = cute::UMMA::Major::K;

template <class Op>
__device__ void issue(uint64_t a, uint64_t b, uint32_t dst, uint32_t accum,
                      uint64_t idesc, uint32_t sfa, uint32_t sfb) {
  Op::fma(a, b, dst, accum, idesc, sfa, sfb);
}

extern "C" __global__ void vs16(uint64_t a, uint64_t b, uint32_t dst,
                                uint32_t accum, uint64_t idesc, uint32_t sfa, uint32_t sfb) {
  using Op = cute::SM103::SM103_MXF4_ULTRA_SS_VS<Data,Data,float,S4,128,128,16,K,K>;
  issue<Op>(a,b,dst,accum,idesc,sfa,sfb);
}
extern "C" __global__ void vs32(uint64_t a, uint64_t b, uint32_t dst,
                                uint32_t accum, uint64_t idesc, uint32_t sfa, uint32_t sfb) {
  using Op = cute::SM103::SM103_MXF4_ULTRA_SS_VS<Data,Data,float,S8,128,128,32,K,K>;
  issue<Op>(a,b,dst,accum,idesc,sfa,sfb);
}
extern "C" __global__ void vs32_pair(uint64_t a, uint64_t b, uint32_t dst,
                                     uint32_t accum, uint64_t idesc, uint32_t sfa, uint32_t sfb) {
  using Op = cute::SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS<Data,Data,float,S8,256,128,32,K,K>;
  issue<Op>(a,b,dst,accum,idesc,sfa,sfb);
}
extern "C" __global__ void packed_add(uint64_t a, uint64_t b, uint64_t* out) {
  uint64_t result;
  asm("add.rn.f32x2 %0,%1,%2;" : "=l"(result) : "l"(a),"l"(b));
  out[threadIdx.x] = result;
}
