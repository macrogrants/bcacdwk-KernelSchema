# HOPPER attention · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## rotary · `::apply_Q_contiguous`

<a id="gate-6ce546c2e5af859a"></a> `tQcQ 的 mode 1 长度` 必须等于 `tRrSinCont 的 mode 1 长度`。 [flash-attention@6f644f9e 第 324 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L324)

<a id="gate-41d448dbd61377ea"></a> `tQcQ 的 mode 2 长度` 必须等于 `tRrCosCont 的 mode 2 长度`。 [flash-attention@6f644f9e 第 323 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L323)

<a id="gate-cf1993bb292c65c4"></a> `tQcQ 的 mode 2 长度` 必须等于 `tRrSinCont 的 mode 2 长度`。 [flash-attention@6f644f9e 第 325 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L325)

## rotary · `::apply_Q_interleaved`

<a id="gate-977e6a7e3f00c21d"></a> `decltype(tQsQ 的 mode 0 长度)::value` 必须等于 `decltype(tRrCos 的 mode 0 长度)::value * 2`。 [flash-attention@6f644f9e 第 287 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L287)

<a id="gate-a2b5db09211350ad"></a> `decltype(tRrCos 的 mode 0 长度)::value` 可被 `2` 整除。 [flash-attention@6f644f9e 第 288 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L288)

<a id="gate-e4fb230917c6cbaa"></a> `tQsQ 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 279 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L279)

<a id="gate-73ce62e776386424"></a> `tRrCos 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 280 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L280)

<a id="gate-ab46f60212caa6e0"></a> `tRrSin 的秩` 必须等于 `_3{}`。 [flash-attention@6f644f9e 第 281 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L281)

<a id="gate-bcbc6eeeac4bc620"></a> `tRrCos 的 mode 0 长度` 必须等于 `tRrSin 的 mode 0 长度`。 [flash-attention@6f644f9e 第 286 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L286)

<a id="gate-84cb9f77672d18b8"></a> `tQsQ 的 mode 1 长度` 必须等于 `tRrCos 的 mode 1 长度`。 [flash-attention@6f644f9e 第 282 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L282)

<a id="gate-e201f05642498c1e"></a> `tQsQ 的 mode 1 长度` 必须等于 `tRrSin 的 mode 1 长度`。 [flash-attention@6f644f9e 第 284 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L284)

<a id="gate-ab1a8383755027f3"></a> `tQsQ 的 mode 2 长度` 必须等于 `tRrCos 的 mode 2 长度`。 [flash-attention@6f644f9e 第 283 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L283)

<a id="gate-6c6d9fe3633e9386"></a> `tQsQ 的 mode 2 长度` 必须等于 `tRrSin 的 mode 2 长度`。 [flash-attention@6f644f9e 第 285 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L285)

## rotary · `::apply_rotary_contiguous`

<a id="gate-685fb6d58f380969"></a> `decltype(rCos 的 mode 0 长度)::value` 可被 `2` 整除。 [flash-attention@6f644f9e 第 59 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L59)

<a id="gate-c10dae7b558b76cd"></a> `rCos 的秩` 必须等于 `_1{}`。 [flash-attention@6f644f9e 第 54 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L54)

<a id="gate-e17f916c0b9247d1"></a> `rK_left 的秩` 必须等于 `_1{}`。 [flash-attention@6f644f9e 第 52 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L52)

<a id="gate-87294e8071f53c28"></a> `rK_right 的秩` 必须等于 `_1{}`。 [flash-attention@6f644f9e 第 53 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L53)

<a id="gate-0d04d6611db461bb"></a> `rSin 的秩` 必须等于 `_1{}`。 [flash-attention@6f644f9e 第 55 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L55)

<a id="gate-053120f88926b34d"></a> `rCos 的 mode 0 长度` 必须等于 `rSin 的 mode 0 长度`。 [flash-attention@6f644f9e 第 58 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L58)

<a id="gate-93fea650c0ed2723"></a> `rK_left 的 mode 0 长度` 必须等于 `rCos 的 mode 0 长度`。 [flash-attention@6f644f9e 第 57 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L57)

<a id="gate-5d7dbce8c7c76dfb"></a> `rK_left 的 mode 0 长度` 必须等于 `rK_right 的 mode 0 长度`。 [flash-attention@6f644f9e 第 56 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L56)

## rotary · `::apply_rotary_interleaved`

<a id="gate-926d6b791eafc08b"></a> `decltype(rCos 的 mode 0 长度)::value` 可被 `2` 整除。 [flash-attention@6f644f9e 第 27 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L27)

