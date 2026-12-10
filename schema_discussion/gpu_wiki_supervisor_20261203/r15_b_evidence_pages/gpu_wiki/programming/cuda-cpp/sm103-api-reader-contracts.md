# SM103 · 读具名调用的输入

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-29722c0777baac"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspace`。 [90_sm103_fp4_ultra_grouped_gemm.cu 第 898 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L898)

<a id="read-99af4e56a8c76c"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspace`。 [90_sm103_fp4_ultra_grouped_gemm.cu 第 898 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L898)

<a id="read-22401a5d1fcf86"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspace`。 [89_sm103_fp4_ultra_gemm.cu 第 506 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L506)

<a id="read-2c255ce5992285"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspace`。 [89_sm103_fp4_ultra_gemm.cu 第 506 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L506)

<a id="read-157d3156c4e0b5"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspace`。 [90_sm103_fp4_ultra_grouped_gemm.cu 第 898 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L898)

<a id="read-4a69d58cbe8096"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspace`。 [89_sm103_fp4_ultra_gemm.cu 第 506 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L506)

<a id="read-25b374b25a699a"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspace`。 [89_sm103_fp4_ultra_gemm.cu 第 458 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L458)

<a id="read-6e1abe3607f400"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [90_sm103_fp4_ultra_grouped_gemm.cu 第 866 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L866)

<a id="read-b1a3b830802e3f"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [90_sm103_fp4_ultra_grouped_gemm.cu 第 866 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L866)

<a id="read-62b6ce8111497a"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [89_sm103_fp4_ultra_gemm.cu 第 492 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L492)

<a id="read-1b535a3f47a140"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [89_sm103_fp4_ultra_gemm.cu 第 492 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L492)

<a id="read-8de3aedf7b034b"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [90_sm103_fp4_ultra_grouped_gemm.cu 第 866 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L866)

<a id="read-980226bc5b1f0e"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [89_sm103_fp4_ultra_gemm.cu 第 492 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L492)

<a id="read-d094cb980d4053"></a> `cudaGetErrorString`。把 CUDA status 转成可读诊断，不产生独立设备测量。实际传入 `status`。 [89_sm103_fp4_ultra_gemm.cu 第 444 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L444)

<a id="read-2c00f21c18439e"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&workspace, workspace_size`。 [90_sm103_fp4_ultra_grouped_gemm.cu 第 864 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L864)

<a id="read-9d9db001f77dec"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&workspace, workspace_size`。 [90_sm103_fp4_ultra_grouped_gemm.cu 第 864 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L864)

<a id="read-ca8e222bfb8031"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&workspace, workspace_size`。 [89_sm103_fp4_ultra_gemm.cu 第 490 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L490)

<a id="read-1c14f8e40d4147"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&workspace, workspace_size`。 [89_sm103_fp4_ultra_gemm.cu 第 490 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L490)

<a id="read-22b4dd92d37c16"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&workspace, workspace_size`。 [90_sm103_fp4_ultra_grouped_gemm.cu 第 864 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L864)

<a id="read-9af7333fb86892"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&workspace, workspace_size`。 [89_sm103_fp4_ultra_gemm.cu 第 490 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L490)

<a id="read-38ac35ed89a45a"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&workspace, workspace_size`。 [89_sm103_fp4_ultra_gemm.cu 第 442 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L442)

<a id="read-710bc3a2fae503"></a> `cute::Int`。将整数编码为 CuTe 的编译期常量。实际传入 `D, A, B, input_sf, weight_sf, global_sf, m, n, k, batch_count, gemmConfig, workspace, workspaceBytes, stream, occupancy`。模板选择 `2>, cute::Int<1>, _1SM_sm103`。 [fp4_gemm_cutlass_template_sm103.h 第 136 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L136)

<a id="read-b325108e5b109d"></a> `cute::Int`。将整数编码为 CuTe 的编译期常量。实际传入 `D, A, B, input_sf, weight_sf, global_sf, m, n, k, batch_count, gemmConfig, workspace, workspaceBytes, stream, occupancy`。模板选择 `2>, cute::Int<1>, _2SM_sm103`。 [fp4_gemm_cutlass_template_sm103.h 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L142)

<a id="read-6413345e49135a"></a> `cute::Int`。将整数编码为 CuTe 的编译期常量。实际传入 `D, A, B, input_sf, weight_sf, global_sf, m, n, k, batch_count, gemmConfig, workspace, workspaceBytes, stream, occupancy`。模板选择 `2>, cute::Int<1>, _2SM_sm103`。 [fp4_gemm_cutlass_template_sm103.h 第 154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L154)

<a id="read-2a75ffa8fcd070"></a> `cute::Int`。将整数编码为 CuTe 的编译期常量。实际传入 `D, A, B, input_sf, weight_sf, global_sf, m, n, k, batch_count, gemmConfig, workspace, workspaceBytes, stream, occupancy`。模板选择 `4>, cute::Int<1>, _1SM_sm103`。 [fp4_gemm_cutlass_template_sm103.h 第 148 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L148)

<a id="read-cb2ff120c46fdb"></a> `cute::Int`。将整数编码为 CuTe 的编译期常量。实际传入 `D, A, B, input_sf, weight_sf, global_sf, m, n, k, batch_count, gemmConfig, workspace, workspaceBytes, stream, occupancy`。模板选择 `4>, cute::Int<1>, _2SM_sm103`。 [fp4_gemm_cutlass_template_sm103.h 第 160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L160)

<a id="read-8e343102ece223"></a> `cute::Int`。将整数编码为 CuTe 的编译期常量。实际传入 `D, A, B, input_sf, weight_sf, global_sf, m, n, k, batch_count, gemmConfig, workspace, workspaceBytes, stream, occupancy`。模板选择 `4>, cute::Int<1>, _2SM_sm103`。 [fp4_gemm_cutlass_template_sm103.h 第 166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L166)

[返回SM103 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
