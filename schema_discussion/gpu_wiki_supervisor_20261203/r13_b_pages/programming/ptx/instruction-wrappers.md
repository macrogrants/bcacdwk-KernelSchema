# 按操作选择 CCCL 的 PTX wrapper

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="barrier-cluster"></a>

## barrier_cluster

cluster barrier 将到达与等待拆开；带 relaxed、release 或 acquire 形式按具体签名核存储顺序。 固定 CCCL 87686768 有 5 个重载，5 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/barrier_cluster.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/barrier_cluster.h 的具体定义共同选签名。

<a id="bfind"></a>

## bfind

为整数输入查找最高有效的非符号位；shiftamt 选项改变输出所表达的位置。 固定 CCCL 87686768 有 8 个重载，8 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/bfind.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/bfind.h 的具体定义共同选签名。

<a id="bmsk"></a>

## bmsk

由起始位与宽度构造位掩码；wrap/clamp 边界按 PTX 变体。 固定 CCCL 87686768 有 2 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/bmsk.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/bmsk.h 的具体定义共同选签名。

<a id="clusterlaunchcontrol"></a>

## clusterlaunchcontrol

try_cancel 请求取消未发起的 cluster，并用 mbarrier 跟踪完成；取得返回记录后 query 成功状态与三维 CTA id。 固定 CCCL 87686768 有 7 个重载，8 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/clusterlaunchcontrol.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/clusterlaunchcontrol.h 的具体定义共同选签名。

<a id="cp-async-bulk"></a>

## cp_async_bulk

bulk 异步复制由源/目空间决定 completion 机制；global 入 shared 指定 shared barrier，反向按 bulk group 追踪。 固定 CCCL 87686768 有 6 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk.h 的具体定义共同选签名。

<a id="cp-async-bulk-commit-group"></a>

## cp_async_bulk_commit_group

提交当前线程此前未提交的 bulk-group 操作。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_commit_group.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_commit_group.h 的具体定义共同选签名。

<a id="cp-async-bulk-multicast"></a>

## cp_async_bulk_multicast

按 cluster CTA mask 复制至各目标 CTA 同一 shared 偏移。 固定 CCCL 87686768 有 1 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_multicast.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_multicast.h 的具体定义共同选签名。

<a id="cp-async-bulk-tensor"></a>

## cp_async_bulk_tensor

用 tensor map 与具名维数的坐标访问 tensor tile；方向决定 mbarrier/组完成。 固定 CCCL 87686768 有 25 个重载，75 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor.h 的具体定义共同选签名。

<a id="cp-async-bulk-tensor-gather-scatter"></a>

## cp_async_bulk_tensor_gather_scatter

gather4/scatter4 以特定模式的坐标向量和 2D tensor map 取/写多个条带，按方向和目标选择包装。 固定 CCCL 87686768 有 7 个重载，37 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_gather_scatter.h 的具体定义共同选签名。

<a id="cp-async-bulk-tensor-multicast"></a>

## cp_async_bulk_tensor_multicast

TMA tensor multicast 同时需要 descriptor、逻辑坐标和目的 CTA 掩码。 固定 CCCL 87686768 有 15 个重载，95 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_tensor_multicast.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_tensor_multicast.h 的具体定义共同选签名。

<a id="cp-async-bulk-wait-group"></a>

## cp_async_bulk_wait_group

等待在飞 bulk-group 数降至立即数上限，read 版只要求相应读取完成。 固定 CCCL 87686768 有 2 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_bulk_wait_group.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_bulk_wait_group.h 的具体定义共同选签名。

<a id="cp-async-mbarrier-arrive"></a>

## cp_async_mbarrier_arrive

把此前 cp.async 的完成与 barrier 到达关联；noinc 形式预设到达记账。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_mbarrier_arrive.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_mbarrier_arrive.h 的具体定义共同选签名。

<a id="cp-async-mbarrier-arrive-noinc"></a>

## cp_async_mbarrier_arrive_noinc

noinc 关联此前 cp.async 与已预留的 barrier arrival；初始化计数须匹配。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_async_mbarrier_arrive_noinc.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_async_mbarrier_arrive_noinc.h 的具体定义共同选签名。

<a id="cp-reduce-async-bulk"></a>

## cp_reduce_async_bulk

对异步 bulk 数据做指定归约；类型与操作以及完成机制由 overload 决定。 固定 CCCL 87686768 有 35 个重载，32 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk.h 的具体定义共同选签名。

<a id="cp-reduce-async-bulk-bf16"></a>

