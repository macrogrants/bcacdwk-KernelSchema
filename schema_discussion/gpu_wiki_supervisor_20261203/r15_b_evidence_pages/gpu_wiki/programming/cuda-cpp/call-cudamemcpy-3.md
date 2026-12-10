# cudaMemcpy · 调用时的参数与作用域（3）

API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ccd643d5bf5caa"></a> `XQAKernelFullHasher`：目标为 `&ret`，源为 `pVar`，字节为 `size`，方向为 `cudaMemcpyDeviceToHost`。 [decoder_impl_common.h 第 202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/decoder_impl_common.h#L202)

<a id="args-5599f21fb7b36c"></a> `__align__`：目标为 `&result`，源为 `d_y`，字节为 `sizeof(float)`，方向为 `cudaMemcpyDeviceToHost`。 [notes-v2.cu 第 2737 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2737)

<a id="args-a8050b09459221"></a> `__align__`：目标为 `d_a`，源为 `h_a`，字节为 `(size_t)M * K * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3291 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3291)

<a id="args-08e26475c123cb"></a> `__align__`：目标为 `d_a`，源为 `h_a`，字节为 `(size_t)M * K16 * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3346 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3346)

<a id="args-6db43abbed9ded"></a> `__align__`：目标为 `d_a`，源为 `h_a`，字节为 `(size_t)N * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 2727 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2727)

<a id="args-79663ba05c3fc9"></a> `__align__`：目标为 `d_a`，源为 `h_a`，字节为 `size_a`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3388 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3388)

<a id="args-98ef0f0d569880"></a> `__align__`：目标为 `d_b`，源为 `h_b`，字节为 `(size_t)N * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 2768 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2768)

<a id="args-b5c4fcc6c9bf28"></a> `__align__`：目标为 `d_b`，源为 `h_b`，字节为 `size_b`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3389 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3389)

<a id="args-a14c9de6875572"></a> `__align__`：目标为 `d_b_t`，源为 `h_b_t`，字节为 `size_b_t`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3476 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3476)

<a id="args-7c4c902032fe1d"></a> `__align__`：目标为 `d_idx`，源为 `h_idx`，字节为 `(size_t)N * sizeof(int)`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 2905 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2905)

<a id="args-609c47df879f68"></a> `__align__`：目标为 `d_k`，源为 `h_k`，字节为 `sz`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3696 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3696)

<a id="args-daef19aa11de50"></a> `__align__`：目标为 `d_q`，源为 `h_q`，字节为 `sz`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3695 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3695)

<a id="args-bb462856313078"></a> `__align__`：目标为 `d_v`，源为 `h_v`，字节为 `sz`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3697 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3697)

<a id="args-ebf3c0fcc99f88"></a> `__align__`：目标为 `d_x`，源为 `h_x`，字节为 `(size_t)K * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3292 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3292)

<a id="args-205b47650e69eb"></a> `__align__`：目标为 `d_x`，源为 `h_x`，字节为 `(size_t)K16 * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3347 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3347)

<a id="args-ae88117a7f6007"></a> `__align__`：目标为 `d_x`，源为 `h_x`，字节为 `(size_t)N * K * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3022 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3022)

<a id="args-b792caf699afb9"></a> `__align__`：目标为 `d_x`，源为 `h_x`，字节为 `(size_t)N * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 2810 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2810)

<a id="args-54f96e9c9ce8cc"></a> `__align__`：目标为 `d_x`，源为 `h_x`，字节为 `size`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3152 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3152)

<a id="args-9e4b9c750669c4"></a> `__align__`：目标为 `d_x`，源为 `h_x`，字节为 `size_in`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 3198 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3198)

<a id="args-3d354dd1860a74"></a> `__align__`：目标为 `h_c`，源为 `d_c`，字节为 `(size_t)N * sizeof(float)`，方向为 `cudaMemcpyDeviceToHost`。 [notes-v2.cu 第 2867 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2867)

<a id="args-037c3aea4d9a4d"></a> `__align__`：目标为 `h_c`，源为 `d_c`，字节为 `size_c`，方向为 `cudaMemcpyDeviceToHost`。 [notes-v2.cu 第 3411 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3411)

<a id="args-41331884e4ab7d"></a> `__align__`：目标为 `h_c_ref`，源为 `d_c`，字节为 `size_c`，方向为 `cudaMemcpyDeviceToHost`。 [notes-v2.cu 第 3397 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3397)

