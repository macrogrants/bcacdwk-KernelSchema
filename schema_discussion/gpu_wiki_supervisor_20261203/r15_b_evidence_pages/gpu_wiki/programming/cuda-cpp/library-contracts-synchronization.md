# 按固定项目版本理解接口

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-ee468f6851b19f"></a> 在相同 target 上缩小触发 shape，按 CLC work id 或 pair/barrier 的各发起组记录进度；编译及 static trace 与实际 hang 分开。 [CLC_TRACE_DEBUG.md，1](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/CLC_TRACE_DEBUG.md#L1)

<a id="source-17106f90458d1b"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 当时文档的版本标记为 `CUDA Toolkit 11.6@30`。 [README.md，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/README.md#L1)

<a id="source-8037117509fdc6"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 当时文档的版本标记为 `CUDA 4.0@5 &#124; CUDA Toolkit 11.6@33`。 [README.md，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/README.md#L1)

<a id="source-df5f659c5a7872"></a> CUB 各级算法的协作域由接口决定；warp、block 与全设备算法的参与线程、临时空间和调用位置不同。 [device_scope.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L4)

<a id="source-7b8c89d761e8e9"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [custom_data_interface.rst，14](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cudax/stf/custom_data_interface.rst#L14)

<a id="source-6f0481edbc7e17"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/01_allreduce_lsa/README.md#L8)

<a id="source-cc84b1cccbb57e"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/02_alltoall_gin/README.md#L8)

<a id="source-463d4d7b939029"></a> device API/插件应按版本协商特定入口，注册/连接/完成和通信耗时分别查。 [README.md，8](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/03_alltoall_hybrid/README.md#L8)

<a id="source-07f4693e2c5c14"></a> 异步搬运与 barrier 的 arrival 和 transaction 分开记账；tx 型接口按搬运字节完成，consumer 在 phase 完成后读 shared。 [memcpy_async.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/asynchronous_operations/memcpy_async.rst#L4)

<a id="source-dfeb37a04ee140"></a> 异步搬运与 barrier 的 arrival 和 transaction 分开记账；tx 型接口按搬运字节完成，consumer 在 phase 完成后读 shared。 [memcpy_async_tx.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/asynchronous_operations/memcpy_async_tx.rst#L4)

<a id="source-f28eb60e06dd01"></a> 倒转位序。 [bit_reverse.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/bit/bit_reverse.rst#L4)

<a id="source-affd6a4bfd2289"></a> 把给定 bitfield 移到低位返回。 [bitfield_extract.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/bit/bitfield_extract.rst#L4)

<a id="source-4a01897be35a4b"></a> 用 source 的低 width 位替换 destination 选定区域。 [bitfield_insert.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/bit/bitfield_insert.rst#L4)

<a id="source-296cfcb26a22a0"></a> 从 start 生成 width 位的掩码。 [bitmask.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/bit/bitmask.rst#L4)

<a id="source-98e15af0e95c9e"></a> 原子操作和 fence 分别带 memory order 与 thread_scope；host/device 互见性还依内存可访问性与执行顺序。 [execution_model.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/execution_model.rst#L4)

<a id="source-98bf80d026e11a"></a> 该数学/位接口的输入类型和返回值按下面实际 API 读取。位域操作受 start/width 限制，整数除法/舍入须保留该函数的取整方向。 [maximum_minimum.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/functional/maximum_minimum.rst#L4)

<a id="source-d73a5ecdeebda4"></a> 整数/枚举作向上整除。 [ceil_div.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/ceil_div.rst#L4)

<a id="source-0b5b6b232a542a"></a> 该数学/位接口的输入类型和返回值按下面实际 API 读取。位域操作受 start/width 限制，整数除法/舍入须保留该函数的取整方向。 [fast_mod_div.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/fast_mod_div.rst#L4)

<a id="source-d7de24bb2ceb72"></a> 整数的 base 2/10 对数。 [ilog.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/ilog.rst#L4)

<a id="source-ca321cfa60514c"></a> 计算整数乘方。 [ipow.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/ipow.rst#L4)

<a id="source-b4fac31ea5d68e"></a> 求整数平方根并向下取整。 [isqrt.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/isqrt.rst#L4)

<a id="source-3779936e539fd1"></a> 给出非负整数乘积的高半部分。 [mul_hi.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/mul_hi.rst#L4)

<a id="source-a053dc41f62425"></a> 接受 signed 或 unsigned 整数并按声明的表示求相反数。 [neg.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/neg.rst#L4)

<a id="source-e43f86529fd34e"></a> 判定/求输入附近的 2 的幂。 [pow2.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/pow2.rst#L4)

<a id="source-98a34dd5d505e7"></a> 向下取最近的给定倍数。 [round_down.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/round_down.rst#L4)

<a id="source-b50ea74ee19359"></a> 向上取最近的给定倍数。 [round_up.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/round_up.rst#L4)

<a id="source-7cab17441fb3ff"></a> 同时计算输入的 sine/cosine。 [sincos.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/sincos.rst#L4)

<a id="source-dd5d9509f18ea4"></a> 绝对值用无符号结果表示。 [uabs.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/math/uabs.rst#L4)

<a id="source-2d6d3ed0a8f4d2"></a> view 或 DLPack 跨接口转换需保存 extents、stride、element type 与内存归属；restrict 和 shared 是各自的 accessor 合同。 [shared_memory_accessor.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/mdspan/shared_memory_accessor.rst#L4)

<a id="source-0b6ba7e27fba7d"></a> 用接口显式检验或构造指针对齐/范围；提供 aligned_size 承诺前应检查实际地址及长度。 [align_down.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory/align_down.rst#L4)

<a id="source-7a3edaecdc2b82"></a> 用接口显式检验或构造指针对齐/范围；提供 aligned_size 承诺前应检查实际地址及长度。 [align_up.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory/align_up.rst#L4)

<a id="source-d31d1d06ac5211"></a> 用接口显式检验或构造指针对齐/范围；提供 aligned_size 承诺前应检查实际地址及长度。 [aligned_size.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory/aligned_size.rst#L4)

<a id="source-6a8d18de285ebb"></a> 指针的数值、所属内存空间、是否可由某处理器访问和可重新绑定的类型分别核；只在该函数声明的范围使用。 [is_address_from.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory/is_address_from.rst#L4)

<a id="source-b229e38e126ce8"></a> 用接口显式检验或构造指针对齐/范围；提供 aligned_size 承诺前应检查实际地址及长度。 [is_aligned.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory/is_aligned.rst#L4)

<a id="source-c2d82141303f7f"></a> 用接口显式检验或构造指针对齐/范围；提供 aligned_size 承诺前应检查实际地址及长度。 [ptr_in_range.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory/ptr_in_range.rst#L4)

<a id="source-30bc5fa49ca146"></a> 指针的数值、所属内存空间、是否可由某处理器访问和可重新绑定的类型分别核；只在该函数声明的范围使用。 [ptr_rebind.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory/ptr_rebind.rst#L4)

<a id="source-1efc32cf56ee1e"></a> 用接口显式检验或构造指针对齐/范围；提供 aligned_size 承诺前应检查实际地址及长度。 [ranges_overlap.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory/ranges_overlap.rst#L4)

<a id="source-9d35e033884466"></a> 原子操作和 fence 分别带 memory order 与 thread_scope；host/device 互见性还依内存可访问性与执行顺序。 [memory_model.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory_model.rst#L4)

<a id="source-9ae27f7d4d6a4a"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 [resource.rst，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory_resource/resource.rst#L1)

<a id="source-995f922e99a8d3"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 [resource_utilities.rst，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory_resource/resource_utilities.rst#L1)

<a id="source-0568b3810ff6ee"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 [wrappers.rst，1](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/memory_resource/wrappers.rst#L1)

<a id="source-62989f4ac9fe75"></a> 返回算术值和可表示/溢出状态的 API 需要调用方显式处理状态；带符号与无符号参数须与目标结果类型配对。 [add_overflow.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/numeric/add_overflow.rst#L4)

<a id="source-bd7c0b4fe449ea"></a> 返回算术值和可表示/溢出状态的 API 需要调用方显式处理状态；带符号与无符号参数须与目标结果类型配对。 [div_overflow.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/numeric/div_overflow.rst#L4)

<a id="source-4fa272ef0bae5c"></a> 返回算术值和可表示/溢出状态的 API 需要调用方显式处理状态；带符号与无符号参数须与目标结果类型配对。 [sub_overflow.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/numeric/sub_overflow.rst#L4)

<a id="source-93c743edd2e51b"></a> 原子操作和 fence 分别带 memory order 与 thread_scope；host/device 互见性还依内存可访问性与执行顺序。 [atomic_thread_fence.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/atomic/atomic_thread_fence.rst#L4)

<a id="source-65054db8a248ce"></a> 原子操作和 fence 分别带 memory order 与 thread_scope；host/device 互见性还依内存可访问性与执行顺序。 [fetch_max.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/atomic/fetch_max.rst#L4)

<a id="source-0feabc7f18b85b"></a> 原子操作和 fence 分别带 memory order 与 thread_scope；host/device 互见性还依内存可访问性与执行顺序。 [fetch_min.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/atomic/fetch_min.rst#L4)

<a id="source-d07923e761c94e"></a> 异步搬运与 barrier 的 arrival 和 transaction 分开记账；tx 型接口按搬运字节完成，consumer 在 phase 完成后读 shared。 [barrier_arrive_tx.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/barrier/barrier_arrive_tx.rst#L4)

<a id="source-00ef5fe37d88be"></a> 异步搬运与 barrier 的 arrival 和 transaction 分开记账；tx 型接口按搬运字节完成，consumer 在 phase 完成后读 shared。 [barrier_expect_tx.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/barrier/barrier_expect_tx.rst#L4)

<a id="source-de33fe3f249704"></a> 异步搬运与 barrier 的 arrival 和 transaction 分开记账；tx 型接口按搬运字节完成，consumer 在 phase 完成后读 shared。 [barrier_native_handle.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/barrier/barrier_native_handle.rst#L4)

<a id="source-dd26b5d5459aca"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [init.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/barrier/init.rst#L4)

<a id="source-82fa89af9872ad"></a> 为每个 pipeline stage 配对 acquire/commit/wait/release。参与线程组、生产/消费角色以及 shared_state 的初始化均由该实例限定。 [consumer_wait.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/pipeline/consumer_wait.rst#L4)

<a id="source-5307cbefe9c601"></a> 为每个 pipeline stage 配对 acquire/commit/wait/release。参与线程组、生产/消费角色以及 shared_state 的初始化均由该实例限定。 [consumer_wait_prior.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/pipeline/consumer_wait_prior.rst#L4)

<a id="source-434d7af501360a"></a> 为每个 pipeline stage 配对 acquire/commit/wait/release。参与线程组、生产/消费角色以及 shared_state 的初始化均由该实例限定。 [destructor.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/pipeline/destructor.rst#L4)

<a id="source-56e71f16a62428"></a> 为每个 pipeline stage 配对 acquire/commit/wait/release。参与线程组、生产/消费角色以及 shared_state 的初始化均由该实例限定。 [make_pipeline.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/pipeline/make_pipeline.rst#L4)

<a id="source-5195509e21578e"></a> 异步搬运与 barrier 的 arrival 和 transaction 分开记账；tx 型接口按搬运字节完成，consumer 在 phase 完成后读 shared。 [pipeline_producer_commit.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/pipeline/pipeline_producer_commit.rst#L4)

<a id="source-716f487c122267"></a> 为每个 pipeline stage 配对 acquire/commit/wait/release。参与线程组、生产/消费角色以及 shared_state 的初始化均由该实例限定。 [producer_acquire.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/pipeline/producer_acquire.rst#L4)

<a id="source-a1085993f31250"></a> 为每个 pipeline stage 配对 acquire/commit/wait/release。参与线程组、生产/消费角色以及 shared_state 的初始化均由该实例限定。 [producer_commit.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/pipeline/producer_commit.rst#L4)

<a id="source-335a369e7c209d"></a> 为每个 pipeline stage 配对 acquire/commit/wait/release。参与线程组、生产/消费角色以及 shared_state 的初始化均由该实例限定。 [quit.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/pipeline/quit.rst#L4)

<a id="source-73ad2b0b75be45"></a> 为每个 pipeline stage 配对 acquire/commit/wait/release。参与线程组、生产/消费角色以及 shared_state 的初始化均由该实例限定。 [role.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/pipeline/role.rst#L4)

<a id="source-0b36cc87646116"></a> 为每个 pipeline stage 配对 acquire/commit/wait/release。参与线程组、生产/消费角色以及 shared_state 的初始化均由该实例限定。 [shared_state.rst，5](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/pipeline/shared_state.rst#L5)

<a id="source-357d11f9ee9ccf"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [in_range.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/utility/in_range.rst#L4)

<a id="source-df9d8e18ca5d15"></a> 该 libcudacxx/CUB/Thrust 接口或开发说明中的具名实体见本行；其作用域以原组件为限，通用算法声明不证明该输入的设备运行。 [static_for.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/utility/static_for.rst#L4)

<a id="source-beed4cc870c17e"></a> warp collective 的结果依赖参与 lane mask；对参与者以外的源 lane 不可推断合法值。 [lane_mask.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/warp/lane_mask.rst#L4)

<a id="source-1e02dedccfe5c4"></a> warp collective 的结果依赖参与 lane mask；对参与者以外的源 lane 不可推断合法值。 [warp_match_all.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/warp/warp_match_all.rst#L4)

<a id="source-0a250d7c4588ca"></a> warp collective 的结果依赖参与 lane mask；对参与者以外的源 lane 不可推断合法值。 [warp_shuffle.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/warp/warp_shuffle.rst#L4)

<a id="source-04973ae0abbea7"></a> 以运行时领取后续工作减少静态末波；领取者、分工粒度、返回值和安全终止按原接口。 [work_stealing.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/work_stealing.rst#L4)

<a id="source-71040d75bfa88d"></a> tensor map、cluster shared 地址和异步 store 是不同操作；按 descriptor 的 dtype、rank、地址空间与 completion 选择。 [st.async.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/ptx/examples/st.async.rst#L4)

<a id="source-e37fda28241c83"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 当时文档的版本标记为 `CUDA 12.9@12 &#124; CUDA 13.0@12 &#124; CUDA 13.2@20`。 [memory_pools.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/runtime/memory_pools.rst#L4)

<a id="source-566ad49dde6497"></a> CUDA runtime 包装将 stream、event、device、memory resource 或 launch config 表示为独立对象；资源归属和异步生命周期以该 API 定义核。 当时文档的版本标记为 `CUDA 12.3@19 &#124; CUDA 13.1@49`。 [stream.rst，4](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/runtime/stream.rst#L4)

<a id="source-acef09698ba99a"></a> 发行版决定 Python/架构/操作支持；回本文件依赖或功能表的原列逐版核，未列目标不外推。 当时文档的版本标记为 `CUDA 11.4@7`。 [functionality.md，5](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/functionality.md#L5)

<a id="source-8648f36ba16362"></a> 多 stage 生产/消费借助 pipeline state 的 idx/phase 区分 full/empty；stage 重用需等待旧消费完成。 [pipeline.md，1](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/media/docs/pipeline.md#L1)

[返回按固定项目版本理解接口专题](launch-and-data-movement.md#synchronization) · [GPU Wiki 目录](../../README.md)
