# BLACKWELL · 内核配置如何取值（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-33685f9d7bb68"></a> `81_blackwell_grouped_gemm_groupwise`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L106)

<a id="rule-9dde14f50d385"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L128)

<a id="rule-c279dd3388b24"></a> `87b_blackwell_geforce_fp8_bf16_gemm_groupwise`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L128)

<a id="rule-5ac0b28baba70"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L125)

<a id="rule-43afc638e40e9"></a> `87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`。缩放项 `ScaleGranularityN` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L125)

<a id="rule-43992fbe75fd2"></a> `86_blackwell_mixed_dtype`。缩放项 `ScaleGranularityN` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L114)

<a id="rule-3692232f31aec"></a> `86_blackwell_mixed_dtype`。缩放项 `ScaleGranularityN` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L114)

<a id="rule-c938ad56e5031"></a> `86_blackwell_mixed_dtype`。缩放项 `ScaleGranularityN` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L114)

<a id="rule-f4de12494f222"></a> `dense_gemm_2sm`。分支 `__name__ == '__main__'`。数据类型 `dtypes` 取 `(torch.float16, torch.float16, torch.float16)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L586)

<a id="rule-eb7d1e354b559"></a> `::DMA_KV_warp`。tile 配置 `NumPagePerCTATile` 取 `CTA_kvL / Page_Size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L237)

<a id="rule-245b5cb9b1a11"></a> `::DMA_KV_warp`。tile 配置 `Tiles_Per_Pi_Stage` 取 `Num_Page_Idx_Per_Stage / NumPagePerCTATile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L238)

<a id="rule-10824b899f244"></a> `::EPILOG_warp`。warp 数 `NumEpilogWarps` 取 `size<0>(sFmaxPartial)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1098)

<a id="rule-7518604aa7ce0"></a> `::EPILOG_warp`。warp 数 `NumEpilogWarps` 取 `size<0>(sFmaxPartial)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1015)

<a id="rule-ab7125dde3a23"></a> `::EPILOG_warp`。warp 配置 `NumQPerWarp` 取 `CTA_qHLocal * CTA_qL / NumEpilogWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1100)

<a id="rule-e5ccf7b37ea4e"></a> `::EPILOG_warp`。warp 配置 `NumQPerWarp` 取 `CTA_qHLocal * CTA_qL / NumEpilogWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1017)

<a id="rule-3a1c5dd5c0980"></a> `::EPILOG_warp`。分支 `条件分支 (work_tile_info.is_valid())，条件分支 (tid == 32)`。warp 配置 `WarpId` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1547)

<a id="rule-ab475e7c02308"></a> `::EPILOG_warp`。分支 `条件分支 (work_tile_info.is_valid())，条件分支 (tid == 32)`。warp 配置 `WarpId` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1468)

<a id="rule-afd9e95de9cb3"></a> `::EPILOG_warp`。分支 `条件分支 (work_tile_info.is_valid())，条件分支 (tid == 32)，前项的 else 分支，条件分支 (tid == 64)`。warp 配置 `WarpId` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1554)

<a id="rule-9698b7e99e2ee"></a> `::EPILOG_warp`。分支 `条件分支 (work_tile_info.is_valid())，条件分支 (tid == 32)，前项的 else 分支，条件分支 (tid == 64)`。warp 配置 `WarpId` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1475)

<a id="rule-153d4c7236a18"></a> `::EPILOG_warp`。分支 `条件分支 (work_tile_info.is_valid())，条件分支 (tid == 32)，前项的 else 分支，条件分支 (tid == 64)，前项的 else 分支，条件分支 (tid == 96)`。warp 配置 `WarpId` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1561)

<a id="rule-d2066ab4c3c0d"></a> `::EPILOG_warp`。分支 `条件分支 (work_tile_info.is_valid())，条件分支 (tid == 32)，前项的 else 分支，条件分支 (tid == 64)，前项的 else 分支，条件分支 (tid == 96)`。warp 配置 `WarpId` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L1482)

<a id="rule-f523fbb5192a5"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x1_Stage3`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L321)

<a id="rule-d211c29adcffb"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x1_Stage3`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L326)

<a id="rule-f07290b664fab"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x1_Stage3`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L326)

<a id="rule-d63105e675320"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x2_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L288)

<a id="rule-d9fb0d27285da"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x1_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L299)

<a id="rule-45789b0a06233"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x2_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L310)

<a id="rule-a874f1f38abfa"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x4_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L332)

<a id="rule-f8ecfdbc21fee"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x1_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L343)

<a id="rule-9447028a08139"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x4_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L354)

<a id="rule-3c4e0c543231c"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x2_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L365)

<a id="rule-a31f64e065cfd"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x4_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L376)

<a id="rule-5e547956418c8"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x2_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L293)

