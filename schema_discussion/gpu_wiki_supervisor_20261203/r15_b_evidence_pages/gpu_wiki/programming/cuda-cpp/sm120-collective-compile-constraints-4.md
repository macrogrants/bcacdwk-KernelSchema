# SM120 collective · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm120_blockscaled_sparse_mma_tma · `::mma`

<a id="gate-5e682a6331cea2c6"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 1087 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1087)

<a id="gate-e36c488ebab8df22"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 1086 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1086)

<a id="gate-8dab6a3c732ea7cb"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@147f5673 第 1087 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1087)

<a id="gate-3552d10a2e839e0d"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@71275920 第 1087 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1087)

<a id="gate-bd1166fc6294a351"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 1088 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1088)

<a id="gate-172488c3d8ac3a28"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 1087 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1087)

<a id="gate-21185dcb0e4f6adc"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@147f5673 第 1088 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1088)

<a id="gate-0e3ba7731c810649"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@71275920 第 1088 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1088)

<a id="gate-9a5549bed9f048a2"></a> `tCrSFA 的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 1097 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1097)

<a id="gate-ffafb9b064d97dea"></a> `tCrSFA 的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 1096 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1096)

<a id="gate-852a5dcb9265fa41"></a> `tCrSFA 的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@147f5673 第 1097 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1097)

<a id="gate-352433f2cdfa9ab5"></a> `tCrSFA 的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@71275920 第 1097 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1097)

<a id="gate-349fac707a8076c1"></a> `tCrSFB 的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 1098 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1098)

<a id="gate-d4baa44b00a84f66"></a> `tCrSFB 的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 1097 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1097)

<a id="gate-81afc9fadad0223a"></a> `tCrSFB 的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@147f5673 第 1098 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1098)

<a id="gate-6005a18d70f4dee6"></a> `tCrSFB 的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@71275920 第 1098 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1098)

<a id="gate-74594828667c9f64"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 1084 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1084)

<a id="gate-b1de977a56e81473"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 1083 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1083)

<a id="gate-5b6830c1736b5332"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@147f5673 第 1084 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1084)

<a id="gate-d68efcea26255ae2"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@71275920 第 1084 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1084)

<a id="gate-eca344fad644ba7f"></a> `tCsE 的 mode 1 长度` 必须等于 `tCrE_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 1086 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1086)

<a id="gate-ef7bd1aa3073c5eb"></a> `tCsE 的 mode 1 长度` 必须等于 `tCrE_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 1085 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1085)

<a id="gate-fdc541bbbe31589f"></a> `tCsE 的 mode 1 长度` 必须等于 `tCrE_copy_view 的 mode 1 长度`。 [cutlass@147f5673 第 1086 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1086)

<a id="gate-dde899662f748940"></a> `tCsE 的 mode 1 长度` 必须等于 `tCrE_copy_view 的 mode 1 长度`。 [cutlass@71275920 第 1086 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1086)

<a id="gate-57878fa6266dd0e2"></a> `tCsSFA 的 mode 1 长度` 必须等于 `tCrSFA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 1095 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1095)

<a id="gate-d29e09e94e23bb2a"></a> `tCsSFA 的 mode 1 长度` 必须等于 `tCrSFA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 1094 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1094)

<a id="gate-e1073aea7f76b5da"></a> `tCsSFA 的 mode 1 长度` 必须等于 `tCrSFA_copy_view 的 mode 1 长度`。 [cutlass@147f5673 第 1095 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1095)

<a id="gate-dc79402d7c6bae94"></a> `tCsSFA 的 mode 1 长度` 必须等于 `tCrSFA_copy_view 的 mode 1 长度`。 [cutlass@71275920 第 1095 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1095)

<a id="gate-81e696af82a48c5c"></a> `A 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [cutlass@e8ecfad7 第 1101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1101)

<a id="gate-b82ddc70779d3596"></a> `A 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [cutlass@f3fde583 第 1100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1100)

