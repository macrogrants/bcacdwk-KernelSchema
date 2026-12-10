# R1-A · L20D FP32 vector_add 的设备与测量选题

第 2 轮选 L20D 的设备依据和 B300 的单卡计算上界，第 3 轮选 L20D 的拷贝对照与已有任务计时。下列目标库链接按 `KernelSchema@ef24b7f7b793cc5954e1bc14d65620f6ee82119d` 核对。标为 AKA 的路径均相对 `atrex-kernel-agent@bf5557ac04f6ff9988901d511cf25e1cbe61a1bc`。型号文件的七个覆盖面沿用 [DOC 2 的 Wiki.Hardware](../../../../schema_docs/2.contract.hardware_specification.md)。

## 第 2 轮 · `wiki/hardware/L20D.md`

- **设备与环境缓存。** Task 选 Agate 的 NVIDIA L20D、Python/PyTorch 包装和 Triton 算术。2026-11-22 的 SDK 0.14.37 `get_env` 缓存报告 `sm_103`、148 SM、`total_memory_mb=274113`、驱动 580.105.08、Torch 2.9.0+cu130、CUDA 13.0、Triton/Gluon 3.7.1、CuTeDSL 4.6.1、TileLang 0.1.13、nvcc/ptxas 13.1.115。按探测时间引用，Python 版本、SKU 额定容量、分区及特定指令支持在这份记录中留缺。AKA 的 `--platform L20D` 只给逻辑目标。出处为 [Task]、[缓存]的 `retrieved_at`、`data.{source,probed_at,gpu_model,arch,sm_count,total_memory_mb,driver_version,toolchain}` 及 AKA `skills/atrex-aka-light/SKILL.md` § Choose the platform and framework。
- **一次分配能确认什么。** 目标库 2026-10-21 的 QSA Prefill 作业 `dv_17b5efef6a3b` 实见 NVIDIA L20D、能力 10.3、148 个可见 SM，记录了 Torch 2.9.0+cu130、Triton 3.7.1、nvidia-cutlass-dsl 4.6.1。只引用该作业的设备与包版本。它的计时对象是 QSA，次月缓存里的 nvcc/ptxas 版本也不能补入该作业。[复验报告] · [profile.json] 的 `environment.{name,capability,sm_count,versions}`、`contract.timed_boundary` · [summary.json] 的 `op,job_id`

| 覆盖面 | vector_add 要决定什么，可写到哪里为止 |
| --- | --- |
| 计算 | 逐元素执行一次 FP32 加法，无矩阵乘需求。实际采用的机器指令须核对该构建的反汇编，L20D 的额定吞吐须另有型号资料。[Task] · [reference.py] 的 `Model.forward` |
| 存储 | 连续输入 x、y 和新输出 z 各含 `4N` 个逻辑字节。缓存只给可见总量。要按 L2、寄存器或共享内存容量选 tile，尚缺 L20D 分层资源数据。[Task] · [缓存]的 `data.total_memory_mb` |
| 访存 | `N=1025` 时末 tile 仅索引 1024 有效，两路 load 和一路 store 都须用边界掩码。Triton 3.7.1 对指针张量的 false mask 保证相应地址不读／不写。物理事务数、合并与缓存命中需另证。[dispatch] · [语言 JSON] 的 `language_facts,applicability_and_limits` |
| 通信 | 各 CTA 读自己的片段并写互不重叠的输出，无跨 CTA 交换需求。此分工不能判定设备的 cluster 通信能力，采用前需对应架构支持范围。[dispatch] · [tiled.yaml] 的 `DESIGN.Work_schedule` |
| 同步 | 每个输出只依赖本索引的两个输入，任务无需跨 CTA 屏障。若改用协作方案，屏障的支持范围、可见性和完成条件须按 SM103 另证。[Task] · [reference.py] |
| 执行组织 | 合法域为 `1..65536`。重叠区 `513..1024` 明选单 CTA／1024 元素，故 1024 走单 CTA，1025 走 5 个 256 元素 tile。148 SM 说明该次可见规模，得不出同时驻留 CTA 数或最快分支。[Task] · [dispatch] · [profile.json] 的 `environment.sm_count` |
| 数值格式与精度行为 | 输入与和均为有限 FP32，按 PyTorch reference 逐元素核对，`atol=rtol=1e-6`。七例通过只覆盖所测输入。要承诺舍入模式或次正规数的 FTZ 行为，尚缺适用指令语义及构建选项。[Task] · [eval.json] 的 `options` · [语言 JSON] 的 `applicability_and_limits` |

## 第 2 轮 · `wiki/hardware/B300.md`

**入选 B300 自己的峰值口径。** 给单卡稠密 FP32 CUDA Core 运算选理论参照时，表中以 HGX 的 600 TFLOP/s 除以 8 得 75 TFLOP/s。该项是第三方架构分析推算，不能据此预报逐元素加法的耗时。同表的 160 SM 也只按 B300 分析值引用，`shared_memory_kb_per_sm=null`，涉及每 SM 共享内存预算时止于待核。两型号都有 SM103 标识，L20D 的卡级数值仍各自取证。AKA `gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json` 的 `identity`、`facts.peak_compute[dtype=fp32]`（`unit_kind,dense,unit,use_case`）、`facts.compute_units`、`facts.unavailable`、`provenance.sources[].kind`。

