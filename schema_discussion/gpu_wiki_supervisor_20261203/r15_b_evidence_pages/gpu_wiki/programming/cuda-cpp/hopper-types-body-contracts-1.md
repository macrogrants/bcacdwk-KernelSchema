# HOPPER · 类型如何绑定到实现（1）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-e9da4ed0ed49b9"></a> `KernelScheduleCooperative` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `cutlass::gemm::collective::detail::is_input_fp8<ElementA, ElementB>()`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedCooperativeFP8FastAccum`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L135)

<a id="body-2093f76fa9938c"></a> `KernelScheduleCooperative` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `cutlass::gemm::collective::detail::is_input_fp8<ElementA, ElementB>()`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedCooperativeFP8FastAccum`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L140)

<a id="body-5c7555976935a0"></a> `KernelScheduleCooperative` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `cutlass::gemm::collective::detail::is_input_fp8<ElementA, ElementB>()`, `cutlass::gemm::KernelTmaWarpSpecializedCooperativeFP8FastAccum`, `cutlass::gemm::KernelTmaWarpSpecializedCooperative`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L121)

<a id="body-4ee6d51a39d85b"></a> `KernelScheduleCooperative` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `cutlass::gemm::collective::detail::is_input_fp8<ElementA, ElementB>()`, `cutlass::gemm::KernelTmaWarpSpecializedCooperativeFP8FastAccum`, `cutlass::gemm::KernelTmaWarpSpecializedCooperative`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L125)

<a id="body-de453473195d8f"></a> `KernelSchedulePingpong` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `cutlass::gemm::collective::detail::is_input_fp8<ElementA, ElementB>()`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedPingpongFP8FastAccum`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedPingpong`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L139)

<a id="body-599b097e37f01d"></a> `KernelSchedulePingpong` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `cutlass::gemm::collective::detail::is_input_fp8<ElementA, ElementB>()`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedPingpongFP8FastAccum`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedPingpong`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L144)

<a id="body-a843c9bf8ebdae"></a> `KernelSchedulePingpong` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `cutlass::gemm::collective::detail::is_input_fp8<ElementA, ElementB>()`, `cutlass::gemm::KernelTmaWarpSpecializedPingpongFP8FastAccum`, `cutlass::gemm::KernelTmaWarpSpecializedPingpong`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L125)

<a id="body-5f69efd4dac29f"></a> `KernelSchedulePingpong` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `cutlass::gemm::collective::detail::is_input_fp8<ElementA, ElementB>()`, `cutlass::gemm::KernelTmaWarpSpecializedPingpongFP8FastAccum`, `cutlass::gemm::KernelTmaWarpSpecializedPingpong`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L129)

<a id="body-21f9c374826063"></a> `PostprocessKernel` 通过 `FlashAttnBwdPostprocessConvertdQ` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `TileShape_MK`, `Element`, `ElementAccum`, `ArchTag`, `AttnKernel::CollectiveMainloop::NumMmaThreads`, `AttnKernel::CollectiveMainloop::TiledMmadQ`, `AttnKernel::CollectiveMainloop::dQ_swapAB`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L225)

<a id="body-5bd08f9e892268"></a> `PostprocessKerneldKV` 通过 `FlashAttnBwdPostprocessConvertdQ` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `TileShape_NK`, `Element`, `ElementAccum`, `ArchTag`, `AttnKernel::CollectiveEpilogue::NumEpilogueThreads`, `AttnKernel::CollectiveMainloop::TiledMmadKV`, `AttnKernel::CollectiveMainloop::dKV_swapAB`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L252)

<a id="body-2a6ea9e26cfb84"></a> `QuantType` 在编译时由 `cutlass` 的 `float_e2m1_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L127)

<a id="body-a83b3ce9b2b26a"></a> `QuantType` 在编译时由 `cutlass` 的 `float_e2m1_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L130)

<a id="body-01443676bd70e7"></a> `QuantType` 在编译时由 `cutlass` 的 `float_e4m3_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L116)

<a id="body-847b9153f0ab51"></a> `QuantType` 在编译时由 `cutlass` 的 `float_e4m3_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L116)

<a id="body-1aa882d68fbd8c"></a> `QuantType` 在编译时由 `cutlass` 的 `float_e4m3_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L116)

