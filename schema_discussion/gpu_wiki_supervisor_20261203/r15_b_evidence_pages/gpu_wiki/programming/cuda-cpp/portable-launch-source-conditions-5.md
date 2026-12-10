# PORTABLE · 实际启动几何（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9f7a42a56e302"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L516)

<a id="rule-fc45b9694b7df"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L535)

<a id="rule-3a4f8fb6eb9f1"></a> `device_nhwc_pooling`。启动 `pooling_nhwc_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L552)

<a id="rule-6faa544b73376"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element1_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L389)

<a id="rule-3d2fb82c9223c"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element1_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L397)

<a id="rule-67fa05f677b8e"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element1_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L389)

<a id="rule-7efa63e4aa97d"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element1_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L397)

<a id="rule-2551a676a036d"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L456)

<a id="rule-51319dc451192"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L464)

<a id="rule-640b786ca4ca2"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L474)

<a id="rule-a7cb41c7dfdc6"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_nhwc_pooling.h#L482)

<a id="rule-c995a350c3834"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L456)

<a id="rule-e71bcc2c06ef5"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L464)

<a id="rule-d9129b02cf487"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L474)

<a id="rule-9cf16a3055deb"></a> `device_nhwc_pooling`。启动 `pooling_nxhTo1x1_element2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_nhwc_pooling.h#L482)

<a id="rule-1c62eced015fc"></a> `task_fence`。启动 `print`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `8, 4, 0, stream2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/freeze/task_fence.cu#L65)

<a id="rule-12bd169ba570f"></a> `task_fence`。启动 `print`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `8, 4, 0, stream2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/freeze/task_fence.cu#L81)

<a id="rule-46a26747bae4a"></a> `freeze`。启动 `print`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `8, 4, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/freeze/freeze.cu#L64)

<a id="rule-dbb74eaa3f649"></a> `test_backend`。启动 `probe_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/test_backend.cu#L133)

<a id="rule-9075b79d2daf7"></a> `cudnn_sdpa_kernel_launcher`。启动 `qkv_tma_setup_decode`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L1066)

<a id="rule-d3feed31980bf"></a> `cudnn_sdpa_kernel_launcher`。启动 `qkv_tma_setup_prefill`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, raw_stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L702)

<a id="rule-1a7be5f92aff4"></a> `quantization`。启动 `quantizedKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L50)

<a id="rule-75b685bba59e6"></a> `quantization`。启动 `quantizedKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L53)

<a id="rule-0f447d6b05fc9"></a> `08-cub-reduce`。启动 `reduce`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, BLOCK_SIZE, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/08-cub-reduce.cu#L77)

<a id="rule-c5610d92cacbb"></a> `08-cub-reduce`。启动 `reduce`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `num_blocks, BLOCK_SIZE, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/08-cub-reduce.cu#L74)

<a id="rule-769338d02002a"></a> `relu`。启动 `relu_f16_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L141)

<a id="rule-0849cc1e2462e"></a> `relu`。启动 `relu_f16_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L151)

<a id="rule-a5453bdec454b"></a> `relu`。启动 `relu_f16x2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L171)

<a id="rule-5a6f64f6ee1b9"></a> `relu`。启动 `relu_f16x2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L181)

<a id="rule-cdce109a3eea0"></a> `relu`。启动 `relu_f16x8_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L201)

<a id="rule-cd1fdc7df0b44"></a> `relu`。启动 `relu_f16x8_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L211)

<a id="rule-1b38139e166ba"></a> `relu`。启动 `relu_f16x8_pack_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L231)

<a id="rule-fceb3c4d8c0e6"></a> `relu`。启动 `relu_f16x8_pack_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L241)

<a id="rule-974cadc5e580b"></a> `device_rmsnorm`。启动 `rmsnorm_twoPassAlgo_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_rmsnorm.h#L175)

<a id="rule-3a430c2064312"></a> `device_rmsnorm`。启动 `rmsnorm_twoPassAlgo_e1`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_rmsnorm.h#L175)

<a id="rule-5bddd41b1b665"></a> `device_rmsnorm`。启动 `rmsnorm_twoPassAlgo_e8`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_rmsnorm.h#L170)

