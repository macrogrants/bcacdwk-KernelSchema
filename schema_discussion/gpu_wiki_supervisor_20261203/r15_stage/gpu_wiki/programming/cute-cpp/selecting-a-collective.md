# CUTLASS collective · 配对元素对齐、epilogue、stage 与 tile

实际会被实例化的是传给 builder 的配置。问题 M/N/K、MMA atom、tile 及 cluster 属于四个几何层级。在某个测试文件看过一种 tile，还不足以把它写成所有 kernel 的限制。

<a id="align"></a>

### 16 字节对齐究竟对应多少个元素

CUTLASS builder 在多个 A/B/C/D 参数位置用元素个数表达对齐。若该具体路径写的是 128 / sizeof_bits<Element>::value，它的物理粒度是 128 bit = 16 B：BF16 对应 8 个元素，FP8 对应 16 个，FP4 对应 32 个。不能把“对齐 16 个元素”一律翻成 16 B。还须检查基址和每行有效 stride；第一个 tile 起址对齐不保证下一行对齐。例 89 的输入、scale、输出分别有自己的类型和布局。[例 89 的元素、对齐和两组 tile](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L83-L112)

<a id="stages"></a>

### 为什么改 epilogue 会改变可用的 mainloop stage 数

先建立 CollectiveEpilogue，再选 CollectiveMainloop。例 89 的 1SM 和 2SM 路径各把自己的 sizeof(CollectiveEpilogue::SharedStorage) 作为 StageCountAutoCarveout 的参数；编译器据此在剩余共享空间内选 mainloop 级数。不能在换融合回写、C/D 元素或 cluster 后强行复用旧深度。一个仅作预算的例子：若可分配 96 KiB，每级需要 20 KiB，epilogue 从 16 KiB 增为 36 KiB，忽略对齐/屏障的上界由 4 级降为 3 级。实际 builder 还要计内部布局、屏障和其他存储。[两份 epilogue 与各自的 carveout](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L113-L151)

<a id="test-name"></a>

### 测试名中的 256×256 就是实际的主循环 tile 吗

同一冻结树内，SM103 的 39 个测试记录按普通矩阵/指针数组、有效参与 SM 数、scale vector、A/B 数值表示和实际驱动整理。每格列出真正实例化的 MMA tile，并把与它配对的 cluster 放在箭头之后；不要把列中各值做笛卡尔积。以首个 VS32 1SM 测试为例，名字有 256×256×768，但模板实际为 128×128×768、cluster 2×2×1。TestSmall(1.0,0.0) 检查的是 alpha=1、beta=0 的配置，不能用于证明带旧 C 的回写合同。

| mainloop | A/B：元素与 scale 表示 | 已配对的 MMA tile → cluster | 检查驱动 | 示例 |
|---|---|---|---|---|
| <a id="schedule-array-1-sm-vs16-3dca7d"></a>指针数组 · 1 SM · VS16 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `128x128x768` → `2x1x1`, `4x2x1`；`128x192x768` → `4x2x1` | `TestSmall(1.0, 0.0)` | [原实例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L61-L98) |
| <a id="schedule-array-1-sm-vs32-3dca7d"></a>指针数组 · 1 SM · VS32 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `128x128x768` → `2x4x1`；`128x192x768` → `4x2x1` | `TestSmall(1.0, 0.0)` | [原实例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L100-L137) |
| <a id="schedule-array-2-sm-vs16-3dca7d"></a>指针数组 · 2 SM · VS16 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `256x192x768` → `4x2x1`；`256x256x768` → `4x2x1` | `TestSmall(1.0, 0.0)` | [原实例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L100-L137) |
| <a id="schedule-array-2-sm-vs32-3dca7d"></a>指针数组 · 2 SM · VS32 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `256x192x768` → `4x2x1`；`256x256x768` → `4x2x1` | `TestSmall(1.0, 0.0)` | [原实例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L61-L98) |
| <a id="schedule-dense-1-sm-vs16-3dca7d"></a>普通矩阵 · 1 SM · VS16 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `128x128x768` → `4x2x1`；`128x192x768` → `4x2x1`；`128x256x768` → `2x2x1` | `TestSmall(1.0, 0.0)` | [原实例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L134-L168) |
| <a id="schedule-dense-1-sm-vs32-3dca7d"></a>普通矩阵 · 1 SM · VS32 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `128x128x768` → `2x1x1`, `2x2x1`, `4x2x1`；`128x192x768` → `4x2x1`；`128x256x768` → `2x2x1` | `TestSmall(1.0, 0.0)` | [原实例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L61-L95) |
| <a id="schedule-dense-2-sm-vs16-3dca7d"></a>普通矩阵 · 2 SM · VS16 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `256x128x768` → `4x2x1`；`256x192x768` → `4x2x1`；`256x256x768` → `4x2x1` | `TestSmall(1.0, 0.0)` | [原实例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L99-L134) |
| <a id="schedule-dense-2-sm-vs32-3dca7d"></a>普通矩阵 · 2 SM · VS32 | `float_e2m1_t/float_ue8m0_t` / `float_e2m1_t/float_ue8m0_t` | `256x128x768` → `2x1x1`, `2x4x1`, `4x2x1`；`256x192x768` → `4x2x1`；`256x256x768` → `4x2x1` | `TestSmall(1.0, 0.0)` | [原实例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L61-L95) |