<a id="body-6ad3481ee16009"></a> `QuantType` 在编译时由 `cutlass` 的 `float_e5m2_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L91)

<a id="body-f7722053dd9d07"></a> `QuantType` 在编译时由 `cutlass` 的 `float_e5m2_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L91)

<a id="body-c1881be17b9592"></a> `QuantType` 在编译时由 `cutlass` 的 `float_e5m2_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L91)

<a id="body-8853375c0560d2"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L93)

<a id="body-a196999874f4df"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L123)

<a id="body-cbc7653b026e77"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L119)

<a id="body-4b3f062c03f878"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L119)

<a id="body-dd11f3957bfd5c"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L129)

<a id="body-d40f830cb5370f"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L93)

<a id="body-777fce368c197a"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L93)

<a id="body-95ae7d7b86a636"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L93)

<a id="body-32715d5b790b1f"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L93)

<a id="body-b57495a3742a77"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L119)

<a id="body-d75be77da02972"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L123)

<a id="body-5166149117dde7"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L123)

<a id="body-59f7fa2287ebdf"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L132)

<a id="body-da78510dd99b4c"></a> `QuantType` 在编译时由 `cutlass` 的 `int4b_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L93)

<a id="body-e787732f9b9c49"></a> 在 `run_flash_fwd_combine` 实例中显式绑定 `Arch, kBlockM, kBlockK, 4, false /*IsEvenK*/, Varlen, T, Tpartial`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_launch_template.h#L65)

<a id="body-91a804434f54e6"></a> 在 `run_flash_fwd_combine` 实例中显式绑定 `Arch, kBlockM, kBlockK, 5, false /*IsEvenK*/, Varlen, T, Tpartial`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_launch_template.h#L70)

<a id="body-91b96418740afe"></a> 在 `run_flash_fwd_combine` 实例中显式绑定 `Arch, kBlockM, kBlockK, 6, false /*IsEvenK*/, Varlen, T, Tpartial`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_launch_template.h#L72)

<a id="body-c84631c0f6ba36"></a> 在 `run_flash_fwd_combine` 实例中显式绑定 `Arch, kBlockM, kBlockK, 7, false /*IsEvenK*/, Varlen, T, Tpartial`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_launch_template.h#L74)

<a id="body-bce05cde5a15de"></a> 在 `run_flash_fwd_combine` 实例中显式绑定 `Arch, kBlockM, kBlockK, 8, false /*IsEvenK*/, Varlen, T, Tpartial`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_launch_template.h#L76)

<a id="body-43202a79e23bff"></a> 在 `run_flash_fwd` 实例中显式绑定 `Arch, kHeadDim, kHeadDimV, ClusterM, T, T_out, Is_causal, Is_local, Has_softcap, Varlen, PagedKVNonTMA, AppendKV && Varlen, HasQv, PackGQA, Split, V_colmajor`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L219)

<a id="body-66056c7ec475ed"></a> 在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 128, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1235)

<a id="body-f2f00534755db4"></a> 在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 192, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1238)

<a id="body-5bd3e6540ae50b"></a> 在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 256, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1241)

<a id="body-ca711afddfe2bf"></a> 在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 64, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1229)

<a id="body-e2630067f4a0c2"></a> 在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 96, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1232)

<a id="body-b8a1b4005bb41e"></a> 在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::half_t, 128, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1216)

<a id="body-a2ec52c81995ed"></a> 在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::half_t, 192, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1219)

<a id="body-91d995c18e25cd"></a> 在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::half_t, 256, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1222)

<a id="body-e3b4e4bea7115c"></a> 在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::half_t, 64, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1210)

<a id="body-0d2e977ef4f671"></a> 在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::half_t, 96, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1213)

