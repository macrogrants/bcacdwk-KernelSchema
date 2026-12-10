#include <type_traits>
#include <cutlass/epilogue/collective/collective_builder.hpp>
#include <cutlass/epilogue/fusion/operations.hpp>
using cute::Shape; using cute::_128; using cute::_64; using cute::_1;
namespace ec = cutlass::epilogue::collective;
namespace ep = cutlass::epilogue;
using E = cutlass::half_t;
using Row = cutlass::layout::RowMajor;
using Tile = Shape<_128,_128,_64>;
using Cluster = Shape<_1,_1,_1>;
using Fusion = ep::fusion::LinearCombination<E,float,E,float>;
template<class S> using Policy = typename ec::CollectiveBuilder<
    cutlass::arch::Sm90, cutlass::arch::OpClassTensorOp, Tile, Cluster,
    ec::EpilogueTileAuto, float, float, E, Row, 8, E, Row, 8, S, Fusion>::CollectiveOp;
static_assert(std::is_same_v<Policy<ec::EpilogueScheduleAuto>,Policy<ep::NoSmemWarpSpecialized>>);
static_assert(ec::detail::is_aligned<E,8,E,8>());
static_assert(!ec::detail::is_aligned<E,8,E,4>());
static_assert(ec::detail::is_aligned<void,1,E,8>());
int main(){}
