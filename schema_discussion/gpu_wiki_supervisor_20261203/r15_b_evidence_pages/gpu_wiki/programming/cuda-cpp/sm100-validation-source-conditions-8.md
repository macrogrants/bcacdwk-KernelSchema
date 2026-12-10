# SM100 · 输入与测试条件（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-cb8405a2cecc0"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_2sm_f16_ptr_array / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L346)

<a id="rule-6239c1a4aa285"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L117)

<a id="rule-ffb8e28b3fd5a"></a> `SM100Only_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_group / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L175)

<a id="rule-a4af6b95c8df5"></a> `SM100Only_Device_Gemm_f16t_f16n_f16n_tensor_op_2sm_f32_group / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L233)

<a id="rule-3e1b163cf1071"></a> `SM100Only_Device_Gemm_f16t_f16n_f16n_tensor_op_2sm_f32_group / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L288)

<a id="rule-42871dd6053b0"></a> `SM100Only_Device_Gemm_f16n_f16t_f16t_tensor_op_1sm_f32_group / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L346)

<a id="rule-b831b081a035a"></a> `SM100Only_Device_Gemm_f16n_f16n_f16n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L404)

<a id="rule-433fb90bd95a3"></a> `SM100Only_Device_Gemm_f16t_f16t_f16t_tensor_op_1sm_f32_group / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L462)

<a id="rule-2de045b7b6fb3"></a> `SM100Only_Device_Gemm_f16t_f16t_f16n_tensor_op_2sm_f32_group / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L520)

<a id="rule-5a26c4c3c9ff1"></a> `SM100Only_Device_Gemm_f16t_f16t_f16t_tensor_op_2sm_f32_group / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L575)

<a id="rule-8119c2a343e33"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L117)

<a id="rule-d466762317d47"></a> `SM100Only_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_group / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L175)

<a id="rule-bb28ae6083a2c"></a> `SM100Only_Device_Gemm_f16t_f16n_f16n_tensor_op_2sm_f32_group / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L233)

<a id="rule-638356b36dad3"></a> `SM100Only_Device_Gemm_f16t_f16n_f16n_tensor_op_2sm_f32_group / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L288)

<a id="rule-340cb703e828e"></a> `SM100Only_Device_Gemm_f16n_f16t_f16t_tensor_op_1sm_f32_group / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L346)

<a id="rule-3463398fd719d"></a> `SM100Only_Device_Gemm_f16n_f16n_f16n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L404)

<a id="rule-08756b095f206"></a> `SM100Only_Device_Gemm_f16t_f16t_f16t_tensor_op_1sm_f32_group / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L462)

<a id="rule-22fee8899ea69"></a> `SM100Only_Device_Gemm_f16t_f16t_f16n_tensor_op_2sm_f32_group / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L520)

<a id="rule-b7e908a804488"></a> `SM100Only_Device_Gemm_f16t_f16t_f16t_tensor_op_2sm_f32_group / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L575)

<a id="rule-5331d6adefe24"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L116)

<a id="rule-82759ee61cbbf"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L173)

<a id="rule-d7daf779a7218"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L231)

<a id="rule-58addaa862b70"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_2sm_f32_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L289)

<a id="rule-a483989fff0b7"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_2sm_f32_ptr_array / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L344)

<a id="rule-3ec7626592054"></a> `SM100_Device_Gemm_f16n_f16t_f16t_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L402)

<a id="rule-a76dd58998476"></a> `SM100_Device_Gemm_f16n_f16n_f16n_tensor_op_1sm_f32_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L460)

<a id="rule-f828374b1f7a8"></a> `SM100_Device_Gemm_f16t_f16t_f16t_tensor_op_1sm_f32_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L518)

<a id="rule-064f1b2604627"></a> `SM100_Device_Gemm_f16t_f16t_f16n_tensor_op_2sm_f32_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L576)

<a id="rule-5b9961a12b525"></a> `SM100_Device_Gemm_f16t_f16t_f16t_tensor_op_2sm_f32_ptr_array / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L631)

<a id="rule-af26e33be2b9c"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L116)

<a id="rule-15cf986449279"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L173)

<a id="rule-5f68741810531"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L231)

<a id="rule-59bf21b28e120"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_2sm_f32_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L289)

<a id="rule-97316ebf4a54d"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_2sm_f32_ptr_array / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L344)

<a id="rule-92021f19a73cc"></a> `SM100_Device_Gemm_f16n_f16t_f16t_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L402)

<a id="rule-f15e2f73acd47"></a> `SM100_Device_Gemm_f16n_f16n_f16n_tensor_op_1sm_f32_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L460)

<a id="rule-4b1e21b208d91"></a> `SM100_Device_Gemm_f16t_f16t_f16t_tensor_op_1sm_f32_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L518)

