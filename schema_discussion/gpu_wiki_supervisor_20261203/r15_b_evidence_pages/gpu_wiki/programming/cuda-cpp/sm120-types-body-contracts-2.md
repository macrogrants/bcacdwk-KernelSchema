# SM120 · 类型如何绑定到实现（2）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-5546bd79dd7742"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L399)

<a id="body-473bfcb2884d13"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L494)

<a id="body-1846ff4487d47e"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L529)

<a id="body-4db5d9440b4472"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L251)

<a id="body-cb489f0d4caeb4"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L278)

<a id="body-d5ed7318d4d389"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L494)

<a id="body-2e21d6bcc8aaa4"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L529)

<a id="body-0e4f25e4c14783"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L484)

<a id="body-bb36228987a1a9"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L554)

<a id="body-549704481d322c"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L589)

<a id="body-cfbb2af8d83608"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L399)

<a id="body-a78e6a09ed0534"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L437)

<a id="body-8d02ba7dc9057a"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L472)

<a id="body-f4f8e906e343d4"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L494)

<a id="body-f993f73852e45e"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L529)

<a id="body-769f9a9685cc84"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L399)

<a id="body-9cb1f3cfb89936"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L426)

<a id="body-f818a88420dc07"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L461)

<a id="body-481299eef94af0"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L426)

<a id="body-e484f9b54a9cb6"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L461)

<a id="body-62b1704e0a8618"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L505)

<a id="body-85aa70ce52f375"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L540)

<a id="body-4c5df6c58983b5"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L484)

<a id="body-ec9d6bc5174ddb"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L554)

<a id="body-7b228b3df8f9e2"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L589)

<a id="body-f87ea6e79fcae0"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L426)

<a id="body-2afe05e57abe04"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L461)

<a id="body-e0bf6b2e25483d"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L484)

<a id="body-3b2af5243e76db"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L554)

<a id="body-436e27a11cea5e"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L589)

<a id="body-cfee93e56ebd91"></a> `SMTypeAdapter`。`Arch` 在编译时由 `cutlass::arch` 的 `Sm120` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm120.h#L222)

<a id="body-15eac8438824c3"></a> `Sm120BlockScaledSFConfig`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L168)

<a id="body-95ff838dfaa7e3"></a> `Sm120BlockScaledSFConfig`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L218)

<a id="body-51631935606e07"></a> `nvfp4_attention_sm120`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::nv_float4_t<cutlass::float_e2m1_t>, 128, OType`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu#L178)

<a id="body-8b09a2e64a79fc"></a> `nvfp4_attention_sm120`。在 `run_mha_fwd_` 实例中显式绑定 `cutlass::nv_float4_t<cutlass::float_e2m1_t>, 64, OType`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu#L175)

<a id="body-08be1d7c5cddb9"></a> `nvfp4_attention_sm120`。在 `run_mha_fwd_dispatch_dtype` 实例中显式绑定 `false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu#L189)

<a id="body-f5ab99c97bcf8b"></a> `nvfp4_attention_sm120`。在 `run_mha_fwd_dispatch_dtype` 实例中显式绑定 `true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu#L187)

[返回SM120 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
