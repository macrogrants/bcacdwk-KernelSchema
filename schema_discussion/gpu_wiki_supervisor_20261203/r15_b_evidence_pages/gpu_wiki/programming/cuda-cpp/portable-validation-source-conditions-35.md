# PORTABLE · 输入与测试条件（35）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c327defdfc83b"></a> 测试要求 `initialize_tensor(alpha.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2073)

<a id="rule-5fe5fefbdc75b"></a> 测试要求 `initialize_tensor(alpha.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1568)

<a id="rule-94c38e847c7b3"></a> 测试要求 `initialize_tensor(beta.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2075)

<a id="rule-9f60f22b710fb"></a> 测试要求 `initialize_tensor(beta.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2075)

<a id="rule-0b6bbe0c624bc"></a> 测试要求 `initialize_tensor(beta.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2075)

<a id="rule-ed02b5039a1b6"></a> 测试要求 `initialize_tensor(beta.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1570)

<a id="rule-6024bfe9650dc"></a> 测试要求 `initialize_tensor(alpha.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1324)

<a id="rule-dc79862997afc"></a> 测试要求 `initialize_tensor(alpha.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1254)

<a id="rule-f38e1a8c94d6b"></a> 测试要求 `initialize_tensor(alpha.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1324)

<a id="rule-86d998333770d"></a> 测试要求 `initialize_tensor(alpha.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1324)

<a id="rule-83479cd3dafd3"></a> 测试要求 `initialize_tensor(beta.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1331)

<a id="rule-99b3a23780db4"></a> 测试要求 `initialize_tensor(beta.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1261)

<a id="rule-1646db2786b32"></a> 测试要求 `initialize_tensor(beta.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1331)

<a id="rule-146ca06241403"></a> 测试要求 `initialize_tensor(beta.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1331)

<a id="rule-7bf8894514d02"></a> 测试要求 `initialize_tensor(bias.host_view(), init_bias, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2140)

<a id="rule-cdf388785f7ee"></a> 测试要求 `initialize_tensor(bias.host_view(), init_bias, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2140)

<a id="rule-693802bb99961"></a> 测试要求 `initialize_tensor(bias.host_view(), init_bias, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2140)

<a id="rule-f835beff2712b"></a> 测试要求 `initialize_tensor(bias.host_view(), init_bias, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1635)

<a id="rule-965f5efb05797"></a> 测试要求 `initialize_tensor(scale_A.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2128)

<a id="rule-fc66b6789f465"></a> 测试要求 `initialize_tensor(scale_A.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2128)

<a id="rule-64e8712e4eba7"></a> 测试要求 `initialize_tensor(scale_A.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2128)

<a id="rule-3aac5b5ce5a7b"></a> 测试要求 `initialize_tensor(scale_A.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1623)

<a id="rule-bb8be455b6a80"></a> 测试要求 `initialize_tensor(scale_A.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1348)

<a id="rule-4dbe18503c537"></a> 测试要求 `initialize_tensor(scale_A.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1278)

<a id="rule-3d361042bbe0c"></a> 测试要求 `initialize_tensor(scale_A.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1348)

<a id="rule-6ddb8cc1cca7a"></a> 测试要求 `initialize_tensor(scale_A.host_view(), init_scale, seed + 2023)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1348)

<a id="rule-cb800ce4d1e0e"></a> 测试要求 `initialize_tensor(scale_B.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2129)

<a id="rule-61d7a2b743694"></a> 测试要求 `initialize_tensor(scale_B.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2129)

<a id="rule-b6c6759452316"></a> 测试要求 `initialize_tensor(scale_B.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2129)

<a id="rule-e5f8ee71e8cf8"></a> 测试要求 `initialize_tensor(scale_B.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1624)

<a id="rule-06d5e2009f7ad"></a> 测试要求 `initialize_tensor(scale_B.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1349)

<a id="rule-e91db2ad6841a"></a> 测试要求 `initialize_tensor(scale_B.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1279)

<a id="rule-8dffdc190b9e5"></a> 测试要求 `initialize_tensor(scale_B.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1349)

<a id="rule-4877b289b545d"></a> 测试要求 `initialize_tensor(scale_B.host_view(), init_scale, seed + 2024)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1349)

<a id="rule-f60231a8f5b17"></a> 测试要求 `initialize_tensor(scale_C.host_view(), init_scale, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2130)

<a id="rule-ee01bdbfadd29"></a> 测试要求 `initialize_tensor(scale_C.host_view(), init_scale, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2130)

<a id="rule-143d9704a7829"></a> 测试要求 `initialize_tensor(scale_C.host_view(), init_scale, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2130)

<a id="rule-711833eea9069"></a> 测试要求 `initialize_tensor(scale_C.host_view(), init_scale, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1625)

<a id="rule-bd0afa6526e1f"></a> 测试要求 `initialize_tensor(scale_C.host_view(), init_scale, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1350)

<a id="rule-13fc9e2a66f61"></a> 测试要求 `initialize_tensor(scale_C.host_view(), init_scale, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1280)

<a id="rule-358c5e0fbbd51"></a> 测试要求 `initialize_tensor(scale_C.host_view(), init_scale, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1350)

<a id="rule-f5da990602efa"></a> 测试要求 `initialize_tensor(scale_C.host_view(), init_scale, seed + 2025)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1350)

<a id="rule-6857ae3a095e5"></a> 测试要求 `initialize_tensor(scale_D.host_view(), init_scale, seed + 2026)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2131)

<a id="rule-9503766cd65c3"></a> 测试要求 `initialize_tensor(scale_D.host_view(), init_scale, seed + 2026)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2131)

<a id="rule-73c8fcdd45153"></a> 测试要求 `initialize_tensor(scale_D.host_view(), init_scale, seed + 2026)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2131)