<a id="body-7f873038b45976"></a> 在 `run_mha_bwd_constexpr` 实例中显式绑定 `Arch, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L1254)

<a id="body-5eb6ee953c31d6"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 128, 128, 64, Is_causal, Is_local, Has_softcap, 2, 2, false, false, false, 2, 4, 4, 4, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L328)

<a id="body-3bb3178294ca11"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 128, 128, 64, Is_causal, Is_local, Has_softcap, 2, 2, true, false, false, 2, 1, 2, 2, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L320)

<a id="body-a79c0ae3a4afa8"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 32, 64, 256, Is_causal, Is_local, Has_softcap, 1, 1, false, false, false, 2, 2, 2, 1, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L382)

<a id="body-c2c936d9de2b01"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 128, 128, Is_causal, Is_local, Has_softcap, 2, 2, false, false, false, 2, 2, 2, 2, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L358)

<a id="body-6cade528570749"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 128, 128, Is_causal, Is_local, Has_softcap, 2, 2, true, false, false, 2, 1, 2, 1, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L351)

<a id="body-1654069d4dc50f"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 128, 64, Is_causal, Is_local, Has_softcap, 2, 2, false, false, false, 2, 2, 4, 2, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L323)

<a id="body-fe824f526199ab"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 128, 96, Is_causal, Is_local, Has_softcap, 1, 2, false, false, false, 2, 2, 4, 2, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L339)

<a id="body-8e602d33ba5bcc"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 128, 96, Is_causal, Is_local, Has_softcap, 2, 2, false, false, false, 2, 2, 4, 2, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L341)

<a id="body-2c2befc0b9f0ad"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 128, 96, Is_causal, Is_local, Has_softcap, 2, 2, true, false, false, 2, 1, 2, 1, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L337)

<a id="body-74a8d80c94639e"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 64, 192, Is_causal, Is_local, Has_softcap, 1, 1, false, false, false, 2, 2, 2, 2, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L369)

<a id="body-063bcc0c6dd0bd"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 64, 256, Is_causal, Is_local, Has_softcap, 1, 1, false, false, false, 2, 4, 2, 2, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L385)

<a id="body-d55e941ce56c04"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 80, 192, Is_causal, Is_local, Has_softcap, 1, 2, false, true, false, 2, 4, 2, 2, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L371)

<a id="body-70e310bc049374"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 80, 256, Is_causal, Is_local, Has_softcap, 1, 1, false, true, true, 2, 1, 1, 1, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L380)

<a id="body-0bf43ab4d807ea"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 96, 128, Is_causal, Is_local, Has_softcap, 1, 2, false, false, false, 2, 2, 2, 2, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L356)

<a id="body-df03dcd0ceff52"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 64, 96, 192, Is_causal, Is_local, Has_softcap, 1, 1, false, true, false, 3, 1, 1, 1, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L367)

<a id="body-787ac1a9c2735b"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 80, 128, 128, Is_causal, Is_local, Has_softcap, 2, 2, true, false, true, 2, 1, 2, 1, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L353)

<a id="body-5c81e921341e15"></a> 在 `run_mha_bwd_dispatch` 实例中显式绑定 `Arch, T, 96, 128, 64, Is_causal, Is_local, Has_softcap, 2, 2, true, false, true, 2, 1, 2, 2, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L317)

<a id="body-82a867fe8f716f"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L344)

<a id="body-9d0b1823397575"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L351)

<a id="body-e7d81616dec4e1"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L355)

<a id="body-7de6c732aec1e1"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L359)

<a id="body-3cd3b5883b9020"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L338)

<a id="body-121c2bd9f3f3ff"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L341)

<a id="body-a3d57cb9249489"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 128, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L277)

<a id="body-b26485bac3f7de"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 192, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L284)

<a id="body-0a074146729fc5"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 192, 192, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L288)

<a id="body-921285eb529555"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 256, 256, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L292)

<a id="body-ce6707013edac7"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 64, 256, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L266)

<a id="body-deb947a6149db3"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 64, 512, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L264)

<a id="body-4c1ecdba2bd454"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 64, 64, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L270)

<a id="body-0fe25e86b22775"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 96, 96, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L274)

<a id="body-5e28b79bf7ecbd"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 128, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L314)

<a id="body-4e91c9d55ec9f7"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 192, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L321)

<a id="body-7d948fdf1e32ef"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 192, 192, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L325)

<a id="body-61c2ff8a864259"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 256, 256, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L329)

<a id="body-eb144faec120e0"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 64, 256, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L303)

<a id="body-968369cba1d106"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 64, 512, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L301)

<a id="body-798d0a757afb57"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 64, 64, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L307)

<a id="body-7b022e8619158d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 96, 96, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L311)

<a id="body-b1801cf7206145"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::bfloat16_t, float, 128`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine.cu#L13)

<a id="body-97c70ec47ff134"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::bfloat16_t, float, 128`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L401)

[返回HOPPER 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