<a id="args-c43a64f96d12aa"></a> `__align__`：目标为 `h_hist`，源为 `d_hist`，字节为 `BINS * sizeof(int)`，方向为 `cudaMemcpyDeviceToHost`。 [notes-v2.cu 第 2913 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2913)

<a id="args-a073dd97532e3e"></a> `__align__`：目标为 `h_o`，源为 `d_o`，字节为 `sz`，方向为 `cudaMemcpyDeviceToHost`。 [notes-v2.cu 第 3729 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3729)

<a id="args-213d7808b6e075"></a> `__align__`：目标为 `h_y`，源为 `d_y`，字节为 `(size_t)M * sizeof(float)`，方向为 `cudaMemcpyDeviceToHost`。 [notes-v2.cu 第 3301 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3301)

<a id="args-3dce833a11ac4b"></a> `__align__`：目标为 `h_y`，源为 `d_y`，字节为 `(size_t)N * K * sizeof(float)`，方向为 `cudaMemcpyDeviceToHost`。 [notes-v2.cu 第 3031 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3031)

<a id="args-ba1a49cf1c1ae5"></a> `__align__`：目标为 `h_y`，源为 `d_y`，字节为 `(size_t)N * sizeof(float)`，方向为 `cudaMemcpyDeviceToHost`。 [notes-v2.cu 第 2818 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2818)

<a id="args-95db23c6607407"></a> `__align__`：目标为 `h_y`，源为 `d_y`，字节为 `size`，方向为 `cudaMemcpyDeviceToHost`。 [notes-v2.cu 第 3161 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3161)

<a id="args-1e3ac7ef050dd7"></a> `__align__`：目标为 `h_y`，源为 `d_y`，字节为 `size_out`，方向为 `cudaMemcpyDeviceToHost`。 [notes-v2.cu 第 3207 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L3207)

<a id="args-72fb43d7342e76"></a> `__align__`：目标为 `tma_map_d`，源为 `&tma_map_host`，字节为 `sizeof(CUtensorMap)`，方向为 `cudaMemcpyHostToDevice`。 [notes-v2.cu 第 2087 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2087)

