# SM120 · 读具名调用的输入（1）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-d3206aacbc915f"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `common_layout, vec_elem`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 949 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L949)

<a id="read-0006e7ad1e1ca7"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `common_layout, vec_elem`。 [sm120_sparse_mma_tma.hpp 第 685 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L685)

<a id="read-6046d633441cb6"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `common_layout, vec_elem`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 950 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L950)

<a id="read-ab4094982c1f0e"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `common_layout, vec_elem`。 [sm120_sparse_mma_tma.hpp 第 685 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L685)

<a id="read-9beadd3247c164"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `common_layout, vec_elem`。 [sm120_sparse_mma_tma.hpp 第 685 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L685)

<a id="read-1f543d3d081cec"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `common_layout, vec_elem`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 950 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L950)

<a id="read-f2089d658fbd18"></a> `composition`。将两个映射复合，先求内层坐标再应用外层布局。实际传入 `common_layout, vec_elem`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 950 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L950)

<a id="read-f3094f90367967"></a> `consumer_release`。本组结束读取后归还槽，防止提前覆盖。实际传入 `PipelineState& state`。 [pipeline.cuh 第 74 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/pipeline.cuh#L74)

<a id="read-ce6f1837724819"></a> `consumer_wait`。等当前 stage 的满屏障达到所需 phase。实际传入 `PipelineState& state, BarrierToken const& barrier_token`。 等当前 stage 的满屏障达到所需 phase。实际传入 `PipelineState& state`。 等当前 stage 的满屏障达到所需 phase。实际传入 `state, token`。 [pipeline.cuh 第 64 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/pipeline.cuh#L64)

<a id="read-dd96c338fc6871"></a> `consumer_wait`。等当前 stage 的满屏障达到所需 phase。实际传入 `pipeline_q, smem_pipe_read_q`。 等当前 stage 的满屏障达到所需 phase。实际传入 `pipeline_k, smem_pipe_read_k`。 等当前 stage 的满屏障达到所需 phase。实际传入 `pipeline_v, smem_pipe_read_v`。 [mainloop.cuh 第 743 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L743)

<a id="read-3d9cbda41c760c"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `atom, tZpE, zipped_divide(tCgE, vec), zipped_divide(tCrE_copy_view, vec)`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 968 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L968)

<a id="read-988268ce65c517"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `atom, tZpE, zipped_divide(tCgE, vec), zipped_divide(tCrE_copy_view, vec)`。 [sm120_sparse_mma_tma.hpp 第 704 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L704)

<a id="read-e7790ed593b18f"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `atom, tZpE, zipped_divide(tCgE, vec), zipped_divide(tCrE_copy_view, vec)`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 969 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L969)

<a id="read-9e43ac54aae762"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `atom, tZpE, zipped_divide(tCgE, vec), zipped_divide(tCrE_copy_view, vec)`。 [sm120_sparse_mma_tma.hpp 第 704 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L704)

<a id="read-caf7acf3139e52"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `atom, tZpE, zipped_divide(tCgE, vec), zipped_divide(tCrE_copy_view, vec)`。 [sm120_sparse_mma_tma.hpp 第 704 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L704)

<a id="read-84df4c572c9aed"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `atom, tZpE, zipped_divide(tCgE, vec), zipped_divide(tCrE_copy_view, vec)`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 969 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L969)

<a id="read-22ee4323334e57"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `atom, tZpE, zipped_divide(tCgE, vec), zipped_divide(tCrE_copy_view, vec)`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 969 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L969)

<a id="read-c133752fdea311"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_a, tApA_SFA, tAgA_SFA(_,_,*k_tile_iter), tAsA_SFA(_,_,write_stage)`。 仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_b, tBpB_SFB, tBgB_SFB(_,_,*k_tile_iter), tBsB_SFB(_,_,write_stage)`。 [sm120_mma_array_tma_blockwise_scaling.hpp 第 588 行等 2 处](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L588)

<a id="read-9c55430a62d9f0"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_a, tApA_SFA, tAgA_SFA(_,_,*k_tile_iter), tAsA_SFA(_,_,write_stage)`。 仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_b, tBpB_SFB, tBgB_SFB(_,_,*k_tile_iter), tBsB_SFB(_,_,write_stage)`。 [sm120_mma_tma_blockwise_scaling.hpp 第 520 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L520)

