# E21503 MI308X 的 dispatch、attention 与 CU 计量

MI308X 的位压缩 mask 一窗给 100×SQ_LDS_BANK_CONFLICT/SQ_INSTS_LDS=72.7%，按 GPU 时间定义的 LDSBankConflict 为 3.7%。比较 K_PAD、VT_STRIDE 或 XOR 后端时保留实际 dispatch 墙钟。

**同一负载的 ATT、LDS 指令比、P50、debug 拷贝与 MFU 各能证明什么？**

<a id="gemm-throughput"></a>

## MI308X 旧 GEMM 笔记的 204.7 TFLOP/s 是哪一项比较？

原笔记以 MI308X、BF16、256×256×64 GEMM 为起点，按 MFMA 与 LDS 搬运的不同 stage 安排依次对比，末窗报告 204.7 TFLOP/s（较上一步 +5.8%）；同文的 202 是另一实现。记录缺样本量、计时器、驱动、时钟及完整运行日志，引用时只保留作者原窗口径。

<a id="attention-load-dependencies"></a>

## dK/dV 同一个 dO 被读两次时怎样证明等待来自哪条路径？

原作者在 MI308X 的 dK+dV 核中观测到每 wave 172 条 VMEM、约 60% 等待：一条路径协作装入 `lds_dot`，另一条为 dP 的 MFMA B 独立发起 8 次 VMEM，每 wave 平均 5.5 轮，模型折算重复读 44 次。将 dP 提前到 `Qᵀ` 覆盖 `lds_dot` 之前、沿用同一 B 布局从 LDS 读取后，作者报 7.66→6.52 ms（约 −14.9%）。复核时需同时核对 `SQ_INSTS_VMEM`、`SQ_WAIT_ANY` 与数值正确性，原计数不能独立证明因果。以上均为作者实验观测，不构成 FlyDSL 编程前端说明。

<a id="gdn-dispatch"></a>

## MI308X 的 chunk GDN 怎么选可比 dispatch 窗和 V 轴并行度？

对照双方均从已备好 `a/g_cumsum` 的后半段切入：基线窗口合计 `recompute_w_u_fwd`、`fwd_h` 与 `fwd_o`，在同一 `rocprofv3 --kernel-trace` 中按匹配 dispatch 的 duration 求和；PyTorch 只作数值参考，输入构造与前半段另计。对热形状 `(8,32,128,128)` 作者保留 `BLOCK_DV=64`；而 `(2,8,128,128)`、`(8,16,128,128)` 在该方案下只有 16 或 32 个 CTA，低于实验机的 80 CU，改用 `BDV32` 可提高并行度。V47 之后静态 LDS/VGPR 下降并不保证大 T 更快，仍需核对各形状的 `SQ_LDS_BANK_CONFLICT`、VMEM/TCP 与 wait，且每 CU 仅驻留 1 个 CTA 与递归依赖仍可能成为瓶颈。原记录为 2026-05-09 的作者实践，自述未保留全版本 changelog。

<a id="lds-instruction-ratio"></a>

## 72.7% 的 LDS 指令比以什么为分母？

原 V7 位压缩 mask 中，`100×SQ_LDS_BANK_CONFLICT/SQ_INSTS_LDS` 以 LDS 指令数为分母，得 **72.7%**；而作者按 GPU 时间定义的派生指标 `LDSBankConflict` 仅 **3.7%**。调整 `VT_STRIDE` 或改用 `K_PAD=0` 的 XOR 后仍须以墙钟为准。另一组测试删去 37 个 `s_nop` cycles 后反而慢约 1.78%：四条 MFMA 链存在 16–31 cycle 的 drain，而替代掩码使 VALU 从 96 条增至 128 条（旁证 `MfmaUtil` 约 29.6%）。指令数、指令间等待与时间占比属于不同口径，不能把每个静态 NOP 都算进关键路径。

<a id="moe-debug-copy"></a>

## 为何导出 valid_blocks 会污染 MoE 的版本比较？

