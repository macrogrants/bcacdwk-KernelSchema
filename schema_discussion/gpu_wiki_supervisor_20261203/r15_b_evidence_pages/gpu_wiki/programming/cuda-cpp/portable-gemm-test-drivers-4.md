# PORTABLE gemm · 测试驱动与形状（4）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-660455f74d624b"></a> **`SM50_hgemm, hgemm_nt_32x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 128, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L498)

<a id="test-1fe51dda44889e"></a> **`SM50_hgemm, hgemm_nt_32x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 128, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L498)

<a id="test-86bb6ae2ea5502"></a> **`SM50_hgemm, hgemm_nt_32x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L446)

<a id="test-e57b8e04fce7ae"></a> **`SM50_hgemm, hgemm_nt_32x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L446)

<a id="test-47a9fd6abba6cc"></a> **`SM50_hgemm, hgemm_nt_64x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 128, 16`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L524)

<a id="test-6b1e8a30487849"></a> **`SM50_hgemm, hgemm_nt_64x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 128, 16`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L524)

<a id="test-03909c3d9f731e"></a> **`SM50_hgemm, hgemm_nt_64x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L472)

<a id="test-1223f88347d0f8"></a> **`SM50_hgemm, hgemm_nt_64x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L472)

<a id="test-67e8c21addc0fd"></a> **`SM50_igemm, igemm_nt_128x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 128×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `128, 128, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L415)

<a id="test-dd7702ce193e93"></a> **`SM50_igemm, igemm_nt_128x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 128×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `128, 128, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L415)

<a id="test-1d368dc60bc8a7"></a> **`SM50_igemm, igemm_nt_32x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 128, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L363)

<a id="test-c7659a71126d1a"></a> **`SM50_igemm, igemm_nt_32x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 128, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L363)

<a id="test-62ceed210af7bb"></a> **`SM50_igemm, igemm_nt_32x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L311)

<a id="test-0935a10caf0981"></a> **`SM50_igemm, igemm_nt_32x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L311)

<a id="test-5918c5afc6fffd"></a> **`SM50_igemm, igemm_nt_64x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 128, 16`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L389)

<a id="test-d80158877fc72e"></a> **`SM50_igemm, igemm_nt_64x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 128, 16`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L389)

<a id="test-ff988eaa05e8b6"></a> **`SM50_igemm, igemm_nt_64x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L337)

<a id="test-ca7a0ce083a255"></a> **`SM50_igemm, igemm_nt_64x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L337)

<a id="test-c07d21f15a300e"></a> **`SM50_sgemm, sgemm_nt_128x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 128×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `128, 128, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L145)

<a id="test-1647c68cea6e1f"></a> **`SM50_sgemm, sgemm_nt_128x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 128×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `128, 128, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L145)

<a id="test-4e30249f70cd29"></a> **`SM50_sgemm, sgemm_nt_32x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 128, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L93)

<a id="test-b460d78987d4c7"></a> **`SM50_sgemm, sgemm_nt_32x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 128, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L93)

<a id="test-2543cb763d9415"></a> **`SM50_sgemm, sgemm_nt_32x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L41)

<a id="test-84e594ea3277d6"></a> **`SM50_sgemm, sgemm_nt_32x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `32, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L41)

<a id="test-74f1cbb4035275"></a> **`SM50_sgemm, sgemm_nt_64x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 128, 16`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L119)

<a id="test-ccaae45dd62ae8"></a> **`SM50_sgemm, sgemm_nt_64x128x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 128, 16`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L119)

<a id="test-2813a0c416490f"></a> **`SM50_sgemm, sgemm_nt_64x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L67)

<a id="test-f0355bc64af44d"></a> **`SM50_sgemm, sgemm_nt_64x64x8_32x64x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；送入驱动的问题形状为 `64, 64, 48`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L67)

<a id="test-6b47532b63a976"></a> **`SM61_igemm, igemm_int8_nn_64x64x16_64x64x4`**。模板实例中的 M/N/K 形状为 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L997)

