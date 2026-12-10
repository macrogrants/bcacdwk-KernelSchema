# PORTABLE · 读具名调用的输入（4）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-19c634dd5f9b3b"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_sparse_multistage.h 第 477 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L477)

<a id="read-a8161942ad391c"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_blas3_multistage.h 第 501 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L501)

<a id="read-32d7a0a558665f"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [b2b_mma_multistage_smem_accumulator.h 第 532 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L532)

<a id="read-7ef80fac39de4a"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [b2b_mma_multistage.h 第 509 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L509)

<a id="read-c80d23c2a67015"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_planar_complex_multistage.h 第 482 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L482)

<a id="read-c09852b54a3b56"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_softmax_mainloop_fusion_multistage.h 第 561 行等 4 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L561)

<a id="read-a70ba6bfd87cff"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_multistage.h 第 489 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_multistage.h#L489)

<a id="read-823eee146556a4"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [b2b_implicit_gemm_multistage_smem_accumulator.h 第 480 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L480)

<a id="read-ee0016f0b931ee"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_multistage.h 第 489 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_multistage.h#L489)

<a id="read-7f53067d8870b1"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_blas3_multistage.h 第 501 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L501)

<a id="read-2a324103554771"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_softmax_mainloop_fusion_multistage.h 第 561 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L561)

<a id="read-37fba9760f64d3"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_multistage.h 第 489 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_multistage.h#L489)

<a id="read-58a2558f1aa2c4"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [implicit_gemm_multistage.h 第 359 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L359)

<a id="read-f99c0436c0948e"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_with_reduction_multistage.h 第 385 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L385)

<a id="read-a6c6038fda6c1e"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_planar_complex_multistage.h 第 482 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L482)

<a id="read-ac1d9fcabfd07c"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `KT::Stages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `KT::Stages - 3 - WaitIndex_t::value`。 [fused_moe_kernel_routine.cuh 第 272 行等 6 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_routine.cuh#L272)

<a id="read-ec391ef6d79382"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `kBufferCount - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [gemv_blockscaled.h 第 371 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L371)

<a id="read-a9e19238c948fb"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `kBufferCount - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [gemv_blockscaled.h 第 371 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L371)

<a id="read-8202fbb8f260a7"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `kNumStagesConcurrentLoad - 1`。 [custom_mma_multistage.h 第 541 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L541)

<a id="read-986bc9c1ae628c"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `kNumStagesConcurrentLoad - 1`。 [custom_mma_multistage.h 第 541 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_multistage.h#L541)

<a id="read-3bb0244a6371db"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `kStage - 1`。 [group_gemm_fp8_scatter.cu 第 256 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L256)

<a id="read-a0b1290b6fbeb9"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `kStage - 1`。 [group_gemm_fp8.cu 第 180 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L180)

<a id="read-382d106d3a838a"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `kStage - 2`。 [hgemm_mma_stage_tn_cute.cu 第 118 行等 2 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L118)

<a id="read-83079e72c8189a"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `IntTupleA const& a, IntTupleB const& b`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<I>(a), get<I>(b)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `u, t`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `t, u`。 [int_tuple.hpp 第 750 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/int_tuple.hpp#L750)

<a id="read-d244c9024bde12"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `IntTupleA const& a, IntTupleB const& b`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<I>(a), get<I>(b)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `u, t`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `t, u`。 [int_tuple.hpp 第 697 行等 6 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/int_tuple.hpp#L697)

<a id="read-6716bced834f26"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `IntTupleA const& a, IntTupleB const& b`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<I>(a), get<I>(b)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `u, t`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `t, u`。 [int_tuple.hpp 第 750 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L750)

<a id="read-edf6e7ffe80cc1"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `IntTupleA const& a, IntTupleB const& b`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<I>(a), get<I>(b)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `u, t`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `t, u`。 [int_tuple.hpp 第 691 行等 6 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L691)

<a id="read-69eaff916d5f59"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `c, shape_S`。 [tiled_copy_if.cu 第 70 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/tiled_copy_if.cu#L70)

<a id="read-65948c446ddd7b"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `c, shape_S`。 [tiled_copy_if.cu 第 70 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy_if.cu#L70)

<a id="read-b53a32126eb164"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord, shape(params.src)`。 [filter_format_transformer.hpp 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L212)

