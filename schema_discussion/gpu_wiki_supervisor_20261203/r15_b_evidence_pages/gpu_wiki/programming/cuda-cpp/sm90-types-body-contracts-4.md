# SM90 · 类型如何绑定到实现（4）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-1488feacacd082"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 96, 96, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_sm90.cu#L8)

<a id="body-dc9d6c76a5cb5c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 96, 96, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_packgqa_sm90.cu#L8)

<a id="body-46088df8480d41"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 96, 96, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_softcap_sm90.cu#L8)

<a id="body-060fe65b0d36cd"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 96, 96, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_softcap_packgqa_sm90.cu#L8)

<a id="body-f8a35a12766d78"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 96, 96, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_paged_sm90.cu#L8)

<a id="body-f7fd5ddb96b9c5"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 96, 96, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_paged_softcap_sm90.cu#L8)

<a id="body-e500be033059f3"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 96, 96, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_split_sm90.cu#L8)

<a id="body-b108c65433c5eb"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 96, 96, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_split_softcap_sm90.cu#L8)

<a id="body-ef03afc53087d0"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 96, 96, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_paged_split_sm90.cu#L8)

<a id="body-1cdf801b8e5a98"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::half_t, 96, 96, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim96_fp16_paged_split_softcap_sm90.cu#L8)

<a id="body-c18c456a5f3bf8"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L161)

<a id="body-fd89c1f9c1b476"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L161)

<a id="body-9970dec73ee767"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L173)

<a id="body-b5ae388969c8e7"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L173)

<a id="body-34426d5f460063"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L161)

<a id="body-51256e1574b6e3"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L173)

<a id="body-e87812946c06ff"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L160)

<a id="body-86d5795099d9fe"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L136)

<a id="body-48381ce7cd7f58"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L161)

<a id="body-639678cea0d1a2"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L172)

<a id="body-de2bbfed7917d6"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L165)

<a id="body-ef24545cd4e407"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L165)

<a id="body-13028b674bde36"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L177)

<a id="body-79e07fa492adf3"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L177)

<a id="body-4b0b1353bb2e87"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L165)

<a id="body-cc5389e1f9c92a"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L177)

<a id="body-df72da68c31319"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L164)

<a id="body-351ff6833df3a0"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L140)

<a id="body-3c820c550ff029"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L165)

<a id="body-1e543491706a15"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L176)

<a id="body-ee38780ab488ae"></a> `CollectiveMainloopBwdSm90`。`AtomLayoutSdP` 通过 `conditional_t` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `!SdP_swapAB`, `Layout<Shape<Int<AtomLayoutMSdP>, Int<NumMmaWarpGroups / AtomLayoutMSdP>, _1>>`, `Layout<Shape<Int<NumMmaWarpGroups / AtomLayoutMSdP>, Int<AtomLayoutMSdP>, _1>>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L87)

<a id="body-253ba1da13a59d"></a> `CollectiveMainloopBwdSm90`。`AtomLayoutdKV` 通过 `conditional_t` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `!dKV_swapAB`, `Layout<Shape<Int<AtomLayoutNdKV>, Int<NumMmaWarpGroups / AtomLayoutNdKV>, _1>>`, `Layout<Shape<Int<NumMmaWarpGroups / AtomLayoutNdKV>, Int<AtomLayoutNdKV>, _1>>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L105)

<a id="body-a52bf7cd553ee3"></a> `CollectiveMainloopBwdSm90`。`AtomLayoutdQ` 通过 `conditional_t` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `!dQ_swapAB`, `Layout<Shape<Int<AtomLayoutMdQ>, Int<NumMmaWarpGroups / AtomLayoutMdQ>, _1>>`, `Layout<Shape<Int<NumMmaWarpGroups / AtomLayoutMdQ>, Int<AtomLayoutMdQ>, _1>>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L123)

<a id="body-ebfd13428a234e"></a> `CollectiveMainloopBwdSm90`。`SmemLayoutPdS` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomPdS`, `_1`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L160)

<a id="body-8a8c6d6039779c"></a> `CollectiveMainloopBwdSm90`。`SmemLayoutPdSt` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L188)

<a id="body-a9440c286b4668"></a> `CollectiveMainloopBwdSm90`。`SmemLayoutQt` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `TileShape_MNK`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L176)

<a id="body-8bca07018424b2"></a> `CollectiveMainloopBwdSm90`。`SmemLayoutdOt` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `TileShape_MNK`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L180)

<a id="body-f05424e915e52c"></a> `CollectiveMainloopBwdSm90`。`TileShapeAtomSdP` 通过 `conditional_t` 构造层级的形状，模板实参按此版声明的顺序为 `!SdP_swapAB`, `Shape<Int<kBlockM>, Int<kBlockN / (NumMmaWarpGroups / AtomLayoutMSdP)>, Int<kHeadDim>>`, `Shape<Int<kBlockN>, Int<kBlockM / AtomLayoutMSdP>, Int<kHeadDim>>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L82)

<a id="body-b34b8191ed8fc0"></a> `CollectiveMainloopBwdSm90`。`TileShapeAtomdKV` 通过 `conditional_t` 构造层级的形状，模板实参按此版声明的顺序为 `!dKV_swapAB`, `Shape<Int<kBlockN>, Int<kHeadDim / (NumMmaWarpGroups / AtomLayoutNdKV)>, Int<kBlockM>>`, `Shape<Int<kHeadDim>, Int<kBlockN / AtomLayoutNdKV>, Int<kBlockM>>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L100)

