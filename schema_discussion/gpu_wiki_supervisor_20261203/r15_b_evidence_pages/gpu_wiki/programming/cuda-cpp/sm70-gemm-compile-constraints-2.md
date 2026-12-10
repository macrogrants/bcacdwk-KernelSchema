# SM70 gemm · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sgemm_sm70 · `::gemm_device`

<a id="gate-f1f40a610fb91914"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@147f5673 第 76 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L76)

<a id="gate-a19061000f334932"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L74)

<a id="gate-0c824e0da0eab914"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L74)

<a id="gate-741367013ccd99d8"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@147f5673 第 74 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L74)

<a id="gate-b63fc6de8269eb67"></a> `tAgA 的 mode 1 长度` 必须等于 `tArA 的 mode 1 长度`。 [cutlass@e8ecfad7 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L120)

<a id="gate-575ba2b893858527"></a> `tAgA 的 mode 1 长度` 必须等于 `tArA 的 mode 1 长度`。 [cutlass@f3fde583 第 120 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L120)

<a id="gate-280cb5035863f07d"></a> `tAgA 的 mode 1 长度` 必须等于 `tArA 的 mode 1 长度`。 [cutlass@147f5673 第 120 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L120)

<a id="gate-089feecd2f298ebb"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@e8ecfad7 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L119)

<a id="gate-bee9c6493bbe5650"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@f3fde583 第 119 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L119)

<a id="gate-26cce60f89f09dbb"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@147f5673 第 119 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L119)

<a id="gate-1f2a019717468e31"></a> `tBgB 的 mode 1 长度` 必须等于 `tBrB 的 mode 1 长度`。 [cutlass@e8ecfad7 第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L124)

<a id="gate-cf649b0dade68e1f"></a> `tBgB 的 mode 1 长度` 必须等于 `tBrB 的 mode 1 长度`。 [cutlass@f3fde583 第 124 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L124)

<a id="gate-934d307d22bf5106"></a> `tBgB 的 mode 1 长度` 必须等于 `tBrB 的 mode 1 长度`。 [cutlass@147f5673 第 124 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L124)

<a id="gate-885bf4fb5ba42027"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@e8ecfad7 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L123)

<a id="gate-4ba5bafa3f025123"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@f3fde583 第 123 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L123)

<a id="gate-412586821c49013f"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@147f5673 第 123 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L123)

<a id="gate-f0f2f93d4b353816"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的消费分片的 mode 1 长度`。 [cutlass@e8ecfad7 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L151)

<a id="gate-e2ad27cad526d9b8"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的消费分片的 mode 1 长度`。 [cutlass@f3fde583 第 151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L151)

<a id="gate-19d7d0bf110d8fe8"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的消费分片的 mode 1 长度`。 [cutlass@147f5673 第 151 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L151)

<a id="gate-3cc905e4e3f7d608"></a> `tAgA 的 mode 2 长度` 必须等于 `tArA 的 mode 2 长度`。 [cutlass@e8ecfad7 第 122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L122)

<a id="gate-5b4931dc94c5225b"></a> `tAgA 的 mode 2 长度` 必须等于 `tArA 的 mode 2 长度`。 [cutlass@f3fde583 第 122 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L122)

<a id="gate-8d03d81f18956ee5"></a> `tAgA 的 mode 2 长度` 必须等于 `tArA 的 mode 2 长度`。 [cutlass@147f5673 第 122 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L122)

<a id="gate-13afe7b99c6f2b9b"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@e8ecfad7 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L121)

<a id="gate-a85b175329bf0728"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@f3fde583 第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L121)

<a id="gate-d55a57a1d7ddacf1"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@147f5673 第 121 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L121)

<a id="gate-742f28fc8d7fdd6d"></a> `tBgB 的 mode 2 长度` 必须等于 `tBrB 的 mode 2 长度`。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L126)

<a id="gate-83ca44b4647111a8"></a> `tBgB 的 mode 2 长度` 必须等于 `tBrB 的 mode 2 长度`。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L126)

<a id="gate-088b24b07f01e6ec"></a> `tBgB 的 mode 2 长度` 必须等于 `tBrB 的 mode 2 长度`。 [cutlass@147f5673 第 126 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L126)

<a id="gate-e7714e87aa20887a"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@e8ecfad7 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L125)

<a id="gate-17225b9f20f6431b"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@f3fde583 第 125 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L125)

<a id="gate-d51e97610a63ceba"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@147f5673 第 125 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L125)

<a id="gate-bae08557ba34988e"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L152)

<a id="gate-172ef5357bbd25ea"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@f3fde583 第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L152)

<a id="gate-4cef31d9445deed2"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@147f5673 第 152 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L152)

<a id="gate-c0c07b030a1816f5"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm70.cu#L153)

<a id="gate-5c31dda9f40c1bad"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm70.cu#L153)

<a id="gate-de421811b154f1c0"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@147f5673 第 153 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_sm70.cu#L153)

## sm70_gemm · `::operator()`

<a id="gate-b7c1aa46ae73456d"></a> `rank(StrideA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 204 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L204)

