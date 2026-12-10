# SM80 · 输入与测试条件（28）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9fa43d9d26769"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x64x256_64x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L189)

<a id="rule-d5b1936786e1b"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x64x256_32x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L209)

<a id="rule-7dbeb1d7e9cdd"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L229)

<a id="rule-618f84d439985"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L249)

<a id="rule-76cf6ffb1028c"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32_align8 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L269)

<a id="rule-b3e195dfbcb9b"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L289)

<a id="rule-95fbfc39f13fc"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x64x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L309)

<a id="rule-b69110931f076"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L329)

<a id="rule-943911659f1ac"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x128x128_32x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L349)

<a id="rule-7a4a9cf82e881"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x64x128_64x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L369)

<a id="rule-fb084187799fd"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x64x128_32x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L389)

<a id="rule-6745023383045"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x256x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L69)

<a id="rule-36b1eded0b374"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x128x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L89)

<a id="rule-54f6d5e09587a"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x128x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L109)

<a id="rule-5e25cb4373d3a"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x64x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L129)

<a id="rule-7115d4152a19d"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x256x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L149)

<a id="rule-6dd7e511c5ebf"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x128x256_32x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L169)

<a id="rule-8f72b14c3bae3"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x64x256_64x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L189)

<a id="rule-d985ab1d9fe57"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x64x256_32x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L209)

<a id="rule-18443984a269f"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L229)

<a id="rule-635bb9362d746"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L249)

<a id="rule-353ed126ddd9f"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32_align8 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L269)

<a id="rule-bdbe8577aba6c"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L289)

<a id="rule-c92a0426302a2"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x64x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L309)

<a id="rule-11036756e2001"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L329)

<a id="rule-600e03078eedd"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x128x128_32x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L349)

<a id="rule-9776b2147ceb8"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x64x128_64x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L369)

<a id="rule-e267110dbf5f4"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x64x128_32x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L389)

<a id="rule-c86f3395f94bd"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x256x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L69)

<a id="rule-0545d7d417742"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x128x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L89)

<a id="rule-5005c8733cdb7"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x128x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L109)

<a id="rule-35ac0883a9b04"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x64x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L129)

<a id="rule-e5f6073063e8e"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x256x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L149)

<a id="rule-e81138eeb0046"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x128x256_32x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L169)

<a id="rule-cb9d45d26914b"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x64x256_64x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L189)

<a id="rule-7ca18f5f076d9"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x64x256_32x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L209)

<a id="rule-1aca0689c6fbb"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L229)

<a id="rule-f71e4333eb158"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L249)

<a id="rule-3ece3add256ef"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32_align8 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L269)

<a id="rule-8014fb3a9c5f2"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L289)

<a id="rule-27966bb3160ac"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x64x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L309)

<a id="rule-6b1cc19405a60"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L329)

<a id="rule-d40cf281d791f"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x128x128_32x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L349)

<a id="rule-a47d578d1d3d4"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x64x128_64x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L369)

<a id="rule-f6af853f61f8a"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 16x128x256_16x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L403)

<a id="rule-a61b7ff61cea2"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 16x256x256_16x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L437)

<a id="rule-437700324efc9"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x64x128_32x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L457)

<a id="rule-c9404883c85a5"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x64x128_16x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L491)

<a id="rule-7573a0c2157c0"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x128_16x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L525)

<a id="rule-e0055e5c56a04"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x128_32x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L559)

<a id="rule-fee86f4b65933"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x256x128_32x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L593)

<a id="rule-49defc00533ea"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x32x128_16x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L627)

<a id="rule-cf26abb15f881"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x32x128_32x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L661)

<a id="rule-dfaa92c8ba586"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x32x128_64x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L695)

<a id="rule-c67147bdfc08e"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x64x256_16x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L729)

<a id="rule-398ff44f4ec2d"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x256_16x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L763)

<a id="rule-81dadfdfa3d3e"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x256_32x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L797)

<a id="rule-9cf4b16c2bf20"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x256x256_32x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L831)

<a id="rule-6491651370f9a"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x32x256_16x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L865)

<a id="rule-67ad405cba08e"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x32x256_32x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L899)

<a id="rule-3d3270d68c3b9"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x32x256_64x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L933)

<a id="rule-313c7fb75be1e"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x256x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L69)

<a id="rule-4b649df94224d"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x128x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L89)

<a id="rule-a6f402a1bde7b"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x128x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L109)

<a id="rule-c18b2c106e73f"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x64x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L129)

<a id="rule-0aa860f3ce85f"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x256x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L149)

<a id="rule-ebfed94a073bc"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x128x256_32x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L169)

<a id="rule-76fe90c85594a"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x64x256_64x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L189)

<a id="rule-73cfafba2c3a9"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x64x256_32x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L209)

<a id="rule-912b0df9874ed"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L229)

<a id="rule-d3712d8203683"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L249)

<a id="rule-3b2335af0d157"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32_align8 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L269)

<a id="rule-064711d9fad19"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L289)

<a id="rule-955ee1da4375b"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x64x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L309)

<a id="rule-9090be17162ad"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L329)

<a id="rule-c22f752373c71"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x128x128_32x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L349)

<a id="rule-2887dab3567f5"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x64x128_64x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L369)

<a id="rule-2c713efa0b060"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 16x128x256_16x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L403)

<a id="rule-afb79effff27b"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 16x256x256_16x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L437)

<a id="rule-625d38cbe89eb"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x64x128_32x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L457)

<a id="rule-1970be2c89012"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x64x128_16x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L491)

<a id="rule-5a37e72cdb838"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x128_16x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L525)

<a id="rule-eb7fcccb99d02"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x128_32x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L559)

<a id="rule-38c359452c9af"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x256x128_32x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L593)

<a id="rule-d7762bde5fa00"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x32x128_16x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L627)

<a id="rule-2f61d7b66576e"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x32x128_32x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L661)

<a id="rule-7aea3518fdd13"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x32x128_64x32x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L695)

<a id="rule-d6be374c59fe2"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x64x256_16x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L729)

<a id="rule-b4a3fc52eba82"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x256_16x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L763)

<a id="rule-7b02aa2c3590d"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x256_32x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L797)

<a id="rule-c6cade563bcc2"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x256x256_32x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L831)

<a id="rule-d056cbb9bc06b"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x32x256_16x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L865)

<a id="rule-160310c96339d"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x32x256_32x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L899)

<a id="rule-b5394554ea774"></a> `SM80_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x32x256_64x32x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm80.cu#L933)

<a id="rule-26408f1fc0401"></a> `SM80_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 64x64x64_32x32x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm80.cu#L87)

<a id="rule-600bb1da20a1b"></a> `SM80_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 128x64x64_64x32x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm80.cu#L125)

<a id="rule-90b3fff7314f3"></a> `SM80_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 64x128x64_32x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm80.cu#L163)

<a id="rule-1d98b0f451059"></a> `SM80_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 128x128x64_64x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm80.cu#L201)

<a id="rule-5bea6ed996145"></a> `SM80_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 256x128x64_64x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm80.cu#L239)

<a id="rule-cfee7d83754b8"></a> `SM80_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 64x256x64_64x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm80.cu#L277)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
