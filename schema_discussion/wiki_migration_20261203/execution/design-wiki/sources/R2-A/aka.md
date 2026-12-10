# AKA 原件选段与设计事实

版本 `atrex-kernel-agent@bf5557ac04f6ff9988901d511cf25e1cbe61a1bc`。以下代码块各自保留所列行的原字节和缩进，分开的块表示不连续的截取。项目署名 **Atrex Kernel Agent, Copyright 2026 Alibaba Group**，本岗只做节选，块外的中文说明为本岗撰写。`A01a` 取离散字段，其余引文取自本项目的程序或方法说明。原件无在线取件。按原树 `LICENSE`、`NOTICE:1–4` 保留适用声明。第三方卡片与指南在文末仅作署名事实摘记。[Apache 2.0 许可](LICENSE-AKA.txt) · [全路径与状态](../../R2-A.md)

## A01a

**B300 稠密 FP32 的分析分母。** 用系统数均分的 600 ÷ 8 = 75 TFLOP/s 归算术上界。SM 数和共享内存缺值另看 `facts.compute_units`，后两项在旧页 W02 复核。只截结构化事实字段，原卡引用的第三方规格表另有来源。

`gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json`（25–29）

```json
    "dtype": "fp32",
    "unit": "TFLOPS",
    "unit_kind": "cuda-core",
    "dense": 75,
    "provenance": "architecture-analysis",
```

## A03a

**相同工作量的 Gluon 复制。** 实际元素数见行 129，grid 取向上整除、尾部逐元素掩码。固定源码用 64-lane layout（157），按 `torch.version.hip` 选择 CDNA3 buffer 或通用 load/store（105–111、125–126、160–162）。类型映射按元素宽度，2 B 实际分配 FP16（133–140），与 A03b 的 BF16 分列。各后端的实际编译仍待对应产物。一次预调用及同步在 `do_bench` 前。第 172 行清理的是编译缓存，GPU 数据缓存状态未记录。25/100 是传给库的默认参数，实耗时与统计量须认运行版。逻辑的一读一写按十进制 TB/s 换算。

`src/aka/execution/profiling/common/measure_bandwidth_ceiling.py`（129）

```python
    xnumel = int(total_bytes / element_size)
```

（169–179）

```python
    benchmark_fn = lambda: memcpy_kernel[grid](
        input_tensor, output_tensor, xnumel, xblock, layout, num_warps=num_warps
    )
    _clear_triton_cache()
    time_ms = triton.testing.do_bench(benchmark_fn, warmup=warmup, rep=rep)

    # ── Compute bandwidth ──
    # read + write = 2 × total_bytes
    actual_bytes = 2 * xnumel * element_size
    time_s = time_ms / 1000.0
    bandwidth_tb_s = actual_bytes / time_s / 1e12
```

## A03b

**相同字节请求的 BF16 对照。** PyTorch 的两个缓冲区各有 `floor(num_bytes/2)` 个 BF16 元素。默认预热 20 次，随后 100 次复制共用一对事件，先求每次平均 µs。脚本以请求的单向字节数报十进制 GB/s。奇数请求比实际单向复制多算 1 B。与 A03a 比较须对齐实际工作量、时间统计量、缓存状态与分子。

`src/aka/execution/profiling/common/bench_bandwidth.py`（35–39）

```python
def measure_memcpy_bw(num_bytes, warmup=20, iters=100):
    """Measure torch.copy_ read bandwidth for the specified data size in GB/s"""
    num_elements = num_bytes // 2  # BF16 = 2 bytes
    try:
        src = torch.randn(num_elements, device="cuda", dtype=torch.bfloat16)
```

（45–58）

```python
    for _ in range(warmup):
        dst.copy_(src)
    torch.cuda.synchronize()

    s = torch.cuda.Event(enable_timing=True)
    e = torch.cuda.Event(enable_timing=True)
    s.record()
    for _ in range(iters):
        dst.copy_(src)
    e.record()
    torch.cuda.synchronize()

    elapsed_us = s.elapsed_time(e) / iters * 1000
    read_bw = num_bytes / (elapsed_us * 1e-6) / 1e9
```

## A04a

**NCU 的实际 DRAM 流量。** 固定解析器以进程和 launch ID 聚合（59），读取时长和单位（76–80）。同一 launch 优先取 `dram__bytes.sum`，若缺则要求读写两项俱全。只认非负字节计数（94–113）。最后用 B/ns 得到十进制 GB/s，和 A03 的有效复制带宽分别记。`lts__t_sectors.sum × 32` 是此解析器的 L2 回退逻辑（114–120），计数器定义需对应工具修订。

`src/aka/evaluation/ncu_profile.py`（112–113）

```python
        if "dram_bytes" not in traffic and {"dram_bytes_read", "dram_bytes_write"} <= traffic.keys():
            traffic["dram_bytes"] = traffic["dram_bytes_read"] + traffic["dram_bytes_write"]
```

