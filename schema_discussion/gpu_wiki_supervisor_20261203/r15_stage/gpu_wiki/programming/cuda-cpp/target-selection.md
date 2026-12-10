# CUTLASS · 怎样定位 SM80 和 SM90 的编译断言

<a id="libraries"></a>

先在构建报错里找到被实例化的模板，再看触发断言的实际类型和坐标。下面两条来自 NVIDIA CUTLASS 固定提交 `f3fde58372d33e9a5650ba7b80fc48b3b49d40c8`。它们回答两种不同的改动：调整一个 SM80 threadblock 的 warp tile，或改 SM90 共享内存流水线的 stage 数。两条都属于源码的静态约束，B300 的例 89 使用另外的 collective。[B300 的例 89](../cute-cpp/b300-blockscaled-gemm-layout.md#example-89)

CCCL 的 `invoke_r.pass.cpp:71` 也有 `static_assert`，检查需要一个 int 参数的可调用对象在省略实参时被类型系统拒绝。该对象虽标有 `__host__ __device__`，这一项只检验通用 C++ 调用规则，没有独立的 GPU 架构或 kernel 条件；因此在来源清单列为排除。[固定 CCCL 测试第 54–71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/func.invoke/invoke_r.pass.cpp#L54-L71)

[按真实特化定位库的少见编译错误](sm-specific-library-preconditions.md)。

[从 Hopper 切换 Blackwell 时怎样转换 scale](attention-and-gemm-dispatch.md#format) · [FlashMLA 的 656 B 量化 cache](attention-and-gemm-dispatch.md#kv-cache)。

[用原 GB300/GB200/H20 的配对窗口区分 wrapper、状态布局与变长代价](attention-measurement-windows.md)。

**SM103 例子。** 在固定 CUTLASS `e8ecfad7` 的 array mainloop，CTA 的 N tile 可取 128、192 或 256。即使 N 维合法，A/B 的 scale 元素类型仍须一致；运行时选型标志也要同时打开或同时关闭。比如 N=192 可以继续核后两项，N=160 会先被这条 tile 谓词拒绝。相同输入概念的非 array collective 有独立源码。 [CTA 与 scale 特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L137-L180)

[从 Hopper 切换 Blackwell 时怎样转换 scale](attention-and-gemm-dispatch.md#format) · [FlashMLA 的 656 B 量化 cache](attention-and-gemm-dispatch.md#kv-cache)。

<a id="sm80-fp64-warp-count"></a>

## SM80 双精度 GEMM 怎样选 threadblock 和 warp tile

这条 `DefaultMmaCore` 特化的 A、B 均为 row-major 的 double，累加器为 double，操作类为 `OpClassTensorOp`。模板用 threadblock tile 的 M、N、K 分别除以 warp tile 的 M、N、K 得到 `WarpCount`，显式要求 M 与 N 各自整除，随后检查 `WarpCount::kCount > 1`。例如三个商都是 1 时，只有一个 warp，这一特化在编译时会拒绝；若三个商为 (2,1,1)，乘积 2 满足这一条。用 nvcc 13.1.115、sm_80 静态实例化上述固定头，warp tile (32,32,16)、指令 (8,8,4)、三级主循环：CTA tile (64,32,16) 编译通过，改为 (32,32,16) 在第 480 行触发“两 warp”断言。其他 tile 及操作数约束仍按所选实例检查。这个“至少两个 warp”只回答这里的 SM80 模板能否实例化。实机吞吐还须匹配具体 kernel 的测试。[具体特化与断言，第 453–481 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L453-L481)

<a id="sm90-ss-pipe"></a>

## SM90 array TMA/GMMA 的 A、B 可以有不同数量的 stage 吗

这个 `MainloopSm90ArrayTmaGmmaWarpSpecialized` 的 SS consumer 从共享内存取 A 和 B。原共享视图 `sA`、`sB` 的第 2 轴（从 0 起）是 PIPE，分区后的 `tCsA`、`tCsB` 把 PIPE 放在第 3 轴。第 516 行要求两个分区视图的 PIPE 长度相等，第 517–518 行分别要求原共享视图的 stage 数等于 `DispatchPolicy::Stages`。例如将 A 改为 3 个 stage、B 保留 2 个，分区视图也保留这个差异时，PIPE 等长断言会拒绝。若 A/B 都改 3 而 policy 仍为 2，需继续检查后两条断言。consumer 等就绪 barrier 后，用同一个 `read_stage` 索引两侧 fragment 并启动 GMMA，这说明为什么这里必须检查两路 stage 的对应关系。可按此修模板形状；改变深度后的速度需要在该 SM90 实现另测。[特化与 dispatch policy](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L73-L88) · [共享视图、分区与三项 PIPE 断言](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L482-L518) · [两侧共用的 read_stage](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L532-L548)

[按编程问题回目录](../../README.md#by-problem)

<a id="target-evidence"></a>

## 目标名来自注释、编译还是实际设备

分开记录源中的 target 拼写、展开的 nvcc gencode、PTX .target、实际 cubin 和设备自报 CC。文档列名和注释仅用于查找。例 89 的显式 compute_103a,code=sm_103a 可避开同时生成 generic 分支的路径。成功链接后仍须检查选定 kernel 是否到达 launch 和输出核对。

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
|

<a id="compiled-architecture-flags"></a>

### 为什么看到 SUPPORTED，当前 kernel 仍会被目标拒绝

固定 CUTLASS e8ecfad7 与 nvcc 13.1.115 下，将下列宏转成一个 u32 位集，仅编译 device 常量到 PTX，再直接读取 PTX 的 .target 和初值。这样取得的是 device pass 的实际预处理分支。相同编译器能定义 SUPPORTED，仍不等于当前目标定义 ENABLED、A 或 F。其中 Ultra atom 的源码开关和最终 ptxas 按完整指令做的检查也不是同一个判断。

| PTX target | 工具支持 SM103 | SM103 通用门限 | SM103A | SM103F | Ultra atom 可见 | TMEM stat 可见 | float2 宏 |
|---|---|---|---|---|---|---|---|
| `sm_80` | 是 | 否 | 否 | 否 | 否 | 否 | 否 |
| `sm_90a` | 是 | 否 | 否 | 否 | 否 | 否 | 否 |
| `sm_100a` | 是 | 否 | 否 | 否 | 是 | 否 | 是 |
| `sm_100f` | 是 | 否 | 否 | 否 | 是 | 否 | 是 |
| `sm_103` | 是 | 是 | 否 | 否 | 是 | 否 | 否 |
| `sm_103f` | 是 | 是 | 否 | 是 | 是 | 是 | 是 |
| `sm_103a` | 是 | 是 | 是 | 是 | 是 | 是 | 是 |

这版 config.h 的 SM103 工具版本门禁是非 Clang CUDA 且 nvcc ≥12.9；设备目标数值检查 __CUDA_ARCH__==1030 后才在相应条件下定义更专门的宏。README 的项目支持表另标 B300 使用 CUTLASS 3 的最低 Toolkit 为 13.0。前者回答源码中这道编译器门，后者是项目级环境要求；不要据一项代替另一项。[CUTLASS 的三层条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/config.h#L175-L196) · [三个 CuTe 功能开关](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/config.hpp#L190-L216) · [项目支持表中的 B300](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/README.md#L166-L173) · [完整例 89 的三目标控制](../ptx/b300-blockscaled-mma.md#build-target)。

<a id="source-nv-cut420-p22"></a>2025-09-18 发布的 CUTLASS v4.2.0 宣布 B300 SM103 kernels；列 example 89/90 与 sm103 单测。cpp:503–520 将示例运行条件写为 CUDA≥12.9、实机 CC exactly 10.3，另受 CUTLASS_ARCH_MMA_SM103_SUPPORTED 编译门控。 目标支持证明与实际 case 0 正确性证书各自独立。此 release 不证明跑过该 case。 | [固定原来源](https://github.com/NVIDIA/cutlass/releases/tag/v4.2.0) |

<a id="flashinfer-dispatch"></a>

## FlashInfer 同一 CC 为何选到不同后端

固定 0cb2bc9b 的 C++ CUTLASS mm_fp4 在 CC10.3 有专用 JIT，M128、N128/192/256、K768 和两种输出组成六个候选。wrapper 从 packed B 恢复逻辑 K，K/N 需整除 32，检查 scale、输出形状与 FP16/BF16。CuTe DSL 分支把 Sm103Kernel 设为 None，其专用 tactic 不生效。同一版的文档支持表只能给可选后端。

[返回 GPU Wiki 目录](../../README.md#by-problem)

[从源码区分同一 CC 的 C++ JIT 和被关闭的 DSL 分支](attention-and-gemm-dispatch.md#runtime) · [按 routine 查候选后端](attention-and-gemm-dispatch.md#support)。

[从源码区分同一 CC 的 C++ JIT 和被关闭的 DSL 分支](attention-and-gemm-dispatch.md#runtime) · [按 routine 查候选后端](attention-and-gemm-dispatch.md#support)。
