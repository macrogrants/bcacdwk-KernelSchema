# PORTABLE · 数值参考和测试输入（2）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-51f5ce381c9e80"></a> 构造测试 tensor，数据分布或初值取 `zeros_like`。 规模或参照对象 `x`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.py#L157)

<a id="body-0f47505e562bd1"></a> 构造测试 tensor，数据分布或初值取 `zeros_like`。 规模或参照对象 `x`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.py#L80)

<a id="body-b33d5226e2896a"></a> 构造测试 tensor，数据分布或初值取 `zeros_like`。 规模或参照对象 `x`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.py#L115)

<a id="body-fe5f59a40a53d4"></a> 构造测试 tensor，数据分布或初值取 `zeros_like`。 规模或参照对象 `x`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.py#L137)

<a id="body-0a20cb96c3cf4c"></a> 构造测试 tensor，数据分布或初值取 `zeros_like`。 规模或参照对象 `x`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.py#L156)

<a id="body-616bdac4a39571"></a> 构造测试 tensor，数据分布或初值取 `zeros_like`。 规模或参照对象 `x`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.py#L79)

<a id="body-354180579da1e5"></a> 构造测试 tensor，数据分布或初值取 `zeros_like`。 规模或参照对象 `x`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/relu/relu.py#L77)

<a id="body-69fb5071f8abcc"></a> 构造测试 tensor，数据分布或初值取 `zeros_like`。 规模或参照对象 `x`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.py#L78)

<a id="body-96bfa187e2bef9"></a> 构造测试 tensor，数据分布或初值取 `zeros_like`。 规模或参照对象 `x`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.py#L79)

<a id="body-83de8ca72edacd"></a> 构造测试 tensor，数据分布或初值取 `zeros_like`。 规模或参照对象 `x`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sigmoid/sigmoid.py#L77)

<a id="body-8fb18d6539b6ae"></a> 构造测试 tensor，数据分布或初值取 `zeros`。 规模或参照对象 `(N, K)`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.py#L80)

<a id="body-105210f2b3fd5c"></a> 构造测试 tensor，数据分布或初值取 `zeros`。 规模或参照对象 `(N, K)`。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.py#L89)

<a id="body-6d9ef5daac7644"></a> 等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/repro_tma_load_ok.py#L33)

<a id="body-70be8f5a72e24c"></a> 等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/repro_tma_load_fail.py#L51)

<a id="body-cd727049ba8e19"></a> 等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/repro_tma_store_ok.py#L30)

<a id="body-55b8dd0039101f"></a> `Model.forward`。构造测试 tensor，数据分布或初值取 `empty`。 规模或参照对象 `tensor.numel() * dist.get_world_size(group)`。 显式属性 `dtype`=`tensor.dtype`, `device`=`tensor.device`。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/atrex-gpu-gateway/scripts/collectives/allgather.py#L10)

<a id="body-9a20d37e372dda"></a> `Model.forward`。构造测试 tensor，数据分布或初值取 `empty`。 规模或参照对象 `tensor.numel() // dist.get_world_size(group)`。 显式属性 `dtype`=`tensor.dtype`, `device`=`tensor.device`。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/atrex-gpu-gateway/scripts/collectives/reduce_scatter.py#L10)

<a id="body-cc94753d7921f8"></a> `SymmBuffer.__init__`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/mega/__init__.py#L52)

<a id="body-5e8a7daacf4a40"></a> `TritonAutotuneWorker.run_task`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/ray/_autotune_worker.py#L105)

<a id="body-06564bcf01f44c"></a> `_drive.sync`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/drivers/profile_driver.py#L202)

<a id="body-35b1f1b1fe1ae1"></a> `bench_native`。创建 CUDA 事件。 显式属性 `enable_timing`=`True`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L154)

<a id="body-042587709cd8b9"></a> `bench_native`。创建 CUDA 事件。 显式属性 `enable_timing`=`True`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L155)

<a id="body-f374a9fb89a8ef"></a> `bench_native`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L132)

<a id="body-21303ee681ec2f"></a> `bench_native`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L145)

<a id="body-0adc2f3bd104e7"></a> `bench_native`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L151)

<a id="body-9d777cacb4ee96"></a> `bench_native`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L162)

<a id="body-52e5e12b43e039"></a> `bench_nccl`。创建 CUDA 事件。 显式属性 `enable_timing`=`True`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L201)

<a id="body-23e1f56efd1a62"></a> `bench_nccl`。创建 CUDA 事件。 显式属性 `enable_timing`=`True`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L202)

<a id="body-0009c12d87964e"></a> `bench_nccl`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L192)

<a id="body-4484a46032bdfd"></a> `bench_nccl`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L198)

<a id="body-ced73cc4560118"></a> `bench_nccl`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L208)

<a id="body-797f4510674ab0"></a> `benchmark_memory`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/benchmark.py#L261)

<a id="body-e25eb3afb09aac"></a> `benchmark_memory`。等待目标设备先前提交的工作完成。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/benchmark.py#L263)