## cp_reduce_async_bulk_bf16

BF16/bf16x2 bulk 归约必须按实际指令的归约运算与元素表示匹配。 固定 CCCL 87686768 有 3 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_bf16.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_bf16.h 的具体定义共同选签名。

<a id="cp-reduce-async-bulk-f16"></a>

## cp_reduce_async_bulk_f16

F16/f16x2 bulk 归约须核 packed 布局、归约 op 与类型。 固定 CCCL 87686768 有 3 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_f16.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_f16.h 的具体定义共同选签名。

<a id="cp-reduce-async-bulk-tensor"></a>

## cp_reduce_async_bulk_tensor

按 tensor map 指定的 tile 做异步 reduction store，类型、归约 op 与 completion 各有变体。 固定 CCCL 87686768 有 40 个重载，5 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/cp_reduce_async_bulk_tensor.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/cp_reduce_async_bulk_tensor.h 的具体定义共同选签名。

<a id="elect-sync"></a>

## elect_sync

参与的 active warp lanes 选出一名 leader；参与 mask 与 predicate 决定哪一 lane 发单线程指令。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/elect_sync.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/elect_sync.h 的具体定义共同选签名。

<a id="exit"></a>

## exit

终止调用线程；集体操作所需参与者应在退出前完成协议。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/exit.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/exit.h 的具体定义共同选签名。

<a id="fence"></a>

## fence

按指定 memory ordering 与 scope 排序 memory operations。 固定 CCCL 87686768 有 16 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence.h 的具体定义共同选签名。

<a id="fence-mbarrier-init"></a>

## fence_mbarrier_init

使 cluster 范围的 mbarrier 初始化具备相应可见性，和 phase wait 分开。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_mbarrier_init.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_mbarrier_init.h 的具体定义共同选签名。

<a id="fence-proxy-alias"></a>

## fence_proxy_alias

给 alias proxy 间访问建立顺序。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_proxy_alias.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_alias.h 的具体定义共同选签名。

<a id="fence-proxy-async"></a>

## fence_proxy_async

给 generic 与 async proxy 的访问建立次序，按 state space 取变体。 固定 CCCL 87686768 有 4 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_proxy_async.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_async.h 的具体定义共同选签名。

<a id="fence-proxy-async-generic-sync-restrict"></a>

## fence_proxy_async_generic_sync_restrict

限制到指定 shared 作用域与 generic/async 两代理方向。 固定 CCCL 87686768 有 2 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_proxy_async_generic_sync_restrict.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_async_generic_sync_restrict.h 的具体定义共同选签名。

<a id="fence-proxy-tensormap-generic"></a>

## fence_proxy_tensormap_generic

在 tensormap 与 generic proxy 间建立较新 descriptor 的可见性，依 acquire/release 形式。 固定 CCCL 87686768 有 8 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_proxy_tensormap_generic.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_proxy_tensormap_generic.h 的具体定义共同选签名。

<a id="fence-sync-restrict"></a>

## fence_sync_restrict

将 fence 的同步作用限制到指定空间/作用域。 固定 CCCL 87686768 有 2 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/fence_sync_restrict.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/fence_sync_restrict.h 的具体定义共同选签名。

<a id="get-sreg"></a>

## get_sreg

读取具名 PTX special register；返回类型和是否另有 target 声明依该 register 的 wrapper。 固定 CCCL 87686768 有 48 个重载，31 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/get_sreg.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/get_sreg.h 的具体定义共同选签名。

<a id="getctarank"></a>

## getctarank

从所属 cluster 的 shared 地址求对应 CTA rank。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/getctarank.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/getctarank.h 的具体定义共同选签名。

<a id="ld"></a>

## ld

显式 load 的地址空间、缓存与内存序选项随 overload；类型尺寸不同须取对应指针与返回值。 固定 CCCL 87686768 有 176 个重载，176 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/ld.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/ld.h 的具体定义共同选签名。

<a id="mbarrier-arrive"></a>

## mbarrier_arrive

向当前 phase 到达，并依具体语法返回 state 或通知。 固定 CCCL 87686768 有 14 个重载，10 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive.h 的具体定义共同选签名。

<a id="mbarrier-arrive-expect-tx"></a>

## mbarrier_arrive_expect_tx

同一次到达登记预计完成的 transaction bytes；以后由 complete_tx 与到达计数共同推进 phase。 固定 CCCL 87686768 有 6 个重载，4 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive_expect_tx.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive_expect_tx.h 的具体定义共同选签名。

