# PORTABLE gemm · 测试定义要求哪些输入（2）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-48c9fe227384d"></a> **`SM80_gemm_threadblock_congruous, tensor_op_128x32x32_32x32x32_16x8x16_3stage`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×32×32；warp tile 32×32×32；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L144)

<a id="case-a085323ccce63"></a> **`SM80_gemm_threadblock_congruous, tensor_op_128x32x32_32x32x32_16x8x16_3stage`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×32×32；warp tile 32×32×32；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L144)

<a id="case-6873435945b83"></a> **`SM80_gemm_threadblock_congruous, tensor_op_16x128x64_16x32x64_16x8x16_3stage`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 16×128×64；warp tile 16×32×64；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L42)

<a id="case-cf6d07a3ebc05"></a> **`SM80_gemm_threadblock_congruous, tensor_op_16x128x64_16x32x64_16x8x16_3stage`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 16×128×64；warp tile 16×32×64；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L42)

<a id="case-b0dddcadeb31b"></a> **`SM80_gemm_threadblock_congruous, tensor_op_32x128x32_32x32x32_16x8x16_3stage`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 32×128×32；warp tile 32×32×32；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L110)

<a id="case-0bb7224c81315"></a> **`SM80_gemm_threadblock_congruous, tensor_op_32x128x32_32x32x32_16x8x16_3stage`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 32×128×32；warp tile 32×32×32；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L110)

<a id="case-bbd9585fb6a98"></a> **`SM80_gemm_threadblock_congruous_sliced, tensor_op_128x64x256_tb128x64x64_warp64x64x32_16x8x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×64；warp tile 64×64×32；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_slicedk.cu#L44)

<a id="case-bd89cc3c99669"></a> **`SM80_gemm_threadblock_congruous_sliced, tensor_op_128x64x256_tb128x64x64_warp64x64x32_16x8x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×64；warp tile 64×64×32；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_slicedk.cu#L44)

<a id="case-27f82b34f1e21"></a> **`SM80_gemm_threadblock_crosswise_sliced, tensor_op_128x64x256_tb128x64x64_warp64x64x32_16x8x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×64；warp tile 64×64×32；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_slicedk.cu#L77)

<a id="case-5822ca9afc483"></a> **`SM80_gemm_threadblock_crosswise_sliced, tensor_op_128x64x256_tb128x64x64_warp64x64x32_16x8x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×64；warp tile 64×64×32；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_slicedk.cu#L77)

<a id="case-89272a7b75390"></a> **`SM90_Verify_PipelineAsync, Cluster1x1_Stage10`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L220)

<a id="case-10b153c47a7d6"></a> **`SM90_Verify_PipelineAsync, Cluster1x1_Stage2`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L202)

<a id="case-58ae012da2e1a"></a> **`SM90_Verify_PipelineAsync, Cluster1x1_Stage5`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L211)

<a id="case-b1b50636f4839"></a> **`SM90_Verify_PipelineAsync, Cluster1x2_Stage10`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L274)

<a id="case-6a830dc1b37b4"></a> **`SM90_Verify_PipelineAsync, Cluster1x2_Stage2`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L256)

<a id="case-6015848e8cf0b"></a> **`SM90_Verify_PipelineAsync, Cluster1x2_Stage7`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L265)

<a id="case-90eb9e08b6717"></a> **`SM90_Verify_PipelineAsync, Cluster1x4_Stage2`**。cluster 形状 1×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L319)

<a id="case-96af4a64212c7"></a> **`SM90_Verify_PipelineAsync, Cluster1x4_Stage7`**。cluster 形状 1×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L328)

<a id="case-dc10935a1fa4c"></a> **`SM90_Verify_PipelineAsync, Cluster2x1_Stage2`**。cluster 形状 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L283)

<a id="case-df19c1f6511c1"></a> **`SM90_Verify_PipelineAsync, Cluster2x1_Stage7`**。cluster 形状 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L292)

<a id="case-a9962688b19c8"></a> **`SM90_Verify_PipelineAsync, Cluster2x2_Stage10`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L247)

<a id="case-bb840c5a51e76"></a> **`SM90_Verify_PipelineAsync, Cluster2x2_Stage2`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L229)

<a id="case-75d97b7b17b0f"></a> **`SM90_Verify_PipelineAsync, Cluster2x2_Stage5`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L238)

<a id="case-bcd2804fc67e4"></a> **`SM90_Verify_PipelineAsync, Cluster2x4_Stage2`**。cluster 形状 2×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L337)

<a id="case-4b0c6e5fb45a7"></a> **`SM90_Verify_PipelineAsync, Cluster2x4_Stage7`**。cluster 形状 2×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L346)

