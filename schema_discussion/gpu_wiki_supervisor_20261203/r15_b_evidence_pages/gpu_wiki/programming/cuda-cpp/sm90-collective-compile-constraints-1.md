# SM90 collective · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## common · `::broadcast_row0_operandA_bf16_layout`

<a id="gate-35d9badf6d6df81c"></a> 以下任选一项：（`NumKAtoms` 必须等于 `4`）；（`NumKAtoms` 必须等于 `8`）。 [cuLA@6cacc37f 第 416 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L416)

<a id="gate-07f5dd4ed57af1d7"></a> `decltype(size(frag_A))::value` 必须等于 `NumKAtoms * 4`。 [cuLA@6cacc37f 第 417 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L417)

<a id="gate-18eb376dd60ed29e"></a> `decltype(size(frag_A_first))::value` 必须等于 `NumKAtoms * 4`。 [cuLA@6cacc37f 第 418 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L418)

## common · `::broadcast_row0_operandA_to_operandB_bf16_layout`

<a id="gate-8eaf4f598a17632c"></a> 以下任选一项：（`NumKAtoms` 必须等于 `4`）；（`NumKAtoms` 必须等于 `8`）。 [cuLA@6cacc37f 第 367 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L367)

<a id="gate-02cd1771de6e4562"></a> `decltype(size(frag_A))::value` 必须等于 `NumKAtoms * 4`。 [cuLA@6cacc37f 第 368 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L368)

<a id="gate-9827eeb44a0d80e6"></a> `decltype(size(frag_B_first))::value` 必须等于 `NumKAtoms * 2`。 [cuLA@6cacc37f 第 369 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L369)

## common · `::convert_bf16_to_tf32_operandA_layout`

<a id="gate-6ad3613d04a14838"></a> 以下任选一项：（`NumKAtoms` 必须等于 `4`）；（`NumKAtoms` 必须等于 `8`）。 [cuLA@6cacc37f 第 227 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L227)

<a id="gate-df34746f540cfe62"></a> `ElemType`、`float` 必须满足“类型相同”。 [cuLA@6cacc37f 第 232 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L232)

<a id="gate-b25ef21215c47f6a"></a> `decltype(size(frag_A))::value` 必须等于 `NumKAtoms * 4`。 [cuLA@6cacc37f 第 228 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L228)

## common · `::convert_bf16_to_tf32_operandB_layout`

<a id="gate-370193d1af9fc765"></a> 以下任选一项：（`NumKAtoms` 必须等于 `4`）；（`NumKAtoms` 必须等于 `8`）。 [cuLA@6cacc37f 第 305 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L305)

<a id="gate-001b6ca5064ee514"></a> `ElemType`、`float` 必须满足“类型相同”。 [cuLA@6cacc37f 第 309 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L309)

<a id="gate-5bd02896415d9277"></a> `decltype(size(frag_B))::value` 必须等于 `NumKAtoms * 2`。 [cuLA@6cacc37f 第 306 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L306)

## common · `::extract_broadcast_operandA_to_operandB_bf16_layout`

<a id="gate-dea6faf871a35411"></a> 以下任选一项：（`NumKAtoms` 必须等于 `4`）；（`NumKAtoms` 必须等于 `8`）。 [cuLA@6cacc37f 第 463 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L463)

<a id="gate-7809b08139a0dba1"></a> `decltype(size(frag_A))::value` 必须等于 `NumKAtoms * 4`。 [cuLA@6cacc37f 第 464 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L464)

<a id="gate-11fc02387591ffe9"></a> `decltype(size(frag_B))::value` 必须等于 `NumKAtoms * 2`。 [cuLA@6cacc37f 第 465 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L465)

## common · `::gemm_reset_zero_acc`

<a id="gate-bb2e1c8f2cedf298"></a> 当 `条件分支 (rA == 2 && rB == 2 && rC == 1)，前项的 else 分支` 生效时，同时满足：（`rA` 必须等于 `3`）；（`rB` 必须等于 `3`）；（`rC` 必须等于 `3`）。 [cuLA@6cacc37f 第 53 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L53)

## load_predicated · `CollectiveLoadVector`

