# PORTABLE pipeline · 操作数、布局与 tile 的绑定（2）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-762d7e2e476aab14"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，527 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L527)

<a id="binding-f4294321fc3a6aff"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，536 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L536)

<a id="binding-21200c26ed1a7907"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，473 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L473)

<a id="binding-6ccd8de7e28eebc4"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，482 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L482)

<a id="binding-adac403af105d6f5"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，428 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L428)

<a id="binding-a2c8ba32f5ff78eb"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x2_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，437 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L437)

<a id="binding-0e05e5e939f62c05"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，446 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L446)

<a id="binding-646381b42a9f7ca8"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，545 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L545)

<a id="binding-3d871769c1524259"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，554 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L554)

<a id="binding-237f614227e33d78"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster4x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，509 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L509)

<a id="binding-9e4107f21b00bd5c"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster4x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，518 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L518)

<a id="binding-3787203a69e72c03"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster4x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，563 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L563)

<a id="binding-c663ed65c3ce0536"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster4x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，572 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L572)

<a id="binding-82951623444d68a6"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster4x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，455 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L455)

<a id="binding-bf793ffed6116fb8"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster4x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，464 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L464)

[返回PORTABLE pipeline 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
