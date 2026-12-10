#include <cutlass/epilogue/collective/collective_builder.hpp>
#include <cutlass/epilogue/fusion/operations.hpp>
#include <type_traits>

using Half = cutlass::half_t;
using Row = cutlass::layout::RowMajor;
namespace ep = cutlass::epilogue;
namespace ec = ep::collective;
using Fusion = ep::fusion::LinearCombination<Half, float, Half, float>;
struct CustomFusion : Fusion {};

template<class Schedule, int AlignC, int AlignD, class Op = Fusion>
using Built = typename ec::CollectiveBuilder<
    cutlass::arch::Sm90, cutlass::arch::OpClassTensorOp,
    cute::Shape<cute::_128,cute::_128,cute::_64>, cute::Shape<cute::_1,cute::_1,cute::_1>,
    ec::EpilogueTileAuto, float, float, Half, Row, AlignC, Half, Row, AlignD, Schedule, Op>::CollectiveOp;

#if PROBE == 0
static_assert(std::is_same_v<Built<ec::EpilogueScheduleAuto,8,8>, Built<ep::NoSmemWarpSpecialized,8,8>>);
static_assert(!std::is_same_v<Built<ep::TmaWarpSpecialized,8,8>, Built<ec::EpilogueScheduleAuto,8,8>>);
static_assert(ec::detail::is_aligned<void,1,Half,8>());
static_assert(ec::detail::is_aligned<Half,8,void,1>());
static_assert(!ec::detail::is_aligned<Half,4,Half,16>());
static_assert(cutlass::detail::get_output_alignment_bits<cutlass::float_e2m3_t>()==768);
#elif PROBE == 1
using CTooNarrow = Built<ep::TmaWarpSpecialized,4,16>;
#elif PROBE == 2
using DTooNarrow = Built<ep::TmaWarpSpecialized,8,4>;
#elif PROBE == 3
using AutoCustom = Built<ec::EpilogueScheduleAuto,8,8,CustomFusion>;
#endif