<a id="gate-735833f618e8fd73"></a> `rank(StrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L204)

<a id="gate-f5e192b85a3506c8"></a> `rank(StrideA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 204 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L204)

<a id="gate-de9111275af5218e"></a> `rank(StrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 204 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L204)

<a id="gate-49cd1d825ceb73a5"></a> `rank(StrideA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 204 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L204)

<a id="gate-c0545359cf80d509"></a> `rank(StrideB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 205 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L205)

<a id="gate-2b402ff24593572d"></a> `rank(StrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L205)

<a id="gate-7f1e3a4085b1520f"></a> `rank(StrideB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 205 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L205)

<a id="gate-3f723b80b8b97a35"></a> `rank(StrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L205)

<a id="gate-8eda01bd217b41cb"></a> `rank(StrideB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 205 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L205)

<a id="gate-6e125e78417a9957"></a> `rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 206 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L206)

<a id="gate-9fb177e37fde6238"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L206)

<a id="gate-f3163dc541a8aefa"></a> `rank(StrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 206 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L206)

<a id="gate-72f2b96c8c370cce"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 206 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L206)

<a id="gate-5693bcde0d76a831"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 206 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L206)

<a id="gate-39dd1f8c6193e2ff"></a> `rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 207 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L207)

<a id="gate-c4246a409c8e329b"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L207)

<a id="gate-0d27a6285539f4fd"></a> `rank(StrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 207 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L207)

<a id="gate-1127503d678301e8"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L207)

<a id="gate-cc8101dc5165ee7c"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 207 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L207)

## sm70_gemm · `GemmUniversal`

<a id="gate-5bfe485ffb4f1086"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 96 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L96)

<a id="gate-cd61cf04d1aa4e5f"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L98)

<a id="gate-82bc4a310f3b2974"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 98 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L98)

<a id="gate-5204f2ffce542ded"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L98)

<a id="gate-5e4d946b467b80ca"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [cutlass@df18f5e4 第 98 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L98)

<a id="gate-7442eae98d40bee4"></a> `is_valid_tile_scheduler` 必须为真。 [cute-gemm@37f3a01e 第 86 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L86)

<a id="gate-7b24a07edb5d4ba9"></a> `is_valid_tile_scheduler` 必须为真。 [cutlass@e8ecfad7 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L88)

<a id="gate-098c606170f94f26"></a> `is_valid_tile_scheduler` 必须为真。 [hpc-ops@383b07ad 第 88 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L88)

<a id="gate-5a2b08bf055d1579"></a> `is_valid_tile_scheduler` 必须为真。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L88)

<a id="gate-2a67b1b812ad7e7c"></a> `is_valid_tile_scheduler` 必须为真。 [cutlass@df18f5e4 第 88 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L88)

<a id="gate-d28758cc0a923dd8"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cute-gemm@37f3a01e 第 62 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L62)

<a id="gate-dcb348bfa8f10039"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L62)

<a id="gate-c0461254b500833d"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 62 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L62)

<a id="gate-649465b461b50b0a"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 62 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L62)

<a id="gate-94abd0c33f24fcde"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@df18f5e4 第 62 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L62)

## sm70_gemm_array · `::operator()`

<a id="gate-c75ce41e36e2c9ca"></a> `rank(StrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L211)

<a id="gate-9db3a7e4042304a7"></a> `rank(StrideA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 211 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L211)

<a id="gate-dfc9f5b69c24258e"></a> `rank(StrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L211)

<a id="gate-49cf31e3fb8adaa4"></a> `rank(StrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L212)

<a id="gate-7a690664a011b28f"></a> `rank(StrideB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 212 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L212)

<a id="gate-08bd92ed631fa260"></a> `rank(StrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L212)

<a id="gate-dab082ade6bb67c0"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L213)

<a id="gate-9812ef3c243783f2"></a> `rank(StrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 213 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L213)

<a id="gate-04fb3102c2e57806"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L213)

<a id="gate-ffcbf3aaa9dca6e2"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L214)

<a id="gate-bda9c9aa436b0a90"></a> `rank(StrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 214 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L214)

<a id="gate-a03d22c199719a51"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L214)

## sm70_gemm_array · `GemmUniversal`

<a id="gate-d3f87d7931982a0c"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L102)

<a id="gate-e4465e1550d0565c"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 102 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L102)

<a id="gate-00d6dd7727725251"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [cutlass@f3fde583 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L102)

<a id="gate-6fd8d153aeef6767"></a> `is_valid_tile_scheduler` 必须为真。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L90)

<a id="gate-ce410211bdc34007"></a> `is_valid_tile_scheduler` 必须为真。 [hpc-ops@383b07ad 第 90 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L90)

<a id="gate-c2315af50ec514e7"></a> `is_valid_tile_scheduler` 必须为真。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L90)

<a id="gate-a4172d0718226abe"></a> `rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L62)

<a id="gate-f0d37d035fd574b4"></a> `rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 62 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L62)

<a id="gate-534df5391caae116"></a> `rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`。 [cutlass@f3fde583 第 62 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L62)

[返回SM70 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8ccaedf44)