<a id="read-abd961d84fc3e4"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_a, tApA_SFA, tAgA_SFA(_,_,*k_tile_iter), tAsA_SFA(_,_,write_stage)`。 仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_b, tBpB_SFB, tBgB_SFB(_,_,*k_tile_iter), tBsB_SFB(_,_,write_stage)`。 [sm120_mma_array_tma_blockwise_scaling.hpp 第 588 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L588)

<a id="read-02c8f4cfa2d7cd"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_a, tApA_SFA, tAgA_SFA(_,_,*k_tile_iter), tAsA_SFA(_,_,write_stage)`。 仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_b, tBpB_SFB, tBgB_SFB(_,_,*k_tile_iter), tBsB_SFB(_,_,write_stage)`。 [sm120_mma_tma_blockwise_scaling.hpp 第 520 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L520)

<a id="read-0d593c40686810"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_a, tApA_SFA, tAgA_SFA(_,_,*k_tile_iter), tAsA_SFA(_,_,write_stage)`。 仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_b, tBpB_SFB, tBgB_SFB(_,_,*k_tile_iter), tBsB_SFB(_,_,write_stage)`。 [sm120_mma_array_tma_blockwise_scaling.hpp 第 588 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L588)

<a id="read-d2a2833774f32e"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_a, tApA_SFA, tAgA_SFA(_,_,*k_tile_iter), tAsA_SFA(_,_,write_stage)`。 仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_b, tBpB_SFB, tBgB_SFB(_,_,*k_tile_iter), tBsB_SFB(_,_,write_stage)`。 [sm120_mma_array_tma_blockwise_scaling.hpp 第 588 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L588)

<a id="read-9f269eff026e83"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_a, tApA_SFA, tAgA_SFA(_,_,*k_tile_iter), tAsA_SFA(_,_,write_stage)`。 仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_b, tBpB_SFB, tBgB_SFB(_,_,*k_tile_iter), tBsB_SFB(_,_,write_stage)`。 [sm120_mma_tma_blockwise_scaling.hpp 第 520 行等 2 处](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L520)