原 profile 路径在热循环内调用 `num_valid_ids[0].item` 会触发宿主同步与拷贝。保留 v2 对照时，应把 `exact valid_blocks` 诊断移出计时区，按各自路径使用缓存或上界 launch 策略，并逐项对齐 routing、量化和各 stage 窗口。

<a id="profiler-library-versions"></a>

## 遇到 profiler configuration period 的 SIGABRT，应核哪两套库？

该故障源于进程同时加载了 PyTorch 自带的 `librocprofiler-sdk.so`（及 register 库）与系统 ROCm 的另一套组合。排查时先保留可复原环境，对照进程实际加载的动态库路径及 ROCm/rocprofv3 版本（作者在原环境调整链接后重试）。该报错发生在 profiler 初始化阶段，不能当作某个 GPU kernel 的执行时间。

<a id="attention-outputs"></a>

## 同为 MI308X attention，应先对齐哪一条输出合同？

BF16 mask+LSE 路线从 V0 到 V7 由 50.6 提至 71.8 TFLOP/s（约 +42%）。另一路线明确为 D64 BF16 无 mask，作者指出早期 CK/SDPA 的无 mask 数据实为 FP16，不能用作该 BF16 验收基线。SageAttention 则采用量化，在 gfx942/80 CU 上 S=8192 与 32768 分别报 191.9 与 199.1 TFLOP/s（后者约 42.7% 原峰值），其 62–64 TFLOP/s 属另一对照路径。本条目未附可复现的原始采集报告。

<a id="dispatch-selection"></a>

## 选择同一次 dispatch 与采集工具

在装有 ROCm 和 MI308X 的主机上，让待测程序在内部固定 shape、精度和热身次数，并独立校验输出。下面的 `attention_bench` 是读者自己的可执行程序，参数可追加在程序名之后。

```sh
rocprofv3 --kernel-trace --output-format csv -d trace-mi308x -- ./attention_bench
```

在生成的 kernel trace 中按 GPU、队列、dispatch ID、kernel 名和发射顺序选中一次工作。每项取结束时间减开始时间，按 CSV 表头保留单位。GDN 的后半段包含三个基线 dispatch，各项先在同一次迭代内求和，再在重复的迭代间取中位数。

<a id="roofline-and-utilization"></a>

## 从算术强度和每 CU 工作量估计利用率

有了同次 dispatch 的时长 t 秒、有效工作 F FLOP 和按算法估出的最低流量 B 字节，可以分别求 F/t FLOP/s、F/B FLOP/B，再用同卡同精度的峰值计算 roofline。读取卡档时要选择相同的算力分母。以 206 TFLOP/s 与 5.3 TB/s 为例，分界约 38.9 FLOP/B；232 TFLOP/s 的软件参照给约 43.8 FLOP/B。[MI308X 的两组峰值假设](../../../hardware/amd/E10019-mi308x-hardware-specifications.md)

<a id="instruction-trace"></a>

## 按 dispatch 和 ISA 分摊采样

