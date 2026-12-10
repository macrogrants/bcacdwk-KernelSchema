// Original example. The uint64_t input and output contain two independent FP32 bit patterns.
#include <cstdint>
#include <cute/layout.hpp>

extern "C" __global__ void packed_sum(std::uint64_t *out, std::uint64_t a,
                                     std::uint64_t b) {
  using namespace cute;
  constexpr auto layout = make_layout(make_shape(Int<3>{}, Int<4>{}),
                                      make_stride(Int<1>{}, Int<4>{}));
  static_assert(size(layout) == 12);
  static_assert(cosize(layout) == 15);
  // Run with one block and one thread, passing a valid device output pointer.
  std::uint64_t result;
  asm("add.rn.f32x2 %0, %1, %2;" : "=l"(result) : "l"(a), "l"(b));
  *out = result;
}