<a id="gate-326521c70ec1cb83"></a> `A 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [cutlass@147f5673 第 1101 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1101)

<a id="gate-b2f389eb239a38b8"></a> `A 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [cutlass@71275920 第 1101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1101)

<a id="gate-0b4f2fecf1228515"></a> `B 的共享视图的 mode 2 长度` 必须等于 `Int<DispatchPolicy::StagesB>{}`。 [cutlass@e8ecfad7 第 1103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1103)

<a id="gate-4be70b46dc9e4955"></a> `B 的共享视图的 mode 2 长度` 必须等于 `Int<DispatchPolicy::StagesB>{}`。 [cutlass@f3fde583 第 1102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1102)

<a id="gate-a7d47cb22376f160"></a> `B 的共享视图的 mode 2 长度` 必须等于 `Int<DispatchPolicy::StagesB>{}`。 [cutlass@147f5673 第 1103 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1103)

<a id="gate-200ed6ab4848374a"></a> `B 的共享视图的 mode 2 长度` 必须等于 `Int<DispatchPolicy::StagesB>{}`。 [cutlass@71275920 第 1103 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1103)

<a id="gate-ca5511d5bc9e1785"></a> `sSFB 的 mode 2 长度` 必须等于 `Int<DispatchPolicy::StagesA>{}`。 [cutlass@e8ecfad7 第 1102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1102)

<a id="gate-44db1a9974f5436a"></a> `sSFB 的 mode 2 长度` 必须等于 `Int<DispatchPolicy::StagesA>{}`。 [cutlass@f3fde583 第 1101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1101)

<a id="gate-6dddc0c663ac49f0"></a> `sSFB 的 mode 2 长度` 必须等于 `Int<DispatchPolicy::StagesA>{}`。 [cutlass@147f5673 第 1102 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1102)

<a id="gate-5a624ecbb33929ff"></a> `sSFB 的 mode 2 长度` 必须等于 `Int<DispatchPolicy::StagesA>{}`。 [cutlass@71275920 第 1102 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1102)

<a id="gate-b9d5825bd16bca52"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 1085 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1085)

<a id="gate-2a32e271464c197f"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 1084 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1084)

<a id="gate-1eec6162c1bc05e8"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@147f5673 第 1085 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1085)

<a id="gate-b3559d289bd930e3"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@71275920 第 1085 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1085)

<a id="gate-92425009c5d37099"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度 * Int<AsymmetricKRatio>{}`。 [cutlass@e8ecfad7 第 1089 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1089)

<a id="gate-c2296a7ed651853c"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度 * Int<AsymmetricKRatio>{}`。 [cutlass@f3fde583 第 1088 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1088)

<a id="gate-364c682cec586221"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度 * Int<AsymmetricKRatio>{}`。 [cutlass@147f5673 第 1089 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1089)

<a id="gate-bb00ddc3e8b8ae23"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度 * Int<AsymmetricKRatio>{}`。 [cutlass@71275920 第 1089 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1089)

<a id="gate-d2e6c666c2fdddf7"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCrSFA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 1096 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1096)

<a id="gate-5b748c9473427184"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCrSFA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 1095 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1095)

<a id="gate-40c7cb7cf36214f4"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCrSFA_copy_view 的 mode 2 长度`。 [cutlass@147f5673 第 1096 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1096)

<a id="gate-242fd0f0b70e4103"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCrSFA_copy_view 的 mode 2 长度`。 [cutlass@71275920 第 1096 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1096)

<a id="gate-b0a786ff9d179c59"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCsSFB 的 mode 2 长度`。 [cutlass@e8ecfad7 第 1099 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1099)

<a id="gate-1487f38fe3e3eaa8"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCsSFB 的 mode 2 长度`。 [cutlass@f3fde583 第 1098 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1098)

