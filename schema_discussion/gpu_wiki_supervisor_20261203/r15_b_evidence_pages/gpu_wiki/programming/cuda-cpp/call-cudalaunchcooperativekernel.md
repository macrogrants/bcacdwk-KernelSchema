# cudaLaunchCooperativeKernel · 调用时的参数与作用域

协作启动要求设备与网格驻留满足 cooperative launch 约束。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-254c54c07564e3"></a> kernel为 `(void *)kernel`，grid为 `grid`，block为 `block`，参数为 `(void **)&params_`，动态共享字节为 `Kernel_traits::SMEM_BYTES`，stream为 `stream`。 [ln_bwd_kernels.cuh 第 514 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_bwd_kernels.cuh#L514)

<a id="args-1eab7bdb6760a7"></a> kernel为 `(void *)kernel`，grid为 `grid`，block为 `block`，参数为 `(void **)&params_`，动态共享字节为 `Kernel_traits::SMEM_BYTES_FWD`，stream为 `stream`。 [ln_fwd_kernels.cuh 第 266 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_fwd_kernels.cuh#L266)

<a id="args-b48213db3bf41b"></a> `BlockBatchReductionPersistent`：kernel为 `(void*)kernel`，grid为 `nblks`，block为 `nthrs`，参数为 `args`，动态共享字节为 `smem_size`，stream为 `stream`。 [persistent.cuh 第 687 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/persistent.cuh#L687)

<a id="args-f734c8056efc6a"></a> `HopperKernelTraits`：kernel为 `(void*)kernel`，grid为 `nblks`，block为 `nthrs`，参数为 `args`，动态共享字节为 `smem_size`，stream为 `stream`。 [mla_hopper.cuh 第 1272 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L1272)

<a id="args-8547ffe42e5d0e"></a> `KernelTraits`：kernel为 `(void*)kernel`，grid为 `nblks`，block为 `nthrs`，参数为 `args`，动态共享字节为 `smem_size`，stream为 `stream`。 [mla.cuh 第 1126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L1126)

<a id="args-4edba0d819baf8"></a> `NVSHMEMNDAlloc`：kernel为 `reinterpret_cast<void const*>(kernel)`，grid为 `args.grid_size`，block为 `\ block_size`，参数为 `kernel_args`，动态共享字节为 `smem_size`，stream为 `stream`。 [mixed_comm.cu 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mixed_comm.cu#L233)

<a id="args-11ea3cd535005e"></a> `inner_t`：kernel为 `(void*) reserved::unit_test_thread_hierarchy_sync<true`，grid为 `size_t(0)`，block为 `true`，参数为 `size_t(1)>`，动态共享字节为 `config[1]`，stream为 `config[2]`，`args`，`0`，`0`。 [thread_hierarchy.cuh 第 468 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/thread_hierarchy.cuh#L468)

[返回cudaLaunchCooperativeKernel 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
