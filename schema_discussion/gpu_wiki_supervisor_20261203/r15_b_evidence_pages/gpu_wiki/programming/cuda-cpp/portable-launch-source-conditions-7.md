# PORTABLE · 实际启动几何（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-29abdcf7bfa0e"></a> `PredicatedTileIterator / volta_tensor_op_256x128x32_64x64x4`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L869)

<a id="rule-3814649b77b49"></a> `PredicatedTileIterator / simt_32x64x8_32x64x1`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L987)

<a id="rule-a9e9800d09a12"></a> `PredicatedTileIterator / simt_128x128x8_32x64x1`。启动 `test::epilogue::threadblock::kernel_store_iterator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1104)

<a id="rule-028abe4223c72"></a> `SM75_gemm_threadblock_epilogue_workspace / tensor_op_128x128_64x64`。启动 `test::gemm::threadblock::kernel_epilogue_workspace`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/epilogue_workspace.cu#L118)

<a id="rule-80b582fe824a9"></a> `SM75_gemm_threadblock_epilogue_workspace / tensor_op_128x128_64x64`。启动 `test::gemm::threadblock::kernel_epilogue_workspace`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/epilogue_workspace.cu#L118)

<a id="rule-6e30cf690b4d0"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L129)

<a id="rule-9b8057e8f7413"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_128x4`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L202)

<a id="rule-5a0a5d8f59ce3"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_128x64`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L276)

<a id="rule-d114967799d08"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x64`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L350)

<a id="rule-58c4049fb51cf"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x8`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L424)

<a id="rule-0631323f59355"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x32_transpose4x4`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L499)

<a id="rule-fce4179113f10"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x29_transpose4x4`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L583)

<a id="rule-c0a94da694e4a"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_120x4_transpose4x4`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L667)

<a id="rule-4d97b71747d3e"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_48x29_transpose4x4`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L751)

<a id="rule-7ad71f9fe5a77"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L129)

<a id="rule-ad770ea3a8fda"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_128x4`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L202)

<a id="rule-8156f04a49385"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_128x64`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L276)

<a id="rule-e6f7d060f4336"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x64`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L350)

<a id="rule-9fe652f1abcfb"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x8`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L424)

<a id="rule-eca9364c380eb"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x32_transpose4x4`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L499)

<a id="rule-af3da319058de"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_64x29_transpose4x4`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L583)

<a id="rule-bc998325fbed2"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_120x4_transpose4x4`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L667)

<a id="rule-57623adb2462c"></a> `Transform_threadblock_PredicatedTileIterator / PitchLinear_Stripmined_2dtile_48x29_transpose4x4`。启动 `test::transform::threadblock::kernel::copy`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L751)

<a id="rule-1c0ec0b62fd53"></a> `Epilogue_thread_snake / device_f32`。启动 `test_Epilogue_thread_activation_binary`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/activation.cu#L441)

<a id="rule-5d3d8d7308658"></a> `Epilogue_thread_snake / device_bf16`。启动 `test_Epilogue_thread_activation_binary`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/activation.cu#L500)

<a id="rule-abd1022c81be4"></a> `Epilogue_thread_gelu_taylor / device_f32`。启动 `test_Epilogue_thread_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/epilogue/thread/activation.cu#L225)

<a id="rule-20f245bc3acd0"></a> `Epilogue_thread_gelu_taylor / device_f16`。启动 `test_Epilogue_thread_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/epilogue/thread/activation.cu#L287)

<a id="rule-4e3567a24ab62"></a> `Epilogue_thread_gelu_taylor / device_f32`。启动 `test_Epilogue_thread_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/activation.cu#L225)

<a id="rule-045e5a8728aa4"></a> `Epilogue_thread_gelu_taylor / device_f16`。启动 `test_Epilogue_thread_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/thread/activation.cu#L287)

<a id="rule-b25b4b702a225"></a> `Epilogue_thread_gelu_taylor / device_f32`。启动 `test_Epilogue_thread_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/activation.cu#L556)

<a id="rule-e86003c5c1051"></a> `Epilogue_thread_gelu_taylor / device_f16`。启动 `test_Epilogue_thread_activation`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/thread/activation.cu#L618)

<a id="rule-8159fdba37766"></a> `SM80_CuTe_Ampere / CpSync`。启动 `test`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, count, sizeof(double) * count`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/ampere/cp_sync.cu#L88)

