# atom · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-atom-acq-rel-gpu-global-inc-u32-d869bd8"></a> **`atom.acq_rel.gpu.global.inc.u32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2625)

<a id="form-atom-acquire-cta-shared-cta-cas-b32-e8de939"></a> **`atom.acquire.cta.shared::cta.cas.b32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L502)

<a id="form-atom-acquire-sys-global-cas-b32-4e4f46d"></a> **`atom.acquire.sys.global.cas.b32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/system_barrier.h#L37)

<a id="form-atom-add-release-gpu-global-s32-b0effe1"></a> **`atom.add.release.gpu.global.s32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L134)

<a id="form-atom-add-release-gpu-global-u64-0fa568f"></a> **`atom.add.release.gpu.global.u64`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L140)

<a id="form-atom-add-release-sys-global-s32-a21cef0"></a> **`atom.add.release.sys.global.s32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/device_primitives.cuh#L407)

<a id="form-atom-add-release-sys-u32-caeeddc"></a> **`atom.add.release.sys.u32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/system_barrier.h#L205)

<a id="form-atom-global-acquire-sys-cas-b32-1c90dfd"></a> **`atom.global.acquire.sys.cas.b32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L564)

<a id="form-atom-global-add-u64-5dbf1d4"></a> **`atom.global.add.u64`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L188)

<a id="form-atom-global-relaxed-sys-cas-b32-46ab99b"></a> **`atom.global.relaxed.sys.cas.b32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L546)

<a id="form-atom-global-release-sys-cas-b32-da96b65"></a> **`atom.global.release.sys.cas.b32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L555)

<a id="form-atom-relaxed-gpu-global-add-s32-420979f"></a> **`atom.relaxed.gpu.global.add.s32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L114)

<a id="form-atom-relaxed-gpu-global-inc-u32-ed44888"></a> **`atom.relaxed.gpu.global.inc.u32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1500)

<a id="form-atom-release-cta-shared-cta-exch-b32-dc6b215"></a> **`atom.release.cta.shared::cta.exch.b32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/utils.cuh#L508)

<a id="form-atom-release-gpu-global-add-u32-e2201b1"></a> **`atom.release.gpu.global.add.u32`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L200)

<a id="form-atom-sys-global-add-u64-1148599"></a> **`atom.sys.global.add.u64`**。地址上的原子读改写，目标寄存器接收操作前的值。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/ptx/ld_st.cuh#L194)

[返回atom 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
