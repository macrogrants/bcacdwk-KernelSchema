# st · 精确指令变体（2）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-st-global-l2-cache-hint-v4-b64-b30b9e5"></a> **`st.global.L2::cache_hint.v4.b64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L361)

<a id="form-st-global-l2-evict-last-v8-b32-babf8c3"></a> **`st.global.L2::evict_last.v8.b32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 8；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/arch/cp_async.cuh#L97)

<a id="form-st-global-b128-f3906c9"></a> **`st.global.b128`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L134)

<a id="form-st-global-b16-b4edd1c"></a> **`st.global.b16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L388)

<a id="form-st-global-b32-82d0166"></a> **`st.global.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L76)

<a id="form-st-global-b64-bb73577"></a> **`st.global.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L104)

<a id="form-st-global-b8-b209e54"></a> **`st.global.b8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L384)

<a id="form-st-global-cg-b32-90069a2"></a> **`st.global.cg.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/semaphore.h#L108)

<a id="form-st-global-cs-b16-1340c7c"></a> **`st.global.cs.b16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L473)

<a id="form-st-global-cs-b32-ea3ebf8"></a> **`st.global.cs.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L498)

<a id="form-st-global-cs-v2-b32-81dd66b"></a> **`st.global.cs.v2.b32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L505)

<a id="form-st-global-release-gpu-b32-c4967bf"></a> **`st.global.release.gpu.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/semaphore.h#L106)

<a id="form-st-global-release-sys-b32-200dd03"></a> **`st.global.release.sys.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L255)

<a id="form-st-global-u16-6cc8234"></a> **`st.global.u16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L467)

<a id="form-st-global-u32-94261d0"></a> **`st.global.u32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L451)

<a id="form-st-global-v2-u32-4ebf4f0"></a> **`st.global.v2.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L435)

<a id="form-st-global-v4-b64-bcbf84d"></a> **`st.global.v4.b64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/st.h#L165)

<a id="form-st-global-v4-u32-b417a90"></a> **`st.global.v4.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L373)

<a id="form-st-global-volatile-b32-827d5c5"></a> **`st.global.volatile.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L258)

<a id="form-st-mmio-relaxed-sys-global-b64-20b81fd"></a> **`st.mmio.relaxed.sys.global.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L135)

<a id="form-st-relaxed-gpu-global-l1-no-allocate-b16-b20d248"></a> **`st.relaxed.gpu.global.L1::no_allocate.b16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L335)

<a id="form-st-relaxed-gpu-global-l1-no-allocate-b32-a3ee47e"></a> **`st.relaxed.gpu.global.L1::no_allocate.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L339)

<a id="form-st-relaxed-gpu-global-l1-no-allocate-b8-7aa654e"></a> **`st.relaxed.gpu.global.L1::no_allocate.b8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L331)

<a id="form-st-relaxed-gpu-global-l1-no-allocate-v4-s32-d746a52"></a> **`st.relaxed.gpu.global.L1::no_allocate.v4.s32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L347)

<a id="form-st-relaxed-gpu-global-b64-f857824"></a> **`st.relaxed.gpu.global.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4134)

<a id="form-st-relaxed-gpu-u16-e6db7a6"></a> **`st.relaxed.gpu.u16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L87)

<a id="form-st-relaxed-gpu-u32-2d405cc"></a> **`st.relaxed.gpu.u32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L80)

<a id="form-st-relaxed-gpu-u64-9bff004"></a> **`st.relaxed.gpu.u64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L73)

<a id="form-st-relaxed-gpu-u8-527ae44"></a> **`st.relaxed.gpu.u8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L98)

<a id="form-st-relaxed-gpu-v2-u32-ced3dd6"></a> **`st.relaxed.gpu.v2.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L66)

<a id="form-st-relaxed-gpu-v2-u64-36c1a87"></a> **`st.relaxed.gpu.v2.u64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L46)

<a id="form-st-relaxed-gpu-v4-u16-0544496"></a> **`st.relaxed.gpu.v4.u16`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L54)

<a id="form-st-relaxed-gpu-v4-u32-f7b62e4"></a> **`st.relaxed.gpu.v4.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L34)

<a id="form-st-relaxed-sys-global-s32-83bd1d9"></a> **`st.relaxed.sys.global.s32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L89)

<a id="form-st-relaxed-sys-global-u64-8e962e0"></a> **`st.relaxed.sys.global.u64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L343)

