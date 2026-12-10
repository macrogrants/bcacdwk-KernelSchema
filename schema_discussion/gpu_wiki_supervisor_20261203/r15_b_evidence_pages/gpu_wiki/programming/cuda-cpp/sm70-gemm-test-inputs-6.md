# SM70 gemm · 测试定义要求哪些输入（6）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-1d47a876c6ddc"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16, multicta_256x256x96_128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L118)

<a id="case-9ff39ec8aed4b"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16, multicta_256x256x96_128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L118)

<a id="case-cbe3a7ca89e64"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f32, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L275)

<a id="case-dbdf4c82646ae"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f32, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L275)

<a id="case-5ea5719d5652c"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L240)

<a id="case-124c2e2812032"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L240)

<a id="case-00f6e4b3057f9"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_32x8x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 32×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L347)

<a id="case-79a1fd7467888"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_32x8x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 32×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L347)

<a id="case-8cf2c89341e3e"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_8x32x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×32×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L384)

<a id="case-7c1c2fe9d182f"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_8x32x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×32×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L384)

<a id="case-7ae1dd09f260e"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f32, multicta_256x256x96_128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L310)

<a id="case-354094fb8c882"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f32, multicta_256x256x96_128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L310)

<a id="case-1abe57277b08a"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_col_col_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L413)

<a id="case-8c9b24c5028b9"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_col_col_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L413)

<a id="case-ec5ac00b7d069"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_col_row_f16, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L262)

<a id="case-d7d600df52894"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_col_row_f16, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L262)

<a id="case-d1df4fe4eefa1"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_col_row_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L229)

<a id="case-c2af9f257f66d"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_col_row_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L229)

<a id="case-eca4bfecaabc5"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_row_col_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L337)

<a id="case-a266bbb61eaa3"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_row_col_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L337)

<a id="case-9c9bcbdcac836"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_row_row_f16, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L121)

<a id="case-0c0b0443d76a9"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_row_row_f16, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L121)

<a id="case-cf62baf965921"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_row_row_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L88)

<a id="case-d7e3e2cc46e78"></a> **`SM70_gemm_threadblock_wmma_tensor_op_col_row_row_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L88)

<a id="case-292132dc32e6e"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_col_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L300)

<a id="case-fd3a224b1ab66"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_col_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L300)

<a id="case-454277ad9f4a3"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f16, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L448)

<a id="case-70ffcfc621d18"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f16, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L448)

<a id="case-1f862d2e5d8c5"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L51)

<a id="case-cb9f50015266e"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L51)

<a id="case-0ee22f8d2401a"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_32x8x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 32×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L519)

<a id="case-012c1cef34081"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_32x8x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 32×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L519)

<a id="case-8a1050b38b22d"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_8x32x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×32×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L556)

<a id="case-cb634a1e62378"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_8x32x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×32×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L556)

<a id="case-f3bb1cd6f07fa"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f16, multicta_256x256x96_128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L482)

<a id="case-08350d71fb9e8"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f16, multicta_256x256x96_128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L482)

<a id="case-4dedd0de20b6b"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f32, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L626)

<a id="case-33a9c501adeb8"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f32, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L626)

<a id="case-679b4abe96b8d"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L593)

<a id="case-0ba6ebd5ec7eb"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L593)

<a id="case-5fa89bb3281dd"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_32x8x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 32×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L696)

<a id="case-2f0b7c5187f3a"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_32x8x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 32×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L696)

<a id="case-c990d12a24ffa"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_8x32x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×32×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L733)

<a id="case-97fafac862479"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f32, 64x64x32_64x64x32_8x32x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×32×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L733)

<a id="case-e74fc5b14c1fb"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f32, multicta_256x256x96_128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L659)

<a id="case-b7468053a7319"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_col_row_f32, multicta_256x256x96_128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L659)

<a id="case-0772daaf24529"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_row_col_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L375)

<a id="case-fb549d0076444"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_row_col_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L375)

<a id="case-9485ae8ebca3b"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_row_row_f16, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L192)

<a id="case-edc77e205676e"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_row_row_f16, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L192)

<a id="case-b115706d47f77"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_row_row_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L159)

<a id="case-a24ae5d34de01"></a> **`SM70_gemm_threadblock_wmma_tensor_op_row_row_row_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L159)