<a id="read-faf07cecb82cae"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord, shape(params.src)`。 [filter_format_transformer.hpp 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L212)

<a id="read-ee308fc8c5982c"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord_v(i), problem_shape`。 [visitor_load.hpp 第 268 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L268)

<a id="read-dd370018459391"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord_v(i), problem_shape`。 [visitor_load.hpp 第 280 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L280)

<a id="read-b92b95452fb9e7"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord_v(i), problem_shape`。 [visitor_load.hpp 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L280)

<a id="read-59dca60194b301"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord_v(i), problem_shape`。 [visitor_load.hpp 第 280 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L280)

<a id="read-506a6cf9375acb"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord_v(i), problem_shape`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord, problem_shape`。 [visitor_store.hpp 第 146 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L146)

<a id="read-2ece5802b60f8c"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord_v(i), problem_shape`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord, problem_shape`。 [visitor_store.hpp 第 140 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L140)

<a id="read-30ebc79456eab3"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord_v(i), problem_shape`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `coord, problem_shape`。 [visitor_store.hpp 第 146 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L146)

<a id="read-e17c7818317c74"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<0>(tCcA(i)), m_residue`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<0>(tCcB(i)), n_residue`。 [gemm.hpp 第 617 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/gemm.hpp#L617)

<a id="read-73c6c0482581bc"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `pre_(0), shape(A)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `gCPre(warpid), shape(C)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `pre_(NumElemPerThread - 1), shape(A)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `pre_A(coords...), shape(A)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `pre_B(coords...), shape(A)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `gCPre(elem_index1), shape(C)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `gCPre(elem_index2), shape(C)`。 [hgemv_cute.cu 第 91 行等 8 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L91)

<a id="read-cf055dec589113"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `repeat_like(residue_cD, _0{}), residue_cD`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcD(i), residue_tCcD`。 [default_epilogue.hpp 第 225 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L225)

<a id="read-62ad78daf3bd58"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `repeat_like(residue_cD, _0{}), residue_cD`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcD(i), residue_tCcD`。 [default_epilogue.hpp 第 225 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L225)

<a id="read-c6549364a07f8d"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcC(i), shape(g_c_tensor)`。 [cooperative_gemm_common.hpp 第 328 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L328)

<a id="read-3fac8d77e73585"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcC(i), shape(g_c_tensor)`。 [cooperative_gemm_common.hpp 第 328 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L328)

<a id="read-d61be6848a20fe"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcC(i), shape(g_c_tensor)`。 [cooperative_gemm_common.hpp 第 326 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L326)

<a id="read-440d7260908109"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcC(i), shape(sC)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<0>(tCcA(_,_,Int<0>{})(i)), shape<0>(sA)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<0>(tCcB(_,_,Int<0>{})(i)), shape<0>(sB)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcA(i,m,0)), shape<1>(sA)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcB(i,n,0)), shape<1>(sB)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcA(i,m,k_next)), shape<1>(sA)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcB(i,n,k_next)), shape<1>(sB)`。 [cooperative_gemm.hpp 第 92 行等 7 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L92)

<a id="read-ae3090bae0b780"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcC(i), shape(sC)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<0>(tCcA(_,_,Int<0>{})(i)), shape<0>(sA)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<0>(tCcB(_,_,Int<0>{})(i)), shape<0>(sB)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcA(i,m,0)), shape<1>(sA)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcB(i,n,0)), shape<1>(sB)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcA(i,m,k_next)), shape<1>(sA)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcB(i,n,k_next)), shape<1>(sB)`。 [cooperative_gemm.hpp 第 92 行等 7 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L92)

<a id="read-f37cc8c2a8eb16"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcC(i), shape(sC)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<0>(tCcA(_,_,Int<0>{})(i)), shape<0>(sA)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<0>(tCcB(_,_,Int<0>{})(i)), shape<0>(sB)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcA(i,m,0)), shape<1>(sA)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcB(i,n,0)), shape<1>(sB)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcA(i,m,k_next)), shape<1>(sA)`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `get<1>(tCcB(i,n,k_next)), shape<1>(sB)`。 [cooperative_gemm.hpp 第 92 行等 7 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L92)