<a id="form-st-relaxed-sys-u32-a43e320"></a> **`st.relaxed.sys.u32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/communicationKernels/moeAlltoAllKernels.cu#L443)

<a id="form-st-relaxed-sys-v4-u32-e936b2d"></a> **`st.relaxed.sys.v4.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ll_a2a__funcs.h#L54)

<a id="form-st-release-cta-s32-f36b10f"></a> **`st.release.cta.s32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L101)

<a id="form-st-release-cta-u32-1abc96c"></a> **`st.release.cta.u32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L181)

<a id="form-st-release-global-sys-v4-b32-48b8d0e"></a> **`st.release.global.sys.v4.b32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L39)

<a id="form-st-release-gpu-global-l1-no-allocate-b32-a89c892"></a> **`st.release.gpu.global.L1::no_allocate.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L352)

<a id="form-st-release-gpu-global-l1-no-allocate-b64-8858d92"></a> **`st.release.gpu.global.L1::no_allocate.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L360)

<a id="form-st-release-gpu-global-b32-2fe2e77"></a> **`st.release.gpu.global.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L97)

<a id="form-st-release-gpu-u16-0892bf1"></a> **`st.release.gpu.u16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L168)

<a id="form-st-release-gpu-u32-30e0f75"></a> **`st.release.gpu.u32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L161)

<a id="form-st-release-gpu-u64-4fe65aa"></a> **`st.release.gpu.u64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L154)

<a id="form-st-release-gpu-u8-7dee0a4"></a> **`st.release.gpu.u8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L179)

<a id="form-st-release-gpu-v2-u32-7906220"></a> **`st.release.gpu.v2.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L147)

<a id="form-st-release-gpu-v2-u64-4576bc8"></a> **`st.release.gpu.v2.u64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L126)

<a id="form-st-release-gpu-v4-u16-14c29ed"></a> **`st.release.gpu.v4.u16`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L134)

<a id="form-st-release-gpu-v4-u32-8401a9e"></a> **`st.release.gpu.v4.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/strong_store.cuh#L113)

<a id="form-st-release-sys-global-s32-5cafef0"></a> **`st.release.sys.global.s32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L93)

<a id="form-st-release-sys-global-u32-a214a08"></a> **`st.release.sys.global.u32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L160)

<a id="form-st-release-sys-global-u64-e73bb3c"></a> **`st.release.sys.global.u64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_alltoall_prepare.cu#L44)

<a id="form-st-release-sys-global-u8-bc39cba"></a> **`st.release.sys.global.u8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u8。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/cooperative_group_system.cuh#L117)

<a id="form-st-release-sys-u32-86239ba"></a> **`st.release.sys.u32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/include/device/doca_gpunetio_dev_verbs_common.cuh#L185)

<a id="form-st-shared-b128-7a77ef1"></a> **`st.shared.b128`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b128。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L152)

<a id="form-st-shared-f32-56c8836"></a> **`st.shared.f32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L132)

<a id="form-st-shared-u16-85cc8ec"></a> **`st.shared.u16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L546)

<a id="form-st-shared-u32-1bedf68"></a> **`st.shared.u32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L557)

<a id="form-st-shared-v2-f32-80bf74b"></a> **`st.shared.v2.f32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L136)

<a id="form-st-shared-v2-u32-ebe2906"></a> **`st.shared.v2.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L569)

<a id="form-st-shared-v2-u64-dae8f56"></a> **`st.shared.v2.u64`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/common.h#L130)

<a id="form-st-shared-v4-b32-d47789a"></a> **`st.shared.v4.b32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L619)

<a id="form-st-shared-v4-u32-ac257ab"></a> **`st.shared.v4.u32`**。从源寄存器写入指定地址空间。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/memory.h#L582)

<a id="form-st-volatile-global-b16-e188b31"></a> **`st.volatile.global.b16`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_ll.h#L169)

<a id="form-st-volatile-global-b32-8f3ea88"></a> **`st.volatile.global.b32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_ll.h#L171)

<a id="form-st-volatile-global-b64-6ab5084"></a> **`st.volatile.global.b64`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_ll.h#L173)

<a id="form-st-volatile-global-b8-ed13c18"></a> **`st.volatile.global.b8`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 b8。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_ll.h#L167)

<a id="form-st-volatile-global-u32-b9e9cdb"></a> **`st.volatile.global.u32`**。从源寄存器写入指定地址空间。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L177)

[返回st 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
