# 机器指令属于哪个构建、报告和地址

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="same-cubin"></a>

## 按完整函数和 cubin 核相对偏移

CUTLASS 例 89 的 103f 模块 SHA 起于 5bedcfb5，103a 起于 013a901c。两个模块内，1CTA/2CTA 各有 8 处 block16 PTX 与 8 个对应助记符的静态 SASS 位置，首相对偏移分别为 0xc080、0xf380。固定源和同模块完整函数支持这一关联；优化后的逐 PTX 行对应仍须调试信息。另一个自写 packed_sum 在三目标各自的 cubin 内由 add.rn.f32x2 得到相对 0x50 的 FADD2。CuTe DSL 的三个 103a 模块有各自的 PTX/cubin 对，VS16 的相对 0x2670 与双 CTA VS32 的相对 0x28d0 只回其所属对象。

同 target、cubin SHA、完整 specialization 内的 PTX/SASS。[generic、f、a 的结果怎样同时读](../ptx/b300-blockscaled-mma.md#build-target)

DSL 自己的三组 PTX/cubin 对；与例 89 分别取各自对象。[三个成功模块各自发出什么](../cute-dsl/b300-blockscaled-gemm.md#compiled-modules)

<a id="report-source"></a>

## 报告 PC 的 PTX 与源码落在哪里

Moral 第一轮 LDGSTS 报告中，PC 0x100055df970 的 source_info 回到采集修订 memory_paths/ldgsts.cu:20，ptx_by_pc 与 sass_by_pc 分别给 cp.async.cg.shared.global 与 LDGSTS.E.BYPASS.128。第一轮单 SM UMMA 另有自己的 0x100055ddc00、umma_1sm.cu:67、tcgen05.mma.cta_group::1.kind::f16 与 UTCHMMA。十份 TMA 的 260 行是第 254 行起内联汇编的 shared mbarrier 实参；已核采集配方指定 CCCL 13.1.78-1 发行头，尚缺采集现场逐文件哈希。

校准报告的同 action、PTX 与发行头坐标；计数归整 launch。[TMA 路径与 DRAM 是否计同一批字节](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#tma-byte-calibration)

同份 LDGSTS 报告、action、PC 与作者 .cu；字节归整个 launch。[LDGSTS 的原报告到底计了什么](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#traffic-window)

同份 UMMA 报告、action、PC 与作者 .cu；逐 PC 动态计数缺。[发射一个 MMA 与完整 kernel 的时间窗如何分开](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#umma)

<a id="report-limits"></a>

## 没有 lineinfo 时最多知道什么

九份 BF16 原件各有一个 launch，完整 mangled symbol 文本分成五种，频数 3、3、1、1、1。对所选 161 个地址，SASS 可读，PTX/源行未取到。其他 25 份所选地址有 PTX，其中 15 份可回作者原 .cu，10 份指发行依赖头。跨报告的同名或同偏移只能帮助检索。

九份 BF16 各以自己的报告和函数核静态位置，五种符号文本。[IAction 能解出一条指令就有动态样本吗](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#hotspots)

<a id="opcode-model"></a>

## 操作类、回退周期与实测如何区分

CUDA Binary Utilities 13.1.1 表 8 的章节指定 CC10.0/12.0。要写 10.3 的确切后缀，应读同目标反汇编。ATH 的 opclass、operand-form、代码回退周期和布尔配置给软件解释，例如某类指令回退值为 4；实际依赖时延要回有单位、变体与测法的原探针。

[采集版 .cu 第20行](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/memory_paths/ldgsts.cu#L20)

编辑原证索引。[r12_b_build.tsv](../../../r12_b_build.tsv) · [r08_a_dsl.tsv](../../../r08_a_dsl.tsv) · [r11_b_pc.tsv](../../../r11_b_pc.tsv) · [r12_b_header.tsv](../../../r12_b_header.tsv) · [r12_b_examples.tsv](../../../r12_b_examples.tsv)