<a id="gate-360ee1d3cc024b28"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCsSFB 的 mode 2 长度`。 [cutlass@147f5673 第 1099 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1099)

<a id="gate-1fd25fc2d345d133"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCsSFB 的 mode 2 长度`。 [cutlass@71275920 第 1099 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1099)

<a id="gate-a615bc46046470bd"></a> `A 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesA>{}`。 [cutlass@e8ecfad7 第 1090 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1090)

<a id="gate-ee37711261f45f56"></a> `A 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesA>{}`。 [cutlass@f3fde583 第 1089 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1089)

<a id="gate-59ca32f56be10738"></a> `A 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesA>{}`。 [cutlass@147f5673 第 1090 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1090)

<a id="gate-a995b1eeed48433e"></a> `A 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesA>{}`。 [cutlass@71275920 第 1090 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1090)

<a id="gate-1e947cf26ed08855"></a> `B 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesB>{}`。 [cutlass@e8ecfad7 第 1091 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1091)

<a id="gate-33113dbb1db3390f"></a> `B 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesB>{}`。 [cutlass@f3fde583 第 1090 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1090)

<a id="gate-8c3414ae95fc0809"></a> `B 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesB>{}`。 [cutlass@147f5673 第 1091 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1091)

<a id="gate-6441ff8e4c46e975"></a> `B 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesB>{}`。 [cutlass@71275920 第 1091 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1091)

<a id="gate-94ecbef37a8ddfd7"></a> `tCsSFA 的 mode 3 长度` 必须等于 `tCsSFB 的 mode 3 长度`。 [cutlass@e8ecfad7 第 1100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1100)

<a id="gate-600212b8c4bd8ec0"></a> `tCsSFA 的 mode 3 长度` 必须等于 `tCsSFB 的 mode 3 长度`。 [cutlass@f3fde583 第 1099 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1099)

<a id="gate-aab6469c5a819754"></a> `tCsSFA 的 mode 3 长度` 必须等于 `tCsSFB 的 mode 3 长度`。 [cutlass@147f5673 第 1100 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1100)

<a id="gate-f22278652df60d50"></a> `tCsSFA 的 mode 3 长度` 必须等于 `tCsSFB 的 mode 3 长度`。 [cutlass@71275920 第 1100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1100)

## sm120_blockscaled_sparse_mma_tma · `::thrfrg_E`

<a id="gate-c33a0494fa462a33"></a> `tensor 的秩` 最小为 `Int<2>{}`。 [cutlass@e8ecfad7 第 482 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L482)

<a id="gate-40ea8d124be1d5ea"></a> `tensor 的秩` 最小为 `Int<2>{}`。 [cutlass@f3fde583 第 481 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L481)

<a id="gate-feb12f84f2b30c8b"></a> `tensor 的秩` 最小为 `Int<2>{}`。 [cutlass@147f5673 第 482 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L482)

<a id="gate-0de28b22cac5904f"></a> `tensor 的秩` 最小为 `Int<2>{}`。 [cutlass@71275920 第 482 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L482)

## sm120_blockscaled_sparse_mma_tma · `::thrfrg_SFA`

<a id="gate-0137d1a63497ea9b"></a> `sfatensor 的秩` 最小为 `Int<2>{}`。 [cutlass@e8ecfad7 第 552 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L552)

<a id="gate-d3d7b2077678d22e"></a> `sfatensor 的秩` 最小为 `Int<2>{}`。 [cutlass@f3fde583 第 551 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L551)

<a id="gate-a36de2dc02f7d8fd"></a> `sfatensor 的秩` 最小为 `Int<2>{}`。 [cutlass@147f5673 第 552 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L552)

<a id="gate-20f28e1698197d33"></a> `sfatensor 的秩` 最小为 `Int<2>{}`。 [cutlass@71275920 第 552 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L552)

## sm120_blockscaled_sparse_mma_tma · `::thrfrg_SFB`