<a id="mbarrier-arrive-no-complete"></a>

## mbarrier_arrive_no_complete

到达但不得使该 phase 完成；调用者须保证计数条件。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_arrive_no_complete.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_arrive_no_complete.h 的具体定义共同选签名。

<a id="mbarrier-expect-tx"></a>

## mbarrier_expect_tx

给 barrier 的当前 phase 增加预计的 transaction 计数。 固定 CCCL 87686768 有 4 个重载，2 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_expect_tx.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_expect_tx.h 的具体定义共同选签名。

<a id="mbarrier-init"></a>

## mbarrier_init

在 shared 位置以 expected arrivals 初始化 barrier。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_init.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_init.h 的具体定义共同选签名。

<a id="mbarrier-inval"></a>

## mbarrier_inval

使 barrier 对象失效以便再利用这块存储；先完成在飞使用。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_inval.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_inval.h 的具体定义共同选签名。

<a id="mbarrier-test-wait"></a>

## mbarrier_test_wait

用 state token 测试对应 phase 是否完成。 固定 CCCL 87686768 有 5 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait.h 的具体定义共同选签名。

<a id="mbarrier-test-wait-parity"></a>

## mbarrier_test_wait_parity

以 parity 代替 state token 测试 phase；保存本轮目标奇偶。 固定 CCCL 87686768 有 5 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_test_wait_parity.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_test_wait_parity.h 的具体定义共同选签名。

<a id="mbarrier-try-wait"></a>

## mbarrier_try_wait

用 state token 尝试等待，返回谓词；调用者按返回值判断是否完成。 固定 CCCL 87686768 有 10 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait.h 的具体定义共同选签名。

<a id="mbarrier-try-wait-parity"></a>

## mbarrier_try_wait_parity

按 phase parity 尝试等待；某些重载可带 suspend hint。 固定 CCCL 87686768 有 10 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/mbarrier_try_wait_parity.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/mbarrier_try_wait_parity.h 的具体定义共同选签名。

<a id="multimem-ld-reduce"></a>

## multimem_ld_reduce

从 multimem 地址对应的多处存储加载并按 op 归约为一个值。 固定 CCCL 87686768 有 162 个重载，36 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/multimem_ld_reduce.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/multimem_ld_reduce.h 的具体定义共同选签名。

<a id="multimem-red"></a>

## multimem_red

对 multimem 地址所关联的各位置执行指定 reduction，不返回旧值。 固定 CCCL 87686768 有 144 个重载，18 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/multimem_red.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/multimem_red.h 的具体定义共同选签名。

<a id="multimem-st"></a>

## multimem_st

将相同数据写入该 multimem 地址关联的各存储位置。 固定 CCCL 87686768 有 18 个重载，4 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/multimem_st.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/multimem_st.h 的具体定义共同选签名。

<a id="prmt"></a>

## prmt

按 selector 从两个输入选择字节并排列，特殊 mode 对 selector 有不同解释。 固定 CCCL 87686768 有 7 个重载，7 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/prmt.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/prmt.h 的具体定义共同选签名。

<a id="red-async"></a>

## red_async

异步 reduction 更新远端 shared 地址，按所选类型、算子、barrier 完成。 固定 CCCL 87686768 有 13 个重载，13 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/red_async.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/red_async.h 的具体定义共同选签名。

<a id="setmaxnreg"></a>

## setmaxnreg

warpgroup 集体调整寄存器额度；inc/dec 影响其余 warpgroup 可分配量。 固定 CCCL 87686768 有 2 个重载，22 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/setmaxnreg.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/setmaxnreg.h 的具体定义共同选签名。

<a id="shl"></a>

## shl

按位宽和 shift amount 向左移位。 固定 CCCL 87686768 有 3 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/shl.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/shl.h 的具体定义共同选签名。

<a id="shr"></a>

## shr

右移时按元素有/无符号选择算术或逻辑填充。 固定 CCCL 87686768 有 6 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/shr.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/shr.h 的具体定义共同选签名。

<a id="st"></a>

## st

显式 store 按地址空间、策略、大小写入；cache hint 不提供额外正确性同步。 固定 CCCL 87686768 有 48 个重载，48 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/st.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/st.h 的具体定义共同选签名。

<a id="st-async"></a>

## st_async

异步 cluster-shared store 与具名 shared mbarrier 完成机制配对。 固定 CCCL 87686768 有 5 个重载，3 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/st_async.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/st_async.h 的具体定义共同选签名。

<a id="st-bulk"></a>

## st_bulk