<a id="rule-2491a311d37d1"></a> `SM100_Device_Gemm_f16t_f16t_f16n_tensor_op_2sm_f32_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L576)

<a id="rule-af1195216f2e0"></a> `SM100_Device_Gemm_f16t_f16t_f16t_tensor_op_2sm_f32_ptr_array / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L631)

<a id="rule-e526518f3b16c"></a> `SM100_Device_Gemm_f16t_f16n_f32n_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L116)

<a id="rule-0c90e85f2658e"></a> `SM100_Device_Gemm_f16t_f16n_f32n_tensor_op_1sm_f32_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L173)

<a id="rule-30c70a6787085"></a> `SM100_Device_Gemm_f16t_f16n_f32n_tensor_op_1sm_f32_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L231)

<a id="rule-dcdf26b71d0c7"></a> `SM100_Device_Gemm_f16t_f16n_f32n_tensor_op_2sm_f32_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L289)

<a id="rule-9ba066a51b640"></a> `SM100_Device_Gemm_f16t_f16n_f32t_tensor_op_2sm_f32_ptr_array / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L344)

<a id="rule-cc9556a7a2783"></a> `SM100_Device_Gemm_f16t_f16t_f32n_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L402)

<a id="rule-b5adcd028d6ec"></a> `SM100_Device_Gemm_f16n_f16t_f32n_tensor_op_1sm_f32_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L460)

<a id="rule-cc5ea92531390"></a> `SM100_Device_Gemm_f16n_f16t_f32n_tensor_op_1sm_f32_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L518)

<a id="rule-5740dd0d2fe5a"></a> `SM100_Device_Gemm_f16t_f16t_f32n_tensor_op_2sm_f32_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L576)

<a id="rule-9039e8ede7dba"></a> `SM100_Device_Gemm_f16n_f16n_f32n_tensor_op_2sm_f32_ptr_array / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L631)

<a id="rule-9f1c95cc8d22c"></a> `SM100_Device_Gemm_f16t_f16n_f32n_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L116)

<a id="rule-c17d3a954fa55"></a> `SM100_Device_Gemm_f16t_f16n_f32n_tensor_op_1sm_f32_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L173)

<a id="rule-219dc7598b041"></a> `SM100_Device_Gemm_f16t_f16n_f32n_tensor_op_1sm_f32_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L231)

<a id="rule-71e1dc8ea8e02"></a> `SM100_Device_Gemm_f16t_f16n_f32n_tensor_op_2sm_f32_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L289)

<a id="rule-677e6eaf3f77c"></a> `SM100_Device_Gemm_f16t_f16n_f32t_tensor_op_2sm_f32_ptr_array / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L344)

<a id="rule-2bb630894d5ac"></a> `SM100_Device_Gemm_f16t_f16t_f32n_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L402)

<a id="rule-bb399fc606a1e"></a> `SM100_Device_Gemm_f16n_f16t_f32n_tensor_op_1sm_f32_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L460)

<a id="rule-ae0e9b993ce18"></a> `SM100_Device_Gemm_f16n_f16t_f32n_tensor_op_1sm_f32_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L518)

<a id="rule-722d13f06ba38"></a> `SM100_Device_Gemm_f16t_f16t_f32n_tensor_op_2sm_f32_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L576)

<a id="rule-729dc932d4bb6"></a> `SM100_Device_Gemm_f16n_f16n_f32n_tensor_op_2sm_f32_ptr_array / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L631)

<a id="rule-f99eb9c9c0e43"></a> `SM100Only_Device_Gemm_f32n_f32t_f32n_simt_f32_align1 / 128x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L123)

<a id="rule-bf7dfac452174"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_simt_f32_align1 / 128x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L186)

<a id="rule-47df9fc4437aa"></a> `SM100Only_Device_Gemm_f32n_f32n_f32n_simt_f32_align1 / 64x32x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L255)

<a id="rule-42ac4126d9223"></a> `SM100Only_Device_Gemm_f32t_f32t_f32n_simt_f32_align1 / 64x32x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L318)

<a id="rule-eb60d507d89d6"></a> `SM100Only_Device_Gemm_f32n_f32t_f32n_simt_f32_align1 / 128x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L123)

<a id="rule-a2230f48ecdf7"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_simt_f32_align1 / 128x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L186)

<a id="rule-dceb11e332ecd"></a> `SM100Only_Device_Gemm_f32n_f32n_f32n_simt_f32_align1 / 64x32x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L255)

<a id="rule-65651a5b346c7"></a> `SM100Only_Device_Gemm_f32t_f32t_f32n_simt_f32_align1 / 64x32x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L318)

