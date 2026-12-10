#include <cstdio>
#include <cute/tensor.hpp>
#include <cutlass/detail/sm103_blockscaled_layout.hpp>

int main() {
  using SF = cutlass::detail::Sm103BlockScaledConfig<16>;
  for (int k : {64, 80, 128}) {
    auto shape = cute::make_shape(128, 256, k, 2);
    auto a = SF::tile_atom_to_shape_SFA(shape);
    auto b = SF::tile_atom_to_shape_SFB(shape);
    std::printf("M=128 N=256 K=%d L=2 SFA cosize=%d nonbroadcast_size=%d SFB cosize=%d nonbroadcast_size=%d\n",
        k, int(cute::cosize(a)), int(cute::size(cute::filter_zeros(a))),
        int(cute::cosize(b)), int(cute::size(cute::filter_zeros(b))));
    std::printf("A(0,0,1)=%d B(0,0,1)=%d B(128,0,0)=%d\n",
      int(a(0,0,1)),int(b(0,0,1)),int(b(128,0,0)));
    if (k > 64) {
      std::printf("A(0,64,0)=%d B(128,64,0)=%d\n", int(a(0,64,0)), int(b(128,64,0)));
    }
  }
}