<a id="case-61c0b1a4f9262"></a> **`SM90_Verify_PipelineAsync, Cluster4x1_Stage2`**。cluster 形状 4×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L301)

<a id="case-7ac34a1b4cef1"></a> **`SM90_Verify_PipelineAsync, Cluster4x1_Stage7`**。cluster 形状 4×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L310)

<a id="case-9081982b8789e"></a> **`SM90_Verify_PipelineAsync, Cluster4x2_Stage2`**。cluster 形状 4×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L355)

<a id="case-f0d7eba4d9ac8"></a> **`SM90_Verify_PipelineAsync, Cluster4x2_Stage7`**。cluster 形状 4×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L364)

<a id="case-1452e2ed0c922"></a> **`SM90_Verify_PipelineAsync, Cluster4x4_Stage10`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L445)

<a id="case-bcf90ba60763f"></a> **`SM90_Verify_PipelineAsync, Cluster4x4_Stage11`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L454)

<a id="case-85159631e69f6"></a> **`SM90_Verify_PipelineAsync, Cluster4x4_Stage2`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L373)

<a id="case-101d3ba5d2e1a"></a> **`SM90_Verify_PipelineAsync, Cluster4x4_Stage3`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L382)

<a id="case-27c41020b5030"></a> **`SM90_Verify_PipelineAsync, Cluster4x4_Stage4`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L391)

<a id="case-90d4a61bd65fb"></a> **`SM90_Verify_PipelineAsync, Cluster4x4_Stage5`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L400)

<a id="case-788fdea969dcb"></a> **`SM90_Verify_PipelineAsync, Cluster4x4_Stage6`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L409)

<a id="case-eea98def3ce7d"></a> **`SM90_Verify_PipelineAsync, Cluster4x4_Stage7`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L418)

<a id="case-1a9fd866806d4"></a> **`SM90_Verify_PipelineAsync, Cluster4x4_Stage8`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L427)

<a id="case-bf058d3d82622"></a> **`SM90_Verify_PipelineAsync, Cluster4x4_Stage9`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L436)

<a id="case-41120a775c9ef"></a> **`SM90_Verify_PipelineTmaAsync, Cluster1x1_Stage10`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L293)

<a id="case-c31c8a0a9d4d8"></a> **`SM90_Verify_PipelineTmaAsync, Cluster1x1_Stage2`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L275)

<a id="case-faa415ed8e604"></a> **`SM90_Verify_PipelineTmaAsync, Cluster1x1_Stage5`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L284)

<a id="case-228c6d18377ef"></a> **`SM90_Verify_PipelineTmaAsync, Cluster1x2_Stage10`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L365)

<a id="case-e6fb1883d4aa3"></a> **`SM90_Verify_PipelineTmaAsync, Cluster1x2_Stage2`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L347)

<a id="case-947ec7b7cb54d"></a> **`SM90_Verify_PipelineTmaAsync, Cluster1x2_Stage7`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L356)

<a id="case-0d1bbf4996749"></a> **`SM90_Verify_PipelineTmaAsync, Cluster1x4_Stage2`**。cluster 形状 1×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L410)

<a id="case-ee434b6d8466a"></a> **`SM90_Verify_PipelineTmaAsync, Cluster1x4_Stage7`**。cluster 形状 1×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L419)

<a id="case-fac8378e261b0"></a> **`SM90_Verify_PipelineTmaAsync, Cluster2x1_Stage2`**。cluster 形状 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L374)

<a id="case-69382bc0e4987"></a> **`SM90_Verify_PipelineTmaAsync, Cluster2x1_Stage7`**。cluster 形状 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L383)

<a id="case-f77c174c2099e"></a> **`SM90_Verify_PipelineTmaAsync, Cluster2x2_Stage10`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L320)

<a id="case-2b99aa6ea3f4e"></a> **`SM90_Verify_PipelineTmaAsync, Cluster2x2_Stage2`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L302)

<a id="case-4c449283c45e9"></a> **`SM90_Verify_PipelineTmaAsync, Cluster2x2_Stage5`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L311)

<a id="case-ddfe30a81fa6e"></a> **`SM90_Verify_PipelineTmaAsync, Cluster2x4_Stage2`**。cluster 形状 2×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L428)

<a id="case-0bcd6e58656b3"></a> **`SM90_Verify_PipelineTmaAsync, Cluster2x4_Stage7`**。cluster 形状 2×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L437)

<a id="case-4df3fc7982826"></a> **`SM90_Verify_PipelineTmaAsync, Cluster4x1_Stage2`**。cluster 形状 4×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L392)

<a id="case-b12ba1ae8c911"></a> **`SM90_Verify_PipelineTmaAsync, Cluster4x1_Stage7`**。cluster 形状 4×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L401)