<a id="gate-e827ab1c47b2cf77"></a> 以下任选一项：（`rank_v<SmemLayout>` 必须等于 `2`）；（`rank_v<SmemLayout>` 必须等于 `3`）。 [cuLA@6cacc37f 第 89 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/load_predicated.hpp#L89)

## mainloop_kda_fwd · `FlatMainloopTmaWarpSpecializedKdaFwd`

<a id="gate-7ce47a8fdb96d3b8"></a> `BlkSeqQ` 可被 `64` 整除。 [cuLA@6cacc37f 第 154 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L154)

<a id="gate-f365a4509eda3f70"></a> 以下任选一项：（`BlkSeqQ` 必须等于 `64`）；（`BlkSeqQ` 必须等于 `128`）。 [cuLA@6cacc37f 第 155 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L155)

<a id="gate-b7c879251f25005b"></a> `BlkSeqQ` 必须等于 `BlkSeqKV`。 [cuLA@6cacc37f 第 156 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L156)

<a id="gate-114282fc9c41bf11"></a> 同时满足：（`NeedsAlpha` 必须为真）；（`NeedsBeta` 必须为真）。 [cuLA@6cacc37f 第 104 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L104)

<a id="gate-b7e2f8f2bcdcfa32"></a> `size(TiledMmaKK{})` 必须等于 `NumAuxMmaThreads`。 [cuLA@6cacc37f 第 375 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L375)

<a id="gate-db30d2c72394ad4f"></a> `size(TiledMmaKV{})` 必须等于 `NumStateMmaThreads`。 [cuLA@6cacc37f 第 292 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L292)

<a id="gate-4ee1f371771f71d5"></a> `size(TiledMmaO1{})` 必须等于 `NumStateMmaThreads`。 [cuLA@6cacc37f 第 293 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L293)

<a id="gate-f81f78e059c7ed9a"></a> `size(TiledMmaO2{})` 必须等于 `NumStateMmaThreads`。 [cuLA@6cacc37f 第 294 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L294)

<a id="gate-dcaca63dd0cf53e5"></a> `size(TiledMmaQK_RS_Quar{})` 必须等于 `NumAuxMmaThreads`。 [cuLA@6cacc37f 第 188 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L188)

<a id="gate-9934658fdd38c32e"></a> `size(TiledMmaQK_RS{})` 必须等于 `NumAuxMmaThreads`。 [cuLA@6cacc37f 第 184 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L184)

<a id="gate-51eb44d98855c6d7"></a> `size(TiledMmaQK{})` 必须等于 `NumAuxMmaThreads`。 [cuLA@6cacc37f 第 290 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L290)

<a id="gate-93b4a341f252c300"></a> `TileShapeQK`、`TileShapeKK` 必须满足“类型相同”。 [cuLA@6cacc37f 第 149 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L149)

## mainloop_kda_fwd · `FlatMainloopTmaWarpSpecializedKdaFwd::compute`

<a id="gate-2c46cfc778c93c9a"></a> `Element 的字节数` 必须等于 `2`。 [cuLA@6cacc37f 第 981 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L981)

<a id="gate-2fc46ce925a7b61c"></a> `InverseType 的字节数` 必须等于 `Element 的字节数`。 [cuLA@6cacc37f 第 786 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L786)

## mainloop_kda_fwd · `FlatMainloopTmaWarpSpecializedKdaFwd::compute_aux_safe`

<a id="gate-283c17fa665dd857"></a> `Element 的字节数` 必须等于 `2`。 [cuLA@6cacc37f 第 1519 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1519)

<a id="gate-03f2215778bdbccb"></a> `InverseType 的字节数` 必须等于 `Element 的字节数`。 [cuLA@6cacc37f 第 1434 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1434)

## sm90_allreduce_nvls_warpspecialized · `CollectiveAllReduceMulticastWarpSpecialized`

<a id="gate-34d21784ee6165dd"></a> `product(ReduceTile{})` 可被 `ThreadCount` 整除。 [flashinfer@0cb2bc9b 第 66 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L66)

<a id="gate-9beae2d759f91cc8"></a> `product(ReduceTile{}) / ThreadCount` 最小为 `VecWidth`。 [flashinfer@0cb2bc9b 第 67 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L67)

## sm90_allreduce_nvls_warpspecialized · `CollectiveAllReduceMulticastWarpSpecialized::get_reduce_tile`

<a id="gate-9ca60683967980c3"></a> 当 `条件分支 (is_m_major)` 生效时，`MaxTileSize` 可被 `ReduceTileM` 整除。 [flashinfer@0cb2bc9b 第 51 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L51)

<a id="gate-960f8f9b86b4bbec"></a> 当 `条件分支 (is_m_major)，前项的 else 分支` 生效时，`MaxTileSize` 可被 `ReduceTileN` 整除。 [flashinfer@0cb2bc9b 第 57 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L57)

## sm90_allreduce_nvls_warpspecialized · `CollectiveAllReduceMulticastWarpSpecialized::make_AR_tiled_copy`

<a id="gate-798f2ae46c88ff8d"></a> 当 `条件分支 (is_m_major)，前项的 else 分支` 生效时，`DimM` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 148 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L148)

