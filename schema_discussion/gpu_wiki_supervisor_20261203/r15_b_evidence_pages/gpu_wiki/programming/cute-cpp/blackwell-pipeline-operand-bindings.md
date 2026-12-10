# BLACKWELL pipeline · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-dac8e8d7380dc7de"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x1_Stage3`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu，325 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L325)

<a id="binding-991b26907ca8158c"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x2_Stage4`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu，292 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L292)

<a id="binding-0c62e98fac4eeecc"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x4_Stage4`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu，336 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L336)

<a id="binding-12f3118d5ce73c88"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x1_Stage4`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu，303 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L303)

<a id="binding-b15f01e6f81f5e2a"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x2_Stage4`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu，314 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L314)

<a id="binding-aac81f4d42501f61"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x4_Stage4`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu，358 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L358)

<a id="binding-780ef141e4de5cae"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x1_Stage4`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu，347 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L347)

<a id="binding-eeeb7231a7a712d0"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x2_Stage4`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu，369 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L369)

<a id="binding-ad499f36239c23c6"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x4_Stage4`。编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu，380 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L380)

[返回BLACKWELL pipeline 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1c09fb176)
