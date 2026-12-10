# SM120 collective · 编译时的形状与类型条件（6）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm120_mma_array_tma_blockwise_scaling · `::mma`

<a id="gate-88c649b34fbda567"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 709 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L709)

<a id="gate-474b1e1d06de2324"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [hpc-ops@383b07ad 第 690 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L690)

<a id="gate-ec3acd9eb82cf30f"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 690 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L690)

<a id="gate-5d43582cc0fa3d6b"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@b46b16d0 第 709 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L709)

<a id="gate-93a4f01ae8dfda15"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 706 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L706)

<a id="gate-a9a43f941161fb07"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [hpc-ops@383b07ad 第 687 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L687)

<a id="gate-ea95d8cbcdf6d2ea"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 687 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L687)

<a id="gate-f2b183d0e6d9c50d"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@b46b16d0 第 706 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L706)

<a id="gate-327da125fa76ca09"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 707 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L707)

<a id="gate-0ac692b021986abb"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [hpc-ops@383b07ad 第 688 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L688)

<a id="gate-4477e55d63cdeaec"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 688 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L688)

<a id="gate-4bfff3744ad1e7dc"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@b46b16d0 第 707 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L707)

<a id="gate-0570366d3b7b75a2"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 710 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L710)

<a id="gate-1e2ed73465f986a8"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [hpc-ops@383b07ad 第 691 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L691)

<a id="gate-94637eeab6da5a20"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@f3fde583 第 691 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L691)

<a id="gate-87d5bc63ef09251b"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@b46b16d0 第 710 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L710)

<a id="gate-5807c4768dfe93f4"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@e8ecfad7 第 711 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L711)

<a id="gate-927015cc916b461e"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [hpc-ops@383b07ad 第 692 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L692)

<a id="gate-4d4cfc1099970831"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@f3fde583 第 692 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L692)

<a id="gate-31381295d97967df"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@b46b16d0 第 711 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L711)

## sm120_mma_array_tma_blockwise_scaling · `CollectiveMma`

<a id="gate-611b59b8948a98fc"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L156)

<a id="gate-023123cfb480d64a"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 156 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L156)

<a id="gate-6152d7f3d77e454d"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L156)

<a id="gate-72a81a01d979144b"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@b46b16d0 第 156 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L156)

<a id="gate-1770229aeb731aba"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L160)

<a id="gate-03b90597875e056a"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 160 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L160)

<a id="gate-e5c481fa875680f3"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L160)

<a id="gate-ba10b3c2e19a952c"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@b46b16d0 第 160 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L160)

<a id="gate-4deb096560f30c7a"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L157)

<a id="gate-9d14f8b48152ee4d"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 157 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L157)

<a id="gate-eba3635cc170abbe"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L157)

<a id="gate-95ea9adb2a529692"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@b46b16d0 第 157 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L157)

<a id="gate-32714f20d6cfb5b7"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L161)

<a id="gate-20c1c7152b210bed"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 161 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L161)

<a id="gate-b10676e4d740e4de"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L161)

<a id="gate-90b4c144b44aa4b5"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@b46b16d0 第 161 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L161)

<a id="gate-b916a1302bc427f1"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L191)

<a id="gate-bb44d3538a4a2166"></a> `DispatchPolicy::Stages` 最小为 `2`。 [hpc-ops@383b07ad 第 191 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L191)

<a id="gate-392caeaff3542ad0"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L191)

<a id="gate-f20b6cb37753ca62"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@b46b16d0 第 191 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L191)

<a id="gate-973e5831002a4fda"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L195)

<a id="gate-60649fd314c2048c"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 195 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L195)

<a id="gate-feaef2a8f6e96df9"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L195)

<a id="gate-5d699ea89b54aae4"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@b46b16d0 第 195 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L195)

<a id="gate-747ccaec8e402f40"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L197)

<a id="gate-89011271002314f3"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 197 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L197)

<a id="gate-11a90a689ca352d0"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 197 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L197)

<a id="gate-9d3203118883fe56"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@b46b16d0 第 197 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L197)

<a id="gate-c329b6ec20655f16"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L163)

<a id="gate-7d67d157c4a9a717"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [hpc-ops@383b07ad 第 163 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L163)

<a id="gate-be861c965727e27c"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@f3fde583 第 163 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L163)

<a id="gate-7003252ad1198893"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@b46b16d0 第 163 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L163)

<a id="gate-6c904168c784c2e9"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L165)

<a id="gate-013911e6aa7eef14"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [hpc-ops@383b07ad 第 165 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L165)

<a id="gate-9cd203c56e44ce82"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@f3fde583 第 165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L165)

<a id="gate-a9f359acac6fb062"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@b46b16d0 第 165 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L165)

<a id="gate-0f89d27d5669aff0"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L155)

<a id="gate-ab874ec7716892f9"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 155 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L155)

<a id="gate-a3d463c3ce98f854"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L155)

<a id="gate-d97c7269fe8e5a25"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@b46b16d0 第 155 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L155)

<a id="gate-499dfa406af45074"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L159)

<a id="gate-30154b18c8f9fbdb"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 159 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L159)

<a id="gate-0c75634d70e3e344"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L159)

<a id="gate-3feda4b51cba129c"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@b46b16d0 第 159 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L159)

<a id="gate-559af427b94443cd"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L188)