<a id="gate-180d71ab9269048d"></a> `decltype(rK 的 mode 0 长度)::value` 必须等于 `decltype(rCos 的 mode 0 长度)::value * 2`。 [flash-attention@6f644f9e 第 26 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L26)

<a id="gate-426b7d5f8a98604e"></a> `rCos 的秩` 必须等于 `_1{}`。 [flash-attention@6f644f9e 第 23 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L23)

<a id="gate-cb03b8fb19d9d6eb"></a> `rK 的秩` 必须等于 `_1{}`。 [flash-attention@6f644f9e 第 22 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L22)

<a id="gate-7e188607ae0a7339"></a> `rSin 的秩` 必须等于 `_1{}`。 [flash-attention@6f644f9e 第 24 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L24)

<a id="gate-a46738db3dce5f5f"></a> `rCos 的 mode 0 长度` 必须等于 `rSin 的 mode 0 长度`。 [flash-attention@6f644f9e 第 25 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L25)

## rotary · `Rotary`

<a id="gate-a1dfb6d27593fd94"></a> `NumThreads` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 94 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L94)

<a id="gate-b0a505deb2b85430"></a> `cutlass::NumThreadsPerWarp` 可被 `kGmemThreadsPerRow` 整除。 [flash-attention@6f644f9e 第 96 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L96)

<a id="gate-365552ba8d04c356"></a> `kHeadDim` 可被 `kGmemElemsPerLoad` 整除。 [flash-attention@6f644f9e 第 85 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L85)

## softmax · `::quad_allreduce_`

