# 历史原工况 · memory（2）

这些是旧稿中可以定位到原始物理区间的数值/源例。保留作者年代、卡型或前端范围；现有目标须按相应协议独立复查。

<a id="history-4a39ac9266be6d"></a> **nvidia/blackwell/any/cutedsl · cutedsl-nvfp4-gemm-tutorial**。旧稿中的操作和作用域分别为 `tcgen05.Cp4x32x128bOp`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。；`tcgen05.CtaGroup.ONE`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。；`tcgen05.make_s2t_copy`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-nvfp4-gemm-tutorial.md@147–151`。

<a id="history-bc16761b211088"></a> **nvidia/blackwell/any/cutedsl · cutedsl-nvfp4-gemm-tutorial**。旧稿中的操作和作用域分别为 `tcgen05.Field.ACCUMULATE`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-nvfp4-gemm-tutorial.md@159–161`。

<a id="history-42943108ef32d0"></a> **nvidia/blackwell/any/cutedsl · cutedsl-nvfp4-gemm-tutorial**。旧稿中的操作和作用域分别为 `tcgen05.Field.SFA`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。；`tcgen05.Field.SFB`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。；`tcgen05.Field.ACCUMULATE`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-nvfp4-gemm-tutorial.md@178–185`。

<a id="history-d3005f9276d9ca"></a> **nvidia/blackwell/any/cutedsl · cutedsl-nvfp4-gemm-tutorial**。旧稿中的操作和作用域分别为 `tcgen05.Ld32x32bOp`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。；`tcgen05.Repetition.x128`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。该形式的向量宽或重复数为 128。；`tcgen05.Pack.NONE`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。；`tcgen05.make_tmem_copy`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-nvfp4-gemm-tutorial.md@197–202`。

<a id="history-2a00b41b1fbf68"></a> **nvidia/blackwell/any/cutedsl · cutedsl-sm100-helper-api**。在此旧稿的 `5th-gen MMA (UMMA / tcgen05)` 行，按其原表头读得 `SM100 capability` `5th-gen MMA (UMMA / tcgen05)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-sm100-helper-api.md@32–32`。

<a id="history-84aff30bb7e4c4"></a> **nvidia/blackwell/any/cutedsl · cutedsl-sm100-helper-api**。在此旧稿的 `Block-scaled MMA (MXFP/NVFP4)` 行，按其原表头读得 `SM100 capability` `Block-scaled MMA (MXFP/NVFP4)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-sm100-helper-api.md@33–33`。

<a id="history-5d967bf21c61c8"></a> **nvidia/blackwell/any/cutedsl · cutedsl-sm100-helper-api**。在此旧稿的 `CTA-pair / 2-SM cooperation` 行，按其原表头读得 `SM100 capability` `CTA-pair / 2-SM cooperation`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-sm100-helper-api.md@34–34`。

<a id="history-d3d5fc79fb6b7a"></a> **nvidia/blackwell/any/cutedsl · cutedsl-sm100-helper-api**。旧稿中的操作和作用域分别为 `tcgen05.OperandMajorMode.K`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。；`tcgen05.CtaGroup.ONE`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。；`tcgen05.OperandSource.SMEM`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-sm100-helper-api.md@54–58`。

<a id="history-6cac6f0bf94ae1"></a> **nvidia/blackwell/any/cutedsl · cutedsl-sm100-helper-api**。旧稿中的操作和作用域分别为 `tcgen05.CtaGroup.TWO`：第五代 Tensor Core 操作，按次级操作选择 Tensor Memory、描述符或 barrier。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/ref-docs/cutedsl/cutedsl-sm100-helper-api.md@83–86`。

<a id="history-a9d69212c7640f"></a> **nvidia/generic/any/cutedsl · cutedsl-programming-model**。在此旧稿的 `cutlass.Float32` 行，按其原表头读得 `Type` `cutlass.Float32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutedsl-programming-model.md@82–82`。

<a id="history-4feafe29dd783d"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。旧稿中的操作和作用域分别为 `mma.call`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@47–52`。

<a id="history-1e191896b82f06"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `f16 * f16 + {f16,f32} => {f16,f32}` 行，按其原表头读得 `Data Type` `f16 * f16 + {f16,f32} => {f16,f32}`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@313–313`。

<a id="history-2060c5423bd3e6"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `bf16 * bf16 + {f16,f32} => {bf16,f32}` 行，按其原表头读得 `Data Type` `bf16 * bf16 + {f16,f32} => {bf16,f32}`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@314–314`。