<a id="read-2f68f759cabe17"></a> `copy_if`。仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_a, tApA_SFA, tAgA_SFA(_,_,*k_tile_iter), tAsA_SFA(_,_,write_stage)`。 仅对谓词为真的逻辑位置搬运，边缘处理要与实际分片对齐。实际传入 `scale_copy_b, tBpB_SFB, tBgB_SFB(_,_,*k_tile_iter), tBsB_SFB(_,_,write_stage)`。 [sm120_mma_tma_blockwise_scaling.hpp 第 520 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L520)

<a id="read-d295539ebe1cbc"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `(SmemLayoutSFQ{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFK{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutDS{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFVt{})`。 [mainloop.cuh 第 127 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L127)

<a id="read-17b54268b29f8b"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutE{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutE{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutB{})`。 [sm120_sparse_mma_tma.hpp 第 234 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L234)

<a id="read-9735aea91c33fd"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutE{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutE{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutB{})`。 [sm120_sparse_mma_tma.hpp 第 234 行等 4 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L234)

<a id="read-2cf92f93061557"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutE{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutE{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutB{})`。 [sm120_sparse_mma_tma.hpp 第 234 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L234)

<a id="read-27fac75582823d"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutE{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutE{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutB{})`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 274 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L274)

<a id="read-013c24f50086e8"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutE{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutE{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutB{})`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 275 行等 6 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L275)

<a id="read-9b8111cfbcc055"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutE{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutE{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutB{})`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 275 行等 6 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L275)

<a id="read-878f825a771cc2"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `SmemLayoutE{}`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutE{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutB{})`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 275 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L275)

<a id="read-e98b71a31acc7a"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 [builder.cuh 第 324 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L324)

<a id="read-85fc4e31da98e4"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 [sm120_blockscaled_mma_array_tma.hpp 第 249 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L249)

<a id="read-d916a8a2c06309"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 [sm120_blockscaled_mma_array_tma.hpp 第 249 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L249)

<a id="read-0e23e2bca73f3d"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 [sm120_blockscaled_mma_tma.hpp 第 257 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L257)

<a id="read-fc71eaad396fa4"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 [sm120_blockscaled_mma_array_tma.hpp 第 249 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L249)

<a id="read-c096ea46003b4c"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 [sm120_blockscaled_mma_tma.hpp 第 246 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L246)

<a id="read-86ebf3c805a9da"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 [sm120_blockscaled_mma_tma.hpp 第 246 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L246)

<a id="read-6b5c0b66d066a7"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 [sm120_blockscaled_mma_array_tma.hpp 第 260 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L260)

<a id="read-5ae867cd236151"></a> `cosize`。从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFA{})`。 从布局映射的偏移范围确定所需存储，不能用逻辑元素数替代。实际传入 `take<0, 2>(SmemLayoutSFB{})`。 [sm120_blockscaled_mma_tma.hpp 第 246 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L246)

<a id="read-c38a1e8aefbefb"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `c, Shape_MK`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 966 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L966)

<a id="read-c896a9befe91a9"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `c, Shape_MK`。 [sm120_sparse_mma_tma.hpp 第 702 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L702)

<a id="read-c58b101daaa5dd"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `c, Shape_MK`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 967 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L967)

<a id="read-42657056bddd07"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `c, Shape_MK`。 [sm120_sparse_mma_tma.hpp 第 702 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L702)

<a id="read-ee1ff4dd3e8e5b"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `c, Shape_MK`。 [sm120_sparse_mma_tma.hpp 第 702 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L702)

<a id="read-1b53248e8e1e90"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `c, Shape_MK`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 967 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L967)

<a id="read-44b8a7a374170f"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `c, Shape_MK`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 967 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L967)

<a id="read-5712e78450f9fb"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tC_cSFD(_0{}, _0{}, _0{}, epi_m, epi_n), residue_tC_cSFD`。 [sm120_visitor_store_tma_warpspecialized.hpp 第 447 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L447)

<a id="read-1dbd46a2e301ca"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tC_cSFD(_0{}, _0{}, _0{}, epi_m, epi_n), residue_tC_cSFD`。 [sm120_visitor_store_tma_warpspecialized.hpp 第 447 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L447)

<a id="read-05f946c595cba6"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, typename KT::TmaStoreConfig::EpilogueTile_MN{}`。 [utils.cuh 第 452 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L452)

<a id="read-2c2c70927679a4"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `Shape<Int<Rows>>{}`。模板选择 `float`。 按操作数分片的形状构造 fragment。实际传入 `row_max`。 [softmax.cuh 第 44 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/softmax.cuh#L44)

<a id="read-5ec0f5d57d2f3c"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum`。模板选择 `typename KT::ElementD`。 [utils.cuh 第 268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L268)

<a id="read-e3966c7dc83ac8"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition.layout()`。模板选择 `ThrMma::Atom::Traits::ValTypeE`。 [sm120_sparse_mma_tma.hpp 第 458 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L458)

<a id="read-082a8ed55cf7d2"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition.layout()`。模板选择 `ThrMma::Atom::Traits::ValTypeE`。 [sm120_sparse_mma_tma.hpp 第 458 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L458)

<a id="read-58a31748f27296"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition.layout()`。模板选择 `ThrMma::Atom::Traits::ValTypeE`。 [sm120_sparse_mma_tma.hpp 第 458 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L458)

<a id="read-8a6a1f018480ef"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition.layout()`。模板选择 `ThrMma::Atom::Traits::ValTypeE`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 542 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L542)

<a id="read-fa9f82ad5e93b0"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition.layout()`。模板选择 `ThrMma::Atom::Traits::ValTypeE`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 543 行等 3 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L543)

<a id="read-0e79c0d2d8b361"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition.layout()`。模板选择 `ThrMma::Atom::Traits::ValTypeE`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 543 行等 3 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L543)

<a id="read-344de5d96432a3"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition.layout()`。模板选择 `ThrMma::Atom::Traits::ValTypeE`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 543 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L543)

<a id="read-628b419f03efe5"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_SFA(sfatensor, thread_mma)`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB(sfbtensor, thread_mma)`。模板选择 `ValTypeSF`。 [cute_extension.h 第 461 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L461)

<a id="read-84b220cec70a2d"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ElementSFLoad`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ElementSFLoad`。 [builder.cuh 第 189 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L189)

<a id="read-e7df21b09e36ac"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_mma_array_tma.hpp 第 566 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L566)

<a id="read-f68d12ab7eeb8d"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_mma_array_tma.hpp 第 566 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L566)