<a id="gate-f4001c92a36023e5"></a> `size(dst)` 必须等于 `size(src)`。 [flash-attention@6f644f9e 第 37 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/softmax.h#L37)

## softmax · `::scale_apply_exp2`

<a id="gate-787a0d656f34fdcb"></a> `Layout0::rank` 必须等于 `2`。 [flash-attention@6f644f9e 第 70 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/softmax.h#L70)

<a id="gate-019ce44e013927f5"></a> `Layout1::rank` 必须等于 `1`。 [flash-attention@6f644f9e 第 71 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/softmax.h#L71)

<a id="gate-19674dc21e213ba4"></a> `max 的 mode 0 长度` 必须等于 `tensor 的 mode 0 长度`。 [flash-attention@6f644f9e 第 72 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/softmax.h#L72)

## softmax · `::thread_reduce_`

<a id="gate-8281e3578b9ffc3a"></a> `Layout0::rank` 必须等于 `2`。 [flash-attention@6f644f9e 第 23 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/softmax.h#L23)

<a id="gate-a8ff44cee86aaedf"></a> `Layout1::rank` 必须等于 `1`。 [flash-attention@6f644f9e 第 24 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/softmax.h#L24)

<a id="gate-8569dc4a3c55ad6e"></a> `summary 的 mode 0 长度` 必须等于 `tensor 的 mode 0 长度`。 [flash-attention@6f644f9e 第 25 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/softmax.h#L25)

## softmax · `Softmax::max_get_scale`

<a id="gate-c0121601e69227ff"></a> `CUTE_STATIC_V(scores 的 mode 0 长度)` 必须等于 `kNRows`。 [flash-attention@6f644f9e 第 105 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/softmax.h#L105)

## softmax · `Softmax::online_softmax`

<a id="gate-feda77b58c3caa11"></a> `CUTE_STATIC_V(scores 的 mode 0 长度)` 必须等于 `kNRows`。 [flash-attention@6f644f9e 第 130 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/softmax.h#L130)

## softmax · `Softmax::rescale_o`

<a id="gate-da621c3044a68683"></a> `CUTE_STATIC_V(acc_o_rowcol 的 mode 0 长度)` 必须等于 `kNRows`。 [flash-attention@6f644f9e 第 160 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/softmax.h#L160)

## sparse_mainloop · `SparseCollectiveMainloop`

<a id="gate-ff41a043cafcffca"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_SPARSE_MAINLOOP_CUH_` 生效时，`HEAD_DIM_QK` 必须等于 `HEAD_DIM_VO`。 [flashinfer@0cb2bc9b 第 49 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L49)

<a id="gate-3b3adc3b4cab0269"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_SPARSE_MAINLOOP_CUH_` 生效时，`Ktraits::NUM_PRODUCER_THREADS` 必须等于 `NUM_COPY_THREADS`。 [flashinfer@0cb2bc9b 第 90 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L90)

## tile_scheduler · `SingleTileBwdLPTScheduler::VarlenDynamicPersistentTileScheduler`

<a id="gate-535b8ab3e88f399e"></a> 以下任选一项：（`WarpSpecialized` 必须为真）；（`NumProducerThreads` 必须等于 `NumMmaThreads`）。 [flash-attention@6f644f9e 第 495 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_scheduler.hpp#L495)

## tile_scheduler · `SingleTileScheduler::DynamicPersistentTileScheduler`

<a id="gate-58baa51256eaa8e0"></a> 以下任选一项：（`WarpSpecialized` 必须为真）；（`NumProducerThreads` 必须等于 `NumMmaThreads`）。 [flash-attention@6f644f9e 第 231 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_scheduler.hpp#L231)

## tma_load_testbed · `::tma_test_device_cute`

<a id="gate-d3a76ff48b5969e1"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`product_each(shape(cta_tiler))` 必须等于 `product_each(shape(smem_layout))`。 [cutlass@71275920 第 62 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/hopper/tma_load_testbed.hpp#L62)

<a id="gate-8ead7a9ff02ee4a1"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`tAsA 的 mode 1 长度` 必须等于 `1`。 [cutlass@71275920 第 112 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/hopper/tma_load_testbed.hpp#L112)

## tma_mcast_load_testbed · `::tma_test_device_cute`

<a id="gate-82f46331f4776d9f"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`product_each(shape(cta_tiler))` 必须等于 `product_each(shape(smem_layout))`。 [cutlass@71275920 第 64 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/hopper/tma_mcast_load_testbed.hpp#L64)

## tma_store_testbed · `::tma_test_device_cute`

<a id="gate-0a0131f3ffde9385"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`product_each(shape(cta_tiler))` 必须等于 `product_each(shape(smem_layout))`。 [cutlass@71275920 第 61 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/hopper/tma_store_testbed.hpp#L61)

<a id="gate-eb859dd5677db230"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`tBsB 的 mode 1 长度` 必须等于 `1`。 [cutlass@71275920 第 110 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/cute/hopper/tma_store_testbed.hpp#L110)

## utils · `::convert_layout_acc_Aregs`

<a id="gate-e50e92b4d57fdd63"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)` 生效时，`decltype(acc_layout 的秩)::value` 必须等于 `3`。 [flash-attention@6f644f9e 第 160 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L160)

<a id="gate-ff845a3b9e778ff4"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)，前项的 else 分支` 生效时，`decltype(acc_layout 的秩)::value` 必须等于 `3`。 [flash-attention@6f644f9e 第 182 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L182)

<a id="gate-f9bd87875578c497"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_` 生效时，`decltype(acc_layout 的秩)::value` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 107 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L107)

<a id="gate-c900d3c56e79a6b4"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)` 生效时，`decltype(rank(get<0>(acc_layout)))::value` 必须等于 `3`。 [flash-attention@6f644f9e 第 161 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L161)

<a id="gate-28f296afcc463307"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_` 生效时，`decltype(rank(get<0>(acc_layout)))::value` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L108)

<a id="gate-93afe2f4ef2ae3b6"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)` 生效时，`decltype(acc_layout 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 158 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L158)

<a id="gate-9229b94e022fe32c"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_` 生效时，`decltype(acc_layout 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L105)

<a id="gate-16e005c5377d29c7"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)` 生效时，`decltype(acc_layout 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 159 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L159)

<a id="gate-3838f622791b707d"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_` 生效时，`decltype(acc_layout 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 106 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L106)

<a id="gate-fe1a33c2a6cef59f"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)，前项的 else 分支` 生效时，`decltype(acc_layout 的 mode 0 长度)::value` 必须等于 `4`。 [flash-attention@6f644f9e 第 181 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L181)

<a id="gate-fc316dd9d3bc9ba2"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)，条件分支 (sizeof(typename MMA_Traits::ValTypeA) == 2)，前项的 else 分支` 生效时，`decltype(stride<0, 0>(acc_layout))::value` 必须等于 `1`。 [flash-attention@6f644f9e 第 167 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L167)

<a id="gate-060be45da72f71c4"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)，条件分支 (sizeof(typename MMA_Traits::ValTypeA) == 2)，前项的 else 分支` 生效时，`decltype(stride<0, 1>(acc_layout))::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 168 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L168)

<a id="gate-a66cd4b37317239c"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)，前项的 else 分支` 生效时，以下任选一项：（`mma_shape_K` 必须等于 `8`）；（`mma_shape_K` 必须等于 `16`）。 [flash-attention@6f644f9e 第 184 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L184)

<a id="gate-fdcb0cbb4de94780"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)，条件分支 (sizeof(typename MMA_Traits::ValTypeA) == 2)，前项的 else 分支` 生效时，`typename MMA_Traits::ValTypeA 的字节数` 必须等于 `1`。 [flash-attention@6f644f9e 第 166 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L166)

## utils · `::convert_layout_acc_Aregs_fp8`

<a id="gate-bc1fbd668433ebe8"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_` 生效时，`decltype(acc_layout 的秩)::value` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L121)

<a id="gate-759a88c1da506748"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_` 生效时，`decltype(rank(get<0>(acc_layout)))::value` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 122 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L122)

<a id="gate-32fe5478f4b6732f"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_` 生效时，`decltype(acc_layout 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L119)

<a id="gate-b3556374f5daaac2"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_` 生效时，`decltype(acc_layout 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L120)

## utils · `::convert_layout_acc_rowcol`

<a id="gate-82458f120d957bbe"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)` 生效时，`decltype(acc_layout 的秩)::value` 必须等于 `3`。 [flash-attention@6f644f9e 第 128 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L128)

<a id="gate-8f67dfc64ceaacb4"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)，前项的 else 分支` 生效时，`decltype(acc_layout 的秩)::value` 必须等于 `3`。 [flash-attention@6f644f9e 第 138 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L138)

<a id="gate-a8cd4487f1eb7b4d"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_` 生效时，`decltype(acc_layout 的秩)::value` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L94)

<a id="gate-cc2904e27713c15b"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)` 生效时，`decltype(acc_layout 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 126 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L126)

<a id="gate-6e5c881d59d4d17b"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_` 生效时，`decltype(acc_layout 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L92)

<a id="gate-342c832123891eb1"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)` 生效时，`decltype(acc_layout 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 127 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L127)

<a id="gate-25cf9974b44f9dea"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_` 生效时，`decltype(acc_layout 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 93 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/utils.cuh#L93)

<a id="gate-7016f7aa2c6af39e"></a> 当 `条件分支 (decltype(rank<0>(acc_layout))::value == 3)，前项的 else 分支` 生效时，`decltype(acc_layout 的 mode 0 长度)::value` 必须等于 `4`。 [flash-attention@6f644f9e 第 137 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L137)

## utils · `::convert_type_out`

<a id="gate-955d6bee8815eb2a"></a> `CUTE_STATIC_V(size(tensor))` 可被 `FragmentSize` 整除。 [flash-attention@6f644f9e 第 216 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L216)

<a id="gate-9d7ee983254203b1"></a> `size(frag)` 必须等于 `size(out_frg)`。 [flash-attention@6f644f9e 第 219 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L219)

## utils · `::gemm`

<a id="gate-32351c053cc55619"></a> 当 `条件分支 (M_slice >= 0)` 生效时，`M_slice` 必须小于 `MMA_M`。 [flash-attention@6f644f9e 第 259 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L259)

## utils · `::gemm_rs_sm80`

<a id="gate-b7e5663be0c73f71"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `acc 的 mode 1 长度`。 [flash-attention@6f644f9e 第 369 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L369)

<a id="gate-480edcdfd988911d"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `acc 的 mode 2 长度`。 [flash-attention@6f644f9e 第 370 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L370)

<a id="gate-9652438c28da677f"></a> `B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [flash-attention@6f644f9e 第 373 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L373)

<a id="gate-12d327eaaebc0d14"></a> `A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [flash-attention@6f644f9e 第 371 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L371)

## utils · `::gemm_sm100`

<a id="gate-403640833f9c8567"></a> 同时满足：（`rA` 必须等于 `3`）；（`rB` 必须等于 `3`）；（`rC` 必须等于 `3`）。 [flash-attention@6f644f9e 第 391 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L391)

## utils · `::gemm_sm80`

<a id="gate-9bfa1000d6e35083"></a> 当 `条件分支 (SwapAB)，前项的 else 分支` 生效时，`A 的寄存器分片的 mode 1 长度` 必须等于 `acc 的 mode 1 长度`。 [flash-attention@6f644f9e 第 339 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L339)

<a id="gate-2b2dea738f243038"></a> 当 `条件分支 (SwapAB)，前项的 else 分支` 生效时，`B 的寄存器分片的 mode 1 长度` 必须等于 `acc 的 mode 2 长度`。 [flash-attention@6f644f9e 第 340 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L340)

<a id="gate-21c1331c9f3014b4"></a> 当 `条件分支 (SwapAB)，前项的 else 分支` 生效时，`A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [flash-attention@6f644f9e 第 343 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L343)

<a id="gate-949d692c02e5b8f1"></a> 当 `条件分支 (SwapAB)，前项的 else 分支` 生效时，`B 的消费分片的 mode 1 长度` 必须等于 `tCrB_copy_view 的 mode 1 长度`。 [flash-attention@6f644f9e 第 345 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L345)

<a id="gate-ecf7c0e23b9f59c0"></a> 当 `条件分支 (SwapAB)，前项的 else 分支` 生效时，`A 的寄存器分片的 mode 2 长度` 必须等于 `B 的寄存器分片的 mode 2 长度`。 [flash-attention@6f644f9e 第 341 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L341)

## utils · `::permute_Cregs_fp8`

<a id="gate-fc974185a0f8a87b"></a> `decltype(frag 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 554 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L554)

<a id="gate-a3f0e6b0bb05307c"></a> `decltype(frag 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 555 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L555)

<a id="gate-bc474c413f976e5f"></a> `decltype(frag 的 mode 0, 2 长度)::value` 可被 `2` 整除。 [flash-attention@6f644f9e 第 556 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L556)

<a id="gate-8455e5c5759fb9b6"></a> `decltype(stride<0, 0>(frag))::value` 必须等于 `1`。 [flash-attention@6f644f9e 第 557 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L557)

<a id="gate-3ee3597b6d0985d9"></a> `typename Fragment::value_type 的字节数` 必须等于 `4`。 [flash-attention@6f644f9e 第 558 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L558)

## utils · `::permute_output_fp8`

<a id="gate-8d1e5c2a3f378dd8"></a> `decltype(out 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 574 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L574)

<a id="gate-cdd41de678590fec"></a> `decltype(out 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 575 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L575)

<a id="gate-36d7598a4d829ebe"></a> `decltype(out 的 mode 0, 2 长度)::value` 可被 `2` 整除。 [flash-attention@6f644f9e 第 576 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L576)

<a id="gate-50dd54fd98b5d81c"></a> `decltype(stride<0, 0>(out))::value` 必须等于 `1`。 [flash-attention@6f644f9e 第 577 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L577)

<a id="gate-b751de08642eee54"></a> `typename Fragment::value_type 的字节数` 必须等于 `4`。 [flash-attention@6f644f9e 第 578 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L578)

## utils · `::permute_output_fp8_Vcolmajor`

<a id="gate-6f546e23cd6c2ebf"></a> `decltype(frag 的 mode 0, 0 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 597 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L597)

<a id="gate-ef0a892900c8c42e"></a> `decltype(frag 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 598 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L598)

<a id="gate-57feb2298290d2e2"></a> `decltype(stride<0, 0>(frag))::value` 必须等于 `1`。 [flash-attention@6f644f9e 第 599 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L599)

<a id="gate-784b24f1560dbf1d"></a> 以下任选一项：（`typename Fragment::value_type 的字节数` 必须等于 `2`）；（`typename Fragment::value_type 的字节数` 必须等于 `4`）。 [flash-attention@6f644f9e 第 600 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L600)

## utils · `Allreduce`

<a id="gate-1871d181efac0bd1"></a> 以下任选一项：（`THREADS` 必须等于 `32`）；（`THREADS` 必须等于 `16`）；（`THREADS` 必须等于 `8`）；（`THREADS` 必须等于 `4`）。 [flash-attention@6f644f9e 第 80 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L80)

## utils · `CopyAtom`

<a id="gate-5e14c4fcd34bbba6"></a> `decltype(frag 的 mode 0, 0 长度)::value` 必须等于 `4`。 [flash-attention@6f644f9e 第 520 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L520)

<a id="gate-a9d0f27bc8b4f729"></a> `decltype(frag 的 mode 0, 1 长度)::value` 必须等于 `2`。 [flash-attention@6f644f9e 第 521 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L521)

<a id="gate-3481311d206075d8"></a> `decltype(stride<0, 0>(frag))::value` 必须等于 `1`。 [flash-attention@6f644f9e 第 522 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L522)

<a id="gate-194b8116398c9da3"></a> `decltype(stride<0, 1>(frag))::value` 必须等于 `4`。 [flash-attention@6f644f9e 第 523 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L523)

<a id="gate-0fd71199e2b9bd9c"></a> `D 的秩` 必须等于 `Int<3>{}`。 [flash-attention@6f644f9e 第 459 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L459)

<a id="gate-fd3c861c2d207649"></a> `S 的秩` 必须等于 `Int<3>{}`。 [flash-attention@6f644f9e 第 458 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L458)

<a id="gate-ec969db140a1a4be"></a> `S 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`。 [flash-attention@6f644f9e 第 460 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L460)

[返回HOPPER attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-12878772f)