<a id="rule-943e812dd9aaf"></a> `SM80_CuTe_Ampere / CpSync`。启动 `test`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, count, sizeof(double) * count`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cp_sync.cu#L88)

<a id="rule-b134b667c4765"></a> `uint128_t / device_arithmetic`。启动 `uint128_add_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(N, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/uint128.cu#L112)

<a id="rule-afdbb853e94dc"></a> `uint128_t / device_arithmetic`。启动 `uint128_add_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(N, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/uint128.cu#L107)

<a id="rule-b4dfc4b7b6f18"></a> `uint128_t / device_arithmetic`。启动 `uint128_add_operator`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(1,1), dim3(N, 1)`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/uint128.cu#L112)

<a id="rule-7227188ab0815"></a> `SingleWriteTest / SingleWorkerPutGap`。启动 `getPtrKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L537)

<a id="rule-d29cf7476ab31"></a> `::TestAdjacentDifferenceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `adjacent_difference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/adjacent_difference.cu#L32)

<a id="rule-67752e2e69f60"></a> `::TestAdjacentDifferenceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `adjacent_difference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/adjacent_difference.cu#L41)

<a id="rule-b173681865a00"></a> `::TestAdjacentDifferenceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `adjacent_difference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/adjacent_difference.cu#L51)

<a id="rule-8d91a6b257653"></a> `::TestAlgorithmSpecialisation`。启动 `BlockRunLengthDecodeTestKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `num_blocks, THREADS_PER_BLOCK, 0U`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L387)

<a id="rule-cb9a2a038fb1b"></a> `::TestAllOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `all_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L21)

<a id="rule-f5f7a1629b356"></a> `::TestAllOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `all_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L31)

<a id="rule-e0ccdfbcaa804"></a> `::TestAllOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `all_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L39)

<a id="rule-432817309e4a6"></a> `::TestAllOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `all_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L47)

<a id="rule-206f1801470b7"></a> `::TestAllOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `all_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L55)

<a id="rule-bfcd8637de59c"></a> `::TestAllOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `all_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L63)

<a id="rule-16432bc98f612"></a> `::TestAnyOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `any_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L125)

<a id="rule-4dfd58110ea5d"></a> `::TestAnyOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `any_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L135)

<a id="rule-5cd151bd2764d"></a> `::TestAnyOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `any_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L143)

<a id="rule-e33c45ed06390"></a> `::TestAnyOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `any_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L151)

<a id="rule-302c5463ad73b"></a> `::TestAnyOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `any_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L159)

<a id="rule-f342c544d8d7d"></a> `::TestAnyOfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `any_of_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/logical.cu#L167)

<a id="rule-ae70e558a8431"></a> `::TestComparisonSortByKeyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `sort_by_key_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort_by_key.cu#L33)

<a id="rule-c59d75f1b65c7"></a> `::TestComparisonSortDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `sort_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L40)

<a id="rule-bc95cd7b1e24e"></a> `::TestCopyDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `copy_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/copy.cu#L23)

<a id="rule-2efa1c8de437d"></a> `::TestCopyIfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `copy_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/copy_if.cu#L73)

<a id="rule-0d9b61a1fe858"></a> `::TestCopyIfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `copy_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/copy_if.cu#L93)

<a id="rule-d4f097dd9d0e6"></a> `::TestCopyIfStencilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `copy_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/copy_if.cu#L201)

<a id="rule-0396b8eba88a4"></a> `::TestCopyIfStencilDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `copy_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/copy_if.cu#L221)

<a id="rule-790767db084b6"></a> `::TestCopyNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `copy_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/copy.cu#L62)

<a id="rule-79281cd96e8e3"></a> `::TestCountDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `count_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/count.cu#L23)

<a id="rule-3601b12876975"></a> `::TestCountIfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `count_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/count.cu#L68)

<a id="rule-e770d5ac17d44"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `ExclusiveScanAggregateKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L1058)

<a id="rule-86bc4acacd69f"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `ExclusiveScanArrayKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L1025)

