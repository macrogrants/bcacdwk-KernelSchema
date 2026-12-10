# E70008　DSL attention 的前后向与 split-KV

paged causal prefill 逐请求用 HND 页表取有效 KV，根据 cu_seqlens_q 与各序列 Q/K 的相对位置设因果边界，Q heads 可整除映射到 KV heads。decode 的 SQ=1，按 seq_lens、page table、head 映射以及 bmm1/bmm2 的 scale 算同一行输出。

适用条件为 CuTe DSL，固定 Q/K/V 布局与版本；历史 4 题各有受测 shape/验收。

<a id="contract"></a>

## 输入和验证

SM90 的 backward 共享 KV head 时多个 Q heads 的 dK/dV 要用 FP32 累加临时区；单 Q/KV head 配对时相应输出 dtype 须匹配 Q。验证 prefill、decode、主反向与最终 convert 各自的输出和计时范围。

<a id="sm120-source-fa-vendor"></a>

## 移植历史 flash_attn.cute 时哪些导入阻断了编译

在旧 SM120 / `cutlass-dsl 4.4.2` 环境下直接 vendor 历史 `flash_attn.cute` 的尝试在补写 3 个 shim 后即停止，后续还需多少改动并未测出；旧 checkout 含 15 个 Python 文件，后续示例又引入 `quack`/`helpers` 等依赖，原记中 3186 与 2908 两处行数的统计范围不明。

<a id="fa4-prefill"></a>

## fa4_prefill

页式 causal prefill。HND 布局，query/KV 头数整除，并以 query 在各序列内的位置形成因果边界。返回输出 tensor。

<a id="fa4-decode"></a>

## fa4_decode

按每条 seq_lens、页表、head 映射和 bmm1/bmm2 scale 作单步 attention。production 采集适配器与原 seed 不是同一入口。返回输出 tensor。

<a id="sm90-backward-shapes"></a>

## SM90 backward 换 head_dim、窗口或 sparse Q block 后会选哪个 tile

在 FlashAttention 固定入口的 SM90 分支，调用 _tile_size_bwd_sm90 并将返回的 m/n、stage、交换标志和 atom 布局传给 kernel。从 96 增至 128 且无 mask 时 M 从 64 变成 80；causal/local 或不能被 80 整除的 sparse Q block 改回 64。sparse Q=160 则保留 80。到 192 时分别核 V 维度以决定 dO stage。线程数为 (MMA WG+1)×128，cluster_size=1，use_2cta_instrs=False。

<a id="detail-6"></a>

| QK / V head dim | causal / local；sparse Q block | M×N | Q/dO/PdS stages | SdP/dKV/dQ swap | AtomLayout M/N/M | MMA WG；单 WG dQ |
| --- | --- | --- | --- | --- | --- | --- |
| 64 / 64 | 0/0；无 | 128×128 | 2/2/2 | 1/0/0 | 1/2/2 | 2；0 |
| 96 / 96 | 0/0；无 | 64×128 | 2/2/2 | 1/0/0 | 1/2/1 | 2；1 |
| 128 / 128 | 0/0；无 | 80×128 | 2/2/2 | 1/0/1 | 1/2/1 | 2；0 |
| 128 / 128 | 1/0；无 | 64×128 | 2/2/2 | 1/0/0 | 1/2/1 | 2；0 |
| 128 / 128 | 0/1；无 | 64×128 | 2/2/2 | 1/0/0 | 1/2/1 | 2；0 |
| 128 / 128 | 0/0；128 | 64×128 | 2/2/2 | 1/0/0 | 1/2/1 | 2；0 |
| 128 / 128 | 0/0；160 | 80×128 | 2/2/2 | 1/0/1 | 1/2/1 | 2；0 |
| 192 / 128 | 0/0；无 | 64×96 | 2/2/1 | 0/1/0 | 1/2/1 | 2；0 |
| 192 / 192 | 0/0；无 | 64×96 | 2/1/1 | 0/1/0 | 1/2/1 | 2；0 |
| 256 / 256 | 0/0；无 | 64×64 | 1/1/1 | 0/0/0 | 1/1/1 | 2；0 |

<a id="sm103-backward-sparse"></a>