VS16/VS32 是预期 scale 分组数；只有与该测试自己的 scale 表示配对才有意义。不同于公开例 89 默认的 UE4M3，某些 VS16 测试使用 UE8M0。通过表中形状条件是定义层的事实，实际目标上执行仍需另有结果。

<a id="layout"></a>

### 为什么 padding 的 buffer 应按 cosize 而非 size 分配

CuTe 的 shape 表示可访问的逻辑点，stride 指定每个轴单位步长对应的元素偏移。二维 shape (2,3)、stride (1,4) 有六个逻辑元素，最大偏移为 1+2×4=9，连续 backing store 因此要容纳十个元素。只分配六个会在逻辑坐标 (0,2) 访问偏移 8 时越界。给出带静态形状/步幅的 host 反例：

~~~cpp
#include <cute/layout.hpp>
constexpr auto l = cute::make_layout(cute::make_shape(cute::Int<2>{},cute::Int<3>{}),
                                     cute::make_stride(cute::Int<1>{},cute::Int<4>{}));
static_assert(cute::size(l) == 6);
static_assert(cute::cosize(l) == 10);
static_assert(l(1,2) == 9);
~~~

对 group、分区和 swizzle 后的 view 仍按最终映射核可达偏移。整数等长不能证明地址空间、数据类型、CopyAtom 与访问间隔全部匹配。[DSL 两个同元素数分片的反例](../cute-dsl/copy-and-completion.md#partition)

[返回CUTLASS collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

<a id="sweep-fixture"></a>

### 改变 tile 后，是换了输入还是换了验证合同

在同一 suite 内，只有先比较整个测试体才能把登记分成“同一个测试的输入变化”和“确实换了技术合同”。本次对齐时只允许替换 test case 名及显式的 tile/cluster 三元整数；其余源码、元素/布局、调度和 oracle 均须一致。源例 `SM50_device_hgemm_nn` 中，`ThreadblockShape=8×32×8, WarpShape=8×16×8` 与 `ThreadblockShape=16×32×8, WarpShape=16×16×8` 仍运行同一类验证。两个实例都保留在原位置，不能把它们解读成连续范围内所有尺寸都已通过。若原测试还改了 dtype、epilogue、预期错误、scale vector 或 warp/CTA 参与协议，就不是这项等价关系。[第一份完整用例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L327-L350) · [对照用例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_nn_sm50.cu#L387-L410)

## 同一个 mainloop 的 epilogue 可选哪些调度

下表只把同一输入条件下真实出现的策略并列。TMA 回写与 NoSmem 代表不同输出路径，不能仅由主循环的 tile 猜出。

| 稠密性 | 精度范围 | 参与 SM | 策略 | 定版原行 |
|---|---|---|---|---|
| <a id="epilogue-31e3f6ca8"></a>Dense | Legacy & Narrow Precision | 1SM | `TmaWarpSpecialized1Sm`, `NoSmemWarpSpecialized1Sm` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L375-L377) |
| <a id="epilogue-997468222"></a>Dense | Legacy & Narrow Precision | 2SM | `TmaWarpSpecialized2Sm`, `NoSmemWarpSpecialized2Sm` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L375-L379) |
| <a id="epilogue-fc8d8f7fa"></a>Sparse | Legacy | 1SM | `TmaWarpSpecialized1Sm`, `NoSmemWarpSpecialized1Sm` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L375-L381) |
| <a id="epilogue-085923880"></a>Sparse | Legacy | 2SM | `TmaWarpSpecialized2Sm`, `NoSmemWarpSpecialized2Sm` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L375-L383) |
| <a id="epilogue-34575401a"></a>Sparse | Narrow Precision (nvf4) | 1SM | `TmaWarpSpecialized1SmNvf4` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L375-L385) |
| <a id="epilogue-0b86d4ba1"></a>Sparse | Narrow Precision (nvf4) | 2SM | `TmaWarpSpecialized2SmNvf4` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L375-L386) |
| <a id="epilogue-79b90acaf"></a>Sparse | Narrow Precision (mxf4) | 1SM | `TmaWarpSpecialized1SmMxf4` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L375-L387) |
| <a id="epilogue-60a3143c5"></a>Sparse | Narrow Precision (mxf4) | 2SM | `TmaWarpSpecialized2SmMxf4` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L375-L388) |
| <a id="epilogue-8a9763dfd"></a>Sparse | Narrow Precision (mxf8f6f4) | 1SM | `TmaWarpSpecialized1SmMxf8f6f4` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L375-L389) |
| <a id="epilogue-6de8c4e5c"></a>Sparse | Narrow Precision (mxf8f6f4) | 2SM | `TmaWarpSpecialized2SmMxf8f6f4` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L375-L390) |

