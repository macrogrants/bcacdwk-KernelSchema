# SM90 · 类型如何绑定到实现（1）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-fe7f67fa82ea95"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kConjugate`, `cutlass::ComplexTransform::kNone`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm90.cu#L217)

<a id="body-c3c7ca239bf4cc"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kConjugate`, `cutlass::ComplexTransform::kNone`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm90.cu#L217)

<a id="body-a3c449d5e4ad57"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kConjugate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm90.cu#L190)

<a id="body-880a405f5126f3"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kConjugate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm90.cu#L190)

<a id="body-142af824663a1f"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm90.cu#L62)

<a id="body-fbc40038a3e2ab"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm90.cu#L81)

<a id="body-8bb2e3ce1c684e"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm90.cu#L100)

<a id="body-5586b48f415358"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm90.cu#L119)

<a id="body-f9abde1fa8a331"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm90.cu#L138)

<a id="body-8cc429c249737b"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm90.cu#L157)

<a id="body-059d5319b43feb"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm90.cu#L176)

<a id="body-982689045c471a"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm90.cu#L195)

<a id="body-35de95c36d520b"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm90.cu#L62)

<a id="body-bb3071f9ae50b7"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm90.cu#L81)

<a id="body-4d20444db2db8b"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm90.cu#L100)

<a id="body-65bbf839928814"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm90.cu#L119)

<a id="body-5bf1b1579b72e9"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm90.cu#L138)

<a id="body-74c5fd3d960a01"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm90.cu#L157)

<a id="body-d062ce6ad3cae6"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm90.cu#L176)

<a id="body-9cf15702da3c3e"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm90.cu#L195)

<a id="body-98ed61fb8c8ab4"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_sm90.cu#L9)

<a id="body-a3ec11b3cf0dd2"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_softcap_sm90.cu#L9)

<a id="body-8f718fea212879"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_sm90.cu#L9)

<a id="body-7b7b19ab9f1903"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_softcap_sm90.cu#L9)

<a id="body-03492ed5928029"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_sm90.cu#L9)

<a id="body-d72b030795c328"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 256, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_softcap_sm90.cu#L9)

<a id="body-874a91200f01ce"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_sm90.cu#L9)

<a id="body-096eddc418c75a"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 64, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_softcap_sm90.cu#L9)

<a id="body-995c166cb5649d"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_sm90.cu#L9)

<a id="body-903a7876c010a5"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 96, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_softcap_sm90.cu#L9)

<a id="body-317d6a0ee9fe28"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::half_t, 128, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_sm90.cu#L9)

<a id="body-4b2a0651029cc0"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::half_t, 128, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_softcap_sm90.cu#L9)

<a id="body-d41cf971efca1c"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::half_t, 192, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_sm90.cu#L9)

<a id="body-4926be8aa235df"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::half_t, 192, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_softcap_sm90.cu#L9)

<a id="body-98afef713b3bc6"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::half_t, 256, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_sm90.cu#L9)

<a id="body-6a8cc0b5bb8850"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::half_t, 256, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_softcap_sm90.cu#L9)

<a id="body-755f8525967e06"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::half_t, 64, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_sm90.cu#L9)

<a id="body-d1d57f61eae743"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::half_t, 64, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_softcap_sm90.cu#L9)

<a id="body-28dd64dd90817b"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::half_t, 96, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_sm90.cu#L9)

<a id="body-024869430faab3"></a> 在 `run_mha_bwd_` 实例中显式绑定 `90, cutlass::half_t, 96, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_softcap_sm90.cu#L9)

<a id="body-8775a6ce26f618"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `90, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_sm90.cu#L10)

<a id="body-6c554bf8500772"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `90, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_softcap_sm90.cu#L10)

<a id="body-7384397c02996e"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `90, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_sm90.cu#L10)

<a id="body-d3dcdde340441c"></a> 在 `run_mha_bwd_hdim128` 实例中显式绑定 `90, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_softcap_sm90.cu#L10)

<a id="body-79818a98508b79"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `90, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_sm90.cu#L10)

<a id="body-e5a3f52107a33c"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `90, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_softcap_sm90.cu#L10)

<a id="body-bfd26b7bae84ec"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `90, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_sm90.cu#L10)

<a id="body-ae8455ee648743"></a> 在 `run_mha_bwd_hdim192` 实例中显式绑定 `90, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_softcap_sm90.cu#L10)

<a id="body-cc19a54df74f23"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `90, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_sm90.cu#L10)

<a id="body-0abd285fe8cfc6"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `90, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_softcap_sm90.cu#L10)