## 第 3 轮 · `wiki/microbench/L20D/vector_add.md`

**选两种拷贝测法。** 先对齐每个输入缓冲区的字节数、实际 dtype、缓存条件和计时范围。令 `B` 为请求复制的单向字节数，`t` 为单次拷贝耗时（秒）。两者均预分配输入、输出。以下文件同在 AKA `src/aka/execution/profiling/common/`。

| 固定脚本与字段 | 分子、计时与适用边界 |
| --- | --- |
| `bench_bandwidth.py` 的 `measure_memcpy_bw`、`elapsed_us,read_bw` | BF16 `dst.copy_(src)` 实际既读又写，脚本只计读侧 `B/t/10⁹` GB/s。取偶数 B 才与实际复制的 `B//2` 个元素吻合。默认预热 20 次，CUDA events 包围 100 次复用缓冲区的拷贝，取每次平均 µs。未逐次清设备缓存。 |
| `measure_bandwidth_ceiling.py` 的 `measure_bandwidth_ceiling`、`xnumel,actual_bytes_rw,time_ms,bandwidth_tb_s` | Gluon memcpy 计一读一写，`n=floor(B/元素字节数)`，有效 TB/s 为 `2n × 元素字节数/t/10¹²`。可选 FP32，默认 XBLOCK=2048、4 warps。先发射并同步，再用 `do_bench` 计 kernel。按 Triton 3.7.1，默认 25/100 是预热／测量的毫秒预算，逐样本计时前调用清缓存，返回平均 ms。脚本另清的是磁盘编译缓存。其固定 `BlockedLayout` 使用 `[64]`，L20D 可运行性仍缺对应构建与输出。[Triton 3.7.1 的 do_bench](https://github.com/triton-lang/triton/blob/f797708c0626e5f9840ca5b0a98790e2c7cb09ad/python/triton/testing.py#L127) |

**带宽停止线。** 两脚本入选为方法，所选材料没有同一次 L20D 作业的这两组原始计时。单改 GB/s 与 TB/s 的单位仍差读写分子。FP32 加法的逻辑流量为 `12N` 字节（两读一写），实际 DRAM 流量需计数器。发表同卡拷贝比较还缺带设备／分区、软件版本、工作集、缓存策略、计时样本与统计口径的配对输出。

**已有可引用的同型号任务实测。** 目标库 2026-11-22 的 `vector_add-006` 作业 `ev_3890054f8e2b` 在 L20D 上以 Bench `0.1.0.post20260917160311` 对整次 `Model.forward` 做 eager GPU event 计时，含分配、选路与设备工作。固定长度 1、512、513、1024、1025、4097、65536 均通过。作为第 3 轮的核对点，1024 的中位数／标准差为 0.007040／0.000437 ms（44 样本），1025 为 0.007104／0.000397 ms（46 样本）。作业实报 Python 3.12.3、Torch 2.9.0+cu130、Triton 3.7.1、CUDA runtime 13.0、驱动 580.105.08、未锁频。固定配置 10/100 为毫秒预算。该候选短／长分支为 8／4 warps，手写示例两支均为 4 warps。两长度各运行所选分支，同一输入下的分支胜负、加速比和 memcpy 带宽均无配对证据。[七例输入] · [示例计时说明] · [006 固定执行记录]

006 原始回包在目标工作区的 [.schema_workflow/runs/vector_add-006/v001/implement/attempts/02/response.json](../../../../.schema_workflow/runs/vector_add-006/v001/implement/attempts/02/response.json)，未入 Git，SHA-256 为 `727416d7f7d2892159f8680255b0186f1f030d2c356b73359bf33028b94ca012`。按 `job_id`、`request_digest.atrex_bench_runtime`、`result.{environment,runner_config,passed}` 和 `result.performance.shapes[case_id]` 的 `samples[].end_to_end_time_ms`、`timing_stats.{median_ms,stddev_ms,runs}` 复核。仅引用该候选该次作业。

[Task]: ../../../../schema_workflow/examples/vector_add/task.md
[缓存]: ../../../../schema_workflow/examples/vector_add/environment.json
[dispatch]: ../../../../schema_workflow/examples/vector_add/schema/dispatch.md
[tiled.yaml]: ../../../../schema_workflow/examples/vector_add/schema/tiled.yaml
[reference.py]: ../../../../schema_workflow/examples/vector_add/eval/reference.py
[语言 JSON]: ../../../../schema_workflow/examples/vector_add/triton_3_7_1_language.json
[eval.json]: ../../../../schema_workflow/examples/vector_add/eval/eval.json
[七例输入]: ../../../../schema_workflow/examples/vector_add/eval/shapes.json
[示例计时说明]: ../../../../schema_workflow/examples/vector_add/README.md
[006 固定执行记录]: ../../../../schema_discussion/standalone_modules_20261122/EXECUTION.md#006-同目录恢复真实评测与最终闭环
[复验报告]: ../../../../kernel_wiki/aka-four-problems-20261019/validation-20261021/REPORT.md
[profile.json]: ../../../../kernel_wiki/aka-four-problems-20261019/validation-20261021/results/qsa_prefill/profile.json
[summary.json]: ../../../../kernel_wiki/aka-four-problems-20261019/validation-20261021/results/qsa_prefill/summary.json
