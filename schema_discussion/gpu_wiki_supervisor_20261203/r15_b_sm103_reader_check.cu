#include "cutlass/gemm/collective/collective_builder.hpp"
#include "cutlass/gemm/group_array_problem_shape.hpp"
#include <cassert>
#include <cstdio>

namespace cg = cutlass::gemm;
#ifdef DYNAMIC_PAYLOAD
using Payload = cutlass::type_erased_dynamic_float4_t;
#else
using Payload = cutlass::float_e2m1_t;
#endif
using Scale = cutlass::float_ue8m0_t;
using Pair = cute::tuple<Payload, Scale>;
using A = cutlass::layout::RowMajor;
using B = cutlass::layout::ColumnMajor;
#ifdef USE_VS16
using Schedule1 = cg::KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103;
using ScheduleArray = cg::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103;
#else
using Schedule1 = cg::KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103;
using ScheduleArray = cg::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103;

#endif

template<int N, class LayoutA, class LayoutB, class Schedule>
using Main = typename cg::collective::CollectiveBuilder<
    cutlass::arch::Sm103, cutlass::arch::OpClassBlockScaledTensorOp,
    Pair, LayoutA, 32, Pair, LayoutB, 32, float,
    cute::Shape<cute::_128, cute::Int<N>, cute::Int<768>>,
    cute::Shape<cute::_2, cute::_2, cute::_1>,
    cg::collective::StageCountAutoCarveout<0>, Schedule>::CollectiveOp;

template<class M>
void stages(const char* name) {
    using P = typename M::DispatchPolicy;
    std::printf("%s %d %d %d %d\n", name, P::LoadABPipelineStageCount, P::LoadSFPipelineStageCount,
                P::Schedule::SchedulerPipelineStageCount, P::Schedule::AccumulatorPipelineStageCount);
}
int main() {
    using Dense = Main<128, A, B, Schedule1>;
    using Array = Main<128, A*, B*, ScheduleArray>;
    auto aligned = cute::make_shape(128, 128, 768);
    auto tail = cute::make_shape(128, 128, 769);
    typename Dense::Arguments args{};
    #ifdef DYNAMIC_PAYLOAD
    args.runtime_data_type_a = args.runtime_data_type_b = cute::UMMA::MXF4Format::E2M1;
    #endif
    auto ok = Dense::can_implement(aligned, args);
    auto unaligned = Dense::can_implement(tail, args);
    typename Array::Arguments ptr_args{};
    #ifdef DYNAMIC_PAYLOAD
    ptr_args.runtime_data_type_a = ptr_args.runtime_data_type_b = cute::UMMA::MXF4Format::E2M1;
    #endif
    decltype(aligned) values[] = {aligned,tail};
    cg::GroupProblemShape<decltype(aligned)> groups{2, nullptr,values};
    auto visible = Array::can_implement(groups,ptr_args);
    groups.host_problem_shapes = nullptr;
    auto unavailable = Array::can_implement(groups,ptr_args);
    std::printf("gates %d %d %d %d\n",ok,unaligned,visible,unavailable);
    assert(ok && !unaligned && !visible && unavailable);
    stages<Dense>("dense128");
    stages<Main<256,A,B,Schedule1>>("dense256");
    stages<Array>("ptr128");
}