<a id="args-b258a7e77f34a9"></a> `alternate(if TEST_COMPILER(NVRTC)) else // ^^^ TEST_COMPILER(NVRTC) ^^^`：目标为 `global_buffer`，源为 `host_buffer`，字节为 `buffer_size`，方向为 `cudaMemcpyHostToDevice`。 [pipeline_arrive_on.pass.cpp 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_arrive_on.pass.cpp#L183)

<a id="args-64365c71c846b6"></a> `ctxType`：目标为 `tgt`，源为 `src`，字节为 `sizeof(T) * size`，方向为 `cudaMemcpyDefault`。 [memoryUtils.cu 第 264 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L264)

<a id="args-87cd7c231ec199"></a> `ctxType`：目标为 `tgt`，源为 `src`，字节为 `sizeof(T) * size`，方向为 `cudaMemcpyDeviceToHost`。 [memoryUtils.cu 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L161)

<a id="args-cd5aefa60ab5d0"></a> `ctxType`：目标为 `tgt`，源为 `src`，字节为 `sizeof(T) * size`，方向为 `cudaMemcpyHostToDevice`。 [memoryUtils.cu 第 180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L180)

<a id="args-b0dff5df7d649d"></a> `cuda`：目标为 `h_data`，源为 `d_data`，字节为 `sizeof(T) * num_items`，方向为 `cudaMemcpyDeviceToHost`。 [test_util.h 第 1181 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_util.h#L1181)

<a id="args-1300b710c9b775"></a> `cuda`：目标为 `h_reference`，源为 `d_reference`，字节为 `sizeof(T) * num_items`，方向为 `cudaMemcpyDeviceToHost`。 [test_util.h 第 1224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_util.h#L1224)

<a id="args-a0441e051e1d3e"></a> `doca_gpu_dev_verbs_qp`：目标为 `&qp_gpu_h`，源为 `qp_gverbs->qp_gpu`，字节为 `sizeof(struct doca_gpu_dev_verbs_qp)`，方向为 `cudaMemcpyDeviceToHost`。 [doca_gpunetio.cpp 第 1173 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio.cpp#L1173)

<a id="args-6636720c0fca54"></a> `doca_gpu_dev_verbs_qp`：目标为 `qp->qp_gpu`，源为 `qp->qp_cpu`，字节为 `sizeof(struct doca_gpu_dev_verbs_qp)`，方向为 `cudaMemcpyHostToDevice`。 [doca_gpunetio.cpp 第 839 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio.cpp#L839)

<a id="args-4e2e41953538c9"></a> `doca_gpu_dev_verbs_qp`：目标为 `qp_gpu_ + i`，源为 `qp_list[i]->qp_gverbs->qp_cpu`，字节为 `sizeof(struct doca_gpu_dev_verbs_qp)`，方向为 `cudaMemcpyDefault`。 [doca_gpunetio_high_level.cpp 第 969 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio_high_level.cpp#L969)

<a id="args-241966e62658e8"></a> `doca_gpu_dev_verbs_qp`：目标为 `qp_gverbs->qp_gpu`，源为 `qp_gverbs->qp_cpu`，字节为 `sizeof(struct doca_gpu_dev_verbs_qp)`，方向为 `cudaMemcpyHostToDevice`。 [doca_gpunetio.cpp 第 1229 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio.cpp#L1229)

<a id="args-1da251f866053d"></a> `doca_gpu_verbs_qp`：目标为 `qp_gpus_d`，源为 `qp_gpus_h`，字节为 `sizeof(struct doca_gpu_dev_verbs_qp) * num_qps`，方向为 `cudaMemcpyHostToDevice`。 [doca_gpunetio.cpp 第 946 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio.cpp#L946)

<a id="args-3574799aa5e679"></a> `hybrid_ep`：目标为 `h_wt`，源为 `d_wt`，字节为 `WT_TOTAL * sizeof(warp_timing_entry_t)`，方向为 `cudaMemcpyDeviceToHost`。 [hybrid_ep.cuh 第 4510 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4510)

<a id="args-aee4f187dcde05"></a> `ibv_context`：目标为 `(*gpu_umem_dev_ptr)`，源为 `(void *)(cq_ring_haddr)`，字节为 `external_umem_size`，方向为 `cudaMemcpyDefault`。 [doca_gpunetio_high_level.cpp 第 236 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio_high_level.cpp#L236)

<a id="args-7daad88700bf5d"></a> `if HAVE_CUDA`：目标为 `host_addr`，源为 `(void *)device_addr`，字节为 `len`，方向为 `cudaMemcpyDeviceToHost`。 [utils.cpp 第 792 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/utils/utils.cpp#L792)

<a id="args-6e3e0969bfe731"></a> `ifdef HAVE_CUDA`：目标为 `gpu_buffer`，源为 `host_buffer`，字节为 `size`，方向为 `cudaMemcpyHostToDevice`。 [nixl_object_test.cpp 第 199 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/object/nixl_object_test.cpp#L199)

<a id="args-4cb8a0eacd3a6b"></a> `ifdef HAVE_CUDA`：目标为 `host_buffer`，源为 `gpu_buffer`，字节为 `size`，方向为 `cudaMemcpyDeviceToHost`。 [nixl_object_test.cpp 第 224 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/object/nixl_object_test.cpp#L224)

<a id="args-64369abb30eef9"></a> `ifdef USE_VRAM`：目标为 `chk_buffer`，源为 `buffer[0]`，字节为 `buf_size`，方向为 `cudaMemcpyDeviceToHost`。 [ucx_worker_test.cpp 第 181 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_worker_test.cpp#L181)

<a id="args-fb6e9c502a241b"></a> `ifdef USE_VRAM`：目标为 `chk_buffer`，源为 `buffer[1]`，字节为 `buf_size`，方向为 `cudaMemcpyDeviceToHost`。 [ucx_worker_test.cpp 第 144 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_worker_test.cpp#L144)

<a id="args-eb10b57808f622"></a> `ifndef FLASHINFER_UTILS_CUH_`：目标为 `host_array.data()`，源为 `device_ptr`，字节为 `size * sizeof(T)`，方向为 `cudaMemcpyDeviceToHost`。 [utils.cuh 第 382 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L382)

<a id="args-8cb457e4c14487"></a> `ifndef NIXL_TEST_GTEST_PLUGINS_MEMORY_HANDLER_H & ifdef HAVE_CUDA`：目标为 `buf_`，源为 `host.data()`，字节为 `len_`，方向为 `cudaMemcpyHostToDevice`。 [memory_handler.h 第 187 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/memory_handler.h#L187)

<a id="args-9c04031045a4f7"></a> `ifndef NIXL_TEST_GTEST_PLUGINS_MEMORY_HANDLER_H & ifdef HAVE_CUDA`：目标为 `host.data()`，源为 `buf_`，字节为 `len_`，方向为 `cudaMemcpyDeviceToHost`。 [memory_handler.h 第 202 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/memory_handler.h#L202)

<a id="args-8c4b885c6602ca"></a> `ifndef _LIBCUDACXX_FORCE_INCLUDE_H`：目标为 `&ret`，源为 `cuda_ret`，字节为 `sizeof(int)`，方向为 `cudaMemcpyDeviceToHost`。 [force_include.h 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/force_include.h#L115)

<a id="args-5d36b2b9efbe6c"></a> `large_key_pair`：目标为 `&num_selected`，源为 `static_cast<void*>(output_num_selected_ptr.ptr)`，字节为 `sizeof(size_t)`，方向为 `cudaMemcpyDeviceToHost`。 [test_unique_by_key.cpp 第 927 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_unique_by_key.cpp#L927)

<a id="args-dfc8e97e3aed7a"></a> `large_key_pair`：目标为 `expected_keys.data()`，源为 `static_cast<void*>(input_keys_ptr.ptr)`，字节为 `sizeof(key_t) * num_items`，方向为 `cudaMemcpyDeviceToHost`。 [test_merge_sort.cpp 第 649 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_merge_sort.cpp#L649)

<a id="args-e8101ac80e09ce"></a> `large_key_pair`：目标为 `output_keys.data()`，源为 `output_keys_ptr.ptr`，字节为 `num_selected * sizeof(key_t)`，方向为 `cudaMemcpyDeviceToHost`。 [test_unique_by_key.cpp 第 817 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_unique_by_key.cpp#L817)

<a id="args-63d32bae288e95"></a> `large_key_pair`：目标为 `output_keys.data()`，源为 `static_cast<void*>(output_keys_ptr.ptr)`，字节为 `sizeof(key_t) * num_items`，方向为 `cudaMemcpyDeviceToHost`。 [test_merge_sort.cpp 第 646 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_merge_sort.cpp#L646)

<a id="args-4d267a663de695"></a> `large_key_pair`：目标为 `output_values.data()`，源为 `output_values_ptr.ptr`，字节为 `num_selected * sizeof(value_t)`，方向为 `cudaMemcpyDeviceToHost`。 [test_unique_by_key.cpp 第 818 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_unique_by_key.cpp#L818)

<a id="args-5e93444743ea45"></a> `large_state_t`：目标为 `output.data()`，源为 `static_cast<void*>(input_ptr.ptr)`，字节为 `sizeof(T) * num_items`，方向为 `cudaMemcpyDeviceToHost`。 [test_for.cpp 第 296 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_for.cpp#L296)

<a id="args-26bc82c611daf5"></a> `memory_unit`：目标为 `device_ptr`，源为 `host_ptr`，字节为 `size_bytes`，方向为 `cudaMemcpyHostToDevice`。 [utils.h 第 57 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/utils.h#L57)

<a id="args-a95ebb34613419"></a> `memory_unit`：目标为 `host_ptr`，源为 `device_ptr`，字节为 `size_bytes`，方向为 `cudaMemcpyDeviceToHost`。 [utils.h 第 60 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/utils.h#L60)

<a id="args-14e6474bd5a9ea"></a> `mlx5_cqe64`：目标为 `cq_umem_gpu_ptr`，源为 `(void *)(cq_ring_haddr)`，字节为 `external_umem_size`，方向为 `cudaMemcpyDefault`。 [verbs.cpp 第 137 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/verbs/verbs.cpp#L137)

<a id="args-7f24f84126e0ad"></a> `ncclConnInfo`：目标为 `devConnInfo`，源为 `&conn->conn`，字节为 `sizeof(struct ncclConnInfo)`，方向为 `cudaMemcpyHostToDevice`。 [transport.cc 第 377 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport.cc#L377)

<a id="args-f98b789f03bc23"></a> `ncclDevChannelPeer`：目标为 `&devRoot`，源为 `channel->devPeers + nranks`，字节为 `sizeof(struct ncclDevChannelPeer*)`，方向为 `cudaMemcpyDeviceToHost`。 [transport.cc 第 375 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport.cc#L375)

<a id="args-a1900c02245241"></a> `ncclEpGroup`：目标为 `&dc_host`，源为 `ep_group->nccl_dev_comms`，字节为 `sizeof(ncclDevComm_t)`，方向为 `cudaMemcpyDeviceToHost`。 [nccl_ep.cc 第 1162 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1162)

<a id="args-72e024dcafefa4"></a> `ncclEpGroup`：目标为 `&win_host`，源为 `ep_group->nccl_wins`，字节为 `sizeof(ncclWindow_t)`，方向为 `cudaMemcpyDeviceToHost`。 [nccl_ep.cc 第 1148 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1148)

[返回cudaMemcpy 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