<a id="gate-bd4efa8c46ffd613"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 188 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L188)

<a id="gate-09505228f46629cf"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L188)

<a id="gate-76ab51911b79d153"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@b46b16d0 第 188 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L188)

<a id="gate-ea2ddd3bd6f7b52e"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L189)

<a id="gate-4e000f0e160e5af5"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 189 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L189)

<a id="gate-12021edb98b8ab7b"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L189)

<a id="gate-533d1f71bb954516"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@b46b16d0 第 189 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L189)

<a id="gate-cc376855c27b558d"></a> `size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L140)

<a id="gate-98f297db3260c11f"></a> `size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除。 [hpc-ops@383b07ad 第 140 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L140)

<a id="gate-b2c2dc13af6cb5fc"></a> `size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L140)

<a id="gate-78d191d1a286727c"></a> `size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除。 [cutlass@b46b16d0 第 140 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L140)

<a id="gate-976f197b32f1a2a4"></a> `size<1, 0>(InternalLayoutSFA{})` 必须等于 `size<1, 0>(InternalLayoutSFB{})`。 [cutlass@e8ecfad7 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L139)

<a id="gate-9f8af1c86bc1717d"></a> `size<1, 0>(InternalLayoutSFA{})` 必须等于 `size<1, 0>(InternalLayoutSFB{})`。 [hpc-ops@383b07ad 第 139 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L139)

<a id="gate-085e9fc87b42bf44"></a> `size<1, 0>(InternalLayoutSFA{})` 必须等于 `size<1, 0>(InternalLayoutSFB{})`。 [cutlass@f3fde583 第 139 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L139)

<a id="gate-5a2f799ecba9d886"></a> `size<1, 0>(InternalLayoutSFA{})` 必须等于 `size<1, 0>(InternalLayoutSFB{})`。 [cutlass@b46b16d0 第 139 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L139)

<a id="gate-d176da4536f83219"></a> `size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L141)

<a id="gate-159d604581e86512"></a> `size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除。 [hpc-ops@383b07ad 第 141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L141)

<a id="gate-65b2888a69b237fd"></a> `size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L141)

<a id="gate-23276cde0f29725c"></a> `size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除。 [cutlass@b46b16d0 第 141 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L141)

<a id="gate-92dcac24fdfc59eb"></a> `size<2>(TileShape{})` 必须等于 `ScaleGranularityK`。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L142)

<a id="gate-ca7ece3bd41fc314"></a> `size<2>(TileShape{})` 必须等于 `ScaleGranularityK`。 [hpc-ops@383b07ad 第 142 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L142)

<a id="gate-5c572fcd4c6cbc9a"></a> `size<2>(TileShape{})` 必须等于 `ScaleGranularityK`。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L142)

<a id="gate-ad780d60aa604f77"></a> `size<2>(TileShape{})` 必须等于 `ScaleGranularityK`。 [cutlass@b46b16d0 第 142 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L142)

## sm120_mma_builder · `CollectiveBuilder`

<a id="gate-f7c44624fce56607"></a> `IsPtrArrayKernel` 必须为假。 [hpc-ops@383b07ad 第 140 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L140)

<a id="gate-ea8f14c7b4c04de2"></a> `IsPtrArrayKernel` 必须为假。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L140)

<a id="gate-78e13f5bcb579440"></a> 同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@e8ecfad7 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L88)

<a id="gate-f896c09345e2e41a"></a> 同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [hpc-ops@383b07ad 第 90 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L90)

<a id="gate-f816743e31f58191"></a> 同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L90)

<a id="gate-2d61104777db6f67"></a> `UseF8f6f4` 必须为真。 [cutlass@e8ecfad7 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L115)

<a id="gate-4bdad2f1df5a3d70"></a> `UseF8f6f4` 必须为真。 [hpc-ops@383b07ad 第 117 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L117)

<a id="gate-bfc673fece139c1c"></a> `UseF8f6f4` 必须为真。 [cutlass@f3fde583 第 117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L117)

<a id="gate-3c430ea794dc3687"></a> 以下任选一项：（`KernelTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）；（`KernelTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L145)

<a id="gate-a0c559182ff265a6"></a> 以下任选一项：（`KernelTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）；（`KernelTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 151 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L151)

<a id="gate-d6b6bc7d6527ae19"></a> 以下任选一项：（`KernelTmaWarpSpecializedCooperative`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）；（`KernelTmaWarpSpecializedPingpong`、`typename DispatchPolicy::Schedule` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L151)

<a id="gate-1e9a5e6823147f78"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L83)

<a id="gate-66af88769e1f1747"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 85 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L85)

<a id="gate-d6d027531908f87f"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L85)

<a id="gate-eabaa60896f72573"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L82)

<a id="gate-36515115e9be1035"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 84 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L84)

<a id="gate-4e6265f22de46e3e"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L84)

<a id="gate-d767e7b65dfd968c"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L84)

<a id="gate-93be74abed9c8d1b"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [hpc-ops@383b07ad 第 86 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L86)

<a id="gate-f522f1288781a1d2"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 86 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L86)

## sm120_mma_tma · `::mma`

<a id="gate-0759fff27d3fa034"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 496 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L496)

<a id="gate-e579462922772dc6"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [hpc-ops@383b07ad 第 494 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L494)

[返回SM120 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
