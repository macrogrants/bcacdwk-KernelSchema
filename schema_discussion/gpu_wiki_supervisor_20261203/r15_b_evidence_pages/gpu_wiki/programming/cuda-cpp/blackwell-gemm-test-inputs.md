# BLACKWELL gemm · 测试定义要求哪些输入

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-29038bc2caaad"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster1x1_Stage3`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L317)

<a id="case-8471e9c9c9f60"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster1x1_Stage3`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L322)

<a id="case-bc820f3dd31c1"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster1x2_Stage4`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L284)

<a id="case-a6a407831842c"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster1x2_Stage4`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L289)

<a id="case-5bb4f4a1d1386"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster1x4_Stage4`**。cluster 形状 1×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L328)

<a id="case-d9b286ef09185"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster1x4_Stage4`**。cluster 形状 1×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L333)

<a id="case-98927c3142306"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster2x1_Stage4`**。cluster 形状 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L295)

<a id="case-cfe5900b73ecd"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster2x1_Stage4`**。cluster 形状 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L300)

<a id="case-da50af3b40636"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster2x2_Stage4`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L306)

<a id="case-b9ed166a5d2d2"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster2x2_Stage4`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L311)

<a id="case-6da1e7df611fd"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster2x4_Stage4`**。cluster 形状 2×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L350)

<a id="case-9560bd8a074ec"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster2x4_Stage4`**。cluster 形状 2×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L355)

<a id="case-fe734c444db38"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster4x1_Stage4`**。cluster 形状 4×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L339)

<a id="case-46aa051c4bd2f"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster4x1_Stage4`**。cluster 形状 4×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L344)

<a id="case-0ef2bd8e35dfb"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster4x2_Stage4`**。cluster 形状 4×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L361)

<a id="case-c4413ca0a0437"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster4x2_Stage4`**。cluster 形状 4×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L366)

<a id="case-e730f069c442f"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster4x4_Stage4`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L372)

<a id="case-5a4858bc951a3"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster4x4_Stage4`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L377)

[返回BLACKWELL gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-73482e4eb)
