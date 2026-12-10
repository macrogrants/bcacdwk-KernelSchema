# ldmatrix · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-ldmatrix-sync-aligned-m16n16-x1-trans-shared-b8-f93f36f"></a> **`ldmatrix.sync.aligned.m16n16.x1.trans.shared.b8`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L107)

<a id="form-ldmatrix-sync-aligned-m16n16-x1-trans-shared-cta-b8-78c269c"></a> **`ldmatrix.sync.aligned.m16n16.x1.trans.shared::cta.b8`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L539)

<a id="form-ldmatrix-sync-aligned-m16n16-x1-trans-shared-cta-b8x16-b4x16-p64-e3aba2f"></a> **`ldmatrix.sync.aligned.m16n16.x1.trans.shared::cta.b8x16.b4x16_p64`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L560)

<a id="form-ldmatrix-sync-aligned-m16n16-x2-trans-shared-b8-0861f6a"></a> **`ldmatrix.sync.aligned.m16n16.x2.trans.shared.b8`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L138)

<a id="form-ldmatrix-sync-aligned-m16n16-x2-trans-shared-cta-b8-a220930"></a> **`ldmatrix.sync.aligned.m16n16.x2.trans.shared::cta.b8`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L545)

<a id="form-ldmatrix-sync-aligned-m16n16-x2-trans-shared-cta-b8x16-b4x16-p64-044749c"></a> **`ldmatrix.sync.aligned.m16n16.x2.trans.shared::cta.b8x16.b4x16_p64`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L566)

<a id="form-ldmatrix-sync-aligned-m8n16-x1-shared-b8x16-b4x16-p64-f36044b"></a> **`ldmatrix.sync.aligned.m8n16.x1.shared.b8x16.b4x16_p64`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L171)

<a id="form-ldmatrix-sync-aligned-m8n16-x1-shared-b8x16-b6x16-p32-c67fed5"></a> **`ldmatrix.sync.aligned.m8n16.x1.shared.b8x16.b6x16_p32`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L193)

<a id="form-ldmatrix-sync-aligned-m8n16-x2-shared-b8x16-b4x16-p64-79ebf7f"></a> **`ldmatrix.sync.aligned.m8n16.x2.shared.b8x16.b4x16_p64`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L215)

<a id="form-ldmatrix-sync-aligned-m8n16-x2-shared-b8x16-b6x16-p32-f37c12d"></a> **`ldmatrix.sync.aligned.m8n16.x2.shared.b8x16.b6x16_p32`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L237)

<a id="form-ldmatrix-sync-aligned-m8n16-x4-shared-b8x16-b4x16-p64-19bdc8c"></a> **`ldmatrix.sync.aligned.m8n16.x4.shared.b8x16.b4x16_p64`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L259)

<a id="form-ldmatrix-sync-aligned-m8n16-x4-shared-b8x16-b6x16-p32-8c69e2f"></a> **`ldmatrix.sync.aligned.m8n16.x4.shared.b8x16.b6x16_p32`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b8x16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100.hpp#L281)

<a id="form-ldmatrix-sync-aligned-m8n8-x2-shared-b16-82e6d4c"></a> **`ldmatrix.sync.aligned.m8n8.x2.shared.b16`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L506)

<a id="form-ldmatrix-sync-aligned-m8n8-x2-trans-shared-b16-1d63fc7"></a> **`ldmatrix.sync.aligned.m8n8.x2.trans.shared.b16`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L501)

<a id="form-ldmatrix-sync-aligned-m8n8-x4-shared-b16-cc9a68c"></a> **`ldmatrix.sync.aligned.m8n8.x4.shared.b16`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L465)

<a id="form-ldmatrix-sync-aligned-m8n8-x4-trans-shared-b16-50c1802"></a> **`ldmatrix.sync.aligned.m8n8.x4.trans.shared.b16`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L460)

<a id="form-ldmatrix-sync-aligned-trans-m8n8-x4-shared-b16-f4a4742"></a> **`ldmatrix.sync.aligned.trans.m8n8.x4.shared.b16`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mma.cuh#L130)

<a id="form-ldmatrix-sync-aligned-x1-m8n8-shared-b16-b7286f4"></a> **`ldmatrix.sync.aligned.x1.m8n8.shared.b16`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 1；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L92)

<a id="form-ldmatrix-sync-aligned-x1-trans-m8n8-shared-b16-4edccd5"></a> **`ldmatrix.sync.aligned.x1.trans.m8n8.shared.b16`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 1；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L152)

<a id="form-ldmatrix-sync-aligned-x2-m8n8-shared-b16-2f00052"></a> **`ldmatrix.sync.aligned.x2.m8n8.shared.b16`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L112)

<a id="form-ldmatrix-sync-aligned-x2-trans-m8n8-shared-b16-75f1a66"></a> **`ldmatrix.sync.aligned.x2.trans.m8n8.shared.b16`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 2；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L172)

<a id="form-ldmatrix-sync-aligned-x4-m8n8-shared-b16-a50b44e"></a> **`ldmatrix.sync.aligned.x4.m8n8.shared.b16`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L132)

<a id="form-ldmatrix-sync-aligned-x4-trans-m8n8-shared-b16-e42e73e"></a> **`ldmatrix.sync.aligned.x4.trans.m8n8.shared.b16`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。使用转置片段布局；该形式的向量宽或重复数为 4；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L192)

<a id="form-ldmatrix-x4-5991e16"></a> **`ldmatrix.x4`**。一个 warp 共同从共享内存读矩阵 fragment 到寄存器。该形式的向量宽或重复数为 4。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L910)

[返回ldmatrix 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
