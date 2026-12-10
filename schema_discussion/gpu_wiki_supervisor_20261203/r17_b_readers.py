# Section introductions encode the comparison the reader can perform before consulting a fixed source.
GUIDES={
'predicates':('先把输入代入右列的布尔式。编译期约束要求表达式为真；条件中出现的 mode 序号依照这个特化的张量布局。','例如要求 kM % warpM == 0 时，64/32 通过，65/32 留一个余数。边界 tile 的 load mask 只保护运行时访问。'),
'reject':('Python 入口在相应分支检查 shape、dtype、参数组合或可用后端。表中写“触发”时，表达式为真即执行所列异常。','重现拒绝时保留其余实参，只替换该轴、类型或开关；经过入口后还需检查它实际选中的 kernel。'),
'checks':('先判断断言比较的是值、类型、迭代器还是状态，再按对应的等值或容差条件读结果。static_assert 和 CUTE_STATIC_ASSERT 在编译时检查，EXPECT_EQ/ASSERT_EQUAL 对运行时比较对象求值。','两个异步提交都返回成功仍可能产生不同的 D。验证 D 要在对应 stream 完成后按数学参考逐元素比较，同时单独检查返回状态。'),
'types':('从实际实例沿字段读出类型、布局和静态值。模板参数仍为符号时，从同一实例的输入替换；一旦特化固定值，按它检查访问位宽、分片和共享内存。','例如将访问类型由 8 个 half 改成 4 个 half，载荷由 16 B 变为 8 B。元素布局和每线程访问数都要同时核对。'),
'values':('先选生效的入口和分支，再用这一行的式子换算返回值、容量或索引。涉及元素、字节、tile 和线程的量各按所写操作数计算。','对于正整数 ceil_div(n,T)，n=128 与 n=129、T=128 分别得到 1、2 个 tile；最后一个 tile 只有一个有效坐标。'),
'operations':('先认出操作的真实接收者和作用域，再核对出现非缺省实参、地址空间或控制路径的调用。声明、提交和完成分别使用各自的返回值或事件。','将异步工作从原 stream 换到另一 stream 时，检查 producer 的 event 和 consumer 的 wait，再读取结果。'),
'interfaces':('用实参的类型、顺序、执行策略和返回对象匹配重载。storage、identity、输入与输出迭代器即使都能写成指针，也各占不同的参数槽。','有临时存储查询协议的接口先将 storage 指针置空取得字节数，再按返回大小分配并执行；对只返回结束迭代器的算法，应回查输出区间。'),
'isa':('先按完整助记符辨认方向、操作数类型和作用域。一个 load、store 或 fence 只承诺对应指令的效果；另查依赖操作的完成点。','带 mbarrier::complete_tx::bytes 的搬运按事务字节通知相应 barrier；bulk group 用自己的 commit/wait。'),
'launch':('用这一启动传入的 grid、block、动态 shared 字节和 stream 还原执行配置。每次改分块，重新核对尾部覆盖与所选 kernel 的属性。','每 CTA 负责 128 项时，129 项至少要两个 CTA；最后一块仍需谓词保护 127 个多余位置。'),
'tests':('以固定驱动实际消费的输入和比较器为准。生成测试或允许某项 dtype，只能确定测试的覆盖面。','换 dtype 时分别比较输出转换、溢出和容差；测试被 skip 的目标没有这次运行的输出。'),
'manual':('选与项目修订和接口阶段相符的约束。构建要求用于筛编译器和目标，运行要求还要和实际参数、设备及 stream 对齐。','例如生成器接纳一个目标后，仍要用相同目标生成模块、检查编译状态，并在目标设备核对输出。'),
}
SPECIAL={
'programming/cute-cpp/diagnosing-instantiation-errors.md':'''<a id="read-first-failing-predicate"></a>

## 第一条失败断言指向哪一层

先从第一条触发的断言取出实际特化、操作数和 mode，再对照输入。`CUTE_STATIC_ASSERT(expr)` 检查静态布尔条件；`CUTE_STATIC_ASSERT_V(expr)` 从表达式类型的静态常量取真值。只看模板错误最后一行常会看到上层 `GemmUniversalAdapter`，那里没有失败的尺寸。[固定宏定义 L125–126](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/config.hpp#L125-L126)

| 实际失败条件 | 可控对照与下一步 |
|---|---|
| CTA tile 必须被 warp tile 逐模整除 | 在同一 SM80 FP64 特化，用 64×64 的 CTA 和 32×32 的 warp 得 4 个 warp；改成同大小的两个 tile 只得 1 个，触发多 warp 门槛。[特化及反例](../cuda-cpp/target-selection.md#sm80-fp64-warp-count) |
| A 和 B 的流水级配对 | 固定同一个 SM90 SS consumer，将 A、B 的第 3 个零基 mode 分别设为 3、2 会失败。两侧都设为 3 后，还要核对 producer 的写槽和 consumer 的读槽。[PIPE 与回收](partition-and-stage-checks.md#pipe) |
| shared、寄存器或 TMEM 的 operand 位置 | 从 RS/SS 与 atom 的 A、B 来源核 iterator；同一标量 dtype 不能把 shared 描述符当作 register fragment。[GMMA 操作数](hopper-mma-operands.md#ss-rs) |
| 元素数、地址跨度与访问对齐 | (2,3):(1,4) 的 size=6、cosize=10。两个 6 元素视图若 stride 不同，用线性大小不足以验证分片。[布局与分区](tile-and-thread-partition.md#layout-view) |

[copy/atom 门禁](atom-compile-conditions.md) · [布局与 iterator](layout-compile-conditions.md) · [collective MMA](mma-collective-compile-conditions.md) · [epilogue](epilogue-compile-conditions.md) · [示例特化](example-compile-conditions.md)''',
'programming/cuda-cpp/launch-and-data-movement.md':'''<a id="cuda-runtime-decisions"></a>

## 用一个设备、一个 stream 验证异步调用

先确定当前 host 线程的设备，再用同一 stream 排序写入和读取。下面的片段接收调用者在该设备创建的 stream 和至少 4 B 的设备内存，将字节填充和完成检查分开。`cudaMemsetAsync` 填 1 后，一个 32 位字的位型是 `0x01010101`。

```cpp
cudaError_t fill_word(int* word, cudaStream_t stream) {
  cudaError_t result = cudaMemsetAsync(word, 1, sizeof(*word), stream);
  if (result != cudaSuccess) return result;
  return cudaStreamSynchronize(stream);
}
```

改用另一个 stream 读取时，在原 stream 记录 event 并让读者 stream 等待。确认执行门禁时按具体问题进入 [grid 与占用](launch-geometry-and-status.md)、[运行时缓冲与返回](runtime-status-and-buffer-calls.md)、[dtype 和模板门禁](sm-specific-library-preconditions.md)、[通信提交及错误清理](communication-build-and-error-paths.md) 或 [库重载与实参](library-call-and-template-inputs.md)。''',
'programming/cuda-cpp/validation-predicates-and-expected-results.md':'''<a id="test-result-vs-setup"></a>

## 这里的“通过”验证了什么

为一次矩阵写回保留四个可分别失败的检查。host 参数谓词说明该形状能否到达构建；静态断言检验实际模板；CUDA 返回值表明提交或等待的状态；最后对同一输入按数学参考比较整个 D。写了一个 ASSERT 或注册了一个 fixture 时，应先看它所消费的是哪一种对象。

| 要区分的输入 | 验证方式 |
|---|---|
| 可选加数 C 缺省、存在但系数为零、与输出 D 别名 | 给 C 初值 1，点积 28，alpha=0.5，并在运算前保存参考输入。历史合同在有加数时写回 15；例 89 缺省 beta=0 时写回 14。[16,512 项全 D 检查](b300-mxfp4-gemm.md#epilogue-oracle) |
| 整数索引与浮点输出 | 索引按整数逐项比较；浮点用 oracle 的 atol/rtol 和参考分母，单列 NaN、Inf、近零及未写尾部。[返回值与容差](return-values-and-oracles.md#relative-equality) |
| 空范围、末端位置或 host/device 双实现 | 分开验证返回的结束迭代器、写入的有效前缀和其后哨兵。移到 GPU 时对齐执行策略和等待点，再读结果。 |''',
}