<a id="gate-4f16d4f5b3b267cd"></a> 当 `条件分支 (is_m_major)` 生效时，`DimN` 必须大于 `0`。 [flashinfer@0cb2bc9b 第 136 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L136)

<a id="gate-02078094500b279a"></a> 当 `条件分支 (is_m_major)` 生效时，`ThreadCount` 可被 `DimM` 整除。 [flashinfer@0cb2bc9b 第 135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L135)

<a id="gate-a0b76c2678b963e1"></a> 当 `条件分支 (is_m_major)，前项的 else 分支` 生效时，`ThreadCount` 可被 `DimN` 整除。 [flashinfer@0cb2bc9b 第 147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L147)

## sm90_common · `::gmem_layout_tags_to_spatial_dims`

<a id="gate-4f7df3844ddb86d1"></a> `GmemLayoutTagA`、`GmemLayoutTagB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 77 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_common.inl#L77)

<a id="gate-f026579ae1614bcf"></a> `GmemLayoutTagA`、`GmemLayoutTagB` 必须满足“类型相同”。 [cutlass@f3fde583 第 77 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_common.inl#L77)

<a id="gate-da8b91f9a4edf2ba"></a> 当 `条件分支 (cute::is_same_v<GmemLayoutTagA, cutlass::layout::TensorNWC>)，前项的 else 分支，条件分支 (cute::is_same_v<GmemLayoutTagA, cutlass::layout::TensorNHWC>)，前项的 else 分支，条件分支 (cute::is_same_v<GmemLayoutTagA, cutlass::layout::TensorNDHWC>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_common.inl#L88)

<a id="gate-ffc6e184eddbf8e4"></a> 当 `条件分支 (cute::is_same_v<GmemLayoutTagA, cutlass::layout::TensorNWC>)，前项的 else 分支，条件分支 (cute::is_same_v<GmemLayoutTagA, cutlass::layout::TensorNHWC>)，前项的 else 分支，条件分支 (cute::is_same_v<GmemLayoutTagA, cutlass::layout::TensorNDHWC>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_common.inl#L88)

## sm90_common · `::make_cp_async_gmem_tiled_copy`

<a id="gate-61bd8a90b8fdb68d"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，`ThreadCount` 可被 `threads_major` 整除。 [cute-gemm@37f3a01e 第 138 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L138)

<a id="gate-0019847a960cdfd1"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，`ThreadCount` 可被 `threads_major` 整除。 [cute-gemm@37f3a01e 第 151 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L151)

<a id="gate-767a8c7a3c454ffd"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())，前项的 else 分支` 生效时，`Element` 必须满足void 类型条件。 [cute-gemm@37f3a01e 第 160 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L160)

<a id="gate-81f60712cc5ede17"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，`threads_major` 必须大于 `0`。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L137)

<a id="gate-a4c744a5c0b8847a"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，`threads_major` 必须大于 `0`。 [cute-gemm@37f3a01e 第 150 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L150)

<a id="gate-02e6128bafe14fed"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，以下任选一项：（`threads_minor` 必须等于 `0`）；（`TileSizeK` 可被 `threads_minor` 整除）。 [cute-gemm@37f3a01e 第 152 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L152)

<a id="gate-fb03c35eb26e2ab8"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，以下任选一项：（`threads_minor` 必须等于 `0`）；（`TileSizeMN` 可被 `threads_minor` 整除）。 [cute-gemm@37f3a01e 第 139 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L139)

## sm90_common · `::make_simt_gmem_tiled_copy`

<a id="gate-34cfb6a85711a490"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，`ThreadCount` 可被 `threads_major` 整除。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L144)