<a id="case-69d01948c5e73"></a> **`SM70_warp_gemm_tensor_op_congruous, 128x128x16_64x64x16_16x16x4`**。形状 64×64×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<ElementA>::value>`；B 的存储布局 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<ElementB>::value>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm70.cu#L56)

<a id="case-d3f03fec4bcba"></a> **`SM70_warp_gemm_tensor_op_congruous, 128x128x16_64x64x16_16x16x4`**。形状 64×64×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<ElementA>::value>`；B 的存储布局 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<ElementB>::value>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm70.cu#L56)

<a id="case-9d93e176f8175"></a> **`SM70_warp_gemm_tensor_op_congruous, 128x128x4_32x32x4_16x16x4`**。形状 32×32×4；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<ElementA>::value>`；B 的存储布局 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<ElementB>::value>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm70.cu#L132)

<a id="case-1bf80ef1da63e"></a> **`SM70_warp_gemm_tensor_op_congruous, 128x128x4_32x32x4_16x16x4`**。形状 32×32×4；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<ElementA>::value>`；B 的存储布局 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<ElementB>::value>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm70.cu#L132)

<a id="case-4c85a8706472d"></a> **`SM70_warp_gemm_tensor_op_congruous, 128x64x4_64x64x4_16x16x4`**。形状 64×64×4；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<ElementA>::value>`；B 的存储布局 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<ElementB>::value>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm70.cu#L94)

<a id="case-53b8489725202"></a> **`SM70_warp_gemm_tensor_op_congruous, 128x64x4_64x64x4_16x16x4`**。形状 64×64×4；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<ElementA>::value>`；B 的存储布局 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<ElementB>::value>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm70.cu#L94)

<a id="case-024373abe60c2"></a> **`SM70_warp_gemm_tensor_op_crosswise, 64x64x32_64x64x32_16x16x4`**。形状 64×64×32；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, 32>`；B 的存储布局 `layout::ColumnMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, 32>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm70.cu#L170)

<a id="case-eef70da518c03"></a> **`SM70_warp_gemm_tensor_op_crosswise, 64x64x32_64x64x32_16x16x4`**。形状 64×64×32；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, 32>`；B 的存储布局 `layout::ColumnMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, 32>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm70.cu#L170)

<a id="case-60f4d85e86a7f"></a> **`SM70_warp_gemm_volta_tensor_op_canonical_f32_col_row, 64x64x16_64x64x4_8x8x4`**。形状 64×64×4；单条指令形状 8×8×4；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 列主序；B 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm70.cu#L252)

<a id="case-ea71e45ab2146"></a> **`SM70_warp_gemm_volta_tensor_op_canonical_f32_col_row, 64x64x16_64x64x4_8x8x4`**。形状 64×64×4；单条指令形状 8×8×4；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 列主序；B 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm70.cu#L252)

<a id="case-45e8461a3faad"></a> **`SM70_warp_gemm_volta_tensor_op_canonical_f32_row_col, 64x64x16_64x64x4_8x8x4`**。形状 64×64×4；单条指令形状 8×8×4；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm70.cu#L211)

<a id="case-5e82cd0f8bb96"></a> **`SM70_warp_gemm_volta_tensor_op_canonical_f32_row_col, 64x64x16_64x64x4_8x8x4`**。形状 64×64×4；单条指令形状 8×8×4；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm70.cu#L211)

<a id="case-512c469b963d5"></a> **`SM70_warp_wmma_col_col_col_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L257)

<a id="case-0048cbaafa2f6"></a> **`SM70_warp_wmma_col_col_col_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L257)

<a id="case-80fc16c845d04"></a> **`SM70_warp_wmma_col_col_row_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L151)

<a id="case-1f0333e18b28a"></a> **`SM70_warp_wmma_col_col_row_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L151)

<a id="case-a6019618062b0"></a> **`SM70_warp_wmma_col_row_col_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L202)

<a id="case-f3861551bee25"></a> **`SM70_warp_wmma_col_row_col_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L202)

<a id="case-b54220fee97ea"></a> **`SM70_warp_wmma_col_row_row_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L96)

<a id="case-31aec91189fed"></a> **`SM70_warp_wmma_col_row_row_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L96)

<a id="case-24e6dcac02549"></a> **`SM70_warp_wmma_col_row_row_f16, 32x8x16_32x8x16_32x8x16`**。warp tile 32×8×16；单条指令形状 32×8×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L508)

<a id="case-f59d4f7df4f52"></a> **`SM70_warp_wmma_col_row_row_f16, 32x8x16_32x8x16_32x8x16`**。warp tile 32×8×16；单条指令形状 32×8×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L508)

<a id="case-f77cfe600828b"></a> **`SM70_warp_wmma_col_row_row_f16, 8x32x16_8x32x16_8x32x16`**。warp tile 8×32×16；单条指令形状 8×32×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L485)

