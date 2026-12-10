# PORTABLE pipeline · 操作数、布局与 tile 的绑定（1）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-dd9a9d99f191690b"></a> `SM90_Verify_PipelineAsync / Cluster1x1_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，222 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L222)

<a id="binding-d12c0ecc50c009ce"></a> `SM90_Verify_PipelineAsync / Cluster1x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，204 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L204)

<a id="binding-0088b0432ba479a6"></a> `SM90_Verify_PipelineAsync / Cluster1x1_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，213 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L213)

<a id="binding-dd7dc272ebe8f55b"></a> `SM90_Verify_PipelineAsync / Cluster1x2_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，276 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L276)

<a id="binding-af31e98908030529"></a> `SM90_Verify_PipelineAsync / Cluster1x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，258 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L258)

<a id="binding-cc377b277389d6ad"></a> `SM90_Verify_PipelineAsync / Cluster1x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，267 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L267)

<a id="binding-fd6d57e46a6f80bf"></a> `SM90_Verify_PipelineAsync / Cluster1x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，321 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L321)

<a id="binding-81e6fdfc6ec13e64"></a> `SM90_Verify_PipelineAsync / Cluster1x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，330 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L330)

<a id="binding-cd2efe718d11863a"></a> `SM90_Verify_PipelineAsync / Cluster2x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，285 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L285)

<a id="binding-f89e28d9a5b5e969"></a> `SM90_Verify_PipelineAsync / Cluster2x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，294 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L294)

<a id="binding-5b1ff8136030933e"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，249 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L249)

<a id="binding-426d34daeff0ddaa"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，231 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L231)

<a id="binding-ece304c50bab7ebf"></a> `SM90_Verify_PipelineAsync / Cluster2x2_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，240 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L240)

<a id="binding-4b9c1cd8090477c2"></a> `SM90_Verify_PipelineAsync / Cluster2x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，339 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L339)

<a id="binding-3c947d0ea3f96da2"></a> `SM90_Verify_PipelineAsync / Cluster2x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，348 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L348)

<a id="binding-6a1fbc0e3d683913"></a> `SM90_Verify_PipelineAsync / Cluster4x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，303 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L303)

<a id="binding-9b06e0effe8818e8"></a> `SM90_Verify_PipelineAsync / Cluster4x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，312 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L312)

<a id="binding-9e143ab85de28220"></a> `SM90_Verify_PipelineAsync / Cluster4x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，357 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L357)

<a id="binding-c520c505e400b990"></a> `SM90_Verify_PipelineAsync / Cluster4x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，366 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L366)

<a id="binding-c84817a15b16346d"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，447 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L447)

<a id="binding-4c5674a1feffa70c"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage11`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，456 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L456)

<a id="binding-1a4fe6f753b4be38"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，375 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L375)

<a id="binding-86cf5d1bb9cf530f"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage3`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，384 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L384)

<a id="binding-0a6d678e0b1f7f7d"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage4`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，393 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L393)

<a id="binding-2fffdb288befe937"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，402 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L402)

<a id="binding-343a7bd39bfd622b"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage6`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，411 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L411)

<a id="binding-9ade5114531866e9"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，420 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L420)

<a id="binding-3d65ac8b0bc13f3c"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage8`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，429 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L429)

<a id="binding-181238ea515bcc39"></a> `SM90_Verify_PipelineAsync / Cluster4x4_Stage9`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_async.cu，438 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_async.cu#L438)

<a id="binding-1e1d2e3c340e4c39"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x1_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，295 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L295)

<a id="binding-5e4408b9d093cf89"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，277 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L277)

<a id="binding-232627ac67d3b683"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x1_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，286 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L286)

<a id="binding-dbb6bdb6f00cca70"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x2_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，367 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L367)

<a id="binding-849ed135d6c5f963"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，349 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L349)

<a id="binding-84259b77db282105"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，358 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L358)

<a id="binding-cbfb1b2f5c435d50"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，412 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L412)

<a id="binding-86f0320baa5c0495"></a> `SM90_Verify_PipelineTmaAsync / Cluster1x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，421 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L421)

<a id="binding-d988f1243e900be5"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，376 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L376)

<a id="binding-e981b975b4b87c11"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，385 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L385)

<a id="binding-d9c6d3d75cdeab9d"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x2_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，322 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L322)

<a id="binding-13a417e076b5d90a"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，304 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L304)

<a id="binding-47c558b159cb13d1"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x2_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，313 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L313)

<a id="binding-bbdb03656a21628a"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，430 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L430)

<a id="binding-784ef3697c42bdd0"></a> `SM90_Verify_PipelineTmaAsync / Cluster2x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，439 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L439)

<a id="binding-d0c566e563533a7d"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，394 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L394)

<a id="binding-1b81a992d8c4533c"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，403 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L403)

<a id="binding-e312780687f45458"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，448 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L448)

<a id="binding-2be9cdce189489fb"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，457 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L457)

<a id="binding-8f8994d3bab65107"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x4_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，340 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L340)

<a id="binding-28393b3d7d4cdc77"></a> `SM90_Verify_PipelineTmaAsync / Cluster4x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async.cu，331 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async.cu#L331)

<a id="binding-813e1d0c44cc2962"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x1_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，366 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L366)

<a id="binding-648149adad0cb22c"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，348 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L348)

<a id="binding-320c1152f76870f4"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x1_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，357 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L357)

<a id="binding-ff14a90e1fce28f3"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，438 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L438)

<a id="binding-59aed9665a590edd"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，447 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L447)

<a id="binding-0f0b4ee53bdd3824"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，474 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L474)

<a id="binding-de7c1dca3e8855f9"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster1x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，483 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L483)

<a id="binding-501613c3c703e8cc"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，420 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L420)

<a id="binding-27f3b58caed55db9"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，429 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L429)

<a id="binding-027ab7e78a22b377"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，375 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L375)

<a id="binding-9ef9f0ea795ea84d"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x2_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，384 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L384)

<a id="binding-d05d5fea268de8a9"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，393 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L393)

<a id="binding-7f5da92ca28b8185"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，492 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L492)

<a id="binding-5080e6fa1763edbc"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster2x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 2×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，501 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L501)

<a id="binding-8528dca29f1a5559"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，456 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L456)

<a id="binding-1bd0a4eed78a3c65"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x1_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，465 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L465)

<a id="binding-d1016e4de28a09ec"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，510 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L510)

<a id="binding-6a28ed178ce903f0"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，519 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L519)

<a id="binding-5f81bc60637d94a4"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x4_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，402 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L402)

<a id="binding-6ccfcf558191a6cd"></a> `SM90_Verify_PipelineTmaAsync_WS / Cluster4x4_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 4×4×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized.cu，411 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L411)

<a id="binding-7c6659b8f39b2fbd"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x1_Stage10`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，419 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L419)

<a id="binding-a3618edc8b9ec077"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x1_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，401 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L401)

<a id="binding-a3e3654d46ab64a6"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x1_Stage5`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，410 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L410)

<a id="binding-bdca04ae5e262414"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x2_Stage2`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，491 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L491)

<a id="binding-f28e47f4fc3234b9"></a> `SM90_Verify_PipelineTmaAsync_WS_Persistent / Cluster1x2_Stage7`。编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED。cluster 形状采用 1×2×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [pipeline_tma_async_warp_specialized_persistent.cu，500 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L500)

[返回PORTABLE pipeline 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