<a id="rule-c4742637dd551"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x1_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L304)

<a id="rule-5c83be276959a"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x2_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L315)

<a id="rule-f6167b0bddd0a"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x4_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L337)

<a id="rule-2562c552474c8"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x1_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L348)

<a id="rule-5df7a9d98f126"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x4_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L359)

<a id="rule-b8c301e4177c4"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x2_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L370)

<a id="rule-5f97c2cc7f68f"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x4_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L381)

<a id="rule-25581450808b6"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x2_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L293)

<a id="rule-87ea1ad249bea"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x1_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L304)

<a id="rule-aff69bd27320b"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x2_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L315)

<a id="rule-e96d52c9b11bb"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster1x4_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L337)

<a id="rule-788d9be2caf6f"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x1_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L348)

<a id="rule-51cc415cad8b2"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster2x4_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L359)

<a id="rule-5e63e8b8c4ec8"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x2_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L370)

<a id="rule-e359a220e6487"></a> `SM100_Verify_PipelineClusterLaunchControlAsync_WS / Cluster4x4_Stage4`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。流水级数 `Stages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L381)

<a id="rule-e2e56b322dac5"></a> `::gqa_host`。warp 数 `NumEpilogWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L2089)

<a id="rule-a32935d4bf745"></a> `::gqa_host`。warp 数 `NumEpilogWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L2010)

<a id="rule-150795bd8e081"></a> `::gqa_paged_host`。tile 配置 `NumPagePerCTATile` 取 `CTA_kvL / Page_Size`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L702)

<a id="rule-3055cc84a25ca"></a> `::gqa_paged_host`。tile 配置 `Tiles_Per_Pi_Stage_Host` 取 `Num_Page_Idx_Per_Stage / NumPagePerCTATile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L742)

<a id="rule-2d301271429b6"></a> `::gqa_paged_host`。warp 数 `NumEpilogWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L726)

<a id="rule-59c4e2d7eb5e8"></a> `CausalIndividualTileScheduler`。tile 配置 `TileH` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_causal_tile_scheduler.hpp#L48)

<a id="rule-a78a67191e5f4"></a> `CausalIndividualTileScheduler`。tile 配置 `TileQ` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_causal_tile_scheduler.hpp#L47)

<a id="rule-83c7fee985be5"></a> `CausalIndividualTileScheduler`。尺寸 `TileSize` 取 `TileQ * TileH`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_causal_tile_scheduler.hpp#L49)

<a id="rule-1f8ea44cbd77b"></a> `CausalIndividualTileScheduler::get_block_coord`。块配置 `block_idx` 取 `blockIdx.y * gridDim.x + blockIdx.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_causal_tile_scheduler.hpp#L90)

<a id="rule-c159861322a70"></a> `CausalIndividualTileScheduler::to_underlying_arguments`。tile 配置 `tile_max_q` 取 `grid.y / TileQ * TileQ`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_causal_tile_scheduler.hpp#L74)

<a id="rule-4540099c89902"></a> `CausalIndividualTileScheduler::to_underlying_arguments`。计数 `tile_col_count` 取 `grid.x / TileH`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/fmha_causal_tile_scheduler.hpp#L73)

<a id="rule-3e4ab78f0f812"></a> `CausalMask::get_masked_trip_count`。分支 `条件分支 (IsQBegin)，前项的 else 分支`。tile 配置 `offset_tile_q` 取 `(get<1>(problem_size) - get<0>(problem_size)) % get<1>(tile_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/fmha_fusion.hpp#L228)

<a id="rule-e0576d89ea458"></a> `CausalMask::get_masked_trip_count`。分支 `条件分支 (IsQBegin)，前项的 else 分支`。tile 配置 `offset_tile_q` 取 `(get<1>(problem_size) - get<0>(problem_size)) % get<1>(tile_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/fmha_fusion.hpp#L228)

<a id="rule-156105f235737"></a> `DenseGemmKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L209)

<a id="rule-21b985ebafe75"></a> `DenseGemmKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L207)

<a id="rule-3520be2b47716"></a> `DenseGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L217)

<a id="rule-1c68908c92dc0"></a> `DenseGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L215)

<a id="rule-48a5a4b0c3e32"></a> `DenseGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1238)

<a id="rule-13f8f4e2b4c6c"></a> `DenseGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1197)

<a id="rule-190cd0cef1c55"></a> `DenseGemmKernel._compute_stages`。坐标布局 `c_smem_layout_staged_one` 取 `sm100_utils.make_smem_layout_epi(c_dtype, c_layout, epi_tile, 1) if use_tma_store else None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1179)

<a id="rule-6263bd963beb2"></a> `DenseGemmKernel._compute_stages`。坐标布局 `c_smem_layout_staged_one` 取 `sm100_utils.make_smem_layout_epi(c_dtype, c_layout, epi_tile, 1) if use_tma_store else None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1138)