以立即/指令约束的值批量写指定范围，核地址空间、字节数及对齐。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/st_bulk.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/st_bulk.h 的具体定义共同选签名。

<a id="tcgen05-alloc"></a>

## tcgen05_alloc

对整个参与 warp 分配或归还 TMEM 列；group::2 的两侧参与要求见 PTX issue-granularity。 固定 CCCL 87686768 有 6 个重载，36 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_alloc.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_alloc.h 的具体定义共同选签名。

<a id="tcgen05-commit"></a>

## tcgen05_commit

让 barrier 跟踪同发起线程、同 CTA group 的先前支持的 tcgen 异步操作。 固定 CCCL 87686768 有 4 个重载，24 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_commit.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_commit.h 的具体定义共同选签名。

<a id="tcgen05-cp"></a>

## tcgen05_cp

把 shared 描述符指定的数据按特定 shape/投影方式异步复制到 TMEM。 固定 CCCL 87686768 有 36 个重载，216 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_cp.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_cp.h 的具体定义共同选签名。

<a id="tcgen05-fence"></a>

## tcgen05_fence

before/after_thread_sync 配合实际线程同步，建立 tcgen 与线程间的顺序。 固定 CCCL 87686768 有 2 个重载，12 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_fence.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_fence.h 的具体定义共同选签名。

<a id="tcgen05-ld"></a>

## tcgen05_ld

从 TMEM 指定 datapath/列映射读寄存器，shape、重复数及 pack 改变结果寄存器数量。 固定 CCCL 87686768 有 186 个重载，892 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_ld.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_ld.h 的具体定义共同选签名。

<a id="tcgen05-mma"></a>

## tcgen05_mma

CTA group、kind、A 的 shared/TMEM 表示、scale 与 collector 共同选择 MMA overload；D 在 TMEM。 固定 CCCL 87686768 有 208 个重载，944 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_mma.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h 的具体定义共同选签名。

<a id="tcgen05-mma-ws"></a>

## tcgen05_mma_ws

warp-specialized MMA 的 B collector 选择 b0…b3 并跟踪其生命周期，采用本指令族的 group/kind 限制。 固定 CCCL 87686768 有 256 个重载，1280 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_mma_ws.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma_ws.h 的具体定义共同选签名。

<a id="tcgen05-shift"></a>

## tcgen05_shift

独立移动 TMEM 数据行，按方向和 group 操作；不同于嵌入 MMA 的 .ashift。 固定 CCCL 87686768 有 2 个重载，6 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_shift.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_shift.h 的具体定义共同选签名。

<a id="tcgen05-st"></a>

## tcgen05_st

从寄存器写入 TMEM，按 shape 和 unpack/重复数分配输入寄存器。 固定 CCCL 87686768 有 74 个重载，444 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_st.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_st.h 的具体定义共同选签名。

<a id="tcgen05-wait"></a>

## tcgen05_wait

wait::ld 或 wait::st 等特定 TMEM 读/写的完成，再使用寄存器或重用位置。 固定 CCCL 87686768 有 2 个重载，12 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tcgen05_wait.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_wait.h 的具体定义共同选签名。

<a id="tensormap-cp-fenceproxy"></a>

## tensormap_cp_fenceproxy

拷贝 tensor-map descriptor 并执行 tensor-map proxy fence；核 src/目的地址空间和 scope。 固定 CCCL 87686768 有 4 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tensormap_cp_fenceproxy.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tensormap_cp_fenceproxy.h 的具体定义共同选签名。

<a id="tensormap-replace"></a>

## tensormap_replace

按字段替换 tensor map 的地址、尺寸、stride 等，无关字段不改；新描述符的可见性另需协议。 固定 CCCL 87686768 有 24 个重载，262 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/tensormap_replace.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/tensormap_replace.h 的具体定义共同选签名。

<a id="trap"></a>

## trap

执行设备 trap，在相应 launch 的错误状态中诊断。 固定 CCCL 87686768 有 1 个重载，1 个目标实例化测试。请从 docs/libcudacxx/ptx/instructions/generated/trap.rst 的目标/ISA 行与 libcudacxx/include/cuda/__ptx/instructions/generated/trap.h 的具体定义共同选签名。

编辑原证索引。[r11_a_cccl.tsv](../../../r11_a_cccl.tsv) · [r03_b_cccl_ptx.tsv.gz](../../../r03_b_cccl_ptx.tsv.gz) · [r03_b_cccl_ptx_tests.tsv.gz](../../../r03_b_cccl_ptx_tests.tsv.gz)