<a id="case-5fe561fdb6f96"></a> **`SM90_Verify_PipelineTmaAsync, Cluster4x2_Stage2`**。cluster 形状 4×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L446)

<a id="case-9a91aa226e4ff"></a> **`SM90_Verify_PipelineTmaAsync, Cluster4x2_Stage7`**。cluster 形状 4×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L455)

<a id="case-588d745c913bd"></a> **`SM90_Verify_PipelineTmaAsync, Cluster4x4_Stage10`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L338)

<a id="case-c480f9a60c7d5"></a> **`SM90_Verify_PipelineTmaAsync, Cluster4x4_Stage2`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L329)

<a id="case-db79f3f6b5e75"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster1x1_Stage10`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L364)

<a id="case-afe9b886fe55f"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster1x1_Stage2`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L346)

<a id="case-74631f7333974"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster1x1_Stage5`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L355)

<a id="case-5d6d795ac5954"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster1x2_Stage2`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L436)

<a id="case-28416e754c2c6"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster1x2_Stage7`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L445)

<a id="case-c8efe7bcb4bc5"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster1x4_Stage2`**。cluster 形状 1×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L472)

<a id="case-1d5fd566bc3fd"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster1x4_Stage7`**。cluster 形状 1×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L481)

<a id="case-532f13872ad9a"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster2x1_Stage2`**。cluster 形状 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L418)

<a id="case-5fc159732a20a"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster2x1_Stage7`**。cluster 形状 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L427)

<a id="case-0d8e5417b2ead"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster2x2_Stage2`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L373)

<a id="case-3ceccde9c8ad1"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster2x2_Stage5`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L382)

<a id="case-cfc545a2ccb39"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster2x2_Stage7`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L391)

<a id="case-787551c524432"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster2x4_Stage2`**。cluster 形状 2×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L490)

<a id="case-06248d1722217"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster2x4_Stage7`**。cluster 形状 2×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L499)

<a id="case-d88b706e47d7a"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster4x1_Stage2`**。cluster 形状 4×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L454)

<a id="case-2677a18ead505"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster4x1_Stage7`**。cluster 形状 4×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L463)

<a id="case-7201ecb8dca8c"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster4x2_Stage2`**。cluster 形状 4×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L508)

<a id="case-13da53340fea5"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster4x2_Stage7`**。cluster 形状 4×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L517)

<a id="case-2a8313b5eaede"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster4x4_Stage2`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L400)

<a id="case-6eddac4aba75a"></a> **`SM90_Verify_PipelineTmaAsync_WS, Cluster4x4_Stage7`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L409)

<a id="case-fdfafb5ac3a0a"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster1x1_Stage10`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L417)

<a id="case-1a5a7976ccd1f"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster1x1_Stage2`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L399)

<a id="case-09085545e4230"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster1x1_Stage5`**。cluster 形状 1×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L408)

<a id="case-5435d9eaf5534"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster1x2_Stage2`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L489)

<a id="case-800cd82d7d83f"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster1x2_Stage7`**。cluster 形状 1×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L498)

<a id="case-f271c8cb5a0bb"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster1x4_Stage2`**。cluster 形状 1×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L525)

<a id="case-c4f95dd6bf372"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster1x4_Stage7`**。cluster 形状 1×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L534)

<a id="case-0a5ff668416aa"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster2x1_Stage2`**。cluster 形状 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L471)

<a id="case-f76d3d91e684b"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster2x1_Stage7`**。cluster 形状 2×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L480)

<a id="case-0bdc44fbc9c8c"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster2x2_Stage2`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L426)

<a id="case-e8e15c4b40c50"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster2x2_Stage5`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L435)

<a id="case-807da449450e1"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster2x2_Stage7`**。cluster 形状 2×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L444)

<a id="case-8faede7721c60"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster2x4_Stage2`**。cluster 形状 2×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L543)

<a id="case-8b453ec278b45"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster2x4_Stage7`**。cluster 形状 2×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L552)

<a id="case-21047ac224d00"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster4x1_Stage2`**。cluster 形状 4×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L507)

<a id="case-00191b9e10be6"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster4x1_Stage7`**。cluster 形状 4×1×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L516)

<a id="case-3722e309fceef"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster4x2_Stage2`**。cluster 形状 4×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L561)

<a id="case-79263c0bdb8ed"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster4x2_Stage7`**。cluster 形状 4×2×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L570)

<a id="case-5205b72f703a8"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster4x4_Stage2`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L453)

<a id="case-42ed24e05deda"></a> **`SM90_Verify_PipelineTmaAsync_WS_Persistent, Cluster4x4_Stage7`**。cluster 形状 4×4×1。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L462)

[返回PORTABLE gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2c624260f)