<a id="gate-3221153c66b9ab0d"></a> `sfbtensor 的秩` 最小为 `Int<2>{}`。 [cutlass@e8ecfad7 第 587 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L587)

<a id="gate-315e5299483234e2"></a> `sfbtensor 的秩` 最小为 `Int<2>{}`。 [cutlass@f3fde583 第 586 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L586)

<a id="gate-b1b6088d2d350019"></a> `sfbtensor 的秩` 最小为 `Int<2>{}`。 [cutlass@147f5673 第 587 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L587)

<a id="gate-2ebd55da4275960f"></a> `sfbtensor 的秩` 最小为 `Int<2>{}`。 [cutlass@71275920 第 587 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L587)

## sm120_blockscaled_sparse_mma_tma · `CollectiveMma`

<a id="gate-e109a6c068255c81"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L185)

<a id="gate-47bffdaa6d690b02"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L184)

<a id="gate-e13e5eb2e49c6052"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@147f5673 第 185 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L185)

<a id="gate-c6fa2da5b51822d2"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@71275920 第 185 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L185)

<a id="gate-aacf9bfc741352df"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 283 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L283)

<a id="gate-b3f6d1a734765ed1"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [cutlass@f3fde583 第 282 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L282)

<a id="gate-cb28e2c94c25a783"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [cutlass@147f5673 第 283 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L283)

<a id="gate-abf9b3aec1731831"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [cutlass@71275920 第 283 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L283)

<a id="gate-7ce5cbcd0b31a248"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L189)

<a id="gate-80ddd9251f21e099"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L188)

<a id="gate-c34b4e1e21941bde"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@147f5673 第 189 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L189)

<a id="gate-55a17349d32d21aa"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@71275920 第 189 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L189)

<a id="gate-1cba360a1d63d706"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L186)

<a id="gate-9ccef1254aeccf0a"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 185 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L185)

<a id="gate-18222d47faf0da29"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@147f5673 第 186 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L186)

<a id="gate-317e9f97199ff470"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@71275920 第 186 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L186)

<a id="gate-4a98521e606c9491"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L190)

<a id="gate-48fc34b0ca36b791"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L189)

<a id="gate-28539414e3cd26c0"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@147f5673 第 190 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L190)

<a id="gate-140ab7624d328ca5"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@71275920 第 190 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L190)

<a id="gate-fd308389f4db78a7"></a> `DispatchPolicy::StagesA` 最小为 `2`。 [cutlass@e8ecfad7 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L222)

<a id="gate-8edb552a2b41d384"></a> `DispatchPolicy::StagesA` 最小为 `2`。 [cutlass@f3fde583 第 221 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L221)

<a id="gate-28fe4d58ad8dab7f"></a> `DispatchPolicy::StagesA` 最小为 `2`。 [cutlass@147f5673 第 222 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L222)

<a id="gate-b983c1ef4d7950c9"></a> `DispatchPolicy::StagesA` 最小为 `2`。 [cutlass@71275920 第 222 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L222)

<a id="gate-5074b7dfeca795ba"></a> `DispatchPolicy::StagesB` 最小为 `2`。 [cutlass@e8ecfad7 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L223)

<a id="gate-b8bcc27edf49c6bd"></a> `DispatchPolicy::StagesB` 最小为 `2`。 [cutlass@f3fde583 第 222 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L222)

<a id="gate-21b590951f18338a"></a> `DispatchPolicy::StagesB` 最小为 `2`。 [cutlass@147f5673 第 223 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L223)

<a id="gate-aa412d9bd4bb3da1"></a> `DispatchPolicy::StagesB` 最小为 `2`。 [cutlass@71275920 第 223 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L223)

<a id="gate-10607af6c7af6508"></a> `GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 227 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L227)

<a id="gate-4997d1e8d96f84d8"></a> `GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@f3fde583 第 226 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L226)

[返回SM120 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
