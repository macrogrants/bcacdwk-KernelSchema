# CuTe C++ · 为例 89 的两个操作数生成 scale 布局

<a id="example-89"></a>

## 选定实现与输入类型

NVIDIA CUTLASS 例 89（`e8ecfad75b44d1ad56264f5001d877e9e47fe080`）用 E2M1 输入。A 在矩阵合同中为 row-major，B 为 column-major；在 kernel 的坐标中依次写成 `(M,K,L)`、`(N,K,L)`，两者沿 K 连续。对齐各 32 个 FP4 元素，即 16 B。这个配置用 UE4M3 scale，每 16 个 K 元素共用一个值，FP32 累加，C、D 为 BF16。它定义了主循环 tile `(128,256,768)` 和 `(256,256,768)` 两种实现。单次 Ultra MMA 的 K 是 96；问题的 K 由调用者提供。[例 89 的类型、对齐与 tile](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L84-L111) · [MMA traits 的 K 与 major](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4658-L4665)

模板的层级会改变哪些 tile 可用。例如 `N=64` 符合底层 Ultra atom 的 N 粒度，例 89 使用的 collective 只收 CTA N 为 128、192、256。实际运行例 89 还要通过工具链和设备检查，程序会核 CC 是否恰为 10.3，随后核 `can_implement`、执行并与 host GEMM 的输出比较。启用引用实现后还需看到原程序的验证结果，单看退出码可能只经过设备门禁。此页的实证范围是主机布局与离线构建。[atom 门禁](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1901-L1926) · [collective 门禁](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L135-L146) · [host 校验](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L437-L468) · [设备检查](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L552-L571)

