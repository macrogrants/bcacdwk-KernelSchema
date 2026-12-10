# SM90 · 输入与测试条件（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-6098911c6a4e0"></a> 入口要求 `alpha.dtype() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm90.cu#L103)

<a id="rule-50b806ac6b89f"></a> 入口要求 `cu_seqlens.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm90.cu#L83)

<a id="rule-2bed2c61237e1"></a> 入口要求 `input_state.dtype() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm90.cu#L124)

<a id="rule-6a8fbf35b6fac"></a> 入口要求 `k.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm90.cu#L81)

<a id="rule-da69a00123269"></a> 入口要求 `output_state->dtype() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm90.cu#L91)

<a id="rule-f830b127d3698"></a> 入口要求 `q.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm90.cu#L80)

<a id="rule-c21188cdb1894"></a> 入口要求 `v.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm90.cu#L82)

<a id="rule-1891cb4462fed"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 128x128x64_ActReLu_Bin0NoOp_Bin1Plus_UnaryNegate`。测试要求 `!EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L232)

<a id="rule-a9366f615d5f6"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 128x128x64_ActReLu_Bin0NoOp_Bin1Plus_UnaryNegate`。测试要求 `!EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L232)

<a id="rule-a2f7b9d383468"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActIdentity_Bin0Plus_Bin1NoOp_UnaryIdentity`。测试要求 `!EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L87)

<a id="rule-86375a10cdca5"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActIdentity_Bin0Plus_Bin1NoOp_UnaryIdentity`。测试要求 `!EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L87)

<a id="rule-fee0112f7bc03"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActIdentity_Bin0Plus_Bin1NoOp_UnaryIdentity`。测试要求 `!EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L88)

<a id="rule-524222f6d3e49"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActIdentity_Bin0Plus_Bin1NoOp_UnaryIdentity`。测试要求 `!EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L88)

<a id="rule-6166a6131c536"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActIdentity_Bin0Plus_Bin1NoOp_UnaryIdentity`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L86)

<a id="rule-4d38d142156e5"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Plus_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L135)

<a id="rule-66653d4477656"></a> `SM90_Device_Gemm_f16n_f16t_f16t_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L184)

<a id="rule-df07b2b358f24"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized_tensor_broadcast / 64x128x64_2x2x1_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L281)

<a id="rule-bccdbddd3e0dd"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActIdentity_Bin0Plus_Bin1NoOp_UnaryIdentity`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L86)

<a id="rule-93ed78e821183"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Plus_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L135)

<a id="rule-aa0ff74dd178c"></a> `SM90_Device_Gemm_f16n_f16t_f16t_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L184)

<a id="rule-7587e18227b27"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized_tensor_broadcast / 64x128x64_2x2x1_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L281)

<a id="rule-48e4a8a4a24f4"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L92)

<a id="rule-b289f037a948a"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish_PerColBias`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L140)

<a id="rule-f1341d0582948"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L92)

<a id="rule-933bf0cdbbf41"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish_PerColBias`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L140)

<a id="rule-87994a1b521ff"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast / 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L92)

<a id="rule-52af0c0906178"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast / 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsBinaryOp0Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L92)

<a id="rule-c4950bb997a71"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Plus_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L136)

<a id="rule-7bb891f235885"></a> `SM90_Device_Gemm_f16n_f16t_f16t_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L185)

<a id="rule-fe0325d2d75fd"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 128x128x64_ActReLu_Bin0NoOp_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L233)

<a id="rule-fd19cde264031"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized_tensor_broadcast / 64x128x64_2x2x1_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L282)

<a id="rule-2aed3e9b1f740"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Plus_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L136)

<a id="rule-6035105c1dd9b"></a> `SM90_Device_Gemm_f16n_f16t_f16t_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L185)

<a id="rule-11a7994b9ea3f"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 128x128x64_ActReLu_Bin0NoOp_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L233)

<a id="rule-4cb7902379561"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized_tensor_broadcast / 64x128x64_2x2x1_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L282)

<a id="rule-4301eb237ab25"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L93)

<a id="rule-490bd1dc9d3fb"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish_PerColBias`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L141)

<a id="rule-010392242e0d4"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L93)

<a id="rule-4ae56b88d7ccb"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish_PerColBias`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L141)

<a id="rule-741ee60040d14"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast / 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L93)

<a id="rule-5f43d39a26cba"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast / 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsBinaryOp1Enabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L93)

<a id="rule-fe3c476b14150"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Plus_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L137)

<a id="rule-9c619430b4e2f"></a> `SM90_Device_Gemm_f16n_f16t_f16t_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L186)

<a id="rule-230ec7de2f1a3"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 128x128x64_ActReLu_Bin0NoOp_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L234)

<a id="rule-a7cbdb2b90d24"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized_tensor_broadcast / 64x128x64_2x2x1_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L283)

<a id="rule-453be1d2b3c94"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Plus_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L137)

<a id="rule-3b8628f91d0b7"></a> `SM90_Device_Gemm_f16n_f16t_f16t_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L186)

<a id="rule-80d50a0ed92e1"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 128x128x64_ActReLu_Bin0NoOp_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L234)

<a id="rule-d8f48c2cb56af"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized_tensor_broadcast / 64x128x64_2x2x1_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L283)