<a id="test-4da4e648845b46"></a> **`SM61_igemm, igemm_int8_nn_64x64x16_64x64x4`**。模板实例中的 M/N/K 形状为 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L997)

<a id="test-ef520effb227ad"></a> **`SM61_igemm, igemm_int8_nt_128x128x16_64x64x8`**。模板实例中的 M/N/K 形状为 128×128×16, 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 128, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L686)

<a id="test-70c03edf707f9d"></a> **`SM61_igemm, igemm_int8_nt_128x128x16_64x64x8`**。模板实例中的 M/N/K 形状为 128×128×16, 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 128, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L686)

<a id="test-9a34536b725569"></a> **`SM61_igemm, igemm_int8_nt_128x256x64_64x64x16`**。模板实例中的 M/N/K 形状为 128×256×64, 64×64×64, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 256, 64`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L738)

<a id="test-44b7cce9ff3967"></a> **`SM61_igemm, igemm_int8_nt_128x256x64_64x64x16`**。模板实例中的 M/N/K 形状为 128×256×64, 64×64×64, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 256, 64`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L738)

<a id="test-416a99a56e1b70"></a> **`SM61_igemm, igemm_int8_nt_128x64x16_64x64x8`**。模板实例中的 M/N/K 形状为 128×64×16, 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L660)

<a id="test-fb5bce8d65c182"></a> **`SM61_igemm, igemm_int8_nt_128x64x16_64x64x8`**。模板实例中的 M/N/K 形状为 128×64×16, 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L660)

<a id="test-6da613106e02c6"></a> **`SM61_igemm, igemm_int8_nt_256x128x16_64x64x8`**。模板实例中的 M/N/K 形状为 256×256×16, 128×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `256, 256, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L712)

<a id="test-9b8efcf52d68e4"></a> **`SM61_igemm, igemm_int8_nt_256x128x16_64x64x8`**。模板实例中的 M/N/K 形状为 256×256×16, 128×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `256, 256, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L712)

<a id="test-71b460a3db7a4a"></a> **`SM61_igemm, igemm_int8_nt_256x128x64_64x64x16`**。模板实例中的 M/N/K 形状为 256×128×64, 64×64×64, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `256, 128, 64`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L764)

<a id="test-786a170a11cf2d"></a> **`SM61_igemm, igemm_int8_nt_256x128x64_64x64x16`**。模板实例中的 M/N/K 形状为 256×128×64, 64×64×64, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `256, 128, 64`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L764)

<a id="test-3de7afafe3b36a"></a> **`SM61_igemm, igemm_int8_nt_64x64x16_64x64x4`**。模板实例中的 M/N/K 形状为 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L582)

<a id="test-6ae0e7285b6bd3"></a> **`SM61_igemm, igemm_int8_nt_64x64x16_64x64x4`**。模板实例中的 M/N/K 形状为 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L582)

<a id="test-d2c3ab53b53220"></a> **`SM61_igemm, igemm_int8_nt_64x64x16_64x64x8`**。模板实例中的 M/N/K 形状为 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L634)

<a id="test-1dbf16ffcadf72"></a> **`SM61_igemm, igemm_int8_nt_64x64x16_64x64x8`**。模板实例中的 M/N/K 形状为 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L634)

<a id="test-26f832685fa1b6"></a> **`SM61_igemm, igemm_int8_nt_64x64x32_64x64x4`**。模板实例中的 M/N/K 形状为 64×64×32, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 4096`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L608)

<a id="test-181586b285d5dd"></a> **`SM61_igemm, igemm_int8_nt_64x64x32_64x64x4`**。模板实例中的 M/N/K 形状为 64×64×32, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 4096`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L608)

<a id="test-3e921caf0ac7ad"></a> **`SM61_igemm, igemm_int8_tn_128x128x16_64x64x8`**。模板实例中的 M/N/K 形状为 128×128×16, 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 128, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L893)