如前文 [72.7% 与 3.7% 两种 LDS 口径](#lds-instruction-ratio)所示，原始计数比与时间占比不可互换。复测自己的 dispatch 时，先确认本机 ROCm 为所选 agent 提供的计数器与派生公式，再单独采 PMC，并记录每个 dispatch 的设备、形状和采样次数：两项原始计数可直接重算指令比，时间占比则须沿用该版本的时间归一化定义。ATT 中一条源码行可能展开为多条 ISA，需按指令地址读取采样。

<a id="validation"></a>

## 固定形状的正确性与计时检查

保持 BF16、mask 语义、输入和随机种子一致，每次只改 `VT_STRIDE` 或 `K_PAD`/XOR。每种布局都先比对输出与参考，再用相同热身次数和计时边界复测。即使指令比下降，仍须核对派生冲突时间占比与 dispatch P50；原案的布局改动中既有性能回退，也有正确性失败。

<a id="cu-utilization"></a>

## 工作块、资源与 CU 利用率

以 80 CU 的实验机为例，16 个 CTA 的一轮发射最多覆盖 16 个 CU。把每块的 V 分块宽度由 64 改为 32 可增加 grid 中的块数，同时须记录每块 LDS、VGPR、活跃 wave 及同形状同边界下的时长。这里的 `grid/CU` 只是空间覆盖上界，能否达到还取决于资源驻留与递归依赖。

<a id="timing-scope"></a>

## MI308X 的 397B-TP2 时间窗怎样定义？

作者原形状为 `(B,Hg,H,K,V)=(1,8,32,128,128)`，预先算好 `a/g_cumsum`。使用 `rocprofv3 --kernel-trace -f csv` 跑 2 次 warmup、5 次 target，取末 5 次 P50（中位数）；比较前须将基线的 `recompute_w_u_fwd`、`chunk_gated_delta_rule_fwd_kernel_h` 与 `fwd_o` 对齐到同一后半段。

<a id="att-and-p50"></a>

## CK 与手写 D64 的 ATT、ISA 和 P50 分别可证明什么？

gfx942 的无 mask 路径需以同 dtype、同 D 的 CK 实际 ATT 为对照，并用对应 HSACO 的 `llvm-objdump` 确认 ISA。FP16 文档分别给出两组 P50（3.327254 ms 与 3.5877335 ms），输入及版本在原段分列，不可混作 BF16 基线。该文约定 10 次热身、50 次被测 dispatch；另一轮 BF16 无 mask 的可见收益约 0.7%，须评估噪声。`pairpack`、`K dword-to-LDS`、`K chunk32` 和 `swizzle` 等开关只有在正确性与 P50 时延均通过后才应修改默认值。

<a id="historical-comparisons"></a>

## 同次基线、版本和计时分母

下列历史标题包含独立数字、分母或易误读结论。请保留作者的版本标签和单位，并结合同节的测试输入、正确性与对照方法解读。

历史 AMD 案例/指南中的停止或优化条件中，90% 属作者经验判断，不能替代当前 kernel 的计数证据。

| 实现与限制 |
| --- |
| When utilization reaches 90% or Checklist is exhausted |

旧 MI308X FlyDSL 的作者观察：分两遍、改变 wave 数、`BLOCK_M`、LDS 复用或指令顺序属于不同对照。单 wave 删 barrier 的结论只对依赖与可见性已满足的原实现成立。

| 实现与限制 |
| --- |
| 1. Two-Pass (split dV/dK loops) regresses 46% despite improving occupancy |
| 4. Multi-wave (4 waves) is 2.9× slower for backward despite working for forward |
| 6. Not hoisting loop-invariant global loads wastes 33% performance |
| 8. All Barriers in a 1-wave Kernel Are Redundant — Removing Them Gains +5-7% |
| 9. Dead LDS Buffer Causes -15% Performance Loss (No Error, No Crash) |
| 10. Strided Scalar LDS Reads Can Eliminate Transpose Buffers (dQ lds_kt: -37%) |
| 1. VT_STRIDE = BLOCK_N + 8 from the SageAttention recipe regresses bf16 by 5–12% |
| 18. K/V LDS sharing with extra barriers regresses 30% |
| 25. Persistent kernel regresses −3.1% on flash attention |
| 26. P-pack reorder (before V store) regresses −0.7% |
| 27. sched_group_barrier MFMA/DSRD interleave regresses −0.7% |
| 32. BLOCK_M=64 doubles KV iterations — 28 TFLOPS regression on small D |

BF16 causal，B=1024、H=8、S=326（补齐至 352）、D=64。dQ 与 dK+dV 分开计时，V2 虽快但正确性失败。按 V11 的 4.834 ms 到 V12 的 4.690 ms 折算约 −2.98%，原标题的 −1.6% 未给出相同分母。

| 实现与限制 |
| --- |
| V0 — Initial baseline (11.08 ms, 46.92 TFLOPS, 22.8% peak) |
| V1 — Two-Pass split dV/dK (16.23 ms, 32.01 TFLOPS — reverted) |
| V2 — Larger block_n=64 (10.78 ms, 57.39 TFLOPS — reverted, correctness failure) |
| V4 — Barrier removal for dK+dV (10.509 ms, 49.45 TFLOPS, +5.4%) |
| V5 — dQ baseline (11.052 ms, 35.27 TFLOPS) |
| V6 — K^T transpose merged (9.048 ms, 43.08 TFLOPS, -18.1%) |
| V7 — Vectorized dS LDS write (8.757 ms, 44.51 TFLOPS, -3.2%) |
| V8 — Dead LDS buffer removal (7.433 ms, 52.43 TFLOPS, -15.1% 🔥) |
| V9 — Loop-invariant hoisting (4.982 ms, 78.23 TFLOPS, -33.0% 🔥🔥) |
| V10 — Softmax FMA fusion (4.899 ms, 79.56 TFLOPS, -1.7%) |
| V11 — Scale deferral (4.834 ms, 80.63 TFLOPS, -1.3%) |
| V12 — Full barrier removal (4.690 ms, 83.11 TFLOPS, -1.6%) |
| V12c — dS register bypass (4.655 ms, 83.74 TFLOPS, +0.76%) |
| V13 — dK+dV: lds_qt → lds_dot merge (7.66 ms dK+dV, -27.1%) |
| V14 — dQ: lds_kt elimination via strided scalar reads (2.93 ms dQ, -37.0% 🔥🔥) |
| V15 — dK+dV: dO B-operand from LDS (6.52 ms dK+dV, -14.9% 🔥) |

独立的 free-mask 前向，FP32 mask 按头广播。5.25→4.14 ms 对应作者的 vec mask 与 bit-packed 二元掩码路径，更换掩码语义须重验。

| 实现与限制 |
| --- |
| V0 — Initial baseline with D=128 padding (20.3 ms, 10.4 TFLOPS) |
| V1 — Mask index hoisting (20.5 ms, no improvement) |
| V3 — Vectorized mask loading + final tuning (5.25 ms, 39.9 TFLOPS) ✅ |
| Grid=(B×H) experiment (5.74 ms, 9.3% regression — reverted) |
| V4 — Mask bounds-check removal (5.47 ms, neutral — reverted) |
| V6 — K inter-block prefetch (5.41 ms, neutral — reverted) |
| V7 — Bit-packed binary mask (4.14 ms, 50.6 TFLOPS) ✅ |

BF16 arbitrary mask，Q/K/V=(1024,8,316,64)。`F.pad` 放在 API 内外会改变计时边界；最终 11.7 ms 为组合路径，dQ 与 dK/dV 的单个 kernel 时长需另核。

| 实现与限制 |
| --- |
| V0 — Naive integration with F.pad (12.8 ms) |
| V1 — Pre-allocate + move F.pad outside loop (12.1 ms, -5.5%) |
| V2 — F.pad inside API, pre-allocated outputs (11.9 ms, -1.7%) |
| V3 — OOB guards, eliminate F.pad entirely (11.7 ms, -1.7%) |
| V3 result — Final (11.7 ms, 44.7 TFLOPS) |

旧 SageAttention 实验的版本演化：不同 `VT_STRIDE`、V/K 缓冲与调度会同时影响 LDS/VGPR，输入精度、shape 与对照基线须沿用原例。

| 实现与限制 |
| --- |
| V4: Core Arithmetic Optimization → 69.3 TFLOPS |
| V5: V Pre-transpose → ~2.5% Improvement |
| V6: PV Scheduling Hint → 73.8 TFLOPS |
| V7: VT_STRIDE Alignment Fix → 131.3 TFLOPS (+78%) |
| V8: P Value Pre-packing → 133.9 TFLOPS (+2%) |
| V12: Single-buffer V → 168 TFLOPS (+25%) |
| V13: Single-buffer K+V → 186.1 TFLOPS (+11%) |
| V14-V27: Fine-tuning Phase (186 → 192 TFLOPS) |

## 相关实验与规格

[MI308X 的资源配置、精度与屋顶线假设](../../../hardware/amd/E10019-mi308x-hardware-specifications.md)