（121–124）

```python
        if kernel.get("duration_us", 0) > 0:
            traffic["duration_ns"] = kernel["duration_us"] * 1000
            if "dram_bytes" in traffic:
                traffic["achieved_dram_gbps"] = traffic["dram_bytes"] / traffic["duration_ns"]
```

## A10a

**AMD ATT 的采样范围。** rocprofv3 的 ATT 观测受指定 CU、SE/SIMD 掩码、kernel 与 dispatch 迭代范围约束。按文件大小取 stats 的代码在 250–263。三个 PMC 批次（311–330）重新执行采集对象。多批计数需要各自的 dispatch、输入和计数器定义才能联读。脚本注释的 ROCm 7.2 只标当时的解码器经验。

`src/aka/execution/profiling/amd/profile_kernel.sh`（237–240）

```sh
        --att-target-cu 1 \
        --att-shader-engine-mask 0xf \
        --att-simd-select 0xf \
        --att-buffer-size 0x6000000 \
```

## A10b

**PPU 命中率的有效样本。** AKA 的 ACU 2.2 采样说明要求 KSD 与 WS、KVD 与 LSU 的 load/store 活动配同一 replay packet、同一个准确窗口，有正访问才解释命中率（30–34、127–130）。缺 L2 活动分母时，单独一个百分比不能区分空闲与请求命中。原字段如下。

`src/aka/execution/skills/ppu-acu-joint-profile/references/acu_collection.md`（21–27）

```text
ksd__requests_hit_rate.pct
ksd__requests_load_pipe_ws.sum
ksd__requests_store_pipe_ws.sum
kvd__requests_hit_rate.pct
kvd__requests_load_pipe_lsu.sum
kvd__requests_store_pipe_lsu.sum
l2__requests_hit_rate.pct
```

## X03

**PPU 窗口的加权与归属。** 这段 scripts 原码按 packet 和 metric 分组（338–346）并以窗口长度加权。A10c 对 timeline schema 5 的约定是 owner-local 区间 `[a,b)` 可整体平移 `δ∈[0,U]`，`U=kernelDurationNs−window_end_ns`。观测窗 `[s,e)` 可能重叠须 `s<b+U 且 a<e`，必然重叠须 `s<b 且 a+U<e`。两项是否成立可从本脚本 334–335、697–717 复算。ACU 仍量设备整体。

`src/aka/execution/skills/ppu-acu-joint-profile/scripts/merge.py`（352–355）

```python
            "time_weighted_mean": sum(
                row["metric_value"] * row["interval_ns"] for row in stream
            )
            / total_interval_ns,
```

## A11a

**CUDA writer 的时间戳。** 只给被选择且通过记录区检查的 writer 分配 `(owner,sequence)` 槽位（139–172、192–216）。事件记录 %globaltimer 值、payload 和带 SM 的 tag。两个事件的差包括插桩影响。缺未插桩对照及覆盖情况，不能当作整核时长。

`src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/atrex_timeline.cuh`（108–114）

```cpp
__device__ __forceinline__ u64 read_globaltimer_ns() {
  u64 result;
  asm volatile("" ::: "memory");
  asm volatile("mov.u64 %0, %%globaltimer;" : "=l"(result) :: "memory");
  asm volatile("" ::: "memory");
  return result;
}
```

（212–216）

```cpp
    const u32 tag = static_cast<u32>(site) | (static_cast<u32>(kind) << 16U) | (sm << 18U) |
                         (((user_flags & 0x7U) | kCommitted) << 28U);
    TraceRecord* records = reinterpret_cast<TraceRecord*>(
        reinterpret_cast<u8*>(header_) + header_->header_bytes);
    records[slot] = TraceRecord{read_globaltimer_ns(), payload, tag};
```

## A11b

**延迟与并发吞吐的对照。** 方法章节将串行生产者→消费者依赖链与独立链分开。前者观察下一次操作何时能消费结果，后者还受可并行资源和发射率影响。核对同一二进制的实际依赖、循环是否落在计时区且结果可观察（33–34）。无设备周期数。

`plugins/micro-analysis/skills/micro-analysis/SKILL.md`（24）

```text
| Is compute throughput limited by dependencies? | Trace real producer-to-consumer dependencies in the target loop. Compare serial and independent chains, or real consumers and pre-ready inputs, as needed. |
```

## A14a

**集合通信的分子。** 单机 N 卡用最慢 rank 的同步主机端时段，跨迭代取中位（59–61），包括调用和完成同步，可包含 Python 与分配。以完整缓冲区字节数除以秒、再除以 10⁹ 得算法 GB/s。以下是 allreduce 与 allgather/reduce-scatter 的软件折算系数。判断物理链路占用还缺拓扑和同次流量。