<a id="rule-866d17b192a90"></a> `SM100Only_Device_Gemm_f32n_f32t_f32n_simt_f32_align1_bias_relu / 128x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L124)

<a id="rule-75d2bdb0ab4e3"></a> `SM100Only_Device_Gemm_f32n_f32t_f32n_simt_f32_align1_bias_relu / 128x256x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L194)

<a id="rule-b3c754de10b94"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_simt_f32_align1_bias_relu / 64x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L264)

<a id="rule-95f03b8983a8a"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_simt_f32_align1_bias_relu / 64x32x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L334)

<a id="rule-6a3bed03d5561"></a> `SM100Only_Device_Gemm_f32n_f32t_f32n_simt_f32_align1_bias_relu / 128x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L124)

<a id="rule-d336695881194"></a> `SM100Only_Device_Gemm_f32n_f32t_f32n_simt_f32_align1_bias_relu / 128x256x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L194)

<a id="rule-1523f1e21179d"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_simt_f32_align1_bias_relu / 64x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L264)

<a id="rule-1283451357544"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_simt_f32_align1_bias_relu / 64x32x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L334)

<a id="rule-b0ac78259c86d"></a> `SM100Only_Device_Gemm_f32n_f32t_f32t_simt_f32_align1_ptr_array / 128x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L125)

<a id="rule-39199d441f229"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_simt_f32_align1_ptr_array / 128x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L190)

<a id="rule-ae3da44a76a02"></a> `SM100Only_Device_Gemm_f32n_f32n_f32t_simt_f32_align1_ptr_array / 64x256x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L261)

<a id="rule-25dd7759df088"></a> `SM100Only_Device_Gemm_f32t_f32t_f32n_simt_f32_align1_ptr_array / 64x256x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L326)

<a id="rule-5bd1b357432b0"></a> `SM100Only_Device_Gemm_f32n_f32t_f32t_simt_f32_align1_ptr_array / 128x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L125)

<a id="rule-219d406abed81"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_simt_f32_align1_ptr_array / 128x128x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L190)

<a id="rule-78f9f79464068"></a> `SM100Only_Device_Gemm_f32n_f32n_f32t_simt_f32_align1_ptr_array / 64x256x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L261)

<a id="rule-76e41374846d1"></a> `SM100Only_Device_Gemm_f32t_f32t_f32n_simt_f32_align1_ptr_array / 64x256x16`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L326)

<a id="rule-98a47c05b53bb"></a> `SM100_Device_Gemm_f32t_f32n_f32n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L117)

<a id="rule-fff2033f4fc5c"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_tensor_op_1sm_f32_group / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L175)

<a id="rule-b972b137626b3"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_tensor_op_2sm_f32_group / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L233)

<a id="rule-7a2b08baa7cb2"></a> `SM100Only_Device_Gemm_f32t_f32n_f32t_tensor_op_2sm_f32_group / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L288)

<a id="rule-3c1fe1751c234"></a> `SM100Only_Device_Gemm_f32t_f32t_f32n_tensor_op_1sm_f32_group / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L347)

<a id="rule-d7c8a24d1c335"></a> `SM100Only_Device_Gemm_f32n_f32n_f32n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L405)

<a id="rule-34e6da9f8f032"></a> `SM100Only_Device_Gemm_f32n_f32t_f32n_tensor_op_1sm_f32_group / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L463)

<a id="rule-26ea013cfd65d"></a> `SM100Only_Device_Gemm_f32t_f32t_f32n_tensor_op_2sm_f32_group / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L521)

<a id="rule-994a122fbac1f"></a> `SM100Only_Device_Gemm_f32n_f32n_f32n_tensor_op_2sm_f32_group / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L576)

<a id="rule-903dabd71bbbb"></a> `SM100_Device_Gemm_f32t_f32n_f32n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L117)

<a id="rule-83091ada21738"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_tensor_op_1sm_f32_group / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L175)

<a id="rule-024b75788b03f"></a> `SM100Only_Device_Gemm_f32t_f32n_f32n_tensor_op_2sm_f32_group / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L233)

<a id="rule-3e135955e2a8e"></a> `SM100Only_Device_Gemm_f32t_f32n_f32t_tensor_op_2sm_f32_group / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L288)

<a id="rule-4a7e572de180a"></a> `SM100Only_Device_Gemm_f32t_f32t_f32n_tensor_op_1sm_f32_group / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L347)

<a id="rule-a1772e0f31d87"></a> `SM100Only_Device_Gemm_f32n_f32n_f32n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L405)

<a id="rule-c1b9804701873"></a> `SM100Only_Device_Gemm_f32n_f32t_f32n_tensor_op_1sm_f32_group / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L463)

<a id="rule-0011825000bea"></a> `SM100Only_Device_Gemm_f32t_f32t_f32n_tensor_op_2sm_f32_group / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L521)

[返回SM100 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-d9935fe34)