<a id="history-4f08eb3ac5dfc3"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `{f32,tf32} * {f32,tf32} + f32 => f32` 行，按其原表头读得 `Data Type` `{f32,tf32} * {f32,tf32} + f32 => f32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@315–315`。

<a id="history-b5f02c6cf7f041"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `s8 * s8 + s32 => {s32,s8}` 行，按其原表头读得 `Data Type` `s8 * s8 + s32 => {s32,s8}`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@316–316`。

<a id="history-ae7371a6133fd6"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `f64 * f64 + f64 => f64` 行，按其原表头读得 `Data Type` `f64 * f64 + f64 => f64`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@317–317`。

<a id="history-487f07445b6821"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `Simt` 行，按其原表头读得 `Data Type` `f32, f64, f16, s8`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@323–323`。

<a id="history-96a847c5a244ea"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `WmmaTensorOp` 行，按其原表头读得 `Data Type` `f16, s8, s4, b1`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@324–324`。

<a id="history-601984a45ca3f0"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `TensorOp` 行，按其原表头读得 `Data Type` `f16, bf16, tf32, s8, s4, b1, f64, cf32, cf64`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@325–325`。

<a id="history-e21d294fbf14b0"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `SpTensorOp` 行，按其原表头读得 `Data Type` `f16, bf16, tf32, s8, s4`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@326–326`。

<a id="history-8c12fcda9b7d64"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `Dense GEMM` 行，按其原表头读得 `SM100 (Blackwell)` `1SM / 2SM`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@332–332`。

<a id="history-7b7e08d36085a0"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `Block-Scaled MMA` 行，按其原表头读得 `SM100 (Blackwell)` `MXF8/F6/F4, NVF4`, `SM120 (GeForce Blackwell)` `MXF8/F6/F4, NVF4`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@333–333`。

<a id="history-d487a7baa5a2d8"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `Sparse GEMM` 行，按其原表头读得 `SM100 (Blackwell)` `1SM / 2SM`, `SM120 (GeForce Blackwell)` `F8/F6/F4`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@334–334`。

<a id="history-df724989fc988e"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `FastFP32 (9xBF16)` 行，按其原表头读得 `SM100 (Blackwell)` `1SM / 2SM`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@335–335`。

<a id="history-8a3fe865a40acf"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `Planar Complex` 行，按其原表头读得 `SM100 (Blackwell)` `1SM / 2SM`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@336–336`。

<a id="history-f93bf596dec88d"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `Interleaved Complex TF32` 行，按其原表头读得 `SM100 (Blackwell)` `1SM / 2SM`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@337–337`。

<a id="history-1745f531b54723"></a> **nvidia/generic/any/cutedsl · cutlass-3x-architecture**。在此旧稿的 `Mixed-Precision Input` 行，按其原表头读得 `SM100 (Blackwell)` `1SM / 2SM`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-3x-architecture.md@338–338`。

<a id="history-a351b2c3cb5b5a"></a> **nvidia/generic/any/cutedsl · cutlass-cute-fundamentals**。在此旧稿的 `1-D` 行，按其原表头读得 `Coordinate Type` `1-D`, `Example (Shape=(3,(2,3)))` `16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-cute-fundamentals.md@85–85`。

<a id="history-f4e36717ccbe63"></a> **nvidia/generic/any/cutedsl · cutlass-cute-fundamentals**。在此旧稿的 `R-D` 行，按其原表头读得 `Example (Shape=(3,(2,3)))` `(1, 5)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-cute-fundamentals.md@86–86`。

<a id="history-8ba749b1e781df"></a> **nvidia/generic/any/cutedsl · cutlass-cute-fundamentals**。在此旧稿的 `Natural (h-D)` 行，按其原表头读得 `Example (Shape=(3,(2,3)))` `(1, (1, 2))`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-cute-fundamentals.md@87–87`。

<a id="history-4f19aa795f97f5"></a> **nvidia/generic/any/cutedsl · cutlass-cute-fundamentals**。在此旧稿的 `Single thread (FMA)` 行，按其原表头读得 `Thread Count` `1`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-cute-fundamentals.md@279–279`。

<a id="history-9b5ba287f76cce"></a> **nvidia/generic/any/cutedsl · cutlass-cute-fundamentals**。在此旧稿的 `Quadpair` 行，按其原表头读得 `Thread Count` `8`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-cute-fundamentals.md@280–280`。

<a id="history-00ba0bb53a73ae"></a> **nvidia/generic/any/cutedsl · cutlass-cute-fundamentals**。在此旧稿的 `Warp` 行，按其原表头读得 `Thread Count` `32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-cute-fundamentals.md@281–281`。