`src/aka/execution/skills/atrex-gpu-gateway/reference/collectives.md`（63–64）

```text
`algorithmic_gbps` and `bus_gbps` both use decimal **GB/s**. Algorithmic bandwidth is complete-buffer bytes divided by latency.
The bus correction factor is `2*(N-1)/N` for allreduce and `(N-1)/N` for the other two operations,
```

## X01

**整算子比较的重复层次。** 文档将同一形状内的样本中位与整次比较的重复区分开。使用该聚合约定时，比较两侧分开汇总。下一段 X02 给出对应的统计代码。

`docs/measurement-records.md`（122–125）

```text
Three repetitions apply to full Evaluate and whole ABBA comparisons. Per-shape medians are
aggregated into summaries; ABBA sides are aggregated separately. Correctness-only Evaluate,
Profile, Dev, Check, and Disassemble remain single-operation requests. An incomplete or
rejected repetition cannot become a successful median.
```

## X02

**整算子各 shape 的历史时延统计。** `summarize` 从每个 shape 的端到端毫秒样本取有限正值。该 shape 无 error 时中位数乘 1000 得 µs。X01（114–128）说明重复的 ABBA 两侧分别聚合。这只解释相符格式下的既有报告，不能拿来重算其他协议的配对/顺序平衡比值，也没有隔离芯片基本操作。

`src/aka/evaluation/native_abba.py`（247–253）

```python
    for sid in shapes:
        measured = performance.get(sid) or {}
        values = [sample["end_to_end_time_ms"] for sample in measured.get("samples", [])
                  if isinstance(sample, dict) and type(sample.get("end_to_end_time_ms")) in (int, float)
                  and math.isfinite(sample["end_to_end_time_ms"]) and sample["end_to_end_time_ms"] > 0]
        if values and not measured.get("error"):
            latencies[sid] = statistics.median(values) * 1000
```

## A05a

**AMD FlyDSL 0.3.4。** AKA 指南 13–17、142–154、251–258、537–558 固定 ROCm/FlyDSL 的 `6bb37ba4e23c3a2729e3af244251b55fc5938237` 与 CPython 3.12/Linux x86_64 wheel（SHA-256 `280d9fb8830c0ccfb65e1cad3a6bb57f8b9c8a74b5352dafeebd3b4041425ed1`）。按该指南的 wheel 核对，改变 layout 的元素解释须给 `recast_layout` 旧、新位宽。tiled copy 先组合 atom、线程布局和每线程值布局，再按 tid 取 slice 划分源和目的。共享分配默认静态，每个 leaf 各有 LDS global。动态分配可由 launcher 推断字节数。具体访存宽度、跨线程可见性和 LDS 驻留需要对应构建。适用范围是这版指南所核的接口，gfx942/MI308X 只是其中一个目标例。源码定位见固定 FlyDSL 的 `docs/language/storage_and_allocator.md` 与指南 S8。AKA gitlink `5cb28f6c9056389d6d32d98541618f5fd515d836` 是另一修订。归属分别为 AKA 指南、ROCm/FlyDSL 贡献者。第三方示例未节录。

## A07

**RTX PRO 5000，SM120，CUDA C++ 的 NVFP4 decode。** A07a 的 `payload.implementation.snippet` 给出 M=1、N=5120、每 tile 32 列时 160 个输出 CTA，K 分 4 份成为 640 个。A07b 的 `payload.observed` 对同 tile 宽的 N=17408 给出 544→2176 个 CTA。为较少的输出块制造并行度要付出 partial 工作区和归并流量，长 N 的原网格已有更多并行度。数字可用整除复查，属于原案网格算术。固定树不含记录指向的 `reference-kernels/.../nvfp4_splitk_gemv/`，没有相同 shape 的时间原行。归属为 AKA 两张迁移卡所标 SM120 NVFP4 案例。只摘事实，性能暂缓。

## A08

**MI308X 与 MI355X 的负例有不同代价。** A08a 的 `payload.attempted/observed/root_cause` 报告，gfx942 的 attention backward 分两遍算 dV/dK 可减小每遍的活跃累加器数，却要重算分数矩阵与 softmax。只采这项重算代价。46.6% 来自该卡的整算子摘要，未配原始样本与同次资源报告。A08b 的 `payload.attempted/implementation.snippet/root_cause` 记录 gfx950 的 Chunk-GDN 将四段 LDS 合成一个大 memref、用动态偏移取段时得到错误结果，替代写法为各段各建视图。地址溢出、别名重排和对齐只是作者列的可能原因。未见当次 FlyDSL 版本及生成 IR，也不能用 A05a 的 wheel 为旧失败补版本。归属为 AKA 迁移卡引用的两个 AMD FlyDSL 案例，各自的旧页路径见 `evidence.raw.page_path`。无第三方原文、代码或日志。
