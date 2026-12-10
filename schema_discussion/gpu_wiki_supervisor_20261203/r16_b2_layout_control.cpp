#include <cassert>
#include <iostream>
#include <cute/tensor.hpp>
int main() {
  using namespace cute;
  auto shape = make_shape(Int<2>{}, Int<3>{});
  auto tight = make_layout(shape, make_stride(Int<1>{}, Int<2>{}));
  auto padded = make_layout(shape, make_stride(Int<1>{}, Int<4>{}));
  int cells[10]{};
  auto tensor = make_tensor(cells + 0, padded);
  auto alias = tensor;
  alias(1, 2) = 19;
  auto id = make_identity_tensor(shape);
  auto coord = id(1, 2);
  assert(int(size(tight)) == 6 && int(size(padded)) == 6);
  assert(int(cosize(tight)) == 6 && int(cosize(padded)) == 10);
  assert(int(tight(1,2)) == 5 && int(padded(1,2)) == 9);
  assert(tensor(1,2) == 19 && cells[9] == 19);
  assert(get<0>(coord) == 1 && get<1>(coord) == 2);
  std::cout << "size=6,6 cosize=6,10 offset=5,9 shared_backing=19 identity=(1,2)\n";
}
