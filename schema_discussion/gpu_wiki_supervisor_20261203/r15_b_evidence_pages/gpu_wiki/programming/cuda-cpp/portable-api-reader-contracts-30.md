# PORTABLE · 读具名调用的输入（30）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-ed99fbbd874070"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `group=self._group`。 [test_trtllm_mnnvl_allreduce_custom_comm.py 第 64 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce_custom_comm.py#L64)

<a id="read-b7626207285ec2"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `use_comm_stream=False`。 [test_mega_moe.py 第 228 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_mega_moe.py#L228)

<a id="read-855605d8682d3e"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_mega_moe.py 第 140 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_mega_moe.py#L140)

<a id="read-c03105c6e68c94"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_mega_moe.py 第 270 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_mega_moe.py#L270)

<a id="read-29856803deaccf"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [bench_gemma_ar_fusion.py 第 155 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gemma_ar_fusion.py#L155)

<a id="read-a10421a5aa6f28"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [bench_gemma_ar_fusion.py 第 167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gemma_ar_fusion.py#L167)

<a id="read-6d4c165d7e9ee9"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [bench_gemma_ar_fusion.py 第 178 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gemma_ar_fusion.py#L178)

<a id="read-3d784bb341264e"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [dist.py 第 74 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/utils/dist.py#L74)

<a id="read-f1287da9147854"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_ht.py 第 513 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/test_ht.py#L513)

<a id="read-00d42f02583a25"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_dist_all.py 第 169 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_dist_all.py#L169)

<a id="read-2f45acc19e4812"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [smoke_nccl_ep.py 第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/smoke_nccl_ep.py#L99)

<a id="read-c0f96728752ecc"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [smoke_nixl_ep.py 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/smoke_nixl_ep.py#L103)

<a id="read-d6289ea792d33c"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 94 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L94)

<a id="read-1b1b9b6f0804ae"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 102 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L102)

<a id="read-c3aa3e2544302a"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 133 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L133)

<a id="read-fca4dd28c85d74"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 137 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L137)

<a id="read-886a0d26218f29"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L141)

<a id="read-9ea443d9722564"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 147 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L147)

<a id="read-94e778e6b61031"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 150 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L150)

<a id="read-4d3e948c627aa2"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 157 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L157)

<a id="read-9d483bb7cfb653"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 177 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L177)

<a id="read-fafcb9ddef2197"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 530 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L530)

<a id="read-3dfbdfbec2662e"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 533 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L533)

<a id="read-caee5275c8b148"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 627 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L627)

<a id="read-7d14a512d1abe8"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 651 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L651)

<a id="read-301b670338afd5"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 679 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L679)

<a id="read-ef58693d7fd295"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 695 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L695)

<a id="read-3b8b33b00230d5"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 704 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L704)

