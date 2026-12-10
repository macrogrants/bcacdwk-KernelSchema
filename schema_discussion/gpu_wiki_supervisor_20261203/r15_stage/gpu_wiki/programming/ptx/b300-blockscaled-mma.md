# PTX · 用例 89 验证 SM103 的 block-scaled MMA

<a id="build-target"></a>

## 让 PTX 和 cubin 来自同一个输入

问题是“这版编译器到底为这份 CUDA 输入生成了什么”。例 89 的两个配置调用 CuTe 的 SM103 Ultra atom。VS16 单 CTA 分支在定版头文件第 1937 行使用 `tcgen05.mma.cta_group::1.kind::mxf4nvf4.block_scale.block16`，双 CTA 分支在第 2006 行使用 `cta_group::2`。形状、分组大小、源操作数与累加类型应先从调用方的实际实例恢复。[例 89 的类型与 tile](../cute-cpp/b300-blockscaled-gemm-layout.md#example-89) · [单 CTA atom](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1921-L1941) · [双 CTA atom](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1990-L2010)

取干净的 CUTLASS `e8ecfad75b44d1ad56264f5001d877e9e47fe080`。在可写的临时目录执行下列 Bash，`CUTLASS46` 填该源码目录的绝对路径。核过的 Linux x86-64 工具为 nvcc / ptxas 13.1.115。显式产出 PTX，并把刚生成的那个文件作为 ptxas 的唯一输入；这样可从反汇编一直查回编译目标。命令无需 GPU。[例 89 固定源码](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu)

```bash
git -C "$CUTLASS46" rev-parse HEAD
nvcc --version
ptxas --version
target=103a
src="$CUTLASS46/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu"
nvcc -std=c++17 --expt-relaxed-constexpr --expt-extended-lambda \
    -I"$CUTLASS46/include" -I"$CUTLASS46/tools/util/include" -I"$CUTLASS46/examples/common" \
    -arch="compute_$target" -ptx "$src" -o "$target.ptx" &&
  ptxas -arch="sm_$target" -O3 "$target.ptx" -o "$target.cubin" &&
  cuobjdump --dump-sass "$target.cubin" > "$target.sass"
```

`103a.ptx` 的头是 `.version 9.1`、`.target sm_103a`。组 1 的首处 block16 在第 4523 行，组 2 在第 12515 行，各自在自己的 entry 内有八处。保存 PTX、cubin、完整函数名，接下来就能查出同一函数的机器指令偏移。[查两份函数的 SASS](../sass/b300-blockscaled-mma.md#same-cubin)

同一命令分别把 `target` 改为 `103f`、`103`，并使用各自的输出文件。13.1.115 的 `compute_103f → sm_103f` 同样生成完整例 89 的两个 block16 函数，cubin SHA-256 为 `5bedcfb5dc16cec5e69afd4851d79d8f08eb56a44bcfdd9c4fa889091c9f783c`。通用 `compute_103` 在 nvcc 的 PTX 验证阶段报告 16 处 MMA 不受支持，没有成功的 cubin。PTX ISA 的 Matrix Shape Target ISA Note 对 K96 单列 `sm_103a`；上面的 family 结果只证实这一工具版本能汇编该对象。要确认目标卡正确性还需实际运行例 89 的 host-reference 比较。Python 4.4.0 另有自己的架构门禁。[PTX ISA 9.1 的 K96 注记](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-matrix-shape-target-isa-note) · [CuTe DSL 实际门禁](../cute-dsl/b300-blockscaled-gemm.md#compile-target)

[按编程问题回目录](../../README.md#by-problem)

[按运算、操作数与 ptxas 版本查实际通过/拒绝](sm103-assembler-compatibility.md)。

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
| <a id="source-nv-release-p01"></a>12.9 GA 新增 SM 10.3 三种 compiler target；分发组件 CUDA NVCC 12.9.41、cuobjdump 12.9.26、nvdisasm 12.9.19。 安装包组件版本；历史 H2 报告的 ptxas 小版本需从该机或原构建响应取得。 | [固定原来源](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-toolkit-release-notes/index.html#general-cuda) |
| <a id="source-nv-r1291-p02"></a>NVCC 12.9.86；cuobjdump 12.9.82；nvdisasm 12.9.88。 同一 12.9 主次号包含不同工具修订；P01/P02 不合并为同一二进制。 | [固定原来源](https://docs.nvidia.com/cuda/archive/12.9.1/cuda-toolkit-release-notes/index.html#cuda-toolkit-major-components) |
| <a id="source-nv-release132-p03"></a>NVCC、cuobjdump、nvdisasm 均 13.2.51；13.2.0 归档 PTX ISA 9.2（ptx）。 包表与某案 nvcc 同号仍不证明同一 ptxas、cubin 或 PC。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/cuda-toolkit-release-notes/index.html#cuda-toolkit-major-components) |
| <a id="source-nv-compiler-p04"></a>前者是 NVCC 虚拟架构表中的三个独立拼写，后者是实际 GPU 架构表中的三个独立拼写；--gpu-code 控制嵌入实际或虚拟目标。 记录 -arch/-code、.target、ELF 架构和运行设备为四项。三后缀的特性集合有区别。 | [固定原来源](https://docs.nvidia.com/cuda/archive/12.9.1/cuda-compiler-driver-nvcc/index.html#gpu-feature-list) |
| <a id="source-nv-caps-p05"></a>表列 compute_100f 覆盖 CC 10.0 和 10.3；compute_103f 仅列 10.3。a 类代码要求精确 CC。 10.3 CC 号本身不携带 a/f 后缀。10.0 专用 a 指令不能直接按“10.3 数字更高”归类。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/cuda-programming-guide/05-appendices/compute-capabilities.html#architecture-specific-features) |
| <a id="source-nv-ptx129-p06"></a>8.8 新增 103/103a 和 family f targets；用于 tcgen05 新增 .block16/.block32 和 K=96；K=96 的专用目标是 sm_103a。 同算子 mainloop tile 的 K=768 与单指令 K=96 各有分母；先检查 kind、shape 和 CTAs。 | [固定原来源](https://docs.nvidia.com/cuda/archive/12.9.1/parallel-thread-execution/index.html#changes-in-ptx-isa-version-8-8) |
| <a id="source-nv-nvcc1290-p29"></a>12.9, V12.9.41 Build cuda_12.9.r12.9/compiler.35813241_0；--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 这里只执行版本和选项查询。没有生成 cubin、使用 GPU 或证明 H2 现场正好使用该发行件。 | [固定原来源](https://developer.download.nvidia.com/compute/cuda/redist/cuda_nvcc/linux-x86_64/cuda_nvcc-linux-x86_64-12.9.41-archive.tar.xz) |
| <a id="source-nv-nvcc1291-p30"></a>12.9, V12.9.86 Build cuda_12.9.r12.9/compiler.36037853_0；--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 这里只执行版本和选项查询。没有生成 cubin、使用 GPU 或证明 H2 现场正好使用该发行件。 | [固定原来源](https://developer.download.nvidia.com/compute/cuda/redist/cuda_nvcc/linux-x86_64/cuda_nvcc-linux-x86_64-12.9.86-archive.tar.xz) |
| <a id="source-nv-nvcc1320-p31"></a>13.2, V13.2.51 Build cuda_13.2.r13.2/compiler.37434383_0；--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 这里只执行版本和选项查询。没有生成 cubin、使用 GPU 或证明 H2 现场正好使用该发行件。 | [固定原来源](https://developer.download.nvidia.com/compute/cuda/redist/cuda_nvcc/linux-x86_64/cuda_nvcc-linux-x86_64-13.2.51-archive.tar.xz) |
| <a id="source-run-build-p8-04"></a>同一模块 generic compute_103 的 nvcc PTX 后端验证分别拒绝三处 Ultra MMA；103f 与 103a 生成 cubin。 同源、同编译选项，唯一变量是 -arch。自写 packed_add 在两成功对象 0x60 是 FADD2，独立 PTX add.f32x2 的 generic 正控也通过。generic 模块内 packed_add 没有独立 cubin，单 PTX 正控分开 | [同版 add.f32x2 的三种目标与确切操作数](sm103-assembler-compatibility.md#probe-add-f32x2-c7405) |

<a id="ath-7e3c11abbde57f"></a><a id="author-7e3c11abb"></a> **从 Hopper 的 warpgroup 移到 Blackwell，先换什么。** warp 级矩阵指令的每线程寄存器片段，与 Hopper 需要四个 warp 一致参与的 wgmma 路径不同。Blackwell tcgen05 的 accumulator 存放在 TMEM，先选分配/提交/读回协议，再选 kind 和操作数实例。跨架构笔记中面向任务的简称不能直接拼成汇编。对 SM103，FP8/FP6 混合输入按 PTX 规范选 f8f6f4 或适用的 block-scale kind；不能从“支持 FP8”的表格推导任意名为 kind::fp8 的有效语法。FP32 不允许用 TF32 近似时，要以需要的精度另选实现和误差控制。 原权限键 `get p:data/idioms/cross-arch-mma-selection.md`。[相应实现或实测条件](b300-blockscaled-mma.md#build-target)

<a id="operands"></a>

## 怎样读确切操作数和同步约束

SS 取 SMEM A/B 描述符，TS 的 A 改为 TMEM 地址。warp mma.sync 的 s8 或整数变体和 tcgen05 的 kind 需查各自表行。旧示意的裸 .multicast 被拒；.multicast::cluster 配相符 16-bit mask 可汇编。旧 cvt.rn.f16x2.e2m1x2 给 8-bit 源可编、16-bit 源被拒。程序中出现拼写仅支持定位。

## 固定历史拼法与已实编的操作数


| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
|

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
| <a id="source-nv-ptx-p07"></a>8.8（ptx129 同锚）把 i8 排除在 family 兼容集合，仅列 sm_100a、sm_101a；9.2 保留该限制，另记 sm_101a 改名 sm_110a 并列 sm_110a。两版 i8 精确支持清单均未列 103a/f。 广告单卡 INT8 TOPS 和 CC Tensor Core INT8 输入支持均无法给这一条 tcgen05 编译许可。静态汇编错误、原机实测要另立证据。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) |
| <a id="source-nv-ptx-p17"></a>SMEM A/B 的 .kind::mxf4 与 mxf4nvf4 以两个 4-bit 元素装一个字节，无填充；TMEM A 的 packing 亦为两个元素/byte。a-desc、b-desc 描述 SMEM，替换 A 为 a-tmem 指向 TMEM；scale-A/B-tmem 和 D 另给。 SS/TS 为本文按操作数记法；无独立官方 SS/TS TFLOPS。吞吐、转置和布局跟具体 descriptor 及探针。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-packing-formats-mxf4-smem) |

<a id="spelling-286df1133a46"></a>clusterlaunchcontrol.try_cancel | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `clusterlaunchcontrol.try_cancel [r1],[r2];` · sm_100a rc=255 Unknown modifier '.try_cancel' Not a name of any known instruction: 'clusterlaunchcontrol'<br>`clusterlaunchcontrol.try_cancel [r1],[r2];` · sm_103a rc=255 Unknown modifier '.try_cancel' Not a name of any known instruction: 'clusterlaunchcontrol'<br>`clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.b128 [r1],[r2];` · sm_100a rc=0 <br>`clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.b128 [r1],[r2];` · sm_103a rc=0 <br>[clusterlaunchcontrol-try-cancel.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/clusterlaunchcontrol-try-cancel.json#L22-L22) |
| <a id="spelling-737ac9c5d8c5"></a>cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes [r1],[bx,{r3,r4}],[r2];` · sm_100a rc=0 <br>`cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes [r1],[bx,{r3,r4}],[r2];` · sm_103a rc=0 <br>[cp-async.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/cp-async.json#L22-L22) |
| <a id="spelling-a274aeefdecd"></a>cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast [r1],[bx,{r3,r4}],[r2],h;` · sm_100a rc=255 Illegal modifier '.multicast' for instruction 'cp.async.bulk.tensor'<br>`cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast [r1],[bx,{r3,r4}],[r2],h;` · sm_103a rc=255 Illegal modifier '.multicast' for instruction 'cp.async.bulk.tensor'<br>`cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster [r1],[bx,{r3,r4}],[r2],h;` · sm_100a rc=0 <br>`cp.async.bulk.tensor.2d.shared::cluster.global.tile.mbarrier::complete_tx::bytes.multicast::cluster [r1],[bx,{r3,r4}],[r2],h;` · sm_103a rc=0 <br>[cp-async.json L23](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/cp-async.json#L23-L23) |
| <a id="spelling-b290a7192727"></a>cvt.rn.f16x2.e2m1x2 | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `cvt.rn.f16x2.e2m1x2 r0,h8;` · sm_100a rc=0 <br>`cvt.rn.f16x2.e2m1x2 r0,h8;` · sm_103a rc=0 <br>`cvt.rn.f16x2.e2m1x2 r0,h;` · sm_100a rc=255 Arguments mismatch for instruction 'cvt'<br>`cvt.rn.f16x2.e2m1x2 r0,h;` · sm_103a rc=255 Arguments mismatch for instruction 'cvt'<br>`cvt.f16x2.e2m1x2 r0,h8;` · sm_100a rc=255 Rounding modifier required for instruction 'cvt'<br>`cvt.f16x2.e2m1x2 r0,h8;` · sm_103a rc=255 Rounding modifier required for instruction 'cvt'<br>[cvt-rn.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/cvt-rn.json#L22-L22) |
| <a id="spelling-c6ed7b0233f3"></a>ld.global.L1::no_allocate.v2.u64 | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `ld.global.L1::no_allocate.v2.u64 {bx,by},[bz];` · sm_100a rc=0 <br>`ld.global.L1::no_allocate.v2.u64 {bx,by},[bz];` · sm_103a rc=0 <br>[ld-global.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/ld-global.json#L22-L22) |
| <a id="spelling-442a81006795"></a>ld.global.L1::evict_last.v2.u64 | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `ld.global.L1::evict_last.v2.u64 {bx,by},[bz];` · sm_100a rc=0 <br>`ld.global.L1::evict_last.v2.u64 {bx,by},[bz];` · sm_103a rc=0 <br>[ld-global.json L23](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/ld-global.json#L23-L23) |
| <a id="spelling-f853a5daf6c8"></a>ld.global.v4.u64 | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `ld.global.v4.u64 {bx,by,bz,bw},[bp];` · sm_100a rc=0 <br>`ld.global.v4.u64 {bx,by,bz,bw},[bp];` · sm_103a rc=0 <br>[ld-global.json L24](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/ld-global.json#L24-L24) |
| <a id="spelling-e0eadfd78827"></a>tcgen05.alloc.cta_group::1.sync.aligned | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `tcgen05.alloc.cta_group::1.sync.aligned [r1],32;` · sm_100a rc=255 Unexpected instruction types specified for 'tcgen05.alloc'<br>`tcgen05.alloc.cta_group::1.sync.aligned [r1],32;` · sm_103a rc=255 Unexpected instruction types specified for 'tcgen05.alloc'<br>`tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32 [r1],32;` · sm_100a rc=0 <br>`tcgen05.alloc.cta_group::1.sync.aligned.shared::cta.b32 [r1],32;` · sm_103a rc=0 <br>[tcgen05-alloc.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-alloc.json#L22-L22) |
| <a id="spelling-e647701861e8"></a>tcgen05.cp.sync.aligned | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `tcgen05.cp.sync.aligned [r1],bx;` · sm_100a rc=255 Illegal modifier '.sync' for instruction 'tcgen05.cp'<br>`tcgen05.cp.sync.aligned [r1],bx;` · sm_103a rc=255 Illegal modifier '.sync' for instruction 'tcgen05.cp'<br>`tcgen05.cp.cta_group::1.128x256b [r1],bx;` · sm_100a rc=0 <br>`tcgen05.cp.cta_group::1.128x256b [r1],bx;` · sm_103a rc=0 <br>[tcgen05-cp.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-cp.json#L22-L22) |
| <a id="spelling-54cce42f21bf"></a>tcgen05.dealloc.cta_group::1.sync.aligned | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `tcgen05.dealloc.cta_group::1.sync.aligned r1,32;` · sm_100a rc=255 Unexpected instruction types specified for 'tcgen05.dealloc'<br>`tcgen05.dealloc.cta_group::1.sync.aligned r1,32;` · sm_103a rc=255 Unexpected instruction types specified for 'tcgen05.dealloc'<br>`tcgen05.dealloc.cta_group::1.sync.aligned.b32 r1,32;` · sm_100a rc=0 <br>`tcgen05.dealloc.cta_group::1.sync.aligned.b32 r1,32;` · sm_103a rc=0 <br>[tcgen05-dealloc.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-dealloc.json#L22-L22) |
| <a id="spelling-d68e73722c60"></a>tcgen05.fence::after_thread_sync | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `tcgen05.fence::after_thread_sync;` · sm_100a rc=0 <br>`tcgen05.fence::after_thread_sync;` · sm_103a rc=0 <br>[tcgen05-fence-after-thread-sync.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-fence-after-thread-sync.json#L22-L22) |
| <a id="spelling-230a12dd40d6"></a>tcgen05.ld.sync.aligned.32x32b.x1 | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `tcgen05.ld.sync.aligned.32x32b.x1 {r0},[r1];` · sm_100a rc=255 Unexpected instruction types specified for 'tcgen05.ld'<br>`tcgen05.ld.sync.aligned.32x32b.x1 {r0},[r1];` · sm_103a rc=255 Unexpected instruction types specified for 'tcgen05.ld'<br>`tcgen05.ld.sync.aligned.32x32b.x1.b32 {r0},[r1];` · sm_100a rc=0 <br>`tcgen05.ld.sync.aligned.32x32b.x1.b32 {r0},[r1];` · sm_103a rc=0 <br>[tcgen05-ld.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-ld.json#L22-L22) |
| <a id="spelling-0e059aa7d5e0"></a>tcgen05.mma.cta_group::1.kind::f16 | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `tcgen05.mma.cta_group::1.kind::f16 [r1],bx,by,r2,p;` · sm_100a rc=0 <br>`tcgen05.mma.cta_group::1.kind::f16 [r1],bx,by,r2,p;` · sm_103a rc=0 <br>[tcgen05-mma.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-mma.json#L22-L22) |
| <a id="spelling-7e069c7885eb"></a>tcgen05.mma.cta_group::2.kind::f16 | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `tcgen05.mma.cta_group::2.kind::f16 [r1],bx,by,r2,p;` · sm_100a rc=0 <br>`tcgen05.mma.cta_group::2.kind::f16 [r1],bx,by,r2,p;` · sm_103a rc=0 <br>[tcgen05-mma.json L23](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-mma.json#L23-L23) |
| <a id="spelling-a0f6451b93bc"></a>tcgen05.st.sync.aligned.32x32b.x1 | 仅核原 mnemonic 补入表内操作数的汇编；从原表的残缺助记符到修订拼法分列，未实际运行。 | `tcgen05.st.sync.aligned.32x32b.x1 [r1],{r0};` · sm_100a rc=255 Unexpected instruction types specified for 'tcgen05.st'<br>`tcgen05.st.sync.aligned.32x32b.x1 [r1],{r0};` · sm_103a rc=255 Unexpected instruction types specified for 'tcgen05.st'<br>`tcgen05.st.sync.aligned.32x32b.x1.b32 [r1],{r0};` · sm_100a rc=0 <br>`tcgen05.st.sync.aligned.32x32b.x1.b32 [r1],{r0};` · sm_103a rc=0 <br>[tcgen05-st.json L22](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/instruction/nvidia/blackwell/tcgen05-st.json#L22-L22) |

<a id="scale-vector"></a>

## 单次 K96 消耗多少个 scale

按同条矩阵形状与 block size 计算。K96 的 block32 取 M×3 与 3×N 的两侧 scale；block16 改为 M×6 与 6×N。mainloop tile K768 与 problem K 分别记在实现和输入行。

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
|

<a id="b300-legacy-k96"></a> **旧资料中的“FP4 K=96 仅双 CTA”应如何用？** 原笔记把 PTX ISA 8.8 的 SM103 特性与理论吞吐变化相连，但这一版例 89 有独立的单 CTA 与双 CTA block16 atom，必须用真实的 target、kind、MNK 和 scale size 作最终判断。K96 是一条指令的规约维；tile K768 的分块与问题的完整 K 属于其他层级。TMEM load-reduce 是另一项功能：同一指令将 TMEM 数据读入寄存器并给出所选归约值，可用于取 block-scale 量化所需的幅度统计；它没有把所有 attention 算法变成同一条指令。[两种实际 CuTe 配置](../cute-cpp/b300-blockscaled-gemm-layout.md#example-89) · [逐目标的完整模块与函数](../sass/b300-blockscaled-mma.md#same-cubin)。

<a id="source-nv-ptx-p16"></a>MXF4 E2M1×UE8M0 用 .block32；mxf4nvf4 的 UE8M0 可 block32 或 block16，UE4M3 用 block16。K=96 的 dense 形状在表 39 的非 .ws、group2、M=256 行，且限 sm_103a。 按 K 与版本区分 .block32 与旧 .scale_vec::2X 的 target notes。D 为 f32 的 blockscaled 类型与 P14 的非 blockscaled 分开。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-mma-scale-valid-comb-detail) |
| <a id="source-nv-ptx-p27"></a>K=96，block32 的 scale_A 为 M×3、scale_B 为 3×N；mxf4nvf4 block16 对应 M×6、6×N。SMEM descriptor 的 leading dimension stride 使用 byte-address mode 的 Target ISA Note 明列 sm_103a。 这是单次 MMA 的布局，不等同于批量输入的 host scale tensor 或 CUTLASS mainloop tile 布局。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-mma-scale-valid-comb) |

<a id="two-cta-lifecycle"></a>

## 释放 TMEM 要等到什么时候

规范要求双 CTA 两侧各一整 warp 参与，分配列数在 [32,512] 且为二次幂，两侧在释放前完成使用与 cluster 同步。ATH 的 E7 在其配置里 leader 申请并释放后续 ::1 为 5/5，申请未释放则为 0/5，换进程后恢复。每侧实际申请地址与时序仍缺。relinquish 管后续申请权，单独调用不能当数据已释放。

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
| <a id="source-nv-ptx-p12"></a>::1 每 CTA 一 warp；::2 每个 peer CTA 各一 warp 共同申请/释放，且释放前使两 CTA 的 TMEM 访问同步；两方 warp 最终都要参与。全 warp 活跃、全 lane 同指令同 nCols，.sync 等待全 warp，.aligned 分支须一致。 文档允许 dealloc 阻塞。T-5-E7 leader-only 后续 5/5 是该报告的行为；即使能运行，也不改变文档合作参与要求。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit) |
| <a id="source-nv-ptx-p13"></a>申请分配粒度 32 列，nCols 为 [32,512] 中 2 的幂；同 CTA 后继申请列数不得增加；退出前显式归还所有申请，dealloc 指向此前分配。relinquish 放弃该 CTA 以后分配的权限；commit 让 mbarrier 跟踪本发出线程先前同 CTA group 的受支持异步操作，完成后 arrive::one。 释放、放弃许可、异步完成是三个动作。后继 kernel 5/5、0/5 是 H2 观测，模型手册不生成次数。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit) |
| <a id="source-nv-ptx133-p28"></a>9.3 仍把 group2 的 alloc、dealloc、relinquish 列为两个 peer CTA 各一 warp 的集体操作；.kind::i8 专用清单继续没有 103；base .ashift 的 M 与 A collector 限制仍在。 用 9.2 解释原报告的目标时代；9.3 的复对提供版本参照，同一厂商的手册不计作独立原机复现。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.3.0/parallel-thread-execution/index.html#tcgen05-issue-granularity) |
| <a id="source-run-build-p8-15"></a>双 CTA 资源生命周期各 peer 用一整 warp 参与；同版 §9.7.16.5 表 47 给出释放前两侧 cluster barrier 后退出。表 48 一侧把 barrier 放在 dealloc 后，可出现非确定挂起。 成对 rank 仅最低位不同；两边相同 .cta_group；本轮 alloc-protocol-2 无在飞 TMEM 写。ptxas 成功无法判定 runtime 两侧参与；H2 leader-only 5/5 保留原条件 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-issue-granularity) |

<a id="ath-405eac13184cc5"></a><a id="author-405eac131"></a> **TMEM 实际从哪端读，释放前等待什么。** 按当前 PTX 规范，tcgen05.ld 把 TMEM 读到 warp 的寄存器，tcgen05.st 把寄存器写到 TMEM，tcgen05.cp 按 shared 描述符往 TMEM 拷贝。三者的源、目的和执行者都不能互换。tcgen05.wait::ld / wait::st 等相应的 TMEM 读写；先前异步 MMA 的完成用相应 commit 与 mbarrier 关联。申请返回的 TMEM 地址可以写到 shared 的持有位置，这并未把 accumulator 变成 shared 对象。释放对应列之前，核使用者、双 CTA 生命周期、可见性以及所有在飞读写；允许后续申请的 permit 与已经申请的列是不同资源。 原权限键 `get p:data/idioms/tmem-lifecycle.md`。[相应实现或实测条件](b300-blockscaled-mma.md#two-cta-lifecycle)

<a id="ath-3f52e3b19a780b"></a><a id="ath-a08cbeb052f992"></a><a id="author-3f52e3b19"></a> cta_group::2 在实测配置中由每个实际申请方用整 warp 配对释放。只有 leader 申请与释放时，5/5 后续 ::1 申请成功；两 CTA 分别申请并各自释放，亦为 5/5。 仅 leader 申请而无人释放，后续 0/5；同步点收到未完全释放错误；更换进程后 5/5 恢复。M036 只证首次 launch；M030 的两个实际 owner 各需释放，单独 relinquish 不代替释放。旧 compute.md:125 的双发失败在 E7 独立池模式未重现，共享同一地址仅是来源假设。。观测按原卡、候选版本和后续分配/结果核对。

<a id="ashift"></a>

## 融合 .ashift 与独立 shift 怎样区分

先写清 TS 或 SS、A 空间、B collector、kind、.ws 与 discard/lastuse，再跑对应 assembler。把 use/fill、SS 或 .ws 拼到同一形式有实际拒绝。独立 tcgen05.shift...down 另有形参。ATH M034/M035/M105 的原判词还缺两份原 probe 的逐字实参与原工具小版本。

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
| <a id="source-nv-ptx-p10"></a>不使用 block scale 的 f16、tf32、f8f6f4 可用 TMEM A 与 SMEM B；顺序为 .cta_group::1 或 ::2、.kind、.ashift、可选 A collector。M 只许 128/256；默认 discard，.ashift 与 A collector 的 use/fill 非法；按实际 kind 的合法 M/K。8.8 起 .ashift 随 sm_100f 家族（表 61）。 M128N128K16 对应的 kind 需回看。实际 PTX 拼写、是否正确移一次、SASS 对应 PC 各需同构建原件。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) |
| <a id="source-nv-ptx-p11"></a>.ws 语法限定 .cta_group::1，B collector 是 b0–b3，语法没有 .ashift。独立 shift 支持 sm_103a，语法栏为 tcgen05.shift.cta_group.down，示例的 .down 位于 .cta_group 之前；每个 32-byte 单元向下一行，除末行外，taddr lane 对齐 32。 保留语法栏和例子的原顺序。H2 观测的 UTCSHIFT.DOWN 属其独立指令对象。融合的 PC/cubin 未给。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma-ws) |

<a id="ath-3fc639f6bc9244"></a><a id="author-3fc639f6b"></a> 在 H.1 的 TMEM A、M128N128K16 随机对照中，报告在 MMA 读取 A 后作一次下移，16384 个输出与显式 shift 路径相同；M105 的 base 和 .ws 拼法均被 ptxas 拒。 两页都标 B300、sm_103a、CUDA 13.2。M035 另报同时加显式 shift 会移两次。M005 的 UTCSHIFT.DOWN 对应独立指令。当前材料缺两例逐字 PTX、ptxas 小版本及融合点对应的 cubin/SASS，融合写法一般性保留待核。。观测按原卡、候选版本和后续分配/结果核对。

<a id="f8f6f4-accumulator"></a>

## 同一静态 opcode 能确定舍入吗

非 blockscaled E4M3/E4M3 的 D 从 F16 改为 F32，descriptor bits 4–5 改变；两个对象的 UTCQMMA 拼写仍同。检查 TMEM 读回时还需读 LDTM 或 PACK16BIT。人工 oracle 先得到 2048，再逐 issue 加 1 共 32 次，两种假设可给出 2048 或 2080；尚缺四 warp 的同机输出。

[K96 Target ISA Note](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-matrix-shape-target-isa-note)

[返回 GPU Wiki 目录](../../README.md#by-problem)

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
| <a id="source-nv-ptx-p14"></a>位 4–5 的 dtype 对该列可 F16=0 或 F32=1；bits 7–9 A、10–12 B 可 E4M3=0、E5M2=1、E2M3=3、E3M2=4、E2M1=5。dense no-ws、group1 可 M64/128、N 为 8 的倍数至 256、K32。D 是 TMEM accumulation/destination，enable-input-d 决定是否读原 D。 这确立允许的 D 表示。内部逐步累加精度、一个未辨 descriptor 的实际指令及长 K 的舍入结论仍需原实测。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-instuction-desc-kind-tf32-f16-f8f6f4) |
| <a id="source-nv-ptx-p15"></a>16-bit D 在 TMEM 每 32-bit word 仅低半字有一个元素；tcgen05.ld 可选择把两个 16-bit chunk 打包进一个寄存器。warpgroup 的 warp 0/1/2/3 分别可读 TMEM lanes 0–31/32–63/64–95/96–127；M=128 group1 的地址见 Fig 211–212。 物理 TMEM 存放和寄存器读回分开。不能从 N128 占列数、数到半字错误或一次全零测试推断累加格式。 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-packing-formats-mat-d) |
| <a id="source-run-build-p8-14"></a>M128N128K32 E4M3/E4M3 的 SS 非 blockscaled .kind::f8f6f4，D 从 F16 改为 F32，descriptor 常量由 0x08200000 到 0x08200010。两份 cubin 的 0xa0 都是 UTCQMMA。 ISA 9.1 table 42 位 4–5；A/B type 0，M>>4,N>>3。readback 独立组以 0x30 的 LDTM、LDTM.PACK16BIT 对照。形状、类型受 descriptor 控制；opcode 名称本身不能证明内部累加精度 | [固定原来源](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instuction-desc-kind-tf32-f16-f8f6f4) |
