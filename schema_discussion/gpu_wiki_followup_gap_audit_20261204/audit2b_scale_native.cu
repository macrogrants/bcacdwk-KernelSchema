#include <cstdio>
#include <cstdint>
#include <cute/tensor.hpp>
#include <cutlass/detail/sm103_blockscaled_layout.hpp>

template<class Layout>
void check(const char* label, int rows, int k, Layout layout) {
  uint64_t sum = 0;
  for (int b = 0; b < 2; ++b)
    for (int r = 0; r < rows; ++r)
      for (int x = 0; x < k; ++x)
        sum = sum * 131 + uint64_t(layout(r, x, b));
  std::printf("%s k=%d stride=%d used_extent=%d total=%d hash=%016llx\n", label,
      k, int(layout(0,0,1)), int(cute::size(cute::filter_zeros(layout))),
      int(cute::cosize(layout)), (unsigned long long)sum);
}
int main() {
  using SF = cutlass::detail::Sm103BlockScaledConfig<16>;
  for (int k : {64,80,96,128}) {
    auto shape = cute::make_shape(128,256,k,2);
    check("SFA",128,k,SF::tile_atom_to_shape_SFA(shape));
    check("SFB",256,k,SF::tile_atom_to_shape_SFB(shape));
  }
}