<a id="body-e8a3fbb12dbf60"></a> `CollectiveMainloopBwdSm90`。`TileShapeAtomdQ` 通过 `conditional_t` 构造层级的形状，模板实参按此版声明的顺序为 `!dQ_swapAB`, `Shape<Int<kBlockM>, Int<kHeadDim / (NumMmaWarpGroups / AtomLayoutMdQ)>, Int<kBlockN>>`, `Shape<Int<kHeadDim>, Int<kBlockM / AtomLayoutMdQ>, Int<kBlockN>>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L118)

<a id="body-d62a4903de5987"></a> `CollectiveMainloopFwdSm90`。`ShapeQPacked` 通过 `conditional_t` 构造层级的形状，模板实参按此版声明的顺序为 `!PackGQA`, `ShapeQKV`, `cute::Shape<cute::Shape<int32_t, int32_t>, int32_t, int32_t, int32_t>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L240)

<a id="body-4b1a176f23f0ba"></a> `CollectiveMainloopFwdSm90`。`SmemLayoutVtMma` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomVtMma`, `TileShape_MNK_PV`, `_1`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L146)

<a id="body-d7f67a65306c63"></a> `CollectiveMainloopFwdSm90`。`SmemLayoutVt` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomVt`, `TileShape_MNK_PV`, `_1`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L139)

<a id="body-d89bd560371bfb"></a> `CollectiveMma`。`GmmaSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L182)

<a id="body-bd2b6b98954e06"></a> `CollectiveMma`。`GmmaSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L188)

<a id="body-6e98af7ddfba8b"></a> `CollectiveMma`。`GmmaSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L270)

<a id="body-7387559f95deb5"></a> `CollectiveMma`。`GmmaSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L187)

<a id="body-45bed0dd84e5da"></a> `CollectiveMma`。`GmmaSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L187)

<a id="body-d9e65e5554c8c8"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm90BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `MMajorSFA ? cute::GMMA::Major::MN : cute::GMMA::Major::K`, `NMajorSFB ? cute::GMMA::Major::MN : cute::GMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L159)

<a id="body-db01428123274c"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm90BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `MMajorSFA ? cute::GMMA::Major::MN : cute::GMMA::Major::K`, `NMajorSFB ? cute::GMMA::Major::MN : cute::GMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L159)

<a id="body-0f6a47bd4c60f3"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm90BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `MMajorSFA ? cute::GMMA::Major::MN : cute::GMMA::Major::K`, `NMajorSFB ? cute::GMMA::Major::MN : cute::GMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L159)

<a id="body-e8d90ebefeaf70"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm90BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `MMajorSFA ? cute::GMMA::Major::MN : cute::GMMA::Major::K`, `NMajorSFB ? cute::GMMA::Major::MN : cute::GMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L157)

<a id="body-7546f81ade295c"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm90BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `MMajorSFA ? cute::GMMA::Major::MN : cute::GMMA::Major::K`, `NMajorSFB ? cute::GMMA::Major::MN : cute::GMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L159)

<a id="body-db8226829605c3"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm90BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `MMajorSFA ? cute::GMMA::Major::MN : cute::GMMA::Major::K`, `NMajorSFB ? cute::GMMA::Major::MN : cute::GMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L159)

<a id="body-c5d001cc45a0c4"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm90BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `MMajorSFA ? cute::GMMA::Major::MN : cute::GMMA::Major::K`, `NMajorSFB ? cute::GMMA::Major::MN : cute::GMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L159)

<a id="body-aade71cb3a5d19"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L169)

<a id="body-32dedc39f51a72"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L128)

<a id="body-076f76399f03a0"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L130)

<a id="body-0c613d84046a3d"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L169)

<a id="body-c09649d9be9d78"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L126)

<a id="body-7754acdf39b916"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L127)

<a id="body-0060b87c56a47c"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L169)

<a id="body-34bf0fabfe2602"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L167)

<a id="body-70c467ee41fb14"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L147)

<a id="body-da9878df13477f"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L132)

<a id="body-1b7eac5eca0588"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L132)

<a id="body-faf1e9fe213ba0"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L130)

<a id="body-12aee105c05d5a"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L130)

<a id="body-e422f8ab91090b"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L130)

<a id="body-4f1aee315459c7"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L130)

<a id="body-418157d8b7c45a"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L125)

<a id="body-d91357ad34ad38"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L124)

<a id="body-d6a1b80214e371"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L132)

<a id="body-67439cd70c8c1b"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L125)

<a id="body-90bd20d182a412"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L147)

<a id="body-9fa10caccc50a9"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L148)

<a id="body-7719fe70f09118"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L169)

<a id="body-e3f0a018dfcb57"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L126)

<a id="body-139b86f7b5dc1f"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L169)

<a id="body-e14b0b95f53990"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L130)

<a id="body-180691528404ca"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L129)

<a id="body-4455b6b7dcf040"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L131)

<a id="body-0dbdff6798d81b"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L143)

<a id="body-d80c93580395b5"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L128)

<a id="body-c44f593fba84da"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L169)

<a id="body-10e0a259cde99b"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L166)

<a id="body-3fa15abb67ce66"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L164)

<a id="body-0258b122fe74f9"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L165)

<a id="body-eceeb053c5a22d"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L164)

<a id="body-2079ac6078a0fe"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L165)

[返回SM90 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
