# SM90 mma · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-7bbc271d5b6fd23"></a> `CollectiveMainloopBwdSm90`。排除以下情形（（`Deterministic` 必须为真）且（`Slice_dQKV_Mma` 必须为真））。 [原特化第 268 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L268)

<a id="pred-1be091ab692ba19"></a> `CollectiveMainloopBwdSm90::mma`。条件分支 (!Slice_dQKV_Mma)，前项的 else 分支 生效时，排除以下情形（（`Slice_dQKV_Mma` 必须为真）且（`Mma_dKV_is_RS` 必须为真））。 [原特化第 969 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L969)

<a id="pred-fd1133136152bdd"></a> `MakeTensor<SM90::GMMA::sparse_smem_desc<MajorMode>>::operator()`。迭代器须采用所需的稀疏指针表示；实际模板参数 `TEngine`。 [原特化第 118 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L118)

<a id="pred-49e56e0fe2baaff"></a> `MakeTensor<SM90::GMMA::sparse_smem_desc<MajorMode>>::operator()`。迭代器须采用所需的稀疏指针表示；实际模板参数 `TEngine`。 [原特化第 118 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L118)

<a id="pred-83c057e9c07a2ff"></a> `MakeTensor<SM90::GMMA::sparse_smem_desc<MajorMode>>::operator()`。迭代器须采用所需的稀疏指针表示；实际模板参数 `TEngine`。 [原特化第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L118)

[返回SM90 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-767a0c528)