<a id="history-50914261b655fc"></a> **nvidia/generic/any/cutedsl · cutlass-cute-fundamentals**。在此旧稿的 `Warpgroup` 行，按其原表头读得 `Thread Count` `128`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-cute-fundamentals.md@282–282`。

<a id="history-34bb0bf5ced64f"></a> **nvidia/generic/any/cutedsl · cutlass-cute-fundamentals**。旧稿中的操作和作用域分别为 `mma.get_slice`：参与 warp 的 lane 提供 A/B/C fragment，矩阵形状和元素类型必须匹配。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-cute-fundamentals.md@287–291`。

<a id="history-752e01ee299fb5"></a> **nvidia/generic/any/cutedsl · cutlass-gemm-optimization**。在此旧稿的 `NT` 行，按其原表头读得 `A Stride` `(1, ldA)`, `B Stride` `(1, ldB)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-gemm-optimization.md@34–34`。

<a id="history-d9c0201aace9d2"></a> **nvidia/generic/any/cutedsl · cutlass-gemm-optimization**。在此旧稿的 `TN` 行，按其原表头读得 `A Stride` `(ldA, 1)`, `B Stride` `(ldB, 1)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-gemm-optimization.md@35–35`。

<a id="history-52ceceba8b8704"></a> **nvidia/generic/any/cutedsl · cutlass-quantization-block-scaled**。在此旧稿的 `NVFP4` 行，按其原表头读得 `SFVecSize` `16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-quantization-block-scaled.md@94–94`。

<a id="history-5829c7945e2d1f"></a> **nvidia/generic/any/cutedsl · cutlass-quantization-block-scaled**。在此旧稿的 `MXFP4` 行，按其原表头读得 `SFVecSize` `32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-quantization-block-scaled.md@95–95`。

<a id="history-bc3c18ca4e63e1"></a> **nvidia/generic/any/cutedsl · cutlass-quantization-block-scaled**。在此旧稿的 `MXFP6` 行，按其原表头读得 `SFVecSize` `32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-quantization-block-scaled.md@96–96`。

<a id="history-2a7c2bcfab1142"></a> **nvidia/generic/any/cutedsl · cutlass-quantization-block-scaled**。在此旧稿的 `MXFP8` 行，按其原表头读得 `SFVecSize` `32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-quantization-block-scaled.md@97–97`。

<a id="history-4a6dc02befbe0b"></a> **nvidia/generic/any/cutedsl · cutlass-quantization-block-scaled**。在此旧稿的 `Block-scaled MMA` 行，按其原表头读得 `SM90 (Hopper)` `Software (GmmaFP8Accumulation)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-quantization-block-scaled.md@370–370`。

<a id="history-0ff4836f2ee36a"></a> **nvidia/generic/any/cutedsl · cutlass-quantization-block-scaled**。在此旧稿的 `Runtime data type` 行，按其原表头读得 `SM100 (Blackwell)` `Supported (MXF8F6F4Format)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-quantization-block-scaled.md@373–373`。

<a id="history-bad4434f24211e"></a> **nvidia/generic/any/cutedsl · cutlass-quantization-block-scaled**。在此旧稿的 `Minimum precision` 行，按其原表头读得 `SM90 (Hopper)` `FP8 (E4M3/E5M2)`, `SM100 (Blackwell)` `FP4 (E2M1)`, `SM120 (GB GeForce)` `FP4 (E2M1)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/cutlass-quantization-block-scaled.md@375–375`。

<a id="history-bb9e4858cd837b"></a> **nvidia/generic/any/cutedsl · nvidia-cutedsl-arch-primitives**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。；`cp.async.bulk`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/nvidia-cutedsl-arch-primitives.md@245–250`。

<a id="history-3ea3785a2f1353"></a> **nvidia/generic/any/cutedsl · nvidia-cutedsl-arch-primitives**。旧稿中的操作和作用域分别为 `cp.async`：异步发起复制；按方向及 completion 形式确定何时可读目的区域。 源例的准确可汇编形式仍以相应 PTX ISA 和实际 target 构建为准。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/nvidia-cutedsl-arch-primitives.md@252–254`。

<a id="history-874d83520559ed"></a> **nvidia/generic/any/cutedsl · nvidia-cutedsl-arch-primitives**。在此旧稿的 `MmaTF32Op` 行，按其原表头读得 `MMA Type` `MmaTF32Op`, `Data Type` `TF32`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/nvidia-cutedsl-arch-primitives.md@343–343`。

<a id="history-7b8595287c96ce"></a> **nvidia/generic/any/cutedsl · nvidia-cutedsl-arch-primitives**。在此旧稿的 `MmaF16BF16Op` 行，按其原表头读得 `MMA Type` `MmaF16BF16Op`, `Data Type` `FP16/BF16`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/nvidia-cutedsl-arch-primitives.md@344–344`。