<a id="read-6d7a27c9768048"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [benchmark_fuse_allreduce_rmsnorm.py 第 707 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/fuse_allreduce_rmsorm/benchmark_fuse_allreduce_rmsnorm.py#L707)

<a id="read-d65664e57f07e8"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_create_ipc_buffer.py 第 33 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_create_ipc_buffer.py#L33)

<a id="read-cb19c3a09b7467"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_create_ipc_buffer.py 第 40 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_create_ipc_buffer.py#L40)

<a id="read-923ecd49beab7c"></a> `dist.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_create_ipc_buffer.py 第 60 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_create_ipc_buffer.py#L60)

<a id="read-c4110ebfb703e2"></a> `ep_buffer.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `use_comm_stream=False`。 [test_mega_moe.py 第 228 行](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_mega_moe.py#L228)

<a id="read-5ebac01fcf225d"></a> `flashinfer.triton.sm_constraint_gemm.gemm`。按所选 MMA atom 对分片的 A/B/C 执行乘加。实际传入 `a, b.T, c=c0, alpha=alpha, beta=beta`。 [test_sm_constraint_gemm.py 第 57 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_sm_constraint_gemm.py#L57)

<a id="read-78e47eea5430f2"></a> `group.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_ht.py 第 157 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/test_ht.py#L157)

<a id="read-01c0361f1cc9e4"></a> `group.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_ht.py 第 332 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/test_ht.py#L332)

<a id="read-2c3d13e1f85b9e"></a> `group.barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。本调用没有显式数据实参。 [test_ht.py 第 335 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/test_ht.py#L335)

<a id="read-103fd637add884"></a> `is_specialized`。此处 `is_specialized` 的定义为 `true`。常数只在当前模板、文件和编译条件中有效。 [3.0_migration_guide.rst 第 275 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/3.0_migration_guide.rst#L275)

<a id="read-845ce1df3279fb"></a> `items`。此处 `items` 的定义为 `12`。常数只在当前模板、文件和编译条件中有效。 [device_scope.rst 第 456 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L456)

<a id="read-f72a8d5f175dea"></a> `items`。此处 `items` 的定义为 `14`。常数只在当前模板、文件和编译条件中有效。 [tuning.rst 第 599 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/tuning.rst#L599)

<a id="read-277025bbe055ab"></a> `items`。此处 `items` 的定义为 `16`。常数只在当前模板、文件和编译条件中有效。 [device_scope.rst 第 444 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L444)

<a id="read-21ff3a373b8692"></a> `items`。此处 `items` 的定义为 `20`。常数只在当前模板、文件和编译条件中有效。 [device_scope.rst 第 450 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cub/developer/device_scope.rst#L450)

<a id="read-73b72dd64a8a8b"></a> `ncclAllGather`。将每个 rank 的输入按 rank 次序汇集到各接收缓冲。实际传入 `const void* sendbuff, void* recvbuff, size_t sendcount, ncclDataType_t datatype, ncclComm_t comm, cudaStream_t stream`。 [collectives.cc 第 86 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L86)

<a id="read-0314ccd56a6f3d"></a> `ncclAllReduce`。跨参与 rank 对相同元素做归约，并让每 rank 收到结果。实际传入 `const void* sendbuff, void* recvbuff, size_t count, ncclDataType_t datatype, ncclRedOp_t op, ncclComm* comm, cudaStream_t stream`。 [collectives.cc 第 113 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/collectives.cc#L113)

<a id="read-176fd9d22559b1"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&allHandles, (size_t)comm->nRanks * NCCL_NET_HANDLE_MAXSIZE`。 [gin_host.cc 第 174 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L174)

<a id="read-37cd30004678dd"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&args, 1`。 [bootstrap.cc 第 412 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L412)

<a id="read-9a3c0e4f1bbebf"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&argsInfo, 1`。 [argcheck.cc 第 199 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/argcheck.cc#L199)

<a id="read-dc44746e2dd661"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&asyncOp, 1`。 [proxy.cc 第 1589 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1589)

<a id="read-4afc16ffbcb8db"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&asyncOp->reqBuff, asyncOp->reqSize`。 [proxy.cc 第 1597 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1597)

<a id="read-ec4e90f07b9940"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&asyncOp->respBuff, asyncOp->respSize`。 [proxy.cc 第 1604 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1604)

<a id="read-60aa5ae7b9aa95"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&auxCommRanks, maxCommSize`。 [client_support.cc 第 1043 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1043)

<a id="read-8936231882a973"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&auxComms, commsData->nComms`。 [client_support.cc 第 1031 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1031)

<a id="read-889265b712c0ba"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&auxPeersBuf, nPeersMissing`。 [client_support.cc 第 1287 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1287)

<a id="read-cdfbd639d21ba2"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&auxPeersBuf, nRasDeadPeers`。 [client_support.cc 第 1350 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1350)

<a id="read-39e26ef3b7a1cd"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&auxRasPeers, nRasPeers`。 [client_support.cc 第 658 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L658)

<a id="read-55cc70189140ec"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&batchParams, 3`。 [rma_proxy_launch.cc 第 300 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L300)

<a id="read-afeac3c4dda621"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&batchParams, opsPerTask * nRmaTasksProxy`。 [rma_proxy_launch.cc 第 178 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L178)

<a id="read-d38a42b31181d1"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&batchParams, task->npeers`。 [rma_proxy_launch.cc 第 284 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L284)

<a id="read-a0057c4ac20e85"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&bufInfo, comm->nRanks * 2`。 [argcheck.cc 第 71 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/argcheck.cc#L71)

<a id="read-429339aa9f177a"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&channel->collnetPeers, 1`。 [channel.cc 第 134 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L134)

<a id="read-db23cb021b5ec2"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&channel->devPeersHostPtr, nPeers`。 [channel.cc 第 48 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L48)

<a id="read-e96c1df589bfc0"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&channel->nvlsPeers, nvlsRanks`。 [channel.cc 第 94 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L94)

<a id="read-6f58178a38a2a5"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&client, 1`。 [client_support.cc 第 227 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L227)

<a id="read-9d8f440ff028f6"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&coll, 1`。 [collectives.cc 第 73 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L73)

<a id="read-d69efaa357c07e"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&coll->fwdConns, nRasConns`。 [collectives.cc 第 81 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L81)

<a id="read-407c811697d501"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&collOpCounts, comm->commNRanks`。 [client_support.cc 第 1467 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1467)

<a id="read-c7dbc13b55bc9d"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&config_v10, 1`。 [net_v10.cc 第 80 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/net/net_v10.cc#L80)

<a id="read-1c34a1ed5acf66"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&conn, 1`。 [rasnet.cc 第 58 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/rasnet.cc#L58)

<a id="read-14597e3b335d96"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&desc, 1`。 [rma_proxy_launch.cc 第 200 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L200)

<a id="read-77562d2b73468d"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&desc, 1`。 [rma_proxy_launch.cc 第 301 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L301)

<a id="read-de501b47e15aad"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&domains, system->nodes[GPU].count`。 [paths.cc 第 831 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L831)

<a id="read-262cb7f833a32e"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&ex, 1`。 [proxy.cc 第 96 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L96)

<a id="read-c090b8aa1e23ed"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&ginCommCountHandles, comm->nRanks`。 [gin_host.cc 第 157 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L157)

<a id="read-f5198fc196e81b"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&ginStateDevComm, 1`。 [gin_host.cc 第 259 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L259)

<a id="read-01d234d86f5345"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&handles, comm->nRanks`。 [gin_host.cc 第 175 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L175)

<a id="read-4b444de46d88d1"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&heads, localRanks`。 [connect.cc 第 182 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L182)

<a id="read-4efb5f733dc922"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&ids, system->nodes[GPU].count`。 [paths.cc 第 832 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L832)

<a id="read-249f6b7d41fb1b"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&job, 1`。 [group.cc 第 690 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L690)

<a id="read-f421791f5f6a81"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&link->conns, 1`。 [peers.cc 第 693 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L693)

<a id="read-1190281d7fcf95"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&linkConn, 1`。 [rasnet.cc 第 1307 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/rasnet.cc#L1307)

<a id="read-ec0eef709c43c8"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&linkConn, 1`。 [rasnet.cc 第 1450 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/rasnet.cc#L1450)

<a id="read-de0ba9aa1ded1b"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&listenSock, 1`。 [bootstrap.cc 第 407 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L407)

<a id="read-0e72cda67f9ba4"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&localRanks, comm->nRanks`。 [topo.cc 第 1629 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1629)

<a id="read-523f621888ae98"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&md, 1`。 [gdrwrap.h 第 246 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/gdrwrap.h#L246)

<a id="read-fd2b665dd30d74"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&mem, nLocalRanks * xmlMemSize(NCCL_TOPO_XML_MAX_NODES)`。 [topo.cc 第 1638 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1638)

<a id="read-b05ff5597a5cab"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&mem, xmlMemSize(maxNodes)`。 [xml.h 第 75 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L75)

<a id="read-1a79db2f5d92c2"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&ncStr, strlen(str)+1`。 [topo.cc 第 1138 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L1138)

<a id="read-712332ede7d96a"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&ncclIbDevs[ncclNIbDevs].pciPath, PATH_MAX`。 [init.cc 第 371 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L371)

<a id="read-3a8798de77ad2d"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&netCommConfig, 1`。 [init.cc 第 450 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L450)

<a id="read-8d83c6357320c7"></a> `ncclCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实际传入 `&newPeers, nNewPeers`。 [peers.cc 第 858 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L858)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