<a id="rule-0ad62ddf88cf3"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L94)

<a id="rule-428f61907a82e"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish_PerColBias`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L142)

<a id="rule-be1e659a036a9"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L94)

<a id="rule-0f9cd9d7051ca"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish_PerColBias`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L142)

<a id="rule-24f5e17068084"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast / 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L94)

<a id="rule-bd5032b1b56fc"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast / 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试要求 `EpilogueOp::IsUnaryOpEnabled` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L94)

<a id="rule-3f3ed936ca45d"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array / 128x128x64_2x2x1_direct_store`。测试驱动 `TestAll<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L179)

<a id="rule-4ff5fb3a319dc"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array / 128x128x64_2x2x1_direct_store`。测试驱动 `TestAll<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L179)

<a id="rule-6fdb5ba78758f"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong / 128x128x64_2x2x1_direct_store`。测试驱动 `TestAll<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L179)

<a id="rule-d3ea4a389dd54"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong / 128x128x64_2x2x1_direct_store`。测试驱动 `TestAll<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L179)

<a id="rule-5f4e0e82d5dc6"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array / 128x128x64_2x2x1_direct_store`。测试驱动 `TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L178)

<a id="rule-facb0ce46e6af"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array / 128x128x64_2x2x1_direct_store`。测试驱动 `TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L178)

<a id="rule-367873590146f"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong / 128x128x64_2x2x1_direct_store`。测试驱动 `TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L178)

<a id="rule-9b9b0d63a814f"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong / 128x128x64_2x2x1_direct_store`。测试驱动 `TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L178)

<a id="rule-94fb221e4d6e5"></a> `SM90_Device_Gett_f16t_f16n_f16n_tensor_op_gmma_f16 / 8x8x8x8x8x8`。测试要求 `cuda_err == cudaSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L162)

<a id="rule-75771664957c5"></a> `SM90_Device_Gett_f16t_f16n_f16n_tensor_op_gmma_f16 / 8x8x8x8x8x8`。测试要求 `cuda_err == cudaSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L174)

<a id="rule-681392cb9a497"></a> `SM90_Device_Gett_f16t_f16n_f16n_tensor_op_gmma_f16 / 8x8x8x8x8x8`。测试要求 `cuda_err == cudaSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L162)

<a id="rule-ca666afef90f0"></a> `SM90_Device_Gett_f16t_f16n_f16n_tensor_op_gmma_f16 / 8x8x8x8x8x8`。测试要求 `cuda_err == cudaSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L174)

<a id="rule-62573a6779de2"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_AuxLoadF16_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L118)

<a id="rule-89d884b1d914b"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_AuxLoadNoSmemF16_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L172)

<a id="rule-35702b20c8e17"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_AuxLoadF16_ColumnMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L229)

<a id="rule-4275c0b4ab718"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 128x128x64_2x2x1_AuxLoadF32_ColumnMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L286)

<a id="rule-af038c9e25092"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_AuxLoadF16_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L118)

<a id="rule-736ec157e9b53"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_AuxLoadNoSmemF16_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L172)

<a id="rule-89027dad74ffc"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_AuxLoadF16_ColumnMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L229)

<a id="rule-a121d060813c6"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 128x128x64_2x2x1_AuxLoadF32_ColumnMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L286)

<a id="rule-ff0ed05541048"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_ReLU`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L101)

<a id="rule-1433631289804"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_ReLU_Legacy`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L150)

<a id="rule-dc58d46370427"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_ReLU`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L199)

<a id="rule-5720d0bcc952c"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_GELU`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L243)

<a id="rule-3ec0475d4607f"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_ReLU_NoStoreT`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L287)

<a id="rule-08837ac6be404"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_Negate`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L332)

<a id="rule-a7cd70d9ea457"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_ReLU`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L377)

<a id="rule-b2b4e397a341d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_ReLU_VoidC`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L422)

<a id="rule-7a9a2c5a6dfe5"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF16_ReLU_VoidC`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L467)

<a id="rule-d22b4b2371c4f"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasS8_ReLU_VoidC_U1Aux`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L513)

<a id="rule-267bfe6039fe0"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_dReLU_dBias_VoidC`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L558)

<a id="rule-611df68d50058"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_dGELU_VoidC`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L603)

<a id="rule-56957d638396d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_ReLU`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L101)

<a id="rule-dd19c77d4ca62"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_ReLU_Legacy`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L150)

<a id="rule-a6963e421120f"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_ReLU`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L199)

<a id="rule-766b0441af22f"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_GELU`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L243)

<a id="rule-775fd63dcafae"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_ReLU_NoStoreT`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L287)

<a id="rule-81c738873464f"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_Negate`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L332)

<a id="rule-d3c8ccb1e7791"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_ReLU`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L377)

<a id="rule-f883acdcf09c6"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF32_ReLU_VoidC`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L422)

<a id="rule-c5a27b22fb8d6"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasF16_ReLU_VoidC`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L467)

<a id="rule-2aeb4764c3ea7"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_BiasS8_ReLU_VoidC_U1Aux`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L513)

<a id="rule-4025e93d5bb2f"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_dReLU_dBias_VoidC`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L558)

<a id="rule-a5f84e4c67dde"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_dGELU_VoidC`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L603)

<a id="rule-d4f5d7245f459"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_EVTDAG`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_dag.cu#L115)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