<a id="rule-ccccabffaa663"></a> `device_rmsnorm`。启动 `rmsnorm_twoPassAlgo_e8`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_rmsnorm.h#L170)

<a id="rule-6daf5a7bdad6b"></a> `rope`。启动 `rope_f32_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/rope.cu#L88)

<a id="rule-11430bf7e11af"></a> `rope`。启动 `rope_f32_v2_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/rope.cu#L100)

<a id="rule-89f3b4d73cebf"></a> `rope`。启动 `rope_f32x4_pack_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/rope.cu#L112)

<a id="rule-1796e6e4e61db"></a> `scal`。启动 `scal`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/scal.cu#L52)

<a id="rule-34e4dcf001b20"></a> `04-fibonacci-run_once`。启动 `set`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/04-fibonacci-run_once.cu#L53)

<a id="rule-845f6749922b2"></a> `04-fibonacci`。启动 `set`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/04-fibonacci.cu#L50)

<a id="rule-a6b7f75474657"></a> `data_from_device`。启动 `setup_vectors`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/data_from_device.cu#L53)

<a id="rule-3474a7be29524"></a> `data_from_device_2`。启动 `setup_vectors`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/data_from_device_2.cu#L56)

<a id="rule-1a4cb7a256b60"></a> `graph_use_device_data`。启动 `setup_vectors`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 16`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/graph_use_device_data.cu#L55)

<a id="rule-d8b9859567c9b"></a> `data_from_device_wb`。启动 `setup`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/data_from_device_wb.cu#L58)

<a id="rule-4d2e4ace605f8"></a> `sgemm`。启动 `sgemm_naive_f32_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm.cu#L531)

<a id="rule-a189a91289f12"></a> `sgemv`。启动 `sgemv_k128_f32x4_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemv/sgemv.cu#L169)

<a id="rule-c429b8c0e7f63"></a> `sgemv`。启动 `sgemv_k32_f32_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemv/sgemv.cu#L149)

<a id="rule-90eac4bc81146"></a> `main`。启动 `simpleAllReduceKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `NCCL_DEVICE_CTA_COUNT, NCCL_DEVICE_THREADS_PER_CTA, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/01_allreduce_lsa/main.cu#L216)

<a id="rule-5c6c2a1e32508"></a> `mix_stream_and_graph_2`。启动 `slice_add`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `16, 128, 0, stream2`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/mix_stream_and_graph_2.cu#L94)

<a id="rule-c0ead21a83836"></a> `hybridep_adapter`。启动 `sparse_to_dense_prob_combine_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_size, block_size, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybridep_adapter.cu#L162)

<a id="rule-e6f7a051edfa1"></a> `hybridep_adapter`。启动 `sparse_to_dense_prob_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_size, block_size, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybridep_adapter.cu#L105)

<a id="rule-a838b7f3fad71"></a> `05-stencil2d-places`。启动 `stencil2D_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `32, 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/05-stencil2d-places.cu#L81)

<a id="rule-5aaf8403095f0"></a> `05-stencil-places`。启动 `stencil_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `32, 128, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/05-stencil-places.cu#L68)

<a id="rule-a8a18bb1e4a42"></a> `example`。启动 `sumKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `num_blocks, block_size`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/examples/basic/example.cu#L68)

<a id="rule-2c2f8283c6f48"></a> `kernel_chain`。启动 `swap_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `4, 16, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/stress/kernel_chain.cu#L61)

<a id="rule-60628cc24b891"></a> `kernel_chain`。启动 `swap_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `4, 16, 0, s`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/stress/kernel_chain.cu#L64)

<a id="rule-015f9ddcf67d6"></a> `nixl_gpunetio_stream_test`。启动 `target_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, TRANSFER_NUM_BUFFER, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/gpunetio/nixl_gpunetio_stream_test.cu#L89)

<a id="rule-632b4a9caa34a"></a> `functional`。启动 `test::core::kernel::binary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L131)

<a id="rule-7973238435873"></a> `functional`。启动 `test::core::kernel::binary_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(1,1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L131)

<a id="rule-cc98f81964360"></a> `batched_gemv`。启动 `test::gemm::threadblock::batched_gemv_threadblock_test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L205)

<a id="rule-6f3ec41acd790"></a> `batched_gemv`。启动 `test::gemm::threadblock::batched_gemv_threadblock_test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L205)