## SM90 能用的稀疏 Q 块，到了 SM103 backward 为什么报错？

FlashAttention `6f644f9e` 的 CuTe 实现在定长 BF16、`Dqk=Dv=128`、非因果且无局部窗口下，通过 `flash_attn_func` 的 autograd backward 进入 `_flash_attn_bwd`（CC 10.3 编码为 103，走 10.x 分支）。公开入口把前后向稀疏元数据分成两个独立可选参数：`block_sparse_tensors` 传给 forward，`block_sparse_tensors_bwd` 存入 autograd context 并交给普通 attention 的 `_flash_attn_bwd(..., block_sparse_tensors=...)`。下表“稀疏”指**提供了后向元数据**——若只传前向元数据，后向收到 `None`，在 SM103 默认 2CTA 条件下会静默走稠密双 CTA，也不会校验前向 `(Q,KV)` 块大小；要求稀疏梯度须另传后向 Q 方向索引。表中 `SK=257` 为真实 K 序列长，右列为内部补齐长度。[两个公开参数](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2747-L2772) · [普通 backward 实参](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2536-L2557)

| 后向输入与导入前设置 | 主 tile M×N | cluster CTA / 2CTA 指令 | 内部 SK / 稀疏块大小检查 |
| --- | --- | --- | --- |
| SM103，稠密，默认 | 128×128 | 2 / 开 | 512。先补 3 个 N 块，CTA 对再补到偶数块。 |
| SM103，稠密，`FA_DISABLE_2CTA=1` | 128×128 | 1 / 关 | 384。 |
| SM103，给定稀疏 (Q,KV) | 128×128 | 1 / 关 | 384。Q subtile factor=2，只接受 (256,128)。给 (160,128) 会在主 backward kernel 前抛 ValueError。 |
| SM90，稀疏 (160,128) | 80×128 | 1 / 关 | 384。这里由 sparse Q 算出因子 160/80=2，可通过同一大小检查。 |

SK=256 时两种 SM103 稠密选择都只需两个 N 块。固定长度 GQA 若每个 KV head 对应多个 Q heads，每个 dK/dV FP32 暂存的形状为 `[B,Hkv,内部SK×128]`。例如 B=1、Hkv=2、SK=257，四字节 FP32 的两个缓冲各需 524,288 B（双 CTA）或 393,216 B（单 CTA）。逻辑梯度仍对应 257 个 token。变长 K 的 packed 缓冲另按 total_k 与 cluster tile 计，Dqk=Dv=256 有专门实现。

稀疏块通过大小检查后，还需 backward 的 Q 方向 count/index。deterministic 另需 `dq_write_order` 与 `spt`，有 `full_block_cnt` 时还要 `dq_write_order_full`。确定性本身不选择双 CTA。预处理可在稀疏检查前启动。架构选择由设备或缓存的 `FLASH_ATTENTION_ARCH` 控制，`CUTE_DSL_ARCH` 设置编译目标。导入前设置的 `FA_DISABLE_2CTA=1` 会影响上述后向；CUDA 12 自动禁用 2CTA 的额外条件只在 forward 的开关查询中生效。这里检查了宿主选择与缓冲尺寸，实际梯度正确性还要在匹配目标上对照。[反向路径与工作区](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1348-L1689) · [稀疏归一化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L585-L628) · [2CTA 开关](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L67-L99)

<a id="sm90-backward-grad-dtype"></a>

## GQA backward 为什么 dK/dV 要用 FP32 暂存

同一 SM90 CuTe DSL 实现检查 Q/K/V/dO 都为相同 FP16 或 BF16；LSE、dPsum 与 dQaccum 为 FP32。每 KV head 只有一个 Q head 时，dK/dV 的类型须等于 Q；共享 KV 的多个 Q heads 共同贡献梯度时，传入的 dKaccum、dVaccum 须为 FP32。相同 shape 的 BF16 缓冲不能代替后者。检查最后还核 Q 与实例构造时的 dtype 一致。

<a id="detail-8"></a>

## CuTe Python 从普通宿主函数到 kernel 的边界在哪

