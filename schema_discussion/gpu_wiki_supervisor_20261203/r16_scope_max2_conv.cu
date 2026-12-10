#include <cstdio>
#include <cute/tensor.hpp>
#include <cutlass/conv/convnd_problem_shape.hpp>

template<cutlass::conv::Operator Op>
void show(const char* name) {
  using Problem = cutlass::conv::ConvProblemShape<Op, 2>;
  using E = typename Problem::TensorExtent;
  using S = typename Problem::SpatialExtent;
  Problem p(cutlass::conv::Mode::kCrossCorrelation, E{2,5,7,3}, E{11,3,2,3},
            S{0,0}, S{0,0}, S{1,1}, S{1,1}, 1);
  std::printf("%s ", name);
  cute::print(p.shape_A); std::printf(" "); cute::print(p.shape_B);
  std::printf(" "); cute::print(p.shape_C); std::printf(" -> ");
  cute::print(p.get_shape_A()); std::printf(" "); cute::print(p.get_shape_B());
  std::printf(" "); cute::print(p.get_shape_C()); std::printf("\n");
}

int main() {
  show<cutlass::conv::Operator::kFprop>("fprop");
  show<cutlass::conv::Operator::kDgrad>("dgrad");
  show<cutlass::conv::Operator::kWgrad>("wgrad");
}