<a id="test-ad03250863d323"></a> **`SM61_igemm, igemm_int8_tn_128x128x16_64x64x8`**。模板实例中的 M/N/K 形状为 128×128×16, 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 128, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L893)

<a id="test-885be12ecca6dc"></a> **`SM61_igemm, igemm_int8_tn_128x256x64_64x64x16`**。模板实例中的 M/N/K 形状为 128×256×64, 64×64×64, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 256, 64`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L945)

<a id="test-8db3465a1a93df"></a> **`SM61_igemm, igemm_int8_tn_128x256x64_64x64x16`**。模板实例中的 M/N/K 形状为 128×256×64, 64×64×64, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 256, 64`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L945)

<a id="test-78420876309be9"></a> **`SM61_igemm, igemm_int8_tn_128x64x16_64x64x8`**。模板实例中的 M/N/K 形状为 128×64×16, 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L867)

<a id="test-6f301f67645f62"></a> **`SM61_igemm, igemm_int8_tn_128x64x16_64x64x8`**。模板实例中的 M/N/K 形状为 128×64×16, 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `128, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L867)

<a id="test-999f429d38c195"></a> **`SM61_igemm, igemm_int8_tn_256x128x16_64x64x8`**。模板实例中的 M/N/K 形状为 256×256×16, 128×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `256, 256, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L919)

<a id="test-2926ff1fd7cfbe"></a> **`SM61_igemm, igemm_int8_tn_256x128x16_64x64x8`**。模板实例中的 M/N/K 形状为 256×256×16, 128×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `256, 256, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L919)

<a id="test-329ce6b7a617ab"></a> **`SM61_igemm, igemm_int8_tn_256x128x64_64x64x16`**。模板实例中的 M/N/K 形状为 256×128×64, 64×64×64, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `256, 128, 64`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L971)

<a id="test-187b59b1188d9d"></a> **`SM61_igemm, igemm_int8_tn_256x128x64_64x64x16`**。模板实例中的 M/N/K 形状为 256×128×64, 64×64×64, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `256, 128, 64`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L971)

<a id="test-c694d17201cc0e"></a> **`SM61_igemm, igemm_int8_tn_64x64x16_64x64x4`**。模板实例中的 M/N/K 形状为 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L790)

<a id="test-57890de0480da2"></a> **`SM61_igemm, igemm_int8_tn_64x64x16_64x64x4`**。模板实例中的 M/N/K 形状为 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L790)

<a id="test-818456b96c6872"></a> **`SM61_igemm, igemm_int8_tn_64x64x16_64x64x8`**。模板实例中的 M/N/K 形状为 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L842)

<a id="test-5775a89e6e8248"></a> **`SM61_igemm, igemm_int8_tn_64x64x16_64x64x8`**。模板实例中的 M/N/K 形状为 64×64×16, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 32`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L842)

<a id="test-cca4f218392b14"></a> **`SM61_igemm, igemm_int8_tn_64x64x32_64x64x4`**。模板实例中的 M/N/K 形状为 64×64×32, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 4096`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L816)

<a id="test-2df65c9355be03"></a> **`SM61_igemm, igemm_int8_tn_64x64x32_64x64x4`**。模板实例中的 M/N/K 形状为 64×64×32, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `64, 64, 4096`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_simt.cu#L816)

<a id="test-cb8cc785cefb00"></a> **`SM61_igemm_sliced_k, igemm_int8_nt_32x32x128_32x32x4`**。模板实例中的 M/N/K 形状为 32×32×128, 32×32×32, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `32, 32, 128`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L42)

<a id="test-4069e1feeb1137"></a> **`SM61_igemm_sliced_k, igemm_int8_nt_32x32x128_32x32x4`**。模板实例中的 M/N/K 形状为 32×32×128, 32×32×32, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `32, 32, 128`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L42)

<a id="test-5fc87fd3b8303a"></a> **`SM61_igemm_sliced_k, igemm_int8_nt_32x64x128_32x32x4`**。模板实例中的 M/N/K 形状为 32×64×128, 32×32×64, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `32, 64, 256`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L91)

<a id="test-1f76b3b7362796"></a> **`SM61_igemm_sliced_k, igemm_int8_nt_32x64x128_32x32x4`**。模板实例中的 M/N/K 形状为 32×64×128, 32×32×64, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `32, 64, 256`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L91)

<a id="test-86c9791751b04a"></a> **`SM61_igemm_sliced_k_big, igemm_int8_nt_32x32x128_32x32x4_bigk`**。模板实例中的 M/N/K 形状为 32×32×128, 32×32×32, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `32, 32, 1024`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L66)

<a id="test-05316f30ef42b2"></a> **`SM61_igemm_sliced_k_big, igemm_int8_nt_32x32x128_32x32x4_bigk`**。模板实例中的 M/N/K 形状为 32×32×128, 32×32×32, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `float`；送入驱动的问题形状为 `32, 32, 1024`；使用的专门测试/构造类型为 `DefaultMmaCore`, `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L66)

