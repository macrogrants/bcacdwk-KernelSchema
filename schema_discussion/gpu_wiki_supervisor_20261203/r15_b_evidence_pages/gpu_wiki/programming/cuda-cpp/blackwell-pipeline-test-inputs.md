# BLACKWELL pipeline · 测试定义要求哪些输入

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-75a55c79fb0d3"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster1x1_Stage3`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L322)

<a id="case-dfef6c9d5f707"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster1x2_Stage4`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L289)

<a id="case-4144ea86862da"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster1x4_Stage4`**。cluster 形状 1×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L333)

<a id="case-a92a8862f7c35"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster2x1_Stage4`**。cluster 形状 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L300)

<a id="case-949403f5fe02e"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster2x2_Stage4`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L311)

<a id="case-69e2bc0682180"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster2x4_Stage4`**。cluster 形状 2×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L355)

<a id="case-cfc0d18d98e57"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster4x1_Stage4`**。cluster 形状 4×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L344)

<a id="case-9919361572840"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster4x2_Stage4`**。cluster 形状 4×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L366)

<a id="case-d67d31ec32004"></a> **`SM100_Verify_PipelineClusterLaunchControlAsync_WS, Cluster4x4_Stage4`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L377)

[返回BLACKWELL pipeline 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-73482e4eb)
