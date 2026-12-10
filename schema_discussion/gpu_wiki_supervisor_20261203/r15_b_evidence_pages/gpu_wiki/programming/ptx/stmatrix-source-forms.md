# stmatrix · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-stmatrix-sync-aligned-m16n8-x1-trans-shared-b8-a2112ae"></a> **`stmatrix.sync.aligned.m16n8.x1.trans.shared.b8`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L307)

<a id="form-stmatrix-sync-aligned-m16n8-x2-trans-shared-b8-4d95f97"></a> **`stmatrix.sync.aligned.m16n8.x2.trans.shared.b8`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L329)

<a id="form-stmatrix-sync-aligned-m16n8-x4-trans-shared-b8-359064b"></a> **`stmatrix.sync.aligned.m16n8.x4.trans.shared.b8`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L351)

<a id="form-stmatrix-sync-aligned-m8n8-x1-shared-b16-6f0826e"></a> **`stmatrix.sync.aligned.m8n8.x1.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L654)

<a id="form-stmatrix-sync-aligned-m8n8-x1-trans-shared-b16-20c99ec"></a> **`stmatrix.sync.aligned.m8n8.x1.trans.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L649)

<a id="form-stmatrix-sync-aligned-m8n8-x2-shared-b16-ee16032"></a> **`stmatrix.sync.aligned.m8n8.x2.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L642)

<a id="form-stmatrix-sync-aligned-m8n8-x2-trans-shared-b16-d4b7dc7"></a> **`stmatrix.sync.aligned.m8n8.x2.trans.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L637)

<a id="form-stmatrix-sync-aligned-m8n8-x4-shared-b16-f0de858"></a> **`stmatrix.sync.aligned.m8n8.x4.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L630)

<a id="form-stmatrix-sync-aligned-m8n8-x4-trans-shared-b16-3919d2b"></a> **`stmatrix.sync.aligned.m8n8.x4.trans.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L625)

<a id="form-stmatrix-sync-aligned-x1-m8n8-shared-b16-ea336c1"></a> **`stmatrix.sync.aligned.x1.m8n8.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L51)

<a id="form-stmatrix-sync-aligned-x1-trans-m8n8-shared-b16-bcc4207"></a> **`stmatrix.sync.aligned.x1.trans.m8n8.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L111)

<a id="form-stmatrix-sync-aligned-x2-m8n8-shared-b16-acf3062"></a> **`stmatrix.sync.aligned.x2.m8n8.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L71)

<a id="form-stmatrix-sync-aligned-x2-m8n8-shared-b16-trans-457c1c1"></a> **`stmatrix.sync.aligned.x2.m8n8.shared.b16.trans`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L59)

<a id="form-stmatrix-sync-aligned-x2-trans-m8n8-shared-b16-ea19724"></a> **`stmatrix.sync.aligned.x2.trans.m8n8.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L131)

<a id="form-stmatrix-sync-aligned-x4-m8n8-shared-b16-cb4b252"></a> **`stmatrix.sync.aligned.x4.m8n8.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L91)

<a id="form-stmatrix-sync-aligned-x4-m8n8-shared-b16-trans-63c50ca"></a> **`stmatrix.sync.aligned.x4.m8n8.shared.b16.trans`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L72)

<a id="form-stmatrix-sync-aligned-x4-trans-m8n8-shared-b16-5155ec7"></a> **`stmatrix.sync.aligned.x4.trans.m8n8.shared.b16`**。一个 warp 将寄存器矩阵 fragment 写到共享内存。使用转置片段布局；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L151)

[返回stmatrix 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
