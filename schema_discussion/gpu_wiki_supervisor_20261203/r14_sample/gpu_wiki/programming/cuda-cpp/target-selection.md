# CUTLASS · 怎样定位 SM80 和 SM90 的编译断言

<a id="libraries"></a>

先在构建报错里找到被实例化的模板，再看触发断言的实际类型和坐标。下面两条来自 NVIDIA CUTLASS 固定提交 `f3fde58372d33e9a5650ba7b80fc48b3b49d40c8`。它们回答两种不同的改动：调整一个 SM80 threadblock 的 warp tile，或改 SM90 共享内存流水线的 stage 数。两条都属于源码的静态约束，B300 的例 89 使用另外的 collective。[B300 的例 89](../cute-cpp/b300-blockscaled-gemm-layout.md#example-89)

CCCL 的 `invoke_r.pass.cpp:71` 也有 `static_assert`，检查需要一个 int 参数的可调用对象在省略实参时被类型系统拒绝。该对象虽标有 `__host__ __device__`，这一项只检验通用 C++ 调用规则，没有独立的 GPU 架构或 kernel 条件；因此在来源清单列为排除。[固定 CCCL 测试第 54–71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/function.objects/func.invoke/invoke_r.pass.cpp#L54-L71)

<a id="sm80-fp64-warp-count"></a>

## SM80 双精度 GEMM 怎样选 threadblock 和 warp tile

这条 `DefaultMmaCore` 特化的 A、B 均为 row-major 的 double，累加器为 double，操作类为 `OpClassTensorOp`。模板用 threadblock tile 的 M、N、K 分别除以 warp tile 的 M、N、K 得到 `WarpCount`，显式要求 M 与 N 各自整除，随后检查 `WarpCount::kCount > 1`。例如三个商都是 1 时，只有一个 warp，这一特化在编译时会拒绝；若三个商为 (2,1,1)，乘积 2 满足这一条。用 nvcc 13.1.115、sm_80 静态实例化上述固定头，warp tile (32,32,16)、指令 (8,8,4)、三级主循环：CTA tile (64,32,16) 编译通过，改为 (32,32,16) 在第 480 行触发“两 warp”断言。其他 tile 及操作数约束仍按所选实例检查。这个“至少两个 warp”只回答这里的 SM80 模板能否实例化。实机吞吐还须匹配具体 kernel 的测试。[具体特化与断言，第 453–481 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L453-L481)

<a id="sm90-ss-pipe"></a>

## SM90 array TMA/GMMA 的 A、B 可以有不同数量的 stage 吗

这个 `MainloopSm90ArrayTmaGmmaWarpSpecialized` 的 SS consumer 从共享内存取 A 和 B。原共享视图 `sA`、`sB` 的第 2 轴（从 0 起）是 PIPE，分区后的 `tCsA`、`tCsB` 把 PIPE 放在第 3 轴。第 516 行要求两个分区视图的 PIPE 长度相等，第 517–518 行分别要求原共享视图的 stage 数等于 `DispatchPolicy::Stages`。例如将 A 改为 3 个 stage、B 保留 2 个，分区视图也保留这个差异时，PIPE 等长断言会拒绝。若 A/B 都改 3 而 policy 仍为 2，需继续检查后两条断言。consumer 等就绪 barrier 后，用同一个 `read_stage` 索引两侧 fragment 并启动 GMMA，这说明为什么这里必须检查两路 stage 的对应关系。可按此修模板形状；改变深度后的速度需要在该 SM90 实现另测。[特化与 dispatch policy](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L73-L88) · [共享视图、分区与三项 PIPE 断言](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L482-L518) · [两侧共用的 read_stage](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L532-L548)

[按编程问题回目录](../../README.md#by-problem)