<a id="read-5824e11cbbb5f4"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcD(i), make_coord(get<0>(residue_mnk), get<1>(residue_mnk))`。 [epilogue_tensor_broadcast.hpp 第 248 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L248)

<a id="read-35245d7dad0d7c"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcD(i), make_coord(get<0>(residue_mnk), get<1>(residue_mnk))`。 [default_epilogue.hpp 第 211 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L211)

<a id="read-0121d64134a63e"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcD(i), make_coord(get<0>(residue_mnk), get<1>(residue_mnk))`。 [epilogue_tensor_broadcast.hpp 第 250 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L250)

<a id="read-5b1f5921026b14"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcD(i), make_coord(get<0>(residue_mnk), get<1>(residue_mnk))`。 [epilogue_tensor_broadcast.hpp 第 250 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L250)

<a id="read-378bc27a24394d"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcD(i), make_shape(M,N)`。 [default_epilogue_array.hpp 第 261 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L261)

<a id="read-e1568286c22be5"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcD(i), make_shape(M,N)`。 [default_epilogue.hpp 第 219 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L219)

<a id="read-a0e626301dd9e4"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tCcD(i), make_shape(M,N)`。 [default_epilogue_array.hpp 第 261 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L261)

<a id="read-38d342e90e3e82"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tDcC(t), shape(mC)`。 [tgv_gemm.cuh 第 735 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L735)

<a id="read-5c56677c51645c"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tSR_cD_mn(0, m, n), make_coord(get<0>(residue_mnk), get<1>(residue_mnk))`。 [epilogue_moe_finalize.hpp 第 352 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L352)

<a id="read-8c4b437f47c61c"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `ComposedLayout<A, O, B> const& a, Tiler                 const& b`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `a.layout_b(), b`。 [layout_composed.hpp 第 484 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout_composed.hpp#L484)

<a id="read-de3e61986c702d"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `ComposedLayout<A, O, B> const& a, Tiler                 const& b`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `a.layout_b(), b`。 [layout_composed.hpp 第 484 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout_composed.hpp#L484)

<a id="read-e4e0ddbd38d987"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `ComposedLayout<A, O, B> const& a, Tiler                 const& b`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `a.layout_b(), b`。 [layout_composed.hpp 第 474 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout_composed.hpp#L474)

<a id="read-77754585c9ea84"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `ComposedLayout<A, O, B> const& a, Tiler                 const& b`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `a.layout_b(), b`。 [layout_composed.hpp 第 484 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout_composed.hpp#L484)

<a id="read-c0f41a1130513f"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `Layout<LShape, LStride> const& layout, Tiler                  const& tiler`。 [layout.hpp 第 1414 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1414)

<a id="read-6c6100ea297591"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `Layout<LShape, LStride> const& layout, Tiler                  const& tiler`。 [layout.hpp 第 1635 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1635)

<a id="read-bf47f7fa3b22eb"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `Layout<LShape, LStride> const& layout, Tiler                  const& tiler`。 [layout.hpp 第 1582 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1582)

<a id="read-b40fb228eef274"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `Layout<LShape, LStride> const& layout, Tiler                  const& tiler`。 [layout.hpp 第 1635 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1635)

<a id="read-764ff9a9be6f58"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `Tensor    && tensor, Tiler const& tiler`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `tensor.layout(), tiler`。 [tensor_impl.hpp 第 961 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L961)

<a id="read-84509fc165610f"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `Tensor    && tensor, Tiler const& tiler`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `tensor.layout(), tiler`。 [tensor_impl.hpp 第 961 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L961)

<a id="read-96856654d93568"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `Tensor    && tensor, Tiler const& tiler`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `tensor.layout(), tiler`。 [tensor_impl.hpp 第 953 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L953)

<a id="read-7019c1858bbe3d"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `Tensor    && tensor, Tiler const& tiler`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `tensor.layout(), tiler`。 [tensor.hpp 第 826 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tensor.hpp#L826)

<a id="read-d9cb4189ecc3bf"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gC, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gBias, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gScale, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `cD, EpilogueTile{}`。 [epilogue_moe_finalize.hpp 第 251 行等 5 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L251)

<a id="read-b60300638f355e"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `sV, tile`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sVt, vtile`。 [utils.cuh 第 479 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L479)

