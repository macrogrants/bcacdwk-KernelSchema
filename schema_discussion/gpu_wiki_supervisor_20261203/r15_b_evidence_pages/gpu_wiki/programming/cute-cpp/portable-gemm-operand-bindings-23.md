# PORTABLE gemm · 操作数、布局与 tile 的绑定（23）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-8e4e991bb0720f99"></a> `SM90_Verify_PipelineAsync / Cluster1x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，330 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L330)

<a id="binding-1836d4634711deaf"></a> `SM90_Verify_PipelineAsync / Cluster2x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，285 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L285)

<a id="binding-d9235d477eb555c7"></a> `SM90_Verify_PipelineAsync / Cluster2x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，294 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L294)

<a id="binding-e095674dba8e0239"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，249 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L249)

<a id="binding-11960803d2d3f005"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，231 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L231)

<a id="binding-9bfe070860f85130"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，240 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L240)

<a id="binding-326833856df5cd70"></a> `SM90_Verify_PipelineAsync / Cluster2x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，339 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L339)

<a id="binding-eabc203c44dd0468"></a> `SM90_Verify_PipelineAsync / Cluster2x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，348 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L348)

<a id="binding-a9f6ce46803c321f"></a> `SM90_Verify_PipelineAsync / Cluster4x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，303 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L303)

<a id="binding-564b6c6ac96b3663"></a> `SM90_Verify_PipelineAsync / Cluster4x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，312 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L312)

<a id="binding-7fbdc840b784c259"></a> `SM90_Verify_PipelineAsync / Cluster4x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，357 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L357)

<a id="binding-1997aa0103b0e7f9"></a> `SM90_Verify_PipelineAsync / Cluster4x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，366 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L366)

<a id="binding-0993dc26c3113f62"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，447 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L447)

<a id="binding-099a0bef93b3352c"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage11`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，456 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L456)

<a id="binding-bfe550a070935fea"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，375 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L375)

<a id="binding-10ca43b069d948c3"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage3`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，384 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L384)

<a id="binding-b754231c62a907e5"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage4`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，393 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L393)

<a id="binding-cea70450d800ae5b"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，402 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L402)

<a id="binding-26219de1f3207a2b"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage6`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，411 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L411)

<a id="binding-9bda8a5976443d28"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，420 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L420)

<a id="binding-8792f436fb36039a"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage8`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，429 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L429)

<a id="binding-145adeef67bf12e9"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage9`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，438 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L438)

<a id="binding-75621b18bccebb45"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x1_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，295 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L295)

<a id="binding-676232189a185b4d"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，277 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L277)

<a id="binding-75c919fc4861f5ec"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x1_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，286 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L286)

<a id="binding-ac583a3ae2a796e9"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x2_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，367 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L367)

<a id="binding-79a8b43c73b56f4e"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，349 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L349)

<a id="binding-ac02cbd96d998683"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，358 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L358)

<a id="binding-780e59ba9a5b6b1c"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，412 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L412)

<a id="binding-2a1ba8df2399c7e7"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，421 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L421)

<a id="binding-32f1df7a3cc65362"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，376 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L376)

<a id="binding-10e8b328eb0ad3e6"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，385 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L385)

<a id="binding-93672b042d13d31b"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x2_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，322 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L322)

<a id="binding-b352225f5d00475e"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，304 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L304)

<a id="binding-3cecdfb88bed9870"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x2_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，313 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L313)

<a id="binding-7f25cfed3c039e69"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，430 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L430)

<a id="binding-d8085eec306f2206"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，439 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L439)

<a id="binding-6dfe36334fd11699"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，394 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L394)

<a id="binding-7c68091d1447a0da"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，403 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L403)

<a id="binding-02c6f7d77ee125fa"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，448 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L448)

<a id="binding-c6568dd2271e0daa"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，457 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L457)

<a id="binding-6030af311e399303"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x4_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，340 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L340)

<a id="binding-7b1a8290b88c283b"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，331 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L331)

<a id="binding-805b954bb8c79db9"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x1_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，366 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L366)

<a id="binding-912cd8a1b4d98542"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，348 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L348)

<a id="binding-82d4fb53d3f6d81b"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x1_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，357 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L357)

<a id="binding-a02d2b2e96a350c7"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，438 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L438)

<a id="binding-40750097db44b02a"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，447 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L447)

<a id="binding-f14c5949e79dfbac"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，474 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L474)

<a id="binding-87c02eabd3e7a857"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，483 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L483)

<a id="binding-d446fcb76b27f9b5"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，420 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L420)

<a id="binding-690fa2a8b6088110"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，429 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L429)

<a id="binding-55a4aa631ccb400e"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，375 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L375)

<a id="binding-f70d53f5fbdb5719"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x2_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，384 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L384)

<a id="binding-4ecafa2228233edd"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，393 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L393)

<a id="binding-49b915fd16559b4a"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，492 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L492)

<a id="binding-0b7340bc98390fd3"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，501 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L501)

<a id="binding-dd81fcfe52c4772d"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，456 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L456)

<a id="binding-21f9acebfca65c8f"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，465 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L465)

<a id="binding-e48d97efb40dcee6"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，510 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L510)

<a id="binding-d04f6a8d950659ee"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，519 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L519)

<a id="binding-40d1b880e691aa18"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，402 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L402)

<a id="binding-cc9b70a95cb2b558"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，411 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L411)

<a id="binding-816594d234245136"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x1_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，419 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L419)

<a id="binding-9ae24781daf46898"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，401 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L401)

<a id="binding-04a5e599e895a989"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x1_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，410 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L410)

<a id="binding-ad9f2fbf9c11cdc3"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，491 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L491)

<a id="binding-bceac4424b4358f4"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，500 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L500)

<a id="binding-40b9074bd9517f93"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，527 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L527)

<a id="binding-15d78d82260ed180"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，536 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L536)

<a id="binding-33a54b29a4cfa781"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，473 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L473)

<a id="binding-79c2060c8f8e8619"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，482 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L482)

<a id="binding-5580a2ab8ef5a73a"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，428 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L428)

<a id="binding-0ba137940cad95ab"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x2_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，437 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L437)

<a id="binding-1b4ebe7e5544f9fd"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster2x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，446 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L446)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