<a id="rule-9a8d6355a6247"></a> 测试要求 `initialize_tensor(scale_D.host_view(), init_scale, seed + 2026)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1626)

<a id="rule-35ef288410813"></a> 测试要求 `initialize_tensor(scale_D.host_view(), init_scale, seed + 2026)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1351)

<a id="rule-5d700d51d3a55"></a> 测试要求 `initialize_tensor(scale_D.host_view(), init_scale, seed + 2026)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1281)

<a id="rule-6d09f0acb64cf"></a> 测试要求 `initialize_tensor(scale_D.host_view(), init_scale, seed + 2026)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1351)

<a id="rule-be3dd98c635e3"></a> 测试要求 `initialize_tensor(scale_D.host_view(), init_scale, seed + 2026)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1351)

<a id="rule-a0912ad0ddc72"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L455)

<a id="rule-45c6e8e6b879f"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L455)

<a id="rule-1d12d2686424c"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L455)

<a id="rule-fde95d8915c79"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L461)

<a id="rule-64feb3d222139"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L456)

<a id="rule-5fb08cc949b67"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L456)

<a id="rule-3577d61b620c1"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L456)

<a id="rule-2fb781bc8ce16"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L462)

<a id="rule-e02f01d18c7dc"></a> 测试要求 `initialize_tensor(tensors_A[i].host_view(), init_A, seed + 2022 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L387)

<a id="rule-5c309ce007d8e"></a> 测试要求 `initialize_tensor(tensors_A[i].host_view(), init_A, seed + 2022 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L394)

<a id="rule-8609e81764cba"></a> 测试要求 `initialize_tensor(tensors_A[i].host_view(), init_A, seed + 2022 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L387)

<a id="rule-23a8dedabd1a6"></a> 测试要求 `initialize_tensor(tensors_A[i].host_view(), init_A, seed + 2022 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L387)

<a id="rule-d5bba55f4bf96"></a> 测试要求 `initialize_tensor(tensors_B[i].host_view(), init_B, seed + 2021 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L388)

<a id="rule-d147182094e85"></a> 测试要求 `initialize_tensor(tensors_B[i].host_view(), init_B, seed + 2021 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L395)

<a id="rule-1427be2fc4451"></a> 测试要求 `initialize_tensor(tensors_B[i].host_view(), init_B, seed + 2021 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L388)

<a id="rule-aee852049c868"></a> 测试要求 `initialize_tensor(tensors_B[i].host_view(), init_B, seed + 2021 + i)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L388)

<a id="rule-c9c31d28cd600"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L767)

<a id="rule-17ab71f02382f"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L767)

<a id="rule-806b227379da4"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L767)

<a id="rule-e0e4e6c8a125a"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2022)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L773)

<a id="rule-e7ad2c283c65d"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L768)

<a id="rule-999f5d6ecf663"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L768)

<a id="rule-3ee72ba04f4b9"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L768)

<a id="rule-b2b5652f8a7a1"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2021)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L774)

<a id="rule-6017a7243ca92"></a> 测试要求 `detail::initialize_tensor( bias_.host_view(), cutlass::Distribution::Uniform, seed )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L245)

<a id="rule-f94909d56e1f4"></a> 测试要求 `detail::initialize_tensor( bias_.host_view(), cutlass::Distribution::Uniform, seed )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L245)

<a id="rule-417057b7689ad"></a> 测试要求 `detail::initialize_tensor( bias_.host_view(), cutlass::Distribution::Uniform, seed )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L245)

<a id="rule-5f34340d76473"></a> 入口要求 `multicomm_->CreateTensorSync(bytes, &sptrs, &devices, &multi_sptr, &multi_device)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/communicator/entry.cc#L37)

<a id="rule-737ea3027d30d"></a> `ImplBase._emit_cute_tuple`。抛出 `ValueError` 的分支条件为 `(非（isinstance(py_tuple, int)）) and (非（isinstance(py_tuple, tuple)）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/node.py#L99)

<a id="rule-e27fdba3a2732"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_interleaved.h#L184)

<a id="rule-a503158c3e983"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_interleaved.h#L184)

<a id="rule-6d1d8ad791074"></a> 测试要求 `initialize_tensor(tensor_A.host_view(), init_A, seed + 2019)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_interleaved.h#L184)

<a id="rule-c206c5157f3f6"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_interleaved.h#L185)

<a id="rule-77e16bee86ada"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_interleaved.h#L185)

<a id="rule-bcdeb12b96133"></a> 测试要求 `initialize_tensor(tensor_B.host_view(), init_B, seed + 2018)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_interleaved.h#L185)

<a id="rule-34b28f12f243b"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_interleaved.h#L186)

<a id="rule-89986e1518000"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_interleaved.h#L186)

<a id="rule-ff78d880f7ba5"></a> 测试要求 `initialize_tensor(tensor_C.host_view(), init_C, seed + 2017)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_interleaved.h#L186)

<a id="rule-7a614d03858eb"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_interleaved.h#L257)

<a id="rule-52873dd456dcf"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_interleaved.h#L257)

<a id="rule-d1b29dc90a32b"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_interleaved.h#L257)

<a id="rule-465db9be8566a"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_interleaved.h#L217)

<a id="rule-e0e3229419cd3"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_interleaved.h#L225)

<a id="rule-c7896814d20c3"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_interleaved.h#L217)

<a id="rule-e8e1ae1554241"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_interleaved.h#L225)

<a id="rule-bb3c040d1d92b"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_interleaved.h#L217)

<a id="rule-11313ad8f6e2c"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_interleaved.h#L225)

<a id="rule-9098c448dca29"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L453)

<a id="rule-3c44cf06e5a72"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed_interleaved.h#L453)

<a id="rule-822e7c510d69e"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L272)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
