# PORTABLE · 读具名调用的输入（3）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-91f51a2c748b0a"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `values.begin(), values.end(), output.begin(), is_odd<int>()`。 仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `values.begin(), values.end(), small_output.begin(), is_odd<int>()`。 [stream_compaction.cu 第 52 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/stream_compaction.cu#L52)

<a id="read-94047722080b8c"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `zipped_in, zipped_in + num_items, tabulate_out_it, select_op{select_every_nth}`。 [tabulate_output_iterator.cu 第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate_output_iterator.cu#L141)

<a id="read-d4746a7fa0c234"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `zipped_in_it, zipped_in_it + in.size(), zipped_out_it, predicate_op_wrapper_t<Pred>{if_predicate}`。 [catch2_test_device_select_flagged_if.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_flagged_if.cu#L42)

<a id="read-c04c45d8cc4694"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `CPBox{}`。 [test_tma.cu 第 46 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/test_tma.cu#L46)

<a id="read-ab63d375b80fe2"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `ComposedLayout<A, O, B> const& layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout.layout_b()`。模板选择 `Is...`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [layout_composed.hpp 第 274 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout_composed.hpp#L274)

<a id="read-8dcb9c0d74600a"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `ComposedLayout<A, O, B> const& layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout.layout_b()`。模板选择 `Is...`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [layout_composed.hpp 第 274 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout_composed.hpp#L274)

<a id="read-0c5923de2d78a8"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `ComposedLayout<A, O, B> const& layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout.layout_b()`。模板选择 `Is...`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [layout_composed.hpp 第 264 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout_composed.hpp#L264)

<a id="read-1955718969786b"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `ComposedLayout<A, O, B> const& layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout.layout_b()`。模板选择 `Is...`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [layout_composed.hpp 第 274 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout_composed.hpp#L274)

<a id="read-9ef291d8328458"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `ComposedLayout<Swizzle<B, M, S>, Offset, LayoutB> const& layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout.layout_b()`。模板选择 `Is...`。 [swizzle_layout.hpp 第 172 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/swizzle_layout.hpp#L172)

<a id="read-e1fbde8f1cc6f9"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `ComposedLayout<Swizzle<B, M, S>, Offset, LayoutB> const& layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout.layout_b()`。模板选择 `Is...`。 [swizzle_layout.hpp 第 172 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle_layout.hpp#L172)

<a id="read-396973b2379429"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `Layout<Shape, Stride> const& layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `declval<Layout>()`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `filter_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `tiler`。 [layout.hpp 第 664 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L664)

<a id="read-d8c94707f409dd"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `Layout<Shape, Stride> const& layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `declval<Layout>()`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `filter_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `tiler`。 [layout.hpp 第 664 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L664)

<a id="read-9c1fad5b287553"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `Layout<Shape, Stride> const& layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `declval<Layout>()`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `filter_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `tiler`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [layout.hpp 第 614 行等 5 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L614)

<a id="read-d90684b84280da"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `Layout<Shape, Stride> const& layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `declval<Layout>()`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `filter_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `tiler`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [layout.hpp 第 654 行等 5 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L654)

<a id="read-06f4e5d1bb3757"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutIn{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutScale{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `src(_, 0).layout()`。 [mixed_input_utils.hpp 第 324 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L324)

<a id="read-13b084d344bdb8"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutIn{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutScale{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `src(_, 0).layout()`。 [mixed_input_utils.hpp 第 769 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L769)

<a id="read-2d83bcaae5621c"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutIn{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutScale{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `src(_, 0).layout()`。 [mixed_input_utils.hpp 第 688 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L688)

<a id="read-bad8ce611915d0"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutA{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutB{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutCT{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutAS{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutBS{}`。 [kernels.cuh 第 248 行等 8 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L248)

<a id="read-1178f2b26f551b"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutQ{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutK{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutQ{}(_, _, 0)`。 [stem_kernels.cuh 第 728 行等 3 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_kernels.cuh#L728)

<a id="read-c9aab3b085e24c"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutQ{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutK{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutV{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutY{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutVT{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutQS{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutKSC{}`。 [kernels.cuh 第 257 行等 45 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/kernels.cuh#L257)

<a id="read-318142a87f3bc7"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutQ{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutY{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutQS{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutKS{}`。 [config.h 第 89 行等 11 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L89)

<a id="read-299db5d0fbd35f"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutX{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutY{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SLayoutXS{}`。 [config.h 第 102 行等 5 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L102)

<a id="read-78320bfc2980b7"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutA{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutB{}`。 [group_gemm_fp8_scatter.cu 第 97 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L97)

<a id="read-21a9c654de3495"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutA{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutB{}`。 [group_gemm_fp8.cu 第 47 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L47)

<a id="read-dcdfdb9f843ea7"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutA{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutB{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutAcc{}`。 [naive_ws_hgemm_sm8x.cu 第 71 行等 3 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L71)

<a id="read-358004b7892459"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutA{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutCT{}`。 [config.h 第 79 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L79)

<a id="read-ec76a2d8e88f30"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutA{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutC{}`。 [hgemm_mma_stage_tn_cute.cu 第 21 行等 3 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L21)

<a id="read-8d8b8f1cd4fc35"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `TensorEAtom{}`。 [sm1xx_sparse_config.inl 第 195 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L195)

<a id="read-c83b0eb6960b27"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `TensorEAtom{}`。 [sm1xx_sparse_config.inl 第 195 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L195)

<a id="read-498ba068b690a3"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `ZipLayout<Layouts...> const& layouts`。 [tensor_zip.hpp 第 298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_zip.hpp#L298)

<a id="read-bc0fc8eee6f63f"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `a_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `b_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `c_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `h_c_tensor.layout()`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `smem_a_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `smem_b_layout`。 [cooperative_gemm_common.hpp 第 68 行等 8 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/cooperative_gemm_common.hpp#L68)

<a id="read-d365872054eb00"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `a_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `b_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `c_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `h_c_tensor.layout()`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `smem_a_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `smem_b_layout`。 [cooperative_gemm_common.hpp 第 68 行等 8 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L68)

<a id="read-fbe71db9807c7e"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `a_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `b_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `c_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `h_c_tensor.layout()`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `smem_a_layout`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `smem_b_layout`。 [cooperative_gemm_common.hpp 第 68 行等 8 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/cooperative_gemm_common.hpp#L68)

<a id="read-502554bfc001f3"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `completed`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `result`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [complement.cpp 第 53 行等 7 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/complement.cpp#L53)

<a id="read-3f6109a6e589e0"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `completed`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `result`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [complement.cpp 第 51 行等 6 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/complement.cpp#L51)

<a id="read-ca96f3bc887d0f"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `completed`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `result`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [complement.cpp 第 53 行等 7 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/complement.cpp#L53)

<a id="read-8078ccbc1ecc62"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [vectorization_auto.cu 第 77 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/vectorization_auto.cu#L77)

<a id="read-f61fe5f0ba4077"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [vectorization_auto.cu 第 77 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/vectorization_auto.cu#L77)

<a id="read-092c721b5d0c80"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [tiled_cp_async_testbed.hpp 第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/tiled_cp_async_testbed.hpp#L109)

<a id="read-fc172998baa519"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout`。 [tiled_cp_async_testbed.hpp 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/tiled_cp_async_testbed.hpp#L109)

<a id="read-ab20b29d6a7df1"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout2`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout_in`。 [cooperative_copy.cu 第 102 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cooperative_copy.cu#L102)

<a id="read-8764965cdf0d65"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout2`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `gmem_layout_in`。 [cooperative_copy.cu 第 102 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L102)

<a id="read-ab85175bc7811f"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [print_tensor.hpp 第 52 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/util/print_tensor.hpp#L52)

<a id="read-3738a53c841088"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [print_tensor.hpp 第 52 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/print_tensor.hpp#L52)

<a id="read-629d27970c7090"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `layout`。 [print_tensor.hpp 第 52 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/print_tensor.hpp#L52)

<a id="read-bd22399aa2f417"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `slayout_q`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `slayout_logits`。 [stem_oam_gemm_dim128.cu 第 44 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_gemm_dim128.cu#L44)

<a id="read-6045356e2c3c8c"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 3>(SmemLayoutScale{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutIn{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutScale{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `src(_, 0).layout()`。 [mixed_input_utils.hpp 第 628 行等 5 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L628)

<a id="read-239328b8db23ba"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 3>(SmemLayoutScale{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutIn{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutScale{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `src(_, 0).layout()`。 [mixed_input_utils.hpp 第 628 行等 5 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L628)

<a id="read-00e63cccdb63a5"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 3>(SmemLayoutScale{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutIn{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `LayoutScale{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `src(_, 0).layout()`。 [mixed_input_utils.hpp 第 628 行等 5 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L628)

<a id="read-bb3f48015991b7"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `tensor.layout()`。 [gett.hpp 第 827 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L827)

<a id="read-0500d39521db0e"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `tensor.layout()`。 [gett.hpp 第 829 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L829)

<a id="read-9152cbc9e83736"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `tensor.layout()`。 [gett.hpp 第 829 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L829)

<a id="read-1dc1b47bff79ee"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `kNumStagesConcurrentLoad - 1`。 [mma_from_smem.h 第 931 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L931)

<a id="read-b5110dc556f39e"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `kNumStagesConcurrentLoad - 1`。 [mma_from_smem.h 第 931 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L931)

<a id="read-387051d0cc9901"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `kNumStagesConcurrentLoad - 1`。 [mma_from_smem.h 第 931 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L931)

<a id="read-41cb4125fdd7ca"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [b2b_mma_multistage_smem_accumulator.h 第 532 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L532)

<a id="read-dddcadda684a2b"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_layernorm_mainloop_fusion_multistage.h 第 665 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L665)

<a id="read-ac634e2e2df8b4"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_blas3_multistage.h 第 501 行等 4 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_blas3_multistage.h#L501)

<a id="read-77ec1048000e55"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [ell_mma_multistage.h 第 438 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L438)

<a id="read-dd9452afa15eca"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [implicit_gemm_wgrad_fusion_multistage.h 第 553 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L553)

<a id="read-7e027598db4d2a"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [implicit_gemm_wgrad_fusion_multistage.h 第 553 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L553)

<a id="read-cc6e4f31cbe2aa"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_layernorm_mainloop_fusion_multistage.h 第 665 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L665)

<a id="read-6b19b1197c45dc"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [b2b_implicit_gemm_multistage.h 第 453 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L453)

<a id="read-a7369901b810b4"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_planar_complex_multistage.h 第 482 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L482)

<a id="read-3e3439fc468049"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [ell_mma_multistage.h 第 438 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L438)

<a id="read-bfd34b5a75b035"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [b2b_mma_multistage.h 第 509 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L509)

<a id="read-15fd200b555c8b"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [implicit_gemm_multistage.h 第 359 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L359)

<a id="read-3de4ec07f9b379"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_with_reduction_multistage.h 第 385 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L385)

<a id="read-b1b43fa598f894"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [implicit_gemm_wgrad_fusion_multistage.h 第 553 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L553)

<a id="read-49f2f9439999fb"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [implicit_gemm_fprop_fusion_multistage.h 第 618 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L618)

<a id="read-19214373806cc2"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [dual_mma_multistage.h 第 531 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L531)

<a id="read-835c8bb88a2780"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [depthwise_fprop_direct_conv_multistage.h 第 384 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L384)

<a id="read-ae047d0433fa00"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [dq_mma_multistage_percol.h 第 455 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_percol.h#L455)

<a id="read-7971cd6fc0a093"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [implicit_gemm_fprop_fusion_multistage.h 第 618 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L618)

<a id="read-9db42fe18a97d6"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [implicit_gemm_fprop_fusion_multistage.h 第 618 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L618)

<a id="read-76289ebb2b9355"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [depthwise_fprop_direct_conv_multistage.h 第 384 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L384)

<a id="read-3071876e95cd89"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [dual_mma_multistage.h 第 531 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_multistage.h#L531)

<a id="read-8965b728ef63ee"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_softmax_mainloop_fusion_multistage.h 第 561 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L561)

<a id="read-1f390797f7ce82"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_multistage.h 第 489 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/mma_multistage.h#L489)

<a id="read-2bc39e99b22f8d"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [b2b_implicit_gemm_multistage_smem_accumulator.h 第 480 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L480)

<a id="read-bf613d757645c3"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_layernorm_mainloop_fusion_multistage.h 第 665 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L665)

<a id="read-b023beda69d93c"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_planar_complex_multistage.h 第 482 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L482)

<a id="read-5ff5b465f47e54"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [implicit_gemm_multistage.h 第 359 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L359)

<a id="read-279ac24755f05e"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [dq_mma_multistage_finegrained.h 第 492 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L492)

<a id="read-c73129848ead51"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_sparse_multistage.h 第 477 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L477)

<a id="read-e0bc4749614505"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [ell_mma_multistage.h 第 438 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/ell_mma_multistage.h#L438)

<a id="read-96042d570b323f"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [depthwise_fprop_direct_conv_multistage.h 第 384 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L384)

<a id="read-f72aea535b8024"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_sparse_multistage.h 第 477 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L477)

<a id="read-46240b3d312674"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [mma_with_reduction_multistage.h 第 385 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L385)

<a id="read-6b92fea5dac5c7"></a> `cp_async_wait`。按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `Base::kStages - 2`。 按模板给定未决组上限等待此前按组提交的 cp.async。本调用没有显式数据实参。模板选择 `0`。 [b2b_implicit_gemm_multistage.h 第 453 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L453)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