<a id="test-c69f25cd71accf"></a> **`SM70_CuTe_Volta, CooperativeGemm1_FloatFMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L42)

<a id="test-f1d18883096a7b"></a> **`SM70_CuTe_Volta, CooperativeGemm1_FloatFMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L42)

<a id="test-12a06704e63901"></a> **`SM70_CuTe_Volta, CooperativeGemm1_FloatFMA_Predication`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L57)

<a id="test-cb55fc94f072e7"></a> **`SM70_CuTe_Volta, CooperativeGemm1_FloatFMA_Predication`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L57)

<a id="test-9f2d44cd72c83c"></a> **`SM70_CuTe_Volta, CooperativeGemm1_FloatFMA_Predication2`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L72)

<a id="test-ae523fa6ffb50b"></a> **`SM70_CuTe_Volta, CooperativeGemm1_FloatFMA_Predication2`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L72)

<a id="test-e19c98c1fa29e7"></a> **`SM70_CuTe_Volta, CooperativeGemm1_FloatFMA_Predication3`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L87)

<a id="test-07fb48d278257f"></a> **`SM70_CuTe_Volta, CooperativeGemm1_FloatFMA_Predication3`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L87)

<a id="test-69f951386128d4"></a> **`SM70_CuTe_Volta, CooperativeGemm2_DoubleFMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L101)

<a id="test-dbb99e9e75bf0c"></a> **`SM70_CuTe_Volta, CooperativeGemm2_DoubleFMA`**。测试体实际使用的元素/中间表示为 `uint32_t`, `double`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L101)

<a id="test-811fb71b98026c"></a> **`SM70_CuTe_Volta, CooperativeGemm3_Float_FMA_CustomPermutationMNK`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L115)

<a id="test-f84b15690d3a2e"></a> **`SM70_CuTe_Volta, CooperativeGemm3_Float_FMA_CustomPermutationMNK`**。测试体实际使用的元素/中间表示为 `uint32_t`, `float`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L115)

<a id="test-3b76dd17e582ee"></a> **`SM70_CuTe_Volta, CooperativeGemm4_Half_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L142)

<a id="test-f961e08c3a2f29"></a> **`SM70_CuTe_Volta, CooperativeGemm4_Half_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm_col_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L142)

<a id="test-174380223341c6"></a> **`SM70_CuTe_Volta, CooperativeGemm5_Half_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L165)

<a id="test-33b96aa77b41ea"></a> **`SM70_CuTe_Volta, CooperativeGemm5_Half_MMA`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/volta/cooperative_gemm.cu#L165)

<a id="test-3ed0f09f27c709"></a> **`SM70_CuTe_Volta, CooperativeGemm5_Half_MMA_Predicated`**。测试体实际使用的元素/中间表示为 `uint32_t`；以 `test_cooperative_gemm` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/volta/cooperative_gemm.cu#L199)

[返回PORTABLE gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