[规格与精度选型](../../hardware/nvidia/B300_hardware_datasheet.md#tensor-core)。原卡的精度/峰值列限定稀疏性及层级；例89只证该静态配置和构建。

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
| <a id="source-nv-cpp-p23"></a>默认 A/B E2M1 配 UE4M3 scale、VS16，A row-major/B column-major 且连续 32 元素，C/D BF16，累加 float；tile 128×128×768、cluster 2×4×1。向 mainloop 分别给 A/B stride 和 SFA/SFB layout；can_implement、run、host blockscaled ref 是独立步骤。 默认配置是 NVF4 型 scale，不能把 example 89 名称直接当 MXFP4 VS32。VS32 测试依自身版本另验。 | [固定原来源 L84](https://github.com/NVIDIA/cutlass/blob/59b61c606fe7aa4d33e60d3e6352cbfde98361c3/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L84) · [固定原来源 L103](https://github.com/NVIDIA/cutlass/blob/59b61c606fe7aa4d33e60d3e6352cbfde98361c3/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L103) · [固定原来源 L127](https://github.com/NVIDIA/cutlass/blob/59b61c606fe7aa4d33e60d3e6352cbfde98361c3/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L127) · [固定原来源 L365](https://github.com/NVIDIA/cutlass/blob/59b61c606fe7aa4d33e60d3e6352cbfde98361c3/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L365) · [固定原来源 L387](https://github.com/NVIDIA/cutlass/blob/59b61c606fe7aa4d33e60d3e6352cbfde98361c3/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L387) · [固定原来源 L449](https://github.com/NVIDIA/cutlass/blob/59b61c606fe7aa4d33e60d3e6352cbfde98361c3/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L449) |
| <a id="source-cut-e8-p8-03"></a>VS16→block16→UTCOMMA.BLOCK16；VS32→block32→UTCOMMA；VS32 在双 CTA 得 UTCOMMA.2CTA。 nvcc/ptxas/nvdisasm 13.1.115，静态三个入口、sm_103f 与 103a 各自 0xa0。；显式形参传入 A/B descriptor、D、SFA/B 地址；没有设备初始化或执行 | [固定原来源](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1921) |

<a id="scale-layout"></a>

## 用三个坐标验 scale 的地址

给一个人工问题 `M=128,N=256,K=64,L=1`。SFA 有 128 行，SFB 有 256 行，每行只有 4 个 scale。每个 scale 在 16 个逻辑 K 坐标上广播；行之间还有交错。例 89 分别用 `tile_atom_to_shape_SFA` 与 `tile_atom_to_shape_SFB` 把相同的问题形状映到各自布局。下面用同一 SM103 配置查询元素偏移，足以在分配缓冲区前发现把 B 当作 A、把 scale 当作普通行主序的两类错误。[例 89 构造两侧 layout](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L374-L391) · [SM103 的 shape 与 stride](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm103_blockscaled_layout.hpp#L48-L112)

```cpp
#include <cute/tensor.hpp>
#include <cutlass/detail/sm103_blockscaled_layout.hpp>
#include <cassert>
#include <cstdio>

int main() {
  using Config = cutlass::detail::Sm103BlockScaledConfig<16>;
  auto problem = cute::make_shape(128, 256, 64, 1);
  auto a = Config::tile_atom_to_shape_SFA(problem);
  auto b = Config::tile_atom_to_shape_SFB(problem);
  assert(a(0, 0, 0) == a(0, 15, 0));
  assert(a(0, 16, 0) == 1 && a(1, 0, 0) == 16);
  std::printf("SFA %d, SFB %d\n", int(cute::cosize(a)), int(cute::cosize(b)));
}
```

把上例存为 `scale.cu`，令 `CUTLASS46` 指向上述提交的源码目录。用 `nvcc -std=c++17 -I"$CUTLASS46/include" scale.cu -o scale` 编译并运行 `./scale`，输出 `SFA 512, SFB 1024`。这是本例的物理元素数，每个 UE4M3 元素占 1 B。第一行的下一个分组偏移为 1，相邻一行第一个分组的偏移为 16。程序只执行主机代码。

接原 L20D 算子时，要把每个 FP32 的 K32 scale 拆成两份 K16 scale，按例 89 布局放在两个逻辑组的对应地址，还要检查转换后的数值。用此版 `cutlass::float_ue4m3_t` 在主机将合成的二次幂往返转换，2⁻⁹ 可精确回读，2⁻¹² 回读 0，2⁹ 回读 448。后一种值即使排对位置，也会改变乘积。比较两种实现时，从各自实际编码的输入重算参考，并单独报告转换误差。[L20D 参考算式](../cuda-cpp/b300-mxfp4-gemm.md#reference-check) · [例 89 生成 PTX](../ptx/b300-blockscaled-mma.md#build-target) · [CUTLASS 文件许可](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/LICENSE.txt)

[Blockwise GEMM · scale 的 M/N/K 粒度与转置](blockwise-scale-granularity.md)。

<a id="historical-nvfp4-correction"></a> **旧 NVFP4 页的两条通用说法不能直接照用。** “所有 TMA 输入必须 128 B 对齐”和“NVFP4 scale 全部先转 UE8M0”均不能由 NVFP4 名称推出。固定例 89 的输入可使用 UE4M3/16，要求的 16 B 对齐要从实际参数确认；另一条历史路径的输入是按 K32 分组的 FP32 scale。要迁移，先看实际消费者的 scale dtype/vector、layout、字节对齐与最终 epilogue。[原 CUDA 数据合同](../cuda-cpp/b300-mxfp4-gemm.md#input-contract) · [例 89 的数值与对齐](b300-blockscaled-gemm-layout.md#example-89)。

<a id="epilogue"></a>

## 接旧接口时，C 的系数设多少

例 89 的 epilogue 在输出转换前计算 `alpha × dot + beta × C`，命令行默认 `--alpha=1 --beta=0`。历史 CUDA 在有 C 时使用系数 1。用相同、可精确表示的人工输入，若 dot=28，默认例 89 得 28；`--alpha=0.5 --beta=0` 得 14；C 每项为 1 时，`--alpha=0.5 --beta=1` 才得到 15。传入 C 时应保留原输入的值；若历史调用将 C/D 别名，做对照时先保存旧 D 供计算参考，例 89 自带的测试使用独立 C 和 D。默认 host reference 只核本次选择的 alpha/beta 和输入。该例的 CLI 自行生成矩阵，复现人工三值要传入对应的矩阵和 scale。两份输出均在最终 BF16 回写后核全矩阵。[三次整 D 参考](../cuda-cpp/b300-mxfp4-gemm.md#epilogue-oracle) · [例 89 的 CLI 默认值](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L229-L255) · [传给 kernel 的参数](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L411-L428) · [host reference](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L449-L466)

[按编程问题回目录](../../README.md#by-problem)

<a id="atom-selection"></a>

## atom 通过后哪一层仍可拒绝

1CTA Ultra atom M=128，双 CTA 可取 128/256。atom 的 N=16..256 且为 16 的倍数，builder 的 N 必须为 64 的倍数，collective 具体只接受 128/192/256。N=64 因而可过前两层而进不了该 collective。39 个固定 TEST 的真实参数、schedule 和 runner 可逐个核对，测试名称与实际模板值冲突时读后者。

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
|

[从 39 个测试区分实际 tile、VS16/32 与执行状态](selecting-a-collective.md#test-name)。

[TMEM 地址、16b 打包与数据寄存器数量](tmem-transfer-width.md#register-count)。

[从 39 个测试区分实际 tile、VS16/32 与执行状态](selecting-a-collective.md#test-name)。

<a id="source-cut-e8-p8-01"></a>Ultra 1CTA 的底层 atom 仅 M=128；N 在 16..256 且为 16 的倍数。VS32 的该 static_assert 只检查 a_type 与 sf_type。 具体实例 E2M1,E2M1,F32,UE8M0；B 与 descriptor 仍由调用约束。；静态模板与本轮 cubin | [固定原来源](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1906) |
| <a id="source-cut-e8-p8-02"></a>2CTA Ultra atom 可取 M128 或 M256，N 同一范围；traits 将单次 MMA 的 K 固定 96。 本轮 group2 M256N128，VS32，SS；group1 M128N128。；K96 特征与 H1 kind::mxf4 区分 | [固定原来源](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1975) |

<a id="layout-and-partition"></a>

## 分配用了多少存储，哪些 lane 实际拷贝

shape 给逻辑坐标域，stride 将坐标映入存储。给 (3,4) 视图加行 padding，size 与 cosize 会分离。取 TiledCopy 的 thread/value 分区后，同时检查源、目的空间与对齐，最后一 tile 用逻辑坐标作谓词；破坏地址对齐时需要改 atom 或存储排布。

<a id="pipeline"></a>

## 一个 stage 何时才可以复用

在实际 collective 核 producer acquire、TMA 的 barrier 到达、consumer wait/release 与 phase 递进。送出异步操作后，先按其 completion 等待，再重用原 stage。grouped 例 90 在每组传入 A/B/C/D/SFA/SFB 和 stride；host 不可见各组 shape 时，调用方仍须逐组核对。

<a id="versioned-sources"></a>

## 如何选定手册、生成头和实际实例

同一 CUTLASS 手册内容在多处父锁出现时，按原 blob、表头和实例行选取一次。历史 Doxygen 头若与本版源码 token 不同，保留旧版自己的行锚；同名文件只能用来搜索。源内 static_assert 是约束，TEST 是定义，成功 cubin 与真机输出另列。

[例 89，定版源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L84)

[返回 GPU Wiki 目录](../../README.md#by-problem)

[以数据表示选对齐和布局](blackwell-gemm-layout-support.md) · [按相同表示与 1SM/2SM 选择已配对的 tile](blackwell-mainloop-tiles.md)。

[旧 RowMajor/ColumnMajor 到 CuTe 的主轴转换](layout-and-architecture-compatibility.md#major) · [按 TensorOp 选取 shared 布局](shared-layout-for-tensor-operands.md)。

<a id="host-shape-and-vector"></a>

### 普通矩阵能检查形状时，分组矩阵为什么仍可能漏掉坏的 K？

普通 SM103 mainloop 把 A 的 (M,K,L) 与 B 的 (N,K,L) 分别按元素对齐检查。指针数组路径只有取得 host_problem_shapes 才逐组检查几何。我们用固定 CUTLASS 头与 nvcc 13.1.115 编译并在宿主调用实际谓词。保持 M=N=128，固定 E2M1/UE8M0、VS32，普通路径对 K=768、769 分别返回 true、false；两个形状同组且主机数组可见时返回 false；移除主机数组后该 mainloop 返回 true。上线前把逐组形状、真实基址与 stride 带回完整 adapter 和数值测试。[普通矩阵的谓词](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L512-L542) · [指针数组的逐组条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L624-L659)。

同一工具链下，把两侧 A/B 改成 type_erased_dynamic_float4_t，VS16 可实例化并重现上述四个结果。VS32 在底层 Ultra atom 的 static_assert 就被拒绝。上层 can_implement 虽写着运行时 VS32 要求两侧 E2M1、scale 为 UE8M0，这个构建到不了该分支。32 是 scale vector 的长度；实验显式选 1SM。[实例化时先执行的 atom 断言](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1901-L1916)。

<!-- end host-shape-and-vector -->