<a id="gate-cad82f054d35382d"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，`ThreadCount` 可被 `threads_major` 整除。 [cutlass@e8ecfad7 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L157)

<a id="gate-10ab9360b554b634"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，`ThreadCount` 可被 `threads_major` 整除。 [hpc-ops@383b07ad 第 144 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L144)

<a id="gate-0de5bda8f3991fc9"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，`ThreadCount` 可被 `threads_major` 整除。 [hpc-ops@383b07ad 第 157 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L157)

<a id="gate-13de12a9720a2b77"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，`ThreadCount` 可被 `threads_major` 整除。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L144)

<a id="gate-cbbef143aaf492bd"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，`ThreadCount` 可被 `threads_major` 整除。 [cutlass@f3fde583 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L157)

<a id="gate-536acf9d83ac7998"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，`ThreadCount` 可被 `threads_major` 整除。 [cutlass@df18f5e4 第 144 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L144)

<a id="gate-02326f620520648a"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，`ThreadCount` 可被 `threads_major` 整除。 [cutlass@df18f5e4 第 157 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L157)

<a id="gate-2e356ad896c72202"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())，前项的 else 分支` 生效时，`CopyAtom` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L165)

<a id="gate-17dd1799ece947e6"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())，前项的 else 分支` 生效时，`CopyAtom` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 165 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L165)

<a id="gate-ee1f6548351d3454"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())，前项的 else 分支` 生效时，`CopyAtom` 必须满足void 类型条件。 [cutlass@f3fde583 第 165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L165)

<a id="gate-b7131439b04d89a1"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())，前项的 else 分支` 生效时，`CopyAtom` 必须满足void 类型条件。 [cutlass@df18f5e4 第 165 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L165)

<a id="gate-e3c8f44907bba8ea"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，`threads_major` 必须大于 `0`。 [cutlass@e8ecfad7 第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L143)

<a id="gate-f56c77dc20970d6f"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，`threads_major` 必须大于 `0`。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L156)

<a id="gate-5948878386dcddb2"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，`threads_major` 必须大于 `0`。 [hpc-ops@383b07ad 第 143 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L143)

<a id="gate-e56b353569b579ca"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，`threads_major` 必须大于 `0`。 [hpc-ops@383b07ad 第 156 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L156)

<a id="gate-6f9b95beb498d44e"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，`threads_major` 必须大于 `0`。 [cutlass@f3fde583 第 143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L143)

<a id="gate-643b695aa53cab17"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，`threads_major` 必须大于 `0`。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L156)

<a id="gate-cf731cd8001e02c4"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，`threads_major` 必须大于 `0`。 [cutlass@df18f5e4 第 143 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L143)

<a id="gate-a168725f7c359cc5"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，`threads_major` 必须大于 `0`。 [cutlass@df18f5e4 第 156 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L156)

<a id="gate-0ca370c714eb9a7f"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，以下任选一项：（`threads_minor` 必须等于 `0`）；（`TileSizeK` 可被 `threads_minor` 整除）。 [cutlass@e8ecfad7 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L158)

<a id="gate-538be3128d36fd36"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，以下任选一项：（`threads_minor` 必须等于 `0`）；（`TileSizeK` 可被 `threads_minor` 整除）。 [hpc-ops@383b07ad 第 158 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L158)

<a id="gate-f4926875662687e6"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，以下任选一项：（`threads_minor` 必须等于 `0`）；（`TileSizeK` 可被 `threads_minor` 整除）。 [cutlass@f3fde583 第 158 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L158)