<a id="history-4c8473121f301c"></a> **nvidia/generic/any/cutedsl · nvidia-cutedsl-arch-primitives**。在此旧稿的 `MmaI8Op` 行，按其原表头读得 `MMA Type` `MmaI8Op`, `Data Type` `INT8`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/nvidia-cutedsl-arch-primitives.md@345–345`。

<a id="history-a5baddc536c2d5"></a> **nvidia/generic/any/cutedsl · nvidia-cutedsl-arch-primitives**。在此旧稿的 `MmaFP8Op` 行，按其原表头读得 `MMA Type` `MmaFP8Op`, `Data Type` `FP8`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/nvidia-cutedsl-arch-primitives.md@346–346`。

<a id="history-839fdc8336e20f"></a> **nvidia/generic/any/cutedsl · nvidia-cutedsl-arch-primitives**。在此旧稿的 `MmaMXF8Op` 行，按其原表头读得 `MMA Type` `MmaMXF8Op`, `Data Type` `MX FP8/FP6/FP4`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/nvidia-cutedsl-arch-primitives.md@347–347`。

<a id="history-106da97d895454"></a> **nvidia/generic/any/cutedsl · nvidia-cutedsl-arch-primitives**。在此旧稿的 `MmaMXF4Op` 行，按其原表头读得 `MMA Type` `MmaMXF4Op`, `Data Type` `MX FP4`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/nvidia-cutedsl-arch-primitives.md@348–348`。

<a id="history-545b418ea7fa9f"></a> **nvidia/generic/any/cutedsl · nvidia-cutedsl-arch-primitives**。在此旧稿的 `MmaMXF4NVF4Op` 行，按其原表头读得 `MMA Type` `MmaMXF4NVF4Op`, `Data Type` `MX FP4 NV`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/nvidia-cutedsl-arch-primitives.md@349–349`。

<a id="history-a09674f65dc01a"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `<= 16K` 行，按其原表头读得 `cluster_n` `1`, `Per SM` `16K`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@103–103`。

<a id="history-fdec666accd449"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `<= 32K` 行，按其原表头读得 `cluster_n` `2`, `Per SM` `16K`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@104–104`。

<a id="history-9972f5614393c2"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `<= 64K` 行，按其原表头读得 `cluster_n` `4`, `Per SM` `16K`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@105–105`。

<a id="history-afdfa49a20d84c"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `<= 128K` 行，按其原表头读得 `cluster_n` `8`, `Per SM` `16K`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@106–106`。

<a id="history-453fc7b1548a0a"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `> 128K` 行，按其原表头读得 `cluster_n` `16`, `Per SM` `16K`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@107–107`。

<a id="history-e8a83d9dfd7091"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `<= 16K` 行，按其原表头读得 `Without cluster` `~3.0 TB/s`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@345–345`。

<a id="history-dcd927498d6b32"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `32K` 行，按其原表头读得 `Without cluster` `~2.8 TB/s`, `With cluster` `~3.0 TB/s`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@346–346`。

<a id="history-f587e497ed64ab"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `65K` 行，按其原表头读得 `Without cluster` `~2.0 TB/s (register spilling!)`, `With cluster` `~3.0 TB/s`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@347–347`。

<a id="history-b70571fc663beb"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `131K` 行，按其原表头读得 `Without cluster` `~1.9 TB/s`, `With cluster` `~3.0 TB/s`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@348–348`。

<a id="history-5d351896bd2bc6"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `262K` 行，按其原表头读得 `With cluster` `~3.0 TB/s`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@349–349`。

<a id="history-f0de1e5cd13978"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `Online softmax` 行，按其原表头读得 `GMEM Read Count` `1 time`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@375–375`。

<a id="history-fdab48ae837467"></a> **nvidia/generic/any/cutedsl · quack-reduction-kernels**。在此旧稿的 `Two-pass` 行，按其原表头读得 `GMEM Read Count` `1 time (with cluster) / 2 times (without cluster)`。不能把文献表中的参考值直接当成眼前部署的测量。 原权限位置 `ebce3d75:gpu-wiki/docs/nvidia/common/ref-docs/cutedsl/quack-reduction-kernels.md@376–376`。

[返回历史原工况 专题](historical-techniques.md#memory) · [GPU Wiki 目录](../../README.md)