<a id="rule-90d7b40661289"></a> `catch2_test_integer_utils`。启动 `test_float_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `cuda::ceil_div(num_items, 256), 256`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L134)

<a id="rule-500cac441f1ee"></a> `catch2_test_integer_utils`。启动 `test_float_special_values_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L137)

<a id="rule-106f19bd12f6b"></a> `annotated_ptr.createpolicy.pass`。启动 `test_fraction`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.createpolicy.pass.cpp#L140)

<a id="rule-3f04ffa45c9d6"></a> `catch2_test_integer_utils`。启动 `test_int_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `cuda::ceil_div(num_items, 256), 256`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L118)

<a id="rule-fc2f453928bf6"></a> `catch2_test_integer_utils`。启动 `test_int_special_values_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L121)

<a id="rule-5cedfb09f6a1f"></a> `catch2_test_iterator`。启动 `test_iterator_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_iterator.cu#L76)

<a id="rule-e218e0cee066c"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/extents/no_unique_address.pass.cpp#L40)

<a id="rule-dc9082f9d64cb"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/extents/no_unique_address.pass.cpp#L47)

<a id="rule-6e6e10aa49ebf"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/extents/no_unique_address.pass.cpp#L54)

<a id="rule-ebdda167491d8"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/extents/no_unique_address.pass.cpp#L61)

<a id="rule-fbf5c21bf2095"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_left/no_unique_address.pass.cpp#L40)

<a id="rule-7d4f872c27f5a"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_left/no_unique_address.pass.cpp#L48)

<a id="rule-346f6dbc35663"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_left/no_unique_address.pass.cpp#L56)

<a id="rule-82ce21e0b34fa"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_left/no_unique_address.pass.cpp#L64)

<a id="rule-6d2ccef53b391"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_right/no_unique_address.pass.cpp#L40)

<a id="rule-93d2f66c90f96"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_right/no_unique_address.pass.cpp#L48)

<a id="rule-35bcf5c74fe12"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_right/no_unique_address.pass.cpp#L56)

<a id="rule-70ba6d7eb9902"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_right/no_unique_address.pass.cpp#L64)

<a id="rule-0bdaad4228563"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_stride/no_unique_address.pass.cpp#L61)

<a id="rule-bd63c79b333dc"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_stride/no_unique_address.pass.cpp#L70)

<a id="rule-bdff355523cb6"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_stride/no_unique_address.pass.cpp#L79)

<a id="rule-850e20f8208b5"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_stride/no_unique_address.pass.cpp#L88)

<a id="rule-7a476bec56f54"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_stride/no_unique_address.pass.cpp#L97)

<a id="rule-d0bd0ee39664a"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/mdspan/no_unique_address.pass.cpp#L44)

<a id="rule-d323e77defb33"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/mdspan/no_unique_address.pass.cpp#L51)

<a id="rule-66c631668f31a"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/mdspan/no_unique_address.pass.cpp#L58)

<a id="rule-f3ea65e672be2"></a> `no_unique_address.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/mdspan/no_unique_address.pass.cpp#L65)

<a id="rule-c5447f07ce96c"></a> `align_down.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/align_down.pass.cpp#L62)

<a id="rule-12f0fd82e080a"></a> `align_up.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/align_up.pass.cpp#L61)

<a id="rule-fdaabe8ad8c72"></a> `ptr_rebind.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/ptr_rebind.pass.cpp#L47)

<a id="rule-49636be2aac2b"></a> `lane_mask.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L284)

<a id="rule-0c63b79781a0b"></a> `warp_match.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_match.pass.cpp#L50)

<a id="rule-99d4dc21f0b66"></a> `warp_shuffle.pass`。启动 `test_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 32`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_shuffle.pass.cpp#L132)

<a id="rule-3544cfba7ee95"></a> `annotated_ptr.createpolicy.pass`。启动 `test_range_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr.createpolicy.pass.cpp#L103)

<a id="rule-10ad0dcf8f5bc"></a> `nop`。启动 `test`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1,1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/cmake/nop.cu#L47)

<a id="rule-8c14c55783907"></a> `nop`。启动 `test`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1,1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/cmake/nop.cu#L47)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