<a id="body-735f81cb8d716b"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `90, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_sm90.cu#L10)

<a id="body-7c45ecb1ae766d"></a> 在 `run_mha_bwd_hdim256` 实例中显式绑定 `90, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_fp16_softcap_sm90.cu#L10)

<a id="body-1d3a509ba532aa"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `90, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_sm90.cu#L10)

<a id="body-64459d96597394"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `90, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_softcap_sm90.cu#L10)

<a id="body-9c6e7af0728089"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `90, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_sm90.cu#L10)

<a id="body-4e211a2f0f1cc6"></a> 在 `run_mha_bwd_hdim64` 实例中显式绑定 `90, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_fp16_softcap_sm90.cu#L10)

<a id="body-6b6d665eb3b221"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `90, cutlass::bfloat16_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_sm90.cu#L10)

<a id="body-b65186042f5269"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `90, cutlass::bfloat16_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_softcap_sm90.cu#L10)

<a id="body-72fcfdb573e4a5"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `90, cutlass::half_t, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_sm90.cu#L10)

<a id="body-6c66fcb30011e7"></a> 在 `run_mha_bwd_hdim96` 实例中显式绑定 `90, cutlass::half_t, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_fp16_softcap_sm90.cu#L10)

<a id="body-f07a43138f82b7"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, 128, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_sm90.cu#L8)

<a id="body-4830d8fe0a48ea"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, 128, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_packgqa_sm90.cu#L8)

<a id="body-53d111aff3dda3"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, 128, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_softcap_sm90.cu#L8)

<a id="body-32a45d35d9dd78"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, 128, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_softcap_packgqa_sm90.cu#L8)

<a id="body-3ec2c033aeba29"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, 128, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_sm90.cu#L8)

<a id="body-29030306f97dd0"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, 128, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_softcap_sm90.cu#L8)

<a id="body-ae81673dc9234d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, 128, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_split_sm90.cu#L8)

<a id="body-df5458ef3cc330"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, 128, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_split_softcap_sm90.cu#L8)

<a id="body-27945d224a7748"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, 128, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_split_sm90.cu#L8)

<a id="body-32d15e8bf0ed2c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 128, 128, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_paged_split_softcap_sm90.cu#L8)

<a id="body-12fd3fae0514f1"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 128, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_bf16_sm90.cu#L8)

<a id="body-c9aa21011c61c3"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 128, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_bf16_packgqa_sm90.cu#L8)

<a id="body-08614b3286a3e8"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 128, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_bf16_softcap_sm90.cu#L8)

<a id="body-492c4cae94889d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 128, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_bf16_softcap_packgqa_sm90.cu#L8)

<a id="body-087fb35b6b49bc"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 128, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_bf16_paged_sm90.cu#L8)

<a id="body-8cf9abea09729c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 128, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_bf16_paged_softcap_sm90.cu#L8)

<a id="body-e63cbb9b030e7b"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 128, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_bf16_split_sm90.cu#L8)

<a id="body-38ef1bdc92a3c0"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 128, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_bf16_split_softcap_sm90.cu#L8)

<a id="body-4011618c2c6c49"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 128, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_bf16_paged_split_sm90.cu#L8)

<a id="body-5444b73d7ae20d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 128, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_128_bf16_paged_split_softcap_sm90.cu#L8)

<a id="body-8a2c92f5887c35"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 192, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_sm90.cu#L8)

<a id="body-3323078bc32949"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 192, false, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_packgqa_sm90.cu#L8)

<a id="body-c78b6de68e619a"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 192, false, false, true, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_softcap_sm90.cu#L8)

<a id="body-ea99f70e1015f2"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 192, false, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_softcap_packgqa_sm90.cu#L8)

<a id="body-30aa5cba417c1b"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 192, false, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_sm90.cu#L8)

<a id="body-9ec65aa48562e9"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 192, false, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_softcap_sm90.cu#L8)

<a id="body-e90ee483154981"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 192, true, false, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_split_sm90.cu#L8)

<a id="body-3b9e5ac15b908a"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 192, true, false, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_split_softcap_sm90.cu#L8)

<a id="body-2a906a150a59a9"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 192, true, true, false, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_split_sm90.cu#L8)

<a id="body-dbe110a42d1a5d"></a> 在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::bfloat16_t, 192, 192, true, true, true, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim192_bf16_paged_split_softcap_sm90.cu#L8)

[返回SM90 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
