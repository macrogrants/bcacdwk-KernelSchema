#include <cute/arch/config.hpp>
extern "C" __device__ __constant__ unsigned r15_gate_word = 0u
#ifdef CUTLASS_ARCH_MMA_SM103_SUPPORTED
 | (1u << 0)
#endif
#ifdef CUTLASS_ARCH_MMA_SM103_ENABLED
 | (1u << 1)
#endif
#ifdef CUTLASS_ARCH_MMA_SM103A_ENABLED
 | (1u << 2)
#endif
#ifdef CUTLASS_ARCH_MMA_SM103F_ENABLED
 | (1u << 3)
#endif
#ifdef CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ULTRA_ENABLED
 | (1u << 4)
#endif
#ifdef CUTE_ARCH_TCGEN05_TMEM_STAT_ENABLED
 | (1u << 5)
#endif
#ifdef CUTE_ARCH_FLOAT2_MATH_ENABLED
 | (1u << 6)
#endif
;