<a id="rule-cda652fcff1b3"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `ExclusiveScanPrefixCallbackKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L1087)

<a id="rule-505a2e47c06ef"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `ExclusiveSumAggregateKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L891)

<a id="rule-e3c10b2ed8a34"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `ExclusiveSumArrayKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L833)

<a id="rule-6a68a396756a0"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `ExclusiveSumPrefixCallbackKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L917)

<a id="rule-c5dd750104c73"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `ExclusiveSumSingleKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L864)

<a id="rule-bfe6890823297"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `InclusiveScanArrayKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L1117)

<a id="rule-217c66e3347fa"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `InclusiveScanPrefixCallbackKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L1177)

<a id="rule-2952500a222d3"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `InclusiveScanSingleKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L1149)

<a id="rule-361995ba7d019"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `InclusiveSumArrayKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L969)

<a id="rule-480f212b8f30f"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `InclusiveSumPrefixCallbackKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L943)

<a id="rule-52fdcf5218fff"></a> `::TestDocumentationExamples`。分支 `条件分支 (all_passed)`。启动 `InclusiveSumSingleKernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 128`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L999)

<a id="rule-c6e1c7061a93e"></a> `::TestEqualDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `equal_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/equal.cu#L29)

<a id="rule-ba3113bbc614e"></a> `::TestEqualDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `equal_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/equal.cu#L38)

<a id="rule-08f00c5b9bfeb"></a> `::TestEqualDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE，条件分支 (n > 0)`。启动 `equal_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/equal.cu#L52)

<a id="rule-1ba893e0b1b67"></a> `::TestEqualDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE，条件分支 (n > 0)`。启动 `equal_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/equal.cu#L61)

<a id="rule-d99598ddb46fc"></a> `::TestEqualDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE，条件分支 (n > 0)`。启动 `equal_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/equal.cu#L70)

<a id="rule-2aa42c89ff4ec"></a> `::TestFillDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `fill_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/fill.cu#L23)

<a id="rule-3f577695a5ee8"></a> `::TestFillDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `fill_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/fill.cu#L33)

<a id="rule-42d536874b8d8"></a> `::TestFillDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `fill_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/fill.cu#L44)

<a id="rule-c2a57884fd04a"></a> `::TestFillDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `fill_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/fill.cu#L55)

<a id="rule-4e97554eace0d"></a> `::TestFillDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `fill_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/fill.cu#L65)

<a id="rule-1ef812013f860"></a> `::TestFillNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `fill_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/fill.cu#L104)

<a id="rule-f54b62697d4aa"></a> `::TestFillNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `fill_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/fill.cu#L116)

<a id="rule-eacd0119f92e5"></a> `::TestFillNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `fill_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/fill.cu#L128)

<a id="rule-ee1d6891ccac0"></a> `::TestFillNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `fill_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/fill.cu#L140)

<a id="rule-1b3ee8617f259"></a> `::TestFillNDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `fill_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/fill.cu#L150)

<a id="rule-a4eeb648ae649"></a> `::TestFindDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `find_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/find.cu#L29)

<a id="rule-b75afadf58540"></a> `::TestFindDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `find_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/find.cu#L43)

<a id="rule-4e377fd651856"></a> `::TestFindIfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `find_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/find.cu#L87)

<a id="rule-0f4317e512982"></a> `::TestFindIfDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `find_if_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/find.cu#L101)

<a id="rule-7af4f1174de82"></a> `::TestFindIfNotDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `find_if_not_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/find.cu#L144)

<a id="rule-5b0e1938f59b2"></a> `::TestFindIfNotDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `find_if_not_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/find.cu#L158)

<a id="rule-53f0e96754ef9"></a> `::TestForEachDeviceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `for_each_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/for_each.cu#L133)

<a id="rule-6a4446dd6a36a"></a> `::TestForEachDeviceSeq`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `for_each_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/for_each.cu#L101)

<a id="rule-9d19446b4919c"></a> `::TestForEachNDeviceDevice`。分支 `编译分支 THRUST_TEST_DEVICE_SIDE`。启动 `for_each_n_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/for_each.cu#L209)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