GUIDES.update({
'fixtures':('按同一行读取 dtype、布局、CTA/warp/MMA tile、调度和实际测试调用。R/C 分别为 row-major/column-major，A、B、C 或 D 后逐项列出。不同的输入组合各有自己的驱动与验证条件。','例如 CTA、warp、MMA 的三层 tile 决定不同的工作单元。换 warp tile 后即使整块输出 shape 不变，也要重验各模整除与 warp 数。'),
'historic':('按原例的操作数重算结果或更新顺序。源片段没有计时器时，只能验证计算关系。','例如把一个依赖累加器分成两个独立累加器会改变依赖链；若要报告时延，另取有实际计时窗的测量。'),
'capture':('先固定 GPU、进程、NVTX 范围、kernel 名和匹配顺序，再用 skip/count 选中目标 action。每次采集保留自己的输入、时钟与 replay 方式。','要抓第二个匹配的 kernel，可先按名称过滤后跳过一次匹配；要抓进程中的第二次 launch，先核过滤器是否改变了计数序列。'),
'history':('原作者表行按同一输入、单位和时间窗取数。采用前先检查设备、版本、操作数及所用分母。','例如同一读写量用 ns 或 µs 作分母相差一千倍；先换成同一时间单位再比较带宽。'),
'metrics':('指标名称还要配 action、单位、rollup 和实际样本。代码请求某个键时，先核它在目标报告内是否可取。','某指标有聚合值但实例列表为空，仍可报告聚合值；逐 PC 归因还需匹配的实例或样本。'),
})
# A specific example goes before a large table. These pages are consulted independently from the parent chapter.
INTRO={
'element-and-output-bindings':('输入、累加、epilogue 运算与最终存储分别选类型。C 和 D 可以有不同角色，C=void 的实例没有单独的源 C。','点积 28 在 FP32 乘 0.5 后得 14；若再加入 C=1 再转 BF16，结果应为 15。','b300-blockscaled-gemm-layout.md#epilogue','例 89 的 C、D 和 beta'),
'fragment-storage-bindings':('先看 atom 的 A/B/C/D 寄存器数组，再看每个寄存器所打包的逻辑元素与 lane 映射。','4 个 32-bit 寄存器是每个参与线程 16 B 的存储槽。算整个 warp 的载荷时再检查 lane 是否广播或重复。','warp-mma-registers.md','各代 atom 的寄存器'),
'operator-selection-bindings':('选 MMA 或集体操作时同时核目标、A/B 格式和来源，以及 dispatch policy 选定的 1SM/2SM schedule。','RS 的 A 从寄存器来，SS 的 A 从 shared 描述符来；只相同的 M×N×K 不能让二者公用 A 的 fragment。','hopper-mma-operands.md#ss-rs','GMMA 的操作数来源'),
'pipeline-and-resource-bindings':('按 producer/consumer 角色分别求 A、B、累加和 epilogue 的存储与在途数。','A 和 B 分别有 3、2 个 stage 而 consumer 用同一个 read_stage 时，第三次访问会失配。共享 stage 轴时须满足对应的静态断言。','partition-and-stage-checks.md#pipe','Hopper 的 PIPE 轴'),
'view-and-access-bindings':('从 logical shape、stride 和 atom 布局推导每线程的访问。分配按所需的地址跨度，尾块检查回到原始逻辑坐标。','shape=(2,3)，stride=(1,4) 的 6 项可访问到偏移 9。只分配 6 个元素不足以容纳该 view。','tile-and-thread-partition.md#layout-view','布局与地址'),
'template-association-bindings':('先辨模板绑定的是类型、静态常量还是表达式结果，再回到消费字段。','以 DispatchPolicy::Stages 建第三个 shared mode 的实例，改 2 为 3 同时改变分片形状与存储；从另一类型读它的 value_type 只是投影。','partition-and-stage-checks.md#pipe','静态 stage 的消费者'),
'library-call-and-template-inputs':('区分类型化入口、host 侧 can_implement 和真正执行 GEMM 的调用。','固定 M=N=128、E2M1/UE8M0 与 VS32 时，普通路径 K=768 通过主机谓词，769 被拒绝。分组路径还要检查主机端是否拿得到各组 shape。','../cute-cpp/b300-blockscaled-gemm-layout.md#host-shape-and-vector','分组 FP4 的主机谓词'),
'native-inputs-and-selected-effects':('同名候选先用实参类型和顺序排除重载，再按它返回给调用者的对象检验。','构造 Shape 只固定了 mode 的顺序。用它请求 kernel、得到成功状态和读回 D 是三个可分别检验的步骤。','target-selection.md#target-evidence','目标与编译证据'),
'device-gemm-input-contracts':('查 device GEMM 用例时，先固定 A/B/C/D 类型、布局和对齐，再逐组读 CTA、warp 与 MMA 的三层 tile。','CTA=128×32×8、warp=32×16×8 的 SIMT 例在 M、N 两轴排 4×2 个 warp tile。保持 CTA 不变，换成 64×16×8 后是 2×2。','../cute-cpp/collective-test-inputs.md','collective 的另一套参数槽'),
'collective-test-inputs':('mainloop 与 epilogue 两套 builder 各自接收 dtype、layout、元素对齐和 schedule；同一个 kernel 的 cluster 与问题形状还需匹配。','C=void、D=half 的实例在 epilogue 用 D 的格式设置输出对齐。两个输入对齐值不能拿来代替输出对齐。','selecting-a-collective.md','两侧 builder 的约束'),
'sm-specific-library-preconditions':('按命中的具体运算检查位宽、布局和允许的 A/B 类型组合。','128-bit 向量操作的输入类型必须占 16 B；给 8 B 类型即使地址碰巧 16 B 对齐，位宽检查仍会失败。','#vector-io','FlashMLA 向量访问'),
'cccl-scope-and-call-arguments':('先认清对象作用域、访问的地址空间和执行策略，再解释原子、队列、内存资源的返回。','同一地址由两个 CTA 更新时，block scope 只覆盖各自 CTA。选作用域后仍需与对端配对内存顺序。','atomic-resources-and-control-fixtures.md#contract-atomic-memory-order','原子顺序与作用域'),
'communication-source-inputs':('NCCL 的 count 按通信类型的元素计；发送和接收还要匹配 peer、communicator、设备和 stream。','8 个 BF16 元素的有效载荷是 16 B。注册长度、传输请求和接收完成分别按插件 ABI 检查。','communication-requests-and-window-lifetimes.md#net-registration-and-flush','注册与 flush'),
'epilogue-compile-conditions':('先看 C 是否参与读、D 和 Aux 分别向哪写，再检查 epilogue 的 tile、对齐和 shared 预算。','某分支要求 epi_tile_m % mma_tile_m == 0 时，128 与 64 成立；96 与 64 会失败。还要单独检查 N 轴。','hopper-mma-operands.md#split-tree-aux','双输出节点'),
'mma-collective-compile-conditions':('从 collective 的 A/B 表示、M/N/K 分片与 stage 数逐一定位触发的断言。','同一 SS consumer 使用一个 read_stage 时，A 管有 3 槽、B 管有 2 槽会失败；另一特化显式分配独立 pipeline 时沿其控制读取。','partition-and-stage-checks.md#pipe','分区后的 PIPE'),
'layout-compile-conditions':('静态 layout 的 rank、每个 mode 的长度、stride 与可整铺性分别检验。','两个 shape 的逻辑 size 相同并不能让 rank 2 的张量通过 rank 3 检查。改变嵌套后，将后续 select 的 mode 一并重验。','coordinate-and-product-examples.md#nested','嵌套坐标算例'),
'atom-compile-conditions':('copy 或 MMA atom 只接受规定的空间、类型、位宽和参与者。','若接口要求源与目的 value_type 相同，half 和 BF16 同为 16-bit 仍应失败。要换类型需显式转换。','partition-and-stage-checks.md#cooperative-copy','cooperative_copy 两端'),
'example-compile-conditions':('把诊断栈中最先失败的表达式代入当前实例，然后分别改一个形状、数据类型或架构开关。','例如一个依赖类型的 always_false 只在走进不支持的 fallback 时实例化。改变后端或恢复所需扩展后重新编译。','partition-and-stage-checks.md#fallback','依赖断言的失败路径'),
'client-barrier-and-registers':('跟踪每个 stage 的写者、读者、barrier 地址和 phase。寄存器预算调整、UMMA 完成与 TMEM 归属分别处理。','双缓冲时生产者复用槽 0 前需要消费者释放上一轮槽 0；单看 stage 序号会混淆两次使用。','layout-and-pipelines.md','DSL 流水的 full 与 empty'),
'client-vector-math':('检查打包 lane 数、标量类型与舍入。调用向量函数并不自动让标量地址满足一次宽访问。','两个 FP32 lane 组成一个 64-bit pair，逐 lane 加法和将两个 lane 相加的归约给出不同输出。','layout-and-pipelines.md','从 DSL 视图到实现'),
'client-copy-protocols':('按源、目的、active lane 和完成方式选择 copy atom；向量对齐、TMA 描述符和等待各自检查。','16×16 BF16 的有效载荷是 512 B，向 mbarrier 声明的事务字节还要匹配实际发出的传输。','copy-and-completion.md#tma','TMA 的完成协议'),
'client-layout-transforms':('改布局时用一个具体坐标，核变换前后的线性偏移和 view 仍覆盖的逻辑域。','(2,3):(1,4) 在 (1,2) 的偏移是 9。变为紧凑的 (1,2) stride 后该偏移是 5。','layout-and-pipelines.md','DSL 布局用例'),
}
SPECIAL['programming/cute-cpp/operator-selection-bindings.md']="""## SM103 例中的 SFB 宽度与通用 scale 布局用同一个整除式吗

| 生效的代码 | 如何从输入 N 算出 SFB 使用的宽度 |
|---|---|
| <a id="sfb-width-sm103"></a>SM103 的 blockscaled UMMA builder | 从 MmaShapeB_NK 的第 0 轴取 MMA_N。只有 192 改为 256，其余取原数。单看该表达式，N=128 保持 128；这个静态字段还要与实际合法 MMA tile 配对。[builder 常量与选择](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L285-L298) |
| <a id="sfb-width-chunk"></a>SM100/SM1xx 的 blockscaled layout helper | 从 TileShape_MNK 的第 1 轴取 MMA_N，按 Blk_MN 向上取整再乘回。固定 Sm100BlkScaledChunk 的宽度为 128，因而 128→128、192→256。移植时要选与实际调用匹配的 helper；可用纯算式复核差别：输入 64 时，按 128 向上取整得 128，上一行的 192 特例式得 64。这个对照只核公式，tile 的准入须在各自 builder 另查。[chunk 宽度](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L49-L56) · [SM100 布局](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L163-L175) · [SM1xx 修订](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L172-L183) |"""
SPECIAL['programming/cute-cpp/diagnosing-instantiation-errors.md']+="""

SM80 头文件还区分两层预处理门槛：这个修订在 CUDA 编译器 major≥11 时声明 CUTLASS_ARCH_MMA_SM80_SUPPORTED；设备编译同时满足 __CUDA_ARCH__≥800 时才定义 CUTLASS_ARCH_MMA_SM80_ENABLED。因此可见测试登记、通过某个静态断言、实际为指定目标产生 MMA 指令需要分别检查。[两个宏的定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm80.h#L47-L53)"""
SPECIAL['programming/cute-cpp/diagnosing-instantiation-errors.md']+="""

<a id="static-layout-counterexample"></a>

### 仅改变 stride，哪条断言会失效？

下例只实例化 CuTe 的静态布局。把第二个 stride 从 4 改为 2，逻辑元素数仍是 6，地址跨度改为 6，最后一条断言会在编译时失败。

```cpp
#include <cute/tensor.hpp>
using namespace cute;
using L = decltype(make_layout(make_shape(Int<2>{}, Int<3>{}),
                               make_stride(Int<1>{}, Int<4>{})));
CUTE_STATIC_ASSERT_V(size(L{}) == Int<6>{});
CUTE_STATIC_ASSERT_V(cosize(L{}) == Int<10>{});
```
"""