<a id="body-7f0d70a079af50"></a> `get_data_flashinfer`。构造测试 tensor，数据分布或初值取 `randn`。 规模或参照对象 `num_experts, hidden_dim`。 显式属性 `device`=`'cuda'`, `dtype`=`torch.bfloat16`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_router_gemm.py#L25)

<a id="body-88d680d4af4202"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `bfloat16_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp32out.cu#L97)

<a id="body-20a7072cd698d5"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `bfloat16_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L149)

<a id="body-1467b012797463"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `bfloat16_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L149)

<a id="body-aa3e5a0846a013"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp32out.cu#L89)

<a id="body-0401aa039d1d92"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L132)

<a id="body-d31edeb5f9b6ee"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L132)

<a id="body-6674f063a250c8"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `void`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L157)

<a id="body-dd0403af4e8f62"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `void`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L157)

<a id="body-2368df3e5e03a9"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L140)

<a id="body-94d494da235900"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `bfloat16_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L140)

<a id="body-edd824488eb861"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp32out.cu#L73)

<a id="body-0aeeba01c8a2f1"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L99)

<a id="body-695034324778a6"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L99)

<a id="body-3ca45d346f2436"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `half_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp32out.cu#L81)

<a id="body-5b208159dcf162"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `half_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L116)

<a id="body-eaf35e62142a86"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `half_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L116)

<a id="body-fcce3b3adfdcd6"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L124)

<a id="body-6fb9aa862b7b51"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L124)

<a id="body-0b37ca29bd9d8b"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `void`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L107)

<a id="body-1fe1c74a5065ec"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `half_t`, `void`, `float`, `float`, `half_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L107)

<a id="body-6d5e365ce0c500"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `tfloat32_t`, `tfloat32_t`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp32out.cu#L57)

<a id="body-398c3b259f534e"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `tfloat32_t`, `tfloat32_t`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L66)

<a id="body-37e29277cf64b1"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `tfloat32_t`, `tfloat32_t`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L66)

<a id="body-90328cf5bd2adf"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `tfloat32_t`, `tfloat32_t`, `tfloat32_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp32out.cu#L65)

<a id="body-0a736cde00cb3c"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `tfloat32_t`, `tfloat32_t`, `tfloat32_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L83)

<a id="body-17da5ea448c7dc"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `tfloat32_t`, `tfloat32_t`, `tfloat32_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L83)

<a id="body-e7b308bde8594e"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `tfloat32_t`, `tfloat32_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L74)

<a id="body-711e2590c3fab4"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `tfloat32_t`, `tfloat32_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L74)

<a id="body-8dbf7009db38d0"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `tfloat32_t`, `tfloat32_t`, `void`, `float`, `float`, `tfloat32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp32out.cu#L90)

<a id="body-236ac78973eddb"></a> `initialize_gemm_reference_operations_fp32out`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `tfloat32_t`, `tfloat32_t`, `void`, `float`, `float`, `tfloat32_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp32out.cu#L90)

<a id="body-1d14767ec62403"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `int8_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L177)

<a id="body-90772658d17079"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `int8_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L342)

<a id="body-b25234efec00a6"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `int8_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L342)

<a id="body-558ba9f784c397"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `int8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L163)

<a id="body-ed36cf6f1c44ee"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `int8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L310)

<a id="body-c31fd5d482dd62"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `int8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L310)

<a id="body-ba8c5765f301bc"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `int8_t`, `void`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L349)

<a id="body-e84979db0db46d"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `int8_t`, `void`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L349)

<a id="body-b4b89a5d4a7158"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `int8_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L317)

<a id="body-8d7d4c0084a2a2"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `int8_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L317)

<a id="body-568cbf5ff778f9"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `uint8_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L184)

<a id="body-5c03b6b7642438"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `uint8_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L358)

<a id="body-cd0a508380f2b1"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `uint8_t`, `bfloat16_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L358)

<a id="body-c1363decfd50a2"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `uint8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L170)

<a id="body-9ab77d5c399819"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `uint8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L326)

<a id="body-0d4834a8c9a742"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `uint8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L326)

<a id="body-d68df9bf16f958"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `uint8_t`, `void`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L365)

<a id="body-9d51c33ef79042"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `uint8_t`, `void`, `float`, `float`, `bfloat16_t`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L365)

<a id="body-a9b0432ff0ca6c"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `uint8_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L333)

<a id="body-d600c9022860ad"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `bfloat16_t`, `uint8_t`, `void`, `float`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L333)

<a id="body-c7bea7d8877533"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L92)

<a id="body-ce3e5c9ac43c08"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L147)

<a id="body-807ea35d68a4cd"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `float`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L147)

<a id="body-5747338a4e6e9e"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/gemm_fp_mixed_input.cu#L120)

<a id="body-0d9bb9864c21a1"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/gemm_fp_mixed_input.cu#L212)

<a id="body-5172104e13edf3"></a> `initialize_gemm_reference_operations_fp_mixed_input`。在数值参考库的 manifest 中注册该乘法组合。静态选择的类型、选项或 scale 向量参数按该版模板顺序是 `half_t`, `int8_t`, `half_t`, `float`；作为 oracle 的计算与目标 kernel 的实现分别选择。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/reference/gemm_fp_mixed_input.cu#L212)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
