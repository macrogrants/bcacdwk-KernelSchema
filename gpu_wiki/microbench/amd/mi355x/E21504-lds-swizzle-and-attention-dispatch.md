# E21504 MI355X 的 LDS swizzle 与 attention 采集

MI355X 的 16×128 tile 将 pair=(row>>1)&7，perm=pair XOR (((pair>>1) XOR (pair>>2))&1)，列坐标异或 perm<<4。row=2、col=48 映至 32，再异或同一 mask 得 48。判断冲突还需同一 wave 的地址与指令宽度。

**如何还原行相关 XOR 并用同形状 D256 作性能对照？**

<a id="lds-xor"></a>

## 每一行怎样用 XOR 重排列号？

对同一 row，pair=(row>>1)&7、perm=pair XOR (((pair>>1) XOR (pair>>2))&1)，mask=perm<<4。 设 row=2，则 mask=16，col=48 映射为 32，对该 row 再异或一次 16 即恢复 48。 这给出 16×128 tile 的列置换。把换址后的每个 lane 的字节地址放进[ds_read_b128 的四个服务相](#ds-read-b128-phases)，才能判断本次 16 B 读是否在相内争用 bank。

<a id="ds-read-b128-phases"></a>

### CDNA4 的 ds_read_b128 在哪些 lane 之间检查 bank 冲突？

MI355X（gfx950）的 wave 有 64 个 lane，LDS 有 64 个 bank，每 bank 宽 4 B。对这条读指令，16 B 对齐的地址 a 触及四个连续 bank，起点为 (a/4) mod 64。每次 `ds_read_b128` 把 wave 分成四个 16-lane 服务相，分别考察同一相内落到同 bank 的不同 word。按 lane ID，四相分别为：

| 服务相 | 本相的 lane（区间均含两端） |
| --- | --- |
| 1 | 0–3，12–15，20–23，24–27 |
| 2 | 32–35，44–47，52–55，56–59 |
| 3 | 4–7，8–11，16–19，28–31 |
| 4 | 36–39，40–43，48–51，60–63 |

作为对照，让一个相内的 16 个 lane 按本相次序 i=0…15 各读地址 16i 起的 16 B，恰好覆盖 64 个 bank 各一次。若换一组地址，例如 lane 0 从字节 0 读 16 B，lane 12 从字节 256 读 16 B。两者请求不同的四个 word，但 bank 都是 0…3，且都在第 1 相，会产生同相冲突。如果把第二个地址交给 lane 4，它在第 3 相，这两个请求之间就没有同相冲突；其余 lane 的地址仍需逐一检查。MI300X/gfx942 的 32-bank、8-lane 分组有另一张映射。这里只对已给地址与一条指令判定，没有这次运行的冲突计数或冲突率。[MI355X 上的 4 B bank 和索引](../../../hardware/amd/E10020-mi355x-hardware-specifications.md#on-chip-memory) · [MI300X 的独立指令分组](../../../hardware/amd/E10018-mi300x-hardware-specifications.md#lds-bank-groups)

<a id="fp8-gemm-stages"></a>

### 4096³ 的 FP8 GEMM 在加入 LDS swizzle 后实际更快吗？

《CDNA4 FP8 GEMM Kernel Optimization in Practice》为 MI355X/gfx950、ROCm 7.1.0 记录了 E4M3FN 输入、FP32 累加的下列整核均值。4096³ 下仅从 direct Global→LDS 运行到随后加 swizzle 的版本，原表由 0.271 ms 变为 0.276 ms，约长 1.85%；再启用双缓冲降至 0.118 ms。整核还有加载、MFMA 和同步开销，无法从这次时间差反推出某条指令的 bank-conflict 数。

| M=N=K | 版本 | 作者平均 ms | 原报 TFLOP/s |
| ---: | --- | ---: | ---: |
| 4096 | 朴素核 | 119.60 | 1.15 |
| 4096 | LDS 分块 | 28.64 | 4.80 |
| 4096 | Matrix Core 基线 | 4.57 | 30.05 |
| 4096 | 向量化加载 | 0.408 | 336.88 |
| 4096 | 直接 Global→LDS | 0.271 | 506.70 |
| 4096 | 加 LDS swizzle | 0.276 | 497.43 |
| 4096 | 加双缓冲 | 0.118 | 1,166.41 |
| 4096 | 多 wave，128×128，512 线程 | 0.075 | 1,828.74 |
| 4096 | 多 wave，256×256，512 线程 | 0.060 | 2,288.16 |
| 4096 | 8-wave 交替缓冲 | 0.051 | 2,680.33 |
| 4096 | hipBLASLt 对照 | 0.050 | 2,750.42 |
| 8192 | 8-wave 交替缓冲 | 0.343 | 3,204.15 |
| 8192 | hipBLASLt 对照 | 0.351 | 3,130.21 |

按同一尺寸两条吞吐算，8-wave 的 4096³ 为 hipBLASLt 的约 97.45%，8192³ 为约 102.36%。对单个时间格用 2MNK 复算，例如 8192³、0.343 ms 得约 3,205.57 TFLOP/s，源表的毫秒只显示三位小数。运行的逐次时间、实钟以及按指令的 LDS 计数未随这张原表公布。

<a id="gqa-dispatch"></a>

## CDNA4 的 GQA D256 报告使用了哪种硬件和参考？

作者章首页标明 MI355X/gfx950、256 CU、8 XCD、160 KB LDS/CU、8 TB/s HBM、2.5 PFLOP/s dense BF16 Matrix，并以 aiter CK 的 `flash_attn_varlen_func`（`BlockFmhaPipelineQRKSVS`）为基线。这些参数出自这份 2026-04-28 的环境描述，未附独立计数器样本，也未注明生成该报告的工具版本。

<a id="dispatch-selection"></a>

## 选择同一次 dispatch 与采集工具

在 MI355X/gfx950 上将 D256 基线和修改版分别装入相同的 GQA 测试程序，固定 batch、序列长、Q/KV 头数、精度、mask 和随机种子。以下命令中的 `gqa_bench` 指读者自己的可执行文件，可在其后追加相应输入参数。

```sh
rocprofv3 --kernel-trace --output-format csv -d trace-mi355x -- ./gqa_bench
```

从 kernel trace 取目标 GPU/队列上同一输入的 dispatch，按 kernel 名、顺序、grid 和 workgroup 大小配对。先排除编译、拷贝和 warmup，再用同一组迭代的起止时间统计 P50。

<a id="roofline"></a>

## 算术强度与 CU 利用率

用算法有效 FLOP / 最低读写字节得到算术强度。按本案例的 dense BF16 Matrix 2.5 PFLOP/s、HBM 8 TB/s，折点约 312.5 FLOP/B。这个预算只适用于同一组精度和峰值假设。有 mask、变长或重读 KV 时，记清采用的有效长度、重复流量及计时范围，再与可比的实测时间对照。

<a id="instruction-trace"></a>

## 按 dispatch 和 ISA 分摊采样

可先在 CPU 上把 16 行、每行 128 列全部代入同一个 mask，检查物理列是否形成一一映射、再异或是否恢复逻辑列。

```sh
python3 - <<'PYTHON'
for row in range(16):
    pair = (row >> 1) & 7
    mask = (pair ^ (((pair >> 1) ^ (pair >> 2)) & 1)) << 4
    physical = [col ^ mask for col in range(128)]
    assert sorted(physical) == list(range(128))
    assert [col ^ mask for col in physical] == list(range(128))
print("16 rows, 2048 coordinates verified")
PYTHON
```

若要判断 bank 冲突，还要取同一条 LDS 指令在一个 wave 内的活动 lane、每 lane 的字节地址和访问宽度，按该指令的硬件服务粒度和 gfx950 的 bank 组织分析。重排可逆仅验证没有重叠或漏列。

<a id="validation"></a>

## 固定形状的正确性与计时检查

对 D256 实验只改变列 swizzle，令生产和消费都采用同一映射。先比 CK 参考与输出，覆盖不同 row、tile 第一列和最后一列；再用相同输入复测两次 dispatch 序列。把额外地址计算、每块 LDS、VGPR、workgroup 数和 kernel P50 分项记录，才能区分地址变换成本、驻留变化与访存收益。

<a id="historical-comparisons"></a>

## 同次基线、版本和计时分母

下列历史标题包含独立数字、分母或易误读结论。请保留作者的版本标签和单位，并结合同节的测试输入、正确性与对照方法解读。

以下为标明 MI355X/gfx950 的作者配置或优化阈值。引用时须保留对应工作负载与比较器；Triton/FlyDSL/Gluon 仅代表各自前端边界，百分比不作卡规格。

| 实现与限制 |
| --- |
| When utilization reaches 90% or no further optimization is possible |
| 5. K DMA placement affects performance by 7-11% |
| Core Technique 1: LLVM O=3 Monkey-Patch (42% Speedup) |
| Core Technique 3: 4-LDS Double Buffering + Barrier 3 Removal (30% Speedup) |
| Final Results: 10-15% faster than aiter CK |
| 1. K DMA after GEMM1 (+7-11%) |
| 2. V Double-Buffering (+1%) |
| 3. Tile-Grouped Block Ordering for L3 KV Reuse (+3-5%) |
| PMC Counters (shape 0, 22.7ms) |
| ⭐ Narrow Tile ds_write_b16 Fix (Measured +6-13%) |

<a id="hca-compression-decode"></a>

## MI355X 的 HCA decode 在 plan capacity=512 时怎样选择归约宽度？

AITER 的 V4-Pro HCA Main 记录固定 D=512、压缩比 128、关闭 overlap。batch=512、MTP≤3 时，预分配的计划行数为 `512×ceil((1+MTP)/128)=512`。GPU grid 按该容量启动，哨兵行进入后自行退出，因此同一捕获图实际压缩的行数可变。对应分段 385–768 选择 `slice_size=256`、K 方向 4 个 wave。作者在 MI355X 注释中对比 4 与 8 个 wave，耗时分别为 30.4 与 34.9 µs（每层相差 4.5 µs）：以 8-wave 为分母约减少 12.9%，速度比约 1.15×。原注仅给这一组对比，未附时钟、重复次数或计时轨迹，其余分段的不同配置亦无实测数据。

## 相关实验与规格

[MI355X 的硬件规格与适用条件](../../../hardware/amd/E10020-mi355x-hardware-specifications.md)