<a id="case-43effbcfa2304"></a> **`SM70_warp_wmma_col_row_row_f16, 8x32x16_8x32x16_8x32x16`**。warp tile 8×32×16；单条指令形状 8×32×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L485)

<a id="case-7820a6fd67538"></a> **`SM70_warp_wmma_row_col_col_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L175)

<a id="case-41f2b11d9f1e4"></a> **`SM70_warp_wmma_row_col_col_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L175)

<a id="case-13f2e49f52966"></a> **`SM70_warp_wmma_row_col_row_f16, 128x128x16_64x64x16_16x16x16`**。warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L401)

<a id="case-5452b8999f594"></a> **`SM70_warp_wmma_row_col_row_f16, 128x128x16_64x64x16_16x16x16`**。warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L401)

<a id="case-80ea013dc1849"></a> **`SM70_warp_wmma_row_col_row_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L69)

<a id="case-f1b7fcf12e3fe"></a> **`SM70_warp_wmma_row_col_row_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L69)

<a id="case-902b18ed331e6"></a> **`SM70_warp_wmma_row_col_row_f16, 32x8x16_32x8x16_32x8x16`**。warp tile 32×8×16；单条指令形状 32×8×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L430)

<a id="case-c00db997003d5"></a> **`SM70_warp_wmma_row_col_row_f16, 32x8x16_32x8x16_32x8x16`**。warp tile 32×8×16；单条指令形状 32×8×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L430)

<a id="case-fc036a2f4b6ee"></a> **`SM70_warp_wmma_row_col_row_f16, 64x64x16_64x64x16_16x16x16`**。warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L283)

<a id="case-8d66d07dc3f54"></a> **`SM70_warp_wmma_row_col_row_f16, 64x64x16_64x64x16_16x16x16`**。warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L283)

<a id="case-2135fc2195f3f"></a> **`SM70_warp_wmma_row_col_row_f16, 64x64x32_32x32x32_16x16x16`**。warp tile 32×32×32；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L378)

<a id="case-0adb8b4ee5c1e"></a> **`SM70_warp_wmma_row_col_row_f16, 64x64x32_32x32x32_16x16x16`**。warp tile 32×32×32；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L378)

<a id="case-1f77caa873158"></a> **`SM70_warp_wmma_row_col_row_f16, 64x64x32_32x64x32_16x16x16`**。warp tile 32×64×32；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L355)

<a id="case-fc7f5e9d11be5"></a> **`SM70_warp_wmma_row_col_row_f16, 64x64x32_32x64x32_16x16x16`**。warp tile 32×64×32；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L355)

<a id="case-c4d1f05a3971f"></a> **`SM70_warp_wmma_row_col_row_f16, 64x64x32_64x32x32_16x16x16`**。warp tile 64×32×32；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L332)

<a id="case-ca1411132aa9c"></a> **`SM70_warp_wmma_row_col_row_f16, 64x64x32_64x32x32_16x16x16`**。warp tile 64×32×32；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L332)

<a id="case-707038e24da01"></a> **`SM70_warp_wmma_row_col_row_f16, 64x64x32_64x64x32_16x16x16`**。warp tile 64×64×32；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L307)

<a id="case-02954c7e2cfb6"></a> **`SM70_warp_wmma_row_col_row_f16, 64x64x32_64x64x32_16x16x16`**。warp tile 64×64×32；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L307)

<a id="case-25dde7d12e558"></a> **`SM70_warp_wmma_row_col_row_f16, 8x32x16_8x32x16_32x8x16`**。warp tile 8×32×16；单条指令形状 8×32×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L457)

<a id="case-68e428c805db2"></a> **`SM70_warp_wmma_row_col_row_f16, 8x32x16_8x32x16_32x8x16`**。warp tile 8×32×16；单条指令形状 8×32×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L457)

<a id="case-96a61290a09f6"></a> **`SM70_warp_wmma_row_col_row_f32, 128x128x16_64x64x16_16x16x16`**。warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L608)

<a id="case-4b7dbfc28248e"></a> **`SM70_warp_wmma_row_col_row_f32, 128x128x16_64x64x16_16x16x16`**。warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L608)

<a id="case-f4b742dfbb33b"></a> **`SM70_warp_wmma_row_col_row_f32, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L538)

<a id="case-1c43c9d45b2a3"></a> **`SM70_warp_wmma_row_col_row_f32, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L538)

[返回SM70 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-6239a5767)
