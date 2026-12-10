# E90001　同一 cubin 的函数和相对 PC

同一个输入、工具链和目标生成的 PTX `.entry` 与 `cuobjdump` 的 `Function` 按完整 mangled symbol 配对（显示时取该完整符号的 SHA-256 前 12 位作摘要标签）。例 89 的 CUDA 13.1.115、`sm_103a` cubin 中，单 CTA 符号摘要 `d8ee41e53128` 有 8 处 `UTCOMMA.BLOCK16`，首个函数相对 PC 为 `0xc080`；双 CTA 符号摘要 `bbdc42f373f6` 有 8 处 `UTCOMMA.2CTA.BLOCK16`，首个为 `0xf380`。

适用条件为 SASS，例 89 静态对象，CUDA 13.1.115；按输入/cubin SHA 和完整符号。

[可离线组装的完整模块](../../examples/disassembly/blockscaled.ptx) · [按同一函数核偏移](../../examples/disassembly/sass_offsets.py)

<a id="contract"></a>

## 输入和验证

独立教学模块 `probe_block16` 只有一处 `UTCOMMA.BLOCK16`，首个函数相对 PC 为 **0xb0**。在 `examples/disassembly` 运行 `python3 sass_offsets.py blockscaled.ptx probe_excerpt.sass` 可离线复读自带摘录；装有 CUDA Toolkit 时，在同一目录将该 PTX 组装为单目标 cubin，再用 `cuobjdump` 反汇编并与输入配对（见 [三个完整命令](../../examples/disassembly/README.md)）。该模块仅用于静态组装，不初始化 TMEM 或运行状态；静态位置数与动态执行次数分开计数。

<a id="same-cubin"></a>

## 从例 89 的 PTX 找同一函数的相对偏移

例 89 此次 `sm_103a` 静态观测绑定到同一对 PTX/cubin：PTX SHA-256 为 `23f58b9dddfd83f2f3e847489bfa9eadb4cc73a0efa6524911f3ca59a33c6808`，cubin SHA-256 为 `013a901c9d00e8717112707155e0b1ede2b3a9788f71b4d16c1c64e5ce71f9f9`。PTX 的 `.entry` 与 `cuobjdump` 的 `Function :` 均给出完整 mangled symbol。同名配对后，单 CTA 函数中有 8 处 `UTCOMMA.BLOCK16`，首处相对入口 `0xc080`；双 CTA 函数中有 8 处 `UTCOMMA.2CTA.BLOCK16`，首处 `0xf380`。

<a id="detail-3"></a>

配对与统计以完整符号分组；符号过长时仅在显示时缩写为 SHA-256 前 12 位，匹配逻辑始终比较完整符号。

<a id="detail-4"></a>

## 怎样把一条 CUDA 源语句、PTX 和实际模块中的 SASS 对齐

`nvcc` 输出虚拟 PTX，`ptxas` 针对具体 SM 生成 cubin；`cuobjdump --dump-sass` 或 `nvdisasm` 只反汇编指定的单个模块，JIT 或 fatbin 中不同目标可能对应不同实现。编译带 `-lineinfo` 后，按模块、kernel 符号和地址/PC 偏移到 NCU Source 页核对源行；stall sampling、dynamic instruction count 与内存事务另需对应采集 section，缺运行报告时只能证明静态指令与源行映射。PTX 的 `%r`/`.reg`、`.pred`、`.param` 与 SASS 的 `R`/`UR`/`P` 命名和分配机制需分别解释。

<a id="detail-5"></a>

## 只改 PTX 的入口名，选中函数的 SASS 是否真的会变

对一个每线程计算一个 FP32 输出、K 维用 `__fmaf_rn` 的小 GEMM，先用 CUDA 13.1 `nvcc` 生成一份固定 PTX；再只替换 `.entry` 后的函数名（参数槽和指令体逐字不变），以 `ptxas -O3` 汇编。在 `sm_100` 与 `sm_103a` 上，cubin 大小均为 `gemm` 9056 B、`control_gemm` 9184 B、`cutlass_gemm` 11960 B。`gemm` 与同长度对照组 `control_gemm` 选中函数的 224 条反汇编记录逐条相同（排除了纯符号表长度的影响），而 `cutlass_gemm` 变为 240 条且指令序列不同。该实验只确立这两个目标与编译器版本的静态差异，不含 GPU 计时，也未确定编译器内部优化策略名。

<a id="multimem-functions"></a>

## 从两个 .entry 将 LDGMC 和 STG 配回同一函数

教学 PTX 的 `multicast_half8` 与 `multicast_bfloat8` 各有一次 reduce load 和一次 multicast store。CUDA 13.1.115 将各自入口的 PTX 对到同一个 cubin 的同名 Function：sm_90 / sm_103 均在相对 0x20 载入、0x50 存储。区分两函数的是 LDGMC 的 F16x8 / BF16x8，下一条目标存储在两函数内都为 STG.E.128。若直接对整个模块数 STG 会得两处，无法判定哪处与哪条 load 配对。可离线读逐入口对照表，也可重建对象后用 `cuobjdump --dump-sass` 复读这两个函数。[按函数与目标列出的指令及合法地址](../ptx/E80004-barriers-fences-and-memory-orders.md#multimem-code-and-address) · [完整 PTX 与命令](../../examples/disassembly/README.md#multimem)

## 相关条目

[从同一 action 的绝对 PC 找源行](E90002-absolute-pcs-and-line-information.md) · [tcgen05 block-scaled MMA 的操作数和尺度](../ptx/E80001-blockscaled-mma-operands.md) · [TCGEN05 MMA 的发射、完成和供数 · mma-issue](../../microbench/nvidia/b300/tensor/E20003-tcgen05-mma-issue-and-completion.md#mma-issue)