<a id="gate-c35a7b542e8ac7ba"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_mn_major<StrideType>())` 生效时，以下任选一项：（`threads_minor` 必须等于 `0`）；（`TileSizeK` 可被 `threads_minor` 整除）。 [cutlass@df18f5e4 第 158 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L158)

<a id="gate-b5c1cb7bcd50b089"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，以下任选一项：（`threads_minor` 必须等于 `0`）；（`TileSizeMN` 可被 `threads_minor` 整除）。 [cutlass@e8ecfad7 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L145)

<a id="gate-58fe1bf7543f15d5"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，以下任选一项：（`threads_minor` 必须等于 `0`）；（`TileSizeMN` 可被 `threads_minor` 整除）。 [hpc-ops@383b07ad 第 145 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L145)

<a id="gate-aebd13c6a23598ea"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，以下任选一项：（`threads_minor` 必须等于 `0`）；（`TileSizeMN` 可被 `threads_minor` 整除）。 [cutlass@f3fde583 第 145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L145)

<a id="gate-ddea67369567de98"></a> 当 `条件分支 (cutlass::gemm::detail::is_k_major<StrideType>())` 生效时，以下任选一项：（`threads_minor` 必须等于 `0`）；（`TileSizeMN` 可被 `threads_minor` 整除）。 [cutlass@df18f5e4 第 145 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L145)

## sm90_common · `::rs_smem_selector`

<a id="gate-1747659238124123"></a> `BLK_K0` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 176 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L176)

<a id="gate-6fd7da041970ea93"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@e8ecfad7 第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L183)

<a id="gate-e93056a567e0c415"></a> `BLK_K0` 可被 `8` 整除。 [hpc-ops@383b07ad 第 183 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L183)

<a id="gate-8f4666011d57c5ab"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@f3fde583 第 183 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L183)

<a id="gate-569fef7f1d0e97cc"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@df18f5e4 第 183 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L183)

<a id="gate-27c2cf4c8fc151e8"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cute-gemm@37f3a01e 第 252 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L252)

<a id="gate-964ecfaed22932df"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L259)

<a id="gate-8b989256178bf658"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 259 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L259)

<a id="gate-a2355c26d35911e3"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@f3fde583 第 259 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L259)

<a id="gate-fd372044ae8ef9bc"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 259 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L259)

<a id="gate-dad4944b9771fa78"></a> `BLK_MN0` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 175 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L175)

<a id="gate-ba2ae1f2645b6714"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@e8ecfad7 第 182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L182)

<a id="gate-aba68cfaf8bc9a91"></a> `BLK_MN0` 可被 `8` 整除。 [hpc-ops@383b07ad 第 182 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L182)

<a id="gate-ceab1903efff7263"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@f3fde583 第 182 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L182)

<a id="gate-0e33560a6403ccfa"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@df18f5e4 第 182 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L182)

<a id="gate-94c07c05539ea437"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) == 4)，条件分支 (is_ws_transposed_B)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cute-gemm@37f3a01e 第 198 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L198)

<a id="gate-b09529727f45e6f1"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) == 4)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，条件分支 (sizeof(ElementType) == 1 && is_ws_transposed_B)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cute-gemm@37f3a01e 第 229 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L229)

<a id="gate-640d0c6499d77c16"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，条件分支 (is_ws_transposed_B)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L205)

<a id="gate-3973f5dd48e8163a"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，条件分支 (sizeof(ElementType) == 1 && is_ws_transposed_B)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 236 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L236)

<a id="gate-bc654e1bebb4d6d5"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，条件分支 (is_ws_transposed_B)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 205 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L205)

<a id="gate-3adf5748d07c4d1d"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，条件分支 (sizeof(ElementType) == 1 && is_ws_transposed_B)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 236 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L236)

<a id="gate-f1e9c426d2bad8b2"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，条件分支 (is_ws_transposed_B)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@f3fde583 第 205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L205)

<a id="gate-6e517ebadf1be440"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，条件分支 (sizeof(ElementType) == 1 && is_ws_transposed_B)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@f3fde583 第 236 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L236)

<a id="gate-5a55dc6b9312d155"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，条件分支 (is_ws_transposed_B)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 205 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L205)

<a id="gate-d884e42735a6a8d7"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，条件分支 (sizeof(ElementType) == 1 && is_ws_transposed_B)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 236 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L236)

<a id="gate-8d13fe63a2235947"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) == 4)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，条件分支 (sizeof(ElementType) == 1 && is_ws_transposed_B)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{})` 必须等于 `0`。 [cute-gemm@37f3a01e 第 211 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L211)

<a id="gate-ca84b902ef6211d0"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，条件分支 (sizeof(ElementType) == 1 && is_ws_transposed_B)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L218)

<a id="gate-53fee4f2435c064f"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，条件分支 (sizeof(ElementType) == 1 && is_ws_transposed_B)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 218 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L218)

<a id="gate-46aeffc0e18792cc"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，条件分支 (sizeof(ElementType) == 1 && is_ws_transposed_B)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@f3fde583 第 218 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L218)

<a id="gate-0a6691b360387d15"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，条件分支 (sizeof(ElementType) == 1 && is_ws_transposed_B)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 218 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L218)

[返回SM90 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
