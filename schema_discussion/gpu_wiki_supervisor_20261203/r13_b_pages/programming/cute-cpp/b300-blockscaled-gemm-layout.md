# CuTe C++ 的 layout、tile 与双 CTA

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="example-89"></a>

## 从实例 89 找到可反汇编的 kernel

CUTLASS e8ecfad7 例 89 的 A row-major、B column-major，A/B 对齐各 32 个 FP4 元素即 16 B。VS16 默认 UE4M3，FP32 累加、BF16 C/D。1SM/2SM 的 tile 分别是 (128,256,768) 与 (256,256,768)。用 nvcc/ptxas 13.1.115 的版本化产物核每个 specialization，通用 compute_103 后端拒绝 MMA；103f 和 103a 各有完整模块。这个成功条件到 cubin 为止。

例 89 的同一 nvcc 输入、PTX、版本与分目标后端结果。[generic、f、a 的结果怎样同时读](../ptx/b300-blockscaled-mma.md#build-target)

<a id="atom-selection"></a>

## atom 通过后哪一层仍可拒绝

1CTA Ultra atom M=128，双 CTA 可取 128/256。atom 的 N=16..256 且为 16 的倍数，builder 的 N 必须为 64 的倍数，collective 具体只接受 128/192/256。N=64 因而可过前两层而进不了该 collective。39 个固定 TEST 的真实参数、schedule 和 runner 可逐个核对，测试名称与实际模板值冲突时读后者。

<a id="scale-layout"></a>

## SFA 与 SFB 分开取坐标

对 A 从 (M,K[,L]) 生成 SFA，对 B 从 (N,K[,L]) 生成 SFB。SM103 布局按 MN128、SF4 分块，沿 K 的 scale 分组与物理维序各自确定。stride 为 0 的广播 mode 可对应一个地址。不能靠两个问题矩阵的总元素数决定两块 scale 存储。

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

编辑原证索引。[r03_b_sm103_tests.tsv](../../../r03_b_sm103_tests.tsv) · [r12_b_build.tsv](../../../r12_b_build.tsv) · [r08_a_cute_builds.tsv](../../../r08_a_cute_builds.tsv)