<a id="read-849e064cbc5531"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_mma_tma.hpp 第 509 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L509)

<a id="read-be6d7a12a3c00c"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_mma_array_tma.hpp 第 566 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L566)

<a id="read-fa81ff92594c0c"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_mma_tma.hpp 第 498 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L498)

<a id="read-b6206891b71d8f"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_mma_tma.hpp 第 498 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L498)

<a id="read-49f6bdbe7a2d68"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_mma_array_tma.hpp 第 577 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L577)

<a id="read-29a7a6a2500367"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 [sm120_blockscaled_mma_tma.hpp 第 498 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L498)

<a id="read-562bf06bb489ca"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_SFA`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `partition_SFB`。模板选择 `ValTypeSF`。 按操作数分片的形状构造 fragment。实际传入 `tOrO_store`。 [mainloop.cuh 第 308 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L308)

<a id="read-bb7e3ba0d2fbff"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tOgO`。 [epilogue.cuh 第 195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L195)

<a id="read-313bf33f66a278"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tOgO`。 [output_writer.cuh 第 140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L140)

<a id="read-456a6c3d94ae31"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape_MK`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 960 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L960)

<a id="read-355754cc7fecf9"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape_MK`。 [sm120_sparse_mma_tma.hpp 第 696 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L696)

<a id="read-09b1364ea9dcc0"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape_MK`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 961 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L961)

<a id="read-f77a2a53a7f40b"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape_MK`。 [sm120_sparse_mma_tma.hpp 第 696 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L696)

<a id="read-d275b8d5869485"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape_MK`。 [sm120_sparse_mma_tma.hpp 第 696 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L696)

<a id="read-85fbadfbf6edab"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape_MK`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 961 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L961)

<a id="read-6924528f014ec4"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `Shape_MK`。 [sm120_blockscaled_sparse_mma_tma.hpp 第 961 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L961)

<a id="read-9363039df08063"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `cute::make_shape(cute::Int<KT::kTileM>{}, cute::Int<KT::kTileN>{})`。 [utils.cuh 第 292 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/utils.cuh#L292)

<a id="read-7aa0ea24bcd395"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFA_mkl.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFB_nkl.shape()`。 [sm120_mma_array_tma_blockwise_scaling.hpp 第 509 行等 2 处](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L509)

<a id="read-cc7220740d5e9e"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFA_mkl.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFB_nkl.shape()`。 [sm120_mma_tma_blockwise_scaling.hpp 第 441 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L441)

<a id="read-83034dd71dc321"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFA_mkl.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFB_nkl.shape()`。 [sm120_mma_array_tma_blockwise_scaling.hpp 第 509 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L509)

<a id="read-41079f13a62e59"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFA_mkl.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFB_nkl.shape()`。 [sm120_mma_tma_blockwise_scaling.hpp 第 441 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L441)

<a id="read-ec65f07b0712f8"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFA_mkl.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFB_nkl.shape()`。 [sm120_mma_array_tma_blockwise_scaling.hpp 第 509 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L509)

<a id="read-22b290886d2935"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFA_mkl.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFB_nkl.shape()`。 [sm120_mma_array_tma_blockwise_scaling.hpp 第 509 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L509)

<a id="read-df490c46c4fb9f"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFA_mkl.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFB_nkl.shape()`。 [sm120_mma_tma_blockwise_scaling.hpp 第 441 行等 2 处](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L441)

<a id="read-a82899e7d2e976"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFA_mkl.shape()`。 生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `mSFB_nkl.shape()`。 [sm120_mma_tma_blockwise_scaling.hpp 第 441 行等 2 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L441)

[返回SM120 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