<a id="rule-36e0bb632f9ce"></a> `DenseGemmKernel._compute_stages`。数量 `num_ab_stage` 取 `(smem_capacity - (occupancy + 1) * (mbar_helpers_bytes + c_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1204)

<a id="rule-144a2eb1b553d"></a> `DenseGemmKernel._compute_stages`。数量 `num_ab_stage` 取 `(smem_capacity - (occupancy + 1) * (mbar_helpers_bytes + c_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1163)

<a id="rule-e7c5cc93ce611"></a> `DenseGemmKernel._compute_stages`。数量 `num_acc_stage` 取 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1162)

<a id="rule-d3b0c0dc92c42"></a> `DenseGemmKernel._compute_stages`。数量 `num_acc_stage` 取 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1121)

<a id="rule-bd877ac8a3923"></a> `DenseGemmKernel._compute_stages`。数量 `num_c_stage` 取 `2 if use_tma_store else 0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1164)

<a id="rule-b514b0717a850"></a> `DenseGemmKernel._compute_stages`。数量 `num_c_stage` 取 `2 if use_tma_store else 0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1123)

<a id="rule-084005c0898db"></a> `DenseGemmKernel._setup_attributes`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L245)

<a id="rule-f26f2f294734d"></a> `DenseGemmKernel._setup_attributes`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L244)

<a id="rule-2de02a47388ff"></a> `DenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_tiler[0], self.mma_tiler[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L246)

<a id="rule-696b32cdefd38"></a> `DenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_tiler[0], self.mma_tiler[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L245)

<a id="rule-e0f0638dc8043"></a> `DenseGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L251)

<a id="rule-a7aae7d59b319"></a> `DenseGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L250)

<a id="rule-8a6d82e9ed3eb"></a> `DenseGemmKernel._setup_attributes`。坐标布局 `self.c_smem_layout_staged` 取 `sm100_utils.make_smem_layout_epi(self.c_dtype, self.c_layout, self.epi_tile, self.num_c_stage) if self.use_tma_store else None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L309)

<a id="rule-af76dac394d84"></a> `DenseGemmKernel._setup_attributes`。坐标布局 `self.c_smem_layout_staged` 取 `sm100_utils.make_smem_layout_epi(self.c_dtype, self.c_layout, self.epi_tile, self.num_c_stage) if self.use_tma_store else None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L306)

<a id="rule-699885dab6627"></a> `DenseGemmKernel.is_valid_epilog_store_option`。几何形状 `cta_tile_shape_mn` 取 `(self.mma_tiler_mn[0] // (2 if self.use_2cta_instrs else 1), self.mma_tiler_mn[1])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1449)

<a id="rule-c02e56c4addca"></a> `DenseGemmKernel.is_valid_epilog_store_option`。几何形状 `cta_tile_shape_mn` 取 `(self.mma_tiler_mn[0] // (2 if self.use_2cta_instrs else 1), self.mma_tiler_mn[1])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1408)

<a id="rule-0b82704088786"></a> `DenseGemmKernel.is_valid_tensor_alignment.check_contiguous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1423)

<a id="rule-f866da25b72d7"></a> `DenseGemmKernel.is_valid_tensor_alignment.check_contiguous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L1382)

<a id="rule-3c2eacadfb53e"></a> `DenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_mnl` 取 `(cta_coord[0] // cute.size(tiled_mma.thr_id.shape), cta_coord[1], cta_coord[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L505)

<a id="rule-c68b97e38afd4"></a> `DenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_mnl` 取 `(cta_coord[0] // cute.size(tiled_mma.thr_id.shape), cta_coord[1], cta_coord[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L502)

<a id="rule-9dcbff4f39cda"></a> `DenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L495)

<a id="rule-28fa3434d1368"></a> `DenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_software_pipeline.py#L492)

<a id="rule-b6e673dca40d7"></a> `ExampleRunner`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L196)

<a id="rule-2524a1403fcbc"></a> `ExampleRunner`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L196)

<a id="rule-a4e6e3b57edc8"></a> `ExampleRunner`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L196)

<a id="rule-b2341892cfb2e"></a> `ExampleRunner`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L196)

<a id="rule-2d53bcd8dd9b0"></a> `ExampleRunner`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L197)

<a id="rule-3c923fc22f748"></a> `ExampleRunner`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L196)

<a id="rule-9f03f51c0461e"></a> `ExampleRunner`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L196)

<a id="rule-b88e7e768f984"></a> `ExampleRunner`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L196)

<a id="rule-b1faa944011ed"></a> `ExampleRunner`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L247)

[返回BLACKWELL 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2797aa103)