Python 通过 `@cute.jit` 宿主包装构建 `@cute.kernel` 的 launch，并指定 grid/block/shared/stream；设备侧可内联合适的 `@cute.jit` helper，但该旧接口不能从普通 Python 或另一设备 kernel 直接把 `@cute.kernel` 当常规函数调用。CuTe 的 layout、tensor、tiled copy 与 MMA 对应底层内存映射与指令，4.0 的 Python 介绍并未证明在所有形状下都与 C++ 同速。该版环境要求 Linux x86_64、Python 3.10–3.13、`driver ≥ 575.51.03`、`CUDA Toolkit ≥ 12.9`；原文所提 CUTLASS 2017 发布、公测与 2025 年夏末 GA 属当时说法，所举 3.5.1+CUDA 12.5u1 的 H100 与 3.8 的 SM100 亦非同卡同版本定量对照。

<a id="detail-9"></a>

## 动态值、Constexpr 和宿主 print 怎样分别处理

前端先做 AST 重写，在宿主 meta 阶段用 proxy/重载构造 IR 并对常量做部分求值，随后经 lowering、优化与 PTX/汇编生成目标代码。`Constexpr` 参数（如 `do_relu` 真假）会生成不同特化体，运行时标量则保持为 IR 值：例如 `b=5` 时，动态路径在宿主看到 `Float32` proxy、设备算 `2+b` 得 `7`，`Constexpr` 路径则在构图期直接折成 `7`。宿主 `print` 仅观察构图阶段，`cute.printf` 才在设备端执行。动态循环/分支要求跨块值类型一致（`break`/`continue`/提前 `return` 视前端版本）；`prefetch_stages` 只是循环属性，不等同于已实现重叠。

<a id="detail-10"></a>

## 视图、寄存器 Tensor 与 TensorSSA 哪个操作会写数据

`make_layout((4,4))` 默认生成紧凑左序布局，`make_tensor(ptr, layout)` 与 `local_tile`/`partition` 只建视图不搬数据；`make_rmem_tensor` 分配线程私有槽，`identity tensor` 仅提供坐标，`load` 返回 SSA 值，`full_like` 或算术运算产生新值，真正写回须显式调用 `store`。`composition` 先算内映射再算外映射。共享内存 struct 可对同一成员按 `data_ptr`/`get_tensor` 取指针或带 swizzle 布局（例中 `Float32` 的 `dataA` 按 1024 B 对齐，`Int64` 的 `mbarA` 长度随 stage 数变化）。

<a id="detail-11"></a>

## 如何给调优结果选键

编译键绑定 dtype、tile、cluster、2CTA 与 TMA-store 选择；问题 `(M,N,K)` 的最优配置须另行记录，并绑定布局、目标架构、编译器与运行环境。旧教程采用 5–10 次暖机、100–1000 次测量、CUDA events 与锁频，属该实验配置；要解释 min 或均值须同时保留原计时窗、样本与离群策略。

<a id="native-method-reduce"></a>

## 行归约何时选择 warp、block 或 cluster

满 warp 且满足类型/运算条件，Int32 的 add/max/min 可走 redux，SM100 family 的合格 Float32 max/min 另有路径，其余用 warp_reduction。block 的 lane 0 汇总各 warp，cluster 还依赖 mbarrier/phase 与远端值。row_reduce 和在线 softmax 只在给出 reduction_buffer 且多 warp/cluster 时走跨组，online 路径在更大公共 maximum 下重标各自分母；可选返回 exp_x。

<a id="predicates"></a>

## 具名实现的准入与分支

| 具名接口或字段 | 判断 | 谓词 | 结果 |
| --- | --- | --- | --- |
| `chunk_delta_rule_pre_scan` | 入口要求 | `cu_seqlens_split is not None` | `该分支的条件必须成立` |

## 相关条目

[DSL 的 GDN 与 QSA 状态和稀疏地址](E70009-recurrent-and-sparse-operators.md) · [BF16/FP16 与逐 token/head FP8 FMHA 的可见输出](../cuda-cpp/E50002-fmha-normalization-and-outputs.md) · [Blackwell FMHA 的 context、decode 与反向路径](../cute-cpp/E60018-blackwell-fmha-forward-and-backward.md)
