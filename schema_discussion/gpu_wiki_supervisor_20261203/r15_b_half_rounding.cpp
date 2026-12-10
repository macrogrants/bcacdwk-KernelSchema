#include <cmath>
#include <cstdio>
#include "cutlass/half.h"

int main() {
  const float cases[] = {
    1.0f + std::ldexp(1.0f, -11), 1.0f + 3 * std::ldexp(1.0f, -11),
    std::ldexp(1.0f, -24), std::ldexp(1.0f, -25), 65504.0f, 65520.0f, -0.0f
  };
  const unsigned expected[] = {0x3c00, 0x3c02, 0x0001, 0x0000, 0x7bff, 0x7c00, 0x8000};
  for (int i=0; i<7; ++i) {
    cutlass::half_t h(cases[i]);
    std::printf("%04x %.9g\n", unsigned(h.raw()), static_cast<float>(h));
    if (h.raw()!=expected[i]) return 1;
  }
  return cutlass::half_t(2049).raw()!=0x6800 ||
         cutlass::half_t(2051u).raw()!=0x6802;
}