<a id="per-sm"></a>

### 2SM 的完整 tile 如何换算每 SM 的回写形状

这张 epilogue 表中的 1SM 例保持原 M/N/K；2SM 只把 M 平分给两个 SM，N 与 K 保持原值。例如完整 (256,192,K) 对应每 SM (128,192,K)。逐原行检查这个关系再规划每 SM 的回写，不能把三个维度同时减半。[定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/blackwell_functionality.md#L393-L395)

<a id="layers"></a>

### 实际要改的是 Device、Kernel 还是 collective

Device adapter 管宿主接口，Kernel 组合 mainloop、epilogue 与调度；Collective 负责协作计算/搬运；Tiled MMA/Copy 与 Atom 分别负责线程映射和最小运算单元。修改 scale 读取与更改返回对象不在同一层。

| 原配置/层级 | 允许的搭配或接口 | 出处 |
|---|---|---|
| Device | `cutlass::gemm::device::GemmUniversalAdapter` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L89-L91) |
| Kernel | `cutlass::gemm::kernel::GemmUniversal` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L89-L92) |
| Collective | `cutlass::epilogue::collective::DefaultEpilogue`, `cutlass::epilogue::collective::Epilogue`, `cutlass::gemm::collective::CollectiveMma` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L89-L93) |
| Tiled (MMA and Copy) | `cute::TiledCopy`, `cute::TiledMma`, `cute::copy`, `cute::gemm` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L89-L94) |
| Atom | `cute::Copy_Atom`, `cute::Mma_Atom` | [定版示例](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/media/docs/cpp/gemm_api_3x.md#L89-L95) |

<a id="independent-stage-depths"></a>

### 改 tile N 时，A/B、scale、scheduler 和 accumulator 各有几级？

SM103 auto builder 先扣内核控制对象和 epilogue 占用，从剩余字节取能放下的完整 A/B+SF 级数，再用余量增加只容纳 scale 和它自己的 pipeline 的级数。指针数组路径额外为 A、B、SFA、SFB 预留四份 TMA descriptor。scheduler 为三级，MMA_N=256 时 accumulator 为一级，其他支持的 N 为两级。下表由真实模板在 host 上打印，cluster=(2,2,1)、显式 1SM、tile M=128、K=768、epilogue carveout=0。

| 表示 / vector | 布局 / tile N | A/B | scale | scheduler | accumulator |
|---|---|---|---|---|---|
| static-VS32 | 普通 / 128 | 6 | 11 | 3 | 2 |
| static-VS32 | 普通 / 256 | 4 | 7 | 3 | 1 |
| static-VS32 | 指针数组 / 128 | 6 | 11 | 3 | 2 |
| dynamic-VS16 | 普通 / 128 | 6 | 11 | 3 | 2 |
| dynamic-VS16 | 普通 / 256 | 4 | 7 | 3 | 1 |
| dynamic-VS16 | 指针数组 / 128 | 6 | 11 | 3 | 2 |

换成生产 epilogue 的 SharedStorage 大小后须重新实例化。[两种级数的整除预算](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L69-L88) · [四份描述符及独立 pipeline](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L463-L510)。

<!-- end independent-stage-depths -->

<a id="lora-partner-storage"></a>

### 双 CTA 的 LoRA scratch 怎样按本 CTA 的真实分片预算？

内部 B200 旧例同时做 NVFP4 主 GEMM 和 LoRA。双 CTA atom 将 LA 沿 M、LU 沿 N 分给两个伙伴，原手算只把 LA 除以 2，却给每 CTA 计了整个 LU。以 M_tile=128、N_tile=256、R=64、FP16、2 级为说明：每 CTA 每级的 LA/LU 分别占 8/16 KiB，两级共 48 KiB；漏除 LU 会预算 80 KiB。过大的预算可挤掉能用的 stage，即便实际地址从未越界。先由 partition_shape_A/B 与 shared layout 核每 CTA 占用，再乘级数。此分法限这里的 LoRA atom。内部授权旧树 `ebce3d75`，原文件 `flash-attention-4-warp-specialization-2cta.md`，第 267–321 行。

<!-- end lora-partner-storage -->

<a id="old-sf-store"></a>

### B200 的 128×128 MXFP8 量化例怎样写出 512 B scale？

按作者示例，每 CTA 读一块 128×128 个 FP16/BF16，写相同形状的 FP8 payload 和 512 B 的 scale。scale 的 CuTe layout 为 ((32,4),4):((16,4),1)。对逻辑行 r 和行内元素 k，线性地址为 16×(r mod 32)+4×⌊r/32⌋+k，0≤r<128、0≤k<4。r=1 的起始 byte 是 16，r=32 是 4。全 512 个位置恰各访问一次。先在 shared 按目标次序整理，再作线性写回，比把 scale 当普通行主序更容易验证正确性；这一布局属于该量化例。内部授权旧树 `ebce3d75`，原文件 `mxfp8-b200-high-performance-memory-bound-kernel.md`，第 38–51、95–120 行。

<!-- end old-sf-store -->
