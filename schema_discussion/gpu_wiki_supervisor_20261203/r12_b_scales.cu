#include <cmath>
#include <cstdio>
#include <cutlass/float8.h>

// Public synthetic scale pairs. Duplicate one logical /32 group into its two /16 groups.
int main() {
  for (int e : {-12, -9, -6, 0, 8, 9}) {
    float input = std::ldexp(1.0f, e);
    cutlass::float_ue4m3_t encoded(input);
    float decoded = static_cast<float>(encoded);
    std::printf("%d\t%.10g\t%u\t%.10g\t%d\n", e, input, unsigned(encoded.raw()), decoded, input == decoded);
  }
}