<a id="read-555e1b4df5fc1b"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `ComposedLayout<A, O, B> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout.layout_b()`。 [layout_composed.hpp 第 426 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout_composed.hpp#L426)

<a id="read-4ddec5170cb5f7"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `ComposedLayout<A, O, B> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout.layout_b()`。 [layout_composed.hpp 第 426 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout_composed.hpp#L426)

<a id="read-48d52da8c58848"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `ComposedLayout<A, O, B> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout.layout_b()`。 [layout_composed.hpp 第 416 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout_composed.hpp#L416)

<a id="read-99640b251d48bf"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `ComposedLayout<A, O, B> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout.layout_b()`。 [layout_composed.hpp 第 426 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout_composed.hpp#L426)

<a id="read-6e27946dec2de8"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `ComposedLayout<Swizzle<B, M, S>, Offset, Layout> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout.layout_b()`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Swizzle<B, M, S> const& sw`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `T const& t`。 [swizzle_layout.hpp 第 359 行等 5 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/swizzle_layout.hpp#L359)

<a id="read-8b95872df4c906"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `ComposedLayout<Swizzle<B, M, S>, Offset, Layout> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout.layout_b()`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Swizzle<B, M, S> const& sw`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `T const& t`。 [swizzle_layout.hpp 第 364 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle_layout.hpp#L364)

<a id="read-809b8483125f13"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `ComposedLayout<Swizzle<B, M, S>, Offset, Layout> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout.layout_b()`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Swizzle<B, M, S> const& sw`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `T const& t`。 [swizzle_layout.hpp 第 364 行等 5 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle_layout.hpp#L364)

<a id="read-b96862fc1adce2"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `ComposedLayout<Swizzle<B, M, S>, Offset, Layout> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout.layout_b()`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Swizzle<B, M, S> const& sw`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `T const& t`。 [swizzle_layout.hpp 第 357 行等 5 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle_layout.hpp#L357)

<a id="read-8d752d1df38756"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Layout<Shape, Stride> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Underscore const& _`。 [layout.hpp 第 1183 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1183)

<a id="read-82b47b4e38b81d"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Layout<Shape, Stride> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Underscore const& _`。 [layout.hpp 第 1324 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1324)

<a id="read-49d5f97b7352d0"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Layout<Shape, Stride> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Underscore const& _`。 [layout.hpp 第 1289 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1289)

<a id="read-b0c82ab1ec5576"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Layout<Shape, Stride> const& layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `Underscore const& _`。 [layout.hpp 第 1324 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1324)

<a id="read-e3e48f4975b655"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout_asC`。 [kernels.cuh 第 410 行等 4 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L410)

<a id="read-23738aeb15d405"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout`。 [inverse_left.cpp 第 50 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/inverse_left.cpp#L50)

<a id="read-83f864d578853f"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout`。 [inverse_left.cpp 第 50 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/inverse_left.cpp#L50)

<a id="read-8afb97e614588e"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `layout`。 [inverse_left.cpp 第 48 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/inverse_left.cpp#L48)

<a id="read-a205734f254de3"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tile2mma`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `data_layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tile2data`。 [copy_atom.hpp 第 459 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L459)

<a id="read-1209b560e67a6e"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tile2mma`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `data_layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tile2data`。 [copy_atom.hpp 第 479 行等 3 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_atom.hpp#L479)

<a id="read-85f40e78c98cef"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tile2mma`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `data_layout`。 为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tile2data`。 [copy_atom.hpp 第 479 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L479)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
