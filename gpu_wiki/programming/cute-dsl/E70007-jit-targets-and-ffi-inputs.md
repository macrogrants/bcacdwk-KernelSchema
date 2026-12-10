# E70007　JIT 目标、静态参数和 FFI 注册

CuTe DSL 编译键要区分目标架构、静态参数、shape/stride/dtype、对齐承诺和 kernel 配置；DLPack 的 tensor 指针与当前 stream 属实际调用寿命。改变静态 head_dim 或 tile 会生成不同 specialization，改变同类型数据值未必需要重编。

适用条件为 CuTe DSL，CuTe DSL 各修订和项目调用；编译缓存条件独立。

<a id="contract"></a>

## 输入和验证

用同一 shape 的转置 view 检验 FFI 是否传递真实 stride，跨 stream 使用时建立生产者与消费者依赖。主机 JIT 能生成模块只证所用编译器接受；加载、launch、正确性和计时各自需检查。

<a id="dispatch"></a>

## 怎样知道 Python 前端产生了 kernel

沿实际 import 和 wrapper 找所选 kernel，再核导入的发行 overlay、目标、编译日志和生成物。FlashInfer 0cb2bc9b 的 C++ JIT 有 CC 10.3 的 FP4 候选，但同版本的 CuTe DSL 后端将专用 Sm103Kernel 设为 None。独立的 NVIDIA CUTLASS DSL 4.4.0 示例在 sm_103a 能生成 cubin，在 103/103f 的同形状描述符则被前端拒绝。[block-scaled DSL 的三个编译目标](E70001-blockscaled-gemm-reference.md#compile-target)

<a id="detail-3"></a>

## DLPack 和裸指针接入各保留什么信息

DLPack 视图携带 dtype、shape、stride 和设备；显式 from_dlpack 可给布局动态性标记，隐式包装发生在调用适配处。裸 data_ptr 还须自行给 dtype、地址空间、布局和正确的 assumed alignment，并维持对象生命周期。旧段称每次约 2–3 μs，未给设备、宿主采样方法和版本，不能作为当前转换开销。教程的张量是 CPU 上的 (30,20,32)，这段仅演示视图转换与末轴单位 stride，不能作为 GPU kernel 已启动的证据。

<a id="slice-canonicalization"></a>

## CuTe 的完整冒号、带步长 slice 和逐层省略号

QuACK `0735c7d4` 导入时给该进程的 CuTe 类安装索引补丁：仅 `start=stop=step=None` 的 slice 会转为 CuTe 的 `None`（保留整模）；`A[::1]` 显式带 `step=1`，会与 `A[1:3]` 一样抛 `ValueError`；普通整数直接转发。含省略号的每个 tuple 层按“该层 rank 减显式项数”补 `None`（填充数可以为 0）。

| shape | Python 下标 | 转发结果 |
| --- | --- | --- |
| (4,5) | `A[:]` | `None` |
| (4,5) | `A[...,1,2]` | `(1,2)` |
| ((4,5),6) | `A[(...,1), ...]` | `((None,1),None)` |
| (4,5) | `A[..., ...]` 或 `A[...,0,1,2]` | ValueError，同层重复或填充数为负 |
| 未提供 shape | `A[...]` | ValueError，展开需要本层 rank |

`_Tensor` 的 getter 与 setter 共用同一转换，setter 再把原值传给旧方法（`TensorSSA` 仅装 getter）：`shape=(2,3,4)` 时，`A[:,1,2]=x` 转发 `((None,1,2),x)`，`A[0,...,2]=y` 转发 `((0,None,2),y)`。补丁要求 CuTe DSL `4.6.0.dev0`；搭配 `4.4.0` 的独立进程可通过上述纯坐标正反例，并用宿主接收器实调装饰后的 setter 得到上述两对参数，但用这套混版构造真实 MLIR 张量会异常退出。随附的自写 Python 例可在无 CuTe/GPU 环境复验输入输出，设备 load/store 与指定前端 JIT 须另行验证。[本地运行说明](../../examples/layout/README.md#slice) · [按操作名检索各条件](E70007-predicates.tsv)

<a id="packed-ffi-and-alignment"></a>

## 同一个 FP4x2 缓冲有多少元素，指针偏移后还能承诺多少对齐

CUTLASS `e8ecfad7` 的 `from_dlpack` 示例将 Torch `float4_e2m1fn_x2` 的存储形状 `(128,128)` 暴露为 CuTe 逻辑形状 `(128,256)`，即 `16,384 B` 容纳 `32,768` 个 FP4。该版另一份 FP4 参考生成器按每逻辑元素 1 B 建工作区：解码时先把 `(MN,K,L)` 挪成 `(L,MN,K)` 再展开，第 `i` 项取字节 `i//2` 的第 `4×(i%2)` 位 nibble，只消耗前 `ceil(numel/2)` 字节（例 `0xA2` 的偶、奇元素依次为 `+1`、`−1`）。[FP4 逻辑次序与 PTX 的两个源](../ptx/E80003-async-bulk-copy-and-address-spaces.md#conversion)

DLPack 1.3 的版本化结构用 flags 的 bit 2 表示 subbyte 被 padded；该位为零时默认 packed。对支持的 ABI major 才读其余字段；major 不同可做的清理是调用存在的 deleter。minor 不同仍须理解该张量实际用到的 dtype、字段和标志。1.2 起 ndim>0 必有 strides，旧版可用 NULL 表示 contiguous。普通 FP16 的 shape=(2,3)、stride=(4,1)、byte_offset=2，坐标 (1,2) 从 data 算起是 `2+2×(1×4+2×1)=14 B`。第一个 2 是字节，stride 项以元素计。ABI 对 padded 的表示不能代替特定前端的输入支持验证。

裸 FP32 指针在 `0x1000` 承诺 16 B 对齐。此版 `p+n` 按 `n×32/8` 移动字节，再取 `gcd(原对齐,移动字节数)` 作新的对齐承诺。因此加 1、2、4 个元素的位置分别为 `0x1004 / 4 B`、`0x1008 / 8 B`、`0x1010 / 16 B`。FP4 半个 byte 的逻辑位置另用对应的打包视图表示。

带 `__dlpack__` 的普通 producer 走哪个流约定要看固定前端。CUTLASS `f3fde583` 直接调用无参 `__dlpack__()`。`b46b16d0` 和 `e8ecfad7` 的默认路径先传 `stream=-1` 请求不做同步，调用抛异常才回退到无参；启用 `enable_tvm_ffi` 则先交给 tvm_ffi。对同一记录关键字的宿主 producer，三个默认入口依次传 `{}`、`{'stream': -1}`、`{'stream': -1}`。若写入与消费位于不同 CUDA stream，应在生产者记录 event，让消费者在使用该缓冲前等待它，并保持底层存储存活。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E70007-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。谓词中的变量沿用所列接口或特化的参数名。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="dlpack-version-matrix"></a>

## 哪些前端在 producer 拒绝流参数时重试？

用记录参数的普通 DLPack producer，对各版本 `_Tensor` 的原构造函数各调用两次。第一次正常接受参数，第二次只要收到关键字就抛出 ValueError、无参则成功。均走默认导入路径，下面列的是观察到的调用顺序。

| CUTLASS commit 前缀 | 接受关键字 | 拒绝关键字 |
| --- | --- | --- |
| f3fde583、b2dd65dc | 直接无参 | 直接无参，调用一次 |
| 147f5673、39b352fa、73c59c05、982748aa、71275920、e8ecfad7、b46b16d0 | 一次 stream=−1 | 先 stream=−1，再无参成功 |

df18f5e4、cc85b64c、e0aaa3c3 三个锁中没有该路径下的构造函数。此试验验证普通 producer 的传参和回退；生产端实际流同步、整套 wheel 的兼容性和 GPU 读写仍取决于运行环境。

## 相关条目

[SM103 指令形式与汇编目标](../ptx/E80002-target-and-assembler-matrix.md) · [张量入口的输入拒绝条件](../cuda-cpp/E50032-tensor-interface-rejection-conditions.md)
