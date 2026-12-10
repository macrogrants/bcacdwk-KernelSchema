# wgmma · 精确指令变体（8）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n88k64-f32-e5m2-e4m3-8275f80"></a> **`wgmma.mma_async.sp.sync.aligned.m64n88k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×88×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L46956)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n88k64-f32-e5m2-e5m2-bce39b2"></a> **`wgmma.mma_async.sp.sync.aligned.m64n88k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×88×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L54464)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k16-f32-tf32-tf32-e259039"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3598)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k32-f16-f16-f16-5929ef4"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L76)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k32-f32-bf16-bf16-0f3fb7d"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2344)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k32-f32-f16-f16-5c8f033"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1088)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-f16-e4m3-e4m3-66b3cd4"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L14142)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-f16-e4m3-e5m2-c8af364"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L16298)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-f16-e5m2-e4m3-801f65e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L18454)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-f16-e5m2-e5m2-88a9606"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L20610)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-f32-e4m3-e4m3-29d9ec6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L14236)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-f32-e4m3-e5m2-129fa0c"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L16392)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-f32-e5m2-e4m3-e71056d"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L18548)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-f32-e5m2-e5m2-22e0f1b"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L20704)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-s32-s8-s8-d9a16f5"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L4796)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-s32-s8-s8-satfinite-39d39ed"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L4841)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-s32-s8-u8-eef28ae"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L7132)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-s32-s8-u8-satfinite-4b1d53f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L7177)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-s32-u8-s8-edcf8ae"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L9468)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-s32-u8-s8-satfinite-71e1cf7"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L9513)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-s32-u8-u8-6858c5b"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L11804)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n8k64-s32-u8-u8-satfinite-11eab16"></a> **`wgmma.mma_async.sp.sync.aligned.m64n8k64.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×8×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L11849)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k16-f32-tf32-tf32-0958aa2"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L4037)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k32-f16-f16-f16-ac51213"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L503)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k32-f32-bf16-bf16-07d84b3"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2811)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k32-f32-f16-f16-86d57e9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1555)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-f16-e4m3-e4m3-ce11f0f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L14969)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-f16-e4m3-e5m2-8be8a56"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L17125)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-f16-e5m2-e4m3-5111389"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L19281)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-f16-e5m2-e5m2-0d5891f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L21437)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-f32-e4m3-e4m3-3b94915"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L15093)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-f32-e4m3-e5m2-b9a7767"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L17249)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-f32-e5m2-e4m3-e7f84c6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L19405)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-f32-e5m2-e5m2-817e839"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L21561)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-s32-s8-s8-06ed0c9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L5219)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-s32-s8-s8-satfinite-7d7e466"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L5291)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-s32-s8-u8-14d4020"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L7555)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-s32-s8-u8-satfinite-63c31fa"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L7627)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-s32-u8-s8-60274cf"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L9891)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-s32-u8-s8-satfinite-e22d214"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L9963)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-s32-u8-u8-5bc9c96"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L12227)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n96k64-s32-u8-u8-satfinite-c0f53a9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n96k64.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L12299)

<a id="form-wgmma-mma-async-sync-aligned-m64n-1081b3e"></a> **`wgmma.mma_async.sync.aligned.m64n`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/gmma_impl.cuh#L45)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k16-f16-f16-f16-9b11400"></a> **`wgmma.mma_async.sync.aligned.m64n104k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L818)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k16-f32-bf16-bf16-5e94dee"></a> **`wgmma.mma_async.sync.aligned.m64n104k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L8304)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k16-f32-f16-f16-7efe438"></a> **`wgmma.mma_async.sync.aligned.m64n104k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L4104)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k32-f16-e4m3-e4m3-7aa52c7"></a> **`wgmma.mma_async.sync.aligned.m64n104k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L29857)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k32-f16-e4m3-e5m2-2775156"></a> **`wgmma.mma_async.sync.aligned.m64n104k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L36885)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k32-f16-e5m2-e4m3-58ef598"></a> **`wgmma.mma_async.sync.aligned.m64n104k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L43913)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k32-f16-e5m2-e5m2-e5024d2"></a> **`wgmma.mma_async.sync.aligned.m64n104k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L50941)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k32-f32-e4m3-e4m3-1b8dd00"></a> **`wgmma.mma_async.sync.aligned.m64n104k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L29977)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k32-f32-e4m3-e5m2-76545e6"></a> **`wgmma.mma_async.sync.aligned.m64n104k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L37005)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k32-f32-e5m2-e4m3-b509822"></a> **`wgmma.mma_async.sync.aligned.m64n104k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L44033)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k32-f32-e5m2-e5m2-f5959b2"></a> **`wgmma.mma_async.sync.aligned.m64n104k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L51061)

<a id="form-wgmma-mma-async-sync-aligned-m64n104k8-f32-tf32-tf32-3933a45"></a> **`wgmma.mma_async.sync.aligned.m64n104k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×104×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L12453)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k16-f16-f16-f16-a8d1cc8"></a> **`wgmma.mma_async.sync.aligned.m64n112k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L939)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k16-f32-bf16-bf16-84ad74b"></a> **`wgmma.mma_async.sync.aligned.m64n112k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L8456)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k16-f32-f16-f16-69b22b1"></a> **`wgmma.mma_async.sync.aligned.m64n112k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L4256)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-f16-e4m3-e4m3-c1cc6d7"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L30115)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-f16-e4m3-e5m2-d030df0"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L37143)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-f16-e5m2-e4m3-dd29df4"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L44171)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-f16-e5m2-e5m2-bf6f41b"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L51199)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-f32-e4m3-e4m3-1591d0a"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L30236)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-f32-e4m3-e5m2-2ce612b"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L37264)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-f32-e5m2-e4m3-a3eecfc"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L44292)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-f32-e5m2-e5m2-efa8485"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L51320)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-s32-s8-s8-0ede83c"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L15982)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-s32-s8-s8-satfinite-f99f580"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L16052)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-s32-s8-u8-6759653"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L19154)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-s32-s8-u8-satfinite-8217846"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L19224)

[返回wgmma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
