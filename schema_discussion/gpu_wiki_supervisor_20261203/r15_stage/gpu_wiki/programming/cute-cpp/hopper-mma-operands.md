# SM90 GMMA · 由输入来源、N 和累加类型算每 lane 的寄存器

改 GMMA 模板时，先确认 SS/RS、稠密/稀疏与累加精度，再计算每 lane 的接口大小。下列规则从 e8ecfad7 的完整 atom 族交叉核出，旧修订只在源签名和数量同样成立时并入。

<a id="ss-rs"></a>

### A 的 shared descriptor 可以直接替换成寄存器指针吗

不能把相同元素的不同来源当成同一 ABI。对固定 CUTLASS 的四份 SM90 GMMA 头（常规/扩展、稠密/稀疏），逐条核对到 2,112 个 M=64 atom。SS 的 A 和 B 各传一个 uint64_t shared descriptor。RS 的 B 仍用一个 descriptor，A 改为每个参与 lane 的四个 uint32_t 寄存器。需把 A 按该 atom 的线程/值映射分片；指针的低 32 位不是四项数据。部分 RS 模板还显式要求 A 为 K-major。[RS 的 A、B 与 major 断言](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L95-L111)

<a id="accumulator"></a>

### N 由 16 改成 24 后，每 lane 要增加几个累加器

一个 warpgroup 有 128 个 lane。M=64 时，每个 lane 覆盖 64N/128 = N/2 个逻辑输出元素。F32 累加器需要 N/2 个 float，S32 使用 N/2 个 uint32_t 接口字，F16 把两个半精度结果打包，一个 lane 只需 N/4 个 uint32_t。N=16→24 分别从 8→12 或 4→6。上述固定 atom 的 DRegisters 为 void，fma 直接读写 C 的累加参数。这是 atom 调用的 ABI，不是 kernel 的 registers/thread；后者还包含地址、指令临时量和分配粒度。[N=24 的半精度累加分片](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L100-L112) · [N=24 的整数累加](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L20059-L20076)

<a id="sparsity"></a>

### 既有稠密调用改成稀疏时还缺哪项输入

稀疏 atom 增加一个 uint32_t 的 E metadata 寄存器；SS/RS 与累加器的数量关系仍按上两段。下表 K 是这批实际指令的逻辑 K，稀疏路径在此列出的对应值为稠密的两倍。切换不只是把 K 改大，还要准备符合该变体要求的压缩数据和元数据。

| 乘数格式 | 本批累加类型 | 稠密 K | 稀疏 K |
|---|---|---|---|
| TF32 × TF32 | F32 | 8 | 16 |
| FP16 × FP16 | F16 或 F32 | 16 | 32 |
| BF16 × BF16 | F32 | 16 | 32 |
| E4M3/E5M2 的四种有序组合 | F16 或 F32 | 32 | 64 |
| 有符号/无符号八位整数的四种有序组合 | S32 | 32 | 64 |

实际 N 和排列组合依该 atom。给一个实测得到的 kernel 名时，先核真正实例的输入、主序和稀疏元数据，再用 N 推寄存器数。[S8×U8 稀疏实例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L20059-L20096)

<a id="warp-control"></a>

### 同一套公式能拿来算 SM80 warp MMA 吗

SM80 的 SM80_16x8x16_F32F16F16F32_TN 是另一个作用域。其每个 lane 的 A/B 分别是 4/2 个 uint32_t，C 和 D 分别是 4 个 float；D 是独立目的寄存器。32 个 lane 合计 128 个输出，正好是 16×8。把 SM90 的 128-lane 和 D=void 套到这里，两处都会算错。[SM80 的明确 C 与 D 参数](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm80.hpp#L158-L185)

<a id="host-check"></a>

### 在编译前检验一项源码 ABI

以下断言只解析固定公开头，不执行设备指令。N=24 的 SM90 稀疏 S8×U8 SS 有 12 个累加器字，A/B 各一个 64 位 descriptor，E 是一个 32 位字。

~~~cpp
#include <type_traits>
#include <cute/arch/mma_sm90_gmma_sparse.hpp>
#include <cute/arch/mma_sm90_gmma_sparse_ext.hpp>
#include <cute/arch/mma_sm80.hpp>
using Hopper = cute::SM90::GMMA::SPARSE::GMMA_64x24x64_S32S8U8_SS_TN<>;
using Ampere = cute::SM80_16x8x16_F32F16F16F32_TN;
static_assert(std::extent_v<Hopper::ARegisters> == 1);
static_assert(std::extent_v<Hopper::ERegisters> == 1);
static_assert(std::extent_v<Hopper::CRegisters> == 12);
static_assert(std::is_void_v<Hopper::DRegisters>);
static_assert(std::extent_v<Ampere::DRegisters> == 4);
~~~

[返回SM90 GMMA 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

<a id="trait-layout"></a>

### 如何从 atom 的值布局得到 A/B/C 的不同分区

这组 2,112 个 SM90 traits 对同一个 M=64 warpgroup 采用 Shape_MNK=(64,N,K)、ThrID=128。B 在其共享描述符下使用 ABLayout<N,K>，累加器使用 CLayout_64xN。SS 的 A 使用 ABLayout<64,K>；RS 的 A 改为对应的 ALayout_64xK 去布置寄存器 fragment。稀疏形式还以 ELayout_64xK 给 E metadata 做独立映射。比如 N=24、K=64 的稀疏 S8×U8：B 布局的形状参数是 (24,64)，C 取 64×24，E 随 K=64。三者不能用同一个布局代替。先按此 traits 分片，再用上一段的每 lane 寄存器数核调用接口。[稀疏扩展 atom 的定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse_ext.hpp#L5503-L5516)
